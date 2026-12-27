// Kept lines: the verses a reader pressed Keep on. The list is in this browser's storage; the verses
// themselves are looked up in the search data, so the page shows each one whole, newest first.

import { el, link, root } from './dom.js';
import { kept, setKept, announce } from './site.js';
import { pothi } from './byleaf.js';

const status = document.getElementById('kept-status');
const list = document.getElementById('kept');
const clear = document.getElementById('kept-clear');
const ask = document.getElementById('kept-clear-ask');
const sure = document.getElementById('kept-clear-sure');

// With nothing saved, the page offers one line to keep first; the builder wrote it into the page.
const start = document.getElementById('kept-start');
function empty(text) {
  list.replaceChildren();
  clear.hidden = true;
  bookOff();
  status.textContent = text || 'Nothing saved yet. Press Save under any verse and it is listed here, on this device only.';
  if (start) {
    start.hidden = Boolean(text);   // a message about storage being off is no place for an offer to save
    // The offered line may have been saved and removed since it was last shown: its button and its status start clean.
    for (const st of start.querySelectorAll('.copy-status')) { st.textContent = ''; st.removeAttribute('data-error'); }
    document.dispatchEvent(new Event('leaves'));
  }
}

// Kept lines need the browser's own storage. Where it is switched off, the page says so instead of promising a list.
let storage = true;
try { localStorage.setItem('kept-probe', '1'); localStorage.removeItem('kept-probe'); } catch (err) { storage = false; }

// The library is fetched once. Each drawing takes a number, so an older one can never land on top of a newer one.
let library = null, drawn = 0;
const load = () => {
  if (!library) {
    library = fetch(root + 'assets/data/search.json')
      .then((r) => { if (!r.ok) throw new Error('HTTP ' + r.status); return r.json(); })
      .catch((err) => { library = null; throw err; });
  }
  return library;
};

async function show() {
  const mine = ++drawn;
  if (!storage) { empty('Saved lines need this browser’s storage, which is switched off here. Copy a line as a quote instead.'); return; }
  if (!kept().length) { empty(); return; }
  let d;
  try { d = await load(); } catch (err) {
    console.error('Vivek Sarita: the library did not load', err);
    if (mine === drawn) { status.textContent = 'The library did not load, so your saved lines cannot be shown. They are still saved. Check your connection, then reload.'; bookOff(); }
    return;
  }
  if (mine !== drawn) return;
  const by = new Map(d.v.map((v) => [v.u, v]));
  // An address the library no longer has (a verse renumbered since it was kept) is dropped from the list for good.
  const all = kept(), live = all.filter((u) => by.has(u));
  if (live.length !== all.length) setKept(live);
  const found = live.map((u) => by.get(u)).reverse();
  if (!found.length) { empty(); return; }
  list.replaceChildren(...found.map((v) => el('li', {}, el('article', { class: 'leaf leaf-small' },
    el('p', { class: 'leaf-ref' }, el('span', { class: 'pig', 'data-pig': d.pig[v.x], 'aria-hidden': 'true' }), link(d, v.u, v.r)),
    el('p', { class: 'sa', lang: v.l || 'sa' }, ...v.s.split('\n').map((line) => el('span', { class: 'sa-line', text: line }))),
    el('p', { class: 'leaf-en', text: v.e }),
    el('div', { class: 'leaf-actions' },
      el('button', { class: 'btn btn-text copy-quote', type: 'button', 'data-quote': v.r + ': "' + v.s.split('\n').join(' ') + '" (' + v.e + ')', 'data-forward': Boolean(v.f), text: 'Copy as a quote' }),
      el('button', { class: 'btn btn-text kept-remove', type: 'button', 'data-u': v.u, 'aria-label': 'Remove ' + v.r + ' from saved lines', text: 'Remove' }),
      el('span', { class: 'copy-status' }))))));
  status.textContent = found.length === 1 ? '1 saved line.' : `${found.length} saved lines, newest first.`;
  clear.hidden = false;
  bookOn(d, found);
  // The line offered while the list was empty goes once something is saved. If its Save button was the one
  // pressed, focus would go with it: it moves to the line just saved, in the list.
  const pressed = Boolean(start && start.contains(document.activeElement));
  if (start) start.hidden = true;
  document.dispatchEvent(new Event('leaves'));   // new verses are on the page: the site script adds what each can do
  if (pressed) list.querySelector('a')?.focus();
}

