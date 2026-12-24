// @ts-expect-error The application tsconfig intentionally omits Node builtin declarations.
import { execFileSync } from 'node:child_process';
import { it } from 'vitest';

// Keep the 2026-12-24 failure-recovery fixtures in the ordinary unit-test gate.
it('passes offline chat-answer and CDP-timeout regressions', () => {
  execFileSync('node', [
    '--test',
    new URL('../automation/notebooklm-chat-answer.test.mjs', import.meta.url).pathname,
    new URL('../automation/notebooklm-cdp-timeout.test.mjs', import.meta.url).pathname,
  ], { encoding: 'utf8', timeout: 20000 });
});

it('passes persisted failure-streak state tests', () => {
  execFileSync('python3', ['-m', 'unittest', 'scripts/test_fail_streak.py'], {
    cwd: new URL('../../', import.meta.url).pathname,
    encoding: 'utf8',
    timeout: 20000,
  });
});
