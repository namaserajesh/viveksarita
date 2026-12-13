// The home page: the question box, the topics wheel that answers to it, the answer itself, and the
// reading band under them (today's verse, the place kept on this device, a few lines to live by).

import { stems, touchedTopics, wheelIndex } from './ask-core.js';
import { answerFor, crisisIndex, loadAsk, readsHere } from './ask.js';
import { appendHelp, safetyData, writeAnswer } from './answer.js';
import { choiceStore, makeAsker } from './ask-service.js';
import { branchOf, newId, newThread, stepOf, threadStore, withStep } from './thread.js';
import { el as make } from './dom.js';
import { guideDrawer, privateNote } from './ask-page.js';
import { takeIntent } from './intent.js';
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
// The crisis rule, read on the device from the lexicon this page carries: it decides when an answer gets the help
// lines at its end, and keeps such a question out of the address bar and the history.
const preCrisis = crisisIndex(data.rows, data.sits);

// The same matching the Ask engine uses: a phrase cue is found in the whole sentence, a word cue by its stem.
const wheelWords = wheelIndex(data);
const touched = (question) => touchedTopics(wheelWords, question);

const el = (tag, cls) => { const e = document.createElement(tag); e.className = cls; e.setAttribute('aria-hidden', 'true'); return e; };
let lit = new Map();      // topics the typed question touches, with their strength
const SHOWN = 3;          // the wheel lights every topic touched; the line under the box names the strongest few

