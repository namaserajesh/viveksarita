// Scroll reveal C on the home page (chosen on 2026-12-13 from three shown in a demo, "C looks better"; the demo
// is the artifact named in docs/DESIGN.md, Motion). Each band below the hero arrives as the reader reaches it: its red
// thread is drawn down its side, its title rises from behind its rule and the rule is drawn, then the band's blocks come
// up one after another (a cover opens from a fan, a verse's lines are laid like ink).
// It plays on the first view of the page in a visit only (boot.js marks it html.first), never for a reader who asked
// for less motion, and only for bands that start below the screen, so nothing on screen at load ever hides. The hidden
// starting states exist only under html.rv, which this script sets, so a page without it, or a browser without
// IntersectionObserver, shows every band at rest (web/css/motion.css, "Scroll reveal").

const root = document.documentElement;
const STEP = 0.18;          // seconds between the blocks of one arrival (the demo's A)
const SETTLE = 4500;        // ms after its start by which a block has settled (a four-line verse's last line laid, plus slack)

// The blocks of a band, in reading order: its note, then each thing after its head; a grid or list gives its children,
// and a stack of covers inside the shelf gives its covers.
function blocks(band) {
  const out = [];
  const note = band.querySelector('.band-head .band-note');
  if (note) out.push(note);
  const head = band.querySelector('.band-head');
  for (let el = head && head.nextElementSibling; el; el = el.nextElementSibling) {
    const kids = [...el.children];
    if (kids.length > 1 && getComputedStyle(el).display.match(/grid|flex/) || el.matches('ul, ol')) {
      for (const k of kids) out.push(...(k.classList.contains('book-stack') ? k.children : [k]));
    } else out.push(el);
  }
  return out;
}

function start() {
  // A band that starts below the screen draws its thread and raises its title; in every band, each block still below
  // the screen comes up when reached (the shelf just under the hero keeps its fan though its head is already in view).
  const below = (el) => el.getBoundingClientRect().top > innerHeight;
  const watch = [];
  for (const band of document.querySelectorAll('main .home-band')) {
    if (below(band)) { band.classList.add('rv-band'); watch.push(band); }
    for (const b of blocks(band)) if (below(b)) { b.classList.add('rv-item'); watch.push(b); }
  }
  if (!watch.length) return;
  root.classList.add('rv');
  const io = new IntersectionObserver((entries) => {
    // Everything that arrives in one call comes up in reading order, STEP apart; a cover's fan counts its place in it.
    const now = entries.filter((e) => e.isIntersecting).map((e) => e.target)
      .sort((a, b) => (a.compareDocumentPosition(b) & Node.DOCUMENT_POSITION_FOLLOWING ? -1 : 1));
    let i = 0, fan = 0;
    for (const el of now) {
      io.unobserve(el);
      if (el.classList.contains('rv-band')) {
        el.classList.add('rv-in');
        setTimeout(() => el.classList.add('rv-done'), SETTLE);
        continue;
      }
      el.style.setProperty('--rv-d', `${(i++ * STEP).toFixed(2)}s`);
      if (el.classList.contains('book')) el.style.setProperty('--rv-i', String(Math.min(fan++, 4)));
      el.classList.add('rv-in');
      // Once settled, the block drops the reveal's classes so its own transitions (a cover's lift) answer at their speed.
      setTimeout(() => { el.classList.remove('rv-item', 'rv-in'); el.style.removeProperty('--rv-d'); el.style.removeProperty('--rv-i'); },
        SETTLE + (i - 1) * STEP * 1000);
    }
  }, { rootMargin: '0px 0px -12% 0px', threshold: 0.12 });
  for (const el of watch) io.observe(el);
}

if (root.classList.contains('first') && 'IntersectionObserver' in window && matchMedia('(prefers-reduced-motion: no-preference)').matches) start();
