// Regression guard for 2026-12-30: on a freshly rotated zero-source notebook the slides
// create control starts a chat turn instead of opening the generation dialog. The deck
// gate must therefore defer (no click, no false throttled result) before any click.
import { readFileSync } from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import assert from 'node:assert/strict';
import { test } from 'node:test';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const source = readFileSync(path.join(ROOT, 'automation/browser/nblm-deck-available.cjs'), 'utf8');

test('the deck gate defers on a zero-source notebook before clicking slides', () => {
  const emptyIdx = source.indexOf('visibleSourceBoxes === 0');
  const clickIdx = source.indexOf('btn.click();');
  assert.ok(emptyIdx > 0, 'zero-source check must exist');
  assert.ok(clickIdx > emptyIdx, 'zero-source check must run before the slides create click');
  assert.match(source, /deferred:\s*true/, 'deferred result must be marked');
  assert.ok(source.includes('个来源'), 'zero-source text signal must be present');
});
