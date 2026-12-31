// Resolve the Chrome channel / binary used by NotebookLM automation.
//
// Why this exists (2026-12-31): on macOS, launching /Applications/Google Chrome.app
// registers with LaunchServices under CFBundleIdentifier `com.google.Chrome`. Even with
// a dedicated `--user-data-dir`, if the user's daily Chrome is closed, clicking Google
// Chrome in the Dock or opening an external link activates the running automation
// instance and lands the user inside the isolated NotebookLM profile (no extensions,
// no sync, wrong shortcuts). Using a separate Chrome channel (Google Chrome Beta ->
// `com.google.Chrome.beta`, Canary, or Dev) isolates the macOS app identity completely
// while preserving genuine Google Chrome compatibility and forward-compatible profiles.
const fs = require('fs');
const path = require('path');

const MAC_PRIMARY_CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const MAC_ISOLATED_CHROME_TARGETS = Object.freeze([
  {
    channel: 'chrome-beta',
    binaryPath: '/Applications/Google Chrome Beta.app/Contents/MacOS/Google Chrome Beta',
  },
  {
    channel: 'chrome-canary',
    binaryPath: '/Applications/Google Chrome Canary.app/Contents/MacOS/Google Chrome Canary',
  },
  {
    channel: 'chrome-dev',
    binaryPath: '/Applications/Google Chrome Dev.app/Contents/MacOS/Google Chrome Dev',
  },
]);

function isPrimaryMacChrome(binaryPath) {
  if (!binaryPath) return false;
  return path.resolve(binaryPath) === MAC_PRIMARY_CHROME;
}

function macBinaryForChannel(channel, platform) {
  if (platform !== 'darwin') return null;
  if (channel === 'chrome') return MAC_PRIMARY_CHROME;
  const hit = MAC_ISOLATED_CHROME_TARGETS.find((entry) => entry.channel === channel);
  return hit ? hit.binaryPath : null;
}

function resolveBrowserTarget({
  env = process.env,
  platform = process.platform,
  existsSync = fs.existsSync,
} = {}) {
  const explicitPath = String(env.LAG_CHROME_PATH || '').trim();
  if (explicitPath) {
    return {
      mode: 'executablePath',
      channel: undefined,
      executablePath: explicitPath,
      binaryPath: explicitPath,
      launchOptions: { executablePath: explicitPath },
      label: `executablePath=${explicitPath}`,
      isolated: platform !== 'darwin' || !isPrimaryMacChrome(explicitPath),
    };
  }

  const explicitChannel = String(env.LAG_BROWSER_CHANNEL || '').trim();
  if (explicitChannel) {
    if (explicitChannel === 'chromium' || explicitChannel === 'bundled') {
      return {
        mode: 'bundled',
        channel: undefined,
        executablePath: undefined,
        binaryPath: null,
        launchOptions: {},
        label: 'bundled-chromium',
        isolated: true,
      };
    }
    return {
      mode: 'channel',
      channel: explicitChannel,
      executablePath: undefined,
      binaryPath: macBinaryForChannel(explicitChannel, platform),
      launchOptions: { channel: explicitChannel },
      label: `channel=${explicitChannel}`,
      isolated: platform !== 'darwin' || explicitChannel !== 'chrome',
    };
  }

  if (platform === 'darwin') {
    for (const entry of MAC_ISOLATED_CHROME_TARGETS) {
      if (existsSync(entry.binaryPath)) {
        return {
          mode: 'channel',
          channel: entry.channel,
          executablePath: undefined,
          binaryPath: entry.binaryPath,
          launchOptions: { channel: entry.channel },
          label: `channel=${entry.channel}`,
          isolated: true,
        };
      }
    }
    return {
      mode: 'channel',
      channel: 'chrome',
      executablePath: undefined,
      binaryPath: MAC_PRIMARY_CHROME,
      launchOptions: { channel: 'chrome' },
      label: 'channel=chrome',
      isolated: false,
    };
  }

  return {
    mode: 'channel',
    channel: 'chrome',
    executablePath: undefined,
    binaryPath: null,
    launchOptions: { channel: 'chrome' },
    label: 'channel=chrome',
    isolated: true,
  };
}

function resolveRasterChromeBinary({
  env = process.env,
  platform = process.platform,
  existsSync = fs.existsSync,
} = {}) {
  const target = resolveBrowserTarget({ env, platform, existsSync });
  if (target.binaryPath && (target.mode === 'executablePath' || existsSync(target.binaryPath))) {
    return target.binaryPath;
  }
  if (platform === 'darwin') {
    for (const entry of MAC_ISOLATED_CHROME_TARGETS) {
      if (existsSync(entry.binaryPath)) return entry.binaryPath;
    }
    return MAC_PRIMARY_CHROME;
  }
  return target.binaryPath || 'google-chrome';
}

module.exports = {
  MAC_PRIMARY_CHROME,
  MAC_ISOLATED_CHROME_TARGETS,
  resolveBrowserTarget,
  resolveRasterChromeBinary,
};
