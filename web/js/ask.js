// The Ask engine: routes a question to curated lines. No AI and no server: the library's data is
// fetched once, on the first question, and everything is worked out in the browser.
// The scoring is moved unchanged from the explorer page (docs/index.html); only the shape of the data differs.

import { STOP, cleanText, oneSlip, stem, stems } from './ask-core.js';
import { fixedKind, fixedReply } from './fixed-replies.js';

// The data as the engine reads it: lexicon rows with stemmed cues, situation word sets, topics by id.
export function indexAsk(d) {
  // Every word the engine can match, by its stem, with the word as written: a misspelled word is read as
  // the one known word a single slip away.
  const vocab = new Map();
  const know = (w) => { const s = stem(w); if (s.length > 3 && !vocab.has(s)) vocab.set(s, w); };
  for (const r of d.lex) for (const cue of r.cues) for (const w of cleanText(cue).split(' ')) if (w && !STOP.has(w)) know(w);
  for (const n of d.s) for (const w of cleanText(n.l).split(' ')) if (w && !STOP.has(w)) know(w);
  return {
    d, vocab,
    rows: d.lex.map((r) => ({ target: r.target, phrases: r.cues.filter((c) => c.includes(' ')).map((c) => ' ' + cleanText(c).trim() + ' '),
      words: new Set(r.cues.filter((c) => !c.includes(' ')).map(stem)) })),
    sits: d.s.map((n) => ({ n, words: stems(n.l), life: Boolean(n.life) })),
    topics: new Map(d.k.map((k) => [k.i, k])),
    en: new Map(),    // verse index -> the stems of its English meaning, worked out when first needed
  };
}

// Fetches and indexes the data once. A failed fetch is forgotten, so asking again tries again.
// The longer answers and the next steps come in a file of their own (answer-text.json), fetched at the same
// time and added to their situations and topics as `x` and `n`. It is not needed to answer: if it fails, an
// answer is drawn without them, ending on its one step to take.
let loading = null;
export function loadAsk(root) {
  if (!loading) {
    const json = (r) => { if (!r.ok) throw new Error('HTTP ' + r.status); return r.json(); };
    const more = fetch(root + 'assets/data/answer-text.json').then(json).catch((err) => { console.warn('Vivek Sarita: the longer answers did not load', err); return {}; });
    loading = Promise.all([fetch(root + 'assets/data/ask.json').then(json), more])
      .then(([d, text]) => {
        for (const item of [...d.s, ...d.k]) if (text[item.i]) Object.assign(item, text[item.i]);
        return indexAsk(d);
      })
      .catch((err) => { loading = null; throw err; });
  }
  return loading;
}

// The crisis rule needs only the lexicon and the words the engine knows. The home page carries both (`rows`,
// the lexicon's cues with the crisis and abuse rows marked; `sits`, the situations' map labels), so a crisis phrase
// is found on the device before anything is fetched: answerFor(crisisIndex(rows, sits), question).crisis.
export function crisisIndex(rows, sits) {
  return indexAsk({ lex: rows.map((r) => ({ target: r.abuse ? 'abuse' : r.crisis ? 'crisis' : r.exempt || '', cues: r.cues })),
    s: sits.map((l) => ({ i: '', l, th: '', b: [], o: [] })), k: [], th: {}, v: [] });
}

// Returns { crisis } or { lines: [{ v, from, kind }], themes, ideas, situations }, ranked by how well
// the curated material matches the question. A crisis carries `abuse: true` when only abuse cues matched (being
// hurt or threatened at home, no sign of self-harm); a question with a self-harm cue is a crisis without it. Only lines fit for guidance are in the data at all.
// Being hurt at home said in plain present-tense words, with guards for everyday senses ("it beats me why"). The
// service's policy class imports it, so the page and the service read abuse alike, even for phrasings the lexicon misses.
export const ABUSE = /\b(?:(?<!\bit\s)(?:hits|beats|slaps|kicks|chokes|burns|is\s+hitting|is\s+beating|keeps\s+(?:hitting|beating))\s+(?:me(?!\s+(?:why|how|what|who|whether|at|to\s+it)\b)|us|my\s+(?:mother|mom|mum|wife|sister|son|daughter|child|children|kids?))|domestic\s+violence|molest(?:s|ing)?\s+me|sexually\s+abus(?:es|ing)\s+me|threatens?\s+to\s+kill\s+me)\b/gi;
const saysAbuse = (q) => { ABUSE.lastIndex = 0; return ABUSE.test(String(q).replace(/[\u2018\u2019]/g, "'")); };

