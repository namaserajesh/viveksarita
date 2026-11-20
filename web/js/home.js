// The home page: the question box, the topics wheel that answers to it, and the answer itself.

import { cleanText, stem, stems } from './ask-core.js';
import { answerFor, loadAsk } from './ask.js';
import { writeAnswer } from './answer.js';
import { initWheel } from './wheel.js';
import { note } from './site.js';

const form = document.getElementById('ask');
const box = document.getElementById('ask-q');
const button = form.querySelector('button[type="submit"]');
const error = document.getElementById('ask-error');
const touches = document.getElementById('ask-touches');
const answer = document.getElementById('answer');
const answerTitle = document.getElementById('answer-title');
const answerBody = document.getElementById('answer-body');
const main = document.getElementById('main');
const root = main.dataset.root || '';
const calm = matchMedia('(prefers-reduced-motion: reduce)');

// ------------------------------------------------------------------ the wheel
const data = JSON.parse(document.getElementById('wheel-data').textContent);
const wheel = initWheel(document.querySelector('.wheel'));
const links = wheel.links;
const resting = { touches: touches.textContent };

// The same matching the Ask engine uses: a phrase cue is found in the whole sentence, a word cue by its stem.
const rows = data.rows.map((r) => ({
  topics: r.topics,
  phrases: r.cues.filter((c) => c.includes(' ')).map((c) => ' ' + cleanText(c).trim() + ' '),
  words: r.cues.filter((c) => !c.includes(' ')).map(stem),
}));
const ownWords = Object.entries(data.words).map(([id, text]) => [id, [...stems(text)]]);

// Topic id -> how strongly the typed words point at it (a phrase counts double, the topic's own name most).
function touched(question) {
  const text = cleanText(question), q = stems(question), lit = new Map();
  if (!q.size) return lit;
  const add = (t, n) => lit.set(t, (lit.get(t) || 0) + n);
  for (const r of rows) {
    const n = r.phrases.filter((p) => text.includes(p)).length * 2 + r.words.filter((w) => q.has(w)).length;
    if (n) r.topics.forEach((t) => add(t, n));
  }
  for (const [id, words] of ownWords) if (words.some((w) => q.has(w))) add(id, 3);
  return lit;
}

let lit = new Map();      // topics the typed question touches, with their strength
const SHOWN = 3;          // the wheel lights every topic touched; the line under the box names the strongest few

function sayTouches(question) {
  touches.textContent = '';
  if (!lit.size) {
    touches.textContent = stems(question).size ? 'Nothing matches those words yet. Add a few more, or pick a starting point.' : resting.touches;
    return;
  }
  const hits = links.filter((a) => lit.has(a.dataset.topic))
    .sort((a, b) => lit.get(b.dataset.topic) - lit.get(a.dataset.topic)).slice(0, SHOWN);
  touches.append('About: ');
  hits.forEach((a, i) => {
    const link = document.createElement('a');
    link.href = a.getAttribute('href');
    if (a.hasAttribute('data-soon')) link.setAttribute('data-soon', '');
    link.textContent = a.dataset.name;
    const sep = document.createElement('span');
    sep.className = 'sep';
    sep.textContent = i < hits.length - 1 ? ', ' : '.';
    touches.append(link, sep);
  });
}

// ------------------------------------------------------------------ the question
// The whole box is the field: a click on its edge or beside the button puts the cursor in the question.
box.closest('.askline').addEventListener('click', (e) => { if (e.target === e.currentTarget) box.focus(); });
function grow() {
  if (CSS.supports('field-sizing', 'content')) return;   // the browser sizes the box itself
  box.style.height = 'auto';
  box.style.height = box.scrollHeight + 'px';
}
let typing = 0;
function read() { lit = touched(box.value); wheel.setLit(new Set(lit.keys())); sayTouches(box.value); }
const ROOM = Number(box.maxLength) || 500;
box.addEventListener('input', () => {
  grow();
  error.replaceChildren();
  clearTimeout(typing);
  // After a pause in typing, so a screen reader hears one line, not one per key. Near the limit that line
  // counts down, so the box never just stops taking letters; the wheel keeps following the words.
  typing = setTimeout(() => {
    read();
    const left = ROOM - box.value.length;
    if (left <= 50) touches.textContent = left > 0 ? `${left} characters left of ${ROOM}.` : `That is the full ${ROOM} characters. Ask it as it is, or shorten it.`;
  }, 250);
});

