// @ts-expect-error The application tsconfig intentionally omits Node builtin declarations.
import { execFileSync } from 'node:child_process';
import { it } from 'vitest';

// Keep the dependency-free CLI/DOM fixtures in the ordinary unit-test gate too.
it('passes the real source isolator through 16 offline DOM regression cases', () => {
  execFileSync('node', ['--test', new URL('./notebooklm-isolate-dom.test.cjs', import.meta.url).pathname], {
    encoding: 'utf8',
    timeout: 10000,
  });
});
