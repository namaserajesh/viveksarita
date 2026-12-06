// Kept lines: the verses a reader pressed Keep on. The list is in this browser's storage; the verses
// themselves are looked up in the search data, so the page shows each one whole, newest first.

import { el, link, root } from './dom.js';
import { kept, setKept } from './site.js';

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
    if (mine === drawn) status.textContent = 'The library did not load, so your saved lines cannot be shown. They are still saved. Check your connection, then reload.';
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
// A line saved from the page itself (the one offered while the list is empty) is listed at once.
document.addEventListener('kept', show);
show();
