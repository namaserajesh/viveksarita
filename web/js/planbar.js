// A chapter opened from a reading plan's day: a small bar says which day it is and marks it read. It stands at the
// top of the reader, just before the day's first verse when the day starts mid-chapter, and after the day's last
// verse. reader.js loads this file only when a plan page noted a day (site.js, planArrival).
//
// When the bar shows (design review, 2026-12-02):
// - a day just chosen from the plan page or the bar's own Next ("fresh"): shown once, and the mark is cleared;
// - Back, Forward or a reload: the chapter finds its own day in the plan, so Back to an earlier day keeps its bar;
// - any other way in (search, the text's page, a link): nothing, even in a tab that used a plan before.

import { el } from './dom.js';
import { announce, planArrival, planArriveAt, planArriveNext, planDays, setPlanDays } from './site.js';

const reader = document.querySelector('.reader');
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
let arrival = null, bars = [];

const navType = () => (performance.getEntriesByType?.('navigation')[0] || {}).type || 'navigate';
const here = () => reader?.dataset.path;
// This chapter's day in the noted plan: the one whose first verse the address names, else the noted day when it is
// on this page, else the last day on this page.
function dayHere(a) {
  const hash = location.hash.slice(1), on = [];
  a.days.forEach(([u, first], i) => { if (u === here()) on.push({ d: i + 1, first }); });
  if (!on.length) return 0;
  return (on.find((x) => x.first && x.first === hash) || on.find((x) => x.d === a.d) || on[on.length - 1]).d;
}

function draw() {
  if (!arrival) return;
  const read = planDays(arrival.p, arrival.of);
  const done = Array.isArray(read) && read.includes(arrival.d);
  const all = Array.isArray(read) && read.length >= arrival.of;
  for (const { button, next, end } of bars) {
    button.setAttribute('aria-pressed', String(done));   // the label stays "Mark as read"; the state is pressed, with a tick
    if (next) next.hidden = !done;
    if (end) { end.hidden = !done; end.textContent = all ? `Plan finished: all ${arrival.of} days read.` : 'That was the last day of the plan.'; }
  }
}

function show(scroll) {
  for (const { bar } of bars) bar.remove();
  bars = [];
  arrival = planArrival();
  if (!reader || !arrival) { arrival = null; return; }
  const fresh = arrival.fresh && arrival.u === here();
  if (fresh) {
    planArriveAt(arrival, arrival.d);   // used: a later visit by another way shows nothing
  } else if (navType() === 'back_forward' || navType() === 'reload') {
    const d = dayHere(arrival);
    if (!d) { arrival = null; return; }
    if (d !== arrival.d) planArriveAt(arrival, d);
    arrival = planArrival();
  } else { arrival = null; return; }
  history.replaceState({ ...(history.state || {}), planDay: arrival.d }, '');
  const { d: day, of } = arrival;
  const make = (put) => {
    const button = el('button', { class: 'btn btn-quiet plan-bar-mark', type: 'button', 'aria-pressed': 'false', text: 'Mark as read' });
    const next = arrival.nextHref ? el('a', { class: 'btn plan-bar-next', href: arrival.nextHref, hidden: true, text: `Next day (day ${day + 1})` }) : null;
    const end = arrival.nextHref ? null : el('span', { class: 'plan-bar-end', hidden: true });
    const note = el('span', { class: 'plan-bar-note' });   // a failed save, in words beside the button
    const bar = el('div', { class: 'plan-bar', role: 'group', 'aria-label': `Reading plan, day ${day}` },
      el('p', { class: 'plan-bar-words', text: `Day ${day} of ${of} in the ${arrival.name}` }),
      el('p', { class: 'plan-bar-actions' }, button, next || end, note, el('a', { class: 'plan-bar-back', href: arrival.backHref, text: 'Back to the plan' })));
    put(bar);
    bars.push({ bar, button, next, end, note });
    return bar;
  };
  const top = make((bar) => document.getElementById('reader-tools').before(bar));
  // A day that starts mid-chapter gets a bar just before its first verse, where the reader lands.
  const first = arrival.first ? document.getElementById(arrival.first) : null;
  const atFirst = first && first.previousElementSibling?.matches('.rv') ? make((bar) => first.before(bar)) : null;
  const verses = reader.querySelectorAll('.rv[id]');
  const last = arrival.last ? document.getElementById(arrival.last) : verses[verses.length - 1];
  if (last) make((bar) => last.after(bar));
  draw();
  if (scroll && fresh) requestAnimationFrame(() => (atFirst || top).scrollIntoView({ block: 'start', behavior: reduce ? 'auto' : 'smooth' }));
}

reader?.addEventListener('click', (e) => {
  if (!arrival) return;
  if (e.target.closest('.plan-bar-next')) {
    // The next day's link carries the plan on. When the next day is further down this same chapter, the address
    // changes without a new page: the bars are drawn again, and the history entry remembers its day.
    const same = arrival.days[arrival.d][0] === here();
    planArriveNext(arrival);
    if (same) setTimeout(() => { show(true); history.replaceState({ ...(history.state || {}), planDay: arrival?.d }, ''); });
    return;
  }
  if (!e.target.closest('.plan-bar-mark')) return;
  const { p: id, d: day, of } = arrival;
  const read = planDays(id, of);
  const fail = (words) => { for (const { note } of bars) note.textContent = words; announce(words); };
  if (read === null) { fail('This browser has storage switched off, so the day cannot be marked.'); return; }
  const was = Array.isArray(read) && read.includes(day);
  const ok = setPlanDays(id, was ? read.filter((x) => x !== day) : [...(read || []), day]);
  if (!ok) { fail('This browser refused to save the change.'); return; }
  for (const { note } of bars) note.textContent = '';
  draw();
  const now = planDays(id, of) || [];
  announce(was ? `Day ${day} no longer marked as read.` : !arrival.nextHref && now.length >= of ? `Day ${day} marked as read. Plan finished.` : `Day ${day} marked as read.`);
});
addEventListener('storage', (e) => { if (e.key === 'reading-plans') draw(); });   // another tab marked a day
// Back or Forward within this chapter: only entries the bar itself made carry a day, so a jump through Go to verse
// never changes the day (the bar is not tricked into marking a day not yet read).
addEventListener('popstate', (e) => {
  const d = e.state?.planDay, a = planArrival();
  if (!a || !Number.isInteger(d) || d === a.d || a.days[d - 1]?.[0] !== here()) return;
  planArriveAt(a, d);
  show(false);
  announce(`Now day ${d} of ${a.of}.`);
});
addEventListener('pageshow', (e) => { if (e.persisted) show(false); });   // restored from the back-forward cache
show(true);
