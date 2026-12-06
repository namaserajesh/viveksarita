// The topics wheel: pointing at a topic shows what it is tied to, the arrow keys move around the ring,
// and a page may light the topics a question touches. Used on the home page (as the dial, where each lit
// topic is also tied to the hub), on the Wisdom Map, and as a text's own graph on its home page (textgraph.js).

// Options: `label`, the name of the grid of points ("Topics" on the wheel); `compact`, the media query under which the
// drawing is a picture only (a phone; a text's own graph adds touch screens, where its points sit closer than a finger).
export function initWheel(wheel, { label = 'Topics', compact: picture = '(max-width: 43.99rem)' } = {}) {
  const box = wheel.parentElement;
  const links = [...wheel.querySelectorAll('.wheel-topic')];           // clockwise, as drawn
  asGrid(wheel, links, label);
  const topics = new Map(links.map((a) => [a.dataset.topic, a]));
  const threads = [...wheel.querySelectorAll('.wheel-threads path')];
  const areas = [...wheel.querySelectorAll('.wheel-area')];
  const ties = new Map([...wheel.querySelectorAll('.dial-ties path')].map((p) => [p.dataset.topic, p]));   // the dial only
  const readout = {
    sa: box.querySelector('.wheel-readout-sa'),
    name: box.querySelector('.wheel-readout-name'),
    count: box.querySelector('.wheel-readout-count'),
  };
  const resting = { name: readout.name.textContent, count: readout.count.textContent };
  let lit = new Set();      // topics a typed question touches
  let pointed = null;       // the topic under the pointer or holding focus

  function paint() {
    const near = new Set();
    for (const p of threads) {
      const a = p.dataset.a, b = p.dataset.b;
      const on = pointed ? (a === pointed || b === pointed) : (lit.has(a) && lit.has(b));
      p.classList.toggle('is-on', on);
      if (on && pointed) { near.add(a); near.add(b); }
    }
    const litAreas = new Set();
    for (const [id, a] of topics) {
      a.classList.toggle('is-lit', lit.has(id));
      a.classList.toggle('is-pointed', id === pointed);
      a.classList.toggle('is-near', near.has(id) && id !== pointed);
      if (lit.has(id)) litAreas.add(a.dataset.area);
    }
    if (pointed) litAreas.add(topics.get(pointed).dataset.area);
    areas.forEach((t) => t.classList.toggle('is-lit', litAreas.has(t.dataset.area)));
    wheel.classList.toggle('is-picking', Boolean(pointed) || lit.size > 0);
    // On the dial each lit topic is tied to the hub, and the thread runs in to the hub from the left knot.
    for (const [id, p] of ties) p.classList.toggle('is-on', lit.has(id));
    wheel.classList.toggle('is-tied', ties.size > 0 && lit.size > 0);

    if (pointed) {
      const a = topics.get(pointed);
      readout.sa.textContent = a.dataset.sa;
      readout.sa.lang = a.dataset.lang || 'sa';
      fitLine(readout.sa);
      readout.name.textContent = a.dataset.name;
      // A text's own graph gives each point its own fact (data-count); a topic on the library's wheel counts its lines.
      readout.count.textContent = a.dataset.count || a.dataset.lines + ' lines';
    } else if (lit.size) {
      readout.sa.textContent = '';
      fitLine(readout.sa);
      readout.name.textContent = lit.size === 1 ? topics.get([...lit][0]).dataset.name : lit.size + ' topics';
      readout.count.textContent = 'touch your question';
    } else {
      readout.sa.textContent = '';
      fitLine(readout.sa);
      readout.name.textContent = resting.name;
      readout.count.textContent = resting.count;
    }
  }

  for (const a of links) {
    const id = a.dataset.topic;
    const on = () => { pointed = id; paint(); };
    const off = () => { if (pointed === id) { pointed = null; paint(); } };
    a.addEventListener('pointerenter', on);
    a.addEventListener('pointerleave', off);
    a.addEventListener('focus', on);
    a.addEventListener('blur', off);
  }

  // The wheel is one stop in the tab order; the arrow keys move around the ring from there.
  let current = 0;
  const setCurrent = (i) => { current = (i + links.length) % links.length; links.forEach((a, n) => { a.tabIndex = n === current ? 0 : -1; }); };
  setCurrent(0);
  links.forEach((a, i) => a.addEventListener('focus', () => setCurrent(i)));
  wheel.addEventListener('keydown', (e) => {
    const step = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[e.key];
    let next = null;
    if (step) next = current + step;
    else if (e.key === 'Home') next = 0;
    else if (e.key === 'End') next = links.length - 1;
    else if (e.key === 'PageDown' || e.key === 'PageUp') {
      // Area to area: the first topic of the next area, or of the one before.
      const n = links.length, at = (i) => links[(i + n) % n].dataset.area, here = at(current);
      let i = current;
      if (e.key === 'PageDown') { do i++; while (at(i) === here && i < current + n); }
      else { do i--; while (at(i) === here && i > current - n); while (at(i - 1) === at(i) && i > current - n) i--; }
      next = i;
    }
    if (next === null || !e.target.closest('.wheel-topic')) return;
    e.preventDefault();
    setCurrent(next);
    links[current].focus();
  });

  // On a phone the wheel is shown without names and its dots are too small to tap, so there it is a
  // picture only: out of the tab order and silent to a screen reader. Each page gives the same facts
  // another way (the topics named under the question; the table under the map).
  const compact = matchMedia(picture);
  // `inert` exists on HTML elements only, so it goes on the box around the drawing; on the svg itself it does nothing.
  // The topics also leave the tab order by hand, so no link in the hidden drawing ever reads as a tab stop.
  const setCompact = () => {
    box.inert = compact.matches; box.setAttribute('aria-hidden', String(compact.matches));
    if (compact.matches) links.forEach((a) => { a.tabIndex = -1; }); else setCurrent(current);
  };
  setCompact();
  compact.addEventListener('change', setCompact);

  return { links, setLit(next) { lit = next; paint(); } };
}

