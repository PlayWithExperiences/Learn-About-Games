import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import path from 'node:path'
import test from 'node:test'

// Run the production functions with an in-memory registrar and browser boundary.
// No subprocess, CDP port, real queue, account, or media directory is available here.
const source = readFileSync(new URL('../../automation/run-learning-video-batch.mjs', import.meta.url), 'utf8')
const oneStart = source.indexOf('async function one(archiveRoot) {')
const mainStart = source.indexOf('async function main() {', oneStart)
const mainEnd = source.indexOf('\nmain().catch(', mainStart)
assert.ok(oneStart > 0 && mainStart > oneStart && mainEnd > mainStart)
const AsyncFunction = Object.getPrototypeOf(async () => {}).constructor
const recordStart = source.indexOf('function recordFailure(')
const recordEnd = source.indexOf('\nlet ws', recordStart)
assert.ok(recordStart > 0 && recordEnd > recordStart)
const makeOne = new AsyncFunction('fixture', `
  const { ringVideo, PLAN, INBOX, log, path, listSourceTitles, isolate, videoCards,
    submitGeneration, findMatchingCard, registerExport } = fixture
  ${source.slice(recordStart, recordEnd)}
  ${source.slice(oneStart, mainStart)}
  return one
`)
const listStart = source.indexOf('function listSourceTitles() {')
const listEnd = source.indexOf('async function isolate(', listStart)
assert.ok(listStart > 0 && listEnd > listStart)
const readSourceTitles = new Function('execFileSync', 'path', 'HERE', 'CHILD_ENV', `
  ${source.slice(listStart, listEnd)}
  return listSourceTitles()
`)
const sourceTitles = payload => readSourceTitles(() => JSON.stringify(payload), path, '/fixture', {})
const archiveImport = "const { LEARNING_VIDEO_ROOT: archiveRoot } = await import(pathToFileURL(path.join(HARNESS, 'lib', 'learning-media.js')))"
assert.ok(source.slice(mainStart, mainEnd).includes(archiveImport))
const runMain = new AsyncFunction('fixture', `
  const { mkdirSync, VIDEO_DOWNLOADS, stagedVideoIds, removeArchivedDownloads,
    MAX_PENDING_DOWNLOADS, MAX, ws, connect, one, sleep, log } = fixture
  ${source.slice(mainStart, mainEnd).replace(archiveImport, 'const archiveRoot = fixture.archiveRoot')}
  return main()
`)

const candidate = (number, title = `source ${number}`) => ({
  id: `youtube-fixture${number}-short-20261204`, resource_id: `youtube-fixture${number}`,
  title, resource_file: `/fixture/inbox/${number}.json`,
  source_url: `https://www.youtube.com/watch?v=fixture${number}`,
})

async function fixture(candidates, { titles = [], failRefused = false, beginResult, quota = false, isolateReject = false, max = 20 } = {}) {
  const records = new Map()
  const calls = []
  const logs = []
  const browser = []
  const values = {
    PLAN: '/fixture/plan.json', INBOX: '/fixture/inbox', path,
    log: (tag, payload) => logs.push({ tag, payload }),
    ringVideo: ([action, ...args]) => {
      const options = Object.fromEntries(Array.from({ length: args.length / 2 }, (_, i) => [args[i * 2].slice(2), args[i * 2 + 1]]))
      calls.push({ action, ...options })
      if (action === 'next') {
        if ([...records.values()].some(record => record.status === 'generating')) return { status: 'generation_in_progress' }
        const next = candidates.find(item => !records.has(item.id))
        return next ? { status: 'ready_to_generate', candidate: next } : { status: 'no_candidate' }
      }
      if (action === 'begin') {
        if (beginResult) return beginResult
        records.set(options.id, { status: 'generating' })
        return { ok: true, id: options.id, status: 'generating', already_exists: false }
      }
      if (action === 'fail') {
        // Matches learning-video.mjs: fail cannot create a record for an unknown ID.
        if (failRefused || !records.has(options.id)) throw new Error('missing_record: failure refused')
        records.set(options.id, { status: 'failed', reason: options.reason })
        return { ok: false, id: options.id, status: 'failed' }
      }
      if (action === 'await-export') return { ok: true, status: 'export_pending' }
      throw new Error(`unexpected registrar action: ${action}`)
    },
    listSourceTitles: () => titles,
    isolate: title => {
      browser.push({ action: 'isolate', title })
      if (isolateReject) {
        const rejection = Promise.reject(new Error('fixture isolation refused'))
        rejection.catch(() => {}) // keep the original rejection observable without a process-level side effect
        return rejection
      }
    },
    videoCards: async () => ({ videos: [] }),
    submitGeneration: async () => {
      browser.push({ action: 'submit' })
      return { ok: true, submitted: !quota, quotaOnly: quota }
    },
    findMatchingCard: async () => ({ title: 'fixture card', duration: '1:00' }),
    registerExport: async item => {
      records.set(item.id, { status: 'ready' })
      return { ready: item.id }
    },
    mkdirSync: () => {}, VIDEO_DOWNLOADS: '/fixture/downloads',
    stagedVideoIds: () => [], removeArchivedDownloads: () => {},
    MAX_PENDING_DOWNLOADS: 20, MAX: max, ws: {},
    connect: () => { throw new Error('a real browser connection is forbidden in this fixture') },
    sleep: async () => {}, archiveRoot: '/fixture/archive',
  }
  values.one = await makeOne(values)
  return { values, records, calls, logs, browser, run: () => runMain(values) }
}

