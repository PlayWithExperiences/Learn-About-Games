#!/usr/bin/env node
// Drive the private Learning-video stage for several resources, one at a time.
//
// Usage: node automation/run-learning-video-batch.mjs --max 4 [--plan-file P] [--inbox D]
//
// Why this exists: the collect skill has no "one video per day" cap (media_policy says so),
// but the chain is a dozen UI steps per video. Doing them by hand does not scale to 20 a day.
// This driver repeats the same validated sequence: next candidate -> isolate its single source
// -> generate in the Studio dialog -> wait for the new card -> verify the card's own source ->
// download -> register -> read back from the Learn API.
//
// Contract kept: serial (concurrency 1), zero automatic retries, stop on a real quota block,
// never regenerate an existing or failed video, never upload the result publicly.
import { execFileSync } from 'node:child_process'
import { createHash } from 'node:crypto'
import { lstatSync, mkdirSync, readFileSync, readdirSync, rmdirSync, unlinkSync } from 'node:fs'
import { homedir } from 'node:os'
import path from 'node:path'
import { fileURLToPath, pathToFileURL } from 'node:url'

const HERE = path.dirname(fileURLToPath(import.meta.url))
const ROOT = path.resolve(HERE, '..')
const PORT = process.env.LAG_CDP_PORT || '9223'
const HARNESS = process.env.LAG_PWE_HARNESS || '/Users/haodong/Documents/GitHub/PWE-Harness'
const MENTOR = process.env.LAG_MENTOR_ROOT || '/Users/haodong/Documents/GitHub/AI-Life-Mentor'
const STATE_DIR = process.env.LAG_NOTEBOOKLM_STATE_DIR || path.join(homedir(), '.local/state/learn-about-games/notebooklm-daily')
const VIDEO_DOWNLOADS = path.resolve(STATE_DIR, 'video-downloads')
const MAX_PENDING_DOWNLOADS = 20
const LEARN_API = process.env.LAG_LEARN_API || 'http://127.0.0.1:8791/api/learn'

const args = process.argv.slice(2)
const opt = (name, fallback) => {
  const i = args.indexOf(name)
  return i >= 0 && args[i + 1] ? args[i + 1] : fallback
}
const MAX = Number(opt('--max', '1'))
const PLAN = opt('--plan-file', path.join(MENTOR, 'learning', 'plan.json'))
const INBOX = opt('--inbox', path.join(MENTOR, 'notebooklm-resources'))

// Child adapters read the same CDP endpoint; without this they fall back to 9222 and fail.
const CHILD_ENV = { ...process.env, LAG_CDP_PORT: PORT }
const sleep = (ms) => new Promise((r) => setTimeout(r, ms))
const log = (tag, payload) => console.log(`[${tag}]`, JSON.stringify(payload))

function ringVideo(args) {
  const out = execFileSync('node', [path.join(HARNESS, 'scripts', 'learning-video.mjs'), ...args], {
    encoding: 'utf8',
    maxBuffer: 16 * 1024 * 1024,
    env: CHILD_ENV,
  })
  const line = out.trim().split('\n').filter(Boolean).pop()
  return JSON.parse(line)
}

// learning-video.mjs exits 1 whenever it refuses or reports a failure, so execFileSync throws.
// On 2026-12-04 that throw came from inside this driver's own catch block, killed the process
// before anything was written, and left the record in flight as `generating`. Recording a
// failure must never be the reason a batch dies.
function recordFailure(id, stage, reason) {
  try {
    const result = ringVideo(['fail', '--id', id, '--stage', stage, '--reason', reason])
    log('fail-recorded', { id, stage })
    return result
  } catch (error) {
    log('fail-record-refused', { id, stage, error: String(error.message).split('\n')[0].slice(0, 200) })
    return null
  }
}

let ws
let downloadBehaviorSet = false
async function connect() {
  const res = await fetch(`http://127.0.0.1:${PORT}/json/list`)
  const targets = await res.json()
  const page = targets.find((t) => t.type === 'page' && (t.url || '').includes('notebook.google.com'))
  if (!page) throw new Error('notebook page not found on the CDP endpoint')
  ws = new WebSocket(page.webSocketDebuggerUrl)
  await new Promise((resolve, reject) => {
    ws.addEventListener('open', resolve, { once: true })
    ws.addEventListener('error', reject, { once: true })
    setTimeout(() => reject(new Error('ws timeout')), 15000)
  })
  await evaluate(`(() => true)()`, { awaitPromise: false, timeout: 15000 })
}

