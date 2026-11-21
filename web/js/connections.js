// The connection map: one point in the middle as a card, its ties around it as cards. On the left, what
// leads to it; on the right, what follows from it; each group under a heading that reads on from the
// center's name ("Bhagavad Gita 2.47 / teaches"). The cards are the list a keyboard and a screen reader use;
// the curved wires between them are drawn for the eye only. Data: library.json, as the whole-library graph.

import { address, el } from './dom.js';
import {
  loadGraph, isVerse, textOf, fitForGuidance, cautionOf, nameOf, kindWord, pageAddress, chapterOf, verb, wordsOf, pickNames, resolve,
} from './graph.js';

const title = document.getElementById('conn-title');
const note = document.getElementById('conn-note');
const board = document.getElementById('conn-board');
const wires = document.getElementById('conn-wires');
const SVG = 'http://www.w3.org/2000/svg';
const LIST_MAX = 12;   // cards in one group; the rest are counted, with a way to all of them

let g = null, names = [];
const centerable = (i) => (isVerse(g, i) ? fitForGuidance(g, i) : 'ksfh'.includes(g.kind[i]));
const hashOf = (i) => '#id=' + encodeURIComponent(isVerse(g, i) ? g.ids[i].slice(2) : g.ids[i]);
const tiesOf = (i, type, fwd) => g.adj[i].filter(([, t, f]) => t === type && f === fwd).map(([j]) => j);
const answers = (j) => g.adj[j].some(([, type, fwd]) => !fwd && (type === 'best' || type === 'also'));
const rank = (j) => (!fitForGuidance(g, j) ? 2 : isVerse(g, j) && answers(j) ? 0 : 1);
const ranked = (list) => [...new Set(list)].sort((a, b) => rank(a) - rank(b) || a - b);
// Points reached in two steps, most often first: [point, how many ways].
function through(from, steps) {
  let front = new Map([[from, 1]]);
  for (const [type, fwd] of steps) {
    const next = new Map();
    for (const [i, n] of front) for (const j of tiesOf(i, type, fwd)) next.set(j, (next.get(j) || 0) + n);
    front = next;
  }
  front.delete(from);
  return [...front.entries()].sort((a, b) => b[1] - a[1] || a[0] - b[0]);
}
// Two routes of two steps, merged: each point once, with the ways added up, most first.
const merged = (a, b) => {
  const m = new Map();
  for (const [j, n] of a.concat(b)) m.set(j, (m.get(j) || 0) + n);
  return [...m.entries()].sort((x, y) => y[1] - x[1] || x[0] - y[0]);
};

// ------------------------------------------------------------------ the groups around each kind of center

