// Execute the real CLI and its Runtime.evaluate expressions against a local DOM
// fixture. No server, browser, account, or network connection is used.
const { readFileSync } = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const assert = require('node:assert/strict');
const { test } = require('node:test');

const scriptPath = process.env.LAG_ISOLATE_TEST_SCRIPT
  || path.resolve(__dirname, '../../automation/browser/nblm-isolate-source.cjs');
const script = readFileSync(scriptPath, 'utf8');
const label = (name) => `选择“${name}”`;

async function isolate(rows, keep, { alias = '', beforeToggle, afterClick, dryRun = false } = {}) {
  const clicks = [];
  const logs = [];
  let clock = 0;
  let settled = false;
  let resolveExit;
  let rejectExit;
  const done = new Promise((resolve, reject) => { resolveExit = resolve; rejectExit = reject; });
  class FixtureExit extends Error {}
  const fixture = {
    boxes: [],
    clicks,
    replace(id, replacement) {
      const index = this.boxes.findIndex((box) => box.id === id);
      assert.notEqual(index, -1);
      this.boxes[index] = makeBox(replacement);
    },
  };
  function makeBox({ id, name, checked = true }) {
    const box = {
      id, name, checked,
      getAttribute(attribute) {
        assert.equal(attribute, 'aria-label');
        return label(this.name);
      },
      closest(selector) {
        assert.equal(selector, 'label');
        return { click: () => {
          box.checked = !box.checked;
          clicks.push({ id: box.id, checked: box.checked });
          afterClick?.(fixture, box);
        } };
      },
    };
    return box;
  }
  fixture.boxes = rows.map(makeBox);
  const pageContext = vm.createContext({
    document: {
      querySelectorAll(selector) {
        assert.equal(selector, 'input[type=checkbox]');
        return [...fixture.boxes];
      },
    },
  });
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
      const expression = request.params.expression;
      if (expression.includes('clickable.click()')) beforeToggle?.(fixture);
      let result;
      try {
        const value = vm.runInContext(expression, pageContext, { timeout: 1000 });
        result = { result: { value } };
      } catch (error) {
        result = { exceptionDetails: { text: error.message } };
      }
      queueMicrotask(() => this.emit('message', {
        data: JSON.stringify({ id: request.id, result }),
      }));
    }
    close() {}
  }
  const sandbox = {
    process: {
      env: { LAG_CDP_PORT: 'fixture-only' },
      argv: ['node', scriptPath, keep, '--settle-ms=1', ...(alias ? [`--keep-alias=${alias}`] : []), ...(dryRun ? ['--dry-run'] : [])],
      exit(code) {
        if (!settled) {
          settled = true;
          resolveExit({ code, clicks, logs, rows: fixture.boxes.map(({ id, name, checked }) => ({ id, name, checked })) });
        }
        throw new FixtureExit('fixture exit');
      },
    },
    fetch: async (url) => {
      assert.equal(url, 'http://127.0.0.1:fixture-only/json/list');
      return { json: async () => [{ type: 'page', url: 'https://notebook.google.com/fixture', webSocketDebuggerUrl: 'fixture-only' }] };
    },
    WebSocket: FixtureWebSocket,
    Date: { now: () => clock },
    setTimeout(callback, delay) {
      // CDP/open timeouts never run; ordinary settle/readiness sleeps advance a
      // controlled clock. The host's watchdog below still catches a hung test.
      if (delay < 15000) queueMicrotask(() => { clock += delay; callback(); });
      return 0;
    },
    clearTimeout() {},
    console: {
      log: (...parts) => { if (!settled) logs.push(parts.join(' ')); },
      error: (...parts) => { if (!settled) logs.push(parts.join(' ')); },
    },
    Buffer,
  };
  // The probes terminate through the shared write-then-exit helper. This offline fixture has
  // no module system, so resolve that one specifier to the fixture's own exit (2026-12-11);
  // anything else is a real dependency the fixture cannot honour and must stay an error.
  sandbox.require = (specifier) => {
    if (specifier === './lib/exit.cjs') return { exitNow: (code = 0) => sandbox.process.exit(code) };
    if (specifier === './lib/cdp-timeout.cjs') return { DEFAULT_CDP_COMMAND_TIMEOUT_MS: 240000 };
    throw new Error(`offline fixture cannot require ${specifier}`);
  };
  const context = vm.createContext(sandbox);
  const execution = vm.runInContext(script, context, { filename: scriptPath, timeout: 1000 });
  execution.catch((error) => { if (!(error instanceof FixtureExit)) rejectExit(error); });
  let watchdog;
  try {
    return await Promise.race([
      done,
      new Promise((_, reject) => { watchdog = setTimeout(() => reject(new Error('fixture timed out')), 2000); }),
    ]);
  } finally {
    clearTimeout(watchdog);
  }
}

