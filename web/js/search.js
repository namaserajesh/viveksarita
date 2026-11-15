// Search: words, Sanskrit, topics and verse references, all worked out in the browser. The data is
// fetched on the first search. A reference such as "Gita 2.47" is offered first, under "Jump to".

const main = document.getElementById('main');
const root = main.dataset.root || '';
const explicit = main.hasAttribute('data-explicit');
const form = document.getElementById('search');
const box = document.getElementById('search-q');
const status = document.getElementById('search-status');
const results = document.getElementById('search-results');
const filters = document.getElementById('search-filters');
const textFilter = document.getElementById('search-text');
const LIMIT = 30;
const resting = [...results.childNodes].map((n) => n.cloneNode(true));   // the examples shown before any search

const el = (tag, attrs = {}, ...kids) => {
  const node = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs)) {
    if (k === 'text') node.textContent = v; else if (v !== false && v != null) node.setAttribute(k, v === true ? '' : v);
  }
  node.append(...kids.filter((k) => k != null));
  return node;
};
const norm = (t) => t.toLowerCase().normalize('NFC').replace(/[’‘]/g, "'").replace(/[^\p{L}\p{M}\p{N}.+' ]+/gu, ' ').replace(/\s+/g, ' ').trim();

let loading = null;
function load() {
  if (!loading) {
    loading = fetch(root + 'assets/data/search.json')
      .then((r) => { if (!r.ok) throw new Error('HTTP ' + r.status); return r.json(); })
      .then((d) => {
        d.v.forEach((v) => { v.hay = norm(v.r + ' ' + v.e + ' ' + v.s); v.ref = norm(v.r); });
        d.s.forEach((x) => { x.hay = norm(x.l + ' ' + x.a); });
        d.k.forEach((x) => { x.hay = norm(x.l + ' ' + x.sa + ' ' + x.g); });
        d.th.forEach((x) => { x.hay = norm(x.l + ' ' + x.a); });
        d.y.forEach((x) => { x.hay = norm(x.l + ' ' + x.m + ' ' + x.t); });
        return d;
      })
      .catch((err) => { loading = null; throw err; });
  }
  return loading;
}

function href(d, path) {
  const [folder, frag] = path.split('#');
  return { href: root + folder + (explicit ? 'index.html' : '') + (frag ? '#' + frag : ''), soon: !d.built.includes(folder) };
}
const link = (d, path, text, cls) => { const h = href(d, path); return el('a', { href: h.href, class: cls, 'data-soon': h.soon, text }); };

// A typed reference: a text's name or short name, then a verse number. A verse stored in two halves
// (12.82.30 as "abcd" and "ef") is found by its number and opens at its first half.
function jumps(d, q) {
  const exact = d.v.filter((v) => v.ref === q);
  if (exact.length) return exact;
  for (const [name, text] of d.alias) {
    if (!q.startsWith(name + ' ')) continue;
    const n = q.slice(name.length + 1).replace(/\s+/g, '');
    if (!/^\d/.test(n)) return [];
    const mine = d.v.filter((v) => v.x === text);
    const hit = mine.filter((v) => v.n === n);
    if (hit.length) return hit;
    return mine.filter((v) => v.n.startsWith(n) && /^[a-z+]/.test(v.n.slice(n.length))).slice(0, 5);
  }
  return [];
}

function group(title, items, total) {
  if (!items.length) return null;
  const more = total > items.length ? el('p', { class: 'search-more', text: `Showing ${items.length} of ${total.toLocaleString('en-US')}. Add a word to narrow it.` }) : null;
  return el('section', { class: 'search-group' }, el('h3', { text: `${title} (${total.toLocaleString('en-US')})` }), el('ul', {}, ...items), more);
}

function verseItem(d, v) {
  return el('li', { class: 'search-verse' },
    el('p', { class: 'leaf-ref' }, el('span', { class: 'pig', 'data-pig': d.pig[v.x], 'aria-hidden': 'true' }), link(d, v.u, v.r)),
    el('p', { class: 'search-sa', lang: 'sa', text: v.s.split('\n').join(' ') }),
    el('p', { class: 'search-en', text: v.e }),
    v.c ? el('p', { class: 'search-care', text: 'A hard verse: read with care. It is shown in its chapter under a caution label.' }) : null);
}

let asked = 0;
async function run(q, go) {
  const mine = ++asked;
  const words = norm(q).split(' ').filter(Boolean);
  if (!words.length) {
    status.textContent = 'Results appear as you type. Nothing you type leaves this page.';
    results.replaceChildren(...resting.map((n) => n.cloneNode(true)));
    filters.hidden = true;
    return;
  }
  status.textContent = 'Searching…';
  let d;
  try { d = await load(); } catch (err) {
    console.error('Wisdom Library: the search data did not load', err);
    if (mine === asked) status.textContent = 'The library did not load. Check your connection, then search again.';
    return;
  }
  if (mine !== asked) return;
  const jump = jumps(d, norm(q));
  // Arriving from the header with a reference: go straight to the verse, and leave no stop on the way back.
  if (go && jump.length) { location.replace(href(d, jump[0].u).href); return; }
  const has = (x) => words.every((w) => x.hay.includes(w));
  const only = textFilter.value;
  const verses = d.v.filter((v) => (!only || v.x === only) && has(v));
  const sits = d.s.filter(has), topics = d.k.filter(has), themes = d.th.filter(has), sayings = d.y.filter(has);
  const total = jump.length + verses.length + sits.length + topics.length + themes.length + sayings.length;
  filters.hidden = false;
  results.replaceChildren(...[
    group('Jump to', jump.map((v) => el('li', {}, link(d, v.u, v.r, 'search-jump'), el('span', { class: 'search-what', text: ' ' + v.e }))), jump.length),
    group('Topics', topics.slice(0, LIMIT).map((x) => el('li', {}, link(d, x.u, x.l, 'search-name'), el('span', { class: 'search-what' }, ' ', el('span', { lang: 'sa', text: x.sa }), ` ${x.g} (${x.n} lines)`))), topics.length),
    group('Themes', themes.slice(0, LIMIT).map((x) => el('li', {}, link(d, x.u, x.l, 'search-name'), el('span', { class: 'search-what', text: ' in ' + x.a }))), themes.length),
    group('Situations', sits.slice(0, LIMIT).map((x) => el('li', {}, link(d, x.u, x.l, 'search-name'), el('span', { class: 'search-what', text: ' in ' + x.a }))), sits.length),
    group('Verses', verses.slice(0, LIMIT).map((v) => verseItem(d, v)), verses.length),
    group('Sayings', sayings.slice(0, LIMIT).map((x) => el('li', {}, link(d, x.u, x.l, 'search-name'), el('span', { class: 'search-what', text: ` ${x.m}. ${x.t}` }))), sayings.length),
  ].filter(Boolean));
  if (!total) results.replaceChildren(el('p', { class: 'prose', text: 'Nothing matches those words. Try fewer words, another spelling, or a topic from Topics A to Z.' }));
  status.textContent = total ? `${total.toLocaleString('en-US')} results for “${q}”.` : `No results for “${q}”.`;
  return jump;
}

let typing = 0;
const setHash = (q) => history.replaceState(null, '', q ? '#q=' + encodeURIComponent(q) : location.pathname);
box.addEventListener('input', () => {
  clearTimeout(typing);
  typing = setTimeout(() => { const q = box.value.trim(); setHash(q); run(q, false); }, 200);
});
textFilter.addEventListener('change', () => run(box.value.trim(), false));
// Enter opens the first "Jump to" result when the words are a reference; otherwise it runs the search.
form.addEventListener('submit', async (e) => {
  e.preventDefault();
  clearTimeout(typing);
  const q = box.value.trim();
  setHash(q);
  const jump = await run(q, false);
  if (jump && jump.length) results.querySelector('.search-jump')?.click();
});

function fromAddress() {
  const m = /^#q=([^&]*)(&go=1)?$/.exec(location.hash);
  if (!m) return;
  let q = '';
  try { q = decodeURIComponent(m[1]).slice(0, 200).trim(); } catch (err) { return; }
  box.value = q;
  if (m[2]) setHash(q);
  run(q, Boolean(m[2]));
}
addEventListener('hashchange', fromAddress);
fromAddress();
if (!location.hash) box.focus();