// The points as a layout grid, the composite widget a roving tab stop needs for a screen reader to follow it: one row
// per area (or group), one cell per point, each cell holding its link. Done here, with the arrow keys, so a page without
// the script keeps plain links. The rows are made inside the points' own group, in drawing order, so nothing moves.
const SVG = 'http://www.w3.org/2000/svg';
function asGrid(wheel, links, label) {
  if (!links.length) return;
  const holder = links[0].parentNode;
  holder.setAttribute('role', 'grid');
  holder.setAttribute('aria-label', label);
  let row = null, area = null;
  for (const a of links) {
    if (a.dataset.area !== area || !row) {
      area = a.dataset.area;
      row = document.createElementNS(SVG, 'g');
      row.setAttribute('role', 'row');
      const name = wheel.querySelector(`.wheel-area[data-area="${CSS.escape(area)}"]`);
      if (name) row.setAttribute('aria-label', name.getAttribute('aria-label') || name.querySelector('text').textContent);
      holder.appendChild(row);
    }
    const cell = document.createElementNS(SVG, 'g');
    cell.setAttribute('role', 'gridcell');
    cell.appendChild(a);
    row.appendChild(cell);
  }
}

// A Sanskrit name wider than the hub is set smaller until it fits (a long chapter name, on a text's own graph). A line
// with no room set (the wheel's own hub) is never measured as too wide, so it keeps its size.
function fitLine(el) {
  el.style.fontSize = '';
  if (!el.textContent || el.scrollWidth <= el.clientWidth + 1) return;
  const size = parseFloat(getComputedStyle(el).fontSize);
  el.style.fontSize = Math.max(11, Math.floor((size * el.clientWidth) / el.scrollWidth)) + 'px';
}
