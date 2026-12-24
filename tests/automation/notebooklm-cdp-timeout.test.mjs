// Regression guard for 2026-12-24: heavy-notebook CDP reads must not abort at 45–90 s.
import { readdirSync, readFileSync } from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { execFileSync } from 'node:child_process';
import assert from 'node:assert/strict';
import { test } from 'node:test';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const BROWSER = path.join(ROOT, 'automation/browser');
const HELPER = path.join(BROWSER, 'lib/cdp-timeout.cjs');

function helperValue(env) {
  const clean = { ...process.env };
  delete clean.LAG_CDP_COMMAND_TIMEOUT_MS;
  return Number(execFileSync(process.execPath, ['-e',
    `console.log(require(${JSON.stringify(HELPER)}).DEFAULT_CDP_COMMAND_TIMEOUT_MS)`], {
    env: { ...clean, ...env }, encoding: 'utf8',
  }).trim());
}

test('CDP command timeout defaults to 240 s and is bounded', () => {
  assert.equal(helperValue({}), 240000);
  assert.equal(helperValue({ LAG_CDP_COMMAND_TIMEOUT_MS: '300000' }), 300000);
  assert.equal(helperValue({ LAG_CDP_COMMAND_TIMEOUT_MS: '500' }), 240000);
  assert.equal(helperValue({ LAG_CDP_COMMAND_TIMEOUT_MS: '999999999' }), 600000);
});

test('every NotebookLM adapter uses the shared configurable timeout', () => {
  const files = [
    ...readdirSync(BROWSER).filter((name) => name.startsWith('nblm-') && name.endsWith('.cjs')).map((name) => path.join(BROWSER, name)),
    path.join(BROWSER, 'asset-capture.cjs'),
  ];
  assert.ok(files.length >= 16);
  for (const file of files) {
    const source = readFileSync(file, 'utf8');
    assert.match(source, /DEFAULT_CDP_COMMAND_TIMEOUT_MS/, path.basename(file));
    assert.doesNotMatch(source, /\bt\s*=\s*(?:45000|60000|90000)\b/, path.basename(file));
  }
});

test('studio-list child timeouts no longer kill a slow reload at 120 s', () => {
  for (const name of ['nblm-capture-deck.cjs', 'nblm-export-deck.cjs', 'nblm-export-image-artifact.cjs', 'nblm-export-mindmap.cjs']) {
    const source = readFileSync(path.join(BROWSER, name), 'utf8');
    assert.match(source, /timeout: DEFAULT_CDP_COMMAND_TIMEOUT_MS \* 3/, name);
  }
});
