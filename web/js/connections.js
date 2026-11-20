// The connection map: one line at the center and everything it is tied to. The picture and the list
// beside it are drawn from the same data; the list is what a keyboard and a screen reader use.

import { address, el, root } from './dom.js';

const title = document.getElementById('conn-title');
const note = document.getElementById('conn-note');
const picture = document.getElementById('conn-picture');
const list = document.getElementById('conn-list');
const SVG = 'http://www.w3.org/2000/svg';
// Where each kind of tie sits around the center: [key, name, side (1 right, -1 left), half (-1 upper, 1 lower)].
const KINDS = [['k', 'Topics', 1, -1], ['a', 'Answers', 1, 1], ['o', 'The same line in', -1, 1], ['c', 'A step in', -1, -1]];
const AT = 150, STEP = 27, FIRST = 30;   // how far out a tie sits, the gap between ties, and the first one's distance from the middle line

const svg = (tag, attrs = {}, text) => {
  const node = document.createElementNS(SVG, tag);
  for (const [k, v] of Object.entries(attrs)) node.setAttribute(k, v);
  if (text != null) node.textContent = text;
  return node;
};

let loading = null;
const load = () => {
  if (!loading) {
    loading = fetch(root + 'assets/data/conn.json')
      .then((r) => { if (!r.ok) throw new Error('HTTP ' + r.status); return r.json(); })
      .catch((err) => { loading = null; throw err; });
  }
  return loading;
};
const short = (t) => (t.length > 28 ? t.slice(0, 26).trimEnd() + '…' : t);

// Each kind is a column of ties on its own side and half, so no two labels ever share a line.
function draw(d, v) {
  const most = Math.max(1, ...KINDS.map(([key]) => v[key].length));
  const reach = FIRST + STEP * most + 24;
  const box = svg('svg', { viewBox: `-380 ${-reach} 760 ${2 * reach}`, class: 'conn-svg' });
  const threads = svg('g', { class: 'conn-threads' }), nodes = svg('g', { class: 'conn-nodes' });
  for (const [key, name, side, half] of KINDS) {
    const items = v[key];
    if (!items.length) continue;
    const x = side * AT;
    items.forEach(([label, path], i) => {
      const y = half * (FIRST + STEP * i);
      threads.append(svg('path', { d: `M0 0Q${(x * 0.5).toFixed(1)} ${y} ${x - side * 7} ${y}` }));
      const a = address(d, path);
      const link = svg('a', { href: a.href, tabindex: '-1' });
      if (a.soon) link.setAttribute('data-soon', '');
      link.append(svg('circle', { cx: x, cy: y, r: 5 }),
        svg('text', { x: x + side * 12, y, dy: '0.34em', 'text-anchor': side > 0 ? 'start' : 'end' }, short(label)));
      nodes.append(link);
    });
    const end = half * (FIRST + STEP * items.length + (half > 0 ? -4 : 2));
    nodes.append(svg('text', { class: 'conn-kind', x: x + side * 12, y: end, dy: half > 0 ? '0.6em' : '0', 'text-anchor': side > 0 ? 'start' : 'end' }, name));
  }
  box.append(threads, nodes, svg('circle', { class: 'conn-center', r: 9 }));
  picture.replaceChildren(box);
}

