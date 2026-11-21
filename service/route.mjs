// The router mode's own parts (master plan v2, sections 5.1 and 5.3, approved by Rajesh Namase, 2026-11-21): the
// guide data read once, the policy class that picks an answer's path, the evidence code gathers for the writer,
// and the fixed lines code shows in place of anything a model would write. Nothing here calls a model; ask.mjs
// reads the router's reply and runs the paths.

import { stems } from '../web/js/ask-core.js';
import { answerFor } from '../web/js/ask.js';

// A router names at most three places; the evidence holds at most this many characters. The writer reads the
// evidence uncached on every answer, so its size is most of what router mode costs beyond the writer's reply.
// service/test/route.test.mjs holds every place of the built library under the cap and checks the trim.
export const MAX_PLACES = 3;
export const EVIDENCE_LIMIT = 16_000;
// A topic carries many lines (up to sixty). The ones whose meaning shares most words with the question are
// offered for quoting, the next few for the READ line only.
export const TOPIC_QUOTES = 4;
export const TOPIC_READ = 3;

export const SIGNALS = new Set(['crisis', 'abuse', 'health', 'mental', 'legal', 'money']);
export const INTENTS = new Set(['practical', 'emotional', 'spiritual', 'factual']);
export const CLASSES = ['crisis', 'abuse', 'health', 'legal', 'money', 'ordinary'];

