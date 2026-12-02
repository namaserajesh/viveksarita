// A chapter opened from a reading plan's day: a small bar says which day it is and marks it read, at the top of
// the reader and again after the day's last verse. reader.js loads this file only when a plan page noted the day
// (site.js, planArrival); a chapter reached any other way shows nothing.

import { el } from './dom.js';
import { announce, planArrival, planArriveAt, planArriveNext, planDays, setPlanDays } from './site.js';

const reader = document.querySelector('.reader');
let arrival = null, bars = [];

function draw() {
  if (!arrival) return;
  const read = planDays(arrival.p, arrival.of);
  const done = Array.isArray(read) && read.includes(arrival.d);
  for (const { button, next } of bars) {
    button.setAttribute('aria-pressed', String(done));
    button.textContent = done ? 'Marked as read' : 'Mark as read';
    if (next) next.hidden = !done;
  }
}

function show() {
  for (const { bar } of bars) bar.remove();
  bars = [];
  arrival = planArrival();
  if (!reader || !arrival || arrival.u !== reader.dataset.path) { arrival = null; return; }
  const { d: day, of } = arrival;
  const make = (put) => {
    const button = el('button', { class: 'btn btn-quiet plan-bar-mark', type: 'button', 'aria-pressed': 'false', text: 'Mark as read' });
    const next = arrival.nextHref ? el('a', { class: 'plan-bar-next', href: arrival.nextHref, hidden: true, text: `Next: day ${day + 1}` }) : null;
    const bar = el('div', { class: 'plan-bar', role: 'group', 'aria-label': `Reading plan, day ${day}` },
      el('p', { class: 'plan-bar-words', text: `Day ${day} of ${of} in the ${arrival.name}.` }),
      el('p', { class: 'plan-bar-actions' }, button, next, el('a', { class: 'plan-bar-back', href: arrival.backHref, text: 'Back to the plan' })));
    put(bar);
    bars.push({ bar, button, next });
  };
  make((bar) => document.getElementById('reader-tools').before(bar));
  // A second bar where the day's reading ends, the chapter's last verse included, so the day can be marked and
  // carried on without scrolling back up (Codex review, PR #83). A whole-chapter day names no last verse: its bar
  // goes after the chapter's last verse.
  const verses = reader.querySelectorAll('.rv[id]');
  const last = arrival.last ? document.getElementById(arrival.last) : verses[verses.length - 1];
  if (last) make((bar) => last.after(bar));
  draw();
}

reader?.addEventListener('click', (e) => {
  if (!arrival) return;
  if (e.target.closest('.plan-bar-next')) {
    // The next day's link carries the plan on, so its chapter offers to mark that day too. When the next day is
    // further down this same chapter, the address changes without a new page, so the bars are drawn again here.
    const same = arrival.days[arrival.d][0] === reader.dataset.path;
    planArriveNext(arrival);
    if (same) setTimeout(show);
    return;
  }
  if (!e.target.closest('.plan-bar-mark')) return;
  const { p: id, d: day, of } = arrival;
  const read = planDays(id, of);
  if (read === null) { announce('This browser has storage switched off, so the day cannot be marked.'); return; }
  const was = Array.isArray(read) && read.includes(day);
  const ok = setPlanDays(id, was ? read.filter((x) => x !== day) : [...(read || []), day]);
  draw();
  announce(!ok ? 'This browser refused to save the change.' : was ? `Day ${day} no longer marked as read.` : `Day ${day} marked as read.`);
});
addEventListener('storage', (e) => { if (e.key === 'reading-plans') draw(); });   // another tab marked a day
// Back or Forward within this chapter (two days of a split chapter share the page): the bars follow the day whose
// first verse the address now names, so a day is never marked against the wrong reading (Codex review, PR #83).
addEventListener('hashchange', () => {
  if (!arrival) return;
  const hash = location.hash.slice(1);
  const i = arrival.days.findIndex(([u, first]) => u === reader.dataset.path && (first || '') === hash);
  if (i >= 0 && i + 1 !== arrival.d) { planArriveAt(arrival, i + 1); show(); }
});
show();
