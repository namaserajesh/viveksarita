// The whole library as one graph. The canvas is a picture for the eye only (it is hidden from a screen
// reader); everything it can do is also done in the HTML beside it: the search box, the legend, the panel
// of a point's ties and the path told as an ordered list. Places come from the build; this file only turns,
// zooms and draws them.

import { address, el } from './dom.js';
import {
  loadGraph, kindOf, isVerse, textOf, fitForGuidance, cautionOf, nameOf, shortName, kindWord, pageAddress, verb,
  route, wordsOf, pickNames, resolve,
} from './graph.js';

const $ = (id) => document.getElementById(id);
const disc = $('lib-disc'), canvas = $('lib-canvas'), status = $('lib-status');
const ctx = canvas.getContext('2d');
const reduce = matchMedia('(prefers-reduced-motion: reduce)');
const narrow = matchMedia('(max-width: 43.99rem)');
const MAX_NEIGHBORS = 40;
const TURN = 0.05;   // radians a second, at rest

let g = null, names = [];
const view = { yaw: -0.35, pitch: 1.0, zoom: 1, cx: 0, cy: 0, cz: 0 };
let turning = !reduce.matches, dragging = false, tween = null, frameQueued = false, lastTime = 0;
let hover = -1, focus = -1, neighbors = new Map(), path = null, pathNodes = new Set();
const shown = { kinds: new Set('tvkshfyca'), groups: new Set(['map', 'tagged', 'derived']), color: 'kind' };
let sx, sy, sd, ss;               // each point's place on the screen, its depth and its scale, from the last frame
let W = 0, H = 0, DPR = 1, UI = 1;   // UI: marks a little smaller on a small screen
const stats = { frames: 0, ms: 0, worst: 0 };
canvas._stats = stats;             // read by the build's own checks of frame time

// ------------------------------------------------------------------ colors, from the stylesheet

let C = {};
const probe = document.createElement('canvas').getContext('2d', { willReadFrequently: true });
function rgb(value) {
  probe.clearRect(0, 0, 1, 1);
  probe.fillStyle = '#000';
  probe.fillStyle = value.trim() || '#000';
  probe.fillRect(0, 0, 1, 1);
  const [r, gg, b] = probe.getImageData(0, 0, 1, 1).data;
  return [r, gg, b];
}
const rgba = (c, a = 1) => `rgba(${c[0]},${c[1]},${c[2]},${a})`;
function readColors() {
  const cs = getComputedStyle(disc);
  const v = (name) => rgb(cs.getPropertyValue(name));
  C = {
    bg: v('--s-bg'), text: v('--s-text'), muted: v('--s-muted'), yellow: v('--s-sanskrit'), thread: v('--s-thread-line'),
    edge: v('--s-border-control'), slate: v('--pig-slate'),
    pig: Object.fromEntries(['gita', 'uddhava', 'ramayana', 'vedic', 'chanakya', 'vidura', 'krishna', 'slate'].map((p) => [p, v('--pig-' + p)])),
  };
  C.area = ['gita', 'uddhava', 'ramayana', 'vedic', 'chanakya', 'vidura', 'krishna', 'slate'].map((p) => C.pig[p]);
  C.font = cs.getPropertyValue('--font-ui').trim() || 'sans-serif';
  document.querySelectorAll('.lib-area-dot').forEach((d) => { d.style.background = rgba(C.area[Number(d.dataset.area)]); });
  draw();
}

// ------------------------------------------------------------------ projection

function size() {
  const r = disc.getBoundingClientRect();
  DPR = Math.min(2, devicePixelRatio || 1);
  W = Math.max(1, Math.round(r.width)); H = Math.max(1, Math.round(r.height));
  UI = Math.min(1, Math.max(0.7, Math.min(W, H) / 640));
  canvas.width = Math.round(W * DPR); canvas.height = Math.round(H * DPR);
  canvas.style.width = W + 'px'; canvas.style.height = H + 'px';
  draw();
}

