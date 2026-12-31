// Regression guard for 2026-12-31: NotebookLM automation must prefer an isolated Chrome
// channel on macOS (e.g. Chrome Beta -> com.google.Chrome.beta) so Dock clicks on daily
// Google Chrome never hijack into the automation profile.
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { createRequire } from 'node:module';
import path from 'node:path';
import test from 'node:test';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const BROWSER_DIR = path.join(ROOT, 'automation/browser');
const require = createRequire(import.meta.url);
const {
  MAC_PRIMARY_CHROME,
  MAC_ISOLATED_CHROME_TARGETS,
  resolveBrowserTarget,
  resolveRasterChromeBinary,
} = require(path.join(BROWSER_DIR, 'lib/browser-target.cjs'));

const BETA_BIN = MAC_ISOLATED_CHROME_TARGETS[0].binaryPath;
const CANARY_BIN = MAC_ISOLATED_CHROME_TARGETS[1].binaryPath;
const DEV_BIN = MAC_ISOLATED_CHROME_TARGETS[2].binaryPath;

test('macOS prefers Chrome Beta, then Canary, then Dev before falling back to primary Chrome', () => {
  const beta = resolveBrowserTarget({
    env: {},
    platform: 'darwin',
    existsSync: (p) => p === BETA_BIN || p === CANARY_BIN || p === MAC_PRIMARY_CHROME,
  });
  assert.equal(beta.channel, 'chrome-beta');
  assert.deepEqual(beta.launchOptions, { channel: 'chrome-beta' });
  assert.equal(beta.binaryPath, BETA_BIN);
  assert.equal(beta.isolated, true);

  const canary = resolveBrowserTarget({
    env: {},
    platform: 'darwin',
    existsSync: (p) => p === CANARY_BIN || p === DEV_BIN,
  });
  assert.equal(canary.channel, 'chrome-canary');
  assert.equal(canary.isolated, true);

  const dev = resolveBrowserTarget({
    env: {},
    platform: 'darwin',
    existsSync: (p) => p === DEV_BIN,
  });
  assert.equal(dev.channel, 'chrome-dev');
  assert.equal(dev.isolated, true);

  const fallback = resolveBrowserTarget({
    env: {},
    platform: 'darwin',
    existsSync: () => false,
  });
  assert.equal(fallback.channel, 'chrome');
  assert.equal(fallback.isolated, false);
});

test('explicit LAG_CHROME_PATH and LAG_BROWSER_CHANNEL overrides take precedence', () => {
  const explicitPath = resolveBrowserTarget({
    env: { LAG_CHROME_PATH: '/custom/ChromeForTesting', LAG_BROWSER_CHANNEL: 'chrome' },
    platform: 'darwin',
    existsSync: () => false,
  });
  assert.deepEqual(explicitPath.launchOptions, { executablePath: '/custom/ChromeForTesting' });
  assert.equal(explicitPath.isolated, true);

  const explicitPrimary = resolveBrowserTarget({
    env: { LAG_CHROME_PATH: MAC_PRIMARY_CHROME },
    platform: 'darwin',
    existsSync: () => true,
  });
  assert.equal(explicitPrimary.isolated, false);

  const explicitBundled = resolveBrowserTarget({
    env: { LAG_BROWSER_CHANNEL: 'chromium' },
    platform: 'darwin',
    existsSync: () => true,
  });
  assert.deepEqual(explicitBundled.launchOptions, {});
  assert.equal(explicitBundled.isolated, true);

  const linuxDefault = resolveBrowserTarget({
    env: {},
    platform: 'linux',
    existsSync: () => false,
  });
  assert.deepEqual(linuxDefault.launchOptions, { channel: 'chrome' });
  assert.equal(linuxDefault.isolated, true);
});

test('resolveRasterChromeBinary picks isolated macOS Chrome when installed', () => {
  assert.equal(
    resolveRasterChromeBinary({ env: {}, platform: 'darwin', existsSync: (p) => p === BETA_BIN }),
    BETA_BIN,
  );
  assert.equal(
    resolveRasterChromeBinary({ env: {}, platform: 'darwin', existsSync: () => false }),
    MAC_PRIMARY_CHROME,
  );
  assert.equal(
    resolveRasterChromeBinary({
      env: { LAG_CHROME_PATH: '/custom/chrome' },
      platform: 'darwin',
      existsSync: () => false,
    }),
    '/custom/chrome',
  );
});

test('launch.cjs and nblm-export-mindmap.cjs delegate to browser-target.cjs and isolate raster profiles', () => {
  const launchSrc = readFileSync(path.join(BROWSER_DIR, 'launch.cjs'), 'utf8');
  assert.match(launchSrc, /require\(['"]\.\/lib\/browser-target\.cjs['"]\)/);
  assert.doesNotMatch(launchSrc, /channel:\s*['"]chrome['"]/);

  const mindmapSrc = readFileSync(path.join(BROWSER_DIR, 'nblm-export-mindmap.cjs'), 'utf8');
  assert.match(mindmapSrc, /require\(['"]\.\/lib\/browser-target\.cjs['"]\)/);
  assert.match(mindmapSrc, /resolveRasterChromeBinary\(\)/);
  assert.doesNotMatch(mindmapSrc, /\/Applications\/Google Chrome\.app\/Contents\/MacOS\/Google Chrome/);
  assert.match(mindmapSrc, /--user-data-dir=\$\{rasterProfile\}/);
});