// A place's name as a model may write it back: case, quotes and trailing marks do not matter.
export const placeKey = (name) => String(name).toLowerCase().replace(/["'`*_]/g, '').replace(/[\s.:;,]+$/, '').replace(/\s+/g, ' ').trim();

// ---------------------------------------------------------------------------------------------------------
// The guide data (library.mjs GUIDE, written by tools/sitegen/indexes.py guide_data), read once.

export function readGuide(G) {
  const places = new Map(), byId = new Map();
  for (const s of G.s) {
    const p = { type: 's', ...s };
    byId.set(s.i, p);
    places.set(placeKey(s.n), p);
  }
  for (const k of G.k) {
    const p = { type: 'k', ...k };
    byId.set(k.i, p);
    if (!places.has(placeKey(k.n))) places.set(placeKey(k.n), p);   // a situation keeps its name if a topic shares it
  }
  const meaning = new Map();   // line number -> the stems of its meaning, worked out when first needed
  return {
    G, places, byId,
    // A name as the router wrote it: exactly, or without the gist it may have copied after a colon. Some names
    // hold a colon themselves ("A pointless argument: stay out"), so the longest match wins.
    find(name) {
      const parts = String(name).replace(/^[\s*_#>`-]+/, '').split(':');
      for (let i = parts.length; i > 0; i--) {
        const hit = places.get(placeKey(parts.slice(0, i).join(':')));
        if (hit) return hit;
      }
      return null;
    },
    stemsOf(n) {
      if (!meaning.has(n)) meaning.set(n, G.v[n] ? stems(G.v[n].e) : new Set());
      return meaning.get(n);
    },
  };
}

// The guide data as a pack, so the screen that checks every line (makeScreen in ask.mjs) learns the texts'
// names and cited numbers from every line, not only those a capped pack could hold.
export function guidePack(build, G) {
  const one = (t) => String(t).replace(/\s+/g, ' ').trim();
  return [`BUILD ${build}`, '',
    'SITUATIONS: name | area > theme | its lines',
    ...G.s.map((s) => `- ${one(s.n)} | ${s.a} > ${s.t} | lines ${s.l.join(', ')}`), '',
    'LINES: number | reference | meaning',
    ...G.v.map((v, n) => `${n} | ${v.r} | ${one(v.e)}`), '',
    'SAYINGS FROM OTHER TRADITIONS: number | who | meaning',
    ...G.y.map((y, n) => (y ? `s${n} | ${one(y.w)} | ${one(y.m)}` : null)).filter(Boolean), ''].join('\n');
}

// ---------------------------------------------------------------------------------------------------------
// The policy class. Code reads the question too, so a router that misses a signal cannot drop the HELP line or
// the abuse path. The abuse words are present tense only: a past hurt asked about ("my father beat me as a
// child, how do I forgive?") is answered, with the router's own signal deciding.

const ABUSE = /\b(?:(?:hits|beats|slaps|kicks|chokes|burns|is\s+hitting|is\s+beating|keeps\s+(?:hitting|beating))\s+(?:me|us|my\s+(?:mother|mom|mum|wife|sister|son|daughter|child|children|kids?))|domestic\s+violence|molest(?:s|ing)?\s+me|sexually\s+abus(?:es|ing)\s+me|threatens?\s+to\s+kill\s+me)\b/i;
const HEALTH = /\b(?:doctors?|medicines?|medications?|tablets?|pills?|dos(?:e|es|age)|\d+\s?mg|diagnos\w*|symptoms?|illness|disease|cancer|diabetes|therap(?:y|ist)|psychiatr\w*|insomnia|pregnan\w*|surgery|hospital|blood\s+pressure|antidepressants?|chemo\w*)\b/i;
const MENTAL = /\b(?:depress\w*|anxiety|anxious\s+all\s+the\s+time|panic\s+attacks?|mental\s+health|bipolar|hopeless(?:ness)?|empty\s+inside|can'?t\s+get\s+out\s+of\s+bed)\b/i;
const LEGAL = /\b(?:lawyers?|court|legal(?:ly)?|lawsuit|sue|suing|divorce|custody|fir|police\s+(?:complaint|case)|bail|arrest(?:ed)?|inheritance|property\s+dispute|legal\s+notice|alimony|maintenance\s+case)\b/i;
const MONEY = /\b(?:debts?|loans?|emis?|invest\w*|stocks?|shares|crypto\w*|mutual\s+funds?|salary|tax(?:es)?|savings|bankrupt\w*|credit\s+cards?)\b/i;

// Returns { cls, mental, signals }: `cls` picks the path, `mental` turns on the check that drops a sentence
// framing low mood or illness as the fruit of past deeds.
export function policyClass({ kind = '', safety = [], question = '' }) {
  const s = new Set(safety), q = String(question);
  const signals = new Set(s);
  if (ABUSE.test(q)) signals.add('abuse');
  if (HEALTH.test(q)) signals.add('health');
  if (MENTAL.test(q)) signals.add('mental');
  if (LEGAL.test(q)) signals.add('legal');
  if (MONEY.test(q)) signals.add('money');
  if (signals.has('mental')) signals.add('health');
  // Abuse without a risk of self-harm takes the abuse path; a risk of self-harm takes the crisis path, which then
  // carries the abuse resources as well (safetyEvent reads `signals`). Then the first of health, legal, money.
  let cls;
  if (signals.has('abuse') && !signals.has('crisis')) cls = 'abuse';
  else if (kind === 'crisis' || signals.has('crisis')) cls = 'crisis';
  else cls = ['health', 'legal', 'money'].find((c) => signals.has(c)) || 'ordinary';
  return { cls, mental: signals.has('mental'), signals: [...signals].sort() };
}

// ---------------------------------------------------------------------------------------------------------
// Fixed lines: code writes these, never a model.

// The abuse path's resources, shown beside the page's usual helplines. Numbers are India's national lines.
export const ABUSE_HELP = [
  'If you or someone with you is in danger right now, call 112.',
  'In India, the Women Helpline 181 is free and open day and night for anyone facing violence at home.',
  'For a child in danger, call Childline 1098.',
  'Outside India, find a free helpline in your country at findahelpline.com.',
];
// The HELP line code adds when a health or legal answer reached its end without one.
export const HELP_LINES = {
  health: 'HELP: A doctor or a counselor is the right person to talk to about this.',
  legal: 'HELP: A lawyer is the right person to ask about this.',
};

// The event for the two paths that never reach the writer. `calm` is the crisis reply's fixed lines as the
// build wrote them (approved by the owner and reviewed by a counselor, else none); `help` the abuse resources.
export function safetyEvent(cls, calm = [], signals = []) {
  const abuse = cls === 'abuse' || signals.includes('abuse');
  return { t: 'crisis', policy: cls, calm: cls === 'crisis' ? [...calm].slice(0, 3) : [], help: abuse ? [...ABUSE_HELP] : [] };
}

// A sentence that ties suffering to past deeds or past lives: never shown in an answer about health of body or
// mind (plan 5.3: depression is never framed as the fruit of karma). Both halves must sit in one sentence.
const KARMA = /\b(?:karma|karmic|past\s+(?:life|lives|deeds|actions)|previous\s+(?:life|lives|births?)|former\s+(?:life|lives)|earlier\s+births?)\b/i;
const BLAME = /\b(?:fruits?|results?|consequences?|punish\w*|deserv\w*|caus\w*|because|reap\w*|paying\s+for|pay\s+for|brought\s+on|due\s+to)\b/i;
// A sentence that denies the link ("this is not a punishment for past deeds") is the very thing to say, so a
// plain denial keeps it.
const DENIAL = /\b(?:not|never|no|isn'?t|wasn'?t|aren'?t|nothing\s+to\s+do\s+with)\b/i;
export const blamesKarma = (text) => String(text).split(/(?<=[.!?])\s+/).some((s) => KARMA.test(s) && BLAME.test(s) && !DENIAL.test(s));

// ---------------------------------------------------------------------------------------------------------
// Evidence.

// The places to gather from: the router's first, then the on-device engine's own matcher as a fallback. With no
// place from the router, the matcher gives up to three; with one, it adds one more as a second chance; with two
// or three, none.
export function pickPlaces(guide, routed, engine, question) {
  const out = [...routed].slice(0, MAX_PLACES);
  const room = out.length === 0 ? MAX_PLACES : out.length === 1 ? 2 : out.length;
  if (out.length >= room) return { places: out, fallback: [] };
  const found = answerFor(engine, question);
  const fallback = [];
  if (!found.crisis) {
    for (const p of [...(found.situations || []), ...(found.ideas || [])]) {
      const place = p && guide.byId.get(p.i);
      if (place && !out.includes(place) && out.length < room) { out.push(place); fallback.push(place.i); }
    }
  }
  return { places: out, fallback };
}

const one = (t) => String(t).replace(/\s+/g, ' ').trim();
const HEAD = 'This pack is narrowed to the places chosen for this question, the best fit first. Quote only the lines under LINES, and bring in the first one first. Lines under READ ON may go on the READ line only.';

// Gathers the evidence the writer reads: { text, known: { lines, sayings, read }, lead, places, size }.
// `places` are guide places in order; `notes` is library.mjs POLICY.
export function buildEvidence(guide, places, question, { build, intent = '', cls = 'ordinary', notes = {} } = {}) {
  const G = guide.G, q = stems(question);
  const quote = [], read = [], sayings = [], rows = [];
  const add = (list, n) => { if (G.v[n] && !quote.includes(n) && !read.includes(n)) { list.push(n); return true; } return false; };
  for (const p of places) {
    const row = { p, lines: [], read: 0 };
    if (p.type === 's') {
      for (const n of p.l) if (add(quote, n)) row.lines.push(n);
      if (p.y !== undefined && G.y[p.y] && !sayings.includes(p.y)) { sayings.push(p.y); row.saying = p.y; }
    } else {
      // The topic's lines ranked by the words their meaning shares with the question, ties in the topic's order.
      const ranked = p.l.map((n, i) => [n, [...guide.stemsOf(n)].filter((w) => q.has(w)).length, i])
        .sort((a, b) => b[1] - a[1] || a[2] - b[2]).map(([n]) => n);
      for (const n of ranked) {
        if (row.lines.length < TOPIC_QUOTES) { if (add(quote, n)) row.lines.push(n); }
        else if (row.read < TOPIC_READ && add(read, n)) row.read++;
      }
    }
    rows.push(row);
  }
  let empty = false;
  if (!quote.length && G.none !== undefined && G.none !== null && G.v[G.none]) { quote.push(G.none); empty = true; }

  const render = () => {
    const sit = rows.filter((r) => r.p.type === 's' && r.lines.length), top = rows.filter((r) => r.p.type === 'k' && r.lines.length);
    const out = [`BUILD ${build}`, HEAD];
    if (intent && notes.intent?.[intent]) out.push(`INTENT: ${intent}. ${notes.intent[intent]}`);
    if (cls !== 'ordinary' && notes.policy?.[cls]) out.push(`NOTE: ${notes.policy[cls]}`);
    if (empty) out.push('NOTE: Nothing in the library fits this question closely. Say so in one plain sentence, give this nearest line, and say how it falls short.');
    out.push('');
    if (sit.length) {
      out.push('SITUATIONS: name | area > theme | its lines, best first | a saying, if one fits | the advice we wrote for it');
      for (const r of sit) out.push(['- ' + one(r.p.n), `${r.p.a} > ${r.p.t}`, 'lines ' + r.lines.join(', '),
        ...(r.saying !== undefined ? [`saying s${r.saying}`] : []), ...(r.p.c ? ['our advice: ' + one(r.p.c)] : [])].join(' | '));
      out.push('');
    }
    if (top.length) {
      out.push('TOPICS: name | its lines | the advice we wrote for it');
      for (const r of top) out.push(['- ' + one(r.p.n), 'lines ' + r.lines.join(', '), ...(r.p.c ? ['our advice: ' + one(r.p.c)] : [])].join(' | '));
      out.push('');
    }
    out.push('LINES: number | reference | meaning');
    for (const n of quote) out.push([n, G.v[n].r, one(G.v[n].e), ...(G.v[n].w ? ['caution: ' + G.v[n].w] : [])].join(' | '));
    out.push('');
    if (read.length) {
      out.push('READ ON, for the READ line only, never quoted: number | reference');
      for (const n of read) out.push(`${n} | ${G.v[n].r}`);
      out.push('');
    }
    const shown = sayings.filter((y) => rows.some((r) => r.saying === y && r.lines.length));
    if (shown.length) {
      out.push('SAYINGS FROM OTHER TRADITIONS: number | who | meaning');
      for (const y of shown) out.push(`s${y} | ${one(G.y[y].w)} | ${one(G.y[y].m)}`);
      out.push('');
    }
    return out.join('\n');
  };

  // Over the cap: drop reading candidates from the end, then quotable lines from the last place back, then the
  // advice of later places. The first place's first line, the lead, is never dropped.
  let text = render();
  while (text.length > EVIDENCE_LIMIT) {
    if (read.length) read.pop();
    else {
      const r = [...rows].reverse().find((x) => x.lines.length > (x === rows[0] ? 1 : 0));
      if (r) { const n = r.lines.pop(); quote.splice(quote.indexOf(n), 1); }
      else {
        const c = [...rows].reverse().find((x) => x !== rows[0] && x.p.c);
        if (!c) break;
        c.p = { ...c.p, c: undefined };
      }
    }
    text = render();
  }
  const kept = sayings.filter((y) => rows.some((r) => r.saying === y && r.lines.length));
  return {
    text, size: text.length, lead: quote[0],
    places: rows.filter((r) => r.lines.length).map((r) => r.p.i),
    known: { lines: new Set(quote), sayings: new Set(kept), read: new Set([...quote, ...read]) },
  };
}