const source = (id, name, checked = true) => ({ id, name, checked });
function assertIsolated(result, target = 'target') {
  assert.equal(result.code, 0, result.logs.join('\n'));
  assert.deepEqual(result.rows.filter((row) => row.checked).map((row) => row.id), [target]);
}

test('deselects both same-title non-targets without switching either back on', async () => {
  const result = await isolate([
    source('target', 'Target lecture'),
    source('duplicate-a', 'Designing Great UX into Your Game Board and Pieces'),
    source('duplicate-b', 'Designing Great UX into Your Game Board and Pieces'),
  ], 'Target lecture');
  assertIsolated(result);
  assert.deepEqual(result.clicks, [{ id: 'duplicate-a', checked: false }, { id: 'duplicate-b', checked: false }]);
});

test('skips an unchecked same-title sibling when deselecting the checked one', async () => {
  const result = await isolate([
    source('target', 'Target lecture'), source('duplicate-a', 'Other lecture', false), source('duplicate-b', 'Other lecture'),
  ], 'Target lecture');
  assertIsolated(result);
  assert.deepEqual(result.clicks, [{ id: 'duplicate-b', checked: false }]);
});

test('switches on the unique target after clearing same-title non-targets', async () => {
  const result = await isolate([
    source('duplicate-a', 'Other lecture'), source('target', 'Target lecture', false), source('duplicate-b', 'Other lecture'),
  ], 'Target lecture');
  assertIsolated(result);
  assert.equal(result.clicks.at(-1).id, 'target');
  assert.equal(result.clicks.at(-1).checked, true);
});

test('refuses duplicate target titles without any click', async () => {
  const result = await isolate([
    source('target-a', 'Target lecture'), source('other', 'Other lecture'), source('target-b', 'Target lecture', false),
  ], 'Target lecture');
  assert.equal(result.code, 1);
  assert.deepEqual(result.clicks, []);
  assert.match(result.logs.join('\n'), /matched 2 sources/);
});

test('refuses a primary/alias collision without any click', async () => {
  const result = await isolate([
    source('target', 'https://www.youtube.com/watch?v=DkT6oJLDXgE'), source('other', 'Resolved lecture'),
  ], 'DkT6oJLDXgE', { alias: 'Resolved lecture' });
  assert.equal(result.code, 1);
  assert.deepEqual(result.clicks, []);
});

test('re-reads reordered duplicate rows before each toggle', async () => {
  const result = await isolate([
    source('target', 'Target lecture'), source('duplicate-a', 'Other lecture'), source('duplicate-b', 'Other lecture'),
  ], 'Target lecture', { beforeToggle: (fixture) => fixture.boxes.reverse() });
  assertIsolated(result);
  assert.equal(result.clicks.length, 2);
  assert.ok(result.clicks.every((click) => !click.checked && click.id !== 'target'));
});

test('re-reads a replaced non-target node instead of retaining a cached node/index', async () => {
  let replaced = false;
  const result = await isolate([
    source('target', 'Target lecture'), source('other', 'Other lecture'),
  ], 'Target lecture', { beforeToggle: (fixture) => {
    if (!replaced) {
      fixture.replace('other', source('replacement', 'Other lecture'));
      replaced = true;
    }
  } });
  assertIsolated(result);
  assert.deepEqual(result.clicks, [{ id: 'replacement', checked: false }]);
});

test('does not switch a source back on if its checked state changed after the read', async () => {
  let changed = false;
  const result = await isolate([
    source('target', 'Target lecture'), source('other', 'Other lecture'),
  ], 'Target lecture', { beforeToggle: (fixture) => {
    if (!changed) { fixture.boxes.find((box) => box.id === 'other').checked = false; changed = true; }
  } });
  assertIsolated(result);
  assert.deepEqual(result.clicks, []);
});

