// The home page: the question box, the topics wheel that answers to it, the answer itself, and the
// reading band under them (today's verse, the place kept on this device, a few lines to live by).

import { cleanText, stem, stems } from './ask-core.js';
import { answerFor, crisisIndex, loadAsk } from './ask.js';
import { safetyData, writeAnswer, writeCrisis, writeGuide } from './answer.js';
import { choiceStore, makeAsker } from './ask-service.js';
import { parseGuide } from './guide.js';
import { el as make } from './dom.js';
import { initWheel } from './wheel.js';
import { note, readingPlace } from './site.js';

const form = document.getElementById('ask');
const box = document.getElementById('ask-q');
const button = form.querySelector('button[type="submit"]');
// The send button is a round arrow; its name is in a hidden span, so the busy state changes the name and never the icon.
const buttonName = document.getElementById('ask-send-name');
const flow = document.getElementById('ask-flow');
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
const resting = { touches: '' };   // at rest the line is empty and keeps its height; the privacy line above it stays
// The crisis rule, read on the device from the lexicon this page carries: a crisis phrase is answered with the
// help lines before anything is fetched, so it never reaches the network at all.
const preCrisis = crisisIndex(data.rows, data.sits);

// The same matching the Ask engine uses: a phrase cue is found in the whole sentence, a word cue by its stem.
const rows = data.rows.map((r) => ({
  topics: r.topics,
  phrases: r.cues.filter((c) => c.includes(' ')).map((c) => ' ' + cleanText(c).trim() + ' '),
  words: r.cues.filter((c) => !c.includes(' ')).map(stem),
}));
const ownWords = Object.entries(data.words).map(([id, text]) => [id, [...stems(text)]]);

// Topic id -> how strongly the typed words point at it (a phrase counts double, the topic's own name most).
// "Giving up" is one idea and has nothing to do with the topic Giving, so the pair is read as "quit".
const GIVE_UP = /\b(?:giv(?:e|es|ing|en)|gave)(?:\s+(?:it|them|this|that))?\s+up\b/gi;
function touched(question) {
  const text = cleanText(question), q = stems(question.replace(GIVE_UP, ' quit ')), lit = new Map();
  if (!q.size) return lit;
  const add = (t, n) => lit.set(t, (lit.get(t) || 0) + n);
  for (const r of rows) {
    const n = r.phrases.filter((p) => text.includes(p)).length * 2 + r.words.filter((w) => q.has(w)).length;
    if (n) r.topics.forEach((t) => add(t, n));
  }
  for (const [id, words] of ownWords) if (words.some((w) => q.has(w))) add(id, 3);
  return lit;
}

const el = (tag, cls) => { const e = document.createElement(tag); e.className = cls; e.setAttribute('aria-hidden', 'true'); return e; };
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
  touches.append(el('span', 'ask-touches-ring'), lit.size > SHOWN ? `Your words touch ${lit.size} topics, most of all: `
    : `Your words touch ${lit.size === 1 ? 'one topic' : lit.size === 2 ? 'two topics' : 'three topics'}: `);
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
// The thread under an answer starts at the box's lower edge, wherever that is: the box is one line while an
// answer shows and opens again when the cursor is put in it.
const askline = box.closest('.askline');
new ResizeObserver(() => flow.style.setProperty('--box-h', askline.offsetHeight + 'px')).observe(askline);
// The whole box is the field: a click on its edge or beside the button puts the cursor in the question.
box.closest('.askline').addEventListener('click', (e) => { if (e.target === e.currentTarget || e.target.closest('.ask-bar, .ask-hint') && !e.target.closest('button')) box.focus(); });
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
  box.removeAttribute('aria-invalid');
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

// Asking. The order lives in ask-service.js: the crisis check on the device first (such a question is never sent),
// then the one-time choice, then the answer service or the engine here in the browser. This part draws. The answer is
// written under the question with the thread drawn down to it, and focus moves to the answer's heading, which a screen
// reader then reads; a streamed answer says once, through the answer's status line, when it is whole.
const store = choiceStore();
const modeLine = document.getElementById('ask-mode');
const deviceSwitch = document.getElementById('ask-device');
const privateLine = document.getElementById('ask-private');
const privateText = document.getElementById('ask-private-text');
const answerStatus = document.getElementById('answer-status');
const PRIVATE = { device: privateText.textContent, ai: 'AI answers: your question is sent to Anthropic’s Claude to write the answer.' };