let seq = 0
function cdp(method, params, timeout = 30000) {
  const id = ++seq
  return new Promise((resolve, reject) => {
    const timer = setTimeout(() => reject(new Error(`cdp ${method} timeout`)), timeout)
    const onMessage = (event) => {
      let msg
      try {
        msg = JSON.parse(typeof event.data === 'string' ? event.data : Buffer.from(event.data).toString())
      } catch {
        return
      }
      if (msg.id !== id) return
      clearTimeout(timer)
      ws.removeEventListener('message', onMessage)
      if (msg.error) return reject(new Error(msg.error.message))
      resolve(msg.result)
    }
    ws.addEventListener('message', onMessage)
    ws.send(JSON.stringify({ id, method, params }))
  })
}

function evaluate(expression, { awaitPromise = true, timeout = 60000 } = {}) {
  const id = ++seq
  return new Promise((resolve, reject) => {
    const timer = setTimeout(() => reject(new Error('cdp timeout')), timeout)
    const onMessage = (event) => {
      let msg
      try {
        msg = JSON.parse(typeof event.data === 'string' ? event.data : Buffer.from(event.data).toString())
      } catch {
        return
      }
      if (msg.id !== id) return
      clearTimeout(timer)
      ws.removeEventListener('message', onMessage)
      if (msg.error) return reject(new Error(msg.error.message))
      if (msg.result?.exceptionDetails) {
        return reject(new Error(msg.result.exceptionDetails.exception?.description || 'evaluate failed'))
      }
      resolve(msg.result?.result?.value)
    }
    ws.addEventListener('message', onMessage)
    ws.send(JSON.stringify({ id, method: 'Runtime.evaluate', params: { expression, returnByValue: true, awaitPromise } }))
  })
}

const CARD_TEXT = `const t=(e)=>(e&&e.textContent||'').replace(/\\s+/g,' ').trim();
const cards=[...document.querySelector('studio-panel').querySelectorAll('[class*=artifact-item]')];
const videos=cards.map(t).filter(x=>/^videocam/.test(x));`

async function videoCards() {
  // A notebook with dozens of cards re-renders slowly; one CDP round-trip can exceed the default
  // timeout while a video is still being written (2026-11-28: the batch died twice here).
  return evaluate(`(() => { ${CARD_TEXT} return {videos, busy: cards.map(t).filter(x=>/正在生成|生成中/.test(x)).length}; })()`, { timeout: 120000 })
}

function listSourceTitles() {
  try {
    const out = execFileSync('node', [path.join(HERE, 'browser', 'nblm-list-sources.cjs')], {
      encoding: 'utf8',
      maxBuffer: 16 * 1024 * 1024,
      env: CHILD_ENV,
    })
    const payload = JSON.parse(out.trim().split('\n').filter(Boolean).pop())
    const titles = payload?.titles ?? payload?.sources
    return Array.isArray(titles) && titles.every(title => typeof title === 'string') ? titles : null
  } catch {
    return null // unknown: let isolate decide rather than skipping the candidate
  }
}

async function isolate(title) {
  const out = execFileSync('node', [path.join(HERE, 'browser', 'nblm-isolate-source.cjs'), title, '--settle-ms=3000'], {
    encoding: 'utf8',
    maxBuffer: 8 * 1024 * 1024,
    env: CHILD_ENV,
  })
  const line = out.trim().split('\n').filter(Boolean).pop() || ''
  if (!/ISOLATED:/.test(line)) throw new Error(`isolate failed: ${line.slice(0, 120)}`)
  return line
}

