// The topics wheel: pointing at a topic shows what it is tied to, the arrow keys move around the ring,
// and a page may light the topics a question touches. Used on the home page (as the dial, where each lit
// topic is also tied to the hub), on the Wisdom Map, and as a text's own graph on its home page (textgraph.js).

export function initWheel(wheel) {
  const box = wheel.parentElement;
  const links = [...wheel.querySelectorAll('.wheel-topic')];           // clockwise, as drawn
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
      readout.name.textContent = a.dataset.name;
      // A text's own graph gives each point its own fact (data-count); a topic on the library's wheel counts its lines.
      readout.count.textContent = a.dataset.count || a.dataset.lines + ' lines';
    } else if (lit.size) {
      readout.sa.textContent = '';
      readout.name.textContent = lit.size === 1 ? topics.get([...lit][0]).dataset.name : lit.size + ' topics';
      readout.count.textContent = 'touch your question';
    } else {
      readout.sa.textContent = '';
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
  const compact = matchMedia('(max-width: 43.99rem)');
  // `inert` exists on HTML elements only, so it goes on the box around the drawing; on the svg itself it does nothing.
  const setCompact = () => { box.inert = compact.matches; box.setAttribute('aria-hidden', String(compact.matches)); };
  setCompact();
  compact.addEventListener('change', setCompact);

  return { links, setLit(next) { lit = next; paint(); } };
}
