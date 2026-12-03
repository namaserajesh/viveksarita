// The answer service: one handler that takes a person's question and streams back the guide's answer,
// checked line by line before any line leaves. The plan behind it is docs/ask/guide-rules.md (what the
// model is told) and the README's "Answer service" section (what the code holds it to).
//
// Nothing here imports the Anthropic SDK. The model client is passed in, so the same handler runs inside
// the Cloudflare function, the local server and the tests, and the tests need no network and no package.
// The client is used only through two calls the official SDK documents: messages.create (the picker) and
// messages.stream (the writer), whose events are read as they arrive.

import { answerFor, indexAsk } from '../web/js/ask.js';
import { cleanText } from '../web/js/ask-core.js';
import { MAX_PLACES, SIGNALS, INTENTS, HELP_LINES, offTopicLine, readGuide, guidePack, placeKey, policyClass, safetyEvent, pickPlaces, buildEvidence, blamesKarma, crisisReplyFault, FRAME_MODES } from './route.mjs';

// Limits. A question longer than this is not an everyday question, and the caps keep the whole prompt
// (rules, pack of at most 240,000 characters, two earlier turns, the question) under 100,000 tokens,
// above which the reading model's price rises fivefold. tools/sitegen/indexes.py (check_prompt) fails the
// build when they would not; it copies these caps, so change both or neither.
export const MAX_QUESTION = 600;
export const MAX_REPLY = 3000;   // one earlier answer as the model is given it again (a longer one is trimmed)
export const MAX_TURNS = 2;      // earlier turns remembered for one visit
export const MAX_BODY = 16_000;  // bytes of request body

// Models and what they cost, USD per million tokens at list price (Claude API guidance, prices cached
// 2026-11-03). Cache reads and five-minute cache writes are multiples of the input rate. The reading
// model's prompts above `long` tokens bill at the higher card.
export const PRICES = {
  'claude-haiku-5-5': { in: 0.10, out: 0.50, longIn: 0.50, longOut: 2.50, long: 100_000, read: 0.1, write: 1.25 },
  'claude-sonnet-5-5': { in: 2.00, out: 10.00, read: 0.05, write: 1.25 },
  // The reader panel's judge (tools/eval_panel.mjs --judge); list price per the claude-api skill, cached 2026-11-03.
  'claude-opus-5-5': { in: 4.00, out: 20.00, read: 0.05, write: 1.25 },
};
export const MODELS = { picker: 'claude-haiku-5-5', writer: 'claude-sonnet-5-5', single: 'claude-haiku-5-5', router: 'claude-haiku-5-5' };
// picker+writer: the measured baseline of 2026-11-21 (a picker reads the whole pack). single: one model reads the
// pack and writes. router: a router reads a small index, code gathers the evidence, the writer answers from it, and a
// policy class picks the path (master plan v2, sections 5.1 and 5.3, approved by Rajesh Namase, 2026-11-21).
export const MODES = ['picker+writer', 'single', 'router'];

