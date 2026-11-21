// The home page's drawing side of AI answers (web/js/ask-page.js and web/js/intent.js), on a small stand-in for the
// document: the streamed reply (follow-ups only once whole, which line says an AI wrote it, focus kept across redraws),
// the "Answer on this device" switch and the storage listener, the one-time choice asking the waiting question, and the
// one-shot marker that lets a starting point ask while a reload never sends.
//   node --test "service/test/*.test.mjs"

import { test } from 'node:test';
import assert from 'node:assert/strict';

// Just enough of the DOM: elements with attributes, children, text, class lists, listeners and focus.
class Node {
  constructor(tag) { this.tagName = tag.toUpperCase(); this.attributes = {}; this.children = []; this.dataset = {}; this.listeners = {}; this.parent = null; }
  setAttribute(k, v) { this.attributes[k] = String(v); }
  getAttribute(k) { return k in this.attributes ? this.attributes[k] : null; }
  hasAttribute(k) { return k in this.attributes; }
  get className() { return this.attributes.class || ''; }
  get classList() {
    const self = this;
    const list = () => self.className.split(' ').filter(Boolean);
    return {
      contains: (c) => list().includes(c),
      toggle: (c, on) => { const l = list().filter((x) => x !== c); if (on) l.push(c); self.attributes.class = l.join(' '); },
    };
  }
  adopt(k) { const n = typeof k === 'string' ? { text: k } : k; if (n instanceof Node) n.parent = this; return n; }
  append(...kids) { for (const k of kids) this.children.push(this.adopt(k)); }
  prepend(...kids) { this.children.unshift(...kids.map((k) => this.adopt(k))); }
  replaceChildren(...kids) { this.children = []; this.append(...kids); }
  get textContent() { return this.children.map((c) => (c instanceof Node ? c.textContent : c.text)).join(''); }
  set textContent(v) { this.children = [{ text: String(v) }]; }
  contains(n) { for (let p = n; p; p = p.parent) if (p === this) return true; return false; }
  querySelectorAll(sel) {
    const tags = sel.split(',').map((t) => t.trim().toUpperCase());
    const out = [];
    const walk = (n) => { for (const c of n.children) if (c instanceof Node) { if (tags.includes(c.tagName)) out.push(c); walk(c); } };
    walk(this);
    return out;
  }
  focus() { globalThis.document.activeElement = this; }
  addEventListener(type, fn) { (this.listeners[type] ||= []).push(fn); }
  fire(type) { for (const fn of this.listeners[type] || []) fn({ type }); }
}
globalThis.document = { createElement: (tag) => new Node(tag), getElementById: () => Object.assign(new Node('main'), { dataset: { root: '' } }), activeElement: null };
const { guideDrawer, modeSwitch, choiceFlow } = await import('../../web/js/ask-page.js');
const { markIntent, takeIntent, INTENT } = await import('../../web/js/intent.js');
const { choiceStore, makeAsker } = await import('../../web/js/ask-service.js');
const { crisisIndex, indexAsk } = await import('../../web/js/ask.js');

const all = (node, pick, out = []) => { if (!(node instanceof Node)) return out; if (pick(node)) out.push(node); for (const c of node.children) all(c, pick, out); return out; };
const byClass = (node, cls) => all(node, (n) => n.classList.contains(cls));
function memoryStorage() { const m = new Map(); return { getItem: (k) => (m.has(k) ? m.get(k) : null), setItem: (k, v) => m.set(k, String(v)), removeItem: (k) => m.delete(k) }; }

const D = {
  v: [
    { r: 'Bhagavad Gita 2.47', u: 'texts/gita/2/#v47', s: 'line one', e: 'Your part is the work.', p: 'gita', t: 'print-checked' },
    { r: 'Vidura Niti 5.33', u: 'texts/vidura/5/#v33', s: 'line two', e: 'A steady person does not boast.', p: 'vidura', t: 'print-checked' },
  ],
  y: [], gl: [], pig: { gita: 'g', vidura: 'v' }, status: { 'print-checked': 'Checked' }, about: { checked: 'about/' },
  built: ['texts/gita/2/', 'texts/vidura/5/', 'about/'],
};
const A = { d: D };
const REPLY = ['KIND: answer', 'Start with what is in front of you.', '[[0]]', 'Then rest.', '[[1]]', 'NEXT: How do I tell my family? | What if I fail again?'];