// Removing one line: it goes at once and can be put back with Undo, so nothing is lost to a slip. Undo
// is offered for the last removal only, and puts back exactly what that removal took.
let undo = null;
const offerUndo = (text) => {
  status.textContent = text + ' ';
  status.append(el('button', { class: 'btn btn-text', type: 'button', id: 'kept-undo', text: 'Undo' }));
  document.getElementById('kept-undo').focus();
};
list.addEventListener('click', (e) => {
  const b = e.target.closest('.kept-remove');
  if (!b) return;
  const before = kept(), at = before.indexOf(b.dataset.u);
  if (at < 0) return;
  setKept(before.filter((u) => u !== b.dataset.u));
  undo = [[at, b.dataset.u]];
  show().then(() => offerUndo('Removed.'));
});
status.addEventListener('click', (e) => {
  if (!e.target.closest('#kept-undo') || !undo) return;
  const now = kept(), back = undo;
  undo = null;
  for (const [at, u] of back) if (!now.includes(u)) now.splice(Math.min(at, now.length), 0, u);   // lines kept since, here or in another tab, stay
  setKept(now);
  show().then(() => (list.querySelector(`[data-u="${CSS.escape(back[0][1])}"]`)?.closest('article').querySelector('a') || list.querySelector('a'))?.focus());
});
// Removing everything asks once, on the page itself.
ask.addEventListener('click', () => { sure.hidden = false; ask.hidden = true; document.getElementById('kept-clear-no').focus(); });
document.getElementById('kept-clear-no').addEventListener('click', () => { sure.hidden = true; ask.hidden = false; ask.focus(); });
document.getElementById('kept-clear-yes').addEventListener('click', () => {
  undo = kept().map((u, i) => [i, u]);
  setKept([]);
  drawn++;   // a drawing still on its way is dropped
  sure.hidden = true; ask.hidden = false;
  empty();
  offerUndo('All removed.');
});

// ------------------------------------------------------------------ My book
// The saved lines as something to read, print and send: read leaf by leaf in the chapter reader, up to four of
// them drawn on one picture, or printed as a small booklet. Everything is made here from the lines already on the
// page and the library already fetched; nothing is sent anywhere, and nothing more is stored.
const bar = document.getElementById('kept-book');
const readBtn = document.getElementById('book-read');
const picBtn = document.getElementById('book-picture');
const printBtn = document.getElementById('book-print');
const say = document.getElementById('book-status');
const booklet = document.getElementById('my-book');
let book = [], lib = null;   // the lines in the page's order (newest first), and the library they came from

// The text a line is from, as its reference names it: "Vidura Niti 5.33.35" is from the Vidura Niti.
const textOf = (v) => (v.r.endsWith(v.n) ? v.r.slice(0, -v.n.length).trim() : v.r);
const linesOf = (v) => v.s.split('\n');
const quoteOf = (v) => v.r + ': "' + linesOf(v).join(' ') + '" (' + v.e + ')';
// A line whose meaning carries an editor's note (an opening "...", a remark in square brackets) is copied, never
// pictured: the same rule as a single line's picture (site.js).
const pictured = (v) => !(v.e.startsWith('...') || v.e.startsWith('…') || v.e.includes('['));
const original = (v) => el('p', { class: 'sa', lang: v.l || 'sa' }, ...linesOf(v).map((line) => el('span', { class: 'sa-line', text: line })));

function bookOff() {
  book = [];
  if (bar) bar.hidden = true;
  booklet?.replaceChildren();
  if (say) { say.textContent = ''; say.removeAttribute('data-error'); }
}

function bookOn(d, found) {
  book = found.slice();
  lib = d;
  bar.hidden = false;
  picBtn.hidden = !book.some(pictured);
  printed();
}