function project() {
  const n = g.n, p = g.pos;
  const cyw = Math.cos(view.yaw), syw = Math.sin(view.yaw), cp = Math.cos(view.pitch), sp = Math.sin(view.pitch);
  const D = g.extent * 3.2;
  // Room is kept for the status line at the top, the buttons at the right and the text names at the rim.
  const reach = shown.kinds.has('v') ? g.extent : g.innerExtent * 1.3;
  const fit = (Math.min(W - 90, H - 70) / 2) / (reach * 1.04) * view.zoom;
  const ox = W / 2 - 18, oy = H / 2 + 12;
  for (let i = 0; i < n; i++) {
    const x = p[3 * i] - view.cx, y = p[3 * i + 1] - view.cy, z = p[3 * i + 2] - view.cz;
    const x1 = x * cyw - z * syw, z1 = x * syw + z * cyw;
    const y2 = y * cp - z1 * sp, z2 = y * sp + z1 * cp;
    const s = D / (D + z2);
    sx[i] = ox + x1 * s * fit; sy[i] = oy - y2 * s * fit; sd[i] = z2; ss[i] = s;
  }
}

// ------------------------------------------------------------------ drawing

const visible = (i) => {
  const k = g.kind[i];
  return shown.kinds.has(k === 'a' ? 'c' : k) || i === focus || neighbors.has(i) || pathNodes.has(i);
};

function colorOf(i) {
  const k = g.kind[i];
  if (shown.color === 'text' && (k === 'v' || k === 't')) return C.pig[textOf(g, i).pig] || C.muted;
  if (shown.color === 'area' && g.area[i] >= 0) return C.area[g.area[i]];
  return { t: C.text, v: C.muted, k: C.yellow, s: C.text, f: C.yellow, h: C.text, y: C.slate, c: C.muted, a: C.muted }[k];
}

function draw() {
  if (!g || frameQueued) return;
  frameQueued = true;
  requestAnimationFrame(frame);
}

function frame(now) {
  frameQueued = false;
  const t0 = performance.now();
  const dt = lastTime ? Math.min(0.1, (now - lastTime) / 1000) : 0;
  lastTime = now;
  if (turning && !dragging && !tween) view.yaw += TURN * dt;
  if (tween) stepTween(now);
  project();
  ctx.setTransform(DPR, 0, 0, DPR, 0, 0);
  ctx.clearRect(0, 0, W, H);
  const lit = focus >= 0 || path;
  drawTies(lit);
  drawVerses(lit);
  drawPoints(lit);
  drawHighlights();
  drawLabels();
  const ms = performance.now() - t0;
  stats.frames++; stats.ms += ms; stats.worst = Math.max(stats.worst, ms);
  if ((turning && !dragging) || tween) draw(); else lastTime = 0;
}

function drawTies(lit) {
  const style = {
    map: [C.text, 0.13, []], tagged: [C.yellow, 0.07, []], derived: [C.text, 0.4, [2, 3]], structure: [C.muted, 0.08, []],
  };
  ctx.lineWidth = 1;
  for (const type of g.edgeTypes) {
    const group = g.groupOf[type];
    if (!shown.groups.has(group)) continue;
    const pairs = g.d.e[type];
    const [col, alpha, dash] = style[group];
    ctx.strokeStyle = rgba(col, lit ? alpha * 0.45 : alpha);
    ctx.setLineDash(dash);
    ctx.beginPath();
    for (let j = 0; j < pairs.length; j += 2) {
      const a = pairs[j], b = pairs[j + 1];
      if (!visible(a) || !visible(b)) continue;
      ctx.moveTo(sx[a], sy[a]); ctx.lineTo(sx[b], sy[b]);
    }
    ctx.stroke();
  }
  ctx.setLineDash([]);
}

function drawVerses(lit) {
  if (!shown.kinds.has('v')) return;
  const zoomBoost = Math.min(2.2, Math.max(1, Math.sqrt(view.zoom)));
  let current = null;
  ctx.globalAlpha = lit ? 0.35 : 0.9;
  for (let i = g.firstVerse; i < g.n; i++) {
    const col = colorOf(i);
    if (col !== current) { ctx.fillStyle = rgba(col); current = col; }
    const r = 1.1 * ss[i] * zoomBoost;
    ctx.fillRect(sx[i] - r, sy[i] - r, 2 * r, 2 * r);
  }
  ctx.globalAlpha = 1;
}

let order = null;   // the points that are not verses, far to near
function drawPoints(lit) {
  if (!order) order = Array.from({ length: g.firstVerse }, (_, i) => i);
  order.sort((a, b) => sd[b] - sd[a]);
  for (const i of order) {
    if (!visible(i)) continue;
    ctx.globalAlpha = lit && i !== focus && !neighbors.has(i) && !pathNodes.has(i) ? 0.3 : 1;
    shape(i, 1);
  }
  ctx.globalAlpha = 1;
}