// Enter asks; Shift and Enter adds a line. While an input method is composing, Enter belongs to it.
box.addEventListener('keydown', (e) => {
  if (e.key !== 'Enter' || e.shiftKey || e.isComposing || e.keyCode === 229) return;
  e.preventDefault();
  form.requestSubmit();
});

// Asking: the data is fetched on the first question, the engine runs here in the browser, and the
// answer is written under the question with the thread drawn down to it. Focus moves to the answer's
// heading, which a screen reader then reads.
let asked = 0;
let slow = 0;   // one timer for the "Asking…" state, shared by every question, so a question that was overtaken cannot set it late
async function ask(question, moveFocus = true) {
  const mine = ++asked;
  button.setAttribute('aria-busy', 'true');
  // On a slow connection the first question waits for the library: after a moment the button and the line say so.
  clearTimeout(slow);
  slow = setTimeout(() => { button.textContent = 'Asking…'; touches.textContent = 'Finding lines for your question.'; }, 300);
  const rest = () => { clearTimeout(slow); button.removeAttribute('aria-busy'); button.textContent = 'Ask'; };
  let A;
  try {
    A = await loadAsk(root);
  } catch (err) {
    console.error('Wisdom Library: the Ask data did not load', err);
    if (mine === asked) { rest(); read(); error.textContent = 'The library did not load. Check your connection, then ask again.'; }
    return;
  }
  if (mine !== asked) return;   // a newer question was asked while this one waited
  rest();
  read();
  const ctx = { d: A.d };
  const result = answerFor(A, question);
  answerTitle.textContent = writeAnswer(ctx, answerBody, question, result);
  document.dispatchEvent(new Event('leaves'));   // new verses are on the page: the site script marks the ones already kept
  // In a crisis the page shows the helplines and steps everything else back: no verse under them, no prompt to type more.
  main.classList.toggle('in-crisis', Boolean(result.crisis));
  touches.textContent = result.crisis ? '' : resting.touches;
  answer.hidden = false;
  answer.classList.remove('is-drawn');
  void answer.offsetWidth;            // restart the thread's drawing for a new answer
  answer.classList.add('is-drawn');
  if (moveFocus) {
    answer.scrollIntoView({ block: 'start', behavior: calm.matches ? 'auto' : 'smooth' });
    answerTitle.focus({ preventScroll: true });
  }
}

form.addEventListener('submit', (e) => {
  e.preventDefault();
  const question = box.value.trim();
  if (!question) {
    error.textContent = 'Write a few words first, or choose a starting point below.';
    box.focus();
    return;
  }
  error.replaceChildren();
  // Ask matches English words. A question in another script gets a straight answer about that, and a way on.
  if (!/[a-z]/i.test(question) && /\p{L}/u.test(question)) {
    const find = document.createElement('a');
    find.href = root + 'search/' + (main.hasAttribute('data-explicit') ? 'index.html' : '') + '#q=' + encodeURIComponent(question);
    find.textContent = 'search for these words';
    error.append('Ask reads English for now. Write it in English, or ', find, ' (search reads Sanskrit).');
    box.focus();
    return;
  }
  clearTimeout(typing);
  read();
  // The question is kept in the # part of the address, which a browser never sends to a server. It replaces
  // the last one instead of adding a history entry, so the browser keeps one question, not a trail of them.
  history.replaceState(null, '', '#q=' + encodeURIComponent(question));
  ask(question);
});

// A starting point fills the question and asks it at once, the same path typed words take.
for (const b of document.querySelectorAll('.start')) {
  b.addEventListener('click', () => {
    box.value = b.dataset.ask;
    grow();
    form.requestSubmit();
  });
}

// "Ask another question" under an answer: the page goes back to the empty question.
answer.addEventListener('click', (e) => {
  if (!e.target.closest('.ask-again')) return;
  asked++;   // an answer still on its way is dropped, and the button goes back to rest
  clearTimeout(slow);
  button.removeAttribute('aria-busy');
  button.textContent = 'Ask';
  answer.hidden = true;
  main.classList.remove('in-crisis');
  box.value = '';
  grow();
  read();
  history.replaceState(null, '', location.pathname);
  form.scrollIntoView({ block: 'start', behavior: calm.matches ? 'auto' : 'smooth' });
  box.focus({ preventScroll: true });
});

