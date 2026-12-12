// The library's graph as both graph pages read it: every point, every tie, the tie table (the words a tie
// reads in, its group and its cost), the route finder and the verses' words, fetched once and shared.
// The places of the points were worked out when the site was built (tools/build_layout.py); nothing is laid
// out here.

import { address, explicit, root } from './dom.js';

let loading = null;
export function loadGraph() {
  if (!loading) {
    loading = fetch(root + 'assets/data/library.json')
      .then((r) => { if (!r.ok) throw new Error('HTTP ' + r.status); return r.json(); })
      .then(decode)
      .catch((err) => { loading = null; throw err; });
  }
  return loading;
}

const KIND = { t: 'text', v: 'verse', k: 'concept', s: 'situation', f: 'feeling', h: 'theme', y: 'saying', c: 'chain', a: 'arc' };

function decode(d) {
  // A verse's id is its text and reference; the file lists only the other points' ids.
  // A text marked `headed` (the Vedic selection) keys each verse by its full heading, so its id has no text name.
  d.ids = d.ids.concat(d.vt.map((t, k) => 'v:' + (d.texts[t].headed ? '' : d.texts[t].id + ' ') + d.l[d.ids.length + k]));
  const n = d.ids.length;
  const g = {
    d, n, ids: d.ids, kind: d.k, label: d.l, path: d.u, area: d.ar, extent: d.extent,
    pos: Float32Array.from(d.p), firstVerse: n - d.vt.length,
    index: new Map(d.ids.map((id, i) => [id, i])),
    tie: Object.fromEntries(d.ties.map((t) => [t.type, t])),
    groupOf: Object.fromEntries(d.ties.map((t) => [t.type, t.group])),
    kindName: Object.fromEntries(d.kinds.map((k) => [k.type, k])),
    texts: d.texts, areas: d.areas, chap: d.chap, built: d.built,
  };
  // How far the points other than verses reach: the picture fits this when the verses are switched off.
  g.innerExtent = 0;
  for (let i = 0; i < g.firstVerse; i++) for (let k = 0; k < 3; k++) g.innerExtent = Math.max(g.innerExtent, Math.abs(g.pos[3 * i + k]));
  // Every tie, both ways: adj[i] is a list of [neighbor, type, forward].
  g.adj = Array.from({ length: n }, () => []);
  g.edgeTypes = Object.keys(d.e).sort((a, b) => d.ties.findIndex((t) => t.type === a) - d.ties.findIndex((t) => t.type === b));
  for (const type of g.edgeTypes) {
    const pairs = d.e[type];
    for (let j = 0; j < pairs.length; j += 2) {
      g.adj[pairs[j]].push([pairs[j + 1], type, true]);
      g.adj[pairs[j + 1]].push([pairs[j], type, false]);
    }
  }
  return g;
}

export const kindOf = (g, i) => KIND[g.kind[i]];
export const isVerse = (g, i) => g.kind[i] === 'v';
export const textOf = (g, i) => (isVerse(g, i) ? g.texts[g.d.vt[i - g.firstVerse]] : g.kind[i] === 't' ? g.texts.find((t) => 't:' + t.id === g.ids[i]) : null);
export const fitForGuidance = (g, i) => !isVerse(g, i) || g.d.g[i - g.firstVerse] === '1';
// A verse's caution, as the reader shows it: [sentence, hard] or null.
export const cautionOf = (g, i) => { const c = g.d.caution[i]; return c ? [g.d.cs[c[0]], c[1] === 1] : null; };

// A point's name: a verse by its full reference ("Bhagavad Gita 2.47"), or short for the picture ("Gita 2.47").
export function nameOf(g, i, short = false) {
  if (!isVerse(g, i)) return g.label[i];
  const t = textOf(g, i);
  if (t.headed) return g.label[i];
  return (short ? t.short : t.cite || t.name) + ' ' + g.label[i];   // cite: the name without "selection", as the site cites
}
// A shorter name for the picture: a saying by its source alone.
export function shortName(g, i) {
  if (isVerse(g, i)) return nameOf(g, i, true);
  const name = g.label[i];
  if (g.kind[i] === 'y') return name.split(': ')[0].slice(0, 40);
  return name.length > 44 ? name.slice(0, 42).trimEnd() + '…' : name;
}
export const kindWord = (g, i) => g.kindName[kindOf(g, i)].one;