// Each kind has its own shape, so color is never the only cue.
function shape(i, grow) {
  const k = g.kind[i], x = sx[i], y = sy[i], s = Math.max(0.7, ss[i]) * grow * UI;
  const col = colorOf(i);
  ctx.fillStyle = rgba(col); ctx.strokeStyle = rgba(col); ctx.lineWidth = 1.5;
  ctx.beginPath();
  if (k === 't') {
    ctx.arc(x, y, 9 * s, 0, 2 * Math.PI); ctx.fillStyle = rgba(C.bg); ctx.fill(); ctx.lineWidth = 2.5; ctx.stroke();
    ctx.beginPath(); ctx.arc(x, y, 3 * s, 0, 2 * Math.PI); ctx.fillStyle = rgba(col); ctx.fill();
  } else if (k === 'k') { ctx.arc(x, y, 4.6 * s, 0, 2 * Math.PI); ctx.fill(); }
  else if (k === 's') { ctx.arc(x, y, 3 * s, 0, 2 * Math.PI); ctx.fill(); }
  else if (k === 'f') { ctx.arc(x, y, 4.2 * s, 0, 2 * Math.PI); ctx.lineWidth = 2; ctx.stroke(); }
  else if (k === 'h') { const r = 4 * s; ctx.rect(x - r, y - r, 2 * r, 2 * r); ctx.fill(); }
  else if (k === 'y') { ctx.arc(x, y, 2.4 * s, 0, 2 * Math.PI); ctx.fill(); }
  else if (k === 'c' || k === 'a') { const r = 5 * s; ctx.moveTo(x, y - r); ctx.lineTo(x + r, y); ctx.lineTo(x, y + r); ctx.lineTo(x - r, y); ctx.closePath(); ctx.fill(); }
  else { const r = 2.2 * s; ctx.rect(x - r, y - r, 2 * r, 2 * r); ctx.fill(); }
}

function drawHighlights() {
  // The focus's own ties, in the group's look, stronger.
  if (focus >= 0) {
    ctx.lineWidth = 1.5;
    for (const [i, type] of neighbors) {
      const group = g.groupOf[type];
      ctx.setLineDash(group === 'derived' ? [3, 3] : []);
      ctx.strokeStyle = rgba(group === 'tagged' ? C.yellow : C.text, 0.75);
      ctx.beginPath(); ctx.moveTo(sx[focus], sy[focus]); ctx.lineTo(sx[i], sy[i]); ctx.stroke();
    }
    ctx.setLineDash([]);
    for (const i of neighbors.keys()) shape(i, 1.35);
  }
  // A path, in the thread's red: the one place the picture uses it, with the focus ring.
  if (path) {
    ctx.strokeStyle = rgba(C.thread); ctx.lineWidth = 3; ctx.lineJoin = 'round';
    ctx.beginPath();
    path.forEach(([a, b], k) => { if (k === 0) ctx.moveTo(sx[a], sy[a]); ctx.lineTo(sx[b], sy[b]); });
    ctx.stroke();
    for (const i of pathNodes) { shape(i, 1.5); ring(i, 7, 2); }
  }
  if (focus >= 0) { shape(focus, 1.6); ring(focus, 11, 2.5); }
}

function ring(i, r, w) {
  ctx.beginPath(); ctx.arc(sx[i], sy[i], r * Math.max(0.8, ss[i]), 0, 2 * Math.PI);
  ctx.strokeStyle = rgba(C.thread); ctx.lineWidth = w; ctx.stroke();
}

