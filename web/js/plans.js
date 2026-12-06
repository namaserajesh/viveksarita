// Reading plans and reading paths: start one, mark each day read, see the next day and carry on from it. Everything
// is kept in this browser's own storage (site.js, "reading-plans") and nothing is sent anywhere. The builder writes the
// tools hidden, so without this script the page is a plain list of days and links. A plan's day opens its chapter; a
// path's day (data-kind="path", tools/sitegen/paths.py) is a verse and a step on the path's own page, so Continue goes
// to that day there and no chapter is noted for the tab.

import { announce, planDays, setPlanDays } from './site.js';

// ------------------------------------------------------------------ the list of plans: how far each one has got
// Words that promise a kept place show only once this script runs and storage works: without them they would promise
// what the page cannot do.
if (planDays('', 0) !== null) for (const p of document.querySelectorAll('[data-plan-js]')) p.hidden = false;
for (const slot of document.querySelectorAll('[data-plan-progress]')) {
  const of = Number(slot.dataset.days), read = planDays(slot.dataset.planProgress, of);
  if (!Array.isArray(read)) continue;
  slot.textContent = read.length >= of ? 'Finished' : `Started: ${read.length} of ${of} read`;
  slot.hidden = false;
}

// ------------------------------------------------------------------ one plan
const tools = document.getElementById('plan-tools');
if (tools) {
  const id = tools.dataset.plan, of = Number(tools.dataset.days), name = tools.dataset.name;
  const isPath = tools.dataset.kind === 'path';
  const word = isPath ? 'path' : 'plan';
  const still = isPath ? 'The days below still show their verses and steps.' : 'The days below still open their readings.';
  const status = document.getElementById('plan-status');
  const start = document.getElementById('plan-start');
  const go = document.getElementById('plan-continue');
  const reset = document.getElementById('plan-reset');
  const resetAsk = document.getElementById('plan-reset-ask');
  const resetSure = document.getElementById('plan-reset-sure');
  const other = document.getElementById('plan-other');
  const rows = [...document.querySelectorAll('.plan-day')];
  const link = (row) => row.querySelector('a[data-plan-day]');
  tools.hidden = false;

  // The next day is the first one not yet marked: the plan goes at the reader's pace, not the calendar's.
  const today = (read) => { for (let d = 1; d <= of; d++) if (!read.includes(d)) return d; return 0; };

  function draw() {
    const read = planDays(id, of);
    if (read === null) {
      status.textContent = `This browser has storage switched off, so it cannot keep your place. ${still}`;
      start.hidden = true; go.hidden = true; reset.hidden = true; other.hidden = true;
      for (const r of rows) r.querySelector('.plan-check').hidden = true;
      return;
    }
    const started = Array.isArray(read);
    const next = started ? today(read) : 0;
    start.hidden = started;
    reset.hidden = !started;
    other.hidden = !(started && !next);
    for (const r of rows) {
      const d = Number(r.dataset.day), box = r.querySelector('input');
      r.querySelector('.plan-check').hidden = !started;
      box.checked = started && read.includes(d);
      r.classList.toggle('is-read', box.checked);
      r.classList.toggle('is-today', d === next);
      const num = r.querySelector('.plan-day-num');
      num.textContent = d === next ? `Next: day ${d}` : `Day ${d}`;
    }
    if (!started) {
      status.textContent = 'Start, and this browser keeps your place and checks off each day you read.';
      go.hidden = true;
    } else if (!next) {
      status.textContent = `All ${of} days read. ${isPath ? 'Path' : 'Plan'} finished.`;
      go.hidden = true;
    } else {
      status.textContent = `${read.length} of ${of} days read. Next: day ${next}.`;
      go.href = isPath ? `#day-${next}` : link(rows[next - 1]).href;
      go.textContent = read.length ? `Continue with day ${next}` : 'Begin with day 1';
      go.dataset.planDay = String(next);
      go.hidden = false;
    }
  }

  start.addEventListener('click', () => {
    if (!setPlanDays(id, [])) {
      status.textContent = `This browser refused to save, so it cannot keep your place. ${still}`;
      announce(status.textContent);
      return;
    }
    draw();
    announce(`Started. Next: day 1 of ${of}.`);
    go.focus();
  });

  document.getElementById('plan-days').addEventListener('change', (e) => {
    const box = e.target.closest('input[data-day]');
    if (!box) return;
    const d = Number(box.dataset.day), read = planDays(id, of) || [];
    const ok = setPlanDays(id, box.checked ? [...read, d] : read.filter((x) => x !== d));
    draw();
    announce(!ok ? 'This browser refused to save the change.' : box.checked ? `Day ${d} marked as read.` : `Day ${d} no longer marked as read.`);
  });

  // Starting over asks once, on the page itself, as removing all saved lines does.
  resetAsk.addEventListener('click', () => { resetSure.hidden = false; resetAsk.hidden = true; document.getElementById('plan-reset-no').focus(); });
  document.getElementById('plan-reset-no').addEventListener('click', () => { resetSure.hidden = true; resetAsk.hidden = false; resetAsk.focus(); });
  document.getElementById('plan-reset-yes').addEventListener('click', () => {
    if (!setPlanDays(id, null)) { announce('This browser refused to save the change, so your place is kept.'); return; }
    resetSure.hidden = true; resetAsk.hidden = false;
    draw();
    announce(`Your place in this ${word} is cleared.`);
    start.focus();
  });

  // Following a day's link notes which day it was, for this tab only, so the chapter can offer to mark it read.
  document.addEventListener('click', (e) => {
    const a = !isPath && e.target.closest('a[data-plan-day]');
    if (!a) return;
    const days = rows.map((r) => { const x = link(r); return [x.dataset.chapter, x.hash.slice(1), x.dataset.last]; });
    try {
      sessionStorage.setItem('plan-arrival', JSON.stringify({ p: id, d: Number(a.dataset.planDay), name, back: tools.dataset.path, days, fresh: 1 }));
    } catch (err) { /* storage is off: the chapter simply opens */ }
  });

  addEventListener('storage', (e) => { if (e.key === 'reading-plans') draw(); });   // another tab marked a day
  // Drawn again whenever the page is shown, Back from a chapter included, so the boxes never keep a stale state.
  addEventListener('pageshow', draw);
  draw();
}
