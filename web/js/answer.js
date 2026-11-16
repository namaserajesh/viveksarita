// Writes an answer onto the home page. A person who asks wants an answer about their own situation, so
// each part opens with what the lines advise in plain words, and the verse it comes from follows as the
// source. Where a situation has no written counsel yet, the verse stands alone with why it fits. A crisis
// phrase gets the helplines; no match gets a way to ask again.

import { el, link } from './dom.js';

function sanskrit(text) {
  const p = el('p', { class: 'sa', lang: 'sa' });
  for (const line of text.split('\n')) {
    const span = el('span', { class: 'sa-line' });
    // The space before a danda goes with it, so a danda never starts a line by itself.
    for (const part of line.split(/( ?(?:॥|।))/)) {
      if (/^ ?(?:॥|।)$/.test(part)) span.append(el('span', { class: 'danda', text: part })); else if (part) span.append(part);
    }
    p.append(span);
  }
  return p;
}

function leaf(ctx, x) {
  const v = x.v, d = ctx.d;
  let why = null;
  if (x.from && x.kind === 'idea') why = el('p', { class: 'leaf-why' }, 'It is about ', link(ctx.d, x.from.u, x.from.l.toLowerCase()), '.');
  else if (x.from) why = el('p', { class: 'leaf-why' }, 'It answers “' + x.from.d + '” in ', link(ctx.d, d.th[x.from.th].u, d.th[x.from.th].l), '.');
  const record = el('p', { class: 'leaf-record' }, link(ctx.d, d.about.checked, d.status[v.t]));
  if (v.g) record.append(el('span', { class: 'sep', 'aria-hidden': 'true', text: ' · ' }), link(ctx.d, d.about.share, 'Good to share'));
  const quote = v.r + ': "' + v.s.split('\n').join(' ') + '" (' + v.e + ')';
  return el('article', { class: 'leaf' },
    el('p', { class: 'leaf-ref' }, el('span', { class: 'pig', 'data-pig': d.pig[v.p], 'aria-hidden': 'true' }), link(ctx.d, v.u, v.r)),
    sanskrit(v.s), el('p', { class: 'leaf-en', text: v.e }), why, record,
    el('div', { class: 'leaf-actions' }, link(ctx.d, v.u, 'Read it in its chapter', 'btn btn-quiet'),
      el('button', { class: 'btn btn-quiet copy-quote', type: 'button', 'data-quote': quote, text: 'Copy as a quote' }),
      el('button', { class: 'btn btn-quiet keep-line', type: 'button', 'data-u': v.u, 'aria-pressed': 'false', text: 'Keep' }),
      el('span', { class: 'copy-status' })));
}

// Plain advice first: which situation this reads as, what its lines advise, then the line itself as the
// source, with its meaning ahead of its Sanskrit.
function source(ctx, x, first) {
  const v = x.v, d = ctx.d;
  const record = el('p', { class: 'leaf-record' }, link(d, d.about.checked, d.status[v.t]));
  if (v.g) record.append(el('span', { class: 'sep', 'aria-hidden': 'true', text: ' · ' }), link(d, d.about.share, 'Good to share'));
  const quote = v.r + ': "' + v.s.split('\n').join(' ') + '" (' + v.e + ')';
  return el('div', { class: 'advice-source' },
    el('p', { class: 'advice-from' }, first ? 'This comes from ' : 'And from ', el('span', { class: 'pig', 'data-pig': d.pig[v.p], 'aria-hidden': 'true' }), link(d, v.u, v.r), ':'),
    el('p', { class: 'advice-en', text: '“' + v.e + '”' }),
    sanskrit(v.s), record,
    el('div', { class: 'leaf-actions' }, link(d, v.u, 'Read it in its chapter', 'btn btn-text'),
      el('button', { class: 'btn btn-text copy-quote', type: 'button', 'data-quote': quote, text: 'Copy as a quote' }),
      el('button', { class: 'btn btn-text keep-line', type: 'button', 'data-u': v.u, 'aria-pressed': 'false', text: 'Keep' }),
      el('span', { class: 'copy-status' })));
}
// `xs` are the lines the engine chose from one situation or topic: the counsel is said once (`c` is its
// two parts: the reading of the situation, then the step to take), and each
// line is a source for it. The first part of an answer is the answer: its verses stand open under it.
// A further part is a second reading of the question, set smaller, with its verses folded away.
function advice(ctx, xs, first) {
  const d = ctx.d, s = xs[0].from, name = s.d || s.l;
  const sources = xs.map((x, i) => source(ctx, x, i === 0));
  return el('article', { class: first ? 'advice' : 'advice advice-also' },
    el('h3', { class: 'advice-about' }, first ? 'This reads as: ' : 'It may also be: ', link(d, s.u, name)),
    el('div', { class: 'counsel' }, el('p', { class: 'counsel-lead', text: s.c[0] }),
      el('p', { class: 'counsel-step' }, el('span', { class: 'counsel-step-label', text: 'A step to take' }), ' ', s.c[1])),
    ...(first ? sources : [el('details', { class: 'advice-fold' }, el('summary', { text: xs.length > 1 ? 'The verses this comes from' : 'The verse this comes from' }), ...sources)]));
}