async function submitGeneration() {
  return evaluate(`(async() => {
    const t=(e)=>(e&&e.textContent||'').replace(/\\s+/g,' ').trim();
    const btn=[...document.querySelectorAll('button,[role=button]')].find(b=>/视频概览/.test(t(b)));
    if(!btn) return {ok:false, reason:'no video-overview button'};
    btn.click(); await new Promise(r=>setTimeout(r,4500));
    const dlg=[...document.querySelectorAll('[role=dialog]')].filter(d=>d.getBoundingClientRect().width>200).pop();
    if(!dlg) return {ok:false, reason:'no dialog'};
    const text=t(dlg);
    const gen=[...dlg.querySelectorAll('button')].find(b=>/立即生成/.test(t(b))&&!b.disabled);
    if(!gen) return {ok:true, submitted:false, quotaOnly:/稍后生成/.test(text), sourceLabel:(text.match(/(\\d+) 个来源/)||[])[0]||null};
    gen.click(); await new Promise(r=>setTimeout(r,3000));
    return {ok:true, submitted:true, sourceLabel:(text.match(/(\\d+) 个来源/)||[])[0]||null};
  })()`, { timeout: 90000 })
}

async function findMatchingCard(candidateTitle, baseline, budgetMs) {
  // A card can land late and belong to the previous candidate, so every fresh card is checked
  // against its own "提示和来源" panel before it is accepted. Foreign cards are skipped, not failed.
  const known = new Set(baseline)
  const rejected = new Set()
  const deadline = Date.now() + budgetMs
  while (Date.now() < deadline) {
    let snapshot = null
    try {
      snapshot = await videoCards()
    } catch (err) {
      // Keep polling: a stalled round-trip says nothing about the card that is still rendering.
      log('poll-retry', { error: String(err.message).slice(0, 80) })
      await sleep(20000)
      continue
    }
    const { videos = [], busy = 0 } = snapshot || {}
    const fresh = videos.filter((v) => !known.has(v) && !rejected.has(v))
    if (fresh.length > 0 && busy === 0) {
      for (const text of fresh) {
        const title = text.replace(/^videocam(未读)?\s*/, '').split(/\s+\d+:\d\d\s/)[0].trim()
        const duration = (text.match(/\b(\d{1,2}:\d{2})\b/) || [])[1] || null
        let verify = null
        try {
          verify = await verifySource(title, candidateTitle)
        } catch (err) {
          // Unverified is not the same as foreign: retry this card next round instead of rejecting it.
          log('verify-retry', { card: title, error: String(err.message).slice(0, 80) })
          continue
        }
        if (verify?.ok && verify.hasExpected) return { title, duration, text }
        rejected.add(text)
        log('card-not-mine', { card: title, matched: !!verify?.hasExpected })
      }
    }
    await sleep(20000)
  }
  return null
}

async function verifySource(cardTitle, expectedTitle) {
  return evaluate(`(async () => {
    const t=(e)=>(e&&e.textContent||'').replace(/\\s+/g,' ').trim();
    for(const d of [...document.querySelectorAll('[role=dialog]')].filter(x=>x.getBoundingClientRect().width>200)){
      const cb=[...d.querySelectorAll('button,[role=button]')].find(b=>/^(close)$|关闭对话框/i.test((b.getAttribute('aria-label')||t(b)).trim()));
      if(cb){ cb.click(); await new Promise(r=>setTimeout(r,800)); }
    }
    const card=[...document.querySelector('studio-panel').querySelectorAll('[class*=artifact-item]')].find(c=>t(c).includes(${JSON.stringify(cardTitle)}));
    if(!card) return {ok:false, reason:'card missing'};
    const more=[...card.querySelectorAll('button,[role=button]')].find(b=>/more_vert|更多/.test((b.getAttribute('aria-label')||'')+t(b)));
    if(!more) return {ok:false, reason:'no more menu'};
    more.click(); await new Promise(r=>setTimeout(r,1800));
    const item=[...document.querySelectorAll('[role=menuitem],button,[role=button]')].find(b=>/查看提示和来源|提示和来源/.test(t(b)));
    if(!item) return {ok:false, reason:'no source item'};
    item.click(); await new Promise(r=>setTimeout(r,4000));
    const dlg=[...document.querySelectorAll('[role=dialog]')].filter(d=>d.getBoundingClientRect().width>200).pop();
    const text=dlg?t(dlg):'';
    return {ok:true, hasExpected:text.includes(${JSON.stringify(expectedTitle)}), text:text.slice(0,200)};
  })()`, { timeout: 90000 })
}

