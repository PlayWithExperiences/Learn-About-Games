// Leave exactly one NotebookLM source selected, so every generated artifact is
// grounded in the current candidate only.
//
// Anti-drift rules baked in (learned 2026-09-10 when checkbox indices shifted
// mid-run): re-queries the DOM after every toggle instead of trusting a cached list,
// and verifies the final state by re-reading rather than assuming the clicks worked.
//
// Same-title cards are selected by their current checked state and exact label (2026-12-04). Two imported copies
// of the same lecture carry the same aria-label "选择“<title>”", so a name-addressed
// lookup returned the same DOM node on every pass: the loop unchecked that copy, the
// next read still showed the other copy checked under the same name, and the toggle
// flipped straight back. Eleven sources stayed selected, thirteen items failed with a
// claim spent, and every later item inherited the leftover selection. Each click now
// rechecks the unique target and picks only a still-checked non-target instance.
//
// Known-target failures also clean up before exit (best effort). Missing/ambiguous
// targets refuse further changes so cleanup cannot guess a source identity.
//
// Usage: LAG_CDP_PORT=9222 node nblm-isolate-source.cjs "<exact source name to KEEP>" [--keep-alias="<exact alternate name>"] [--settle-ms=3000] [--dry-run]
//
// --keep-alias covers the metadata-flip race (2026-09-27): a freshly imported card swaps
// its URL placeholder for the real YouTube title while the long deselect loop is still
// running, so the primary keep (often just the video id) stops matching mid-run. The alias
// is a second EXACT name — usually the catalog title — accepted on every pass alongside the
// primary keep. Exact-only is preserved: a fragment must never keep the wrong lecture.
//
// The pass budget is derived from the observed selection. It used to be the constant 6,
// which silently ran out once the production notebook grew past seven sources
// (2026-09-14 07:33: eight sources were selected, deselecting seven needed seven
// passes, so the loop stopped after six and left the target plus one other source
// selected, failing the whole item and costing a claim).
const { exitNow } = require('./lib/exit.cjs');
const { DEFAULT_CDP_COMMAND_TIMEOUT_MS } = require('./lib/cdp-timeout.cjs');
const port = process.env.LAG_CDP_PORT || '9222';
const keep = process.argv[2];
const aliasArg = process.argv.find((a) => a.startsWith('--keep-alias='));
const alias = aliasArg ? aliasArg.slice('--keep-alias='.length) : '';
// 3s default keeps a single toggle under ~3s; several sources take proportionally longer
// because each toggle is verified by re-reading the DOM.
const settleMs = Number((process.argv.find((a) => a.startsWith('--settle-ms=')) || '').split('=')[1] || 3000);
// Prints the current selection and the plan, then exits without clicking anything.
const dryRun = process.argv.includes('--dry-run');

