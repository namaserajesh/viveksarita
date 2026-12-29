// Leaf by leaf: a chapter read one verse at a time, the way a pothi is read, one leaf and then the next.
// The screen is the text's cloth wrap; on it lies the leaf, paper with ruled margins, the string hole punched
// through at the left and the leaf's number at the right, and under it the edges of the leaves still
// to read. The arrow keys, a swipe, the two buttons or the thread along the foot turn the leaves: the
// leaf lifts over its top edge, as a pothi leaf does. The last leaf closes the chapter and offers the
// next one. Every word shown is taken from the chapter page itself: nothing is fetched, nothing is changed.
//
// The reader itself is `pothi()`. A chapter page is one source of leaves; the reader's own saved lines
// (My book, kept.js) are the other. Both open the same reader, with the same controls, keys and states.

import { el } from './dom.js';

const ARROW = (d) => `<svg viewBox="0 0 24 24" width="24" height="24" aria-hidden="true"><path d="${d}" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"/></svg>`;
const still = () => matchMedia('(prefers-reduced-motion: reduce)').matches;

// A reader of leaves. What it reads comes from `o`:
//   name, pig             the title in the top bar; the cloth's pigment (none: the cover's night)
//   show()                what is shown: both, the original only, or English only
//   count()               how many leaves there are; asked again each time the reader opens
//   leaf(i)               { words, short, care, tools }: one leaf's words, the short name in its margin, whether
//                         it is a hard verse, and what can be done with it (copy, save, share), set under the book
//   end(again, close)     { words, short }: the leaf after the last one; `again` turns back to the first leaf
//   ref(i)                the thread's spoken value on that leaf
//   labels                { close, prev, next, place, end }: the controls' names and the thread's value at the end
//   start()               the leaf to open on
//   shown(i)              what to note on this device once a leaf is shown (optional)
//   land(at, opened, opener)   where focus goes once the reader has closed
export function pothi(o) {
  let last = 0;   // one place past the last leaf: the leaf that closes the book
  let at = 0, opened = 0, opener = null, stepped = false;   // `stepped`: the open reader holds a step in the browser's history

  const where = el('p', { class: 'byleaf-where', id: 'byleaf-title', text: o.name });
  const count = el('p', { class: 'byleaf-count' });
  // The reader's text size for the leaves: five steps, remembered on this device; 0.8 by default.
  const SIZES = [0.7, 0.8, 0.9, 1, 1.15];
  let sizeAt = 1;
  try { const v = localStorage.getItem('byleaf-size'); if (v !== null && /^[0-4]$/.test(v)) sizeAt = Number(v); } catch (e) { /* storage is off */ }
  const smaller = el('button', { class: 'icon-btn', type: 'button', 'aria-label': 'Smaller text', text: 'A−' });
  const larger = el('button', { class: 'icon-btn', type: 'button', 'aria-label': 'Larger text', text: 'A+' });
  const sizer = el('div', { class: 'byleaf-size', role: 'group', 'aria-label': 'Text size' }, smaller, larger);
  const close = el('button', { class: 'icon-btn byleaf-close', type: 'button', 'aria-label': o.labels.close });
  close.innerHTML = ARROW('M6 6l12 12M18 6L6 18');
  const stage = el('div', { class: 'byleaf-stage', 'aria-live': 'polite' });
  // The book: the leaves still to read lie under the open leaf, so their edges show how much is left.
  const pile = el('div', { class: 'byleaf-pile', 'aria-hidden': 'true' });
  const book = el('div', { class: 'byleaf-book' }, pile);
  stage.append(book);
  const prev = el('button', { class: 'byleaf-turn byleaf-prev', type: 'button', 'aria-label': o.labels.prev });
  prev.innerHTML = ARROW('M14.5 5l-7 7 7 7');
  const next = el('button', { class: 'byleaf-turn byleaf-next', type: 'button', 'aria-label': o.labels.next, autofocus: true });
  next.innerHTML = ARROW('M9.5 5l7 7-7 7');
  const thread = el('input', { class: 'byleaf-thread', type: 'range', min: '0', max: '0', step: '1', value: '0', 'aria-label': o.labels.place });
  const hint = el('p', { class: 'byleaf-hint', text: 'Arrow keys or a swipe turn the leaf' });
  // What can be done with the open verse (copy, save, share) sits on the cloth under the book, never on the
  // leaf itself: a manuscript leaf carries only its words, its margins and its number.
  const tools = el('div', { class: 'byleaf-tools' });
  const dialog = el('dialog', { class: 'byleaf surface-pig', 'aria-labelledby': 'byleaf-title', 'data-pig': o.pig || false },
    el('div', { class: 'byleaf-in' },
      el('header', { class: 'byleaf-top' }, where, count, sizer, close),
      stage,
      el('footer', { class: 'byleaf-foot' }, tools, prev, el('div', { class: 'byleaf-rail' }, thread, hint), next)));
  document.body.append(dialog);

  // A long verse steps its type down until the leaf fits the screen; the type never goes below a reading size,
  // so past that the leaf scrolls.
  function fit(leaf) {
    for (const scale of [1, 0.86, 0.74, 0.64]) {
      leaf.style.setProperty('--leaf-scale', scale);
      if (stage.scrollHeight <= stage.clientHeight + 1) break;
    }
  }
  function setSize(i) {
    sizeAt = Math.max(0, Math.min(SIZES.length - 1, i));
    dialog.style.setProperty('--leaf-user', SIZES[sizeAt]);
    // A button that turns off while it has focus would drop focus to the page: hand it to the other one.
    const toOff = (sizeAt === 0 && document.activeElement === smaller) ? larger : (sizeAt === SIZES.length - 1 && document.activeElement === larger) ? smaller : null;
    smaller.disabled = sizeAt === 0;
    larger.disabled = sizeAt === SIZES.length - 1;
    if (toOff) toOff.focus();
    const leaf = book.querySelector('.byleaf-leaf:not(.byleaf-gone)');
    if (leaf) fit(leaf);
  }
  const keepSize = () => { try { localStorage.setItem('byleaf-size', String(sizeAt)); } catch (e) { /* this visit only */ } };
  smaller.addEventListener('click', () => { setSize(sizeAt - 1); keepSize(); });
  larger.addEventListener('click', () => { setSize(sizeAt + 1); keepSize(); });
  setSize(sizeAt);

  // A leaf of the book: the string hole punched in the left margin, the words between the two ruled
  // margins, and in the right margin the book's short name and the leaf's number, as a manuscript carries them.
  function sheet(cls, folio, short, ...words) {
    return el('article', { class: 'byleaf-leaf surface-leaf' + cls },
      el('div', { class: 'byleaf-paper', 'aria-hidden': 'true' }),
      el('span', { class: 'byleaf-hole', 'aria-hidden': 'true' }),
      el('div', { class: 'byleaf-body' }, ...words),
      el('div', { class: 'byleaf-margin', 'aria-hidden': 'true' },
        el('span', { class: 'byleaf-short', text: short }), folio ? el('span', { class: 'byleaf-folio', text: folio }) : null));
  }
  function leafAt(i) {
    if (i === last) {
      const end = o.end(() => show(0, -1), () => dialog.close());
      return { leaf: sheet(' byleaf-end', '', end.short, ...end.words), actions: [] };
    }
    const one = o.leaf(i);
    return { leaf: sheet(one.care ? ' byleaf-care' : '', String(i + 1), one.short, ...one.words), actions: one.tools };
  }

  // The edges under the open leaf: one for every few leaves still to read, at most six, none on the last.
  function stack() {
    const left = last - at, edges = left ? Math.max(1, Math.round((6 * left) / last)) : 0;
    pile.replaceChildren(...Array.from({ length: edges }, (_, k) => el('span', { style: `--k:${k + 1}` })));
  }

  // A turn is one leaf rotating about its top edge, as a pothi leaf is lifted and laid over. Past edge-on the
  // leaf's back is hidden, so it leaves the eye at the moment it would in the hand.
  const UP = 'perspective(2600px) rotateX(96deg)', TURN_MS = 480;
  const shade = (el, from, to, easing) => el.animate([{ opacity: from }, { opacity: to }], { duration: TURN_MS, easing, pseudoElement: '::after' });
  let grow = null;
  function show(i, direction) {
    at = Math.max(0, Math.min(last, i));
    const { leaf, actions } = leafAt(at);
    const fromH = book.getBoundingClientRect().height;
    grow?.cancel();
    for (const gone of book.querySelectorAll('.byleaf-gone')) gone.remove();   // a turn still running ends at once
    const old = book.querySelector('.byleaf-leaf');
    const lost = Boolean(old?.contains(document.activeElement) || tools.contains(document.activeElement));   // focus on a control about to go
    if (old) {
      for (const a of old.getAnimations({ subtree: true })) a.cancel();
      old.classList.remove('byleaf-over');
      old.replaceWith(leaf);
    } else book.append(leaf);
    tools.replaceChildren(...actions);
    stack();
    stage.scrollTop = 0;
    fit(leaf);
    count.textContent = at === last ? 'The end' : `${at + 1} of ${last}`;
    thread.value = String(at);
    thread.setAttribute('aria-valuetext', at === last ? o.labels.end : o.ref(at));
    thread.style.setProperty('--at', last ? at / last : 0);
    // A button that turns off while it has focus would drop focus to the page, and the keys with it: hand focus
    // first to the closing leaf's way on, or to the other button.
    // Focus on a control that is about to go (the closing leaf's buttons after Home or "Read it again", or a tool under
    // the book once the leaf turns) moves to the turn forward, or it would fall out of the reader and take the keys with it.
    const off = (at === last && document.activeElement === next) ? (leaf.querySelector('.byleaf-on a, .byleaf-on button') || prev)
      : (at === 0 && document.activeElement === prev) ? next
        : lost ? (at === last ? leaf.querySelector('.byleaf-on a, .byleaf-on button') || prev : next) : null;
    prev.disabled = at === 0;
    next.disabled = at === last;
    off?.focus({ preventScroll: true });
    if (!direction || !old) return after();
    if (still() || Math.abs(direction) !== 1) {   // a jump along the thread, or reduced motion: a short fade
      leaf.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 160, easing: 'ease-out' });
      return after();
    }
    // The old leaf stays in the book for the length of the turn, pinned at its own height.
    const oldH = fromH;
    old.classList.add('byleaf-gone');
    if (direction < 0) old.classList.add('byleaf-under');
    old.style.height = `${oldH}px`;
    old.setAttribute('aria-hidden', 'true');
    old.inert = true;
    book.prepend(old);
    const done = () => old.remove();
    if (direction > 0) {
      // Forward: the leaf lifts, slow at first and quicker as it rises; the leaf under it comes out of its shadow.
      old.animate([{ transform: 'none' }, { transform: UP }], { duration: TURN_MS, easing: 'cubic-bezier(0.3, 0.05, 0.62, 0.6)' }).finished.then(done, done);
      shade(old, 0, 0.3, 'ease-in');
      shade(leaf, 0.22, 0, 'ease-out');
    } else {
      // Back: the leaf before comes down over the top edge and settles; the one it covers goes into its shadow.
      leaf.classList.add('byleaf-over');
      const land = leaf.animate([{ transform: UP }, { transform: 'none' }], { duration: TURN_MS, easing: 'cubic-bezier(0.28, 0.5, 0.58, 1)' });
      land.finished.then(() => { leaf.classList.remove('byleaf-over'); done(); }, () => {});
      shade(leaf, 0.3, 0, 'ease-out');
      shade(old, 0, 0.22, 'ease-in');
    }
    // A taller or shorter verse: the book grows or shrinks with the turn instead of jumping.
    const toH = book.getBoundingClientRect().height;
    if (Math.abs(toH - fromH) > 1) {
      grow = book.animate([{ height: `${fromH}px` }, { height: `${toH}px` }], { duration: TURN_MS * 0.8, easing: 'cubic-bezier(0.3, 0.1, 0.25, 1)' });
      grow.finished.then(() => { grow = null; }, () => {});
    }
    after();
  }
  function after() {
    document.dispatchEvent(new Event('leaves'));   // the site script marks a saved line and adds the picture button
    if (at < last) o.shown?.(at);
  }
  const turn = (step) => { if (at + step >= 0 && at + step <= last) show(at + step, step); };

  prev.addEventListener('click', () => turn(-1));
  next.addEventListener('click', () => turn(1));
  close.addEventListener('click', () => dialog.close());
  thread.addEventListener('input', () => { const to = Number(thread.value); show(to, to - at); });
  dialog.addEventListener('keydown', (e) => {
    if (e.target === thread || e.altKey || e.ctrlKey || e.metaKey) return;   // the thread moves by its own keys
    const busy = e.target.closest('button, a, input');
    const step = { ArrowRight: 1, ArrowDown: 1, PageDown: 1, ArrowLeft: -1, ArrowUp: -1, PageUp: -1 }[e.key] ?? (e.key === ' ' && !busy ? 1 : 0);
    if (step) { e.preventDefault(); turn(step); }
    else if (e.key === 'Home') { e.preventDefault(); show(0, -1); }
    else if (e.key === 'End') { e.preventDefault(); show(last, 1); }
  });
  // A swipe turns the leaf, on a touch screen only: a mouse drag is for selecting the words.
  let from = null;
  stage.addEventListener('pointerdown', (e) => { from = e.pointerType === 'touch' ? { x: e.clientX, y: e.clientY } : null; });
  stage.addEventListener('pointerup', (e) => {
    if (!from) return;
    const dx = e.clientX - from.x, dy = e.clientY - from.y;
    from = null;
    if (Math.abs(dx) > 56 && Math.abs(dx) > Math.abs(dy) * 2) turn(dx < 0 ? 1 : -1);
  });
  stage.addEventListener('pointercancel', () => { from = null; });

  function open(button) {
    last = o.count();
    if (!last || dialog.open) return;
    thread.max = String(last);
    opener = button;
    dialog.dataset.show = o.show?.() || 'both';
    dialog.showModal();          // shown first, so the leaf can be measured against the screen
    // The open reader is one step in the history, so Back closes it and stays on the page.
    history.pushState({ byleaf: true }, '');
    stepped = true;
    opened = Math.max(0, Math.min(last - 1, o.start()));
    show(opened, 0);
  }
  function land() {
    for (const leaf of book.querySelectorAll('.byleaf-leaf')) leaf.remove();
    pile.replaceChildren();
    tools.replaceChildren();
    document.dispatchEvent(new Event('leaves'));
    o.land(at, opened, opener);
  }
  dialog.addEventListener('close', () => {
    // Closed by its button or Escape: the reader's own step is taken back first, then the page lands.
    if (stepped) { stepped = false; addEventListener('popstate', land, { once: true }); history.back(); } else land();
  });
  // Back while the reader is open closes it.
  addEventListener('popstate', () => { if (stepped && dialog.open) { stepped = false; dialog.close(); } });

  return { open };
}