function show(d, id) {
  const v = Object.hasOwn(d.v, id) ? d.v[id] : null;   // never an inherited name such as "constructor"
  note.classList.remove('is-error');
  if (!v) {
    title.textContent = 'No connections found';
    note.textContent = 'This line has no ties in the map, or the address names a line that is not there. Type a reference below, or open the map from a verse in the reader.';
    picture.replaceChildren(); list.replaceChildren();
    return;
  }
  title.textContent = v.r;
  const total = v.k.length + v.a.length + v.o.length + v.c.length;
  note.textContent = `${total} ${total === 1 ? 'tie' : 'ties'}. The picture and the list show the same thing.`;
  const verse = el('div', { class: 'conn-verse' },
    el('p', { class: 'sa', lang: v.l || 'sa' }, ...v.s.split('\n').map((line) => el('span', { class: 'sa-line', text: line }))),
    el('p', { class: 'leaf-en', text: v.e }));
  const here = address(d, v.u);
  verse.append(el('p', { class: 'conn-open' }, el('a', { href: here.href, 'data-soon': here.soon, text: 'Read it in its chapter' })));
  const groups = KINDS.filter(([key]) => v[key].length).map(([key, name]) => el('section', { class: 'conn-group' }, el('h3', { text: name }),
    el('ul', {}, ...v[key].map(([label, path]) => { const a = address(d, path); return el('li', {}, el('a', { href: a.href, 'data-soon': a.soon, text: label })); }))));
  list.replaceChildren(verse, ...groups);
  draw(d, v);
}

async function fromAddress(moveFocus) {
  let d;
  try { d = await load(); } catch (err) {
    console.error('Wisdom Library: the connection data did not load', err);
    title.textContent = 'The map did not load';
    note.classList.add('is-error');
    note.textContent = 'The library did not load. Check your connection, then reload this page.';
    return;
  }
  const m = /^#id=(.+)$/.exec(location.hash);
  let id = d.first;
  if (m) { try { id = decodeURIComponent(m[1]); } catch (err) { /* keep the first line */ } }
  show(d, id);
  if (moveFocus) title.focus({ preventScroll: true });
}
// "Show another line": a reference typed the way the search box takes it. The name may be short
// ("gita", "bg", "vidura") and the number may use dots, colons or spaces.
const SHORT = { bg: 'gita', bhagavadgita: 'gita', ug: 'uddhava', cn: 'chanakya', vn: 'vidura', kn: 'krishna', ram: 'ramayana' };
document.getElementById('conn-pick').addEventListener('submit', async (e) => {
  e.preventDefault();
  const box = document.getElementById('conn-ref');
  const typed = box.value.toLowerCase().replace(/[^\p{L}\p{N}.:+ ]+/gu, ' ').replace(/\s+/g, ' ').trim();
  const m = /^(\D+?)\s+(\d[\d.: ]*[a-z+\d]*)$/.exec(typed);
  const say = (text) => { note.classList.add('is-error'); note.textContent = ''; note.textContent = text; box.focus(); };   // cleared first, so the same words are announced again
  let d;
  try { d = await load(); } catch (err) { say('The library did not load. Check your connection, then try again.'); return; }
  let id = null;
  if (m) {
    const words = m[1].split(' ').map((w) => SHORT[w] || w);
    const find = (n) => Object.keys(d.v).find((k) => { const r = d.v[k].r.toLowerCase(); return (r.endsWith(' ' + n) || r.startsWith(n, r.lastIndexOf(' ') + 1) && /^[a-z+]/.test(r.slice(r.lastIndexOf(' ') + 1 + n.length))) && words.every((w) => r.includes(w)); });
    const n = m[2].trim().replace(/\s*[: ]\s*/g, '.').replace(/\.+$/, '');
    id = find(n);
    // Vidura's counsel is chapters 33 to 40 of the Mahabharata's fifth book; "Vidura 1.16" means its first chapter, verse 16.
    const own = !id && words.includes('vidura') && /^([1-8])\.(\d+)$/.exec(n);
    if (own) id = find(`5.${32 + Number(own[1])}.${own[2]}`);
  }
  if (!id) {
    note.classList.add('is-error');
    note.textContent = '';
    note.textContent = m ? 'No line with that reference has ties in the map. Check the number, or try Gita 2.47.' : 'Type a text and a verse number, such as Gita 2.47 or Vidura 5.33.16.';
    box.focus();
    return;
  }
  box.value = '';
  location.hash = 'id=' + encodeURIComponent(id);
});
addEventListener('hashchange', () => fromAddress(true));
fromAddress(false);
