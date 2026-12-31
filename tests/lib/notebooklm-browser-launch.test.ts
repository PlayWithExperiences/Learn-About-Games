// @ts-expect-error The application tsconfig omits Node builtin declarations.
import { readFileSync } from 'node:fs';
// @ts-expect-error The application tsconfig omits Node builtin declarations.
import { createRequire } from 'node:module';
// @ts-expect-error The application tsconfig omits Node builtin declarations.
import { runInNewContext } from 'node:vm';
import { describe, expect, it } from 'vitest';

const launchUrl = new URL('../../automation/browser/launch.cjs', import.meta.url);
const source = readFileSync(launchUrl, 'utf8');
const localRequire = createRequire(launchUrl);

// Execute the real entrypoint and inspect the options passed across the Playwright
// boundary. Removing a switch from args alone cannot enable Playwright's sandbox.
function launchOptions(env: Record<string, string>) {
  let options: {
    channel?: string;
    executablePath?: string;
    chromiumSandbox?: boolean;
    args: string[];
  } | undefined;
  const runtimeEnv = { HOME: '/tmp/lag-test', ...env };
  const targetModule = localRequire('./lib/browser-target.cjs') as typeof import('../../automation/browser/lib/browser-target.cjs');
  runInNewContext(source, {
    console: { log: () => {}, error: () => {} },
    require: (specifier: string) => {
      if (specifier === '@playwright/test') {
        return {
          chromium: {
            launchPersistentContext: (_profile: string, value: typeof options) => {
              options = value;
              return new Promise(() => {});
            },
          },
        };
      }
      if (specifier === './lib/browser-target.cjs') {
        return {
          ...targetModule,
          resolveBrowserTarget: (opts?: Record<string, unknown>) =>
            targetModule.resolveBrowserTarget({ env: runtimeEnv, ...opts }),
        };
      }
      return localRequire(specifier);
    },
    process: { env: runtimeEnv, argv: ['node', 'launch.cjs', '--headless'] },
  });
  return options!;
}

describe('NotebookLM browser sandbox', () => {
  it('explicitly enables the sandbox at the Playwright boundary by default', () => {
    const options = launchOptions({});
    expect(options.chromiumSandbox).toBe(true);
    expect(options.args).not.toContain('--no-sandbox');
  });
  it('disables the sandbox only with the documented opt-in value', () => {
    expect(launchOptions({ LAG_NO_SANDBOX: '1' }).chromiumSandbox).toBe(false);
    expect(launchOptions({ LAG_NO_SANDBOX: '0' }).chromiumSandbox).toBe(true);
    expect(launchOptions({ LAG_NO_SANDBOX: 'false' }).chromiumSandbox).toBe(true);
  });
  it('supports explicit isolated channel and executablePath overrides', () => {
    const beta = launchOptions({ LAG_BROWSER_CHANNEL: 'chrome-beta' });
    expect(beta.channel).toBe('chrome-beta');
    expect(beta.executablePath).toBeUndefined();

    const custom = launchOptions({
      LAG_CHROME_PATH: '/Applications/Google Chrome Beta.app/Contents/MacOS/Google Chrome Beta',
    });
    expect(custom.executablePath).toBe(
      '/Applications/Google Chrome Beta.app/Contents/MacOS/Google Chrome Beta',
    );
    expect(custom.channel).toBeUndefined();
  });
});