const COUNT = ['', 'One line', 'Two lines', 'Three lines'];

// `ctx` is { d }, the Ask data; `result` is what the engine returned. Returns the heading's text.
export function writeAnswer(ctx, body, question, result) {
  const said = question.length > 90 ? question.slice(0, 87).trimEnd() + '…' : question;
  if (result.crisis) {
    body.replaceChildren(el('div', { class: 'answer-crisis' },
      el('p', { text: 'You do not have to carry this alone, and a verse is not what is needed first. Please talk to someone now.' }),
      el('p', {}, 'Call your local emergency number, or find a free helpline in your country at ',
        el('a', { href: 'https://findahelpline.com/', rel: 'noopener', text: 'findahelpline.com' }), '.'),
      el('p', {}, 'In India, ', el('a', { href: 'tel:14416', text: 'Tele-MANAS 14416' }), ' is free and open 24 hours, and ',
        el('a', { href: 'tel:112', text: '112' }), ' is the emergency number.')));
    return 'Please talk to someone now';
  }
  const lines = result.lines.slice(0, 3);
  // When a misspelled word was read as a known one, say so: the reader can see why this answer came.
  const read = result.read && result.read.length
    ? el('p', { class: 'answer-read', text: 'Read ' + result.read.map(([from, as]) => '“' + from + '” as “' + as + '”').join(' and ') + '.' }) : null;
  if (!lines.length) {
    body.replaceChildren(
      el('p', { class: 'answer-none', text: 'Try saying it another way, name the feeling, or choose a starting point or an area of life above. The Gita’s own advice on finding an answer is to keep asking:' }),
      el('ol', { class: 'answer-lines' }, el('li', {}, leaf(ctx, { v: ctx.d.v[ctx.d.none] }))),
      el('p', { class: 'answer-again' }, el('button', { class: 'btn btn-quiet ask-again', type: 'button', text: 'Ask another question' })));
    return 'Nothing in the library matches those words yet';
  }
  const advised = (x) => x.from && x.from.c;
  // Lines from one situation or topic that has counsel are gathered under it, in the engine's order.
  const parts = [];
  for (const x of lines) {
    const mine = advised(x) && parts.find((p) => p.advised && p.xs[0].from.i === x.from.i);
    if (mine) mine.xs.push(x); else parts.push({ advised: Boolean(advised(x)), xs: [x] });
  }
  const lead = parts.findIndex((p) => p.advised);   // the first part with counsel is the answer; plain verses never lead when counsel exists
  if (lead > 0) parts.unshift(...parts.splice(lead, 1));
  const list = el('ol', { class: 'answer-lines' }, ...parts.map((p, i) => el('li', {}, p.advised ? advice(ctx, p.xs, i === 0) : leaf(ctx, p.xs[0]))));
  const more = [];
  const seen = new Set();
  const push = (path, text) => { if (!seen.has(path)) { seen.add(path); more.push(el('li', {}, link(ctx.d, path, text))); } };
  for (const s of result.situations) push(s.u, s.d);
  for (const t of result.themes.slice(0, 2)) push(t.u, t.l);
  for (const k of result.ideas.slice(0, 3)) push(k.u, k.l);
  // replaceChildren writes a null as the word "null", so the parts that are absent are left out.
  body.replaceChildren(...[read, list,
    more.length ? el('div', { class: 'answer-more' }, el('h3', { text: 'Not quite it? Try these' }), el('ul', {}, ...more)) : null,
    el('p', { class: 'answer-again' }, el('button', { class: 'btn btn-quiet ask-again', type: 'button', text: 'Ask another question' }))].filter(Boolean));
  return lines.some(advised) ? 'For “' + said + '”' : COUNT[lines.length] + ' for “' + said + '”';
}
