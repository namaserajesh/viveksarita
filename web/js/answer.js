// Writes an answer onto the home page. A person who asks wants an answer about their own situation, so
// each part opens with what the lines advise in plain words, and the verse it comes from follows as the
// source. Where a situation has no written counsel yet, the verse stands alone with why it fits. A crisis or
// abuse question gets the same answer, the helplines at the end of it; no match gets a way to ask again.

import { el, link } from './dom.js';

// `lang` is the verse's language tag: Sanskrit unless the data says otherwise (a Marathi text carries 'mr').
function sanskrit(text, lang) {
  const p = el('p', { class: 'sa', lang: lang || 'sa' });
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

// The names and Sanskrit words a meaning keeps (Partha, dharma), in a few plain words under it.
function gloss(d, v) {
  if (!v.n) return null;
  const p = el('p', { class: 'gloss' });
  v.n.forEach((i, k) => p.append(k ? '; ' : '', el('b', { text: d.gl[i][0] }), ': ' + d.gl[i][1]));
  return p;
}

function leaf(ctx, x) {
  const v = x.v, d = ctx.d;
  let why = null;
  if (x.from && x.kind === 'idea') why = el('p', { class: 'leaf-why' }, 'It is about ', link(ctx.d, x.from.u, x.from.l.toLowerCase()), '.');
  else if (x.from) why = el('p', { class: 'leaf-why' }, 'It answers “' + x.from.d + '” in ', link(ctx.d, d.th[x.from.th].u, d.th[x.from.th].l), '.');
  const record = el('p', { class: 'leaf-record' }, link(ctx.d, d.about.checked, d.status[v.t]));
  if (v.g) record.append(el('span', { class: 'sep', 'aria-hidden': 'true', text: ' · ' }), link(ctx.d, d.about.share, 'Fine to forward'));
  const quote = v.r + ': "' + v.s.split('\n').join(' ') + '" (' + v.e + ')';
  return el('article', { class: 'leaf' },
    el('p', { class: 'leaf-ref' }, el('span', { class: 'pig', 'data-pig': d.pig[v.p], 'aria-hidden': 'true' }), link(ctx.d, v.u, v.r)),
    sanskrit(v.s, v.l), el('p', { class: 'leaf-en', text: v.e }), gloss(d, v), why, record,
    el('div', { class: 'leaf-actions' }, link(ctx.d, v.u, 'Read it in its chapter', 'btn btn-quiet'),
      el('button', { class: 'btn btn-quiet copy-quote', type: 'button', 'data-quote': quote, 'data-forward': Boolean(v.g), text: 'Copy as a quote' }),
      el('button', { class: 'btn btn-quiet keep-line', type: 'button', 'data-u': v.u, 'aria-pressed': 'false', text: 'Save' }),
      el('span', { class: 'copy-status' })));
}

// Plain advice first: which situation this reads as, what its lines advise, then the line itself as the
// source, with its meaning ahead of its Sanskrit.
function source(ctx, x, first) {
  const v = x.v, d = ctx.d;
  const record = el('p', { class: 'leaf-record' }, link(d, d.about.checked, d.status[v.t]));
  if (v.g) record.append(el('span', { class: 'sep', 'aria-hidden': 'true', text: ' · ' }), link(d, d.about.share, 'Fine to forward'));
  const quote = v.r + ': "' + v.s.split('\n').join(' ') + '" (' + v.e + ')';
  return el('div', { class: 'advice-source' },
    el('p', { class: 'advice-from' }, first ? 'This comes from ' : 'And from ', el('span', { class: 'pig', 'data-pig': d.pig[v.p], 'aria-hidden': 'true' }), link(d, v.u, v.r), ':'),
    el('p', { class: 'advice-en', text: '“' + v.e + '”' }), gloss(d, v),
    sanskrit(v.s, v.l), record,
    el('div', { class: 'leaf-actions' }, link(d, v.u, 'Read it in its chapter', 'btn btn-text'),
      el('button', { class: 'btn btn-text copy-quote', type: 'button', 'data-quote': quote, 'data-forward': Boolean(v.g), text: 'Copy as a quote' }),
      el('button', { class: 'btn btn-text keep-line', type: 'button', 'data-u': v.u, 'aria-pressed': 'false', text: 'Save' }),
      el('span', { class: 'copy-status' })));
}
// A line quoted inside the answer: who says it, its meaning in plain words, the Sanskrit under it in a
// quieter size, and what can be done with it. The reference is the link to its chapter.
// `plain` leaves the lead-in to the sentence before it: the caption is the reference alone.
const SAYS = [' puts it this way:', ' adds:', ':'];
function quote(ctx, v, i, plain) {
  const d = ctx.d;
  const copy = v.r + ': "' + v.s.split('\n').join(' ') + '" (' + v.e + ')';
  return el('figure', { class: 'quote' },
    el('figcaption', { class: 'quote-by' }, i > 1 && !plain ? 'And ' : '', el('span', { class: 'pig', 'data-pig': d.pig[v.p], 'aria-hidden': 'true' }), link(d, v.u, v.r), plain ? '' : SAYS[Math.min(i, 2)]),
    el('blockquote', { class: 'quote-en', text: '“' + v.e + '”' }), gloss(d, v), sanskrit(v.s, v.l),
    el('div', { class: 'leaf-actions' },
      el('button', { class: 'btn btn-text copy-quote', type: 'button', 'data-quote': copy, 'data-forward': Boolean(v.g), text: 'Copy as a quote' }),
      el('button', { class: 'btn btn-text keep-line', type: 'button', 'data-u': v.u, 'aria-pressed': 'false', text: 'Save' }),
      link(d, d.about.checked, d.status[v.t], 'quote-record'), el('span', { class: 'copy-status' })));
}

// A saying from another tradition (a proverb, a Stoic, a saint), quoted beside the lines.
function saying(d, y) {
  const words = el('blockquote', { class: y.g ? 'quote-en quote-own' : 'quote-en', text: '“' + y.q + '”' });
  if (y.g) words.lang = y.g;
  return el('figure', { class: 'quote quote-saying' },
    el('figcaption', { class: 'quote-by' }, link(d, y.u, y.w), y.s ? ', from another tradition:' : ':'),
    words, y.m ? el('p', { class: 'quote-means', text: y.m + '.' }) : null);   // an English proverb needs no meaning under it
}

// Up to three lines for the answer to quote: the ones the engine chose, then the situation's other lines,
// a different text first, so the answer hears more than one voice.
function quotesFor(d, xs) {
  const s = xs[0].from, picked = xs.map((x) => x.v), texts = new Set(picked.map((v) => v.p));
  const pool = [...(s.b || []), ...(s.o || [])].map((i) => d.v[i]).filter((v) => !picked.includes(v));
  for (const v of pool) if (picked.length < 3 && !texts.has(v.p)) { picked.push(v); texts.add(v.p); }
  for (const v of pool) if (picked.length < 3 && !picked.includes(v)) picked.push(v);
  return picked;
}

// The close of an answer, the same words and markup as components.step: an item with next steps (`n`) gets
// its course of three under one heading, as an ordered list; one without keeps its one step to take.
const WHEN = ['Today', 'This week', 'If it keeps coming back'];
function course(s) {
  return el('div', { class: 'answer-step answer-course' }, el('h4', { class: 'course-title', text: 'What to do next' }),
    el('ol', { class: 'course', role: 'list' }, ...[s.c[1], ...s.n].map((text, i) =>
      el('li', {}, el('span', { class: 'course-when', text: WHEN[i] }), ' ', el('span', { class: 'course-do', text })))));
}

// `xs` are the lines the engine chose from one situation or topic. The first part of an answer is the
// answer, and it reads as one piece: the advice, the first line quoted, the longer answer where one is
// written, the other lines, a saying from another tradition, what to do next as its close, and one quiet
// line to the item's own page. A further part is a second reading of the question, set smaller, with its
// verses folded away; it keeps its one step, so the person is given one course, by the answer they read.
function advice(ctx, xs, first) {
  const d = ctx.d, s = xs[0].from, name = s.d || s.l;
  const step = (cls) => el('div', { class: cls }, el('p', { class: 'counsel-step' }, el('span', { class: 'counsel-step-label', text: 'A step to take' }), ' ', s.c[1]));
  if (!first) {
    const sources = xs.map((x, i) => source(ctx, x, i === 0));
    return el('article', { class: 'advice advice-also' },
      el('h3', { class: 'advice-about' }, 'It may also be: ', link(d, s.u, name)),
      el('div', { class: 'counsel' }, el('p', { class: 'counsel-lead', text: s.c[0] }), step('counsel-close').firstChild),
      el('details', { class: 'advice-fold' }, el('summary', { text: xs.length > 1 ? 'The verses this comes from' : 'The verse this comes from' }), ...sources));
  }
  const quotes = quotesFor(d, xs).map((v, i) => quote(ctx, v, i));
  const longer = s.x ? el('div', { class: 'answer-longer' }, el('h4', { class: 'longer-title', text: 'The longer answer' }),
    ...s.x.map((p) => el('p', { class: 'answer-explain', text: p }))) : null;
  return el('article', { class: 'advice' }, ...[
    el('h3', { class: 'advice-about' }, 'It sounds like: ', link(d, s.u, name)),
    el('p', { class: 'answer-lead', text: s.c[0] }),
    quotes[0],
    longer,
    ...quotes.slice(1),
    s.y === undefined ? null : saying(d, d.y[s.y]),
    s.n ? course(s) : step('answer-step'),
    // after a long answer the chip at its head is screens away: the way on to the item's page, once more, at the close
    el('p', { class: 'answer-on' }, link(d, s.u, 'More on “' + name + '”'))].filter(Boolean));
}

const COUNT = ['', 'One line', 'Two lines', 'Three lines'];

// The help lines alone: drawn only when a crisis or abuse question cannot be answered at all (the library's data did
// not load); every answer the page can draw comes first, the same block at its end (appendHelp). When the fixed comforting
// lines are in the data (docs/ask/crisis-lines.tsv, sent as `cl` only once approved and reviewed),
// they come first, one paragraph each, so a person in distress is met calmly before any number; the opening
// sentence is left out then, since the first comforting line says the same. Without comforting lines, or before
// the data has loaded, the opening sentence leads instead. The abuse paragraph, when there is one, comes straight
// after that lead (the comforting lines or the opening sentence), then the two general helpline paragraphs, all in
// one block with nothing between; with no abuse paragraph the helplines follow the lead. The owner asked for this
// order on 2026-11-21. Never a verse, never written by the model. `help` is the abuse reply's fixed lines as the answer service
// sends them: one run-on paragraph (docs/ask/abuse-lines.tsv), as the owner asked on 2026-11-21. An array of strings
// is joined the same way; anything else (an object, a number), and any comforting line that is not text, draws
// nothing rather than its stringified form. `lines` is the comforting lines to draw: the answer service's event
// carries its own (`calm`); the device's own crisis check, with no event, reads them from the data (`d.cl`).
// The numbers in the abuse paragraph that become tap-to-call links: a fixed list, matched as whole words, so no other
// text in a line can ever become a link. Everything else stays a text node.
const CALLABLE = /\b(112|181|14490|1098)\b/;
const callable = (text) => text.split(CALLABLE).map((part, i) => (i % 2 ? el('a', { href: 'tel:' + part, text: part }) : part)).filter((part) => part !== '');

function crisis(body, d, help, lines = d && d.cl) {
  body.replaceChildren(helpBlock(d, help, lines));
  return 'Please talk to someone now';
}

function helpBlock(d, help, lines = d && d.cl, cls = 'answer-crisis') {
  const text = typeof help === 'string' ? help
    : Array.isArray(help) && help.every((x) => typeof x === 'string') ? help.join(' ') : '';
  const abuse = text.replace(/\s+/g, ' ').trim();
  const calm = Array.isArray(lines) ? lines.filter((line) => typeof line === 'string' && line.trim()).slice(0, 3) : [];
  return (el('div', { class: cls },
    ...(calm.length ? calm.map((line) => el('p', { class: 'answer-calm', text: line }))
      : [el('p', { text: 'You deserve support. This page cannot give crisis care or check on you later. Please contact someone you trust, or a service below, if it is safe to do so.' })]),
    ...(abuse ? [el('p', { class: 'answer-abuse' }, ...callable(abuse))] : []),
    // 112 is the emergency service, 14416 the mental health line: named apart (review of 2026-12-02).
    el('p', {}, 'In an emergency in India, call ', el('a', { href: 'tel:112', text: '112' }),
      '. For mental health support, call Tele-MANAS on ', el('a', { href: 'tel:14416', text: '14416' }), ': free, open 24 hours, in many Indian languages.'),
    el('p', {}, 'Outside India, call your local emergency number in an emergency, or find a free helpline, including text or chat, at ',
      el('a', { href: 'https://findahelpline.com/', rel: 'noopener', text: 'findahelpline.com' }), '.')));
}

// The help lines at the end of a crisis or abuse answer (the answer drawn as for any question, then the helpline
// numbers; the owner's decision of 2026-12-06, recorded in docs/DESIGN.md): placed after the answer and before
// its "Start a new conversation". `help` is { help, calm } from the service, or { device: true } for the device's own
// lines: an abuse phrasing the abuse reply's (`al`, `acl`), any other crisis the crisis reply's (`cl`). A block
// already at the end (a guide's crisis reply draws the device's own) is replaced, so the help lines show once.
const AFTER = 'answer-crisis-after';
const classOf = (k) => String(k.className || (k.attributes && k.attributes.class) || '');
export function appendHelp(ctx, body, help, early) {
  const d = ctx.d;
  const block = help && !help.device ? helpBlock(d, help.help, Array.isArray(help.calm) ? help.calm : [], 'answer-crisis ' + AFTER)
    : early && early.abuse ? helpBlock(d, d && d.al, (d && d.acl) || [], 'answer-crisis ' + AFTER) : helpBlock(d, undefined, d && d.cl, 'answer-crisis ' + AFTER);
  const kids = [...(body.children || [])].filter((k) => !classOf(k).split(/\s+/).includes(AFTER));
  const at = kids.findIndex((k) => /\banswer-again\b/.test(classOf(k)));
  body.replaceChildren(...(at < 0 ? [...kids, block] : [...kids.slice(0, at), block, ...kids.slice(at)]));
}

// The help lines alone for a crisis event ({ t: 'crisis', calm, help }): `calm` is the event's comforting
// lines ([] until reviewed, and anything not an array counts as []), drawn first; `help` is the abuse reply's fixed
// lines. Both are written by code, never by a model; the data's own `cl` is not read here. Returns the heading's text.
// The page itself now draws the device's answer above the event's help lines (ask-service.js); kept for callers that
// have no answer to draw.
export function writeCrisis(ctx, body, help, calm) {
  return crisis(body, ctx.d, help, Array.isArray(calm) ? calm : []);
}

const again = () => el('p', { class: 'answer-again' }, el('button', { class: 'btn btn-quiet ask-again', type: 'button', text: 'Start a new conversation' }));

// A DO item without a leading "Today," or "This week:" (any case), its first letter then capitalized. An item that is
// only the label keeps it, so nothing is drawn empty.
export function unlabeled(text) {
  const rest = String(text).replace(/^\s*(?:today|this\s+week)\s*[,:]\s*/i, '');
  return rest ? rest[0].toUpperCase() + rest.slice(1) : String(text);
}

// An answer the guide wrote for this very question. `g` is its reply as web/js/guide.js read it: what the
// person is living through, paragraphs of guidance, and between them marks that name a line or a saying
// by its place in the Ask data. Every quote is drawn here from that data, so a mark the data does not
// have draws nothing. Returns the heading's text, or null when the reply holds no answer to show and the
// answer worked out on the device should stand in.
export function writeGuide(ctx, body, question, g) {
  const d = ctx.d;
  if (g.kind === 'unclear' && g.ask) { body.replaceChildren(el('p', { class: 'answer-none', text: g.ask }), again()); return 'One question first'; }
  if (g.kind === 'off-topic' && g.say) { body.replaceChildren(el('p', { class: 'answer-none', text: g.say }), again()); return 'This guide answers questions about living'; }
  const parts = [];
  let lead = true;
  for (const part of g.parts) {
    if (part.p) { parts.push(el('p', { class: lead ? 'answer-lead' : 'answer-explain', text: part.p })); lead = false; }
    else if (part.v !== undefined && d.v[part.v]) parts.push(quote(ctx, d.v[part.v], 2, true));
    else if (part.s !== undefined && d.y[part.s]) parts.push(saying(d, d.y[part.s]));
  }
  // A reply the guide marked as a crisis is drawn as any answer, the device's help lines at its end (a model's reply
  // never carries the fixed abuse lines); one with no answer parts lets the device's answer stand in.
  if ((g.kind !== 'answer' && g.kind !== 'crisis') || lead) return null;
  const said = question.length > 90 ? question.slice(0, 87).trimEnd() + '…' : question;
  const next = g.next.length ? el('div', { class: 'answer-more answer-next' }, el('h3', { text: 'You might ask next' }),
    el('ul', {}, ...g.next.map((q) => el('li', {}, el('button', { class: 'btn btn-quiet ask-next', type: 'button', 'data-q': q, text: q }))))) : null;
  // What to do, in the course's own markup: the first item for today, the others for this week. The label is drawn
  // here, so an item that opens with it ("Today, call...") loses it.
  const act = g.do.length ? el('div', { class: 'answer-step answer-course' }, el('h4', { class: 'course-title', text: 'What to do' }),
    el('ol', { class: 'course', role: 'list' }, ...g.do.map((text, i) =>
      el('li', {}, el('span', { class: 'course-when', text: i ? 'This week' : 'Today' }), ' ', el('span', { class: 'course-do', text: unlabeled(text) }))))) : null;
  const help = g.help ? el('p', { class: 'answer-on answer-help' }, el('span', { class: 'counsel-step-label', text: 'Who can help' }), ' ', g.help) : null;
  // Where to read on: each line's reference, linked to its chapter, from the page's own data. No quote is drawn
  // again, and a number the data does not have draws nothing.
  const reads = g.read.map((n) => d.v[n]).filter(Boolean);
  const readOn = reads.length ? el('div', { class: 'answer-more answer-read-on' }, el('h3', { text: 'Read on' }),
    el('ul', {}, ...reads.map((v) => el('li', {}, link(d, v.u, v.r))))) : null;
  body.replaceChildren(...[
    el('ol', { class: 'answer-lines' }, el('li', {}, el('article', { class: 'advice advice-guide' }, ...[
      g.reading ? el('p', { class: 'answer-reading', text: g.reading }) : null,
      ...parts, act, help,
    ].filter(Boolean)))),
    readOn, next,
    g.kind === 'crisis' ? helpBlock(d, undefined, d && d.cl, 'answer-crisis ' + AFTER) : null,
    again()].filter(Boolean));
  return '“' + said + '”';
}

// The fixed lines the home page carries for its own crisis check, before the Ask data is fetched (the wheel data's
// `cl`, `acl` and `al`), shaped as the Ask data, so writeAnswer draws the same reply either way.
export const safetyData = (W) => ({ cl: W && W.cl, acl: W && W.acl, al: W && W.al });

// `ctx` is { d }, the Ask data; `result` is what the engine returned. Returns the heading's text.
export function writeAnswer(ctx, body, question, result) {
  const said = question.length > 90 ? question.slice(0, 87).trimEnd() + '…' : question;
  // The device's own check: an abuse phrasing draws the abuse reply's comforting lines and its fixed lines (the 112
  // line first), each only once approved and reviewed; any other crisis the crisis reply's comforting lines.
  // Without the abuse comforting lines the abuse reply leads with the opening sentence, never the crisis reply's lines.
  if (result.crisis && result.abuse) return crisis(body, ctx.d, ctx.d && ctx.d.al, (ctx.d && ctx.d.acl) || []);
  if (result.crisis) return crisis(body, ctx.d);
  // A fixed reply (web/js/fixed-replies.js): its first paragraph, the lines it names, its closing paragraph, the words
  // in the question's language and the lines drawn as in a guide's answer.
  if (result.fixed) {
    const lang = result.lang === 'en' ? null : result.lang;
    body.replaceChildren(el('ol', { class: 'answer-lines' }, el('li', {}, el('article', { class: 'advice advice-guide' },
      el('p', { class: 'answer-lead', lang, text: result.lead }), ...result.lines.map((x, i) => quote(ctx, x.v, i, true)),
      el('p', { class: 'answer-explain', lang, text: result.close })))), again());
    return '“' + said + '”';
  }
  const lines = result.lines.slice(0, 3);
  // When a misspelled word was read as a known one, say so: the reader can see why this answer came.
  const read = result.read && result.read.length
    ? el('p', { class: 'answer-read', text: 'Read ' + result.read.map(([from, as]) => '“' + from + '” as “' + as + '”').join(' and ') + '.' }) : null;
  if (!lines.length) {
    // `ctx.starts` (the home page gives it) returns a few starting points, so the way on is inside the answer.
    const starts = ctx.starts ? ctx.starts() : null;
    body.replaceChildren(...[
      el('p', { class: 'answer-none', text: starts ? 'Try saying it another way, name the feeling, or start from one of these:' : 'Try saying it another way, or name the feeling.' }),
      starts,
      el('p', { class: 'answer-none', text: 'The Gita’s own advice on finding an answer is to keep asking:' }),
      el('ol', { class: 'answer-lines' }, el('li', {}, leaf(ctx, { v: ctx.d.v[ctx.d.none] }))),
      again()].filter(Boolean));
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
  const seen = new Set(parts.filter((p) => p.advised).map((p) => p.xs[0].from.u));   // what the answer already reads the question as is not offered again
  const push = (path, text) => { if (!seen.has(path)) { seen.add(path); more.push(el('li', {}, link(ctx.d, path, text))); } };
  for (const s of result.situations) push(s.u, s.d);
  for (const t of result.themes.slice(0, 2)) push(t.u, t.l);
  for (const k of result.ideas.slice(0, 3)) push(k.u, k.l);
  // replaceChildren writes a null as the word "null", so the parts that are absent are left out.
  body.replaceChildren(...[read, list,
    more.length ? el('div', { class: 'answer-more' }, el('h3', { text: 'Not quite it? Try these' }), el('ul', {}, ...more)) : null,
    again()].filter(Boolean));
  return lines.some(advised) ? '“' + said + '”' : COUNT[lines.length] + ' for “' + said + '”';
}
