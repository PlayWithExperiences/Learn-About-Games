// Regression guard for 2026-12-30: the first mind-map card click on a fresh page can be
// dropped before the panel hydrates (OPEN: opened yet no viewer frame). The export must
// re-click once and poll again, not quit on the first empty viewer search.
import { readFileSync } from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import assert from 'node:assert/strict';
import { test } from 'node:test';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const source = readFileSync(path.join(ROOT, 'automation/browser/nblm-export-mindmap.cjs'), 'utf8');

test('mindmap export retries the card click once when no viewer frame appears', () => {
  const fnStart = source.indexOf('const findViewerTarget');
  const fnEnd = source.indexOf('// A card click', fnStart);
  assert.ok(fnStart > 0 && fnEnd > fnStart, 'viewer target helper must exist');
  const helper = source.slice(fnStart, fnEnd);
  assert.doesNotMatch(helper, /exitNow/, 'viewer timeout returns null so the caller can retry');
  assert.match(source, /OPEN_RETRY/);
  assert.match(source, /findViewerTarget\(60000\)/);
  assert.match(source, /frame appeared; frames seen: ' \+ JSON\.stringify\(lastSeen\)/);
});