function drawer(storage = memoryStorage()) {
  const body = new Node('div'), title = new Node('h2'), presented = [];
  const store = choiceStore(() => storage);
  const present = (draw, opts) => { presented.push(opts); title.textContent = draw(); };
  const privacy = (text) => { const a = new Node('a'); a.textContent = text; return a; };
  const draw = guideDrawer({ body, title, store, present, privacy, leaves: () => {}, active: () => globalThis.document.activeElement });
  return { body, title, presented, store, draw };
}
// Draws a reply line by line as the stream would, then whole, as ask-service.js calls it.
function stream(h, lines, question = 'I was fired today') {
  let drawn = false;
  for (let n = 1; n <= lines.length; n++) if (h.draw(A, question, lines.slice(0, n), { moveFocus: true }, !drawn, false)) drawn = true;
  const ok = h.draw(A, question, lines, { moveFocus: true }, !drawn, true);
  if (ok) h.draw.told();
  return ok;
}

test('follow-ups are not drawn while the reply streams, only once it is whole', () => {
  const h = drawer();
  let drawn = false;
  for (let n = 1; n <= REPLY.length; n++) {
    if (h.draw(A, 'q', REPLY.slice(0, n), { moveFocus: true }, !drawn, false)) drawn = true;
    assert.equal(byClass(h.body, 'ask-next').length, 0, `no follow-up at line ${n}, before the end`);
  }
  h.draw(A, 'q', REPLY, { moveFocus: true }, false, true);
  assert.deepEqual(byClass(h.body, 'ask-next').map((b) => b.attributes['data-q']), ['How do I tell my family?', 'What if I fail again?']);
  assert.equal(h.presented.length, 1, 'the answer opens once, at its first drawing');
  assert.deepEqual(h.presented[0], { live: true, moveFocus: true });
});

test('the full disclosure line goes only on a first answer; a first non-answer gets a plain line; later replies a mark', () => {
  const storage = memoryStorage();
  const first = drawer(storage);
  stream(first, ['KIND: unclear', 'ASK: What happened at work?']);
  assert.equal(byClass(first.body, 'answer-ai')[0].textContent, 'Written by an AI guide. How AI answers work', 'a question back is not an answer');
  assert.equal(first.store.told(), false, 'a non-answer does not count as being told');
  const second = drawer(storage);
  stream(second, REPLY);
  assert.match(byClass(second.body, 'answer-ai')[0].textContent, /^Written for you by an AI guide, from the library’s checked lines\./);
  assert.equal(second.store.told(), true);
  const third = drawer(storage);
  stream(third, REPLY);
  assert.equal(byClass(third.body, 'answer-ai-mark')[0].textContent, 'Written by the AI guide');
  assert.equal(byClass(third.body, 'answer-ai').length, 1, 'one line, never two');
});

test('a control that had focus gets it back after a redraw; the first drawing leaves focus on the heading', () => {
  const h = drawer();
  h.draw(A, 'q', REPLY.slice(0, 3), { moveFocus: true }, true, false);
  h.draw(A, 'q', REPLY.slice(0, 5), { moveFocus: true }, false, false);
  const copies = byClass(h.body, 'copy-quote');
  assert.equal(copies.length, 2);
  copies[1].focus();   // the second of two look-alike buttons
  h.draw(A, 'q', REPLY, { moveFocus: true }, false, true);
  const now = byClass(h.body, 'copy-quote');
  assert.notEqual(now[1], copies[1], 'the body was drawn again');
  assert.equal(globalThis.document.activeElement, now[1], 'the same button, by its place among its like');
  // A new question's first drawing never pulls focus back into the body.
  const elsewhere = new Node('h2');
  elsewhere.focus();
  h.draw(A, 'new', REPLY, { moveFocus: true }, true, true);
  assert.equal(globalThis.document.activeElement, elsewhere);
});

test('the switch shows once a choice exists, flips it, and follows a change made in another tab', () => {
  const storage = memoryStorage();
  const store = choiceStore(() => storage);
  const line = Object.assign(new Node('p'), { hidden: true }), box = Object.assign(new Node('input'), { checked: false });
  const text = new Node('span'), privateLine = new Node('p'), win = new Node('window');
  const words = { device: 'Private: stays here.', ai: 'AI answers: sent to Anthropic.' };
  const sync = modeSwitch({ store, line, box, text, privateLine, words, win });
  assert.equal(line.hidden, true, 'no choice yet: no switch');
  assert.equal(text.textContent, words.device);
  store.choose('ai'); sync();
  assert.equal(line.hidden, false);
  assert.equal(box.checked, false);
  assert.equal(text.textContent, words.ai);
  assert.ok(privateLine.classList.contains('is-ai'));
  box.checked = true; box.fire('change');
  assert.equal(store.choice(), 'device', 'ticking the box means answers on this device');
  assert.equal(text.textContent, words.device);
  storage.setItem('answer-mode', 'ai');   // another tab chose AI
  win.fire('storage');
  assert.equal(box.checked, false);
  assert.equal(text.textContent, words.ai);
});