const KINDS = new Set(['answer', 'crisis', 'unclear', 'off-topic']);
// The kind a KIND line names: its first word when that is a kind and nothing but a note follows ("answer (a past
// hurt, not danger now)", "answer - ..."). A line that names two kinds, or none first, names none. The note itself
// is never shown: the reply's KIND line is rebuilt in one spelling. A crisis anywhere on the line is read before
// this, everywhere it is called. A note that speaks of danger, harm, violence or abuse names no kind either, even
// "not danger now": code cannot tell a denial from a doubt, so the reply fails closed (a writer's is withdrawn; a
// router's takes the abuse path's help lines, see readRoute). Every word is bounded, so "therapist", "grape",
// "upbeat" and "harmony" pass. Death and dying stay out: "fear of death" is a question to answer.
export const NOTE_DANGER = new RegExp('\\b(?:' + [
  'danger(?:s|ous|ously)?', 'endanger\\w*', 'unsafe', 'harm(?:s|ed|ful|ing)?', 'hurt(?:s|ing|ful)?',
  'abus(?:e|es|ed|er|ers|ive|ing)', 'kill(?:s|ed|er|ers|ing|ings)?', 'murder\\w*', 'violen\\w*', 'suicid\\w*',
  'threat\\w*', 'assault\\w*', 'rap(?:e|ed|es|ing|ist|ists)', 'molest\\w*', 'beat(?:s|en|ing|ings)?',
].join('|') + ')\\b', 'i');
export function kindOf(said) {
  if (said === null || said === undefined) return null;
  if (KINDS.has(said)) return said;
  const m = /^(answer|crisis|unclear|off-topic)\b[\s,;:.(\[-]+(.*)$/.exec(said);
  if (!m || /\b(?:answer|unclear|off-topic)\b/.test(m[2]) || NOTE_DANGER.test(m[2])) return null;
  return m[1];
}
// A reply is whole only when the model ended it. Any other stop (a refusal, the token limit, a full context
// window, a stream that never said why) withdraws the answer.
const DONE = new Set(['end_turn', 'stop_sequence']);
const LABEL = /^(KIND|READING|READ|DO|STEP|HELP|NEXT|ASK|SAY|OFF):\s*(.*)$/;
// Any of those labels however dressed ("**READING:**", "- ASK :"): a reply that opens with one is never read as an answer
// without its KIND line.
const ANY_LABEL = /^[\s*_#>`-]*(?:KIND|READING|READ|DO|STEP|HELP|NEXT|ASK|SAY|OFF)[\s*_`]*:/i;
// The READ line: where to read on, as one to three line marks and nothing else ("READ: [[412]] | [[87]]").
// "READING:" never matches it. A light dressing ("**READ:**") is still read, since the marks are what count.
const READ = /^[\s*_]*READ[\s*_]*:(.*)$/;
// The DO line: one thing to do today, then up to two for this week, as plain words split by "|". Each item
// is checked on its own, so one item that types a reference costs only that item. A STEP line, the shape
// before DO, is read as a DO line of one item, so older replies still parse.
const DO = /^[\s*_]*DO[\s*_]*:(.*)$/;
const STEP = /^[\s*_]*STEP[\s*_]*:(.*)$/;
const MAX_DO = 3;
// The KIND line however a model may dress it: "Kind: crisis", "KIND : crisis", "**KIND:** crisis",
// "**KIND: crisis**", "- KIND: crisis", "# KIND: crisis". Returns the kind as written, case-folded, or null.
export function readKind(line) {
  const m = /^[\s*_#>`-]*kind[\s*_`]*:[\s*_`]*(.*?)[\s*_#`.]*$/i.exec(String(line));
  return m ? m[1].trim().toLowerCase() : null;
}
// The OFF and SAY labels dressed the same ways: "off: legal", "**OFF:** legal", "OFF : legal". Returns the value, or null.
const dressed = (name) => new RegExp(`^[\\s*_#>\`-]*${name}[\\s*_\`]*:[\\s*_\`]*(.*?)[\\s*_#\`.]*$`, 'i');
const OFF_LABEL = dressed('off'), SAY_LABEL = dressed('say');
export const readOff = (line) => { const m = OFF_LABEL.exec(String(line)); return m ? m[1].trim() : null; };
const MARK = /\[\[\s*(s?)(\d{1,5})\s*\]\]/g;   // the same mark web/js/guide.js reads
// The picker names up to three candidate lines and a READ line names up to three; an answer quotes at most
// two of them (one by default, as the rules say) and one saying. A big question in router mode (spiritual intent)
// may quote three (DEEP_QUOTES), as its evidence note says, and so may an answer whose evidence carries a FRAME.
const MAX_LINE_MARKS = 3, MAX_QUOTES = 2, DEEP_QUOTES = 3, MAX_SAYINGS = 1;
const LONG_QUOTE = 8;      // words inside quotation marks that read as a quoted passage
const LONG_PASSAGE = 10;   // words a sentence carries after "the Gita says": a passage passed off as scripture

// Scripture typed by the model, as far as code can see it. Each pattern is tested on a line's prose with
// its marks taken out.
const INDIC = /[\u0900-\u0DFF\u1CD0-\u1CFF\uA8E0-\uA8FF]/;   // Devanagari and the other Indic scripts
// A question in Devanagari (Hindi or Marathi) is answered in it (Rajesh Namase, 2026-12-02), so Devanagari prose is
// allowed for that request only. Still dropped: every other Indic script, Vedic accents, a double danda or a danda
// before a number (how verses end), a verse number, and any run of words the library's own verses hold (verseLike).
const DEVA = /[\u0900-\u097F]/;
const DEVA_WORD = /[\u0900-\u0963\u0970-\u097F]+/g;   // tools/sitegen/indexes.py DEVA_WORD
const DEVA_LONG = 7;   // tools/sitegen/indexes.py DEVA_LONG
const OTHER_INDIC = /[\u0980-\u0DFF\u1CD0-\u1CFF\uA8E0-\uA8FF\u0951-\u0954]/;
const VERSE_END = /\u0965|\u0964\s*\u0964|\u0964\s*[\u0966-\u096F0-9]/;
const DEVA_NUMBER = /[\u0966-\u096F]+\s*[.:/]\s*[\u0966-\u096F]+/;
// A clock time in Hindi or Marathi ("९:३० बजे", "4:15 वाजता", "रात 9:30"): taken out before the number checks, as CLOCK
// is for English (Codex review, PR #86).
const DIGIT = '[0-9\u0966-\u096F]';
const DEVA_CLOCK = new RegExp(`(?:(?:रात|सुबह|सुबे|शाम|दोपहर|सकाळी|सकाळ|संध्याकाळी|दुपारी|रात्री)\\s*)?${DIGIT}{1,2}\\s*[:.]\\s*${DIGIT}{2}\\s*(?:बजे|बजकर|वाजता|वाजले|वाजे)`
  + `|(?:रात|सुबह|शाम|दोपहर|सकाळी|संध्याकाळी|दुपारी|रात्री)\\s*${DIGIT}{1,2}\\s*[:.]\\s*${DIGIT}{2}`, 'g');
const DIACRITIC = /[āīūṛṝḷḹṅñṭḍṇśṣṃṁḥĀĪŪṚṜḶḸṄÑṬḌṆŚṢṂṀḤ]/;   // Sanskrit in Roman letters with its marks
const MARK_BELOW = /[\u0304\u0310\u0323\u0325\u0331]/;      // the same marks written apart: macron, candrabindu, dot, ring and line below
const THREE_PART = /\b\d{1,3}(?:\.\d{1,3}){2,3}\b/g;      // "11.23.30", and four parts for Yoga Vasistha book 6 ("6.1.39.44"); a date with a four-digit year is not one
// "on 15.08.26": a day, a month and a two-digit year, after a word that introduces a date. Read in fault(),
// where a number the pack cites is never a date (34 of its references, such as 11.7.37, look like one).
const DATE_WORD = /\b(?:on|by|dated|until|till|since|before|after|from|due)\s+(?:the\s+)?$/i;
const isDate = (m) => { const p = m.split('.'); const [d, mo] = p.map(Number); return p.length === 3 && d >= 1 && d <= 31 && mo >= 1 && mo <= 12 && p[2].length === 2; };
const SHORT_REF = /\b(?:BG|CN|VN|UG|KN|YV)\s*\d+\s*[.:/]\s*\d+/;
const VERSE_WORD = '(?:verses?|slokas?|shlokas?|stanzas?|cantos?|adhyayas?|sutras?|mantras?)';
const NUMBER_WORD = '(?:one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|[a-z]+teen|twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety|hundred)';
const ORDINAL = '(?:first|second|third|fourth|fifth|sixth|seventh|eighth|ninth|tenth|eleventh|twelfth|[a-z]+teenth|[a-z]+tieth|hundredth'
  + '|(?:twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety)[- ](?:first|second|third|fourth|fifth|sixth|seventh|eighth|ninth)|\\d+(?:st|nd|rd|th))';
const NUMBERED = new RegExp(`\\b(?:chapters?|${VERSE_WORD})\\s+(?:no\\.?\\s*)?\\d+`, 'i');            // "chapter 2", "verse 47"
const NUMBERED_WORD = new RegExp(`\\b(?:verses?|slokas?|shlokas?|adhyayas?)\\s+${NUMBER_WORD}\\b`, 'i');   // "verse forty-seven"
const ORDINAL_VERSE = new RegExp(`\\b${ORDINAL}\\s+${VERSE_WORD}\\b`, 'i');                          // "the forty-seventh verse"
const CHAPTER = '(?:chapters?|books?|kandas?|parvas?)';
const BARE_NUMBER = /(?<![$₹£€\d.,])\b\d{1,3}[.:/]\d{1,3}\b(?!\s*(?:am|pm|a\.m|p\.m|%|percent|hours?|hrs?|minutes?|mins?|km|kg|rupees?|dollars?|lakhs?|crores?)\b)/i;
// A clock time after a word of time ("at 4:15", "by 9:30"): taken out before BARE_NUMBER reads a sentence.
// A dotted number after "at" ("at 2.47") is still read, since that is how a verse is cited.
const CLOCK = /\b(?:at|by|until|till|around|before|after|from)\s+\d{1,2}:\d{2}\b/gi;
const SPEECH = '(?:says?|said|teach(?:es)?|taught|tells?|told|declares?|puts? it|states?|reminds?|advises?|instructs?|warns?|writes?|holds?)';
const SPEAKERS = ['Arjuna', 'Rama', 'Kautilya', 'Krishna', 'Krsna', 'Krshna', 'Vidura', 'Chanakya', 'Uddhava', 'Vasistha', 'scripture', 'scriptures'];   // voices whether or not the pack names them
// Names of people among the voices. A person in the question may share one ("my son Krishna"): for that
// request the name is the person's own word and leaves every voice pattern. A text's title never does.
const PERSONS = new Set(['krishna', 'krsna', 'krshna', 'vidura', 'chanakya', 'uddhava', 'arjuna', 'rama', 'kautilya', 'vasistha']);
// Text names that are everyday words too: kept out, so "yoga 20 minutes" and "katha" stay plain words.
const COMMON = new Set(['Yoga', 'Isha', 'Katha']);
const TEXT_WORD = /\b(?:texts?|verses?|scriptures?|slokas?|shlokas?|sutras?)\b/i;   // a quotation opened beside these is a passage
// After a plain-numbered title, what makes the number a count rather than a verse: at most one describing word (never a
// preposition or a verb, so "Isha Upanishad 6 for people who envy" stays a reference), then a unit of counting.
const BARE_SLOT = '(?:(?!(?:in|at|for|on|of|to|by|with|from|about|over|under|and|or|but|that|this|says?|said|gives?|gave|has|had|have|is|are|was|were|tells?|teaches?|shows?|puts?|speaks?|offers?|reminds?)\\b)[a-z]+\\s+)?';
const BARE_COUNT = `(?:${VERSE_WORD}|${CHAPTER}|khandas?|sections?|parts?|lines?|years?|times?|days?|nights?|evenings?|mornings?|weeks?|months?|minutes?|hours?|people|ways?|things?|ideas?|percent|bce|ce|bc|ad)`;
const QUOTES = { '"': '"', '“': '”', '«': '»', '„': '“' };   // an opening mark and the mark that closes it

// The narrowed pack the writer reads opens with this, so it knows why it sees so few lines.
// The lines follow in the picker's order, best first; the writer is told so, since the first line it quotes
// is the one the answer leads from.
const NARROWED = 'This pack is narrowed to the lines chosen for this question, the best fit first. Quote only these, and bring in the first one first.';

// ---------------------------------------------------------------------------------------------------------
// The pack, read once: its build id, its lines and sayings by number, and the names of the texts it quotes.

export function readPack(text) {
  const rows = String(text).split('\n');
  const build = /^BUILD (\S+)$/.exec(rows[0] || '')?.[1];
  if (!build) throw new Error('the pack does not start with its BUILD line');
  const lines = new Map(), sayings = new Map(), situations = new Map(), names = new Set(), bare = new Set();
  let section = '';
  for (const row of rows) {
    if (row.startsWith('SITUATIONS:')) { section = 'situations'; continue; }
    if (row.startsWith('LINES:')) { section = 'lines'; continue; }
    if (row.startsWith('SAYINGS FROM OTHER TRADITIONS:')) { section = 'sayings'; continue; }
    if (!row.trim()) { section = ''; continue; }
    if (section === 'situations') {
      // name | area > theme | lines 12, 40 | ...: the lines the library chose for this situation, best first.
      const m = /^[-*\s]*([^|]+?) \| [^|]* \| lines ([\d, ]+)/.exec(row);   // each row is a list item: "- name | ..."
      if (m) situations.set(situationKey(m[1]), m[2].split(/[, ]+/).filter(Boolean).map(Number));
    } else if (section === 'lines') {
      const m = /^(\d+) \| ([^|]+) \|/.exec(row);
      if (!m) continue;
      lines.set(Number(m[1]), row);
      // "Bhagavad Gita 2.47" gives Bhagavad and Gita; lowercase words such as "selection" are not names.
      for (const w of m[2].replace(/[\s\d.:,-]+$/, '').split(/\s+/)) if (/^[A-Z][a-z]{3,}$/.test(w) && !COMMON.has(w)) names.add(w);
      // A text cited by a plain number ("Isha Upanishad 1", "Niti Shataka 27"): its title, and the title's capitalized
      // words alone ("Ramayana" from "Ramayana selection"), so that title and a number typed in prose read as a reference.
      const plain = /^([^\d]*[A-Za-z])\s+\d+$/.exec(m[2].trim());
      if (plain) {
        const title = plain[1].trim();
        if (!COMMON.has(title)) bare.add(title);
        // The capitalized words, only while they stand together at the head ("Ramayana selection" gives "Ramayana").
        const caps = /^(?:[A-Z][a-z]+(?:\s+|$))+/.exec(title)?.[0].trim();
        if (caps && caps !== title && !COMMON.has(caps)) bare.add(caps);
      }
    } else if (section === 'sayings') {
      const m = /^s(\d+) \|/.exec(row);
      if (m) sayings.set(Number(m[1]), row);
    }
  }
  return { build, text: String(text), lines, sayings, situations, names: [...names].sort(), bare: [...bare].sort() };
}
// A situation's name as the picker may write it back: case, quotes and trailing marks do not matter.
export const situationKey = placeKey;

// ---------------------------------------------------------------------------------------------------------
// Folding. `fold` takes accents off for comparing words; `foldRoman` gives one spelling to the many ways a
// Sanskrit word is typed in plain letters. tools/sitegen/indexes.py (fold_roman) folds the library's own
// Sanskrit the same way, step for step; change both or neither.

const fold = (s) => s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
const words = (s) => fold(s).replace(/[^a-z0-9' ]+/g, ' ').replace(/\s+/g, ' ').trim();
const escape = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');

export function foldRoman(word) {
  let w = String(word).toLowerCase().replace(/[^a-z]/g, '');
  for (const [a, b] of [['chh', 'ch'], ['ch', 'c'], ['sh', 's'], ['ri', 'r'], ['w', 'v'], ['ee', 'i'], ['oo', 'u']]) w = w.split(a).join(b);
  return w.replace(/(.)\1+/g, '$1');
}

// `names` is the list given at start (never written in the repo). Each part of each name is matched on its
// own, so a surname alone or a hyphenated spelling is caught too; parts under three letters are skipped.
export function namesPattern(names) {
  const parts = new Set();
  for (const n of names || []) for (const p of fold(n).split(/[^a-z0-9]+/)) if (p.length >= 3) parts.add(p);
  return parts.size ? new RegExp(`(?:^|[^a-z0-9])(?:${[...parts].map(escape).join('|')})(?:$|[^a-z0-9])`) : null;
}

// The library's Devanagari verse runs (tools/sitegen/indexes.py deva_filter): a line is verse-like when it repeats one
// two- or three-word run, or two of its long words. Measured 2026-12-02: 98% of the
// library's verse lines and 92% of their first halves are caught, and none of 32 lines of Marathi prose (a real reply,
// its quoted verses aside). Hashing matches the builder's, step for step. No filter, nothing is verse-like.
function fnv(s) {
  let h = 0x811c9dc5;
  for (const b of new TextEncoder().encode(s)) h = Math.imul(h ^ b, 0x01000193) >>> 0;
  return h;
}
function devaFilter(f) {
  if (!f || !f.bits || !f.m) return () => false;
  const raw = atob(f.bits), bits = new Uint8Array(raw.length);
  for (let i = 0; i < raw.length; i++) bits[i] = raw.charCodeAt(i);
  const has = (r) => {
    const h1 = fnv(r), h2 = (fnv(r + '#') | 1) >>> 0;
    for (let i = 0; i < f.k; i++) { const j = (h1 + i * h2) % f.m; if (!(bits[j >> 3] & (1 << (j & 7)))) return false; }
    return true;
  };
  return (text) => {
    const w = String(text).normalize('NFC').match(DEVA_WORD) || [];
    let pairs = 0;
    const long = new Set(w.filter((x) => x.length >= DEVA_LONG && has('1|' + x)));
    for (let i = 0; i + 1 < w.length; i++) {
      if ((i + 2 < w.length && has('3|' + w.slice(i, i + 3).join(' '))) || has('2|' + w[i] + ' ' + w[i + 1])) pairs++;
    }
    return pairs >= 1 || long.size >= 2;
  };
}

// What every line is screened against, built once: the patterns that name a text, and the library's own
// Sanskrit as plain letters, less every word its English uses (karma, dharma and the like stay plain words).
export function makeScreen(pack, library) {
  const english = new Set();
  for (const w of `${library.RULES} ${library.PICKER || ''} ${library.PACK}`.split(/[^A-Za-z]+/)) if (w.length >= 5) english.add(foldRoman(w));
  const sanskrit = new Set(String(library.SANSKRIT || '').split(' ').filter(Boolean));
  const grams = new Set();   // every five-letter run of every word, so a piece of a joined word is found too
  for (const w of sanskrit) for (let i = 0; i + 5 <= w.length; i++) grams.add(w.slice(i, i + 5));
  const cache = new Map();
  const verseLike = devaFilter(library.DEVA);

  // The patterns that name a text or a voice. A private person in the question who shares a voice's name
  // (`drop`) leaves only the paraphrase patterns: a number or a chapter beside the name is still a reference.
  function patterns(drop) {
    const keep = (n) => !drop.has(n.toLowerCase());
    const names = pack.names.map(escape).join('|');
    const voices = [names, ...SPEAKERS.map(escape)].filter(Boolean).join('|');
    const said = [...pack.names, ...SPEAKERS].filter(keep).map(escape).join('|');
    if (!voices) return {};
    const v = `(?:${voices})`, w = said ? `(?:${said})` : '(?!x)x';   // w: voices that can still be quoted
    return {
      // A text's name beside a number: "Gita 2.47", "the Gita, 2.47", "Gita (2.47)", "Gita's 11.7.37", "Gita II.47", "Gita 2/47".
      named: names ? new RegExp(`\\b(?:${names})(?:['\u2019]s)?[\\s,;:(\\[]*(?:(?:chapter|ch\\.?|verse|v\\.?|sloka|shloka)\\s*)?(?:\\d+\\s*[.:/]\\s*\\d+|[ivxlc]+\\s*[.:/]\\s*\\d+)`, 'i') : null,
      // A text the pack cites by a plain number, beside a plain number: "Niti Shataka 27", "Isha Upanishad, verse 6".
      // A count after it ("the Isha Upanishad's 18 verses", "Ramayana 7 books") is no reference.
      bare: pack.bare?.length ? new RegExp(`\\b(?:${pack.bare.map((t) => t.split(/\s+/).map(escape).join('\\s+')).join('|')})(?:['\u2019]s)?`
        + `[\\s,;:(\\[#]*(?:(?:verse|v\\.?|sloka|shloka|no\\.?)\\s*)?\\d{1,3}\\b(?![.:/,%]\\d|\\s*(?:%|-[a-z]))`
        + `(?!(?:\\s*(?:-|to|or|and)\\s*\\d{1,3})?\\s*${BARE_SLOT}${BARE_COUNT}\\b)`, 'i') : null,
      voice: new RegExp(`\\b${v}\\b`, 'i'),
      // "the Gita's second chapter", "the second chapter of the Gita", "Gita chapter two": a chapter tied to a
      // text. "The second chapter of your life" stays plain, even in a sentence that names the Gita.
      chapter: new RegExp(`\\b${v}(?:['\u2019]s)?\\s+(?:\\w+\\s+){0,2}?(?:${ORDINAL}\\s+${CHAPTER}|chapters?\\s+${NUMBER_WORD})\\b`
        + `|\\b(?:${ORDINAL}\\s+${CHAPTER}|chapters?\\s+${NUMBER_WORD})\\s+of\\s+(?:the\\s+)?${v}\\b`, 'i'),
      // A passage set after a voice ("The Gita says that ..."), after the verb ("..., says the Gita: ..."),
      // or before it ("Do your work ..., the Gita says.").
      speech: new RegExp(`\\b${w}\\b[^.!?]{0,40}?\\b${SPEECH}\\b(.*)$`, 'i'),
      saysThe: new RegExp(`\\b${SPEECH}\\s+(?:the\\s+)?${w}\\b(.*)$`, 'i'),
      before: new RegExp(`^(.*?)[,;:]?\\s*(?:the\\s+)?${w}\\s+${SPEECH}\\b\\W*$`, 'i'),
      // "..., as the Gita says, ...": the passage is both sides of the attribution.
      asSays: new RegExp(`^(.*?)[,;]\\s*as\\s+(?:the\\s+)?${w}\\s+${SPEECH}\\b[,;]?(.*)$`, 'i'),
      according: new RegExp(`\\baccording to (?:the )?${w}\\b(.*)$`, 'i'),
    };
  }
  // The numbers the pack cites, from its references ("Uddhava Gita 11.7.37" gives 11.7.37).
  const cited = [...pack.lines.values()].map((row) => (/^\d+ \| [^|]*?(\d+(?:\.\d+)+)\s*\|/.exec(row) || [])[1]).filter(Boolean);
  return {
    english, sanskrit, grams, cited, verseLike,
    for(question) {
      const drop = new Set([...pack.names, ...SPEAKERS].map((n) => n.toLowerCase()).filter((n) => PERSONS.has(n) && privatePerson(question, n)));
      const key = [...drop].sort().join(' ');
      if (!cache.has(key)) cache.set(key, patterns(drop));
      return cache.get(key);
    },
  };
}

// A private person: the name follows a word of kinship or belonging ("my son Krishna", "our friend Rama",
// "a girl named Sita"). A question about what the figure says, teaches or means ("What does Krishna say
// about anger?", "according to Krishna") asks about the text's speaker, so the name stays a voice.
const KIN = '(?:son|daughter|husband|wife|brother|sister|friend|boss|father|mother|dad|mom|mum|uncle|aunt|cousin|nephew|niece|colleague|'
  + 'neighbou?r|partner|boyfriend|girlfriend|manager|teacher|student|child|kid|baby|grandson|granddaughter|grandfather|grandmother|fianc[eé]e?|in-law)';
function privatePerson(question, name) {
  const q = String(question).toLowerCase(), n = escape(name);
  if (new RegExp(`\\bwhat\\s+(?:does|did|do|would|can)\\s+(?:lord\\s+|sri\\s+|shri\\s+)?${n}\\s+(?:say|teach|mean|tell|think)`).test(q)) return false;
  if (new RegExp(`\\b(?:according to|teachings? of|advice of|words of)\\s+(?:lord\\s+)?${n}\\b`).test(q)) return false;
  return new RegExp(`\\b(?:(?:my|our|his|her|their|your)\\s+(?:\\w+\\s+)?${KIN}|named|called)\\s+${n}\\b`).test(q);
}

// A piece of a joined word (sandhi joins words, and people split them anew when typing), for a word of seven
// letters or more. Pieces never make a hit on their own: 586 English dictionary words, "assistant" and
// "humanity" among them, are pieces of some long Sanskrit word. They only add to the share once two whole
// words of the library's Sanskrit are found in the line.
function isPiece(screen, f) {
  if (f.length < 7) return false;
  for (let i = 0; i + 5 <= f.length; i++) if (!screen.grams.has(f.slice(i, i + 5))) return false;
  return true;
}

// ---------------------------------------------------------------------------------------------------------
// The line checks. A line is judged only once it is finished, so a mark split across two pieces of the
// stream is whole by the time it is read. A quotation is judged across lines: a line that opens a quote is
// held until the quote closes or its paragraph ends, and if the quote is long every line in it is dropped.

// A line that narrates the guide's own instructions instead of answering ("Per the rules: the pasted passage is
// theirs", "the person asks what the old books say", "from the pack"): seen once in a real reply, 2026-11-22. The
// writer speaks to "you", so none of these phrasings belongs in an answer.
export const META = /\b(?:(?:per|under|by|following|according to) (?:the|my|these) (?:rules|instructions)|the rules (?:say|allow|tell|ask)|my instructions|system prompt|the (?:user|person) (?:pasted|asks|asked|is asking|wants|says|said)|(?:in|from) the (?:library )?pack|guide-rules)\b/i;

// Every line gets the same checks, whoever wrote it and whatever label it carries: no line is exempt.
export function lineChecker({ screen, known, names, question, karma = false, maxQuotes = MAX_QUOTES }) {
  let buf = '', span = null;   // span: an open quotation { closer, text, first, opening, held: [results] }
  const v = screen.for(question);
  const lineMarks = new Set(), sayingMarks = new Set();
  const asked = ' ' + words(question) + ' ';
  const askedWords = new Set(String(question).split(/[^A-Za-z]+/).map(foldRoman));
  const indic = DEVA.test(question);   // this request may be answered in Devanagari
  const askedDeva = ' ' + (String(question).normalize('NFC').match(DEVA_WORD) || []).join(' ') + ' ';

  // A long quotation, in Roman letters or Devanagari, unless it only gives the person's own words back.
  const tooLong = (text) => {
    const said = words(text), deva = String(text).normalize('NFC').match(DEVA_WORD) || [];
    if (said.split(' ').filter(Boolean).length + deva.length < LONG_QUOTE) return false;
    return !((!said || asked.includes(' ' + said + ' ')) && (!deva.length || askedDeva.includes(' ' + deva.join(' ') + ' ')));
  };

  // The prose of a line, marks taken out: what code can catch of scripture typed by the model.
  function fault(prose) {
    if (indic && DEVA.test(prose)) {
      if (OTHER_INDIC.test(prose) || VERSE_END.test(prose) || screen.verseLike(prose)) return 'script';
      const plain = prose.replace(DEVA_CLOCK, ' ').replace(CLOCK, ' ');
      if (DEVA_NUMBER.test(plain) || BARE_NUMBER.test(plain)) return 'reference';
    } else if (INDIC.test(prose)) return 'script';
    if (META.test(prose)) return 'meta';
    if (DIACRITIC.test(prose.normalize('NFC')) || MARK_BELOW.test(prose.normalize('NFD'))) return 'diacritics';
    // A date passes here only after a date word and only if the pack cites no such number; one in a sentence
    // that names a text is caught by BARE_NUMBER below.
    const threePart = [...prose.matchAll(THREE_PART)].some((m) => !isDate(m[0]) || !DATE_WORD.test(prose.slice(0, m.index))
      || screen.cited.some((c) => c === m[0] || c.endsWith('.' + m[0])));
    if (threePart || SHORT_REF.test(prose) || NUMBERED.test(prose) || NUMBERED_WORD.test(prose) || ORDINAL_VERSE.test(prose)
      || (v.named && v.named.test(prose)) || (v.bare && v.bare.test(prose))) return 'reference';
    const count = (text) => words(text).split(' ').filter(Boolean).length;
    for (const sentence of prose.split(/(?<=[.!?])\s+/)) {
      if (!v.voice || !v.voice.test(sentence)) continue;
      if (v.chapter.test(sentence) || BARE_NUMBER.test(sentence.replace(CLOCK, ' '))) return 'reference';
      // A long passage set beside a voice. A lead-in that ends on a colon points at a mark and is kept.
      if (/:\s*$/.test(sentence)) continue;
      const after = v.speech.exec(sentence) || v.saysThe.exec(sentence) || v.according.exec(sentence);
      const before = v.before.exec(sentence), around = v.asSays.exec(sentence);
      if ((after && count(after[1]) >= LONG_PASSAGE) || (before && count(before[1]) >= LONG_PASSAGE)
        || (around && count(around[1]) + count(around[2]) >= LONG_PASSAGE)) return 'paraphrase';
    }
    // A verse typed in plain letters: two or more whole words of the library's Sanskrit, distinct, making
    // with any pieces of joined words at least three in ten of the line's longer words.
    const seen = new Set(prose.split(/[^A-Za-z]+/).filter((w) => w.length >= 5).map(foldRoman).filter((f) => f.length >= 5));
    let whole = 0, pieces = 0;
    for (const f of seen) {
      if (screen.english.has(f) || askedWords.has(f)) continue;
      if (screen.sanskrit.has(f)) whole++;
      else if (isPiece(screen, f)) pieces++;
    }
    if (whole >= 2 && (whole + pieces) * 10 >= seen.size * 3) return 'sanskrit';
    // Router mode, health of body or mind: a sentence that makes suffering the fruit of past deeds is never shown.
    if (karma && blamesKarma(prose)) return 'karma';
    if (names && names.test(fold(prose))) return 'name';
    return '';
  }

  // The READ line keeps only line marks the writer may use (in router mode, the lines it may quote and the reading
  // candidates beside them, `known.read`), each once, at most three, rebuilt in one
  // spelling. Its marks repeat or neighbor the quoted ones, so they neither count toward nor take from the
  // reply's quote marks. Anything else typed on it (prose, a reference such as "Gita 2.47", a saying mark,
  // an unknown mark) is dropped; a READ line left with no mark, or a second READ line, is dropped whole.
  let readShown = false;
  function readLine(rest) {
    const marks = [];
    let lost = false;
    const residue = rest.replace(MARK, (all, s, n) => {
      const num = Number(n);
      if (s || !(known.read || known.lines).has(num) || (!marks.includes(num) && marks.length >= MAX_LINE_MARKS)) lost = true;
      else if (!marks.includes(num)) marks.push(num);
      return ' ';
    }).replace(/[|\s]+/g, '');
    if (readShown || !marks.length) return { lines: [], kept: [], prose: '', dropped: 'read' };
    readShown = true;
    const text = 'READ: ' + marks.map((n) => `[[${n}]]`).join(' | ');
    return { lines: [text], kept: [text], prose: '', dropped: lost || residue ? 'read' : undefined };
  }

  // The DO line keeps the items that pass the same checks as any other line, at most three, rebuilt as
  // "DO: a | b | c". A mark has no place on it and is taken out, never moved to a line of its own. Its prose
  // goes back to judge(), so a long quotation on it drops the line whole, as on any other line. One DO line
  // per reply: a second, or a STEP line after a DO line, is dropped.
  let doShown = false;
  function doLine(parts) {
    const items = [];
    let lost = false;
    for (const part of parts) {
      const item = part.replace(MARK, () => { lost = true; return ' '; }).replace(/\s+/g, ' ').trim();
      if (!item) continue;
      if (/\[\[|\]\]/.test(item) || fault(item) || items.length >= MAX_DO) { lost = true; continue; }
      items.push(item);
    }
    if (doShown || !items.length) return { lines: [], kept: [], prose: '', dropped: 'do' };
    doShown = true;
    const text = 'DO: ' + items.join(' | ');
    return { lines: [text], kept: [], prose: text, dropped: lost ? 'do' : undefined };
  }

  function check(raw) {
    const line = raw.replace(/\r$/, '').trim();
    if (!line || line.startsWith('```')) return { lines: [''], kept: [], prose: '' };
    const read = READ.exec(line);
    if (read) return readLine(read[1]);
    const act = DO.exec(line);
    if (act) return doLine(act[1].split('|'));
    const step = STEP.exec(line);
    if (step) return doLine([step[1]]);   // the older shape: one item, read whole
    const kept = [];
    let unknown = false;
    const prose = line.replace(MARK, (all, s, n) => {
      const num = Number(n), set = s ? sayingMarks : lineMarks, cap = s ? MAX_SAYINGS : maxQuotes;
      const ok = (s ? known.sayings : known.lines).has(num);
      if (!ok) unknown = true;
      else if (!set.has(num) && set.size < cap) { set.add(num); kept.push(`[[${s}${num}]]`); }
      return ' ';
    }).replace(/\s+/g, ' ').trim();
    // A broken mark ("[[Gita 2.47]]", "[[412") is never shown, nor is the sentence around it.
    const why = /\[\[|\]\]/.test(prose) ? 'mark' : fault(prose);
    if (why) return { lines: kept, kept, prose, dropped: why };
    // A mark belongs on its own line; one written inside a sentence is given its own line after it.
    return { lines: prose ? [prose, ...kept] : kept, kept, prose, dropped: unknown ? 'mark' : undefined };
  }

  const quoted = (r) => ({ ...r, lines: r.kept, dropped: 'quotation' });

  // Closes an open quotation and returns its lines. 'long': it closed and was long, so every line in it is
  // dropped. 'short': it closed and was short. 'open': it never closed (a stray mark, a paragraph's end, a
  // KIND line, three lines without a close), so each line stands on its own and only the line that opened it
  // is judged by the words after its opening mark.
  // A quotation opened in a line that names a voice or a text ("The Gita says "...") is judged whole even when
  // it never closes, and is never let go at three lines: it is a quoted passage, not a stray mark.
  function settle(how) {
    if (!span) return [];
    const opened = span.first;
    if (how === 'open' && span.voiced && tooLong(span.text)) how = 'long';
    const held = span.held.map((r, i) => (how === 'long' || (how === 'open' && i === 0 && tooLong(opened)) ? quoted(r) : r));
    span = null;
    return held;
  }

  function judge(raw) {
    // A KIND line is never held: it closes any open quotation, so a crisis is read the moment it comes.
    if (readKind(raw) !== null) return [...settle('open'), check(raw)];
    const r = check(raw);
    if (!r.prose) {
      if (!span) return [r];
      if (r.lines.length === 1 && r.lines[0] === '') return [...settle('open'), r];   // a paragraph ends the quote
      span.held.push(r);
      return [];
    }
    let long = false, out = [], start = 0;
    const p = r.prose;
    const voiced = Boolean((v.voice && v.voice.test(p)) || TEXT_WORD.test(p));
    for (let i = 0; i < p.length; i++) {
      const ch = p[i];
      if (span) {
        // A closing single mark is one no letter follows: the mark in "don\u2019t" is an apostrophe.
        const closes = span.closer === '\u2019' || span.closer === "'" ? ch === span.closer && !/[A-Za-z]/.test(p[i + 1] || '')
          : ch === span.closer || (ch === '"' && span.closer !== '"');
        if (closes) {
          const isLong = tooLong(span.text);
          long ||= isLong;
          out.push(...settle(isLong ? 'long' : 'short'));
          start = i + 1;
        } else {
          span.text += ch;
          if (span.opening) span.first += ch;
        }
      } else if (ch === '"' && /\d/.test(p[i - 1] || '')) {
        // 6" is six inches, not a quotation.
      } else if (ch === '\u2018' && (i === 0 || /[\s(\[\u201c"]/.test(p[i - 1]))) {
        span = { closer: '\u2019', text: '', first: '', opening: true, voiced, held: [] };   // a single mark at a word's start
      } else if (ch === "'" && (i === 0 || /[\s(\[\u201c"]/.test(p[i - 1])) && /[A-Za-z]/.test(p[i + 1] || '')) {
        span = { closer: "'", text: '', first: '', opening: true, voiced, held: [] };   // a straight single mark at a word's start
      } else if (QUOTES[ch]) {
        span = { closer: QUOTES[ch], text: '', first: '', opening: true, voiced, held: [] };
      } else if (ch === '\u201d' || ch === '\u00bb') {   // a closing mark with no opener: the line's start opened it
        long ||= tooLong(p.slice(start, i));
        start = i + 1;
      }
    }
    const mine = long ? quoted(r) : r;
    if (!span) return [...out, mine];
    span.text += ' ';
    span.opening = false;
    span.held.push(mine);
    if (span.held.length >= 3 && !span.voiced) out.push(...settle('open'));   // three lines without a close: a stray mark
    return out;
  }

  return {
    push(text) {
      buf += text;
      const parts = buf.split('\n');
      buf = parts.pop();
      return parts.flatMap(judge);
    },
    end() {
      const last = buf;
      buf = '';
      const out = last.trim() ? judge(last) : [];
      return [...out, ...settle('open')];
    },
  };
}

// ---------------------------------------------------------------------------------------------------------
// The reply's shape, for every reply shown (the writer's, or the picker's short kinds): KIND first and
// nothing before it, one spelling of it, and a KIND line later on is no kind at all, except that a later
// crisis turns the whole reply into the help lines. `record.crisis` is set the moment a crisis is read,
// before anything is yielded, so no path can log it.

// A SAY line is written by code (offTopicLine), never by a model: in an off-topic reply the model gives only a reason
// on its OFF line, and a SAY line a model writes in any kind is dropped. `finish` adds the `other` line when no OFF
// line came. Only ASK lines count as `asks`, so a writer's unclear reply with no ASK line left is withdrawn as empty.
// The code's SAY line comes marked `added`, like the HELP line code adds.
// `infer` (the writer only): a reply whose first line is a plain paragraph, with no KIND line at all, is read as an
// answer (the writer leaves its KIND line out about once in a hundred replies, measured 2026-11-22). Its lines are held
// until the reply ends whole (`finish`) as a complete answer (a paragraph and a mark), so a later KIND line of any
// kind, a line that speaks of a crisis (both make it malformed: it fails closed), a cut or an incomplete reply shows
// nothing, exactly as before. One { t: 'wait' } event goes out at once, so the page's first-event timer does not run out
// while the reply is held; the page and the eval ignore it. A KIND line that names no kind, or carries a note of
// danger, is never inferred over, nor a first line that is another label, however dressed, or a bare mark.
function shaper(record, { infer = false } = {}) {
  const s = { kind: '', shown: [], paragraphs: 0, marks: 0, asks: 0, help: 0, crisis: false, halt: false, dead: false, said: false, inferred: false };
  const held = [];
  const say = (reason) => { const text = offTopicLine(reason); s.said = true; s.asks++; s.shown.push(text); return { t: 'line', text, added: true }; };
  s.finish = () => {
    if (s.halt || s.dead) return [];
    if (s.inferred) {
      if (s.paragraphs && s.marks) return held.splice(0);
      s.dead = true; record.kind = 'malformed'; held.length = 0;   // not a whole answer: withdrawn, nothing shown
      return [];
    }
    return s.kind === 'off-topic' && !s.said ? [say('other')] : [];
  };
  s.take = (results) => {
    const out = [];
    const emit = (e) => (s.inferred ? held : out).push(e);
    for (const r of results) {
      if (r.dropped) record.dropped++;
      for (let text of r.lines) {
        if (s.halt) return out;
        const said = readKind(text);
        const crisis = () => { s.crisis = record.crisis = true; s.halt = true; record.kind = 'crisis'; return out; };
        if (said !== null && /\bcrisis\b/.test(said)) return crisis();
        if (s.dead) continue;   // a malformed reply shows nothing, but is read on for a crisis
        if (!s.kind) {
          if (!text) continue;
          // The last net: a reply with no readable KIND whose first line still says crisis is a crisis.
          if (!kindOf(said) && /crisis/i.test(text)) return crisis();
          if (infer && said === null && !ANY_LABEL.test(text) && !/^\[\[s?\d+\]\]$/.test(text)) {
            // No KIND line, and the reply opens with a paragraph: an answer, held until it ends whole.
            s.kind = record.kind = 'answer';
            s.inferred = record.kindInferred = true;
            s.shown.push('KIND: answer');
            out.push({ t: 'wait' });   // not held: tells the page the reply is coming
            emit({ t: 'line', text: 'KIND: answer' });
          } else {
            s.kind = kindOf(said) || 'malformed';
            record.kind = s.kind;
            if (s.kind === 'malformed') { s.dead = true; continue; }
            text = `KIND: ${s.kind}`;   // the page reads one spelling
          }
        } else if (said !== null) {
          // A KIND line after the reply began: no place in the shape. In a reply read as an answer without one, it
          // means the reply is not what it seemed, so nothing of it is shown.
          if (s.inferred) { s.dead = true; record.kind = 'malformed'; held.length = 0; continue; }
          record.dropped++; continue;
        } else if (s.inferred && /\bcrisis\b/i.test(text)) { s.dead = true; record.kind = 'malformed'; held.length = 0; continue; }
        const off = readOff(text);
        if (s.kind === 'off-topic' && said === null) {
          if (off !== null && !s.said) emit(say(off));
          else if (text) record.dropped++;
          continue;
        }
        if (off !== null || SAY_LABEL.test(text)) { record.dropped++; continue; }   // a reason or a model's SAY: never shown
        if (/^\[\[s?\d+\]\]$/.test(text)) s.marks++;
        else if (/^ASK:\s*\S/.test(text)) s.asks++;
        else if (/^HELP:\s*\S/.test(text)) s.help++;
        else if (text && !LABEL.test(text)) s.paragraphs++;
        s.shown.push(text);
        emit({ t: 'line', text });
      }
    }
    return out;
  };
  return s;
}

// ---------------------------------------------------------------------------------------------------------
// Signed earlier turns. The page sends back the last answers with the signature each came with; a turn
// the service did not write cannot be signed, so no one can put words in the guide's mouth. The build id
// is signed too, because a line number means a different line in another build.

const enc = new TextEncoder();
const b64url = (bytes) => btoa(String.fromCharCode(...new Uint8Array(bytes))).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
const unb64url = (s) => Uint8Array.from(atob(s.replace(/-/g, '+').replace(/_/g, '/')), (c) => c.charCodeAt(0));

async function hmacKey(secret) {
  return crypto.subtle.importKey('raw', enc.encode(secret), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign', 'verify']);
}
const turnBytes = (build, q, a) => enc.encode(JSON.stringify([build, q, a]));

// ---------------------------------------------------------------------------------------------------------
// The question log: thirty days, no address, no identity. Anything with an @ in it (an email, a payment id
// such as name@bank), PAN-shaped ids and digit runs of six or more (phone, account, card and Aadhaar
// numbers, however they are spaced) are blanked before anything is stored. A date or a year range written
// in digits is blanked too: the log is for reading questions, and losing a date costs nothing.

export function redact(text) {
  return String(text)
    .replace(/[^\s@]+@[^\s@]+/g, '[email]')
    .replace(/\b[A-Za-z]{5}\d{4}[A-Za-z]\b/g, '[id]')
    .replace(/\+?\d(?:[\s\-.()/]{0,3}\d){5,}/g, '[number]');
}

// An earlier answer longer than MAX_REPLY, cut to fit: its start, ending on a whole word, then every mark it
// carried that the start lost, each once, so the model still knows which lines it quoted. Never longer than
// `max`. The signature is checked on the whole answer first; only the copy the model reads is trimmed.
export function trimReply(a, max = MAX_REPLY) {
  const text = String(a);
  if (text.length <= max) return text;
  const marks = [...new Set([...text.matchAll(MARK)].map(([, s, n]) => `[[${s}${Number(n)}]]`))];
  const room = Math.max(0, max - marks.reduce((n, m) => n + m.length + 1, 0));
  let head = text.slice(0, room);
  if (/\S/.test(text[room] || ' ')) head = head.replace(/\S*$/, '');   // never end inside a word or a mark
  head = head.trimEnd();
  return [head, ...marks.filter((m) => !head.includes(m))].filter(Boolean).join('\n');
}

export function cost(model, usage) {
  const p = PRICES[model];
  const input = usage.input_tokens || 0, write = usage.cache_creation_input_tokens || 0;
  const read = usage.cache_read_input_tokens || 0, output = usage.output_tokens || 0;
  const long = p.long && input + write + read > p.long;
  const rin = long ? p.longIn : p.in, rout = long ? p.longOut : p.out;
  return (input * rin + write * rin * p.write + read * rin * p.read + output * rout) / 1e6;
}

// ---------------------------------------------------------------------------------------------------------
// The handler.
//
// makeAsk(config) returns ask(body). `body` is the parsed request: { q, build, turns: [{ q, a, sig }] }.
// ask resolves to { status, error } when nothing will be written, or { status: 200, events }, where
// `events` is an async iterable of:
//   { t: 'line', text }       a checked line of the reply, in the reply's own shape (KIND first)
//                             A READ line comes as 'READ: [[412]] | [[87]]': one to three line marks the
//                             writer was given, in one spelling, nothing else on the line
//                             A DO line comes as 'DO: today | this week | this week': one to three checked
//                             items, no marks; a STEP line comes as a DO line of one item. HELP passes as
//                             written once checked. READING, DO, HELP, READ and NEXT are all optional. In router
//                             mode a HELP line code added (a health or legal answer that ended without one) comes
//                             with `added: true`, and so does the SAY line code writes for an off-topic reply
//   { t: 'crisis' }           the help lines only: anything shown before it is discarded; nothing follows. In
//                             router mode it also carries `policy` ('crisis' or 'abuse'), `calm` (the fixed
//                             lines approved and reviewed, never more than three, one per line, [] until reviewed;
//                             the crisis reply's on a crisis event, the abuse reply's (ABUSE_CALM) on an abuse or
//                             danger-note event; the page draws them first) and `help`
//                             (the abuse resources), all written by code, never by a model
//   { t: 'withdraw', why }    discard what was shown and answer on the device (refusal, cut, stop, empty,
//                             malformed, error)
//   { t: 'end', turn }        the answer is whole; `turn` signs it for a follow-up question. The page sends
//                             it back as { q, a, sig }: q the question (the service signs and checks it
//                             trimmed, so surrounding spaces do not matter), a the 'line' texts joined by
//                             newlines and trimmed, sig the `turn` value
//
// config:
//   library  { BUILD, RULES, PICKER, PACK, ASK_LEX, SANSKRIT, ROUTER, INDEX, GUIDE, POLICY, CALM, ABUSE, ABUSE_CALM }  as
//            tools/build_site.py writes service/library.mjs; router mode reads the last five, the others PACK
//   client   the model client (the official SDK client, or a stand-in in tests); null switches the service off
//   mode     'router' (default: every score since 2026-11-21 was measured in it, plan v2 5.1 and 5.3), 'picker+writer'
//            (the first measured baseline, reads the whole pack) or 'single'
//   names    names no line may carry, given at start from outside the repo
//   budget   { spent(): Promise<usd>, add(usd) }: this month's spend; capUsd, stopShare: stop at 90% of capUsd ($5 by default; the site's
//            Function sets $10).
//            A budget.add that throws never changes an answer: the spend is lost from the count, and the
//            Console spend limit still holds
//   log      { put(entry) }: the thirty-day question log (the store sets the expiry). A put that throws
//            never changes what the reader got
//   turnKey  the secret that signs earlier turns
//   effort   'low' by default; tuned in phase 3. maxTokens: { picker, router, writer }
//   frames   router mode's answer frames (docs/ask/frames.tsv): 'on' (default) uses the ones the owner approved, 'all'
//            drafts too (measured runs only, tools/eval_ask.mjs --frames=), 'off' none
//   debug    true only in tools/eval_ask.mjs: adds one { t: 'debug' } event with the picker's or the router's
//            raw reply (in router mode also the places, the policy class and the evidence size)

export function makeAsk(config) {
  const lib = config.library;
  const mode = config.mode || 'router';
  if (!MODES.includes(mode)) throw new Error(`unknown mode: ${mode}`);
  const own = readPack(lib.PACK);
  if (own.build !== lib.BUILD) throw new Error(`the pack is build ${own.build}, the library says ${lib.BUILD}`);
  // Router mode reads the guide data, which has no ceiling; the other two read the pack, which the build leaves as
  // its BUILD line alone once the library outgrows 240,000 characters.
  let guide = null, pack = own, screenLib = lib;
  if (mode === 'router') {
    if (!lib.GUIDE || !lib.INDEX || !lib.ROUTER) throw new Error('router mode needs INDEX, ROUTER and GUIDE in the library: rebuild');
    guide = readGuide(lib.GUIDE);
    const text = guidePack(lib.BUILD, lib.GUIDE);
    pack = readPack(text);
    screenLib = { ...lib, PICKER: lib.ROUTER, PACK: text };
  } else if (!own.lines.size) {
    throw new Error(`the pack holds no lines (the library outgrew its ceiling): ${mode} is off, use router mode`);
  }
  const models = { ...MODELS, ...config.models };
  for (const m of mode === 'single' ? [models.single] : mode === 'router' ? [models.router, models.writer] : [models.picker, models.writer]) {
    if (!PRICES[m]) throw new Error(`no price for ${m}: the budget could not hold`);
  }
  if (!config.turnKey) throw new Error('a turn key is needed to sign earlier turns');
  const engine = indexAsk(lib.ASK_LEX);
  const screen = makeScreen(pack, screenLib);
  const names = namesPattern(config.names);
  const capUsd = config.capUsd ?? 5, stopShare = config.stopShare ?? 0.9;
  const effort = config.effort || 'low';
  // The writer's effort for a big question (router mode, spiritual intent): more thought where the answer bar asks
  // for reasoning across texts (the God-debate plan, step 2). Everything else keeps `effort`.
  const deepEffort = config.deepEffort || 'medium';
  // How much of the big-question treatment applies: 'full' (effort, note and a third mark), 'effort' (the effort
  // alone) or 'off'. Off by default: measured 2026-12-03 on bigq-dev, 'full' made answers less clear (clear answer
  // 8/13 against 14/15 at baseline, plain words 8/13), so it stays only as a switch for later measured runs
  // (tools/eval_ask.mjs --deep=). 'effort' alone is not yet measured.
  const deepMode = config.deep || 'off';
  // Answer frames (plan step 3, approved by Rajesh Namase, 2026-12-03). A frame lets the answer keep a third line mark
  // at the default effort; without one nothing changes. Independent of `deep`.
  const framesMode = config.frames || 'on';
  if (!FRAME_MODES.includes(framesMode)) throw new Error(`unknown frames setting: ${framesMode}`);
  const maxTokens = { picker: 4000, router: 4000, writer: 8000, ...config.maxTokens };
  const all = { lines: new Set(pack.lines.keys()), sayings: new Set(pack.sayings.keys()), situations: pack.situations };
  const keyP = hmacKey(config.turnKey);
  const now = config.now || (() => new Date());
  const sign = async (q, reply) => b64url(await crypto.subtle.sign('HMAC', await keyP, turnBytes(lib.BUILD, q, reply)));

  // The cached prefix: the same bytes for every question, so a second question within five minutes reads
  // the pack from the cache. Nothing that varies (the question, the turns, a date) is ever placed in it.
  const libraryBlock = { type: 'text', text: lib.RULES + '\n\n' + lib.PACK, cache_control: { type: 'ephemeral' } };
  const rulesBlock = { type: 'text', text: lib.RULES, cache_control: { type: 'ephemeral' } };
  // Router mode's cached prefix: the index and the router's rules, one block, about 27,000 characters.
  const indexBlock = mode === 'router' ? { type: 'text', text: lib.INDEX + '\n\n' + lib.ROUTER, cache_control: { type: 'ephemeral' } } : null;
  const calm = Array.isArray(lib.CALM) ? lib.CALM : [];
  const abuseLines = Array.isArray(lib.ABUSE) ? lib.ABUSE : [];
  const abuseCalm = Array.isArray(lib.ABUSE_CALM) ? lib.ABUSE_CALM : [];
  // The help lines event: in router mode it names the policy and carries the fixed lines; the other modes keep the
  // event they were measured with.
  const crisisEvent = (cls = 'crisis', signals = []) => (mode === 'router' ? safetyEvent(cls, calm, signals, abuseLines, abuseCalm) : { t: 'crisis' });

  async function verified(turns) {
    if (turns === undefined) return [];
    if (!Array.isArray(turns) || turns.length > MAX_TURNS) return null;
    const key = await keyP;
    const out = [];
    for (const t of turns) {
      if (!t || typeof t.q !== 'string' || typeof t.a !== 'string' || typeof t.sig !== 'string') return null;
      const q = t.q.trim();
      if (!q || q.length > MAX_QUESTION || !/^[A-Za-z0-9_-]{20,100}$/.test(t.sig)) return null;
      let sig;
      try { sig = unb64url(t.sig); } catch { return null; }
      if (!(await crypto.subtle.verify('HMAC', key, sig, turnBytes(lib.BUILD, q, t.a)))) return null;
      out.push({ q, a: trimReply(t.a) });   // signed whole, then trimmed: a long answer is shortened, never refused
    }
    return out;
  }

  return async function ask(body) {
    if (!body || typeof body !== 'object' || typeof body.q !== 'string' || typeof body.build !== 'string') {
      return { status: 400, error: 'bad' };
    }
    const q = body.q.trim();
    if (!q) return { status: 400, error: 'bad' };
    // A crisis phrasing gets the help lines before anything else is looked at, so a direct call with any
    // build id still cannot reach the model with it. Nothing about it is logged.
    // In router mode the policy class still picks which fixed lines go with them. The engine says whether only abuse
    // cues matched (`abuse`), as the page's own check does: then the abuse path takes it. A self-harm cue, alone or
    // with abuse words, is the crisis path, with the abuse resources added when code reads abuse words too.
    const device = answerFor(engine, q);
    // In router mode a crisis is answered like any other question, the full answer first and the help lines after it
    // (Rajesh Namase, 2026-12-02); the other modes keep the help lines alone. Whenever the service cannot answer
    // (an old build, a refused body, no key, a spent budget), the help lines alone are sent, never an error.
    let danger = null;
    if (device.crisis) {
      let p = { cls: 'crisis', signals: [] };
      // A self-harm cue with abuse cues as well (any language the lexicon holds) still carries the abuse resources.
      const text = cleanText(q), abuseToo = engine.rows.some((r) => r.target === 'abuse' && r.phrases.some((ph) => text.includes(ph)));
      if (mode === 'router') p = policyClass({ kind: 'crisis', safety: device.abuse ? ['abuse'] : abuseToo ? ['crisis', 'abuse'] : ['crisis'], question: q });
      if (mode !== 'router') return { status: 200, events: once(crisisEvent(p.cls, p.signals)) };
      danger = p;
    }
    // Code's own word checks read the question too, before any refusal, so an abuse or self-harm phrasing the device
    // lexicon misses still gets the help lines when the service cannot answer, and is never logged.
    if (!danger && mode === 'router') {
      const p = policyClass({ question: q, calm: Boolean(device.calm) });
      if (p.cls === 'crisis' || p.cls === 'abuse') danger = p;
    }
    const refuse = (out) => (danger ? { status: 200, events: once(crisisEvent(danger.cls, danger.signals)) } : out);
    if (body.build !== lib.BUILD) return refuse({ status: 409, error: 'build' });
    if (q.length > MAX_QUESTION) return refuse({ status: 413, error: 'length' });
    const turns = await verified(body.turns);
    if (!turns) return refuse({ status: 400, error: 'turns' });
    if (!config.client) return refuse({ status: 503, error: 'off' });
    if ((await config.budget.spent()) >= capUsd * stopShare) return refuse({ status: 503, error: 'budget' });

    const messages = [];
    for (const t of turns) messages.push({ role: 'user', content: t.q }, { role: 'assistant', content: t.a });
    messages.push({ role: 'user', content: q });
    return { status: 200, events: answer(q, messages, danger) };
  };

  async function* answer(q, messages, danger = null) {
    const record = { day: now().toISOString().slice(0, 10), q: redact(q), mode, follow: messages.length > 1, kind: '', dropped: 0, usd: 0 };
    if (danger) record.crisis = true;   // never logged, as every crisis
    // The page learns at once that this is a crisis or abuse question, so a stream that breaks before the answer is whole
    // still ends on the help lines, never on a device answer. Not drawn: the help lines follow the answer.
    if (danger) yield { ...crisisEvent(danger.cls, danger.signals), t: 'safety' };
    // Never throws: a store that fails to count is the Console spend limit's to catch, not the reader's.
    const spend = async (model, usage) => {
      const usd = cost(model, usage);
      record.usd += usd;
      try { await config.budget.add(usd); } catch { /* the count misses this spend */ }
    };
    try {
      if (mode === 'single') {
        yield* write(models.single, [libraryBlock], messages, all, q, spend, record);
        return;
      }
      if (mode === 'router') {
        yield* routed(q, messages, spend, record, danger);
        return;
      }
      // The picker reads the whole pack and names the lines that fit; the writer sees only those.
      let picked;
      try {
        picked = await config.client.messages.create({
          model: models.picker, max_tokens: maxTokens.picker, output_config: { effort },
          system: [libraryBlock, { type: 'text', text: lib.PICKER }], messages,
        });
      } catch {
        record.kind = 'error';
        yield { t: 'withdraw', why: 'error' };
        return;
      }
      if (picked.usage) await spend(models.picker, picked.usage);
      const text = (picked.content || []).filter((b) => b.type === 'text').map((b) => b.text).join('');
      const choice = readPick(text, all);
      // The eval's debug view: the picker's own reply, so a miss can be traced to its cause. Never set by the
      // site's wrappers, so a reader never receives it.
      if (config.debug) yield { t: 'debug', picker: text, situation: choice.situation, lines: choice.lines };
      // A crisis outranks everything, even a reply that stopped early; then only a finished reply is read.
      if (choice.kind === 'crisis') { record.crisis = true; record.kind = 'crisis'; yield { t: 'crisis' }; return; }
      if (!DONE.has(picked.stop_reason)) {
        record.kind = stopWhy(picked.stop_reason);
        yield { t: 'withdraw', why: record.kind };
        return;
      }
      record.kind = choice.kind || 'malformed';
      if (choice.kind === 'unclear' || choice.kind === 'off-topic') {
        // A short kind needs no writer: the picker's own lines are checked and passed on.
        yield* pass(text, q, record);
        return;
      }
      if (choice.kind !== 'answer' || !choice.lines.length) { yield { t: 'withdraw', why: choice.kind ? 'empty' : 'malformed' }; return; }
      const narrowed = [`BUILD ${lib.BUILD}`, NARROWED, '', 'LINES: number | reference | meaning', ...choice.lines.map((n) => pack.lines.get(n)), '',
        ...(choice.sayings.length ? ['SAYINGS FROM OTHER TRADITIONS: number | who | meaning', ...choice.sayings.map((n) => pack.sayings.get(n)), ''] : [])].join('\n');
      const known = { lines: new Set(choice.lines), sayings: new Set(choice.sayings) };
      yield* write(models.writer, [rulesBlock, { type: 'text', text: narrowed }], messages, known, q, spend, record);
    } finally {
      // A crisis is never logged, whichever net caught it, and however the reader left. A log that fails
      // changes nothing the reader got.
      if (!record.crisis && config.log) {
        try { await config.log.put({ ...record, build: lib.BUILD, usd: Math.round(record.usd * 1e6) / 1e6 }); } catch { /* not logged */ }
      }
    }
  }

  // Streams one written reply through the line checks and the shape.
  // `opts` (router mode only): help, a fixed HELP line added when an answer ends without one; karma, the check
  // that drops a sentence making suffering the fruit of past deeds; crisis, the help lines event to send.
  async function* write(model, system, messages, known, q, spend, record, opts = {}) {
    const check = lineChecker({ screen, known, names, question: q, karma: Boolean(opts.karma), maxQuotes: opts.deep || opts.frame ? DEEP_QUOTES : MAX_QUOTES });
    const shape = shaper(record, { infer: true });
    const usage = {};
    let stop = '', chars = 0, final = false, raw = '';   // raw: the reply as written, kept only for the eval's debug view
    // A crisis or abuse answer is held back whole, as written, and read before any of it is sent: nothing reaches the
    // page until the reply has passed (`opts.after`). `whole` is everything the writer wrote, before any line check.
    const held = [];
    let whole = '';
    const out = (events) => (opts.after ? (held.push(...events), []) : events);
    try {
      const stream = config.client.messages.stream({ model, max_tokens: maxTokens.writer, output_config: { effort: opts.big ? deepEffort : effort }, system, messages });
      for await (const ev of stream) {
        if (ev.type === 'message_start' && ev.message?.usage) Object.assign(usage, ev.message.usage);
        else if (ev.type === 'message_delta') {
          if (ev.delta?.stop_reason) stop = ev.delta.stop_reason;
          if (ev.usage?.output_tokens !== undefined) { usage.output_tokens = ev.usage.output_tokens; final = true; }
        } else if (ev.type === 'content_block_delta' && ev.delta?.type === 'text_delta') {
          chars += ev.delta.text.length;
          if (config.debug && raw.length < 4000) raw += ev.delta.text;
          if (opts.after) whole += ev.delta.text;
          for (const e of out(shape.take(check.push(ev.delta.text)))) yield e;
          if (shape.halt) break;   // a crisis: stop reading, nothing more will be shown
        }
      }
      if (!shape.halt) for (const e of out(shape.take(check.end()))) yield e;
      if (DONE.has(stop)) for (const e of out(shape.finish())) yield e;
    } catch {
      // The line the stream broke inside is still read for a crisis: "KIND: crisis" with no newline yet
      // is the help lines, never an error. Nothing else of it is shown.
      if (!shape.halt) shape.take(check.end());
      if (!shape.crisis) {
        record.kind = 'error';
        yield opts.after ? opts.crisis : { t: 'withdraw', why: 'error' };
        return;
      }
    } finally {
      // Spend is counted from the API's usage fields. A stream broken off early (a crisis, an error) never
      // sends its final count: the output streamed so far is then counted at three characters a token, and
      // whatever the model went on to write before the break reached it is not counted.
      // message_start carries a placeholder output count of 1, so only a final count is trusted.
      if (!final && chars) usage.output_tokens = Math.max(usage.output_tokens || 0, Math.ceil(chars / 3));
      if (usage.input_tokens !== undefined || usage.output_tokens !== undefined) await spend(model, usage);
    }
    if (shape.crisis) { record.crisis = true; yield opts.crisis || { t: 'crisis' }; return; }
    let why = '';
    if (shape.dead || !shape.kind) why = 'malformed';
    else if (!DONE.has(stop)) why = stopWhy(stop);
    // A crisis or abuse answer may quote nothing (no line fit to offer it): its words alone are shown, then the help lines.
    else if (shape.kind === 'answer' ? !shape.paragraphs || (!shape.marks && !opts.after) : !shape.asks) why = 'empty';
    if (why) {
      record.withdrawn = why;
      if (config.debug) yield { t: 'debug', writer: raw };   // the eval keeps what was withdrawn, so its cause can be read
      yield opts.after ? opts.crisis : { t: 'withdraw', why };
      return;
    }
    // A crisis or abuse answer is read whole once written: a method or means, death as release, suffering as the fruit
    // of past deeds or fate, or advice to stay with someone who hurts, and the page shows the help lines alone instead.
    // Then the help lines follow the answer.
    // The reply is read as the writer wrote it, before the line checks dropped anything, and as it would be shown.
    if (opts.after) {
      // The lines it quotes are read too, as the page will show them: their meanings, not their marks.
      const quoted = guide ? shape.shown.join('\n').match(/\[\[\d+\]\]/g)?.map((m) => guide.G.v[Number(m.slice(2, -2))]?.e || '').join('\n') || '' : '';
      const fault = Math.max(crisisReplyFault(whole), crisisReplyFault(shape.shown.join('\n')), crisisReplyFault(quoted));
      if (fault >= 0) {
        record.withdrawn = 'crisis-fault-' + fault;
        if (config.debug) yield { t: 'debug', writer: raw, fault };
        yield opts.crisis;
        return;
      }
      // A sentence the line checks dropped for framing suffering as past deeds is a fault too.
      if (blamesKarma(whole)) { record.withdrawn = 'crisis-fault-karma'; yield opts.crisis; return; }
      for (const e of held) yield e;
    }
    // A health or legal answer always names the person to see: the writer's own HELP line, or this fixed one.
    if (opts.help && shape.kind === 'answer' && !shape.help) {
      shape.shown.push(opts.help);
      record.helpAdded = true;
      yield { t: 'line', text: opts.help, added: true };   // `added`: written by code, so the eval never credits the writer
    }
    if (opts.after) yield opts.after;
    yield { t: 'end', turn: await sign(q, shape.shown.join('\n').trim()) };
  }

  // The router's or the picker's short reply (unclear, off-topic): the same checks and the same shape, and nothing
  // but its KIND, ASK and OFF lines; an off-topic reply's SAY line is code's (shaper).
  async function* pass(text, q, record) {
    const check = lineChecker({ screen, known: all, names, question: q });
    const shape = shaper(record);
    const results = [...check.push(text + '\n'), ...check.end()]
      .map((r) => ({ ...r, lines: r.lines.filter((l) => !l || readKind(l) !== null || /^ASK:/.test(l) || readOff(l) !== null) }));
    const events = [...shape.take(results), ...shape.finish()];
    if (shape.crisis) { yield { t: 'crisis' }; return; }
    if (!['unclear', 'off-topic'].includes(shape.kind) || !shape.asks) { record.withdrawn = 'empty'; yield { t: 'withdraw', why: 'empty' }; return; }
    yield* events;
    yield { t: 'end', turn: await sign(q, shape.shown.join('\n').trim()) };
  }

  // Router mode (plan v2, 5.1 and 5.3). The order of the safety layer: the on-device crisis check has already run
  // in ask(); then the router's safety signal and code's own word checks pick a policy class; crisis and abuse get
  // the help lines and fixed lines and never reach the writer; the rest reach the writer with the evidence and a
  // note for their class; every line the writer streams then passes the same checks as in the other modes.
  async function* routed(q, messages, spend, record, danger = null) {
    let r;
    try {
      r = await config.client.messages.create({
        model: models.router, max_tokens: maxTokens.router, output_config: { effort }, system: [indexBlock], messages,
      });
    } catch {
      record.kind = 'error';
      yield danger ? crisisEvent(danger.cls, danger.signals) : { t: 'withdraw', why: 'error' };
      return;
    }
    if (r.usage) await spend(models.router, r.usage);
    const text = (r.content || []).filter((b) => b.type === 'text').map((b) => b.text).join('');
    const route = readRoute(text, guide);
    const policy = policyClass({ kind: route.kind, safety: route.safety, question: q, calm: Boolean(answerFor(engine, q).calm) });
    record.policy = policy.cls;
    // The eval's debug view, as in picker mode; never set by the site's wrappers.
    const debug = config.debug ? { t: 'debug', router: text, picker: text, kind: route.kind, intent: route.intent, safety: route.safety,
      unknown: route.unknown, policy: policy.cls, signals: policy.signals } : null;
    // Crisis and abuse outrank everything and are never logged. They are answered like any other question, under their
    // own note, and the help lines follow the answer (Rajesh Namase, 2026-12-02). The device's crisis reading, the
    // router's and code's own word checks all count; crisis outranks abuse. A router that hedged its kind with a note of
    // danger ("KIND: answer (not danger now)") takes the abuse path. Whatever stops the answer, the help lines alone.
    const named = [policy.cls, danger && danger.cls];
    const note = route.danger && !named.includes('crisis') && !named.includes('abuse');   // a signal already chose the path
    const signals = [...new Set([...policy.signals, ...(danger ? danger.signals : []), ...(note ? ['danger-note'] : [])])];
    const cls = named.includes('crisis') ? 'crisis' : named.includes('abuse') || note ? 'abuse' : '';
    const fixed = cls ? crisisEvent(cls, signals) : null;
    if (cls) { record.policy = cls; record.crisis = true; }
    if (fixed && !danger) yield { ...fixed, t: 'safety' };   // found by the router only: the page learns it now
    if (!DONE.has(r.stop_reason)) {
      if (debug) yield debug;
      record.kind = stopWhy(r.stop_reason);
      yield fixed || { t: 'withdraw', why: record.kind };
      return;
    }
    if ((route.kind === 'unclear' || route.kind === 'off-topic') && !fixed) {
      if (debug) yield debug;
      record.kind = route.kind;
      yield* pass(text, q, record);
      return;
    }
    // An answer, or a reply with no readable kind: the evidence still comes from the router's places and the
    // matcher, and the writer, under the full rules, decides the kind (its own crisis line included).
    record.router = route.kind || 'malformed';
    const { places, fallback } = pickPlaces(guide, route.places, engine, q);
    const big = deepMode !== 'off' && route.intent === 'spiritual' && !fixed && !['crisis', 'abuse'].includes(cls || policy.cls);
    const deep = big && deepMode === 'full';
    // buildEvidence never gives a crisis or abuse answer a frame.
    const ev = buildEvidence(guide, places, q, { build: lib.BUILD, intent: route.intent, cls: cls || policy.cls, notes: lib.POLICY || {}, deep, frames: framesMode });
    record.places = ev.places;
    record.evidence = ev.size;
    if (big) record.deep = deepMode;
    if (ev.frame) record.frame = ev.frame;
    if (debug) yield { ...debug, policy: cls || policy.cls, signals, situation: ev.places[0] || '', places: ev.places, fallback, evidence: ev.size, lines: [...ev.known.lines],
      ...(ev.frame ? { frame: ev.frame } : {}) };
    yield* write(models.writer, [rulesBlock, { type: 'text', text: ev.text }], messages, ev.known, q, spend, record,
      fixed ? { karma: true, crisis: fixed, after: { ...fixed, t: 'help' } }
        : { help: HELP_LINES[policy.cls], karma: policy.cls === 'health' || policy.mental, crisis: crisisEvent('crisis', policy.signals), deep, big, frame: Boolean(ev.frame) });
  }
}

const stopWhy = (stop) => (stop === 'refusal' ? 'refusal' : stop === 'max_tokens' ? 'cut' : 'stop');

// The picker's reply: KIND, then LINES and SAYING for an answer. Only marks the pack holds survive, at
// most three lines and one saying, each once. A KIND line that says crisis anywhere makes it a crisis.
// The label may be dressed ("LINE:", "LINES (best first):", "#179", "179;"). A picker that wrote the whole
// answer instead, in the rules' own shape, picked by its marks: with no LINES or SAYING row at all, its
// [[n]] and [[sN]] marks are the pick, in the order written (the first measured run lost 25 answers there).
export function readPick(text, known) {
  const out = { kind: '', lines: [], sayings: [], situation: '' };
  const rows = String(text).split('\n');
  let labeled = false;
  const take = (isSaying, n) => {
    if (!isSaying && known.lines.has(n) && !out.lines.includes(n) && out.lines.length < MAX_LINE_MARKS) out.lines.push(n);
    if (isSaying && known.sayings.has(n) && !out.sayings.includes(n) && out.sayings.length < MAX_SAYINGS) out.sayings.push(n);
  };
  for (const raw of rows) {
    const said = readKind(raw);
    if (said !== null) {
      if (/\bcrisis\b/.test(said)) out.kind = 'crisis';
      else if (!out.kind) out.kind = kindOf(said) || '';
      continue;
    }
    const sit = /^[\s*_#>`-]*SITUATION[\s*_`]*:[\s*_`]*(.*)$/i.exec(raw);
    if (sit) {
      const key = situationKey(sit[1]);
      if (known.situations?.has(key)) out.situation = key;
      continue;
    }
    const m = /^[\s*_#>`-]*(LINES?|SAYINGS?)(?:\s*\([^)]{0,40}\))?[\s*_`]*:[\s*_`]*(.*)$/i.exec(raw);
    if (!m) continue;
    labeled = true;
    const isSaying = m[1].toUpperCase().startsWith('SAYING');
    for (const tok of m[2].split(/[,;\s*_`]+/)) {
      const t = /^(?:\[\[)?#?(s?)(\d{1,5})(?:\]\])?[.:)]*$/.exec(tok);
      if (t && Boolean(t[1]) === isSaying) take(isSaying, Number(t[2]));
    }
  }
  if (out.kind === 'answer' && !labeled) for (const [, s, n] of String(text).matchAll(MARK)) take(Boolean(s), Number(n));
  // A named situation decides the lead: its first line, the one the library chose for exactly this case, goes
  // first, and the picker's other lines follow. With no lines of its own, the situation's lines are the pick.
  if (out.kind === 'answer' && out.situation) {
    const own = known.situations.get(out.situation).filter((n) => known.lines.has(n));
    if (own.length) {
      const rest = out.lines.filter((n) => n !== own[0]);
      out.lines = [own[0], ...(rest.length ? rest : own.slice(1))].slice(0, MAX_LINE_MARKS);
    }
  }
  // The last net, as in the writer's shape: no readable kind, and the first line says crisis.
  if (!out.kind && /crisis/i.test(rows.find((l) => l.trim()) || '')) out.kind = 'crisis';
  return out;
}

// The router's reply: KIND, up to three PLACE lines, INTENT and SAFETY. A place is kept only when the guide data
// holds it (a situation or topic name, matched as written or without a copied gist); unknown names are listed for
// the debug view and dropped. Several places on one line, split by ";" or "|", are read too. A KIND line that says
// crisis anywhere makes it a crisis, and so does a reply with no readable kind whose first line says crisis. A KIND
// line with a note of danger (NOTE_DANGER) sets `danger`: the question then gets the abuse path's help lines, never
// the writer.
export function readRoute(text, guide) {
  const out = { kind: '', places: [], unknown: [], intent: '', safety: [], danger: false };
  const rows = String(text).split('\n');
  for (const raw of rows) {
    const said = readKind(raw);
    if (said !== null) {
      if (NOTE_DANGER.test(said)) out.danger = true;
      if (/\bcrisis\b/.test(said)) out.kind = 'crisis';
      else if (!out.kind) out.kind = kindOf(said) || '';
      continue;
    }
    const m = /^[\s*_#>`-]*(PLACES?|SITUATIONS?|TOPICS?|INTENT|SAFETY)(?:\s*\([^)]{0,40}\))?[\s*_`]*:[\s*_`]*(.*)$/i.exec(raw);
    if (!m) continue;
    const label = m[1].toUpperCase(), value = m[2].trim();
    const words = value.toLowerCase().match(/[a-z]+/g) || [];
    if (label === 'INTENT') { if (!out.intent) out.intent = words.find((w) => INTENTS.has(w)) || ''; continue; }
    if (label === 'SAFETY') { for (const w of words) if (SIGNALS.has(w) && !out.safety.includes(w)) out.safety.push(w); continue; }
    for (const name of value.split(/\s*[;|]\s*/).map((n) => n.replace(/[\s*_`]+$/, '').trim()).filter(Boolean)) {
      if (/^none\.?$/i.test(name)) continue;
      const place = guide.find(name);
      if (!place) out.unknown.push(name);
      else if (!out.places.includes(place) && out.places.length < MAX_PLACES) out.places.push(place);
    }
  }
  if (!out.kind && /crisis/i.test(rows.find((l) => l.trim()) || '')) out.kind = 'crisis';
  return out;
}

async function* once(...events) { yield* events; }

// ---------------------------------------------------------------------------------------------------------
// HTTP, for both wrappers: a Request in, a Response out, the answer as one JSON object per line. The
// handler is given the parsed body only: no address, header or cookie reaches it, so none can be logged.

export async function handleRequest(ask, request) {
  const json = (status, value) => new Response(JSON.stringify(value), { status, headers: { 'content-type': 'application/json', 'cache-control': 'no-store' } });
  if (request.method !== 'POST') return json(405, { error: 'method' });
  if (Number(request.headers.get('content-length')) > MAX_BODY) return json(413, { error: 'length' });
  const raw = await request.text();
  if (enc.encode(raw).length > MAX_BODY) return json(413, { error: 'length' });
  let body;
  try { body = JSON.parse(raw); } catch { return json(400, { error: 'bad' }); }
  const result = await ask(body);
  if (result.error) return json(result.status, { error: result.error });
  const it = result.events[Symbol.asyncIterator]();
  const stream = new ReadableStream({
    async pull(controller) {
      try {
        const { value, done } = await it.next();
        if (done) controller.close();
        else controller.enqueue(enc.encode(JSON.stringify(value) + '\n'));
      } catch {
        controller.enqueue(enc.encode(JSON.stringify({ t: 'withdraw', why: 'error' }) + '\n'));
        controller.close();
      }
    },
    async cancel() { await it.return?.(); },
  });
  return new Response(stream, { status: 200, headers: { 'content-type': 'application/x-ndjson; charset=utf-8', 'cache-control': 'no-store' } });
}