// The switch under the box shows once a choice exists, and the line above it says where a question goes.
function syncMode() {
  const choice = store.choice();
  modeLine.hidden = !choice;
  deviceSwitch.checked = choice !== 'ai';
  privateText.textContent = choice === 'ai' ? PRIVATE.ai : PRIVATE.device;
  privateLine.classList.toggle('is-ai', choice === 'ai');
}
deviceSwitch.addEventListener('change', () => { store.choose(deviceSwitch.checked ? 'device' : 'ai'); syncMode(); });
addEventListener('storage', () => syncMode());   // another tab changed the choice
syncMode();

let slow = 0;   // one timer for the "Asking…" state, shared by every question, so a question that was overtaken cannot set it late
const FINDING = 'Finding lines for your question.', WRITING = 'The guide is writing your answer.';
function busy(state) {
  clearTimeout(slow);
  if (!state) {
    button.removeAttribute('aria-busy');
    buttonName.textContent = 'Ask';
    if (touches.textContent === FINDING || touches.textContent === WRITING) read();
    return;
  }
  button.setAttribute('aria-busy', 'true');
  // On a slow connection the first question waits for the library, and the guide takes a moment to begin: after a
  // moment the button and the line say so.
  const say = () => { buttonName.textContent = 'Asking…'; touches.textContent = state === 'writing' ? WRITING : FINDING; };
  if (buttonName.textContent === 'Asking…') say(); else slow = setTimeout(say, 300);
}

const quiet = (cls, ...kids) => make('p', { class: cls }, ...kids);
const privacyLink = (text) => make('a', { href: root + 'about/privacy/' + (main.hasAttribute('data-explicit') ? 'index.html' : '') + '#ai', text });
let full = false;   // this reply is the first AI answer on this device: it says in a line what wrote it

// Draws the guide's reply so far. `first`: this question's reply has not drawn yet, so the answer opens (and focus moves
// to its heading). `whole`: the reply has ended; only then are its follow-ups offered, since a follow-up carries the
// signed answer, which the end brings. The body is drawn again at every line: a control that had focus gets it back.
function drawGuide(A, question, lines, opts, first, whole) {
  const g = parseGuide(lines.join('\n'));
  if (!whole) g.next = [];
  const had = answerBody.contains(document.activeElement) ? document.activeElement : null;
  const alike = (n, m) => n.className === m.className && n.textContent === m.textContent;
  const controls = () => [...answerBody.querySelectorAll('a, button, summary')];
  const mark = had && { el: had, at: controls().filter((n) => alike(n, had)).indexOf(had) };
  const title = writeGuide({ d: A.d }, answerBody, question, g);
  if (!title) return false;   // nothing to show yet (only the KIND line, or a lead still to come): the body is untouched
  if (first) full = g.kind === 'answer' && !store.told();
  // The full line names the library's checked lines, so it goes only on an answer that quotes them; any other reply,
  // and every later answer, carries the small mark.
  answerBody.prepend(full && g.kind === 'answer'
    ? quiet('answer-ai', 'Written for you by an AI guide, from the library’s checked lines. ', privacyLink('How AI answers work'))
    : !store.told() ? quiet('answer-ai', 'Written by an AI guide. ', privacyLink('How AI answers work'))
      : quiet('answer-ai answer-ai-mark', 'Written by the AI guide'));
  if (first) { present(() => title, { live: true, moveFocus: opts.moveFocus }); return true; }   // focus is on the new heading
  answerTitle.textContent = title;
  document.dispatchEvent(new Event('leaves'));   // the site script marks the lines already kept, before focus goes back
  if (mark) {
    const back = controls().filter((n) => alike(n, mark.el))[mark.at];   // the same control, by its place among its like
    if (back) back.focus({ preventScroll: true });
  }
  return true;
}