// Labels never sit on one another: each tries above its point, then below, then to the right, and one that
// still meets a label already set is left out, unless it must show (the focus, a path, a text).
let boxes = [];
function label(i, text, weight = 600, must = false) {
  ctx.font = `${weight} 12.5px ${C.font}`;
  ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
  const w = ctx.measureText(text).width, h = 15, gap = (g.kind[i] === 't' ? 13 : 8) * Math.max(0.8, ss[i]);
  const tries = [[sx[i] - w / 2, sy[i] - gap - h], [sx[i] - w / 2, sy[i] + gap], [sx[i] + gap, sy[i] - h / 2], [sx[i] - gap - w, sy[i] - h / 2]];
  // One that must show and finds no room near its point moves further off, right or left, with a short leader.
  if (must) for (let k = 1; k <= 6; k++) for (const side of [1, -1]) tries.push([side > 0 ? sx[i] + gap + 10 : sx[i] - gap - 10 - w, sy[i] - h / 2 + side * k * (h + 2) * (k % 2 ? 1 : -1)]);
  const clear = (x, y) => boxes.every((b) => x + w < b[0] || x > b[2] || y + h < b[1] || y > b[3]);
  let spot = tries.find(([x, y]) => clear(x, y));
  if (!spot) { if (!must) return; spot = tries[0]; }
  const [x, y] = spot;
  boxes.push([x - 2, y - 1, x + w + 2, y + h + 1]);
  if (tries.indexOf(spot) > 3) {
    ctx.strokeStyle = rgba(C.muted, 0.8); ctx.lineWidth = 1;
    ctx.beginPath(); ctx.moveTo(sx[i], sy[i]); ctx.lineTo(x < sx[i] ? x + w : x, y + h / 2); ctx.stroke();
  }
  ctx.lineWidth = 4; ctx.lineJoin = 'round'; ctx.strokeStyle = rgba(C.bg, 0.92);
  ctx.strokeText(text, x, y + h / 2);
  ctx.fillStyle = rgba(C.text); ctx.fillText(text, x, y + h / 2);
}

function drawLabels() {
  boxes = [];
  if (focus >= 0) label(focus, shortName(g, focus), 700, true);
  if (hover >= 0 && hover !== focus) label(hover, shortName(g, hover), 600, true);
  if (path) for (const i of pathNodes) if (i !== focus) label(i, shortName(g, i), 500, true);
  for (let i = 0; i < g.firstVerse; i++) if (g.kind[i] === 't' && visible(i)) label(i, textOf(g, i).short, 600, !path && focus < 0);
}

// ------------------------------------------------------------------ the camera

function stopTurning() {
  if (!turning) return;
  turning = false;
  syncPause();
}
function syncPause() {
  const b = $('lib-pause');
  b.setAttribute('aria-pressed', String(!turning));
  b.classList.toggle('is-paused', !turning);
  $('lib-pause-name').textContent = turning ? 'Stop turning' : 'Start turning';
  b.title = turning ? 'Stop turning' : 'Start turning';
}

function goTo(target, zoom) {
  const end = { cx: target[0], cy: target[1], cz: target[2], zoom };
  if (reduce.matches) { Object.assign(view, end); tween = null; draw(); return; }
  tween = { start: performance.now(), from: { cx: view.cx, cy: view.cy, cz: view.cz, zoom: view.zoom }, end };
  draw();
}
function stepTween(now) {
  const t = Math.min(1, (now - tween.start) / 450), e = 1 - Math.pow(1 - t, 3);
  for (const k of ['cx', 'cy', 'cz', 'zoom']) view[k] = tween.from[k] + (tween.end[k] - tween.from[k]) * e;
  if (t >= 1) tween = null;
}
const at = (i) => [g.pos[3 * i], g.pos[3 * i + 1], g.pos[3 * i + 2]];
const zoomBy = (f) => { view.zoom = Math.min(14, Math.max(0.6, view.zoom * f)); draw(); };

// ------------------------------------------------------------------ pointer and wheel

const pointers = new Map();
let downAt = null, pinch = 0;
canvas.addEventListener('pointerdown', (e) => {
  stopTurning();
  pointers.set(e.pointerId, [e.clientX, e.clientY]);
  canvas.setPointerCapture(e.pointerId);
  downAt = [e.clientX, e.clientY];
  if (pointers.size === 2) { const [a, b] = [...pointers.values()]; pinch = Math.hypot(a[0] - b[0], a[1] - b[1]); }
  dragging = true;
});
canvas.addEventListener('pointermove', (e) => {
  if (!g) return;
  if (!pointers.has(e.pointerId)) { setHover(pick(e)); return; }
  const last = pointers.get(e.pointerId);
  pointers.set(e.pointerId, [e.clientX, e.clientY]);
  if (pointers.size === 2) {
    const [a, b] = [...pointers.values()];
    const d = Math.hypot(a[0] - b[0], a[1] - b[1]);
    if (pinch) zoomBy(d / pinch);
    pinch = d;
    return;
  }
  view.yaw += (e.clientX - last[0]) * 0.006;
  view.pitch = Math.min(Math.PI / 2, Math.max(0.12, view.pitch - (e.clientY - last[1]) * 0.006));
  draw();
});
const release = (e) => {
  if (!pointers.has(e.pointerId)) return;
  pointers.delete(e.pointerId);
  if (pointers.size < 2) pinch = 0;
  if (!pointers.size) {
    dragging = false;
    if (downAt && Math.hypot(e.clientX - downAt[0], e.clientY - downAt[1]) < 6 && e.type === 'pointerup') {
      const i = pick(e);
      if (i >= 0) setFocus(i, { from: 'picture' });
    }
    downAt = null;
    draw();
  }
};
canvas.addEventListener('pointerup', release);
canvas.addEventListener('pointercancel', release);
canvas.addEventListener('pointerleave', () => { if (!pointers.size) setHover(-1); });
// A plain wheel scrolls the page, so the picture never traps someone reading past it. The wheel zooms
// only with Ctrl or Command held, which is also how a trackpad pinch arrives.
canvas.addEventListener('wheel', (e) => {
  if (!e.ctrlKey && !e.metaKey) return;
  e.preventDefault();
  stopTurning();
  zoomBy(Math.exp(-e.deltaY * (e.deltaMode === 1 ? 0.05 : 0.0016)));
}, { passive: false });