// Today's verse: the library's best lines take turns, one for each date on the reader's own calendar.
// The page is built with one of them; the day's line is fetched and put in its place. If that fails,
// the built-in line stays, which is still a good line.
// The heading says "Today's verse" only once the day's own line is on the page. "Another verse" turns to the next line of the round.
const today = document.querySelector('.today');
const round = Number(today.dataset.days);
if (round) {
  const now = new Date();
  const day = Math.floor(Date.UTC(now.getFullYear(), now.getMonth(), now.getDate()) / 864e5);
  const title = document.getElementById('today-title');
  const date = document.getElementById('today-date');
  const next = document.getElementById('today-next');
  let turn = 0, shown = 0;
  // The past week on a thread: seven knots, the last one today. A knot shows the line that day had.
  const week = document.getElementById('today-week');
  const knots = [];
  if (week) {
    const list = document.createElement('ol');
    list.setAttribute('aria-label', 'The verses of the past week');
    for (let back = 6; back >= 0; back--) {
      const then = new Date(now.getFullYear(), now.getMonth(), now.getDate() - back);
      const knot = document.createElement('button');
      knot.type = 'button';
      knot.className = 'week-knot';
      knot.dataset.back = String(back);
      knot.setAttribute('aria-pressed', String(back === 0));
      knot.setAttribute('aria-label', back ? 'The verse of ' + then.toLocaleDateString(undefined, { weekday: 'long', day: 'numeric', month: 'long' }) : 'Today’s verse');
      knot.textContent = back ? then.toLocaleDateString(undefined, { weekday: 'short' }) : 'Today';
      knot.addEventListener('click', () => { turn = 0; show(-back, true); });
      knots.push(knot);
      const item = document.createElement('li');
      item.append(knot);
      list.append(item);
    }
    week.append(list);
    week.hidden = false;
  }
  // `n` is 0 for today, a day back for a knot of the week (-1 is yesterday), a step on for "Another verse".
  const show = (n, moveFocus, mine = ++shown) => fetch(`${root}assets/data/today/${(((day + n) % round) + round) % round}.html`)
    .then((r) => { if (!r.ok) throw new Error('HTTP ' + r.status); return r.text(); })
    .then((html) => {
      if (mine !== shown) return;   // a later press has already asked for another line
      const leaf = document.createElement('template');
      leaf.innerHTML = html;   // written by the site's own build, from the same function that drew the built-in line
      today.querySelector('.verse-feature').replaceWith(leaf.content);
      document.dispatchEvent(new Event('leaves'));
      const then = new Date(now.getFullYear(), now.getMonth(), now.getDate() + Math.min(n, 0));
      title.textContent = n > 0 ? 'Another verse' : n < 0 ? then.toLocaleDateString(undefined, { weekday: 'long' }) + '’s verse' : 'Today’s verse';
      date.textContent = then.toLocaleDateString(undefined, { weekday: 'long', day: 'numeric', month: 'long' });
      date.hidden = n > 0;
      for (const knot of knots) knot.setAttribute('aria-pressed', String(n <= 0 && Number(knot.dataset.back) === -n));
      next.hidden = false;
      if (moveFocus) title.focus();   // the heading is read out, and the new verse follows it
    })
    .catch((err) => {
      console.error('Wisdom Library: the verse for today did not load', err);
      if (moveFocus && mine === shown) { if (n > 0) turn = (turn + round - 1) % round; note('That verse did not load. Check your connection, then try again.'); }   // only when the reader asked for it
    });
  show(0, false);
  next.addEventListener('click', () => { turn = (turn + 1) % round; show(turn, true); });
}

// A question carried in the address (from a starting point on another page, or a saved link) is asked on arrival.
function fromAddress() {
  const m = /^#q=(.*)$/.exec(location.hash);
  if (!m) return;
  let question = '';
  try { question = decodeURIComponent(m[1]).slice(0, 500).trim(); } catch (err) { return; }
  if (!question || question === box.value.trim() && !answer.hidden) return;
  box.value = question;
  grow();
  read();
  ask(question);
}
addEventListener('hashchange', fromAddress);
fromAddress();
