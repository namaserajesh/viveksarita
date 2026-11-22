// The parts of the home page's AI answers that draw or listen: the streamed reply, the "Answer on this device" switch
// and the one-time choice. Each takes the elements it works on, so the tests can hand in stand-ins; home.js wires them
// to the page. The one-shot ask marker is in intent.js, since every page's site.js sets it.

import { parseGuide } from './guide.js';
import { writeGuide } from './answer.js';
import { el } from './dom.js';

// ------------------------------------------------------------------ the streamed reply
// Returns draw(A, question, lines, opts, first, whole), which draws the guide's reply so far and returns true when
// something is drawn. `first`: this question's reply has not drawn yet, so `present` opens the answer (and moves focus
// to its heading). `whole`: the reply has ended; only then are its follow-ups offered, since a follow-up carries the
// signed answer the end brings. The body is drawn again at every line, so a control that had focus gets it back.
//   body, title     the answer's body and heading
//   store           choiceStore(): whether this device was already told an AI guide writes the answers
//   present(draw, { live, moveFocus })   opens the answer, as home.js does for every kind of answer
//   privacy(text)   a link to the privacy text on AI answers
//   leaves()        tells the site script new verses are on the page
//   active()        the element with focus
export function guideDrawer({ body, title, store, present, privacy, leaves, active }) {
  let full = false;   // this reply is the first AI answer on this device: it says in a line what wrote it
  const quiet = (cls, ...kids) => el('p', { class: cls }, ...kids);
  const alike = (n, m) => n.className === m.className && n.textContent === m.textContent;
  const controls = () => [...body.querySelectorAll('a, button, summary')];
  function draw(A, question, lines, opts, first, whole) {
    const g = parseGuide(lines.join('\n'));
    if (!whole) g.next = [];
    const had = first ? null : active();
    const mark = had && body.contains(had) ? { el: had, at: controls().filter((n) => alike(n, had)).indexOf(had) } : null;
    const heading = writeGuide({ d: A.d }, body, question, g);
    if (!heading) return false;   // nothing to show yet (only the KIND line, or a lead still to come): the body is untouched
    if (first) full = g.kind === 'answer' && !store.told();
    // The one disclosure: the full line names the library's checked lines, so it goes only on an answer that quotes
    // them; a reply before that which is not an answer gets a plainer line. Once the device has been told, later replies
    // carry no line about what wrote them (the standing rule: no "written by AI" line under answers; the one required
    // disclosure stays).
    if (full && g.kind === 'answer') body.prepend(quiet('answer-ai', 'Written for you by an AI guide, from the library’s checked lines. ', privacy('How AI answers work')));
    else if (!store.told()) body.prepend(quiet('answer-ai', 'Written by an AI guide. ', privacy('How AI answers work')));
    if (first) { present(() => heading, { live: true, moveFocus: opts.moveFocus }); return true; }   // focus is on the new heading
    title.textContent = heading;
    leaves();   // the site script marks the lines already kept, before focus goes back
    if (mark) {
      const back = controls().filter((n) => alike(n, mark.el))[mark.at];   // the same control, by its place among its like
      if (back) back.focus({ preventScroll: true });
    }
    return true;
  }
  // The reply has ended and is drawn whole: the device has now been told, if this answer told it.
  draw.told = () => { if (full) store.tell(); };
  return draw;
}

// ------------------------------------------------------------------ the switch
// The tick box under the box shows once a choice exists, ticked when answers are worked out here; the line above it says
// where a question goes. It follows a change made in another tab. Returns sync(), for home.js to call after a choice.
export function modeSwitch({ store, line, box, text, privateLine, words, win }) {
  function sync() {
    const choice = store.choice();
    line.hidden = !choice;
    box.checked = choice !== 'ai';
    text.textContent = choice === 'ai' ? words.ai : words.device;
    privateLine.classList.toggle('is-ai', choice === 'ai');
  }
  box.addEventListener('change', () => { store.choose(box.checked ? 'device' : 'ai'); sync(); });
  win.addEventListener('storage', () => sync());   // another tab changed the choice
  sync();
  return sync;
}

// ------------------------------------------------------------------ the one-time choice
// The question asked before a choice waits here; a press on either button stores the choice and asks it the way chosen.
// The press is the ask, so a question that came with the address is sent too when the choice is AI.
export function choiceFlow({ store, sync, ask }) {
  let pending = null;
  return {
    wait(question, opts) { pending = { question, opts }; },
    waiting: () => (pending ? pending.question : null),
    drop() { pending = null; },
    press(value) {
      if (!pending || (value !== 'ai' && value !== 'device')) return false;
      store.choose(value);
      sync();
      const { question, opts } = pending;
      pending = null;
      ask(question, { ...opts, fromAddress: false });
      return true;
    },
  };
}