async function triggerDownload(cardTitle) {
  return evaluate(`(async () => {
    const t=(e)=>(e&&e.textContent||'').replace(/\\s+/g,' ').trim();
    for(const d of [...document.querySelectorAll('[role=dialog]')].filter(x=>x.getBoundingClientRect().width>200)){
      const cb=[...d.querySelectorAll('button,[role=button]')].find(b=>/^(close)$|关闭对话框/i.test((b.getAttribute('aria-label')||t(b)).trim()));
      if(cb){ cb.click(); await new Promise(r=>setTimeout(r,800)); }
    }
    const card=[...document.querySelector('studio-panel').querySelectorAll('[class*=artifact-item]')].find(c=>t(c).includes(${JSON.stringify(cardTitle)}));
    if(!card) return {ok:false, reason:'card missing'};
    const more=[...card.querySelectorAll('button,[role=button]')].find(b=>/more_vert|更多/.test((b.getAttribute('aria-label')||'')+t(b)));
    more.click(); await new Promise(r=>setTimeout(r,2000));
    const menu=[...document.querySelectorAll('[role=menu]')].filter(m=>m.getBoundingClientRect().width>0).pop();
    const dl=menu?[...menu.querySelectorAll('[role=menuitem],button,li')].find(b=>/下载/.test(t(b))):null;
    if(!dl) return {ok:false, reason:'no download item'};
    dl.click(); await new Promise(r=>setTimeout(r,1500));
    return {ok:true};
  })()`, { timeout: 90000 })
}

function stagedVideoIds() {
  return readdirSync(VIDEO_DOWNLOADS, { withFileTypes: true })
    .filter(entry => entry.isDirectory() && /^[A-Za-z0-9_-]{1,80}$/.test(entry.name))
    .map(entry => entry.name)
}

function stagedMp4s(directory) {
  return readdirSync(directory, { withFileTypes: true })
    .filter(entry => entry.isFile() && /\.mp4$/i.test(entry.name))
    .map(entry => path.join(directory, entry.name))
}

function removeEmptyDirectory(directory) {
  try {
    rmdirSync(directory)
  } catch (error) {
    if (!['ENOENT', 'ENOTEMPTY'].includes(error.code)) log('staging-cleanup-error', { directory, error: error.message })
  }
}

function matchesArchiveRecord(file, record) {
  const info = lstatSync(file, { throwIfNoEntry: false })
  return info?.isFile() && info.size === record.bytes &&
    createHash('sha256').update(readFileSync(file)).digest('hex') === record.sha256
}

// Also recover files left after an interrupted batch or a successful manual registration.
function removeArchivedDownloads(archiveRoot, id) {
  const directory = path.join(VIDEO_DOWNLOADS, id)
  try {
    const files = stagedMp4s(directory)
    if (!files.length) return
    const record = JSON.parse(readFileSync(path.join(archiveRoot, `${id}.json`), 'utf8'))
    const name = `${id}.mp4`
    if (record.status !== 'ready' || record.id !== id || record.file !== name) return
    if (!matchesArchiveRecord(path.join(archiveRoot, name), record)) {
      log('staging-archive-mismatch', { id, directory })
      return
    }
    for (const file of files) {
      if (matchesArchiveRecord(file, record)) {
        unlinkSync(file)
        log('staged-download-removed', { id, file })
      } else {
        log('staged-download-retained', { id, file, reason: 'archive_hash_mismatch' })
      }
    }
    removeEmptyDirectory(directory)
  } catch (error) {
    if (error.code !== 'ENOENT') log('staging-cleanup-error', { id, directory, error: error.message })
  }
}

async function learnStatus(id) {
  try {
    const res = await fetch(`${LEARN_API}?refresh=1`)
    if (!res.ok) return null
    const body = await res.json()
    return (body?.data?.learningVideos || []).find((v) => v.id === id) || null
  } catch {
    return null
  }
}