// ---- the booklet: a title page, then the lines, one or two to a page, each with its reference
function printed() {
  const mark = el('span', { class: 'my-book-mark', 'aria-hidden': 'true' });
  booklet.replaceChildren(
    el('div', { class: 'my-book-title' }, mark,
      el('h2', { text: 'My book' }),
      el('p', { class: 'my-book-sub', text: book.length === 1 ? 'One line saved from Vivek Sarita' : `${book.length} lines saved from Vivek Sarita` }),
      el('p', { class: 'my-book-site', text: 'viveksarita.com' })),
    ...book.map((v) => el('article', { class: 'my-book-line' },
      el('p', { class: 'leaf-ref', text: v.r }),
      original(v),
      el('p', { class: 'my-book-en', text: v.e }))));
}
printBtn?.addEventListener('click', () => print());

// ---- reading: the chapter reader, given the saved lines as its leaves, on the cover's night
let reading = [], reader = null;
function openBook() {
  reader ||= pothi({
    name: 'My book',
    count: () => { reading = book.slice(); return reading.length; },   // the book as it is when opened, whatever is saved or removed meanwhile
    leaf: (i) => {
      const v = reading[i];
      return {
        short: textOf(v), care: v.c === 1,
        words: [el('p', { class: 'byleaf-ref', text: v.r }), original(v), el('p', { class: 'byleaf-en', text: v.e })],
        tools: [el('button', { class: 'btn btn-text copy-quote', type: 'button', 'data-quote': quoteOf(v), 'data-forward': Boolean(v.f), text: 'Copy as a quote' }),
          el('button', { class: 'btn btn-text keep-line', type: 'button', 'data-u': v.u, 'aria-pressed': 'true', text: 'Saved' }),
          el('span', { class: 'copy-status' })],
      };
    },
    end: (again, done) => {
      const back = el('button', { class: 'btn', type: 'button', text: 'Back to your saved lines' });
      const once = el('button', { class: 'btn btn-quiet', type: 'button', text: 'Read it again' });
      back.addEventListener('click', done);
      once.addEventListener('click', again);
      return { short: 'My book', words: [
        el('p', { class: 'byleaf-iti', lang: 'sa', text: 'इति' }),
        el('p', { class: 'byleaf-en', text: reading.length === 1 ? 'Here ends your book: one saved line.' : `Here ends your book: ${reading.length} saved lines.` }),
        el('p', { class: 'byleaf-on' }, back, once)] };
    },
    ref: (i) => reading[i].r,
    start: () => 0,
    // Closing lands on the line that was being read, in the list, when it is still saved; else back on the button.
    land: (at, opened, opener) => {
      const v = reading[Math.min(at, reading.length - 1)];
      const there = at !== opened && v ? list.querySelector(`[data-u="${CSS.escape(v.u)}"]`)?.closest('article')?.querySelector('a') : null;
      // The last line unsaved inside the book empties the page and hides its buttons, the opener too: focus then goes
      // to the offered line's first control, else to the page heading, never to a hidden button.
      const shown = (x) => Boolean(x) && (x.checkVisibility ? x.checkVisibility() : x.offsetParent !== null);
      let to = there || (shown(opener) ? opener : null);
      if (!to) {
        to = (start && !start.hidden && start.querySelector('a, button')) || document.querySelector('#main h1');
        if (to && !to.matches('a, button')) to.setAttribute('tabindex', '-1');
      }
      to?.focus();
    },
    labels: { close: 'Close and go back to your saved lines', prev: 'The line before', next: 'The next line', place: 'Place in your book', end: 'The end of your book' },
  });
  reader.open(readBtn);
}
readBtn?.addEventListener('click', openBook);

// ---- one picture: up to four lines. With more than four that can be pictured, the reader picks which (the
// newest four to begin with) in a small dialog of tick boxes.
const MOST = 4;
const asPicture = (v) => ({ ref: v.r, en: v.e, lines: linesOf(v), language: v.l === 'mr' ? 'Marathi' : 'Sanskrit', pig: lib.pig[v.x] });

