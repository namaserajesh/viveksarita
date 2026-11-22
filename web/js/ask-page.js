// The parts of the home page's AI answers that draw or listen: the streamed reply and the line under the question box.
// Each takes the elements it works on, so the tests can hand in stand-ins; home.js wires them to the page. The one-shot ask marker is in intent.js, since every page's site.js sets it.

import { parseGuide } from './guide.js';
import { writeGuide } from './answer.js';

// ------------------------------------------------------------------ the streamed reply
// Returns draw(A, question, lines, opts, first, whole), which draws the guide's reply so far and returns true when
// something is drawn. `first`: this question's reply has not drawn yet, so `present` opens the answer (and moves focus
// to its heading). `whole`: the reply has ended; only then are its follow-ups offered, since a follow-up carries the
// signed answer the end brings. The body is drawn again at every line, so a control that had focus gets it back.
//   body, title     the answer's body and heading
//   present(draw, { live, moveFocus })   opens the answer, as home.js does for every kind of answer
//   leaves()        tells the site script new verses are on the page
//   active()        the element with focus
export function guideDrawer({ body, title, present, leaves, active }) {
  const alike = (n, m) => n.className === m.className && n.textContent === m.textContent;
  const controls = () => [...body.querySelectorAll('a, button, summary')];
  // No line above or under an answer says what wrote it (decided 2026-11-22: such details go on the Disclaimer
  // page, not where an answer shows). The interface says it once, in the last line of the site footer (layout.py).
  function draw(A, question, lines, opts, first, whole) {
    const g = parseGuide(lines.join('\n'));
    if (!whole) g.next = [];
    const had = first ? null : active();
    const mark = had && body.contains(had) ? { el: had, at: controls().filter((n) => alike(n, had)).indexOf(had) } : null;
    const heading = writeGuide({ d: A.d }, body, question, g);
    if (!heading) return false;   // nothing to show yet (only the KIND line, or a lead still to come): the body is untouched
    if (first) { present(() => heading, { live: true, moveFocus: opts.moveFocus }); return true; }   // focus is on the new heading
    title.textContent = heading;
    leaves();   // the site script marks the lines already kept, before focus goes back
    if (mark) {
      const back = controls().filter((n) => alike(n, mark.el))[mark.at];   // the same control, by its place among its like
      if (back) back.focus({ preventScroll: true });
    }
    return true;
  }
  return draw;
}

// ------------------------------------------------------------------ under the box
// One tick box, "Answer on this device", shown only where the answer service is behind the page (decided 2026-11-22:
// nothing else beside the question box). Ticked keeps every answer on this device; the "Private" line shows only then,
// or where no service answers. The disclosure that answers come from an AI guide is a fixed line in the site footer.
// Follows the setting changed in another tab or on the Disclaimer page. Returns sync(here), for home.js to call when
// the probe answers or the service fails for the visit.
export function answerMode({ store, line, box, privateLine, win }) {
  let here = false;
  function sync(h = here) {
    here = h;
    const device = store.choice() === 'device';
    line.hidden = !here;
    box.checked = device;
    privateLine.hidden = here && !device;
  }
  box.addEventListener('change', () => { store.choose(box.checked ? 'device' : 'ai'); sync(); });
  win.addEventListener('storage', () => sync());   // the setting changed in another tab
  win.addEventListener('pageshow', () => sync());  // back from the Disclaimer page in this tab, restored from the cache
  sync();
  return sync;
}