async function registerExport(cand, card, archiveRoot) {
  const directory = path.join(VIDEO_DOWNLOADS, cand.id)
  mkdirSync(directory, { mode: 0o700 })
  try {
    // Give each export an empty directory so earlier failures and late downloads stay isolated.
    await cdp('Browser.setDownloadBehavior', { behavior: 'allow', downloadPath: directory, eventsEnabled: true })
    downloadBehaviorSet = true
    const dl = await triggerDownload(card.title)
    if (!dl?.ok) {
      recordFailure(cand.id, 'export', `download trigger failed: ${dl?.reason}`)
      return { failed: cand.id, reason: 'download_trigger' }
    }
    let files = []
    for (let i = 0; i < 60; i += 1) {
      files = stagedMp4s(directory).filter(file => lstatSync(file, { throwIfNoEntry: false })?.size > 0)
      if (files.length) break
      await sleep(5000)
    }
    if (files.length !== 1) {
      const detail = files.length ? 'multiple mp4 files appeared' : 'no mp4 appeared within 5 minutes'
      recordFailure(cand.id, 'export', `${detail} in ${directory}`)
      return { failed: cand.id, reason: files.length ? 'download_ambiguous' : 'download_missing' }
    }
    const [file] = files
    log('downloaded', { file, bytes: lstatSync(file).size })

    let done
    try {
      done = ringVideo(['complete', '--id', cand.id, '--resource-file', cand.resource_file,
        '--file', file, '--source-count', '1', '--source-url', cand.source_url || ''])
      if (done?.ok !== true || done.status !== 'ready' || done.id !== cand.id) {
        throw new Error('video registration did not confirm ready')
      }
    } catch (error) {
      log('registration-failed', { id: cand.id, file, error: error.message })
      throw error
    }

    removeArchivedDownloads(archiveRoot, cand.id)
    const readback = await learnStatus(cand.id)
    log('ready', { id: cand.id, bytes: done.bytes, duration_seconds: done.duration_seconds, learn: readback?.status || 'unknown' })
    if (!readback || readback.status !== 'ready') return { failed: cand.id, reason: 'learn_readback_not_ready' }
    return { ready: cand.id }
  } finally {
    removeEmptyDirectory(directory)
  }
}

async function one(archiveRoot) {
  const pick = ringVideo(['next', '--plan-file', PLAN, '--inbox', INBOX])
  if (pick.status !== 'ready_to_generate') {
    log('no-candidate', { status: pick.status })
    return { stop: true, reason: pick.status }
  }
  const cand = pick.candidate
  log('candidate', { id: cand.id, title: cand.title.slice(0, 70), resource_file: path.basename(cand.resource_file || '') })

  // Register the attempt before checking sources: fail cannot create an unknown record,
  // and next would otherwise select the same missing-source candidate on every loop.
  const begun = ringVideo(['begin', '--id', cand.id, '--resource-file', cand.resource_file])
  if (begun?.ok !== true || begun.status !== 'generating' || begun.already_exists !== false) {
    log('begin-not-claimed', { id: cand.id, status: begun?.status, already_exists: begun?.already_exists })
    return { stop: true, reason: 'video_begin_not_claimed' }
  }
  log('begin', { id: cand.id, status: 'generating' })

  const titles = listSourceTitles()
  if (titles && !titles.includes(cand.title)) {
    // The rotated notebook only holds sources imported since 2026-11-27, so backlog materials
    // usually have none. Record it and move on. If bookkeeping is refused, stop safely:
    // the outstanding attempt must be reconciled before another generation is allowed.
    try {
      ringVideo(['fail', '--id', cand.id, '--stage', 'generation', '--reason',
        'the notebook holds no source with this exact title; the video needs the source imported again'])
    } catch (err) {
      log('source-missing-fail-refused', { id: cand.id, error: String(err.message).slice(0, 120) })
      return { failed: cand.id, stop: true, reason: 'source_missing_failure_not_recorded' }
    }
    log('source-missing', { id: cand.id, notebook_sources: titles.length })
    return { failed: cand.id, reason: 'source_not_in_notebook' }
  }

  try {
    await isolate(cand.title)
    log('isolate', { ok: true })
  } catch (err) {
    recordFailure(cand.id, 'generation', `isolate failed: ${String(err.message).slice(0, 400)}`)
    log('isolate-failed', { id: cand.id })
    return { candidateId: cand.id, failed: cand.id, reason: 'isolate_failed' }
  }
  const before = (await videoCards())?.videos || []
  const submitted = await submitGeneration()
  if (!submitted?.ok) {
    recordFailure(cand.id, 'generation', `dialog failed: ${submitted?.reason}`)
    return { candidateId: cand.id, failed: cand.id, reason: submitted?.reason }
  }
  if (!submitted.submitted) {
    const reason = submitted.quotaOnly ? 'quota_block: dialog offered only 稍后生成' : 'dialog did not offer 立即生成'
    recordFailure(cand.id, 'generation', reason)
    log('quota-block', { id: cand.id, reason })
    return { candidateId: cand.id, stop: true, reason: 'quota_block(video)' }
  }
  log('submitted', { id: cand.id, sourceLabel: submitted.sourceLabel })

  const card = await findMatchingCard(cand.title, before, 25 * 60 * 1000)
  if (!card) {
    recordFailure(cand.id, 'generation', 'no card with this source appeared within 25 minutes')
    return { candidateId: cand.id, failed: cand.id, reason: 'card_timeout' }
  }
  log('card', { title: card.title, duration: card.duration })
  log('source-ok', { card: card.title })

  ringVideo(['await-export', '--id', cand.id, '--resource-file', cand.resource_file,
    '--title', card.title, '--duration-label', card.duration || '0:59', '--source-count', '1',
    '--source-url', cand.source_url || ''])

  return registerExport(cand, card, archiveRoot)
}

