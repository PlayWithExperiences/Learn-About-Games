// @ts-expect-error The application tsconfig intentionally omits Node builtin declarations.
import { execFileSync } from 'node:child_process';
import { expect, it } from 'vitest';

const runner = decodeURIComponent(new URL('../automation/learning-video-batch.test.mjs', import.meta.url).pathname);

it('passes all ten offline video-batch regression cases', () => {
  const output = execFileSync('node', ['--test', '--test-reporter=tap', runner], {
    encoding: 'utf8', timeout: 15000,
  });
  expect(output).toMatch(/^# tests 10$/m);
  expect(output).toMatch(/^# pass 10$/m);
  expect(output).toMatch(/^# fail 0$/m);
  expect(output).toMatch(/^# skipped 0$/m);
});