function groupsFor(i) {
  const k = g.kind[i];
  const L = [], R = [];
  const add = (side, heading, items, wire = 'solid', more = null) => { if (items.length) side.push({ heading, items, wire, more }); };
  const pts = (list) => list.map((j) => ({ i: j }));
  const tie = (side, type, fwd, heading) => add(side, heading || verb(g, type, fwd), pts(ranked(tiesOf(i, type, fwd))), g.groupOf[type] === 'derived' ? 'dotted' : 'solid');
  const areaCard = (a) => (a >= 0 ? [{ area: a }] : []);
  const fit = (j) => fitForGuidance(g, j);
  if (k === 'v') {
    const t = textOf(g, i);
    add(L, 'is in', [{ i: g.index.get('t:' + t.id) }, { chapter: chapterOf(g, i) }]);
    tie(L, 'next', false, 'comes after');
    add(L, 'is reached from these starting points', pts(ranked([...tiesOf(i, 'best', false), ...tiesOf(i, 'also', false)].flatMap((s) => tiesOf(s, 'opens', false)))), 'dotted');
    add(L, 'is the answer the map gives to', [...tiesOf(i, 'best', false).map((j) => ({ i: j, note: 'its best line' })),
      ...tiesOf(i, 'also', false).filter((j) => !tiesOf(i, 'best', false).includes(j)).map((j) => ({ i: j, note: 'a further line' }))]);
    tie(L, 'leads_to', false);
    tie(R, 'teaches', true);
    for (const type of ['same_line', 'near_line']) add(R, verb(g, type, true), pts(ranked([...tiesOf(i, type, true), ...tiesOf(i, type, false)])), 'dotted');
    tie(R, 'step', false);
    tie(R, 'leads_to', true);
    tie(R, 'next', true, 'comes before');
  } else if (k === 'k') {
    add(L, 'belongs to the area', areaCard(g.area[i]));
    const lines = ranked(tiesOf(i, 'teaches', false));
    add(L, 'is taught by', pts(lines.slice(0, LIST_MAX)), 'solid', lines.length > LIST_MAX ? { n: lines.length - LIST_MAX, i } : null);
    add(R, 'is taught in the lines that answer', merged(through(i, [['teaches', false], ['best', false]]), through(i, [['teaches', false], ['also', false]]))
      .slice(0, LIST_MAX).map(([j, n]) => ({ i: j, n, unit: 'lines' })), 'dotted');
    const shared = new Map();
    for (const v of tiesOf(i, 'teaches', false).filter(fit)) for (const t of tiesOf(v, 'teaches', true)) if (t !== i) shared.set(t, (shared.get(t) || 0) + 1);
    add(R, 'shares lines with', [...shared.entries()].sort((a, b) => b[1] - a[1] || a[0] - b[0]).slice(0, 8).map(([j, n]) => ({ i: j, n, unit: 'lines shared' })), 'dotted');
  } else if (k === 's') {
    add(L, 'belongs to the area', areaCard(g.area[i]));
    tie(L, 'has', false);
    tie(L, 'opens', false);
    // The map's lines for it: lines fit for guidance are its answers; a line kept for the record stands apart, stepped back.
    const fitOnly = (type) => ranked(tiesOf(i, type, true)).filter(fit).map((j) => ({ i: j }));
    add(R, verb(g, 'best', true), fitOnly('best'));
    add(R, verb(g, 'also', true), fitOnly('also'));
    add(R, 'names these lines, which are kept for the record and never offered as guidance',
      ranked([...tiesOf(i, 'best', true), ...tiesOf(i, 'also', true)]).filter((j) => !fit(j)).map((j) => ({ i: j })));
    tie(R, 'mixed', true);
    add(R, 'has lines that teach', merged(through(i, [['best', true], ['teaches', true]]), through(i, [['also', true], ['teaches', true]]))
      .slice(0, LIST_MAX).map(([j, n]) => ({ i: j, n, unit: 'lines' })), 'dotted');
  } else if (k === 'f') {
    add(L, 'belongs to the area', areaCard(g.area[i]));
    tie(R, 'opens', true);
    add(R, 'leads to these best lines', through(i, [['opens', true], ['best', true]]).filter(([j]) => fit(j)).slice(0, LIST_MAX).map(([j]) => ({ i: j })), 'dotted');
  } else if (k === 'h') {
    add(L, 'belongs to the area', areaCard(g.area[i]));
    tie(R, 'has', true);
  }
  return [L, R];
}

// ------------------------------------------------------------------ cards

function cautionNote(i) {
  const c = cautionOf(g, i);
  if (!c) return null;
  if (c[1]) return el('p', { class: 'rv-caution' }, el('span', { class: 'sign', 'aria-hidden': 'true', text: '!' }), el('span', { text: c[0] }));
  return el('p', { class: 'rv-own', text: c[0] });
}

const cap = (s) => s[0].toUpperCase() + s.slice(1);

function card(item, wire) {
  if (item.area != null) {
    const a = address(g, g.d.areap[item.area]);
    return el('li', { class: 'conn-card', 'data-wire': wire }, el('p', { class: 'conn-card-kind', text: 'Area of life' }),
      el('a', { class: 'conn-card-name', href: a.href, 'data-soon': a.soon, text: g.areas[item.area] }));
  }
  if (item.chapter) {
    const a = address(g, item.chapter[1]);
    return el('li', { class: 'conn-card', 'data-wire': wire }, el('p', { class: 'conn-card-kind', text: 'Chapter' }),
      el('a', { class: 'conn-card-name', href: a.href, 'data-soon': a.soon, text: item.chapter[0] }));
  }
  const i = item.i, record = !fitForGuidance(g, i);
  const kind = record ? 'Verse, kept for the record' : cap(kindWord(g, i));
  const extra = item.note ? ' · ' + item.note : item.n > 1 ? ` · ${item.n} ${item.unit}` : '';
  const page = pageAddress(g, i);
  const main = centerable(i)
    ? el('a', { class: 'conn-card-name', href: hashOf(i), text: nameOf(g, i) })
    : page ? el('a', { class: 'conn-card-name', href: page.href, 'data-soon': page.soon, text: nameOf(g, i) }) : el('span', { class: 'conn-card-name', text: nameOf(g, i) });
  const open = centerable(i) && page
    ? el('a', { class: 'conn-card-open', href: page.href, 'data-soon': page.soon, text: isVerse(g, i) ? 'Read it in its chapter' : 'Open its page' }) : null;
  return el('li', { class: 'conn-card' + (record ? ' is-record' : ''), 'data-wire': wire },
    el('p', { class: 'conn-card-kind', text: kind + extra }), main, record ? cautionNote(i) : null, open);
}