test('a missing source is recorded once and the batch continues to the next distinct candidate', async () => {
  const missing = candidate(1), available = candidate(2)
  const f = await fixture([missing, available], { titles: [available.title] })
  await f.run()
  assert.equal(f.records.get(missing.id)?.status, 'failed')
  assert.match(f.records.get(missing.id)?.reason || '', /no source with this exact title/)
  assert.equal(f.records.get(available.id)?.status, 'ready')
  assert.deepEqual(f.calls.filter(call => call.action === 'begin').map(call => call.id), [missing.id, available.id])
  assert.deepEqual(f.browser, [{ action: 'isolate', title: available.title }, { action: 'submit' }])
  assert.deepEqual(f.logs.find(log => log.tag === 'done').payload, {
    ready: 1, failed: 1, stop_reason: 'no_candidate', ready_ids: [available.id],
    failures: [{ id: missing.id, reason: 'source_not_in_notebook' }],
  })
})

test('the real source-list helper accepts only explicit string arrays and preserves unknown responses', () => {
  for (const payload of [{}, null, { sources: null }, { sources: 'not an array' }, { sources: [null] }, { titles: [42] }]) {
    assert.equal(sourceTitles(payload), null, JSON.stringify(payload))
  }
  assert.deepEqual(sourceTitles({ sources: [] }), [])
  assert.deepEqual(sourceTitles({ sources: ['source 1'] }), ['source 1'])
  assert.deepEqual(sourceTitles({ titles: ['source 1'] }), ['source 1'])
})

test('an unknown source-list response defers to isolation instead of recording a missing source', async () => {
  const item = candidate(1)
  const f = await fixture([item], { titles: sourceTitles({}), isolateReject: true })
  await f.run()
  assert.match(f.records.get(item.id)?.reason || '', /isolate failed: fixture isolation refused/)
  assert.deepEqual(f.browser, [{ action: 'isolate', title: item.title }])
})

test('failure bookkeeping refusal stops the batch after one attempt without generation', async () => {
  const missing = candidate(1)
  const f = await fixture([missing, candidate(2)], { failRefused: true })
  await f.run()
  assert.equal(f.calls.filter(call => call.action === 'next').length, 1)
  assert.equal(f.calls.filter(call => call.action === 'fail').length, 1)
  assert.deepEqual(f.browser, [])
  assert.equal(f.logs.find(log => log.tag === 'done').payload.stop_reason, 'source_missing_failure_not_recorded')
  assert.match(f.logs.find(log => log.tag === 'source-missing-fail-refused').payload.error, /missing_record/)
})

for (const beginResult of [
  { ok: true, status: 'ready', already_exists: true },
  { ok: true, status: 'generating', already_exists: true },
  { ok: true, status: 'generation_in_progress', already_exists: false },
]) {
  test(`a non-fresh begin (${beginResult.status}, existing=${beginResult.already_exists}) cannot generate`, async () => {
    const item = candidate(1)
    const f = await fixture([item], { titles: [item.title], beginResult })
    await f.run()
    assert.deepEqual(f.browser, [])
    assert.equal(f.calls.filter(call => call.action === 'next').length, 1)
    assert.equal(f.logs.find(log => log.tag === 'done').payload.stop_reason, 'video_begin_not_claimed')
  })
}

test('a quota block still stops the batch before the next candidate', async () => {
  const items = [candidate(1), candidate(2)]
  const f = await fixture(items, { titles: items.map(item => item.title), quota: true })
  await f.run()
  assert.equal(f.calls.filter(call => call.action === 'begin').length, 1)
  assert.equal(f.logs.find(log => log.tag === 'done').payload.stop_reason, 'quota_block(video)')
})

test('an asynchronous isolation refusal records failure before any generation submission', async () => {
  const item = candidate(1)
  const f = await fixture([item], { titles: [item.title], isolateReject: true })
  await f.run()
  assert.equal(f.records.get(item.id)?.status, 'failed')
  assert.match(f.records.get(item.id)?.reason || '', /isolate failed: fixture isolation refused/)
  assert.deepEqual(f.browser, [{ action: 'isolate', title: item.title }])
  assert.equal(f.logs.find(log => log.tag === 'done').payload.failed, 1)
})

test('a 20-item serial batch attempts each candidate once and does not exceed its limit', async () => {
  const items = Array.from({ length: 21 }, (_, i) => candidate(i + 1))
  const f = await fixture(items, { titles: items.map(item => item.title) })
  await f.run()
  const begins = f.calls.filter(call => call.action === 'begin')
  assert.equal(begins.length, 20)
  assert.equal(new Set(begins.map(call => call.id)).size, 20)
  assert.equal(f.logs.find(log => log.tag === 'done').payload.ready, 20)
  assert.ok(!f.records.has(items[20].id))
})
