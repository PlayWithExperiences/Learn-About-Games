// Offline regressions for the 2026-12-24 chat-answer counting failure.
// No server, browser, account or network is used: Runtime.evaluate expressions run
// against a local DOM fixture, like tests/lib/notebooklm-isolate-dom.test.cjs.
import { readFileSync } from 'node:fs';
import path from 'node:path';
import vm from 'node:vm';
import { createRequire } from 'node:module';
import { fileURLToPath } from 'node:url';
import assert from 'node:assert/strict';
import { test } from 'node:test';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const BROWSER = path.join(ROOT, 'automation/browser');
const requireHere = createRequire(import.meta.url);
const { ANSWER_SELECTOR } = requireHere(path.join(BROWSER, 'lib/chat-answers.cjs'));

async function extractFixture(answers, { minCount, minLength, timeoutSec = 60 }) {
  const scriptPath = path.join(BROWSER, 'nblm-extract-answer.cjs');
  const script = readFileSync(scriptPath, 'utf8');
  const elements = answers.map((text) => ({
    innerText: text,
    querySelectorAll: () => [],
  }));
  const pageContext = vm.createContext({
    document: {
      querySelectorAll(selector) {
        // Both the new shared selector and the old broad [class*=message-content] get
        // the same candidates; the old content filter inside the expression still rejects
        // a short reply that omits 来源边界, so this exercises the actual regression.
        if (selector.includes('message-content')) return elements;
        return [];
      },
    },
  });

  let clock = 0;
  let settled = false;
  let resolveExit;
  const done = new Promise((resolve) => { resolveExit = resolve; });
  const logs = [];
  const written = [];
  class FixtureExit extends Error {}
  class FixtureWebSocket {
    constructor() {
      this.listeners = new Map();
      queueMicrotask(() => this.emit('open', {}));
    }
    addEventListener(event, listener) {
      const listeners = this.listeners.get(event) || [];
      listeners.push(listener);
      this.listeners.set(event, listeners);
    }
    emit(event, data) {
      for (const listener of this.listeners.get(event) || []) listener(data);
    }
    send(raw) {
      const request = JSON.parse(raw);
      assert.equal(request.method, 'Runtime.evaluate');
      let result;
      try {
        result = { result: { value: vm.runInContext(request.params.expression, pageContext, { timeout: 1000 }) } };
      } catch (error) {
        result = { exceptionDetails: { text: error.message } };
      }
      queueMicrotask(() => this.emit('message', { data: JSON.stringify({ id: request.id, result }) }));
    }
    close() {}
  }
  const scriptRequire = createRequire(scriptPath);
  let sandbox;
  sandbox = {
    console: {
      log: (...parts) => logs.push(parts.join(' ')),
      error: (...parts) => logs.push(parts.join(' ')),
    },
    process: {
      env: { LAG_CDP_PORT: 'fixture-only' },
      argv: ['node', scriptPath, 'fixture-out.txt', `--min-count=${minCount}`, `--min-length=${minLength}`,
        `--timeout-sec=${timeoutSec}`],
      exit(code) {
        if (!settled) {
          settled = true;
          resolveExit({ code, logs, written });
        }
        throw new FixtureExit('fixture exit');
      },
    },
    fetch: async () => ({
      json: async () => [{ type: 'page', url: 'https://notebook.google.com/fixture', webSocketDebuggerUrl: 'fixture-only' }],
    }),
    WebSocket: FixtureWebSocket,
    Date: { now: () => clock },
    setTimeout(callback, delay) {
      // Advance only the 5 s extraction poll. WebSocket/CDP timeouts never fire in this
      // offline fixture; the host watchdog catches a hung test instead.
      if (delay === 5000) {
        clock += delay;
        queueMicrotask(callback);
      }
      return 0;
    },
    clearTimeout() {},
    Buffer,
    require(specifier) {
      if (specifier === './lib/exit.cjs') {
        return { exitNow: (code = 0) => sandbox.process.exit(code) };
      }
      if (specifier === 'fs') return { writeFileSync: (file, text) => written.push({ file, text }) };
      return scriptRequire(specifier);
    },
  };
  const context = vm.createContext(sandbox);
  const execution = vm.runInContext(script, context, { filename: scriptPath, timeout: 1000 });
  execution.catch((error) => { if (!(error instanceof FixtureExit)) resolveExit({ error }); });
  let watchdog;
  try {
    const result = await Promise.race([
      done,
      new Promise((_, reject) => { watchdog = setTimeout(() => reject(new Error('fixture timed out')), 3000); }),
    ]);
    if (result.error) throw result.error;
    return result;
  } finally {
    clearTimeout(watchdog);
  }
}

test('shared selector counts assistant cards and excludes user prompts', () => {
  assert.ok(ANSWER_SELECTOR.includes('message-content'));
  assert.ok(ANSWER_SELECTOR.includes('to-user-message-inner-content'));
  const matches = (cls) => cls.includes('message-content') && cls.includes('to-user-message-inner-content');
  assert.equal(matches('mat-mdc-card-content message-content to-user-message-inner-content'), true);
  assert.equal(matches('mat-mdc-card-content from-user-message-inner-content message-content'), false);
});

test('ask and extract use the shared assistant selector instead of the old content filter', () => {
  const ask = readFileSync(path.join(BROWSER, 'nblm-ask.cjs'), 'utf8');
  const extract = readFileSync(path.join(BROWSER, 'nblm-extract-answer.cjs'), 'utf8');
  for (const source of [ask, extract]) {
    assert.match(source, /require\('\.\/lib\/chat-answers\.cjs'\)/);
    assert.match(source, /ANSWER_SELECTOR/);
  }
  // The old summary-only predicate missed a real 1,344-char Fallout verification reply.
  assert.doesNotMatch(ask, /includes\('来源边界'\)/);
  assert.doesNotMatch(extract, /includes\('来源边界'\)/);
});

test('a short verification reply without 来源边界 is counted and extracted', async () => {
  const summary = `来源边界：模拟长摘要 ${'内容'.repeat(450)}`;
  const result = await extractFixture(
    [summary, summary, '是的，来源明确提到了 Fallout。原句：“Fallout New Vegas”。'],
    { minCount: 3, minLength: 1 },
  );
  assert.equal(result.code, 0, result.logs.join('\n'));
  assert.match(result.logs.join('\n'), /ANSWERS: 3/);
  assert.equal(result.written.length, 1);
  assert.match(result.written[0].text, /Fallout/);
  assert.equal(result.written[0].text.includes('来源边界'), false);
});

test('summary extraction still enforces the default long-answer floor', async () => {
  const result = await extractFixture(['短回复'], { minCount: 1, minLength: 800, timeoutSec: 5 });
  assert.equal(result.code, 1);
  assert.match(result.logs.join('\n'), /EXTRACT_FAIL: empty or shorter than 800 chars/);
});