test('refuses a target that disappears between the read and toggle, before any click', async () => {
  const result = await isolate([
    source('target', 'Target lecture'), source('other', 'Other lecture'),
  ], 'Target lecture', { beforeToggle: (fixture) => {
    fixture.boxes = fixture.boxes.filter((box) => box.id !== 'target');
  } });
  assert.equal(result.code, 1);
  assert.deepEqual(result.clicks, []);
});

test('stops making changes after the target disappears during isolation', async () => {
  const result = await isolate([
    source('target', 'Target lecture'), source('other-a', 'Lecture A'), source('other-b', 'Lecture B'),
  ], 'Target lecture', { afterClick: (fixture) => {
    fixture.boxes = fixture.boxes.filter((box) => box.id !== 'target');
  } });
  assert.equal(result.code, 1);
  assert.deepEqual(result.clicks, [{ id: 'other-a', checked: false }]);
});

test('keeps an exact metadata alias when the URL placeholder resolves mid-run', async () => {
  let resolved = false;
  const result = await isolate([
    source('target', 'https://www.youtube.com/watch?v=DkT6oJLDXgE'),
    source('other-a', 'Other lecture'), source('other-b', 'Other lecture'),
  ], 'DkT6oJLDXgE', { alias: 'Resolved lecture', beforeToggle: (fixture) => {
    if (!resolved) { fixture.boxes.find((box) => box.id === 'target').name = 'Resolved lecture'; resolved = true; }
  } });
  assertIsolated(result);
  assert.ok(result.clicks.every((click) => click.id !== 'target'));
});

test('stops before the next change when metadata creates ambiguous target titles', async () => {
  const result = await isolate([
    source('target', 'https://www.youtube.com/watch?v=DkT6oJLDXgE'),
    source('other-a', 'Lecture A'), source('other-b', 'Lecture B'), source('other-c', 'Lecture C'),
  ], 'DkT6oJLDXgE', { alias: 'Resolved lecture', afterClick: (fixture) => {
    fixture.boxes.find((box) => box.id === 'target').name = 'Resolved lecture';
    fixture.boxes.find((box) => box.id === 'other-b').name = 'Resolved lecture';
  } });
  assert.equal(result.code, 1);
  assert.deepEqual(result.clicks, [{ id: 'other-a', checked: false }]);
});

test('rechecks alias ambiguity before switching the target on', async () => {
  const result = await isolate([
    source('target', 'Target lecture', false), source('other', 'Other lecture', false),
  ], 'Target lecture', { alias: 'Resolved lecture', beforeToggle: (fixture) => {
    fixture.boxes.find((box) => box.id === 'other').name = 'Resolved lecture';
  } });
  assert.equal(result.code, 1);
  assert.deepEqual(result.clicks, []);
});

test('refuses a prefix fragment instead of guessing the target', async () => {
  const result = await isolate([
    source('target', 'Target lecture part 1'), source('other', 'Target lecture part 2'),
  ], 'Target lecture');
  assert.equal(result.code, 1);
  assert.deepEqual(result.clicks, []);
});


test('retains the Owner dry-run without changing any source', async () => {
  const result = await isolate([source('target', 'Target lecture', false), source('other', 'Other lecture')],
    'Target lecture', { dryRun: true });
  assert.equal(result.code, 0);
  assert.deepEqual(result.clicks, []);
  assert.match(result.logs.join('\n'), /DRY_RUN_ONLY/);
  assert.deepEqual(result.rows.filter(row => row.checked).map(row => row.id), ['other']);
});

test('retains cleanup when a known-target panel ignores three deselect clicks', async () => {
  let ignored = 0;
  const result = await isolate([source('target', 'Target lecture'), source('other', 'Other lecture')],
    'Target lecture', { afterClick: (_fixture, box) => {
      if (box.id === 'other' && ignored++ < 3) box.checked = true;
    } });
  assert.equal(result.code, 1);
  assert.match(result.logs.join('\n'), /panel ignored 3 consecutive/);
  assert.match(result.logs.join('\n'), /CLEANUP: cleared 2 .* still checked 0/);
  assert.deepEqual(result.rows.filter(row => row.checked), []);
  assert.ok(result.clicks.every(click => click.checked === false));
});
