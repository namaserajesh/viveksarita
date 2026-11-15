// Writes an answer onto the home page: up to three verses tied to the question by the thread, each
// with why it fits; or the crisis lines; or what to do when nothing matches.

const el = (tag, attrs = {}, ...kids) => {
  const node = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs)) {
    if (k === 'text') node.textContent = v; else if (v !== false && v != null) node.setAttribute(k, v === true ? '' : v);
  }
  node.append(...kids.filter((k) => k != null));
  return node;
};

// An address inside the site, from the folder this page is in. A page the build has not written yet
// is marked, and the site script says so instead of opening it.
function linkTo(ctx, path, text, cls) {
  const [folder, frag] = path.split('#');
  const href = ctx.root + folder + (ctx.explicit ? 'index.html' : '') + (frag ? '#' + frag : '');
  return el('a', { href: href || './', class: cls, 'data-soon': !ctx.d.built.includes(folder), text });
}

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
  if (x.from && x.kind === 'idea') why = el('p', { class: 'leaf-why' }, 'It teaches ', linkTo(ctx, x.from.u, x.from.l.toLowerCase()), '.');
  else if (x.from) why = el('p', { class: 'leaf-why' }, 'It answers “' + x.from.l + '” in ', linkTo(ctx, d.th[x.from.th].u, d.th[x.from.th].l), '.');
  const record = el('p', { class: 'leaf-record' }, linkTo(ctx, d.about.checked, d.status[v.t]));
  if (v.g) record.append(el('span', { class: 'sep', 'aria-hidden': 'true', text: ' · ' }), linkTo(ctx, d.about.share, 'Good to share'));
  const quote = v.r + ': "' + v.s.split('\n').join(' ') + '" (' + v.e + ')';
  return el('article', { class: 'leaf' },
    el('p', { class: 'leaf-ref' }, el('span', { class: 'pig', 'data-pig': d.pig[v.p], 'aria-hidden': 'true' }), linkTo(ctx, v.u, v.r)),
    sanskrit(v.s), el('p', { class: 'leaf-en', text: v.e }), why, record,
    el('div', { class: 'leaf-actions' }, linkTo(ctx, v.u, 'Read it in its chapter', 'btn btn-quiet'),
      el('button', { class: 'btn btn-quiet copy-quote', type: 'button', 'data-quote': quote, text: 'Copy as a quote' }),
      el('span', { class: 'copy-status', role: 'status' })));
}

const COUNT = ['', 'One line', 'Two lines', 'Three lines'];

// `ctx` is { d, root, explicit }; `result` is what the engine returned. Returns the heading's text.
export function writeAnswer(ctx, body, question, result) {
  const said = question.length > 90 ? question.slice(0, 87).trimEnd() + '…' : question;
  if (result.crisis) {
    body.replaceChildren(el('div', { class: 'answer-crisis' },
      el('p', { text: 'You do not have to carry this alone, and a verse is not what is needed first. Please talk to someone now.' }),
      el('p', {}, el('a', { href: 'tel:14416', text: 'Tele-MANAS 14416' }), ' is free and open 24 hours across India. In an emergency call ',
        el('a', { href: 'tel:112', text: '112' }), '. Outside India, call your local emergency number.')));
    return 'Please talk to someone now';
  }
  const lines = result.lines.slice(0, 3);
  if (!lines.length) {
    body.replaceChildren(
      el('p', { class: 'answer-none', text: 'Try saying it another way, name the feeling, or choose a starting point or an area of life above. The Gita’s own advice on finding an answer is to keep asking:' }),
      el('ol', { class: 'answer-lines' }, el('li', {}, leaf(ctx, { v: ctx.d.v[ctx.d.none] }))));
    return 'Nothing in the library matches those words yet';
  }
  const list = el('ol', { class: 'answer-lines' }, ...lines.map((x) => el('li', {}, leaf(ctx, x))));
  const more = [];
  const seen = new Set();
  const push = (path, text) => { if (!seen.has(path)) { seen.add(path); more.push(el('li', {}, linkTo(ctx, path, text))); } };
  for (const s of result.situations) push(s.u, s.l);
  for (const t of result.themes.slice(0, 2)) push(t.u, t.l);
  for (const k of result.ideas.slice(0, 3)) push(k.u, k.l);
  body.replaceChildren(list, more.length ? el('div', { class: 'answer-more' }, el('h3', { text: 'Read further' }), el('ul', {}, ...more)) : null);
  return COUNT[lines.length] + ' for “' + said + '”';
}