if (!keep) {
  console.error('usage: node nblm-isolate-source.cjs "<exact source name to keep>" [--settle-ms=3000] [--dry-run]');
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

  // `i` is the checkbox's position in the filtered list. It is stable enough inside one
  // click because the click re-queries the same list and checks the label before acting.
  const state = () => evaluate(`(() => {
    const boxes = [...document.querySelectorAll('input[type=checkbox]')]
      .filter(c => /^选择“/.test(c.getAttribute('aria-label') || ''));
    return boxes.map((c, i) => ({ i, label: c.getAttribute('aria-label'), checked: c.checked }));
  })()`);

  // aria-label form is 选择“<name>”, so strip the wrapper to compare against the real name
  const nameOf = (label) => (label || '').replace(/^选择“/, '').replace(/”$/, '').trim();

  // A freshly imported link source carries its raw URL as the card name until metadata
  // resolves. The runner passes just the video id for that case — truncating the URL to a
  // prefix would collide across every unresolved source — so resolve the id against the
  // URL cards by exact video id. Matching stays exact; nothing here is a prefix match.
  const looksLikeVideoId = /^[A-Za-z0-9_-]{6,}$/.test(keep) && !/^https?:/i.test(keep);
  const videoIdOf = (name) => {
    const m = /(?:v=|youtu\.be\/|\/shorts\/|\/embed\/)([A-Za-z0-9_-]{6,})/.exec(name || '');
    return m ? m[1] : null;
  };

  // exact match only: a fragment would also match a neighbouring lecture whose title
  // shares a prefix, and then isolation would keep the wrong source. The alias is exact
  // for the same reason: it names one specific card, never a prefix.
  const matchesKeep = (s) => {
    const name = nameOf(s.label);
    if (name === keep) return true;
    if (alias && name === alias) return true;
    return looksLikeVideoId && videoIdOf(name) === keep;
  };

  const requireTarget = (sources) => {
    const targets = sources.filter(matchesKeep);
    if (targets.length !== 1) {
      throw new Error('keep target matched ' + targets.length + ' sources, expected exactly 1');
    }
    return targets[0];
  };
  const toggle = async (label, expectedChecked) => {
    const result = await evaluate(`(() => {
    const keep = ${JSON.stringify(keep)};
    const alias = ${JSON.stringify(alias)};
    const looksLikeVideoId = ${looksLikeVideoId};
    const nameOf = ${nameOf.toString()};
    const videoIdOf = ${videoIdOf.toString()};
    const matchesKeep = ${matchesKeep.toString()};
    const boxes = [...document.querySelectorAll('input[type=checkbox]')]
      .filter(c => /^选择“/.test(c.getAttribute('aria-label') || ''));
    const sources = boxes.map(box => ({ box, label: box.getAttribute('aria-label'), checked: box.checked }));
    const targets = sources.filter(matchesKeep);
    if (targets.length !== 1) return 'target-count:' + targets.length;
    // Same-title non-targets all need to be OFF. Pick a still-checked one in this
    // atomic read, so a deselected sibling can never be switched back ON. Target
    // ambiguity is rejected above; title order never chooses between target cards.
    const source = sources.find(s => s.label === ${JSON.stringify(label)}
      && s.checked === ${expectedChecked} && matchesKeep(s) === ${!expectedChecked});
    if (!source) return 'changed';
    const clickable = source.box.closest('label') || source.box;
    clickable.click();
    return 'clicked';
  })()`);
    if (result.startsWith('target-count:')) {
      throw new Error('keep target matched ' + result.slice('target-count:'.length) + ' sources before toggle, expected exactly 1');
    }
    return result;
  };

  // Cleanup only deselects a currently checked instance; it never re-arms a sibling.
  const clearToggle = (index, label) => evaluate(`(() => {
    const boxes = [...document.querySelectorAll('input[type=checkbox]')]
      .filter(c => /^选择“/.test(c.getAttribute('aria-label') || ''));
    const box = boxes[${index}];
    if (!box || box.getAttribute('aria-label') !== ${JSON.stringify(label)} || !box.checked) return 'changed';
    const clickable = box.closest('label') || box;
    clickable.click();
    return 'clicked';
  })()`);

  const checkedNames = (rows) => rows.filter((s) => s.checked).map((s) => nameOf(s.label));
  const describe = (rows) => JSON.stringify(checkedNames(rows));

  // Imported titles can appear before their selectable checkbox is rendered.
  // Wait for readiness without importing again or choosing a different source.
  let before = await state();
  if (!dryRun) {
    const readyDeadline = Date.now() + 60000;
    while (!before.some(matchesKeep) && Date.now() < readyDeadline) {
      await new Promise((r) => setTimeout(r, 1500));
      before = await state();
    }
  }
  console.log('BEFORE:', describe(before));
  if (alias) console.log('ALIAS:', JSON.stringify(alias));
  console.log('TOTAL:', before.length, '| CHECKED:', checkedNames(before).length);

  const keepMatches = before.filter(matchesKeep);
  if (keepMatches.length !== 1) {
    // The whole list used to be dumped (116 names in the 2026-12 work notebook), which
    // buried the actual reason in the truncated report. Name the near misses only.
    const near = before.filter((s) => {
      const name = nameOf(s.label);
      return name.toLowerCase().includes(keep.toLowerCase().slice(0, 24));
    }).map((s) => nameOf(s.label));
    console.error(`ISOLATE_FAIL: keep target matched ${keepMatches.length} sources, expected exactly 1; `
      + `total ${before.length}; near matches: ${JSON.stringify(near.slice(0, 5))}`);
    // An ambiguous or missing target must not cause any source changes.
    ws.close();
    exitNow(1);
  }

  // Duplicate labels are legal now; name them so a recurring duplicate stays visible in the log.
  const byLabel = new Map();
  for (const row of before.filter((s) => s.checked && !matchesKeep(s))) {
    byLabel.set(row.label, (byLabel.get(row.label) || 0) + 1);
  }
  const duplicated = [...byLabel].filter(([, n]) => n > 1).map(([label]) => nameOf(label));
  if (duplicated.length) console.log('DUPLICATE_SELECTED:', JSON.stringify(duplicated));

  if (dryRun) {
    console.log('PLAN: need', before.filter((s) => s.checked && !matchesKeep(s)).length, 'deselect(s) out of', before.length, 'total');
    console.log('DRY_RUN_ONLY');
    ws.close();
    exitNow(0);
  }

  // Each click removes exactly one checkbox from the selection, so the budget is the number
  // of observed victims plus a few spare passes for DOM re-render races.
  const victimCount = before.filter((s) => s.checked && !matchesKeep(s)).length;
  const budget = victimCount + 4;
  let passes = 0;
  let stuck = 0;
  let lastRemaining = victimCount;
  for (; passes < budget; passes++) {
    const current = await state();
    requireTarget(current);
    const victims = current.filter((s) => s.checked && !matchesKeep(s));
    if (!victims.length) break;
    const victim = victims[0];
    const res = await toggle(victim.label, true);
    if (res !== 'clicked') {
      console.log('  skip', nameOf(victim.label).slice(0, 40), '->', res);
      await new Promise((r) => setTimeout(r, settleMs));
      continue;
    }
    await new Promise((r) => setTimeout(r, settleMs));
    const next = await state();
    requireTarget(next);
    const remaining = next.filter((s) => s.checked && !matchesKeep(s)).length;
    console.log('  toggle off', nameOf(victim.label).slice(0, 40), '-> clicked', '| victims left', remaining);
    // Three clicks that do not reduce the selection mean the panel is ignoring us, not
    // that the budget was too small; stop instead of burning the whole allowance.
    if (remaining >= lastRemaining) {
      stuck += 1;
      if (stuck >= 3) {
        console.error('ISOLATE_FAIL: panel ignored ' + stuck + ' consecutive deselect clicks; '
          + remaining + ' victim(s) still selected: ' + describe(next));
        await clearAll(next.length);
        ws.close();
        exitNow(1);
      }
    } else {
      stuck = 0;
    }
    lastRemaining = remaining;
  }

  // ensure the target is ON (re-query, do not assume)
  for (let attempt = 0; attempt < 3; attempt++) {
    const current = await state();
    const target = requireTarget(current);
    if (target.checked) break;
    const res = await toggle(target.label, false);
    if (res !== 'clicked') console.log('  keep toggle', res);
    await new Promise((r) => setTimeout(r, settleMs));
  }

  await new Promise((r) => setTimeout(r, settleMs));
  const after = await state();
  requireTarget(after);
  const checked = after.filter((s) => s.checked);
  console.log('AFTER:', describe(after));
  console.log('PASSES_USED:', passes);
  if (checked.length === 1 && matchesKeep(checked[0])) {
    console.log('ISOLATED:', nameOf(checked[0].label));
    ws.close();
    exitNow(0);
  }
  console.error('ISOLATE_FAIL: ' + checked.length + ' source(s) still selected: ' + describe(after));
  // Leave the notebook clean: a dirty selection used to fail every following item too.
  await clearAll(after.length);
  ws.close();
  exitNow(1);

  // Best-effort: uncheck everything so the next item starts from a known state.
  async function clearAll(total) {
    try {
      let cleared = 0;
      for (let pass = 0; pass < Math.min(total + 4, 60); pass++) {
        const rows = await state();
        const victims = rows.filter((s) => s.checked);
        if (!victims.length) break;
        const victim = victims[victims.length - 1];
        const res = await clearToggle(victim.i, victim.label);
        await new Promise((r) => setTimeout(r, settleMs));
        if (res === 'clicked') cleared += 1;
        else if (res === 'gone') continue;
      }
      const left = (await state()).filter((s) => s.checked).length;
      console.log('CLEANUP: cleared', cleared, '| still checked', left);
    } catch (error) {
      console.error('CLEANUP_FAIL:', error.message);
    }
  }
})().catch((e) => { console.error('ISOLATE_ERROR:', e.message.split('\n')[0]); exitNow(1); });