async function makePicture(lines) {
  if (picBtn.getAttribute('aria-busy') === 'true') return;   // one picture at a time, however fast the presses
  const tell = (text, failed = false) => { say.textContent = text; say.toggleAttribute('data-error', failed); };
  picBtn.setAttribute('aria-busy', 'true');
  const slow = setTimeout(() => tell('Making the picture…'), 300);   // said only if it takes long enough to wonder
  try {
    // Never an open-ended wait: a picture that has not come in ten seconds is not coming.
    const late = new Promise((done, fail) => { setTimeout(() => fail(new Error('the picture took too long')), 10000); });
    const { showMany } = await Promise.race([import('./picture.js'), late]);
    await Promise.race([showMany(lines.map(asPicture)), late]);
    tell('');
  } catch (err) {
    console.error('Vivek Sarita: the picture could not be made', err);
    const said = 'The picture could not be made here. Copy the lines as quotes instead.';
    tell(said, true);
    announce(said);
  } finally {
    clearTimeout(slow);
    picBtn.removeAttribute('aria-busy');
  }
}

let picker = null;
function pickerDialog() {
  if (picker) return picker;
  picker = el('dialog', { class: 'pic surface-page book-pick', 'aria-labelledby': 'book-pick-title' },
    el('form', { class: 'pic-in', method: 'dialog' },
      el('h2', { id: 'book-pick-title', text: 'Choose up to four lines' }),
      el('fieldset', { class: 'book-pick-lines' },
        el('legend', { text: 'One picture holds four lines. The newest four are ticked to begin with.' }),
        el('div', { class: 'book-pick-list' })),
      el('p', { class: 'book-pick-note', hidden: true, text: 'Lines with an editor’s note in their meaning stay off pictures, as they do one at a time.' }),
      el('p', { class: 'book-pick-count', role: 'status' }),
      el('p', { class: 'pic-actions' },
        el('button', { class: 'btn', type: 'submit', value: 'make', text: 'Make the picture' }),
        el('button', { class: 'btn btn-quiet book-pick-cancel', type: 'button', text: 'Cancel' }))));
  document.body.append(picker);
  const count = picker.querySelector('.book-pick-count');
  const ticked = () => [...picker.querySelectorAll('.book-pick-list input:checked')];
  const tally = () => { const n = ticked().length; count.textContent = `${n} of ${MOST} chosen.`; };
  picker.addEventListener('change', (e) => {
    if (!e.target.matches('.book-pick-list input')) return;
    // A fifth tick is taken back at once and the reason said, so the box never holds more than the picture can.
    if (e.target.checked && ticked().length > MOST) { e.target.checked = false; count.textContent = `Four are chosen. Untick one to choose this line instead.`; return; }
    tally();
  });
  picker.querySelector('.book-pick-cancel').addEventListener('click', () => picker.close());
  picker.addEventListener('click', (e) => { if (e.target === picker) picker.close(); });   // a press on the backdrop
  picker.querySelector('form').addEventListener('submit', (e) => {
    const chosen = ticked().map((box) => book.find((v) => v.u === box.value)).filter(Boolean);
    if (!chosen.length) { e.preventDefault(); count.textContent = 'Tick at least one line.'; picker.querySelector('.book-pick-list input')?.focus(); return; }
    // The dialog closes first, so focus is back on the page's button before the picture's own dialog opens.
    picker.addEventListener('close', () => makePicture(chosen), { once: true });
  });
  picker.tally = tally;
  return picker;
}

picBtn?.addEventListener('click', () => {
  const can = book.filter(pictured);
  if (can.length <= MOST) { makePicture(can); return; }
  const d = pickerDialog();
  d.querySelector('.book-pick-list').replaceChildren(...can.map((v, i) => {
    const id = 'book-pick-' + i;
    return el('div', { class: 'book-pick-line' },
      el('input', { type: 'checkbox', id, value: v.u, checked: i < MOST }),
      el('label', { for: id }, el('span', { class: 'book-pick-ref', text: v.r }), el('span', { class: 'book-pick-en', text: v.e })));
  }));
  d.querySelector('.book-pick-note').hidden = can.length === book.length;
  d.tally();
  d.showModal();
});

// A line saved from the page itself (the one offered while the list is empty) is listed at once.
document.addEventListener('kept', show);
show();
