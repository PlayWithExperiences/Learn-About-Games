// Set the source selection used by a Studio generation dialog (or by chat) to exactly
// one source, then confirm.
//
// Why this exists: the 添加来源/来源 panel checkboxes are NOT what Studio generation
// uses. The generation dialog carries its own selector, defaults to 全选 (every source
// in the notebook), and silently produces an artifact "基于 N 个来源" — observed
// 2026-09-13, where the first HITMAN infographic started as "基于 2 个来源" and would
// have mixed in the previous candidate's lecture.
//
// Usage: LAG_CDP_PORT=9222 node nblm-set-sources.cjs "<title fragment to KEEP>"
const { exitNow } = require('./lib/exit.cjs');
const { DEFAULT_CDP_COMMAND_TIMEOUT_MS } = require('./lib/cdp-timeout.cjs');
const port = process.env.LAG_CDP_PORT || '9222';
const keep = process.argv[2];
if (!keep) {
  console.error('usage: node nblm-set-sources.cjs "<title fragment to keep>"');
  exitNow(2);
}

(async () => {
  const list = await (await fetch(`http://127.0.0.1:${port}/json/list`)).json();
  const page = list.find((t) => t.type === 'page' && t.url.includes('notebook.google.com'));
  if (!page) { console.error('NO_PAGE_TARGET'); exitNow(1); }
  const ws = new WebSocket(page.webSocketDebuggerUrl);
  await new Promise((res, rej) => {
    ws.addEventListener('open', res);
    ws.addEventListener('error', rej);
    setTimeout(() => rej(new Error('ws open timeout')), 15000);
  });

  let id = 0;
  const pending = new Map();
  const send = (method, params = {}, t = DEFAULT_CDP_COMMAND_TIMEOUT_MS) => new Promise((resolve, reject) => {
    const msgId = ++id;
    const timer = setTimeout(() => { pending.delete(msgId); reject(new Error('cdp timeout ' + method)); }, t);
    pending.set(msgId, { resolve, reject, timer });
    ws.send(JSON.stringify({ id: msgId, method, params }));
  });
  ws.addEventListener('message', (ev) => {
    let msg;
    try { msg = JSON.parse(typeof ev.data === 'string' ? ev.data : Buffer.from(ev.data).toString()); } catch { return; }
    if (msg.id && pending.has(msg.id)) {
      const p = pending.get(msg.id);
      pending.delete(msg.id);
      clearTimeout(p.timer);
      if (msg.error) p.reject(new Error(msg.error.message)); else p.resolve(msg.result);
    }
  });
  const evaluate = async (expression) => {
    const r = await send('Runtime.evaluate', { expression, returnByValue: true, awaitPromise: true });
    if (r.exceptionDetails) throw new Error('page eval failed: ' + (r.exceptionDetails.text || ''));
    return r.result.value;
  };

  // The video dialog has its own selector. A generic checkbox scan can see the
  // notebook's left panel and report a source the video dialog has not selected.
  const videoDialogOpen = await evaluate(`[...document.querySelectorAll('mat-dialog-container, [role="dialog"], .mat-mdc-dialog-container')]
    .some(dialog => dialog.getBoundingClientRect().width > 0 && /自定义视频概览|Customize Video Overview/i.test(dialog.textContent || ''))`);
  if (videoDialogOpen) {
    console.error('SET_SOURCES_FAIL: 先关闭视频概览对话框，再在来源面板隔离目标。重新打开后展开该对话框自己的来源选择器核对。');
    ws.close();
    exitNow(1);
  }

  // Position-addressed like the sibling isolate script: two imported copies of one lecture
  // share an aria-label, and a name-addressed `find` then toggles the same copy forever
  // (2026-12-04). The dialog selector must stay trustworthy because it decides grounding.
  const state = () => evaluate(`(() => {
    const boxes = [...document.querySelectorAll('input[type=checkbox]')]
      .filter(c => /^选择/.test(c.getAttribute('aria-label') || ''));
    return boxes.map((c, i) => ({ i, label: c.getAttribute('aria-label'), checked: c.checked }));
  })()`);

  // Clicks one specific checkbox; refuses when the box at that position changed identity.
  const clickBox = (index, label) => evaluate(`(() => {
    const boxes = [...document.querySelectorAll('input[type=checkbox]')]
      .filter(c => /^选择/.test(c.getAttribute('aria-label') || ''));
    const box = boxes[${index}];
    if (!box) return 'gone';
    if ((box.getAttribute('aria-label') || '') !== ${JSON.stringify(label)}) return 'label-mismatch';
    (box.closest('label') || box).click();
    return 'clicked';
  })()`);

  // aria-label form is 选择“<name>”, so strip the wrapper before comparing
  const nameOf = (label) => (label || '').replace(/^选择“/, '').replace(/”$/, '').trim();

  console.log('BEFORE:', JSON.stringify((await state()).map(s => (s.checked ? '+' : '-') + s.label.slice(0, 30))));
  if (process.argv.includes('--dry-run')) {
    console.log('TOTAL:', (await state()).length, '| DRY_RUN_ONLY');
    ws.close();
    return;
  }

  // The generation dialog has its own source selector and defaults to everything
  // selected, so this loop is what keeps an artifact grounded in one lecture.
  // The pass budget is derived from the observed box count: a fixed budget silently
  // runs out as the notebook grows (the sibling script's constant 6 failed on
  // 2026-09-14 with eight sources, after deselecting six of seven).
  const initialState = await state();
  const budget = initialState.filter((s) => s.checked).length + 4;
  console.log('PLAN: deselect up to', budget, 'of', initialState.length, 'boxes');

  let stuck = 0;
  let lastVictims = initialState.filter((s) => s.checked).length;
  for (let pass = 0; pass < budget; pass++) {
    const cur = await state();
    const victims = cur.filter((s) => s.checked && /^选择“/.test(s.label) && !nameOf(s.label).includes(keep));
    const allBox = cur.find((s) => /选择所有来源/.test(s.label));
    if (!victims.length && (!allBox || !allBox.checked)) break;
    const target = victims.length ? victims[victims.length - 1] : allBox;
    const res = await clickBox(target.i, target.label);
    await new Promise((r) => setTimeout(r, 1200));
    if (res !== 'clicked') continue;
    const left = (await state()).filter((s) => s.checked && /^选择“/.test(s.label)).length;
    if (left >= lastVictims) {
      stuck += 1;
      if (stuck >= 3) {
        console.error('SET_SOURCES_FAIL: dialog ignored ' + stuck + ' consecutive deselect clicks');
        await clearSelection();
        ws.close();
        exitNow(1);
      }
    } else {
      stuck = 0;
    }
    lastVictims = left;
  }

  // make sure the keeper is ON
  const cur = await state();
  const mine = cur.find((s) => nameOf(s.label).includes(keep));
  if (!mine) {
    console.error('SET_SOURCES_FAIL: no source matches "' + keep + '"');
    await clearSelection();
    ws.close();
    exitNow(1);
  }
  if (!mine.checked) {
    await clickBox(mine.i, mine.label);
    await new Promise((r) => setTimeout(r, 1200));
  }

  const after = await state();
  const checked = after.filter((s) => s.checked && /^选择“/.test(s.label));
  console.log('AFTER:', JSON.stringify(after.map(s => (s.checked ? '+' : '-') + s.label.slice(0, 30))));

  // confirm if a 确认 button is present (generation dialog flow)
  const confirmed = await evaluate(`(async () => {
    const t = (e) => (e && e.textContent || '').replace(/\\s+/g,' ').trim();
    const btn = [...document.querySelectorAll('button')].find(b => t(b) === '确认' && b.getBoundingClientRect().width > 0);
    if (!btn) return 'no-confirm-button';
    btn.click();
    await new Promise(r => setTimeout(r, 2500));
    return 'confirmed';
  })()`);
  console.log('CONFIRM:', confirmed);

  if (checked.length === 1 && nameOf(checked[0].label).includes(keep)) {
    console.log('SET_OK:', checked[0].label.slice(2));
    ws.close();
    exitNow(0);
  }
  console.error('SET_SOURCES_FAIL: ' + checked.length + ' source(s) still selected');
  await clearSelection();
  ws.close();
  exitNow(1);

  // Best effort: uncheck everything so a half-applied selection never becomes the dialog's
  // default for the next artifact.
  async function clearSelection() {
    try {
      for (let pass = 0; pass < 60; pass++) {
        const rows = await state();
        const victim = rows.filter((s) => s.checked && /^选择“/.test(s.label)).pop();
        if (!victim) break;
        const res = await clickBox(victim.i, victim.label);
        await new Promise((r) => setTimeout(r, 1200));
        if (res === 'gone') continue;
      }
      console.log('CLEANUP: checked now', (await state()).filter((s) => s.checked && /^选择“/.test(s.label)).length);
    } catch (error) {
      console.error('CLEANUP_FAIL:', error.message);
    }
  }
})().catch((e) => { console.error('SET_SOURCES_FAIL:', e.message); exitNow(1); });
