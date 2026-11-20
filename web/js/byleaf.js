// Leaf by leaf: a chapter read one verse at a time, the way a manuscript is read, one leaf and then the
// next. The whole screen is a cover: the text's pigment along the top, the thread at the left with a knot
// at the verse's number, the Sanskrit large, our meaning under it. The arrow keys, a swipe, the two
// buttons or the thread along the foot turn the leaves; the last leaf closes the chapter and offers the
// next one. Every word shown is taken from the chapter page itself: nothing is fetched, nothing is changed.

import { el } from './dom.js';

const reader = document.querySelector('.reader');
const verses = reader ? [...reader.querySelectorAll('.rv')] : [];
const rows = [...document.querySelectorAll('[data-byleaf-row]')];

const ARROW = (d) => `<svg viewBox="0 0 24 24" width="24" height="24" aria-hidden="true"><path d="${d}" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"/></svg>`;
const still = () => matchMedia('(prefers-reduced-motion: reduce)').matches;

if (verses.length && rows.length) {
  const last = verses.length;   // one place past the last verse: the leaf that closes the chapter
  let at = 0, opened = 0, opener = null, stepped = false;   // `stepped`: the open reader holds a step in the browser's history

  const where = el('p', { class: 'byleaf-where', id: 'byleaf-title', text: reader.dataset.name || document.title });
  const count = el('p', { class: 'byleaf-count' });
  const close = el('button', { class: 'icon-btn byleaf-close', type: 'button', 'aria-label': 'Close and go back to the chapter' });
  close.innerHTML = ARROW('M6 6l12 12M18 6L6 18');
  const stage = el('div', { class: 'byleaf-stage', 'aria-live': 'polite' });
  const prev = el('button', { class: 'byleaf-turn byleaf-prev', type: 'button', 'aria-label': 'The verse before' });
  prev.innerHTML = ARROW('M14.5 5l-7 7 7 7');
  const next = el('button', { class: 'byleaf-turn byleaf-next', type: 'button', 'aria-label': 'The next verse', autofocus: true });
  next.innerHTML = ARROW('M9.5 5l7 7-7 7');
  const thread = el('input', { class: 'byleaf-thread', type: 'range', min: '0', max: String(last), step: '1', value: '0', 'aria-label': 'Place in the chapter' });
  const hint = el('p', { class: 'byleaf-hint', text: 'Arrow keys or a swipe turn the leaf' });
  const dialog = el('dialog', { class: 'byleaf surface-cover', 'aria-labelledby': 'byleaf-title', 'data-pig': reader.dataset.pig || false },
    el('div', { class: 'byleaf-in' },
      el('header', { class: 'byleaf-top' }, where, count, close),
      stage,
      el('footer', { class: 'byleaf-foot' }, prev, el('div', { class: 'byleaf-rail' }, thread, hint), next)));
  document.body.append(dialog);

  const ref = (v) => v.querySelector('.rv-num a')?.textContent || '';

  // One verse as a leaf, built from its block on the page.
  function leafOf(v) {
    const leaf = el('article', { class: 'byleaf-leaf' + (v.classList.contains('rv-care') ? ' byleaf-care' : '') });
    const heading = v.previousElementSibling;
    if (heading?.classList.contains('rv-section')) leaf.append(el('p', { class: 'byleaf-section', text: heading.textContent }));
    leaf.append(el('p', { class: 'byleaf-ref', text: ref(v) }));
    for (const part of v.querySelectorAll('.rv-sa > *')) leaf.append(part.cloneNode(true));
    for (const part of v.querySelectorAll('.rv-en > *')) {
      if (part.matches('.rv-ties, .rv-check')) continue;   // the ties and the check stay on the chapter page, one step away
      const copy = part.cloneNode(true);
      if (part.matches('.rv-meaning')) copy.className = 'byleaf-en';
      leaf.append(copy);
    }
    return leaf;
  }

  // The leaf after the last verse: the chapter's own closing words, and the way on.
  function endLeaf() {
    const iti = reader.querySelector('.colophon-iti'), words = reader.querySelector('.colophon-words');
    const on = reader.querySelector('.pager-next');
    const again = el('button', { class: 'btn btn-quiet', type: 'button', text: 'Read it again' });
    again.addEventListener('click', () => show(0, -1));
    return el('article', { class: 'byleaf-leaf byleaf-end' },
      iti ? el('p', { class: 'byleaf-iti', lang: 'sa', text: iti.textContent }) : null,
      el('p', { class: 'byleaf-en', text: words ? words.textContent : 'Here the chapter ends.' }),
      el('p', { class: 'byleaf-on' },
        on ? el('a', { class: 'btn', href: on.getAttribute('href'), text: 'Next: ' + (on.querySelector('.pager-name')?.textContent || 'the next chapter') }) : null,
        again));
  }

  function show(i, direction) {
    at = Math.max(0, Math.min(last, i));
    const leaf = at === last ? endLeaf() : leafOf(verses[at]);
    stage.replaceChildren(leaf);
    stage.scrollTop = 0;
    // A long verse steps its type down until the leaf fits the screen; past the last step the leaf scrolls.
    for (const scale of [1, 0.86, 0.74, 0.64]) {
      leaf.style.setProperty('--leaf-scale', scale);
      if (stage.scrollHeight <= stage.clientHeight + 1) break;
    }
    count.textContent = at === last ? 'The end' : `${at + 1} of ${last}`;
    thread.value = String(at);
    thread.setAttribute('aria-valuetext', at === last ? 'The end of the chapter' : `Verse ${ref(verses[at])}`);
    thread.style.setProperty('--at', last ? at / last : 0);
    prev.disabled = at === 0;
    next.disabled = at === last;
    if (direction && !still()) {
      leaf.animate([{ opacity: 0, transform: `translateX(${direction * 28}px)` }, { opacity: 1, transform: 'none' }],
        { duration: 180, easing: 'cubic-bezier(0.2, 0.7, 0.2, 1)' });
    }
    document.dispatchEvent(new Event('leaves'));   // the site script marks a saved line and adds the picture button
    if (at < last) {
      // The place is noted on this device, as the chapter page notes it, so "Continue reading" comes back here.
      try {
        localStorage.setItem('reader-place', JSON.stringify({ u: reader.dataset.path, a: verses[at].id, name: reader.dataset.name, ref: ref(verses[at]) }));
      } catch (e) { /* storage is off: nothing is noted */ }
    }
  }
  const turn = (step) => { if (at + step >= 0 && at + step <= last) show(at + step, step); };

  prev.addEventListener('click', () => turn(-1));
  next.addEventListener('click', () => turn(1));
  close.addEventListener('click', () => dialog.close());
  thread.addEventListener('input', () => { const to = Number(thread.value); show(to, Math.sign(to - at)); });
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

  // Where to open: the verse the address names, else the verse being read on the page, else the place
  // noted on this device for this chapter, else the first verse.
  function start() {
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
  }

  function open(button) {
    opener = button;
    dialog.dataset.show = reader.dataset.show || 'both';
    dialog.showModal();          // shown first, so the leaf can be measured against the screen
    // The open reader is one step in the history, so Back closes it and stays on the chapter.
    history.pushState({ byleaf: true }, '');
    stepped = true;
    opened = start();
    show(opened, 0);
  }
  // Closing lands on the verse that was being read, with its address, so the place can be shared.
  function land() {
    stage.replaceChildren();
    document.dispatchEvent(new Event('leaves'));
    if (at === opened) { opener?.focus(); return; }
    const verse = verses[Math.min(at, last - 1)];
    history.replaceState(null, '', '#' + verse.id);
    // After the browser has put back the scroll place of the step it returned to.
    requestAnimationFrame(() => { verse.scrollIntoView(); verse.querySelector('.rv-num a')?.focus({ preventScroll: true }); });
  }
  dialog.addEventListener('close', () => {
    // Closed by its button or Escape: the reader's own step is taken back first, then the page lands.
    if (stepped) { stepped = false; addEventListener('popstate', land, { once: true }); history.back(); } else land();
  });
  // Back while the reader is open closes it.
  addEventListener('popstate', () => { if (stepped && dialog.open) { stepped = false; dialog.close(); } });

  for (const row of rows) {
    row.hidden = false;
    row.querySelector('[data-byleaf]')?.addEventListener('click', (e) => open(e.currentTarget));
  }
}
