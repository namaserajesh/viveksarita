// The home page: the question box, the topics wheel that answers to it, and copying a verse.

import { cleanText, stem, stems } from './ask-core.js';
import { note } from './site.js';

const form = document.getElementById('ask');
const box = document.getElementById('ask-q');
const error = document.getElementById('ask-error');
const touches = document.getElementById('ask-touches');

// ------------------------------------------------------------------ the wheel
const wheel = document.querySelector('.wheel');
const data = JSON.parse(document.getElementById('wheel-data').textContent);
const links = [...wheel.querySelectorAll('.wheel-topic')];           // clockwise, as drawn
const topics = new Map(links.map((a) => [a.dataset.topic, a]));
const threads = [...wheel.querySelectorAll('.wheel-threads path')];
const areas = [...wheel.querySelectorAll('.wheel-area')];
const readout = {
  sa: document.querySelector('.wheel-readout-sa'),
  name: document.querySelector('.wheel-readout-name'),
  count: document.querySelector('.wheel-readout-count'),
};
const resting = { name: readout.name.textContent, count: readout.count.textContent, touches: touches.textContent };

// The same matching the Ask engine uses: a phrase cue is found in the whole sentence, a word cue by its stem.
const rows = data.rows.map((r) => ({
  topics: r.topics,
  phrases: r.cues.filter((c) => c.includes(' ')).map((c) => ' ' + cleanText(c).trim() + ' '),
  words: r.cues.filter((c) => !c.includes(' ')).map(stem),
}));
const ownWords = Object.entries(data.words).map(([id, text]) => [id, [...stems(text)]]);

function touched(question) {
  const text = cleanText(question), q = stems(question), lit = new Set();
  if (!q.size) return lit;
  for (const r of rows) {
    if (r.phrases.some((p) => text.includes(p)) || r.words.some((w) => q.has(w))) r.topics.forEach((t) => lit.add(t));
  }
  for (const [id, words] of ownWords) if (words.some((w) => q.has(w))) lit.add(id);
  return lit;
}

let lit = new Set();      // topics the typed question touches
let pointed = null;       // the topic under the pointer or holding focus

function paint() {
  const near = new Set();
  for (const p of threads) {
    const a = p.dataset.a, b = p.dataset.b;
    const on = pointed ? (a === pointed || b === pointed) : (lit.has(a) && lit.has(b));
    p.classList.toggle('is-on', on);
    if (on && pointed) { near.add(a); near.add(b); }
  }
  const litAreas = new Set();
  for (const [id, a] of topics) {
    a.classList.toggle('is-lit', lit.has(id));
    a.classList.toggle('is-pointed', id === pointed);
    a.classList.toggle('is-near', near.has(id) && id !== pointed);
    if (lit.has(id)) litAreas.add(a.dataset.area);
  }
  if (pointed) litAreas.add(topics.get(pointed).dataset.area);
  areas.forEach((t) => t.classList.toggle('is-lit', litAreas.has(t.dataset.area)));
  wheel.classList.toggle('is-picking', Boolean(pointed) || lit.size > 0);

  if (pointed) {
    const a = topics.get(pointed);
    readout.sa.textContent = a.dataset.sa;
    readout.name.textContent = a.dataset.name;
    readout.count.textContent = a.dataset.lines + ' lines';
  } else if (lit.size) {
    readout.sa.textContent = '';
    readout.name.textContent = lit.size === 1 ? topics.get([...lit][0]).dataset.name : lit.size + ' topics';
    readout.count.textContent = 'touch your question';
  } else {
    readout.sa.textContent = '';
    readout.name.textContent = resting.name;
    readout.count.textContent = resting.count;
  }
}

for (const a of links) {
  const id = a.dataset.topic;
  const on = () => { pointed = id; paint(); };
  const off = () => { if (pointed === id) { pointed = null; paint(); } };
  a.addEventListener('pointerenter', on);
  a.addEventListener('pointerleave', off);
  a.addEventListener('focus', on);
  a.addEventListener('blur', off);
}