const asker = makeAsker({
  fetchFn: (url, init) => fetch(url, init), store, preCrisis, load: () => loadAsk(root), url: root + 'api/ask',
  ui: {
    busy,
    failed(err) {
      console.error('Wisdom Library: the Ask data did not load', err);
      read();
      error.textContent = 'The library did not load. Check your connection, then ask again.';
    },
    // The device's own check draws with the page's fixed lines; the service's event carries its own. A question the
    // service read as a crisis leaves the address, as the device's own crisis questions never enter it.
    crisis(question, ev, early, opts) {
      if (!ev) { show({ d: safetyData(data) }, question, early, opts.moveFocus); return; }
      if (/^#q=/.test(location.hash)) history.replaceState({ held: true }, '', HOME);
      present(() => writeCrisis({ d: safetyData(data) }, answerBody, ev.help, ev.calm), { crisis: true, moveFocus: opts.moveFocus });
    },
    choose(question, opts) {
      pending = { question, opts };
      present(() => { answerBody.replaceChildren(choiceCard()); return 'Answer with AI, or on this device?'; }, { moveFocus: opts.moveFocus });
    },
    device(A, question, result, note, opts) {
      show(A, question, result, opts.moveFocus);
      if (result.crisis) return;
      // A question from the address is never sent again on its own: one press asks the AI guide.
      if (note === 'offer') answerBody.prepend(quiet('answer-note', 'Answered on this device. ', make('button', { class: 'btn-text ask-ai', type: 'button', 'data-q': question, text: 'Ask the AI guide' })));
      else if (note) answerBody.prepend(quiet('answer-note', 'Answered on this device: the AI guide could not answer just now.'));
    },
    lines: (A, question, lines, opts, first) => drawGuide(A, question, lines, opts, first, false),
    end(A, question, lines, opts, first) {
      if (!drawGuide(A, question, lines, opts, first, true)) return false;
      if (full) store.tell();
      document.dispatchEvent(new Event('leaves'));   // the quotes are whole: the site script marks the ones already kept
      answerStatus.textContent = 'The answer is complete.';
      return true;
    },
  },
});
const ask = (question, opts = {}) => asker.ask(question, { moveFocus: true, ...opts });

// The one-time choice, inside the answer area: two buttons and what each means. Until one is pressed nothing is sent;
// the question waits in `pending` and is asked the way chosen.
let pending = null;
function choiceCard() {
  return make('div', { class: 'answer-choice' },
    quiet('choice-what', 'With AI, your question is sent to Anthropic’s Claude to write an answer from the library’s checked lines; our own log is to '
      + 'keep it no more than 30 days, with nothing attached that identifies you. On this device, it never leaves your browser. ', privacyLink('What is sent, and what is kept')),
    make('div', { class: 'choice-actions' },
      make('button', { class: 'btn', type: 'button', 'data-choose': 'ai', text: 'Answer with AI' }),
      make('button', { class: 'btn btn-quiet', type: 'button', 'data-choose': 'device', text: 'Answer on this device' })),
    quiet('choice-later', 'You can change this at any time with “Answer on this device” under the question box.'));
}
answer.addEventListener('click', (e) => {
  const ai = e.target.closest('.ask-ai[data-q]');
  if (ai) { ask(ai.dataset.q); return; }   // asked by a press, so it may be sent
  const b = e.target.closest('[data-choose]');
  if (!b || !pending) return;
  store.choose(b.dataset.choose);
  syncMode();
  const { question, opts } = pending;
  pending = null;
  ask(question, { ...opts, fromAddress: false });   // the press is the ask, also for a question that came from the address
});

// Writes into the answer area: `draw` fills the body and returns the heading. The heading and the starting points step
// away and the box becomes one line holding the question; the thread is drawn from the box down the answer's parts.
// `live`: a reply that will be drawn again as it streams, so its parts do not each tie on again at every line.
function present(draw, { crisis = false, live = false, moveFocus = true } = {}) {
  answerStatus.textContent = '';
  answerTitle.textContent = draw();
  document.dispatchEvent(new Event('leaves'));   // new verses are on the page: the site script marks the ones already kept
  // In a crisis the page shows the helplines and steps everything else back: no verse under them, no lit
  // topics, no prompt to type more, and the wheel and the reading band out of the way.
  main.classList.toggle('in-crisis', crisis);
  // An answer keeps the line that names what the words touched; a crisis clears it with the lit topics.
  if (crisis) { clearTimeout(typing); lit = new Map(); wheel.setLit(new Set()); touches.textContent = ''; }
  main.classList.add('is-answered');
  answer.hidden = false;
  flow.classList.toggle('is-live', live);
  flow.classList.remove('is-drawn');
  void flow.offsetWidth;            // restart the thread's drawing for a new answer
  flow.classList.add('is-drawn');
  if (moveFocus) {
    form.scrollIntoView({ block: 'start', behavior: calm.matches ? 'auto' : 'smooth' });
    answerTitle.focus({ preventScroll: true });
  }
}

// The engine's answer (or the device's own crisis reply).
function show(A, question, result, moveFocus) {
  busy(false);
  present(() => writeAnswer({ d: A && A.d, starts }, answerBody, question, result), { crisis: Boolean(result.crisis), moveFocus });
  // When nothing matched, the answer's heading already says so: the line under the box does not say it twice.
  if (!result.crisis && !result.lines.length) touches.textContent = '';
}

// A follow-up the guide offered (its NEXT items) is asked the way typed words are, and carries the earlier turns.
let follow = false;
form.addEventListener('submit', (e) => {
  e.preventDefault();
  const carry = follow;
  follow = false;
  const question = box.value.trim();
  if (!question) {
    error.textContent = 'Write a few words first, or choose a starting point below.';
    box.setAttribute('aria-invalid', 'true');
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
    box.setAttribute('aria-invalid', 'true');
    box.focus();
    return;
  }
  clearTimeout(typing);
  read();
  // The question is kept in the # part of the address, which a browser never sends to a server. Each new
  // question is one step in the browser's history, so Back returns to the question before it (or to the empty
  // box) and never off the site. A crisis phrase is not kept in the address at all: the address bar and the
  // history are seen by others. Its step holds the plain address, so Back still returns to the empty box.
  if (!answerFor(preCrisis, question).crisis) keep(question);
  else if (history.state && history.state.held) history.replaceState({ held: true }, '', HOME);
  else history.pushState({ held: true }, '', HOME);
  ask(question, { follow: carry });
});

// The page's own address without a question, and the step that keeps a question (or the empty box) in the history.
const HOME = location.pathname + location.search;
function keep(question) {
  const to = question ? '#q=' + encodeURIComponent(question) : HOME;
  const here = question ? location.hash === to : !location.hash && !history.state;
  history[here ? 'replaceState' : 'pushState'](null, '', to);
}

// A starting point, or a follow-up under an AI answer, fills the question and asks it at once, the same path typed
// words take. One listener for the page, because an answer that found nothing offers starting points of its own.
document.addEventListener('click', (e) => {
  const b = e.target.closest('.start[data-ask], .ask-next[data-q]');
  if (!b) return;
  box.value = b.dataset.ask || b.dataset.q;
  follow = b.classList.contains('ask-next');
  grow();
  form.requestSubmit();
});
// The first four starting points, copied for an answer that found nothing.
function starts() {
  const list = document.createElement('ul');
  list.className = 'answer-starts';
  for (const b of [...document.querySelectorAll('.starts .start[data-ask]')].slice(0, 4)) {
    const item = document.createElement('li');
    item.append(b.cloneNode(true));
    list.append(item);
  }
  return list.children.length ? list : null;
}

// "Ask another question" under an answer: the page goes back to the empty question, as one more step in the
// history. Back from an answer does the same without adding a step.
answer.addEventListener('click', (e) => {
  if (!e.target.closest('.ask-again')) return;
  keep('');
  rest();
});
function rest() {
  asker.cancel();   // an answer still on its way is dropped (a stream is closed), and the button goes back to rest
  pending = null;
  clearTimeout(slow);
  button.removeAttribute('aria-busy');
  buttonName.textContent = 'Ask';
  answer.hidden = true;
  flow.classList.remove('is-drawn', 'is-live');
  main.classList.remove('in-crisis', 'is-answered');
  box.value = '';
  box.removeAttribute('aria-invalid');
  error.replaceChildren();
  grow();
  read();
  document.getElementById('top').scrollIntoView({ block: 'start', behavior: calm.matches ? 'auto' : 'smooth' });
  box.focus({ preventScroll: true });
}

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
  const more = document.getElementById('today-more');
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
      const line = leaf.content.querySelector('.verse-feature');
      if (line) today.dataset.pig = line.dataset.pig;   // the card wears the pigment of the line it shows
      today.querySelector('.verse-feature').replaceWith(leaf.content);
      document.dispatchEvent(new Event('leaves'));
      const then = new Date(now.getFullYear(), now.getMonth(), now.getDate() + Math.min(n, 0));
      title.textContent = n > 0 ? 'Another verse' : n < 0 ? then.toLocaleDateString(undefined, { weekday: 'long' }) + '’s verse' : 'Today’s verse';
      date.textContent = then.toLocaleDateString(undefined, { weekday: 'long', day: 'numeric', month: 'long' });
      date.hidden = n > 0;
      for (const knot of knots) knot.setAttribute('aria-pressed', String(n <= 0 && Number(knot.dataset.back) === -n));
      more.hidden = false;
      if (moveFocus) title.focus();   // the heading is read out, and the new verse follows it
    })
    .catch((err) => {
      console.error('Wisdom Library: the verse for today did not load', err);
      if (moveFocus && mine === shown) { if (n > 0) turn = (turn + round - 1) % round; note('That verse did not load. Check your connection, then try again.'); }   // only when the reader asked for it
    });
  show(0, false);
  next.addEventListener('click', () => { turn = (turn + 1) % round; show(turn, true); });
}