// ------------------------------------------------------------------ a chapter, leaf by leaf

const reader = document.querySelector('.reader');
const verses = reader ? [...reader.querySelectorAll('.rv')] : [];
const rows = [...document.querySelectorAll('[data-byleaf-row]')];

if (verses.length && rows.length) {
  const short = (reader.dataset.name || '').split(',')[0];
  const ref = (v) => v.querySelector('.rv-num a')?.textContent || '';

  // One verse as a leaf, built from its block on the page.
  const leaf = (i) => {
    const v = verses[i], words = [];
    const heading = v.previousElementSibling;
    if (heading?.classList.contains('rv-section')) words.push(el('p', { class: 'byleaf-section', text: heading.textContent }));
    words.push(el('p', { class: 'byleaf-ref', text: ref(v) }));
    for (const part of v.querySelectorAll('.rv-sa > *')) words.push(part.cloneNode(true));
    for (const part of v.querySelectorAll('.rv-en > *')) {
      if (part.matches('.rv-ties, .rv-check, .rv-actions')) continue;   // the ties and the check stay on the chapter page; the actions go under the book
      const copy = part.cloneNode(true);
      if (part.matches('.rv-meaning')) copy.className = 'byleaf-en';
      words.push(copy);
    }
    const src = v.querySelector('.rv-actions');
    return { words, short, care: v.classList.contains('rv-care'), tools: src ? [...src.cloneNode(true).childNodes] : [] };
  };

  // The leaf after the last verse: the chapter's own closing words, and the way on.
  const end = (again) => {
    const iti = reader.querySelector('.colophon-iti'), words = reader.querySelector('.colophon-words');
    const on = reader.querySelector('.pager-next');
    const once = el('button', { class: 'btn btn-quiet', type: 'button', text: 'Read it again' });
    once.addEventListener('click', again);
    return { short, words: [
      iti ? el('p', { class: 'byleaf-iti', lang: 'sa', text: iti.textContent }) : null,
      el('p', { class: 'byleaf-en', text: words ? words.textContent : 'Here the chapter ends.' }),
      el('p', { class: 'byleaf-on' },
        on ? el('a', { class: 'btn', href: on.getAttribute('href'), text: 'Next: ' + (on.querySelector('.pager-name')?.textContent || 'the next chapter') }) : null,
        once)] };
  };

  // Where to open: the verse the address names, else the verse being read on the page, else the place
  // noted on this device for this chapter, else the first verse.
  const start = () => {
    const named = location.hash.length > 1 ? verses.findIndex((v) => v.id === location.hash.slice(1)) : -1;
    if (named >= 0) return named;
    const here = reader.querySelector('.tick.is-here');
    const reading = here && scrollY > reader.offsetTop ? verses.findIndex((v) => v.id === here.getAttribute('href').slice(1)) : -1;
    if (reading >= 0) return reading;
    try {
      const place = JSON.parse(localStorage.getItem('reader-place') || 'null');
      if (place && place.u === reader.dataset.path) return Math.max(0, verses.findIndex((v) => v.id === place.a));
    } catch (e) { /* storage is off or holds something else: the first verse */ }
    return 0;
  };

  // The place is noted on this device, as the chapter page notes it, so "Continue reading" comes back here.
  const shown = (i) => {
    try {
      localStorage.setItem('reader-place', JSON.stringify({ u: reader.dataset.path, a: verses[i].id, name: reader.dataset.name, ref: ref(verses[i]) }));
    } catch (e) { /* storage is off: nothing is noted */ }
  };

  // Closing lands on the verse that was being read, with its address, so the place can be shared.
  const land = (at, opened, opener) => {
    if (at === opened) { opener?.focus(); return; }
    const verse = verses[Math.min(at, verses.length - 1)];
    history.replaceState(null, '', '#' + verse.id);
    // After the browser has put back the scroll place of the step it returned to.
    requestAnimationFrame(() => { verse.scrollIntoView({ behavior: 'instant' }); verse.querySelector('.rv-num a')?.focus({ preventScroll: true }); });
  };

  const chapter = pothi({
    name: reader.dataset.name || document.title, pig: reader.dataset.pig, show: () => reader.dataset.show,
    count: () => verses.length, leaf, end, ref: (i) => `Verse ${ref(verses[i])}`, start, shown, land,
    labels: { close: 'Close and go back to the chapter', prev: 'The verse before', next: 'The next verse', place: 'Place in the chapter', end: 'The end of the chapter' },
  });

  for (const row of rows) {
    row.hidden = false;
    row.querySelector('[data-byleaf]')?.addEventListener('click', (e) => chapter.open(e.currentTarget));
  }
}
