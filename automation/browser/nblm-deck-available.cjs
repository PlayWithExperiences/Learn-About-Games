// Check whether NotebookLM will generate a slide deck RIGHT NOW, without consuming a
// claim or any quota.
//
// Why: a deck is one of the three required artifacts. When the feature is capacity
// throttled the dialog still opens and looks normal, but the immediate-generate button
// is gone and it only offers a multi-hour queue. Discovering that AFTER claiming wastes
// one of the ten daily claims on an item that cannot possibly finish (observed
// 2026-09-13, where two claims were spent this way).
//
// Exit codes: 0 = available, 3 = throttled, 1 = could not determine (treated as blocked).
// Prints JSON: {"available":bool,"reason":str,"generateButtons":n}
const { exitNow } = require('./lib/exit.cjs');
const { DEFAULT_CDP_COMMAND_TIMEOUT_MS } = require('./lib/cdp-timeout.cjs');
const port = process.env.LAG_CDP_PORT || '9222';

(async () => {
  const list = await (await fetch(`http://127.0.0.1:${port}/json/list`)).json();
  const page = list.find((t) => t.type === 'page' && t.url.includes('notebook.google.com'));
  if (!page) { console.error(JSON.stringify({ available: false, reason: 'no notebook page target' })); exitNow(1); }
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

  try {
    const r = await send('Runtime.evaluate', {
      returnByValue: true,
      awaitPromise: true,
      expression: `(async () => {
        const txt = (el) => (el && el.textContent || '').replace(/\\s+/g,' ').trim();
        // A freshly rotated notebook has zero sources. On that empty state the slides
        // create control does not open a generation dialog; clicking it starts a chat
        // turn ("生成演示文稿") instead (observed 2026-12-30). The gate therefore cannot
        // judge throttling before the first source is imported, and probing would add
        // chat noise. Defer instead: the runner re-probes if slide submission fails, so
        // a real throttle is still classified from UI evidence.
        const emptyBody = (document.body && document.body.innerText) || '';
        const visibleSourceBoxes = [...document.querySelectorAll('[role=checkbox], input[type=checkbox]')]
          .filter(el => { const r = el.getBoundingClientRect(); return r.width > 0 && r.height > 0; }).length;
        if (visibleSourceBoxes === 0 && /(^|\\n)\\s*0\\s*个来源\\s*(\\n|$)/.test(emptyBody)) {
          return { available: true, deferred: true, reason: 'empty notebook: deck gate deferred until the source is imported', generateButtons: 0 };
        }
        const findBtn = () => [...document.querySelectorAll('button,[role=button]')]
          .find(b => txt(b).includes('演示文稿') && /create-artifact/.test((b.className||'').toString()));
        // ensure list mode; a viewer left open hides the create buttons
        const back = [...document.querySelectorAll('button,[role=button]')]
          .find(b => /关闭网页查看器/.test(b.getAttribute('aria-label') || ''));
        if (back) { back.click(); await new Promise(r => setTimeout(r, 2500)); }
        // The Studio panel re-renders asynchronously after a viewer closes, so poll
        // instead of sampling once. Sampling once reported "slides create button not
        // reachable" on 2026-09-14 immediately after a successful export, even though
        // the feature was offered seconds later — a false negative that would stop a
        // batch for the wrong reason.
        let btn = findBtn();
        for (let i = 0; i < 20 && !btn; i++) {
          await new Promise(r => setTimeout(r, 1500));
          btn = findBtn();
        }
        if (!btn) {
          const x = [...document.querySelectorAll('button,[role=button]')]
            .find(b => /^(关闭|close)$/i.test((b.getAttribute('aria-label')||'').trim()));
          if (x) { x.click(); await new Promise(r => setTimeout(r, 2500)); }
          for (let i = 0; i < 10 && !btn; i++) {
            await new Promise(r => setTimeout(r, 1500));
            btn = findBtn();
          }
        }
        if (!btn) return { available: false, reason: 'slides create button not reachable', generateButtons: -1 };
        const visibleDialog = () => [...document.querySelectorAll('[role=dialog]')]
          .filter(d => d.getBoundingClientRect().width > 0).pop();
        // The first click after a fresh page load can land on a not-yet-hydrated button and
        // open nothing (2026-11-28: this blocked every claim on a freshly rotated notebook,
        // while the same dialog opened fine a few minutes later). A second click spends no
        // quota — the probe only opens and closes the dialog — but a throttled deck still
        // reports its own wording below, so this cannot mask a real block.
        btn.click();
        let dlg = visibleDialog();
        for (let i = 0; i < 4 && !dlg; i++) {
          await new Promise(r => setTimeout(r, 1500));
          dlg = visibleDialog();
        }
        if (!dlg) {
          const again = findBtn();
          if (again) again.click();
          for (let i = 0; i < 6 && !dlg; i++) {
            await new Promise(r => setTimeout(r, 1500));
            dlg = visibleDialog();
          }
        }
        if (!dlg) return { available: false, reason: 'slides dialog did not open', generateButtons: -1 };
        const text = txt(dlg);
        const n = [...document.querySelectorAll('button')].filter(b => /立即生成/.test(txt(b))).length;
        const throttled = /几小时后生成|升级可缩短等待时间/.test(text);
        const close = [...dlg.querySelectorAll('button')]
          .find(b => /关闭对话框|close/i.test((b.getAttribute('aria-label')||'') + txt(b)));
        if (close) close.click();
        await new Promise(r => setTimeout(r, 1500));
        if (throttled) return { available: false, reason: 'deck feature throttled: ' + (text.match(/此内容将在[^。]*。/)||[''])[0], generateButtons: n };
        if (n === 0) return { available: false, reason: 'no immediate-generate button in the slides dialog', generateButtons: 0 };
        return { available: true, reason: 'immediate generation offered', generateButtons: n };
      })()`,
    });
    const value = r.result.value || { available: false, reason: 'empty probe result' };
    console.log(JSON.stringify(value));
    ws.close();
    if (value.available) exitNow(0);
    exitNow(/throttled/.test(value.reason) ? 3 : 1);
  } catch (e) {
    console.log(JSON.stringify({ available: false, reason: 'probe failed: ' + e.message }));
    ws.close();
    exitNow(1);
  }
})().catch((e) => { console.error(JSON.stringify({ available: false, reason: e.message })); exitNow(1); });