function pick(e) {
  const r = canvas.getBoundingClientRect();
  const x = e.clientX - r.left, y = e.clientY - r.top;
  let best = -1, bestD = Infinity;
  for (let i = 0; i < g.n; i++) {
    if (!visible(i)) continue;
    const reach = isVerse(g, i) ? 6 : 13;
    const d = Math.hypot(sx[i] - x, sy[i] - y);
    if (d <= reach && d - (isVerse(g, i) ? 0 : 4) < bestD) { best = i; bestD = d - (isVerse(g, i) ? 0 : 4); }
  }
  return best;
}
function setHover(i) {
  if (i === hover) return;
  hover = i;
  canvas.style.cursor = i >= 0 ? 'pointer' : 'grab';
  draw();
}

// ------------------------------------------------------------------ focus: a point and its ties

// At most 40 neighbors, shared fairly between kinds of tie: one of each kind in turn, the map's first.
function chooseNeighbors(i) {
  const byType = new Map();
  for (const [nb, type, fwd] of g.adj[i]) {
    if (!shown.groups.has(g.groupOf[type])) continue;
    const key = type + (fwd ? '>' : '<');
    if (!byType.has(key)) byType.set(key, []);
    byType.get(key).push(nb);
  }
  const lists = [...byType.entries()].sort((a, b) => g.d.ties.findIndex((t) => t.type === a[0].slice(0, -1)) - g.d.ties.findIndex((t) => t.type === b[0].slice(0, -1)))
    .map(([key, list]) => [key.slice(0, -1), ranked(list)]);
  const out = new Map();
  for (let round = 0; out.size < MAX_NEIGHBORS; round++) {
    let added = false;
    for (const [type, list] of lists) {
      if (round < list.length && out.size < MAX_NEIGHBORS) { if (!out.has(list[round])) out.set(list[round], type); added = true; }
    }
    if (!added) break;
  }
  return out;
}

// A list of ties in the order it is read: the map's answers first, then other lines fit for guidance, then lines
// kept for the record; each in reading order.
const answers = (j) => g.adj[j].some(([, type, fwd]) => !fwd && (type === 'best' || type === 'also'));
const rank = (j) => (!fitForGuidance(g, j) ? 2 : isVerse(g, j) && answers(j) ? 0 : 1);
const ranked = (list) => list.slice().sort((a, b) => rank(a) - rank(b) || a - b);

function setFocus(i, { from = 'list', center = true } = {}) {
  stopTurning();
  focus = i;
  neighbors = i >= 0 ? chooseNeighbors(i) : new Map();
  if (i >= 0 && center) {
    // Centered on the point, near enough that the ties it shows are in view.
    const p = at(i);
    const reach = Math.max(120, ...[...neighbors.keys()].map((j) => { const q = at(j); return Math.hypot(q[0] - p[0], q[1] - p[1], q[2] - p[2]); }));
    goTo(p, Math.min(5, Math.max(1, g.extent / reach * 0.55)));
  }
  panel(i, from);
  draw();
}

function linkTo(i, text = nameOf(g, i)) {
  const a = pageAddress(g, i);
  if (!a) return el('span', { text });
  return el('a', { href: a.href, 'data-soon': a.soon, text });
}

const centerable = (i) => (isVerse(g, i) ? fitForGuidance(g, i) : 'ksfh'.includes(g.kind[i]));
const cardsHash = (i) => '#id=' + encodeURIComponent(isVerse(g, i) ? g.ids[i].slice(2) : g.ids[i]);

