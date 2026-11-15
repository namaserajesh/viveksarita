// The connection map: one line at the center and everything it is tied to. The picture and the list
// beside it are drawn from the same data; the list is what a keyboard and a screen reader use.

const main = document.getElementById('main');
const root = main.dataset.root || '';
const explicit = main.hasAttribute('data-explicit');
const title = document.getElementById('conn-title');
const note = document.getElementById('conn-note');
const picture = document.getElementById('conn-picture');
const list = document.getElementById('conn-list');
const SVG = 'http://www.w3.org/2000/svg';
// Where each kind of tie sits around the center: [key, name, side (1 right, -1 left), half (-1 upper, 1 lower)].
const KINDS = [['k', 'Topics', 1, -1], ['a', 'Answers', 1, 1], ['o', 'The same line in', -1, 1], ['c', 'A step in', -1, -1]];
const AT = 150, STEP = 27, FIRST = 30;   // how far out a tie sits, the gap between ties, and the first one's distance from the middle line

const el = (tag, attrs = {}, ...kids) => {
  const node = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs)) {
    if (k === 'text') node.textContent = v; else if (v !== false && v != null) node.setAttribute(k, v === true ? '' : v);
  }
  node.append(...kids.filter((k) => k != null));
  return node;
};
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
function address(d, path) {
  const [folder, frag] = path.split('#');
  return { href: root + folder + (explicit ? 'index.html' : '') + (frag ? '#' + frag : ''), soon: !d.built.includes(folder) };
}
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
  const v = d.v[id];
  if (!v) {
    title.textContent = 'No connections found';
    note.textContent = 'This line has no ties in the map, or the address names a line that is not there. Open the map from a verse in the reader.';
    picture.replaceChildren(); list.replaceChildren();
    return;
  }
  title.textContent = v.r;
  const total = v.k.length + v.a.length + v.o.length + v.c.length;
  note.textContent = `${total} ${total === 1 ? 'tie' : 'ties'}. The picture and the list show the same thing.`;
  const verse = el('div', { class: 'conn-verse' },
    el('p', { class: 'sa', lang: 'sa' }, ...v.s.split('\n').map((line) => el('span', { class: 'sa-line', text: line }))),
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
    note.textContent = 'The library did not load. Check your connection, then reload this page.';
    return;
  }
  const m = /^#id=(.+)$/.exec(location.hash);
  let id = d.first;
  if (m) { try { id = decodeURIComponent(m[1]); } catch (err) { /* keep the first line */ } }
  show(d, id);
  if (moveFocus) title.focus({ preventScroll: true });
}
addEventListener('hashchange', () => fromAddress(true));
fromAddress(false);