// Continue reading: the place the reader page keeps on this device. With nothing kept (or storage off) the card
// keeps its resting offer, the first chapter of the Gita.
// The kept chapter is found among its text's chapters (the page carries their addresses), and the strip shows
// that text's chapters with the kept one ringed. The same drawing as strip() in pages_home.py.
function strip(n, at) {
  const ns = 'http://www.w3.org/2000/svg', w = 440, pad = 8, step = (w - pad * 2) / Math.max(1, n - 1), x = (i) => (pad + i * step).toFixed(1);
  const svg = document.createElementNS(ns, 'svg');
  svg.setAttribute('class', 'cont-strip');
  svg.setAttribute('viewBox', `0 0 ${w} 36`);
  svg.setAttribute('aria-hidden', 'true');
  const add = (tag, attrs) => { const e = document.createElementNS(ns, tag); for (const k in attrs) e.setAttribute(k, attrs[k]); svg.append(e); };
  add('line', { class: 'base', x1: pad, x2: w - pad, y1: 18, y2: 18 });
  add('line', { class: 'done', x1: pad, x2: x(at), y1: 18, y2: 18 });
  for (let i = 0; i < n; i++) add('line', { class: i <= at ? 'read' : 'tick', x1: x(i), x2: x(i), y1: 10, y2: 26 });
  add('circle', { class: 'ring', cx: x(at), cy: 18, r: 6 });
  return svg;
}
const place = readingPlace();
if (place) {
  document.getElementById('cont-name').textContent = place.name;
  let where = place.ref ? 'At verse ' + place.ref : '';
  try {
    for (const [unit, paths] of JSON.parse(document.getElementById('cont-data').textContent)) {
      const at = paths.indexOf(place.path);
      if (at < 0) continue;
      document.getElementById('cont-strip').append(strip(paths.length, at));
      where = (where ? where + ', ' : '') + `${at + 1} of ${paths.length} ${unit}`;
      break;
    }
  } catch (err) { /* without the chapter list the card still names the place */ }
  document.getElementById('cont-ref').textContent = where;
  document.getElementById('cont-go').href = place.href;
  document.getElementById('cont-rest').hidden = true;
  document.getElementById('cont-place').hidden = false;
}

