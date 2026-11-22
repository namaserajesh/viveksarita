// The home page's drawing side of AI answers (web/js/ask-page.js and web/js/intent.js), on a small stand-in for the
// document: the streamed reply (follow-ups only once whole, no line on an answer about what wrote it, focus kept across
// redraws), the one tick box under the box (following the setting from another tab and on Back), and the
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
const { guideDrawer, answerMode } = await import('../../web/js/ask-page.js');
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

function drawer() {
  const body = new Node('div'), title = new Node('h2'), presented = [];
  const present = (draw, opts) => { presented.push(opts); title.textContent = draw(); };
  const draw = guideDrawer({ body, title, present, leaves: () => {}, active: () => globalThis.document.activeElement });
  return { body, title, presented, draw };
}
// Draws a reply line by line as the stream would, then whole, as ask-service.js calls it.
function stream(h, lines, question = 'I was fired today') {
  let drawn = false;
  for (let n = 1; n <= lines.length; n++) if (h.draw(A, question, lines.slice(0, n), { moveFocus: true }, !drawn, false)) drawn = true;
  const ok = h.draw(A, question, lines, { moveFocus: true }, !drawn, true);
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

test('no line about what wrote the answer, on the first answer or any later one', () => {
  for (const lines of [['KIND: unclear', 'ASK: What happened at work?'], REPLY, REPLY]) {
    const h = drawer();
    stream(h, lines);
    assert.equal(byClass(h.body, 'answer-ai').length, 0);
    assert.doesNotMatch(h.body.textContent || '', /AI guide/);
  }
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

test('under the box: one tick box where the service is, the Private line only when answers stay on this device', () => {
  const storage = memoryStorage();
  const store = choiceStore(() => storage);
  const line = new Node('p'), box = new Node('input'), privateLine = new Node('p'), win = new Node('window');
  const sync = answerMode({ store, line, box, privateLine, win });
  assert.equal(line.hidden, true, 'before the probe answers: no tick box');
  assert.equal(privateLine.hidden, false);
  sync(true);
  assert.equal(line.hidden, false, 'the service is here: the tick box shows');
  assert.equal(box.checked, false);
  assert.equal(privateLine.hidden, true, 'nothing else beside the box');
  box.checked = true; box.fire('change');
  assert.equal(storage.getItem('answer-mode'), 'device', 'ticked: kept on this device');
  assert.equal(privateLine.hidden, false);
  box.checked = false; box.fire('change');
  assert.equal(store.choice(), 'ai');
  assert.equal(privateLine.hidden, true);
  storage.setItem('answer-mode', 'device');   // set on the Disclaimer page, in another tab
  win.fire('storage');
  assert.equal(box.checked, true);
  storage.removeItem('answer-mode');
  win.fire('storage');
  assert.equal(box.checked, false);
  storage.setItem('answer-mode', 'device');   // ticked on the Disclaimer page in this tab, then Back: no storage event
  win.fire('pageshow');
  assert.equal(box.checked, true, 'a page restored from the cache reads the setting again');
  storage.removeItem('answer-mode');
  sync(false);
  assert.equal(line.hidden, true, 'no service behind the page: no tick box');
  assert.equal(privateLine.hidden, false, 'and the Private line');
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