function sayTouches(question) {
  touches.textContent = '';
  if (!lit.size) {
    touches.textContent = stems(question).size && /[a-z]/i.test(question) ? 'Nothing matches those words yet. Add a few more, or pick a starting point.' : resting.touches;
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
function grow(field = box) {
  if (CSS.supports('field-sizing', 'content')) return;   // the browser sizes the box itself
  field.style.height = 'auto';
  field.style.height = field.scrollHeight + 'px';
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
  if (e.key === 'Escape' && stopAsking()) { e.preventDefault(); return; }   // Escape stops a question on its way
  if (e.key !== 'Enter' || e.shiftKey || e.isComposing || e.keyCode === 229) return;
  e.preventDefault();
  form.requestSubmit();
});

// Asking. The order lives in ask-service.js: the crisis check on the device first (it adds the help lines at the end),
// then the answer service (or the engine here in the browser, where there is no service or the reader set it). This part draws. The answer is
// written under the question with the thread drawn down to it, and focus moves to the answer's heading, which a screen
// reader then reads; a streamed answer says once, through the answer's status line, when it is whole.
//
// A conversation (task #213, plan items 1 to 4 of PR B, 2026-12-05): the answers stand one under another as a list of
// exchanges, each an article with its own heading, and under the latest one a box asks a follow-up. The first exchange
// is the page's own heading and body (#answer-title, #answer-body); each follow-up gets an article of its own. The
// thread is kept in this tab (thread.js), and each answer is one step in the browser's history.
const store = choiceStore();
const threads = threadStore();
const privateLine = document.getElementById('ask-private');
const answerStatus = document.getElementById('answer-status');
const threadList = document.getElementById('answer-thread');
const firstItem = threadList.firstElementChild;
const followArea = document.getElementById('answer-follow');
const followForm = document.getElementById('ask-follow');
const followBox = document.getElementById('ask-follow-q');
const followButton = followForm.querySelector('button[type="submit"]');
const followName = document.getElementById('ask-follow-name');
const followError = document.getElementById('ask-follow-error');
const followStage = document.getElementById('ask-follow-stage');
const staleNote = document.getElementById('answer-stale');
// Under the box: the "Private" line, only where answers stay on this device (ask-page.js).
const syncLabel = privateNote({ store, privateLine, win: window });

// The conversation on the page. `thread` is the one kept in this tab (null before the first answer); `shown` how many
// of its exchanges are on screen; `stale` whether its first answer was written against another library build (true),
// this one (false), or not yet known (null). `pending` is the
// question being answered: { q, at, conv, build }, `at` the place it takes (0 starts a conversation). `slot`
// is where that answer is drawn, made on its first drawing; `screen` the thread and step the list shows, when it
// shows exactly a thread's first steps.
let thread = null, shown = 0, stale = false, pending = null, slot = null, screen = null;
const following = () => Boolean(pending && pending.at > 0);
function begin(question, at) {
  pending = { q: question, at, conv: at && thread ? thread.id : newId(), build: null };
  slot = null;
}

let slow = 0;   // one timer for the "Asking…" state, shared by every question, so a question that was overtaken cannot set it late
// While an answer is prepared, the line under the box names the stage and one bar moves on: reading the question,
// finding verses (the guide is asked), writing (lines arrive). The answer is drawn once, when it is whole, so the page
// does not redraw at every line (decided 2026-11-22: the redraws made the page blink). The bar creeps on slowly within
// each stage so it never looks stuck, and fills when the answer is shown. A follow-up shows its stage under the
// follow-up box, in its own quiet line (not a live region: the stages are not read out one by one).
const READING = 'Reading your question.', FINDING = 'Finding verses for you.', WRITING = 'Writing your answer.';
const STAGES = new Set([READING, FINDING, WRITING]);
const bar = document.getElementById('ask-progress');
let at = 0, cap = 0, creep = 0;
// A guide answer can take up to a minute: while one is on its way a quiet Stop beside the bar (and Escape in the box)
// drops it and keeps the words in the box, to change or send again.
const stopButton = make('button', { class: 'btn-text ask-stop', type: 'button', text: 'Stop', hidden: '' });
bar.after(stopButton);
stopButton.addEventListener('click', () => stopAsking());
// The follow-up box has its own Stop beside its button, shown the same way.
const followStop = make('button', { class: 'btn-text ask-stop', type: 'button', text: 'Stop', hidden: '' });
followButton.after(followStop);
followStop.addEventListener('click', () => stopAsking());
function stopAsking() {
  const asking = button.getAttribute('aria-busy') === 'true', askingFollow = followButton.getAttribute('aria-busy') === 'true';
  if (!asking && !askingFollow) return false;
  submits++; asker.cancel(); clearTimeout(slow); busy(false); pending = null;
  (askingFollow ? followBox : box).focus();
  return true;
}
function progress(value, ceiling = value) {
  at = Math.max(at, value); cap = Math.max(cap, ceiling);
  bar.style.setProperty('--at', at / 100);
  bar.setAttribute('aria-valuenow', String(Math.round(at)));
}
function busy(state) {
  clearTimeout(slow);
  if (!state) {
    clearInterval(creep); creep = 0;
    button.removeAttribute('aria-busy'); button.removeAttribute('aria-disabled'); stopButton.hidden = true;
    buttonName.textContent = 'Ask';
    followButton.removeAttribute('aria-busy'); followButton.removeAttribute('aria-disabled'); followStop.hidden = true;
    followName.textContent = 'Ask';
    followStage.textContent = '';
    if (STAGES.has(touches.textContent)) read();
    if (!bar.hidden) { progress(100); setTimeout(() => { if (!button.hasAttribute('aria-busy')) bar.hidden = true; }, 250); }
    return;
  }
  if (following()) {
    followButton.setAttribute('aria-busy', 'true'); followButton.setAttribute('aria-disabled', 'true');
    const say = () => { followName.textContent = 'Asking…'; followStage.textContent = state === 'writing' ? FINDING : READING; followStop.hidden = false; };
    if (followName.textContent === 'Asking…') say(); else slow = setTimeout(say, 300);
    return;
  }
  button.setAttribute('aria-busy', 'true'); button.setAttribute('aria-disabled', 'true');
  // A device answer comes at once: the stage and the bar show only after a moment, so a quick answer never flashes them.
  const say = () => {
    buttonName.textContent = 'Asking…';
    if (state === 'writing') { touches.textContent = FINDING; progress(15, 45); } else { touches.textContent = READING; progress(5, 15); }
    if (bar.hidden) { at = 0; cap = 0; progress(state === 'writing' ? 15 : 5, state === 'writing' ? 45 : 15); bar.hidden = false; }
    if (!creep) creep = setInterval(() => { if (at < cap) progress(Math.min(cap, at + 1)); }, 400);
    stopButton.hidden = false;
  };
  if (buttonName.textContent === 'Asking…') say(); else slow = setTimeout(say, 300);
}
// Each line of the reply moves the bar on; nothing is drawn until the reply is whole.
function writing(lines) {
  if (following()) { if (followButton.hasAttribute('aria-busy')) followStage.textContent = WRITING; return; }
  if (touches.textContent !== WRITING && button.hasAttribute('aria-busy')) touches.textContent = WRITING;
  const n = lines.filter((l) => l.trim()).length;
  progress(Math.min(90, 45 + n * 3), 92);
}

const quiet = (cls, ...kids) => make('p', { class: cls }, ...kids);
// The exchange the pending answer is drawn in: the page's own heading and body for the first, a new article for a
// follow-up, placed after the exchanges of its branch (any shown after them step away).
function target() {
  if (slot) return slot;
  if (!following()) {
    trim(1);
    slot = { li: firstItem, title: answerTitle, body: answerBody, first: true };
  } else {
    trim(pending.at);
    slot = exchange(pending.at, true);
    threadList.append(slot.li);
  }
  screen = null;
  return slot;
}
// A follow-up's exchange, number `n` (0-based), empty.
function exchange(n, fresh) {
  const id = 'answer-title-' + (n + 1);
  const title = make('h2', { id, tabindex: '-1' });
  const body = make('div', { class: 'exchange-body' });
  const li = make('li', { class: fresh ? 'exchange is-new' : 'exchange' }, make('article', { 'aria-labelledby': id }, title, body));
  return { li, title, body, first: false };
}
// Leaves the first `n` exchanges on screen.
function trim(n) { while (threadList.children.length > Math.max(1, n)) threadList.lastElementChild.remove(); }

// The guide's reply so far, drawn again at every line (ask-page.js), into the pending exchange.
const drawGuide = guideDrawer({ body: () => target().body, title: () => target().title, present,
  leaves: () => document.dispatchEvent(new Event('leaves')), active: () => document.activeElement });

// Whether questions now go to the guide: null until the probe answers (ask-service.js reports it before any question).
let guideOn = null;
const asker = makeAsker({
  fetchFn: (url, init) => fetch(url, init), store, preCrisis, load: () => loadAsk(root), url: root + 'api/ask',
  log: (why) => console.info('Vivek Sarita: answered on this device:', why),
  ui: {
    busy,
    service: (on) => { guideOn = on; syncLabel(on); },   // before any question is sent, and when the service fails for the visit
    failed(err) {
      console.error('Vivek Sarita: the Ask data did not load', err);
      read();
      (following() ? followError : error).textContent = 'The library did not load. Check your connection, then ask again.';
    },
    // A crisis or abuse question the library's data could not load for: no answer can be drawn, so the help lines,
    // with the page's fixed lines, stand where the answer would. The question leaves the address.
    crisis(question, ev, early, opts) {
      if (/^#q=/.test(location.hash)) history.replaceState({ held: true }, '', HOME);   // never kept in the address, however it came
      show({ d: safetyData(data) }, question, early, opts.moveFocus);
    },
    // A crisis or abuse answer, drawn as any answer is: the help lines are added at its end, and the question leaves
    // the address (a question the service read as a crisis may have come from it).
    help(question, help, early, opts) {
      if (/^#q=/.test(location.hash)) history.replaceState({ held: true }, '', HOME);
      appendHelp({ d: safetyData(data) }, target().body, help, early);
    },
    device(A, question, result, note, opts) {
      if (pending && A && A.d) pending.build = A.d.id;
      show(A, question, result, opts.moveFocus);
      const body = target().body;
      // A question from the address is never sent again on its own: one press asks the guide for the full answer.
      if (note === 'offer') body.prepend(quiet('answer-note', 'A short answer, worked out on this device. ', make('button', { class: 'btn-text ask-ai', type: 'button', 'data-q': question, text: 'Get the full answer' })));
      // A follow-up answered here stands alone: the guide does not remember it, and the next follow-up carries on from
      // the guide's last answer (plan item 4).
      else if (following()) body.prepend(quiet('answer-note', note ? 'The guide could not answer just now, so this short answer was worked out on this device. The guide will not remember it.'
        : 'Worked out on this device, from this question alone. The guide will not remember it.'));
      // A tab opened before the library was updated: only a reload brings the guide back.
      else if (note === 'build') body.prepend(quiet('answer-note', 'The library was updated after this page opened, so this short answer was worked out on this device. ',
        make('button', { class: 'btn-text ask-reload', type: 'button', text: 'Reload the page' }), ' for the guide’s answer.'));
      // The device reads English only: a question in Hindi or Marathi script gets no answer from it, so the page says why
      // and offers the guide again, in place of a "nothing matches" answer that names the wrong cause.
      // "Ask the guide again" only where a second try may work (ask-service.js: 'retry').
      else if (note && !readsHere(preCrisis, question)) {
        target().title.textContent = 'The guide could not answer just now';
        body.replaceChildren(quiet('answer-note answer-note-error',
          note === 'retry' ? 'Answers on this device read English only. Ask again in a minute, write it in English, or '
            : 'Answers on this device read English only. Write it in English, or ',
          searchLink(question, 'search these words'), '.', ...(note === 'retry' ? [' ', againButton(question)] : [])));
      }
      else if (note) body.prepend(quiet('answer-note', 'The guide could not answer just now, so this short answer was worked out on this device. ', ...(note === 'retry' ? [againButton(question)] : [])));
    },
    lines: (A, question, lines) => { writing(lines); return false; },   // drawn once, by end()
    end(A, question, lines, opts, first) {
      if (pending && A && A.d) pending.build = A.d.id;
      if (!drawGuide(A, question, lines, opts, first, true)) return false;
      // When the guide asked a question back, the box under it takes the reader's answer, so its label says so.
      const followLabel = document.querySelector('.ask-follow-label');
      if (followLabel) followLabel.textContent = target().title?.textContent === 'One question first' ? 'Your answer' : 'Ask a follow-up';
      document.dispatchEvent(new Event('leaves'));   // the quotes are whole: the site script marks the ones already kept
      answerStatus.textContent = 'The answer is complete.';
      return true;
    },
    // The answer is drawn: it becomes a step of the thread, kept in this tab with what the service signed for it.
    // A crisis or abuse answer is a step like any other, with the follow-up box under it; the service signs no
    // token for it (null), so the next follow-up is sent without it.
    settled(question, { via, token }) {
      const p = pending;
      if (!p || !slot) return;
      const step = { q: question, title: slot.title.textContent, html: snapshot(slot.body), token };
      if (!p.at || !thread || thread.id !== p.conv) { thread = newThread(p.conv, p.build); stale = false; }
      thread = withStep(thread, p.at, step);
      shown = p.at + 1;
      screen = { id: thread.id, n: shown };
      threads.save(thread);
      history.replaceState({ conv: thread.id, step: shown }, '', location.href);
      if (p.at) { followBox.value = ''; grow(followBox); }
      follow();
    },
  },
});
const ask = (question, opts = {}) => asker.ask(question, { moveFocus: true, ...opts });
// Once the page is idle, one bodiless GET asks whether the answer service is here, so the line under the box can name the
// AI guide (ask-service.js serviceProbe, shared with a question asked meanwhile; the answer reaches the line through
// ui.service). A question asked before then sets the line itself, before it is sent.
(window.requestIdleCallback || ((f) => setTimeout(f, 200)))(() => asker.here());

answer.addEventListener('click', (e) => {
  if (e.target.closest('.ask-reload')) { location.reload(); return; }
  const ai = e.target.closest('.ask-ai[data-q]');
  if (ai) { begin(ai.dataset.q, 0); ask(ai.dataset.q, { branch: [] }); }   // asked by a press, so it may be sent
});

// An exchange as it was drawn, for the tab's copy: its markup, every quote already written out. The way to a new
// conversation is drawn once, under the thread, so the body's own is left out.
function snapshot(body) {
  const copy = body.cloneNode(true);
  for (const n of copy.querySelectorAll('.answer-again')) n.remove();
  return copy.innerHTML;
}
// A kept exchange back on the page. The markup is the page's own, written by this script into this tab's storage;
// it is still read as inert markup, and anything that could run is dropped.
function unpack(html) {
  const t = document.createElement('template');
  t.innerHTML = html;
  for (const n of t.content.querySelectorAll('script, style, iframe, object, embed, link, meta, form')) n.remove();
  for (const n of t.content.querySelectorAll('*')) {
    for (const a of [...n.attributes]) if (/^on/i.test(a.name) || /^\s*javascript:/i.test(a.value)) n.removeAttribute(a.name);
  }
  return t.content;
}

// Under the thread: the follow-up box under the latest answer; a thread written against an earlier library build says so instead of taking follow-ups
// (its signed turns would not be accepted, and an answer with no context would be worse than none). The NEXT chips
// stay under the latest answer only, and only where a follow-up can be asked.
function follow() {
  const open = shown > 0 && stale === false;
  followArea.hidden = answer.hidden;
  followForm.hidden = !open;
  staleNote.hidden = stale !== true;
  for (const n of threadList.querySelectorAll('.answer-again')) n.remove();
  const items = [...threadList.children];
  items.forEach((li, i) => { if (i < items.length - 1 || !open) for (const n of li.querySelectorAll('.answer-next')) n.remove(); });
}

// Writes into the answer area: `draw` fills the pending exchange's body and returns its heading. For the first
// exchange the heading and the starting points step away and the box becomes one line holding the question; the
// thread is drawn from the box down the answer's parts. A follow-up's exchange fades in under the one before.
// `live`: a reply that will be drawn again as it streams, so its parts do not each tie on again at every line.
function present(draw, { live = false, moveFocus = true } = {}) {
  const s = target();
  answerStatus.textContent = '';
  let heading = draw(s.body);
  // A follow-up's heading names its question, so the thread reads as questions and answers. A heading that does not
  // (nothing matched, the guide asked one question first) moves into the body as its first line.
  if (!s.first && pending) {
    const asked = '“' + (pending.q.length > 90 ? pending.q.slice(0, 87).trimEnd() + '…' : pending.q) + '”';
    if (!heading.includes(asked)) { s.body.prepend(make('p', { class: 'answer-kind', text: heading })); heading = asked; }
  }
  s.title.textContent = heading;
  document.dispatchEvent(new Event('leaves'));   // new verses are on the page: the site script marks the ones already kept
  // An answer keeps the line that names what the words touched, a crisis or abuse answer too: the page looks the
  // same for every answer.
  main.classList.add('is-answered');
  answer.hidden = false;
  flow.classList.toggle('is-live', live);
  flow.classList.remove('is-restored');
  if (s.first) {
    flow.classList.remove('is-drawn');
    void flow.offsetWidth;            // restart the thread's drawing for a new answer
    flow.classList.add('is-drawn');
  }
  followArea.hidden = false;
  followForm.hidden = true;           // until the answer is settled
  staleNote.hidden = true;
  if (moveFocus) {
    if (s.first) form.scrollIntoView({ block: 'start', behavior: calm.matches ? 'auto' : 'smooth' });
    else s.li.scrollIntoView({ block: 'start', behavior: calm.matches ? 'auto' : 'smooth' });
    s.title.focus({ preventScroll: true });
  }
}

// The engine's answer (or, when the data did not load for a crisis or abuse question, the help lines alone).
function show(A, question, result, moveFocus) {
  busy(false);
  present((body) => writeAnswer({ d: A && A.d, starts }, body, question, result), { moveFocus });
  // When nothing matched, the answer's heading already says so: the line under the box does not say it twice.
  if (!result.crisis && !result.lines.length && !following()) touches.textContent = '';
}

// The first `n` exchanges of a kept thread, back on the page as they were shown: Back, Forward and a reload. Nothing is
// asked again. Focus goes to the heading of the last one shown.
function restore(t, n, moveFocus = true) {
  // An answer still on its way is dropped first, even when the step asked for is the one on screen: Back pressed while
  // a follow-up is pending must not let that answer arrive and overwrite the step returned to (Codex review, PR #130).
  submits++;   // a question still waiting on the probe is dropped
  asker.cancel();   // and an answer still on its way
  if (screen && screen.id === t.id && screen.n === n && thread === t && !answer.hidden) { busy(false); pending = null; slot = null; return; }   // already on screen
  busy(false);
  pending = null; slot = null;
  if (!thread || thread.id !== t.id) stale = null;   // a thread from before this page loaded: its build is checked below
  thread = t; shown = n;
  trim(1);
  answerTitle.textContent = t.steps[0].title;
  answerBody.replaceChildren(unpack(t.steps[0].html));
  let last = { li: firstItem, title: answerTitle, first: true };
  for (let i = 1; i < n; i++) {
    const x = exchange(i, false);
    x.title.textContent = t.steps[i].title;
    x.body.replaceChildren(unpack(t.steps[i].html));
    threadList.append(x.li);
    last = x;
  }
  screen = { id: t.id, n };
  error.replaceChildren(); followError.replaceChildren();
  answerStatus.textContent = '';
  box.value = t.steps[0].q;
  grow();
  read();
  main.classList.add('is-answered');
  answer.hidden = false;
  flow.classList.add('is-drawn', 'is-restored');   // the parts do not tie on again
  flow.classList.remove('is-live');
  document.dispatchEvent(new Event('leaves'));
  follow();
  if (stale === null) {
    loadAsk(root).then((A) => { if (thread === t) { stale = A.d.id !== t.build; follow(); } })
      .catch(() => { if (thread === t) { stale = false; follow(); } });   // a question then says the library did not load
  }
  if (moveFocus) {
    if (last.first) form.scrollIntoView({ block: 'start', behavior: 'auto' });
    else last.li.scrollIntoView({ block: 'start', behavior: 'auto' });
    last.title.focus({ preventScroll: true });
  }
}

// The guide reads Hindi and Marathi in Devanagari and answers in them; the engine on this device matches English
// words only. So a question in another script is stopped with a straight answer and a way on only where it would
// be answered here: answers set to this device, or no guide behind the page. Until the probe answers it goes on,
// as the guide is the default. A probe that timed out or failed is not kept, so before stopping the question the
// probe is asked again (a clear answer is kept and costs nothing). A crisis phrase in Hindi or Marathi always goes
// on to the answer and its help lines, and a request the engine answers with a fixed reply in that language (a forecast,
// a side in politics) goes on to it (ask.js readsHere). Resolves to false when the question was stopped (or overtaken
// meanwhile).
async function fit(question, field, said, mine) {
  const otherScript = !readsHere(preCrisis, question);
  if (otherScript && guideOn === false && store.choice() !== 'device') {
    await asker.here();
    if (mine !== submits) return false;   // the reader asked something else, or chose a starting point, while it waited
  }
  const deviceOnly = store.choice() === 'device' || guideOn === false;
  if (deviceOnly && otherScript) {
    const find = searchLink(question, 'search for these words');
    // the reader's own setting can be changed on the Disclaimer page; a guide that is off for now cannot be turned on
    if (store.choice() === 'device') {
      const setting = document.createElement('a');
      setting.href = root + 'about/disclaimer/' + (main.hasAttribute('data-explicit') ? 'index.html' : '') + '#device';
      setting.textContent = 'turn on answers from the guide';
      said.append('Answers on this device read English only. Write it in English, ', setting, ', or ', find, ' (search reads Sanskrit).');
    } else said.append('The guide is not answering right now, and answers on this device read English only. Write it in English, or ', find, ' (search reads Sanskrit).');
    field.setAttribute('aria-invalid', 'true');
    field.focus();
    return false;
  }
  return true;
}

// A link to the search page for these words, and the button that asks the guide again for this question.
function searchLink(question, words) {
  const find = document.createElement('a');
  find.href = root + 'search/' + (main.hasAttribute('data-explicit') ? 'index.html' : '') + '#q=' + encodeURIComponent(question);
  find.textContent = words;
  return find;
}
const againButton = (question) => make('button', { class: 'btn-text ask-ai', type: 'button', 'data-q': question, text: 'Ask the guide again' });

// A question typed in the box at the top starts a new conversation.
let submits = 0;   // counts submits, so one that waited on the probe gives way to any made meanwhile
form.addEventListener('submit', async (e) => {
  e.preventDefault();
  const mine = ++submits;
  const question = box.value.trim();
  // A second press while the same question is on its way sends nothing more (the first may already be paid for).
  if (button.getAttribute('aria-busy') === 'true' && pending && pending.q === question) return;
  if (!question) {
    error.textContent = 'Write a few words first, or choose a starting point below.';
    box.setAttribute('aria-invalid', 'true');
    box.focus();
    return;
  }
  error.replaceChildren();
  if (!(await fit(question, box, error, mine))) return;
  clearTimeout(typing);
  read();
  // The question is kept in the # part of the address, which a browser never sends to a server. Each new
  // question is one step in the browser's history, so Back returns to the question before it (or to the empty
  // box) and never off the site. A crisis phrase is not kept in the address at all: the address bar and the
  // history are seen by others. Its step holds the plain address, so Back still returns to the empty box.
  if (!answerFor(preCrisis, question).crisis) keep(question);
  else if (history.state && history.state.held) history.replaceState({ held: true }, '', HOME);
  else history.pushState({ held: true }, '', HOME);
  begin(question, 0);
  ask(question, { branch: [] });
});

// A follow-up, typed under the latest answer or one of the guide's NEXT chips: it carries the signed answers of the
// thread on screen (after Back, only the branch on screen), and takes the next step in the history, even when the
// same words were asked just before.
followForm.addEventListener('submit', async (e) => {
  e.preventDefault();
  const mine = ++submits;
  const question = followBox.value.trim();
  // A second press while the same follow-up is on its way sends nothing more, as in the main box.
  if (followButton.getAttribute('aria-busy') === 'true' && pending && pending.q === question) return;
  if (!question) {
    followError.textContent = 'Write a few words first.';
    followBox.setAttribute('aria-invalid', 'true');
    followBox.focus();
    return;
  }
  followError.replaceChildren();
  if (!thread || !shown || stale !== false) return;
  if (!(await fit(question, followBox, followError, mine))) return;
  if (!answerFor(preCrisis, question).crisis) history.pushState(null, '', '#q=' + encodeURIComponent(question));
  else history.pushState({ held: true }, '', HOME);
  begin(question, shown);
  ask(question, { branch: branchOf(thread, shown) });
});
followBox.addEventListener('input', () => { grow(followBox); followError.replaceChildren(); followBox.removeAttribute('aria-invalid'); });
followBox.addEventListener('keydown', (e) => {
  if (e.key === 'Escape' && stopAsking()) { e.preventDefault(); return; }   // Escape stops a follow-up on its way
  if (e.key !== 'Enter' || e.shiftKey || e.isComposing || e.keyCode === 229) return;
  e.preventDefault();
  followForm.requestSubmit();
});

// The page's own address without a question, and the step that keeps a question (or the empty box) in the history.
const HOME = location.pathname + location.search;
function keep(question) {
  const to = question ? '#q=' + encodeURIComponent(question) : HOME;
  const here = question ? location.hash === to : !location.hash && !history.state;
  history[here ? 'replaceState' : 'pushState'](null, '', to);
}

// A starting point fills the question box and asks it at once, the same path typed words take; a follow-up the guide
// offered under the latest answer is asked through the follow-up box. One listener for the page, because an answer
// that found nothing offers starting points of its own.
document.addEventListener('click', (e) => {
  const b = e.target.closest('.start[data-ask], .ask-next[data-q]');
  if (!b) return;
  if (b.classList.contains('ask-next') && !followForm.hidden) {
    followBox.value = b.dataset.q;
    grow(followBox);
    followForm.requestSubmit();
    return;
  }
  box.value = b.dataset.ask || b.dataset.q;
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

// "Start a new conversation" (above the answer and under the thread): the page goes back to the empty question, as
// one more step in the history, and the conversation kept in this tab is deleted. Back from an answer to the plain
// address shows the empty box too, but keeps the conversation for Forward.
answer.addEventListener('click', (e) => {
  if (!e.target.closest('.ask-again')) return;
  threads.clear();
  thread = null;
  keep('');
  rest();
});
function rest() {
  submits++;   // a question still waiting on the probe is dropped
  asker.cancel();   // an answer still on its way is dropped (a stream is closed), and the button goes back to rest
  clearTimeout(slow);
  busy(false);
  pending = null; slot = null; screen = null; shown = 0; stale = false;
  answer.hidden = true;
  trim(1);
  followArea.hidden = true;
  followBox.value = '';
  followBox.removeAttribute('aria-invalid');
  followError.replaceChildren();
  flow.classList.remove('is-drawn', 'is-live', 'is-restored');
  main.classList.remove('is-answered');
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
      knot.addEventListener('click', () => { turn = 0; show(-back, false, knot); });   // focus stays on the knot; the new line is announced
      knots.push(knot);
      const item = document.createElement('li');
      item.append(knot);
      list.append(item);
    }
    week.append(list);
    week.hidden = false;
  }
  // `n` is 0 for today, a day back for a knot of the week (-1 is yesterday), a step on for "Another verse".
  // `by` is the control pressed, if any: it shows it is busy until the line arrives, and the card then marks itself
  // .is-turning so the new line comes up into it (motion.css); the line put in place on load does not.
  const say = (text) => { const live = document.getElementById('copy-live'); if (live) { live.textContent = ''; live.textContent = text; } };
  const show = (n, moveFocus, by = null) => {
    const mine = ++shown;
    for (const b of [next, ...knots]) b.removeAttribute('aria-busy');
    if (by) by.setAttribute('aria-busy', 'true');
    return fetch(`${root}assets/data/today/${(((day + n) % round) + round) % round}.html`)
    .then((r) => { if (!r.ok) throw new Error('HTTP ' + r.status); return r.text(); })
    .then((html) => {
      if (mine !== shown) return;   // a later press has already asked for another line
      if (by) today.classList.add('is-turning');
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
      else if (by) say(title.textContent + '. ' + (today.querySelector('.verse-en')?.textContent || ''));
    })
    .catch((err) => {
      console.error('Vivek Sarita: the verse for today did not load', err);
      if (by && mine === shown) { if (n > 0) turn = (turn + round - 1) % round; note('That verse did not load. Check your connection, then try again.'); }   // only when the reader asked for it
    })
    .finally(() => { if (by && mine === shown) by.removeAttribute('aria-busy'); });
  };
  show(0, false);
  next.addEventListener('click', () => { turn = (turn + 1) % round; show(turn, true, next); });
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
// A history entry of the conversation kept in this tab (Back, Forward, a reload) shows that step of it again, from
// what was kept, and asks nothing.
function fromHistory() {
  const state = history.state;
  if (state && typeof state.conv === 'string') {
    const kept = thread && thread.id === state.conv ? thread : threads.load();
    const n = stepOf(state, kept);
    if (n) { restore(kept, n); return; }
  }
  fromAddress();
}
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
  // A starting point followed from another page marked its question (intent.js): that one is a deliberate ask. Any other
  // question in the address (a reload, Back, Forward, a typed or shared link) is never sent on its own.
  begin(question, 0);
  ask(question, { fromAddress: !takeIntent(question, () => sessionStorage), branch: [] });
}
addEventListener('hashchange', fromHistory);
addEventListener('popstate', fromHistory);
fromHistory();

// A story for today (tools/sitegen/stories.py): the band exists only once the round has its stories. The built page
// shows the first; the reader's own date picks the day's story from one small file, as today's verse does. A failed
// fetch leaves the built-in story, which is still a good one.
const storyBand = document.querySelector('.story-today');
const storyRound = storyBand ? Number(storyBand.dataset.days) : 0;
if (storyRound) {
  const now = new Date();
  const day = Math.floor(Date.UTC(now.getFullYear(), now.getMonth(), now.getDate()) / 864e5);
  fetch(`${root}assets/data/story-days/${day % storyRound}.html`)
    .then((r) => { if (!r.ok) throw new Error('HTTP ' + r.status); return r.text(); })
    .then((html) => {
      const leaf = document.createElement('template');
      leaf.innerHTML = html;   // written by the site's own build, from the same function that drew the built-in card
      const card = leaf.content.querySelector('.story-card');
      if (card) storyBand.querySelector('.story-card').replaceWith(card);
    })
    .catch(() => {});
}
