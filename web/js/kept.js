// Kept lines: the verses a reader pressed Keep on. The list is in this browser's storage; the verses
// themselves are looked up in the search data, so the page shows each one whole, newest first.

import { el, link, root } from './dom.js';
import { kept, setKept } from './site.js';

const status = document.getElementById('kept-status');
const list = document.getElementById('kept');
const clear = document.getElementById('kept-clear');
const ask = document.getElementById('kept-clear-ask');
const sure = document.getElementById('kept-clear-sure');

function empty() {
  list.replaceChildren();
  clear.hidden = true;
  status.textContent = 'Nothing kept yet. Press Keep under any verse and it is listed here, on this device only.';
}

async function show() {
  const mine = kept();
  if (!mine.length) { empty(); return; }
  let d;
  try {
    const r = await fetch(root + 'assets/data/search.json');
    if (!r.ok) throw new Error('HTTP ' + r.status);
    d = await r.json();
  } catch (err) {
    console.error('Wisdom Library: the library did not load', err);
    status.textContent = 'The library did not load, so your kept lines cannot be shown. They are still kept. Check your connection, then reload.';
    return;
  }
  const by = new Map(d.v.map((v) => [v.u, v]));
  const found = mine.map((u) => by.get(u)).filter(Boolean).reverse();
  if (!found.length) { empty(); return; }
  list.replaceChildren(...found.map((v) => el('li', {}, el('article', { class: 'leaf leaf-small' },
    el('p', { class: 'leaf-ref' }, el('span', { class: 'pig', 'data-pig': d.pig[v.x], 'aria-hidden': 'true' }), link(d, v.u, v.r)),
    el('p', { class: 'sa', lang: 'sa' }, ...v.s.split('\n').map((line) => el('span', { class: 'sa-line', text: line }))),
    el('p', { class: 'leaf-en', text: v.e }),
    el('div', { class: 'leaf-actions' },
      el('button', { class: 'btn btn-text copy-quote', type: 'button', 'data-quote': v.r + ': "' + v.s.split('\n').join(' ') + '" (' + v.e + ')', text: 'Copy as a quote' }),
      el('button', { class: 'btn btn-text kept-remove', type: 'button', 'data-u': v.u, 'aria-label': 'Remove ' + v.r + ' from kept lines', text: 'Remove' }),
      el('span', { class: 'copy-status' }))))));
  status.textContent = found.length === 1 ? '1 kept line.' : `${found.length} kept lines, newest first.`;
  clear.hidden = false;
}

// Removing one line: it goes at once and can be put back with Undo, so nothing is lost to a slip.
let undo = null;
list.addEventListener('click', (e) => {
  const b = e.target.closest('.kept-remove');
  if (!b) return;
  const before = kept();
  setKept(before.filter((u) => u !== b.dataset.u));
  undo = before;
  show().then(() => {
    status.textContent = 'Removed. ';
    status.append(el('button', { class: 'btn btn-text', type: 'button', id: 'kept-undo', text: 'Undo' }));
    document.getElementById('kept-undo').focus();
  });
});
status.addEventListener('click', (e) => {
  if (!e.target.closest('#kept-undo') || !undo) return;
  setKept(undo);
  undo = null;
  show().then(() => list.querySelector('a')?.focus());
});
// Removing everything asks once, on the page itself.
ask.addEventListener('click', () => { sure.hidden = false; ask.hidden = true; document.getElementById('kept-clear-no').focus(); });
document.getElementById('kept-clear-no').addEventListener('click', () => { sure.hidden = true; ask.hidden = false; ask.focus(); });
document.getElementById('kept-clear-yes').addEventListener('click', () => {
  undo = kept();
  setKept([]);
  sure.hidden = true; ask.hidden = false;
  empty();
  status.textContent = 'All removed. ';
  status.append(el('button', { class: 'btn btn-text', type: 'button', id: 'kept-undo', text: 'Undo' }));
  document.getElementById('kept-undo').focus();
});
show();