// Whether any abuse cue is in the question, whatever else it holds. route() lets a self-harm cue outrank abuse, so a
// question with both reads as a crisis without the abuse mark; the device still must not give such a reader advice
// meant for a couple (ask-service.js).
export function abuseCueIn(A, question) {
  if (saysAbuse(question)) return true;
  const text = cleanText(question), q = stems(text);
  return A.rows.some((r) => r.target === 'abuse' && (r.phrases.some((ph) => text.includes(ph)) || [...r.words].some((w) => q.has(w))));
}

// `ordinary`: rank the question as any other, with the crisis and abuse cues not read. Used only for the answer the
// device draws above the help lines once its own check has found a crisis (the owner's decision of 2026-12-03:
// every question is answered normally first, and a crisis gets the helpline numbers at the end); the check itself is
// always made first, with this option off.
export function answerFor(A, question, { ordinary = false } = {}) {
  const text = cleanText(question);
  const plain = route(A, text, ordinary);
  if (!ordinary && !plain.crisis && saysAbuse(question)) return { crisis: true, abuse: true };
  // A word of five letters or more that nothing knows is read as the one known word a single slip away
  // (same first letter). A crisis phrasing is checked on that reading too. Otherwise the reading is used
  // only when the question as typed found nothing, so a wrong guess can never replace a good answer; it
  // is returned, so the answer can say how the question was read.
  const read = [];
  let fixed = text;
  for (const w of text.split(' ')) {
    const s = stem(w);
    // Devanagari words are never corrected: one changed letter turns everyday words into crisis cues
    // (जीतना, to win, into जीना, to live; मानता, respects, into मारता, hits).
    if (w.length < 5 || s.length < 5 || STOP.has(w) || A.vocab.has(s) || /[\u0900-\u097F]/.test(w)) continue;
    const near = [...A.vocab.keys()].filter((k) => k[0] === s[0] && oneSlip(k, s));
    if (near.length !== 1) continue;
    read.push([w, A.vocab.get(near[0])]);
    fixed = fixed.replace(' ' + w + ' ', ' ' + A.vocab.get(near[0]) + ' ');
  }
  if (plain.crisis) return plain;
  const again = read.length ? route(A, fixed, ordinary) : null;
  if (again && again.crisis) return again;
  // A request to foretell, or for a side in politics, gets the same fixed reply every time (web/js/fixed-replies.js),
  // with the lines it names from the data. Read only once every crisis and abuse check has passed, and never in
  // `ordinary` mode, which draws the answer above help lines.
  const kind = ordinary ? null : fixedKind(question);
  if (kind) return fixedResult(A, kind, question);
  if (!again) return plain;
  return plain.lines.length ? plain : { ...again, read };
}

// Whether the page's own engine can answer a question as written: one in English letters, one it reads as a crisis,
// and one that asks for a fixed reply (web/js/fixed-replies.js, written in the question's own language) can; any other
// question in another script cannot, since the engine matches English words only. home.js (fit) stops a question it
// cannot answer when answers stay on this device. `A` may be the home page's crisis index (crisisIndex).
export function readsHere(A, question) {
  const q = String(question);
  if (/[a-z]/i.test(q) || !/\p{L}/u.test(q)) return true;
  const r = answerFor(A, q);
  return Boolean(r.crisis || r.fixed);
}

// The fixed reply as the engine returns it: `fixed` (its kind), its words in the question's language, and the lines it
// names, found in the data by reference. The engine the service reads carries no lines; then `lines` is empty.
function fixedResult(A, kind, question) {
  const f = fixedReply(kind, question);
  const lines = f.lines.map((r) => A.d.v.find((v) => v && v.r === r)).filter(Boolean).map((v) => ({ v, kind: 'fixed' }));
  return { fixed: kind, lang: f.lang, lead: f.lead, close: f.close, lines, themes: [], ideas: [], situations: [] };
}

// A calm elder who does not want to live many more years, bored or done, is not in danger (decided 2026-11-25).
// The `exempt` phrases (docs/ask/lexicon.tsv) are blanked out before the crisis and abuse cues are read only when
// the same question also shows old age (an age of 60 or more said as an age, or an `exempt-old` cue), boredom or a life lived
// fully (an `exempt-bored` cue), and no `exempt-unless` word at all. Anything else keeps the crisis reading exactly
// as before, so the exemption can only ever take one calm phrasing off the crisis path, never put a question on it.
// A number counts as an age only when it is written as one ("i am 77", "77 years old", "aged 77"); any stated age
// under 60 blocks the exemption, so a young person's exam mark or other number never reads as old age.
const AGE_AS = (n) => new RegExp(` (?:i am|i'm|im|aged|age|at the age of) ${n} | ${n} (?:years?|yrs?) old `);
const AGE_OLD = AGE_AS('(?:[6-9]\\d|1[01]\\d)'), AGE_YOUNG = AGE_AS('(?:[1-5]?\\d)');
function calmElder(A, text, q) {
  const has = (target) => A.rows.some((r) => r.target === target
    && (r.phrases.some((ph) => text.includes(ph)) || [...r.words].some((w) => q.has(w))));
  if (!has('exempt') || has('exempt-unless') || !has('exempt-bored') || AGE_YOUNG.test(text) || !(AGE_OLD.test(text) || has('exempt-old'))) return text;
  return A.rows.filter((r) => r.target === 'exempt').reduce((t, r) => r.phrases.reduce((u, ph) => u.split(ph).join(' '), t), text);
}
const EXEMPT_ROWS = new Set(['exempt', 'exempt-old', 'exempt-bored', 'exempt-unless']);