// The site page a point opens: a verse's place in its chapter, or the page given for any other point.
const slug = (s) => s.toLowerCase().replace(/'/g, '').replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '');
export function pagePath(g, i) {
  if (isVerse(g, i)) return g.chap[g.d.vc[i - g.firstVerse]][1] + '#v' + slug(g.label[i]);
  return g.path[i];
}
export function pageAddress(g, i) {
  const p = pagePath(g, i);
  if (!p) return null;
  if (p.startsWith('#')) return { href: (root + (explicit ? 'index.html' : '')) + p, soon: false };   // a starting point asks its question on the home page
  return address(g, p);
}
export function chapterOf(g, i) {
  return isVerse(g, i) ? g.chap[g.d.vc[i - g.firstVerse]] : null;
}

// The words a tie reads in, walked from `a` to `b`.
export const verb = (g, type, forward) => (forward ? g.tie[type].verb : g.tie[type].reverse);
export const sentence = (g, [a, b, type, forward]) => [nameOf(g, a), verb(g, type, forward), nameOf(g, b)];

// The cheapest route over the ties of the given groups, written to give the same route as the builder's
// (tools/sitegen/ties.py): equal costs are settled by the order of the ids.
export function route(g, start, goal, groups) {
  const best = new Map([[start, 0]]), prev = new Map(), seen = new Set();
  const heap = [[0, g.ids[start], start]];
  const less = (x, y) => x[0] < y[0] || (x[0] === y[0] && x[1] < y[1]);
  const push = (item) => {
    heap.push(item);
    let k = heap.length - 1;
    while (k > 0) { const p = (k - 1) >> 1; if (!less(heap[k], heap[p])) break; [heap[k], heap[p]] = [heap[p], heap[k]]; k = p; }
  };
  const pop = () => {
    const top = heap[0], last = heap.pop();
    if (heap.length) {
      heap[0] = last;
      let k = 0;
      for (;;) {
        const l = 2 * k + 1, r = l + 1; let m = k;
        if (l < heap.length && less(heap[l], heap[m])) m = l;
        if (r < heap.length && less(heap[r], heap[m])) m = r;
        if (m === k) break;
        [heap[k], heap[m]] = [heap[m], heap[k]]; k = m;
      }
    }
    return top;
  };
  while (heap.length) {
    const [dist, , node] = pop();
    if (seen.has(node)) continue;
    seen.add(node);
    if (node === goal) break;
    for (const [nb, type, fwd] of g.adj[node]) {
      if (!groups.has(g.groupOf[type]) || seen.has(nb)) continue;
      const nd = dist + g.tie[type].cost;
      const was = best.has(nb) ? best.get(nb) : Infinity;
      if (nd < was || (nd === was && g.ids[node] < g.ids[prev.get(nb)[0]])) {
        best.set(nb, nd); prev.set(nb, [node, type, fwd]);
        push([nd, g.ids[nb], nb]);
      }
    }
  }
  if (!seen.has(goal)) return null;
  const hops = [];
  for (let node = goal; node !== start;) {
    const [p, type, fwd] = prev.get(node);
    hops.push([p, node, type, fwd]);
    node = p;
  }
  return hops.reverse();
}

// The verses' words, one file per text, fetched when a verse is opened.
const words = new Map();
export function wordsOf(g, i) {
  if (!isVerse(g, i)) return Promise.resolve(null);
  const n = g.d.vt[i - g.firstVerse];
  if (!words.has(n)) {
    words.set(n, fetch(root + `assets/data/words/${n}.json`)
      .then((r) => { if (!r.ok) throw new Error('HTTP ' + r.status); return r.json(); })
      .then((rows) => new Map(rows.map(([k, sa, en]) => [k, { sa, en }])))
      .catch((err) => { words.delete(n); throw err; }));
  }
  return words.get(n).then((m) => m.get(i) || null);
}

// Names a reader may type, each once: a name two points share says what each is.
export function pickNames(g) {
  const counts = new Map();
  // A saying is named by its source, which may be a verse's reference too, so it always says it is a saying.
  const base = Array.from({ length: g.n }, (_, i) => (isVerse(g, i) ? nameOf(g, i, true) : g.kind[i] === 'y' ? shortName(g, i) + ' (saying)' : g.label[i]));
  for (const b of base) counts.set(b.toLowerCase(), (counts.get(b.toLowerCase()) || 0) + 1);
  return base.map((b, i) => (counts.get(b.toLowerCase()) > 1 ? `${b} (${kindWord(g, i)})` : b));
}
// A typed name to a point: the exact name first, then a full reference, then the one name that starts with it.
export function resolve(g, names, typed) {
  const t = typed.trim().toLowerCase().replace(/\s+/g, ' ');
  if (!t) return -1;
  let i = names.findIndex((x) => x.toLowerCase() === t);
  if (i < 0) i = g.ids.findIndex((_, k) => isVerse(g, k) && nameOf(g, k).toLowerCase() === t);
  if (i < 0) {   // a name two points share, typed without what it is: the verse first, else the first listed
    const same = names.reduce((acc, x, k) => (x.toLowerCase().startsWith(t + ' (') ? acc.concat(k) : acc), []);
    if (same.length) i = same.find((k) => isVerse(g, k)) ?? same[0];
  }
  if (i < 0) {
    const starts = names.reduce((acc, x, k) => (x.toLowerCase().startsWith(t) ? acc.concat(k) : acc), []);
    if (starts.length === 1) i = starts[0];
  }
  return i;
}