function cautionNote(i) {
  const c = cautionOf(g, i);
  if (!c) return null;
  if (c[1]) return el('p', { class: 'rv-caution' }, el('span', { class: 'sign', 'aria-hidden': 'true', text: '!' }), el('span', { text: c[0] }));
  return el('p', { class: 'rv-own', text: c[0] });
}

async function panel(i, from) {
  const box = $('lib-focus');
  if (i < 0) { box.hidden = true; status.textContent = 'No point chosen.'; return; }
  box.hidden = false;
  const name = nameOf(g, i);
  const t = textOf(g, i);
  const where = isVerse(g, i) ? t.name : g.area[i] >= 0 ? 'Area of life: ' + g.areas[g.area[i]] : '';
  $('lib-focus-kind').textContent = kindWord(g, i)[0].toUpperCase() + kindWord(g, i).slice(1) + (where ? ' · ' + where : '');
  $('lib-focus-title').textContent = name;
  const wordsBox = $('lib-focus-words');
  wordsBox.replaceChildren();
  const x = g.d.x[i];
  if (g.kind[i] === 'k' && x) {
    wordsBox.append(el('p', { class: 'lib-sa', lang: 'sa', text: x.sa }), el('p', { class: 'lib-gloss', text: `${x.g}. ${x.n} ${x.n === 1 ? 'line' : 'lines'} fit for guidance.` }));
  } else if (g.kind[i] === 'y' && x) {
    if (x.m) wordsBox.append(el('p', { class: 'lib-gloss', text: x.m + '.' }));
    if (x.t) wordsBox.append(el('p', { class: 'lib-small', text: x.t }));
  } else if (g.kind[i] === 'f') {
    wordsBox.append(el('p', { class: 'lib-small', text: 'A starting point: its page asks this question on the home page.' }));
  } else if (g.kind[i] === 't') {
    const count = g.adj[i].filter(([, type]) => type === 'in_text').length;
    wordsBox.append(el('p', { class: 'lib-small', text: `${count.toLocaleString('en')} verses.` }));
  }
  const note = cautionNote(i);
  if (note) wordsBox.append(note);
  // Ties, grouped by kind and direction, in the table's order; each list stops at ten and says how many more.
  const groups = new Map();
  for (const [nb, type, fwd] of g.adj[i]) {
    if (!shown.groups.has(g.groupOf[type])) continue;
    const key = type + (fwd ? '>' : '<');
    if (!groups.has(key)) groups.set(key, []);
    groups.get(key).push(nb);
  }
  const keys = [...groups.keys()].sort((a, b) => g.d.ties.findIndex((x2) => x2.type === a.slice(0, -1)) - g.d.ties.findIndex((x2) => x2.type === b.slice(0, -1)));
  const tiesBox = $('lib-focus-ties');
  tiesBox.replaceChildren(...keys.map((key) => {
    const type = key.slice(0, -1), list = ranked(groups.get(key));
    const items = list.slice(0, 10).map((j) => el('li', { class: fitForGuidance(g, j) ? '' : 'is-record' }, linkTo(j),
      fitForGuidance(g, j) ? null : el('span', { class: 'lib-small', text: ' (kept for the record, not offered as guidance)' })));
    const more = list.length > 10 ? el('p', { class: 'lib-small', text: `And ${list.length - 10} more.` }) : null;
    return el('section', { class: 'lib-ties' },
      el('h4', {}, el('span', { text: `${name} ${verb(g, type, key.endsWith('>'))}` }), el('span', { class: 'lib-count', text: String(list.length) })),
      el('ul', {}, ...items), more);
  }));
  if (!keys.length) tiesBox.append(el('p', { class: 'lib-small', text: 'No ties of the kinds switched on in the legend.' }));
  const cards = $('lib-focus-cards');
  cards.hidden = !centerable(i);
  cards.href = address(g, 'wisdom-map/connections/').href + cardsHash(i);
  const page = pageAddress(g, i), open = $('lib-focus-page');
  open.hidden = !page;
  if (page) { open.href = page.href; open.toggleAttribute('data-soon', page.soon); open.textContent = isVerse(g, i) ? 'Read it in its chapter' : 'Open its page'; }
  status.textContent = `${name}: ${neighbors.size} of its ties shown in the picture.`;
  if (from !== 'picture') $('lib-focus-title').focus({ preventScroll: from === 'hash' });
  if (isVerse(g, i)) {
    try {
      const w = await wordsOf(g, i);
      if (focus !== i || !w) return;
      const lang = t.lang || 'sa';
      wordsBox.prepend(el('p', { class: 'lib-en', text: w.en }),
        el('p', { class: 'lib-sa', lang }, ...w.sa.split('\n').map((line) => el('span', { class: 'sa-line', text: line }))));
    } catch (err) {
      console.error('Vivek Sarita: the verse did not load', err);
      wordsBox.prepend(el('p', { class: 'lib-small', text: 'The verse’s words did not load. Its chapter has them.' }));
    }
  }
}