// Routes cleaned text: { crisis, abuse? } or { lines: [{ v, from, kind }], themes, ideas, situations, calm? }.
function route(A, text, ordinary = false) {
  const q = stems(text);
  const safe = calmElder(A, text, q);
  const qs = safe === text ? q : stems(safe);
  const lex = new Map();
  for (const r of A.rows) {
    const hot = r.target === 'crisis' || r.target === 'abuse';
    if (EXEMPT_ROWS.has(r.target) || (ordinary && hot)) continue;
    const t = hot ? safe : text, qq = hot ? qs : q;
    let sc = r.phrases.filter((ph) => t.includes(ph)).length * 2;
    for (const w of r.words) if (qq.has(w)) sc += 1;
    if (sc) lex.set(r.target, sc);
  }
  if (lex.has('crisis')) return { crisis: true };   // a risk of self-harm outranks abuse
  if (lex.has('abuse')) return { crisis: true, abuse: true };
  const score = new Map(), why = new Map();
  const add = (vi, sc, reason) => {
    const v = A.d.v[vi];
    if (!v || sc <= 0) return;
    const checked = v.c ? 1.1 : 1;
    if (!A.en.has(vi)) A.en.set(vi, v.e ? [...stems(v.e)] : []);
    const en = A.en.get(vi).filter((w) => q.has(w)).length * 0.25;
    const total = sc * checked + en;
    score.set(vi, (score.get(vi) || 0) + total);
    if (!why.has(vi) || why.get(vi).sc < total) why.set(vi, { sc: total, ...reason });
  };
  const sitScores = [];
  for (const s of A.sits) {
    const hit = [...s.words].filter((w) => q.has(w)).length;
    const sc = (hit ? (hit * 1.5) / Math.sqrt(s.words.size) : 0) + (lex.get(s.n.th) || 0) * 0.6 + (lex.get(s.n.i) || 0) * 1.5;
    if (sc > 0) sitScores.push([s, sc * (s.life ? 1.15 : 1)]);
  }
  sitScores.sort((a, b) => b[1] - a[1]);
  for (const [s, sc] of sitScores.slice(0, 8)) {
    for (const vi of s.n.b) add(vi, sc, { from: s.n, kind: 'best' });
    for (const vi of s.n.o) add(vi, sc * 0.5, { from: s.n, kind: 'also' });
  }
  const ideas = [...lex].filter(([t]) => t.startsWith('k:')).sort((a, b) => b[1] - a[1]);
  for (const [cid, sc] of ideas.slice(0, 3)) {
    const topic = A.topics.get(cid);
    for (const vi of topic.v) add(vi, sc * 0.35, { from: topic, kind: 'idea' });
  }
  const sorted = [...score].sort((a, b) => b[1] - a[1]);
  const floor = sorted.length ? sorted[0][1] * 0.4 : 0; // a narrow match shows fewer lines, never padding
  const ranked = sorted.filter(([, sc]) => sc >= floor).map(([vi]) => ({ v: A.d.v[vi], ...why.get(vi) }));
  // Variety first: the top three come from different situations or ideas where the material allows.
  const lines = [], used = new Set();
  for (const r of ranked) { if (lines.length < 3 && !used.has(r.from.i)) { lines.push(r); used.add(r.from.i); } }
  for (const r of ranked) { if (lines.length >= 9) break; if (!lines.includes(r)) lines.push(r); }
  const themes = [...lex].filter(([t]) => t.startsWith('th:')).sort((a, b) => b[1] - a[1]).map(([t]) => ({ i: t, ...A.d.th[t] }));
  const out = { lines, themes, ideas: ideas.map(([t]) => A.topics.get(t)), situations: sitScores.slice(0, 3).map(([s]) => s.n) };
  if (safe !== text) out.calm = true;   // the calm elder's phrasing was read as not a crisis (calmElder)
  return out;
}