// The wheel is one stop in the tab order; the arrow keys move around the ring from there.
let current = 0;
const setCurrent = (i) => { current = (i + links.length) % links.length; links.forEach((a, n) => { a.tabIndex = n === current ? 0 : -1; }); };
setCurrent(0);
links.forEach((a, i) => a.addEventListener('focus', () => setCurrent(i)));
wheel.addEventListener('keydown', (e) => {
  const step = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[e.key];
  let next = null;
  if (step) next = current + step;
  else if (e.key === 'Home') next = 0;
  else if (e.key === 'End') next = links.length - 1;
  if (next === null || !e.target.closest('.wheel-topic')) return;
  e.preventDefault();
  setCurrent(next);
  links[current].focus();
});

// On a phone the wheel is shown without names and its dots are too small to tap, so there it is a
// picture only: out of the tab order and silent to a screen reader. The topics a question touches are
// named, as links, under the question at every width.
const compact = matchMedia('(max-width: 43.99rem)');
const setCompact = () => { wheel.inert = compact.matches; wheel.setAttribute('aria-hidden', String(compact.matches)); };
setCompact();
compact.addEventListener('change', setCompact);

function sayTouches(question) {
  touches.textContent = '';
  if (!lit.size) {
    touches.textContent = stems(question).size ? 'No topic matches those words yet. Add a few more, or choose a starting point.' : resting.touches;
    return;
  }
  // In ring order, so the list reads the same way the wheel is drawn.
  const hits = links.filter((a) => lit.has(a.dataset.topic));
  touches.append('Touches: ');
  hits.forEach((a, i) => {
    const link = document.createElement('a');
    link.href = a.getAttribute('href');
    if (a.hasAttribute('data-soon')) link.setAttribute('data-soon', '');
    link.textContent = a.dataset.name;
    touches.append(link, i < hits.length - 1 ? ', ' : '.');
  });
}

// ------------------------------------------------------------------ the question
function grow() {
  if (CSS.supports('field-sizing', 'content')) return;   // the browser sizes the box itself
  box.style.height = 'auto';
  box.style.height = box.scrollHeight + 'px';
}
let typing = 0;
function read() { lit = touched(box.value); paint(); sayTouches(box.value); }
box.addEventListener('input', () => {
  grow();
  error.textContent = '';
  clearTimeout(typing);
  typing = setTimeout(read, 250);   // after a pause in typing, so a screen reader hears one line, not one per key
});

// Enter asks; Shift and Enter adds a line. While an input method is composing, Enter belongs to it.
box.addEventListener('keydown', (e) => {
  if (e.key !== 'Enter' || e.shiftKey || e.isComposing || e.keyCode === 229) return;
  e.preventDefault();
  form.requestSubmit();
});

form.addEventListener('submit', (e) => {
  e.preventDefault();
  if (!box.value.trim()) {
    error.textContent = 'Write a few words first, or choose a starting point below.';
    box.focus();
    return;
  }
  clearTimeout(typing);
  read();
  // The answer itself is the next build step; until then the topics show where the question leads.
  note('Answers are not built yet. The topics named under your question show where it would lead.');
});

// A starting point fills the question and reads it at once, the same path typed words take.
for (const b of document.querySelectorAll('.start')) {
  b.addEventListener('click', () => {
    box.value = b.dataset.ask;
    grow();
    error.textContent = '';
    clearTimeout(typing);
    read();
    box.focus();
    box.scrollIntoView({ block: 'center', behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
  });
}

// ------------------------------------------------------------------ copy a verse as a quote
for (const b of document.querySelectorAll('.copy-quote')) {
  const status = b.parentElement.querySelector('.copy-status');
  b.addEventListener('click', async () => {
    try {
      await navigator.clipboard.writeText(b.dataset.quote);
      status.textContent = 'Copied: the Sanskrit, the reference and the meaning.';
    } catch (err) {
      status.textContent = 'Copying is blocked in this browser. Select the verse and copy it by hand.';
    }
  });
}