// ------------------------------------------------------------------ the path

function showPath(a, b) {
  const box = $('lib-route');
  path = route(g, a, b, shown.groups);
  pathNodes = new Set(path ? path.flatMap(([x, y]) => [x, y]) : []);
  if (!path) {
    box.replaceChildren(el('p', { class: 'lib-say is-error', text: `No path joins ${nameOf(g, a)} and ${nameOf(g, b)} over the ties switched on. Switch on more kinds of tie in the legend and try again.` }));
    status.textContent = box.textContent;
    draw();
    return;
  }
  const steps = path.map(([x, y, type, fwd]) => el('li', {}, linkTo(x), ` ${verb(g, type, fwd)} `, linkTo(y),
    fitForGuidance(g, y) ? null : el('span', { class: 'lib-small', text: ' (kept for the record, not offered as guidance)' })));
  box.replaceChildren(el('h4', { id: 'lib-route-title', tabindex: '-1', text: `${path.length} ${path.length === 1 ? 'step' : 'steps'} from ${nameOf(g, a)} to ${nameOf(g, b)}` }),
    el('ol', { class: 'lib-steps' }, ...steps));
  status.textContent = `A path of ${path.length} steps is shown in red.`;
  // Frame the whole path.
  const pts = [...pathNodes].map(at);
  const mid = [0, 1, 2].map((k) => pts.reduce((s, p) => s + p[k], 0) / pts.length);
  const reach = Math.max(...pts.map((p) => Math.hypot(p[0] - mid[0], p[2] - mid[2])), 80);
  stopTurning();
  goTo(mid, Math.min(6, Math.max(1, g.extent / reach * 0.6)));
  $('lib-route-title').focus({ preventScroll: true });
}

// ------------------------------------------------------------------ the HTML twin: search, legend, path form

function say(id, text) {
  const p = $(id);
  p.textContent = '';
  p.textContent = text;
  p.classList.toggle('is-error', !!text);
}

function wire() {
  const list = $('lib-names');
  list.replaceChildren(...names.map((n) => el('option', { value: n })));
  $('lib-find').addEventListener('submit', (e) => {
    e.preventDefault();
    const box = $('lib-q'), i = resolve(g, names, box.value);
    if (i < 0) { say('lib-find-say', box.value.trim() ? `No point is named “${box.value.trim()}”. Pick a name from the suggestions as you type.` : 'Type a name, such as Gita 2.47, Effort or Afraid of failing.'); box.focus(); return; }
    say('lib-find-say', '');
    setFocus(i);
  });
  $('lib-path').addEventListener('submit', (e) => {
    e.preventDefault();
    const a = resolve(g, names, $('lib-from').value), b = resolve(g, names, $('lib-to').value);
    if (a < 0 || b < 0) {
      const which = a < 0 ? $('lib-from') : $('lib-to');
      $('lib-route').replaceChildren(el('p', { class: 'lib-say is-error', text: `No point is named “${which.value.trim() || '(nothing typed)'}”. Pick a name from the suggestions as you type.` }));
      which.focus();
      return;
    }
    showPath(a, b);
  });
  document.querySelectorAll('.lib-preset').forEach((btn) => btn.addEventListener('click', () => {
    const a = g.index.get(btn.dataset.from), b = g.index.get(btn.dataset.to);
    $('lib-from').value = names[a]; $('lib-to').value = names[b];
    showPath(a, b);
  }));
  document.querySelectorAll('[data-kind]').forEach((box) => box.addEventListener('change', () => {
    for (const k of box.dataset.kind) { if (box.checked) shown.kinds.add(k); else shown.kinds.delete(k); }
    draw();
  }));
  document.querySelectorAll('[data-group]').forEach((box) => box.addEventListener('change', () => {
    if (box.checked) shown.groups.add(box.dataset.group); else shown.groups.delete(box.dataset.group);
    if (focus >= 0) { neighbors = chooseNeighbors(focus); panel(focus, 'picture'); }
    draw();
  }));
  document.querySelectorAll('input[name="lib-color"]').forEach((r) => r.addEventListener('change', () => {
    shown.color = r.value;
    for (const k of ['kind', 'text', 'area']) $('lib-key-' + k).hidden = k !== r.value;
    draw();
  }));
  $('lib-focus-clear').addEventListener('click', () => { setFocus(-1); $('lib-q').focus(); });
  $('lib-pause').addEventListener('click', () => { turning = !turning; syncPause(); draw(); });
  $('lib-zoom-in').addEventListener('click', () => { stopTurning(); zoomBy(1.4); });
  $('lib-zoom-out').addEventListener('click', () => { stopTurning(); zoomBy(1 / 1.4); });
  $('lib-reset').addEventListener('click', () => { goTo([0, 0, 0], 1); });
  addEventListener('hashchange', fromHash);
}