// Lines to live by: a small turner through the lines the page was built with. Without this script the first
// line shows, with the link to all of them. The new line's reference is said once through the card's status line.
const linesCard = document.querySelector('.lines-card');
if (linesCard) {
  const items = [...linesCard.querySelectorAll('.line-item')];
  const pager = linesCard.querySelector('.pager');
  const count = linesCard.querySelector('.pager-count');
  const live = document.getElementById('lines-live');
  let at = 0;
  if (items.length > 1) {
    pager.hidden = false;
    pager.addEventListener('click', (e) => {
      const b = e.target.closest('[data-step]');
      if (!b) return;
      items[at].hidden = true;
      at = (at + Number(b.dataset.step) + items.length) % items.length;
      items[at].hidden = false;
      count.textContent = `${at + 1} of ${items.length}`;
      live.textContent = `Line ${at + 1} of ${items.length}: ${items[at].querySelector('.leaf-ref a').textContent}`;
    });
  }
}

// A question carried in the address (from a starting point on another page, or a saved link) is asked on arrival.
function fromAddress() {
  const m = /^#q=(.*)$/.exec(location.hash);
  // Back to the plain address while an answer shows: the empty box again. (Another # on the page, such as the
  // skip link's, leaves the answer alone.)
  if (!m) { if (!location.hash && !answer.hidden) rest(); return; }
  let question = '';
  try { question = decodeURIComponent(m[1]).slice(0, 500).trim(); } catch (err) { return; }
  if (!question || question === box.value.trim() && !answer.hidden) return;
  box.value = question;
  grow();
  read();
  ask(question, { fromAddress: true });
}
addEventListener('hashchange', fromAddress);
addEventListener('popstate', fromAddress);
fromAddress();
