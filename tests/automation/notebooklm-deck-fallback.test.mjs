// Regression guard for 2026-12-30: after a failed page-asset deck capture the fallback
// viewer route reported "card not found" for a just-verified slides card. The fallback
// must reload the Studio list once before giving up on a missing card, and its page
// expression must remain a complete async IIFE.
import { readFileSync } from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import assert from 'node:assert/strict';
import { test } from 'node:test';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const source = readFileSync(path.join(ROOT, 'automation/browser/nblm-export-deck.cjs'), 'utf8');

test('export-deck reloads once when the fallback card lookup is empty', () => {
  assert.match(source, /const openExpr = `/);
  assert.match(source, /OPEN_FIRST:/);
  assert.match(source, /OPEN_RETRY:/);
  assert.match(source, /'--reload'/);
  const first = source.indexOf('OPEN_FIRST:');
  const retry = source.indexOf('OPEN_RETRY:');
  assert.ok(first > 0 && retry > first, 'reload retry must be logged after the first attempt');
  assert.match(source, /opened = await evaluate\(openExpr\);\n    console\.log\('OPEN_RETRY:'/);
  assert.ok(source.includes("  })()`;\n  let opened = await evaluate(openExpr);"),
    'open expression must close its async IIFE before evaluation');
});
