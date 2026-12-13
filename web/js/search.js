// Search: words, Sanskrit, topics and verse references, all worked out in the browser. The data is
// fetched on the first search. A reference such as "Gita 2.47" is offered first, under "Jump to".

import { address, el, link, root } from './dom.js';
import { orderVerses, termHit, wordIn } from './search-rank.js';

const form = document.getElementById('search');
const box = document.getElementById('search-q');
const status = document.getElementById('search-status');
const results = document.getElementById('search-results');
const filters = document.getElementById('search-filters');
const textFilter = document.getElementById('search-text');
const LIMIT = 30;
const LOOSE = 8;   // a search that matches only some of its words shows the closest few in each group, not hundreds
const resting = [...results.childNodes].map((n) => n.cloneNode(true));   // the examples shown before any search

const norm = (t) => t.toLowerCase().normalize('NFC').replace(/[’‘]/g, "'").replace(/[^\p{L}\p{M}\p{N}.+' ]+/gu, ' ').replace(/\s+/g, ' ').trim();

// Small words carry no meaning in a search: "fear of failure" is searched as "fear failure".
const STOP = new Set('a about am an and are as at be but by can could do does for from had has have he her his how i if in is it just me my of on or our she should so that the their they this to too very was we what when why will with would you your'.split(' '));
// Words that may mean the reader needs a person now. The help lines are shown above whatever the search finds.
const HELP = /(?:^| )(?:depress\w*|suicid\w*|hopeless\w*|self harm|kill myself|end my life|want to die)(?: |$)/;
function helpLine() {
  const a = (href, text) => el('a', { href, rel: 'noopener', text });
  return el('p', { class: 'search-help' }, 'If this is about how you feel right now, please talk to someone. In India, call ',
    a('tel:14416', 'Tele-MANAS 14416'), ' (free, 24 hours), or ', a('tel:112', '112'), ' in an emergency. Elsewhere, find a free helpline at ',
    a('https://findahelpline.com/', 'findahelpline.com'), '.');
}

let loading = null;
function load() {
  if (!loading) {
    loading = fetch(root + 'assets/data/search.json')
      .then((r) => { if (!r.ok) throw new Error('HTTP ' + r.status); return r.json(); })
      .then((d) => {
        d.v.forEach((v) => { v.hay = norm(v.r + ' ' + v.e + ' ' + v.s); v.ref = norm(v.r); v.en = norm(v.e); });
        d.s.forEach((x) => { x.hay = norm(x.l + ' ' + x.a + ' ' + (x.w || '')); });
        // r: the idea's term (dharma, karma, moksha), matched whole or by a prefix of four letters or more, never inside
        // another word: "harm" must not reach Right conduct through dharma, nor "him" Non-harm through ahimsa.
        d.k.forEach((x) => { x.hay = norm(x.l + ' ' + x.sa + ' ' + x.g + ' ' + (x.w || '')); x.term = norm(x.r || ''); });
        d.th.forEach((x) => { x.hay = norm(x.l + ' ' + x.a + ' ' + (x.w || '')); });
        d.y.forEach((x) => { x.hay = norm(x.l + ' ' + x.m + ' ' + x.t); });
        return d;
      })
      .catch((err) => { loading = null; throw err; });
  }
  return loading;
}


// A typed reference: a text's name or short name, then a verse number. A verse stored in two halves
// (12.82.30 as "abcd" and "ef") is found by its number and opens at its first half.
// The number may be typed with dots, colons or spaces ("2.47", "2:47", "2 47"). Returns the verses to
// offer, and `miss` when the words were a reference to a text we hold but no verse has that number.
// How a sentence names each text (d.label) and the texts cited by their own chapter count (d.own) come with the
// search data, from the registry (docs/texts.json), so this file keeps no list of texts.
const number = (t) => t.trim().replace(/\s*[:\s]\s*/g, '.').replace(/\.{2,}/g, '.').replace(/\.+$/, '');
const NUMBER = /^\d+(\.\d+)*[a-z+\d]*$/;   // what a verse number looks like once typed forms are folded
// A block holding a run of verses ("1.3-4", "11.11.12-13") answers each number in the run.
const inRun = (n, num) => {
  const r = /^(.*\.)?(\d+)-(\d+)$/.exec(n), p = /^(.*\.)?(\d+)$/.exec(num);
  return !!(r && p) && (r[1] || '') === (p[1] || '') && +p[2] >= +r[2] && +p[2] <= +r[3];
};
function jumps(d, q) {
  const exact = d.v.filter((v) => v.ref === q);
  if (exact.length) return { hits: exact };
  for (const [name, text] of d.alias) {
    if (!q.startsWith(name + ' ')) continue;
    const n = number(q.slice(name.length + 1));
    if (!/^\d/.test(n)) return { hits: [] };
    const mine = d.v.filter((v) => v.x === text);
    const find = (num) => {
      const hit = mine.filter((v) => v.n === num);
      return hit.length ? hit : mine.filter((v) => (v.n.startsWith(num) && /^[a-z+]/.test(v.n.slice(num.length))) || inRun(v.n, num)).slice(0, 5);
    };
    let hits = find(n);
    // A text that is a run of chapters in a larger work may be cited by its own count: Vidura's counsel is chapters 33
    // to 40 of the Mahabharata's fifth book, so "Vidura 1.5" means its first chapter, verse 5.
    const span = d.own && d.own[text], own = span && /^(\d+)\.(\d+)$/.exec(n);
    if (!hits.length && own && Number(own[1]) >= 1 && Number(own[1]) <= span.count) hits = find(`${span.book}.${span.first - 1 + Number(own[1])}.${own[2]}`);
    if (hits.length) return { hits };
    // the text's own page: a verse's chapter folder, one level up when the chapter is a number
    const home = mine.length ? mine[0].u.split('#')[0].replace(/[^/]+\/$/, (seg) => (/^\d/.test(seg) ? '' : seg)) : '';
    return NUMBER.test(n) ? { hits: [], home, miss: `There is no verse ${n} in ${(d.label && d.label[text]) || text}. Check the number, or open the text and pick the chapter.` } : { hits: [] };
  }
  // A name we keep no short form for ("katha 1.3.14" for Katha Upanishad 1.3.14): the words before the number must all be in the reference.
  // Only a number with a dot counts here, and every word must be a real word, so "verse 3" or "a 1.1" stay ordinary searches.
  const m = /^([^\d]+?)\s+(\d[\d.:\s]*)$/.exec(q);
  if (m && number(m[2]).includes('.') && m[1].split(' ').every((w) => w.length >= 3)) {
    const n = number(m[2]), words = m[1].split(' ');
    const hits = d.v.filter((v) => v.ref.endsWith(' ' + n) && words.every((w) => v.ref.includes(w))).slice(0, 5);
    if (hits.length) return { hits };
  }
  return { hits: [] };
}

function group(title, items, total) {
  if (!items.length) return null;
  const more = total > items.length ? el('p', { class: 'search-more', text: `Showing ${items.length} of ${total.toLocaleString('en-US')}. Add a word to narrow it.` }) : null;
  return el('section', { class: 'search-group' }, el('h3', { text: `${title} (${total.toLocaleString('en-US')})` }), el('ul', {}, ...items), more);
}

function verseItem(d, v) {
  return el('li', { class: 'search-verse' },
    el('p', { class: 'leaf-ref' }, el('span', { class: 'pig', 'data-pig': d.pig[v.x], 'aria-hidden': 'true' }), link(d, v.u, v.r)),
    el('p', { class: 'search-sa', lang: v.l || 'sa', text: v.s.split('\n').join(' ') }),
    el('p', { class: 'search-en', text: v.e }),
    v.c ? el('p', { class: 'search-care', text: 'A hard verse: read with care. It is shown in its chapter under a caution label.' }) : null);
}

let asked = 0;
async function run(q, go) {
  const mine = ++asked;
  const typed = norm(q).split(' ').filter(Boolean);
  const keys = typed.filter((w) => !STOP.has(w));
  const words = keys.length ? keys : typed;   // a search made only of small words is searched as typed
  if (!words.length) {
    status.classList.remove('is-error');
    status.textContent = 'Results appear as you type. Nothing you type leaves this page.';
    results.replaceChildren(...resting.map((n) => n.cloneNode(true)));
    filters.hidden = true;
    return;
  }
  status.classList.remove('is-error');
  status.textContent = 'Searching…';
  let d;
  try { d = await load(); } catch (err) {
    console.error('Vivek Sarita: the search data did not load', err);
    if (mine === asked) {
      status.classList.add('is-error');
      status.textContent = 'The library did not load. Check your connection, then search again.';
      results.replaceChildren();
      filters.hidden = true;
    }
    return;
  }
  if (mine !== asked) return;
  const found = jumps(d, norm(q)), jump = found.hits;
  // Arriving from the header with a reference: go straight to the verse, and leave no stop on the way back.
  if (go && jump.length) { location.replace(address(d, jump[0].u).href); return; }
  const only = textFilter.value;
  const inHay = words.map(wordIn);
  const hits = (x) => words.filter((w, i) => inHay[i](x.hay) || termHit(x, w)).length;
  // First every word; when nothing in the library holds them all, what holds at least half of them, the most first,
  // and only the closest few. A reference to a verse we do not hold is never widened to its words: the miss is the answer.
  const every = (x) => hits(x) === words.length;
  const loose = words.length > 1 && !found.hits.length && !found.miss
    && ![d.s, d.k, d.th, d.y].some((list) => list.some(every)) && !d.v.some((v) => (!only || v.x === only) && every(v));
  const half = Math.ceil(words.length / 2);
  const has = loose ? (x) => hits(x) >= half : every;
  const most = (list) => (loose ? list.map((x) => [hits(x), x]).sort((a, b) => b[0] - a[0]).map((x) => x[1]).slice(0, LOOSE) : list);
  // Whole words first, then a guide line before a line that only holds the words (search-rank.js).
  const verses = most(orderVerses(d.v.filter((v) => (!only || v.x === only) && has(v)), words));
  const sits = most(d.s.filter(has)), topics = most(d.k.filter(has)), themes = most(d.th.filter(has)), sayings = most(d.y.filter(has));
  const total = jump.length + verses.length + sits.length + topics.length + themes.length + sayings.length;
  filters.hidden = false;
  results.replaceChildren(...[
    group('Jump to', jump.map((v) => el('li', {}, link(d, v.u, v.r, 'search-jump'), el('span', { class: 'search-what', text: ' ' + v.e }))), jump.length),
    group('Situations', sits.slice(0, LIMIT).map((x) => el('li', {}, link(d, x.u, x.l, 'search-name'), el('span', { class: 'search-what', text: ' in ' + x.a }))), sits.length),
    group('Topics', topics.slice(0, LIMIT).map((x) => el('li', {}, link(d, x.u, x.l, 'search-name'), el('span', { class: 'search-what' }, ' ', el('span', { lang: 'sa', text: x.sa }), ` ${x.g} (${x.n} lines)`))), topics.length),
    group('Themes', themes.slice(0, LIMIT).map((x) => el('li', {}, link(d, x.u, x.l, 'search-name'), el('span', { class: 'search-what', text: ' in ' + x.a }))), themes.length),
    group('Verses', verses.slice(0, LIMIT).map((v) => verseItem(d, v)), verses.length),
    group('Sayings', sayings.slice(0, LIMIT).map((x) => el('li', {}, link(d, x.u, x.l, 'search-name'), el('span', { class: 'search-what', text: ` ${x.m}. ${x.t}` }))), sayings.length),
  ].filter(Boolean));
  // A reference to a verse we do not hold says so first, above whatever the words also found.
  if (total && found.miss) results.prepend(el('p', { class: 'prose search-miss', text: found.miss + ' These hold the same words:' }));
  // With nothing found the Text choice is shown only when it is what narrowed the search.
  filters.hidden = !total && !only;
  if (!total) {
    // The line above already says that nothing was found; this one says what to do.
    results.replaceChildren(found.miss
      ? el('p', { class: 'prose' }, found.miss.replace(/ Check the number, or open the text and pick the chapter\.$/, ' Check the number, or '), link(d, found.home, 'open the text'), ' and pick the chapter.')
      : el('p', { class: 'prose', text: only ? 'Set Text back to All texts, or try fewer words.' : 'Try fewer words, another spelling, or a topic from Topics A to Z.' }));
    // A search that finds nothing still leaves a way on: the topics with the most lines, and the question box.
    if (!found.miss && !only) {
      const most = [...d.k].sort((a, b) => b.n - a.n || a.l.localeCompare(b.l)).slice(0, 8);
      results.append(el('div', { class: 'search-none' },
        el('h3', { text: 'The topics with the most lines' }),
        el('ul', {}, ...most.map((x) => el('li', {}, link(d, x.u, x.l, 'search-name'), ' ', el('span', { class: 'search-what', lang: 'sa', text: x.sa })))),
        el('p', {}, 'Or say what is on your mind, and get an answer in plain words: ', link(d, '#ask', 'ask a question'), '.')));
    }
  }
  if (HELP.test(' ' + norm(q) + ' ')) results.prepend(helpLine());
  status.textContent = !total ? `No results for “${q}”.`
    : loose ? `Nothing holds every word of “${q}”. ${total.toLocaleString('en-US')} ${total === 1 ? 'result holds' : 'results hold'} some of them, the closest first.`
      : `${total.toLocaleString('en-US')} ${total === 1 ? 'result' : 'results'} for “${q}”.`;
  return jump;
}

let typing = 0;
const setHash = (q) => history.replaceState(null, '', q ? '#q=' + encodeURIComponent(q) : location.pathname);
box.addEventListener('input', () => {
  clearTimeout(typing);
  typing = setTimeout(() => { const q = box.value.trim(); setHash(q); run(q, false); }, 200);
});
textFilter.addEventListener('change', () => run(box.value.trim(), false));
// Enter opens the first "Jump to" result when the words are a reference; otherwise it runs the search.
form.addEventListener('submit', async (e) => {
  e.preventDefault();
  clearTimeout(typing);
  const q = box.value.trim();
  setHash(q);
  const jump = await run(q, false);
  if (jump && jump.length) results.querySelector('.search-jump')?.click();
});

function fromAddress(arrived) {
  const m = /^#q=([^&]*)(&go=1)?$/.exec(location.hash);
  if (!m) return;
  let q = '';
  try { q = decodeURIComponent(m[1]).slice(0, 200).trim(); } catch (err) { return; }
  box.value = q;
  // A question that arrives from the header search or a changed address is asked of every text. On a plain
  // load the browser may have put back the reader's own choice (Back from a result): that is left alone.
  if (m[2] || arrived) textFilter.value = '';
  if (m[2]) setHash(q);
  // Arriving with a search already made (the header box, a link, Back): focus goes to the line that says
  // how many results there are, so Tab walks the results next and not the header again.
  run(q, Boolean(m[2])).then(() => {
    if (document.activeElement === document.body || arrived) status.focus({ preventScroll: true });
    if (!arrived && backTo !== null) scrollTo(0, backTo);   // the results are drawn now, so the place can be found again
  });
}
// Back to the results from a result: the browser puts the scroll back before the results are drawn, onto a short
// page, so it lands near the top. The place is kept with this history entry when the reader leaves, and put back by
// hand once the results are on the page again.
const backTo = history.state && typeof history.state.y === 'number' ? history.state.y : null;
if (backTo !== null && 'scrollRestoration' in history) history.scrollRestoration = 'manual';
addEventListener('pagehide', () => { try { history.replaceState({ y: Math.round(scrollY) }, ''); } catch (e) { /* the place is not kept */ } });
status.tabIndex = -1;
addEventListener('hashchange', () => fromAddress(true));
fromAddress(false);
if (!location.hash) box.focus();