function side(name, cls, groups, center) {
  const head = el('h3', { class: 'conn-side-title', text: name });
  if (!groups.length) return el('div', { class: 'conn-side ' + cls }, head, el('p', { class: 'conn-none', text: 'Nothing on this side.' }));
  return el('div', { class: 'conn-side ' + cls }, head,
    ...groups.map((grp) => {
      const more = grp.more ? pageAddress(g, grp.more.i) : null;
      return el('section', { class: 'conn-group' },
        el('h4', {}, el('span', { class: 'conn-from', text: center + ' ' }), grp.heading),
        el('ul', { class: 'conn-cards' }, ...grp.items.map((it) => card(it, grp.wire))),
        grp.more ? el('p', { class: 'conn-more' }, `And ${grp.more.n} more lines. `, more ? el('a', { href: more.href, 'data-soon': more.soon, text: 'All of them on its page' }) : null) : null);
    }));
}

async function centerCard(i) {
  const verse = isVerse(g, i);
  const page = pageAddress(g, i);
  const where = verse ? ' · ' + textOf(g, i).name : g.area[i] >= 0 ? ' · ' + g.areas[g.area[i]] : '';
  const name = el('p', { class: 'conn-center-name', text: nameOf(g, i) });
  const box = el('article', { class: 'conn-center' + (verse ? ' surface-pig' : ''), 'data-pig': verse ? textOf(g, i).pig : false, 'aria-labelledby': 'conn-title' },
    el('p', { class: 'conn-card-kind', text: cap(kindWord(g, i)) + where }), name);
  const x = g.d.x[i];
  if (g.kind[i] === 'k' && x) box.append(el('p', { class: 'conn-center-sa', lang: 'sa', text: x.sa }), el('p', { class: 'conn-center-en', text: x.g + '.' }));
  const own = cautionNote(i);
  if (own) box.append(own);
  const links = el('p', { class: 'conn-open' });
  if (page) links.append(el('a', { href: page.href, 'data-soon': page.soon, text: verse ? 'Read it in its chapter' : 'Open its page' }), ' ');
  links.append(el('a', { href: address(g, 'wisdom-map/library/').href + hashOf(i), text: 'See it in the whole library' }));
  box.append(links);
  if (verse) {
    try {
      const w = await wordsOf(g, i);
      if (w) name.after(el('p', { class: 'sa conn-center-sa', lang: textOf(g, i).lang || 'sa' }, ...w.sa.split('\n').map((line) => el('span', { class: 'sa-line', text: line }))),
        el('p', { class: 'conn-center-en', text: w.en }));
    } catch (err) {
      console.error('Wisdom Library: the verse did not load', err);
      name.after(el('p', { class: 'conn-small', text: 'The verse’s words did not load. Its chapter has them.' }));
    }
  }
  return box;
}

// ------------------------------------------------------------------ the wires

function drawWires() {
  wires.replaceChildren();
  const center = board.querySelector('.conn-center');
  if (!center || getComputedStyle(wires).display === 'none') return;
  const b = board.getBoundingClientRect(), c = center.getBoundingClientRect();
  wires.setAttribute('viewBox', `0 0 ${b.width.toFixed(1)} ${b.height.toFixed(1)}`);
  const cy = c.top - b.top + Math.min(c.height / 2, 90);
  for (const li of board.querySelectorAll('.conn-card')) {
    const r = li.getBoundingClientRect();
    const left = r.right <= c.left + 1;
    const x1 = left ? c.left - b.left : c.right - b.left, x2 = left ? r.right - b.left : r.left - b.left, y2 = r.top - b.top + Math.min(r.height / 2, 30);
    const mid = (x1 + x2) / 2;
    const path = document.createElementNS(SVG, 'path');
    path.setAttribute('d', `M${x1.toFixed(1)} ${cy.toFixed(1)}C${mid.toFixed(1)} ${cy.toFixed(1)} ${mid.toFixed(1)} ${y2.toFixed(1)} ${x2.toFixed(1)} ${y2.toFixed(1)}`);
    if (li.dataset.wire === 'dotted') path.setAttribute('class', 'is-dotted');
    if (li.classList.contains('is-record')) path.classList.add('is-record');
    wires.append(path);
  }
}

// ------------------------------------------------------------------ the page