async function main() {
  mkdirSync(VIDEO_DOWNLOADS, { recursive: true, mode: 0o700 })
  const { LEARNING_VIDEO_ROOT: archiveRoot } = await import(pathToFileURL(path.join(HARNESS, 'lib', 'learning-media.js')))
  for (const id of stagedVideoIds()) removeArchivedDownloads(archiveRoot, id)
  const ready = []
  const failed = []
  let stopReason = null
  // youtube-61YNkTv3xgM has been handed back by `next` on every run since 2026-11-30: its
  // source is not in the notebook and the registrar holds no record it could refuse, so
  // `fail` leaves nothing behind and the loop re-picks the same id. On 2026-12-04 that burned
  // 16 of 20 iterations. Stop when a candidate cannot advance instead of spinning on it.
  let lastCandidateId = null
  let sameCandidateRepeats = 0
  for (let i = 0; i < MAX; i += 1) {
    const pending = stagedVideoIds()
    if (pending.length >= MAX_PENDING_DOWNLOADS) {
      stopReason = 'staged_download_limit'
      log('staged-download-limit', { directory: VIDEO_DOWNLOADS, pending, limit: MAX_PENDING_DOWNLOADS })
      break
    }
    if (!ws) await connect()
    const outcome = await one(archiveRoot)
    if (outcome.candidateId) {
      if (outcome.candidateId === lastCandidateId) sameCandidateRepeats += 1
      else { lastCandidateId = outcome.candidateId; sameCandidateRepeats = 1 }
      if (sameCandidateRepeats >= 3) {
        log('candidate-not-advancing', { id: outcome.candidateId, repeats: sameCandidateRepeats })
        stopReason = 'candidate_not_advancing'
        break
      }
    }
    if (outcome.ready) ready.push(outcome.ready)
    if (outcome.failed) failed.push({ id: outcome.failed, reason: outcome.reason })
    if (outcome.stop) {
      stopReason = outcome.reason
      break
    }
    await sleep(5000)
  }
  log('done', { ready: ready.length, failed: failed.length, stop_reason: stopReason, ready_ids: ready, failures: failed })
}

main().catch((err) => {
  console.error('VIDEO_BATCH_FAIL:', err.message)
  process.exitCode = 1
}).finally(async () => {
  if (downloadBehaviorSet && ws?.readyState === WebSocket.OPEN) {
    try {
      await cdp('Browser.setDownloadBehavior', { behavior: 'default', eventsEnabled: false }, 5000)
    } catch (error) {
      log('download-behavior-reset-error', { error: error.message })
    }
  }
  ws?.close()
  process.exit(process.exitCode || 0)
})