test('the choice card asks the waiting question the way chosen, and sends one that came with the address', () => {
  const store = choiceStore(() => memoryStorage());
  const asked = [];
  let synced = 0;
  const flow = choiceFlow({ store, sync: () => synced++, ask: (q, opts) => asked.push([q, opts]) });
  assert.equal(flow.press('ai'), false, 'nothing waits: a stray press does nothing');
  assert.equal(flow.waiting(), null);
  flow.wait('I was fired today', { moveFocus: true, fromAddress: true });
  assert.equal(flow.waiting(), 'I was fired today', 'the page shows the writing state for this question before the press asks it');
  assert.equal(flow.press('ai'), true);
  assert.equal(flow.waiting(), null, 'a second press finds nothing waiting');
  assert.equal(store.choice(), 'ai');
  assert.equal(synced, 1);
  assert.deepEqual(asked, [['I was fired today', { moveFocus: true, fromAddress: false }]], 'the press is the ask');
  assert.equal(flow.press('device'), false, 'asked once');
  flow.wait('again', {});
  flow.drop();   // "Ask another question"
  assert.equal(flow.press('device'), false);
});

test('the ask marker: a starting point on another page marks its question once; other links mark nothing', () => {
  const storage = memoryStorage(), s = () => storage;
  const home = 'http://localhost:8770/';
  assert.equal(markIntent('http://localhost:8770/#q=I%20am%20doubting%20myself', home, s), true, 'a starting point on a life page');
  assert.equal(storage.getItem(INTENT), 'I am doubting myself');
  assert.equal(takeIntent('I am doubting myself', s), true);
  assert.equal(storage.getItem(INTENT), null, 'removed at once');
  assert.equal(takeIntent('I am doubting myself', s), false, 'a reload finds no marker');
  assert.equal(markIntent('http://localhost:8770/index.html#q=anger', home, s), true, 'the preview host names index.html');
  assert.equal(takeIntent('something else', s), false, 'a different question is not the marked one');
  assert.equal(storage.getItem(INTENT), null, 'and the marker is gone anyway');
  assert.equal(markIntent('http://localhost:8770/search/#q=anger', home, s), false, 'the search page is not an ask');
  assert.equal(markIntent('https://elsewhere.example/#q=anger', home, s), false, 'another site');
  assert.equal(markIntent('http://localhost:8770/#q=', home, s), false, 'no question');
  const off = () => { throw new DOMException('denied', 'SecurityError'); };
  assert.equal(markIntent('http://localhost:8770/#q=anger', home, off), false, 'storage off: nothing marked');
  assert.equal(takeIntent('anger', off), false);
});

test('a starting point followed from another page is sent; a reload of the same address is not', async () => {
  const storage = memoryStorage(), s = () => storage;
  const store = choiceStore(() => memoryStorage());
  store.choose('ai');
  let sends = 0;
  const fetchFn = async () => { sends++; return new Response(new ReadableStream({ start(c) { c.enqueue(new TextEncoder().encode('{"t":"line","text":"KIND: answer"}\n{"t":"end","turn":"' + 'x'.repeat(30) + '"}\n')); c.close(); } }), { status: 200, headers: { 'content-type': 'application/x-ndjson' } }); };
  const drawn = [];
  const ui = { busy() {}, lines: () => true, end: () => true, device: (A2, q, r, note) => drawn.push(note), crisis() {} };
  // Two page loads in one tab: each builds its own asker, as home.js does, so nothing is kept between them.
  const load = () => makeAsker({ fetchFn, store, preCrisis: crisisIndex([], []), load: async () => indexAsk({ id: 'b', v: [], s: [], k: [], th: {}, lex: [] }), ui });
  const question = 'I am doubting myself';
  markIntent('http://localhost:8770/#q=I%20am%20doubting%20myself', 'http://localhost:8770/', s);   // the click on the life page
  assert.equal(await load().ask(question, { fromAddress: !takeIntent(question, s) }), 'ai', 'the arrival is a deliberate ask');
  assert.equal(sends, 1);
  assert.equal(await load().ask(question, { fromAddress: !takeIntent(question, s) }), 'offer', 'the reload: device answer and the offer');
  assert.equal(sends, 1, 'never sent again without a press');
  assert.deepEqual(drawn, ['offer']);
});