async function show(i, moveFocus) {
  note.classList.remove('is-error');
  if (i < 0 || !centerable(i)) {
    title.textContent = 'This point cannot stand in the middle';
    note.textContent = i >= 0 && isVerse(g, i)
      ? 'This line is kept for the record and is not offered as guidance, so it is read in its chapter. Type another point below.'
      : 'The address names no point the map can put in the middle. Type a verse, a topic, a situation, a starting point or a theme below.';
    board.replaceChildren(wires);
    if (moveFocus) title.focus();
    return;
  }
  title.textContent = nameOf(g, i);
  const [L, R] = groupsFor(i);
  const total = [...L, ...R].reduce((n, grp) => n + grp.items.length, 0);
  note.textContent = `${total} ${total === 1 ? 'tie' : 'ties'} shown. A card’s name puts that point in the middle; its second link opens its page.`;
  const center = await centerCard(i);
  board.replaceChildren(wires, center, side('What leads to it', 'conn-left', L, nameOf(g, i)), side('What follows from it', 'conn-right', R, nameOf(g, i)));
  requestAnimationFrame(drawWires);
  if (moveFocus) title.focus();
}

function fromAddress(moveFocus) {
  const m = /^#id=(.+)$/.exec(location.hash);
  let id = 'v:Gita 2.47';
  if (m) { try { const raw = decodeURIComponent(m[1]); id = /^(k|s|f|th|t|y|c|a):/.test(raw) ? raw : 'v:' + raw; } catch (err) { /* keep the first line */ } }
  show(g.index.has(id) ? g.index.get(id) : -1, moveFocus);
}

// "Show another point": a name from the list, or a reference typed the way the search box takes it. The
// text's name may be short ("gita", "bg") and the number may use dots, colons or spaces. The short names and the
// texts cited by their own chapter count come in the library data (g.d.alias, g.d.own), from the registry.
function byReference(typed) {
  const SHORT = g.d.alias || {};
  const m = /^(\D+?)\s+(\d[\d.: ]*[a-z+\d]*)$/.exec(typed.toLowerCase().replace(/[^\p{L}\p{N}.:+ ]+/gu, ' ').replace(/\s+/g, ' ').trim());
  if (!m) return -1;
  const words = m[1].split(' ').map((w) => SHORT[w] || w);
  const find = (num) => {
    for (let i = g.firstVerse; i < g.n; i++) {
      const r = nameOf(g, i).toLowerCase();
      if (r.endsWith(' ' + num) && words.every((w) => r.includes(w))) return i;
    }
    return -1;
  };
  const n = m[2].trim().replace(/\s*[: ]\s*/g, '.').replace(/\.+$/, '');
  let i = find(n);
  // A text that is a run of chapters in a larger work may be cited by its own count ("Vidura 1.16" is its first chapter, verse 16).
  const span = i < 0 ? Object.entries(g.d.own || {}).find(([id]) => words.includes(id.toLowerCase())) : null;
  const own = span && /^(\d+)\.(\d+)$/.exec(n);
  if (own && Number(own[1]) >= 1 && Number(own[1]) <= span[1].count) i = find(`${span[1].book}.${span[1].first - 1 + Number(own[1])}.${own[2]}`);
  return i;
}

async function start() {
  try { g = await loadGraph(); } catch (err) {
    console.error('Wisdom Library: the connection data did not load', err);
    title.textContent = 'The map did not load';
    note.classList.add('is-error');
    note.textContent = 'The library did not load. Check your connection, then reload this page.';
    return;
  }
  names = pickNames(g);
  document.getElementById('conn-names').replaceChildren(...names.flatMap((n, i) => (centerable(i) ? [el('option', { value: n })] : [])));
  document.getElementById('conn-pick').addEventListener('submit', (e) => {
    e.preventDefault();
    const box = document.getElementById('conn-ref');
    let i = byReference(box.value);
    if (i < 0) i = resolve(g, names, box.value);
    if (i < 0 || !centerable(i)) {
      note.classList.add('is-error');
      note.textContent = '';   // cleared first, so the same words are announced again
      note.textContent = i >= 0 ? 'That line is kept for the record and is not offered as guidance; read it in its chapter. Try another point.'
        : box.value.trim() ? 'No point has that name or reference. Pick a name from the suggestions, or type a reference such as Gita 2.47.'
          : 'Type a reference, such as Gita 2.47, or a topic, such as Effort.';
      box.focus();
      return;
    }
    box.value = '';
    location.hash = hashOf(i).slice(1);
  });
  addEventListener('hashchange', () => fromAddress(true));
  new ResizeObserver(() => requestAnimationFrame(drawWires)).observe(board);
  document.fonts.ready.then(() => requestAnimationFrame(drawWires));
  fromAddress(false);
}
start();
