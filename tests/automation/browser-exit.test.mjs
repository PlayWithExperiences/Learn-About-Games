import assert from 'node:assert/strict'
import { readdirSync, readFileSync } from 'node:fs'
import path from 'node:path'
import { spawnSync } from 'node:child_process'
import test from 'node:test'
import { fileURLToPath } from 'node:url'

// 2026-12-11: the Studio card list grew to 65,760 bytes, which is more than a pipe buffer.
// nblm-studio-list.cjs printed it with console.log and then called process.exit(); the
// buffered tail of the pipe write was dropped, so the collector read 65,536 bytes of
// truncated UTF-8 while the probe still exited 0 and reported nothing wrong. These tests
// pin the two facts that prevent a repeat: the probes exit through the flushing helper,
// and that helper really delivers a payload larger than the pipe buffer.
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..')
const BROWSER_DIR = path.join(ROOT, 'automation/browser')
const HELPER = path.join(BROWSER_DIR, 'lib/exit.cjs')
const PIPE_BUFFER_BYTES = 65536
const ENTRY_COUNT = 6000 // every entry is ~12 bytes of JSON, so the payload clears 64 KiB

const probes = readdirSync(BROWSER_DIR)
  .filter((name) => name.endsWith('.cjs'))
  .sort()

test('no probe exits without flushing its stdout', () => {
  const offenders = probes.filter((name) => {
    const source = readFileSync(path.join(BROWSER_DIR, name), 'utf8')
    return source.includes('process.exit(')
  })
  assert.deepEqual(offenders, [], 'probes must call exitNow() from lib/exit.cjs, not process.exit()')
})

test('every probe that exits early imports the flushing helper', () => {
  const missing = probes.filter((name) => {
    const source = readFileSync(path.join(BROWSER_DIR, name), 'utf8')
    if (!source.includes('exitNow(')) return false
    return !source.includes("require('./lib/exit.cjs')")
  })
  assert.deepEqual(missing, [])
})

test('exitNow delivers a payload larger than the pipe buffer intact', () => {
  const script = `
    const { exitNow } = require(${JSON.stringify(HELPER)});
    const artifacts = Array.from({ length: ${ENTRY_COUNT} }, (_, i) => '卡片 ' + i + ' 1 个来源 · 12 天前 more_vert');
    console.log(JSON.stringify({ panel: true, createButtons: 9, artifacts }));
    exitNow(0);
  `
  const result = spawnSync(process.execPath, ['-e', script], {
    encoding: 'utf8',
    maxBuffer: 64 * 1024 * 1024,
  })

  assert.equal(result.status, 0, result.stderr)
  assert.ok(
    Buffer.byteLength(result.stdout, 'utf8') > PIPE_BUFFER_BYTES,
    'the fixture must produce more bytes than the pipe buffer, otherwise it proves nothing',
  )
  const lines = result.stdout.trim().split('\n')
  assert.equal(lines.length, 1, 'stdout must carry exactly one complete JSON document')
  const payload = JSON.parse(lines[0])
  assert.equal(payload.artifacts.length, ENTRY_COUNT)
  assert.equal(payload.artifacts[ENTRY_COUNT - 1], `卡片 ${ENTRY_COUNT - 1} 1 个来源 · 12 天前 more_vert`)
})

test('exitNow still reports the requested exit code', () => {
  const result = spawnSync(process.execPath, [
    '-e',
    `const { exitNow } = require(${JSON.stringify(HELPER)}); console.log('bye'); exitNow(3);`,
  ], { encoding: 'utf8' })

  assert.equal(result.status, 3)
  assert.equal(result.stdout, 'bye\n')
})
