// The reader: what to show (Sanskrit, English or both), the text size, jumping to a verse, and the chapter thread
// at the side, which marks where you are and jumps where you click.

import { apply, chosen, keep } from './script.js';

const reader = document.querySelector('.reader');

// What to show is remembered on this device only.
const radios = [...reader.querySelectorAll('input[name="show"]')];
let saved = 'both';
try { saved = localStorage.getItem('reader-show') || 'both'; } catch (e) { /* storage is off: both are shown */ }
if (!['both', 'sa', 'en'].includes(saved)) saved = 'both';
const setShow = (v) => { reader.dataset.show = v; radios.forEach((r) => { r.checked = r.value === v; }); };
setShow(saved);
// Keep the reader's place: the verse at the top of the screen stays there when the layout changes.
function keepPlace(change) {
  const top = [...reader.querySelectorAll('.rv')].find((v) => v.getBoundingClientRect().bottom > 80);
  const before = top ? top.getBoundingClientRect().top : 0;
  change();
  if (top) scrollBy({ top: top.getBoundingClientRect().top - before, behavior: 'instant' });
}
radios.forEach((r) => r.addEventListener('change', () => {
  keepPlace(() => setShow(r.value));
  try { localStorage.setItem('reader-show', r.value); } catch (e) { /* not remembered */ }
}));

// Text size, for the Sanskrit and the meaning; the notes under a verse keep their size. Remembered the same way.
const sizes = [...reader.querySelectorAll('input[name="size"]')];
let size = '1';
try { size = localStorage.getItem('reader-size') || '1'; } catch (e) { /* storage is off: the regular size */ }
if (!['1', '2', '3'].includes(size)) size = '1';
const setSize = (v) => { reader.dataset.size = v; sizes.forEach((r) => { r.checked = r.value === v; }); };
setSize(size);
sizes.forEach((r) => r.addEventListener('change', () => {
  keepPlace(() => setSize(r.value));
  try { localStorage.setItem('reader-size', r.value); } catch (e) { /* not remembered */ }
}));

// The script the verses are shown in, kept on this device. Devanagari is what the page carries, so nothing is changed
// until another script is chosen.
const scriptPick = document.getElementById('script');
if (scriptPick) {
  const script = chosen();
  scriptPick.value = script;
  if (script !== 'deva') apply(reader, script);
  scriptPick.addEventListener('change', () => {
    keepPlace(() => apply(reader, scriptPick.value));
    keep(scriptPick.value);
  });
}

// Go to verse: the address changes, so the place can be shared, and focus lands on the verse's number.
// Choosing in the list changes nothing by itself (arrow keys step through it); Go, or Enter in the list, jumps.
const jump = document.getElementById('jump');
function go() {
  const verse = document.getElementById(jump.value);
  if (!verse) return;
  // Setting an address that is already there does not scroll, so the verse is brought into view by hand.
  if (location.hash === '#' + jump.value) verse.scrollIntoView({ behavior: 'instant' }); else location.hash = jump.value;
  verse.querySelector('.rv-num a').focus({ preventScroll: true });
}
document.getElementById('jump-go').addEventListener('click', go);
// Arriving at a verse by its address (a jump from the search box, a "read in context" link): focus lands on
// its number too, so Tab carries on from the verse and not from the top of the page.
// The browser finishes its own move to the address when the page has loaded, and drops focus as it does, so
// the verse is focused after that, and again when the address changes on the same page.
function land() {
  const verse = location.hash.length > 1 ? document.getElementById(location.hash.slice(1)) : null;
  if (verse?.classList.contains('rv')) verse.querySelector('.rv-num a')?.focus({ preventScroll: true });
}
// On arrival only when nothing else has focus: a reader already in the tools keeps their place.
// The verse is also brought to the top again: the Sanskrit face loads after the browser's own move, and the
// lines above grow as it does, which leaves the tail of the verse before on screen.
const arrive = () => {
  if (document.activeElement && document.activeElement !== document.body) return;
  const verse = location.hash.length > 1 ? document.getElementById(location.hash.slice(1)) : null;
  if (verse?.classList.contains('rv') && scrollY > 0) verse.scrollIntoView({ behavior: 'instant' });
  land();
};
if (document.readyState === 'complete') arrive(); else addEventListener('load', arrive, { once: true });
addEventListener('hashchange', land);
jump.addEventListener('keydown', (e) => { if (e.key === 'Enter') { e.preventDefault(); go(); } });

// On a phone the tools are not held at the top (they would take too much of the screen), so once they have
// scrolled away a small link at the foot of the screen brings them back, with the verse list in focus.
const toTools = reader.querySelector('.to-tools'), tools = document.getElementById('reader-tools');
if (toTools && tools) {
  new IntersectionObserver(([e]) => { toTools.hidden = e.isIntersecting || e.boundingClientRect.top > 0; }).observe(tools);
  toTools.addEventListener('click', (e) => {
    e.preventDefault();
    tools.scrollIntoView();
    jump.focus({ preventScroll: true });
  });
}

// The chapter thread: one tick per verse; the tick for the verse being read is marked.
const ticks = new Map([...reader.querySelectorAll('.tick')].map((t) => [t.getAttribute('href').slice(1), t]));
let here = null;
const seen = new Set();
const watch = new IntersectionObserver((entries) => {
  for (const e of entries) { if (e.isIntersecting) seen.add(e.target.id); else seen.delete(e.target.id); }
  // A verse reached by its address is the one being read while it is on screen, even when the end of the verse before
  // it still shows above it; once it scrolls away, the first verse on screen is.
  const target = location.hash.slice(1), arrived = target && seen.has(target) ? document.getElementById(target) : null;
  const first = arrived?.classList.contains('rv') ? arrived : [...reader.querySelectorAll('.rv')].find((v) => seen.has(v.id));
  if (!first || first.id === here) return;
  jump.value = first.id;   // the list follows the reader, so Go starts from here
  ticks.get(here)?.classList.remove('is-here');
  if (here) document.getElementById(here)?.classList.remove('is-here');
  here = first.id;
  ticks.get(here)?.classList.add('is-here');
  first.classList.add('is-here');   // its ring on the thread down the verses fills (reader.css)
  // The place is noted on this device, so the shelf of texts can offer "Continue reading" next time.
  try {
    localStorage.setItem('reader-place', JSON.stringify({ u: reader.dataset.path, a: here, name: reader.dataset.name, ref: ticks.get(here)?.dataset.ref || '' }));
  } catch (e) { /* storage is off: nothing is noted */ }
}, { rootMargin: '-20% 0px -60% 0px' });
reader.querySelectorAll('.rv').forEach((v) => watch.observe(v));
// On arrival at a verse's address the list names that verse at once, before the first scroll.
{ const v = location.hash.length > 1 ? document.getElementById(location.hash.slice(1)) : null; if (v?.classList.contains('rv') && [...jump.options].some((o) => o.value === v.id)) jump.value = v.id; }

// Arriving from a day of a reading plan: the plan's bar is fetched only then (planbar.js), so a chapter reached any
// other way loads nothing more.
try { if (sessionStorage.getItem('plan-arrival')) import('./planbar.js'); } catch (e) { /* storage is off: no plan bar */ }