function fromHash() {
  const m = /^#id=(.+)$/.exec(location.hash);
  if (!m) return;
  let id;
  try { id = decodeURIComponent(m[1]); } catch (err) { return; }
  const i = g.index.has(id) ? g.index.get(id) : g.index.has('v:' + id) ? g.index.get('v:' + id) : -1;
  if (i >= 0) setFocus(i, { from: 'hash' });
}

async function start() {
  try { g = await loadGraph(); } catch (err) {
    console.error('Vivek Sarita: the graph did not load', err);
    const reload = el('button', { class: 'btn-text', type: 'button', text: 'Reload' });
    reload.addEventListener('click', () => location.reload());
    status.replaceChildren('The library did not load. Check your connection, then ', reload, '.');
    status.classList.add('is-error');
    document.querySelector('main')?.classList.add('lib-failed');
    return;
  }
  sx = new Float32Array(g.n); sy = new Float32Array(g.n); sd = new Float32Array(g.n); ss = new Float32Array(g.n);
  names = pickNames(g);
  // On a phone the verses start switched off: 3,687 specks on a small screen hide the rest.
  if (narrow.matches) { shown.kinds.delete('v'); const box = document.querySelector('[data-kind="v"]'); if (box) box.checked = false; }
  if (reduce.matches) $('lib-pause').hidden = true;
  if (matchMedia('(pointer: coarse)').matches) $('lib-hint').textContent = 'Drag sideways to turn, pinch or use the buttons to zoom, tap a point to see its ties.';
  syncPause();
  status.textContent = `${g.n.toLocaleString('en')} points. ${turning ? 'Turning slowly; any touch stops it.' : ''}`;
  wire();
  new ResizeObserver(size).observe(disc);
  size();
  readColors();
  new MutationObserver(readColors).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
  matchMedia('(prefers-color-scheme: dark)').addEventListener('change', readColors);
  reduce.addEventListener('change', () => { if (reduce.matches) { turning = false; $('lib-pause').hidden = true; syncPause(); } });
  fromHash();
  draw();
}
start();

// The menus above the picture (what is drawn, the path finder) close on Escape and on a press outside them,
// and only one is open at a time. On a narrow screen they are plain folds and stay as the reader left them.
const menus = [...document.querySelectorAll('.lib-menu')];
const wide = matchMedia('(min-width: 62rem)');
for (const m of menus) m.addEventListener('toggle', () => { if (m.open && wide.matches) menus.forEach((o) => { if (o !== m) o.open = false; }); });
document.addEventListener('pointerdown', (e) => { if (wide.matches && !e.target.closest('.lib-menu')) menus.forEach((m) => { m.open = false; }); });
document.addEventListener('keydown', (e) => {
  if (e.key !== 'Escape' || !wide.matches) return;
  const open = menus.find((m) => m.open);
  if (open) { open.open = false; open.querySelector('summary').focus(); }
});

// Fill the screen: the picture with its bar, by the browser's own full-screen mode, where it has one.
const full = document.getElementById('lib-full'), app = document.getElementById('lib-app');
if (full && app.requestFullscreen && document.fullscreenEnabled) {
  full.hidden = false;
  full.addEventListener('click', () => { if (document.fullscreenElement) document.exitFullscreen(); else app.requestFullscreen().catch(() => {}); });
  document.addEventListener('fullscreenchange', () => {
    const on = document.fullscreenElement === app;
    full.setAttribute('aria-pressed', String(on));
    full.setAttribute('aria-label', on ? 'Leave full screen' : 'Fill the screen');
  });
}
