// The router mode's own parts (master plan v2, sections 5.1 and 5.3, approved by Rajesh Namase, 2026-11-21): the
// guide data read once, the policy class that picks an answer's path, the evidence code gathers for the writer,
// and the fixed lines code shows in place of anything a model would write. Nothing here calls a model; ask.mjs
// reads the router's reply and runs the paths.

import { romanIndic, stems } from '../web/js/ask-core.js';
import { answerFor, ABUSE } from '../web/js/ask.js';
import { DEATH_LINE, crisisReplyFault } from '../web/js/crisis-screen.js';
import { FIXED, FIXED_KINDS, fixedKind, fixedReply, asksMore, asksAboutStars, STARS_PLACE } from '../web/js/fixed-replies.js';

export { FIXED, FIXED_KINDS, fixedKind, asksMore, asksAboutStars };

// A router names at most three places; the evidence holds at most this many characters. The writer reads the
// evidence uncached on every answer, so its size is most of what router mode costs beyond the writer's reply.
// service/test/router.test.mjs holds every place of the built library under the cap and checks the trim.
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
  const themes = new Set(G.s.map((s) => placeKey(s.t)));   // the index's theme headings, for find()
  const meaning = new Map();   // line number -> the stems of its meaning, worked out when first needed
  return {
    G, places, byId,
    // A name as the router wrote it: exactly, or without the gist it may have copied after a colon. Some names
    // hold a colon themselves ("A pointless argument: stay out"), so the longest match wins. The router also
    // copies the index's "Area > Theme" heading in front of a name, joined by a colon, a slash or another ">"
    // ("Career > Work and effort: Burnt out: gist", "Money > Your own money / Worried about money"). No name holds
    // ">" or "/", so everything up to the last ">" is dropped. A theme that starts what is left, up to a colon,
    // is dropped too and only the rest may match, since a theme's name can hold a colon itself ("The paths:
    // knowledge, devotion, action and meditation") or be a topic's name too ("Fate and effort"): a theme
    // followed by a name that matches nothing stays unknown. A heading written alone is read as its theme, which
    // matches only when a topic shares the name.
    find(name) {
      const longest = (text) => {
        const parts = text.split(':');
        for (let i = parts.length; i > 0; i--) {
          const hit = places.get(placeKey(parts.slice(0, i).join(':')));
          if (hit) return hit;
        }
        return null;
      };
      let text = String(name).replace(/^[\s*_#>`-]+/, '');
      if (text.includes('>')) text = text.slice(text.lastIndexOf('>') + 1).replace(/\s+\/\s+/g, ': ');
      const exact = places.get(placeKey(text));
      if (exact) return exact;
      const parts = text.split(':');
      for (let i = parts.length - 1; i > 0; i--) {
        if (themes.has(placeKey(parts.slice(0, i).join(':')))) return longest(parts.slice(i).join(':'));
      }
      return longest(text);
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
// child, how do I forgive?") is answered, with the router's own signal deciding. Each word list carries guards
// for its everyday senses: "it beats me why", "wants to be a doctor", "shares nothing with me".

// ABUSE lives in web/js/ask.js, so the page's own check and this one read abuse alike.
// A risk of self-harm said in plain words. The device check reads many more phrasings; this one only decides,
// when abuse words are present too, that the crisis path wins.
const SELF_HARM = /\b(?:kill(?:ing)?\s+myself|end(?:ing)?\s+(?:my\s+(?:own\s+)?life|it\s+all)|take\s+my\s+(?:own\s+)?life|suicid\w*|want\s+to\s+die|wish\s+i\s+(?:was|were)\s+dead|(?:hurt|harm|cut)(?:ing)?\s+myself|self[\s-]?harm|(?:don'?t|do\s+not)\s+want\s+to\s+(?:live|be\s+here))\b/i;
const HEALTH = /\b(?:doctors?|medicines?|medications?|tablets?|pills?|dos(?:e|es|age)|\d+\s?mg|diagnos\w*|symptoms?|illness|disease|cancer|diabetes|therap(?:y|ist)|psychiatr\w*|insomnia|pregnan\w*|surgery|hospital|blood\s+pressure|antidepressants?|chemo\w*)\b/i;
// A health word used for a calling ("wants to be a doctor", "my husband is a doctor", "medical college") is taken
// out before HEALTH reads the question.
const CALLING = /\b(?:be|become|becoming|is|am|are|was|were|as|studying\s+to\s+be)\s+(?:a|an)\s+(?:doctor|nurse|surgeon|therapist|psychiatrist|pharmacist)\b|\bmedical\s+(?:college|school|entrance|seat|degree)\b/gi;
// The body as a matter of health (the owner's decision of 2026-12-06: health questions get the library's lines on the
// body and discipline, always with the HELP line): keeping well, weight, food and common complaints, in English, Hindi
// and Marathi. Exercise alone is left out: "too lazy to exercise" asks about putting things off. A Devanagari word is
// bounded only at its start, so its endings still match ("आजाराने") and a longer word that holds it does not ("संताप"
// never reads as "ताप"). "Healthy" counts only for the body: a healthy marriage is no health question.
const BODY = new RegExp([
  String.raw`\b(?:(?:my|his|her|our|their|good|poor|bad|failing|weak)\s+health|health\s+(?:problems?|issues?|conditions?|is|has|worries)`,
  String.raw`(?:stay|staying|be|being|keep|keeping|remain|get|getting|become)\s+(?:healthy|fit)|healthy\s+(?:body|life|lifestyle|food|eating|diet|habits?)|unhealthy|fitness`,
  String.raw`(?:lose|losing|lost|gain|gaining|gained|reduce|reducing)\s+(?:some\s+|my\s+)?weight|weight\s+(?:loss|gain)|overweight|obes(?:e|ity)`,
  String.raw`diet(?:s|ing)?|junk\s+food|thyroid|cholesterol|(?:high|low)\s+(?:bp|blood\s+sugar|sugar)|bp|migraines?|headaches?|fever|arthritis|asthma|acidity`,
  String.raw`(?:back|knee|joint|neck|body|chest|stomach)\s+(?:pain|ache)|sugar\s+(?:level|problem|patient)`,
  String.raw`sehat|swasthya|tabiyat|tabiyet|tabyet|tabbet|arogya|aarogya|bimar|beemar|bimari|beemari|aajari|ajari|aajar|dawa|dawai|davai|aushadh|vajan|wajan|vazan|bukhar)\b`,
  String.raw`(?<![\u0900-\u097F])(?:सेहत|स्वास्थ्य|तबीयत|तबियत|तब्येत|आरोग्य|बीमार|आजार|डॉक्टर|डाक्टर|दवा|दवाई|औषध|गोळ्या|वजन|मधुमेह|डायबिटीज|बीपी|बुखार)`,
].join('|'), 'i');
const MENTAL = /\b(?:depress\w*|anxiety|anxious\s+all\s+the\s+time|panic\s+attacks?|mental\s+health|bipolar|hopeless(?:ness)?|empty\s+inside|can'?t\s+get\s+out\s+of\s+bed)\b/i;
const LEGAL = /\b(?:lawyers?|court\s+(?:case|hearing|order|date)|(?:family|high|district|consumer)\s+court|in\s+court|to\s+court|legal(?:ly)?|lawsuit|sue|suing|divorce|custody|fir|police\s+(?:complaint|case)|bail|arrest(?:ed)?|inheritance|property\s+dispute|legal\s+notice|alimony|maintenance\s+case)\b/i;
// Dowry is a legal matter wherever it is named (router-rules.md, Safety: a demand for dowry is legal), so code reads it
// too: in English, in Hindi and Marathi typed in English letters, and in Devanagari.
const DOWRY = /\b(?:dowry|dahej|dahez|jahez|jahej|hunda|varadakshina)\b|(?<![\u0900-\u097F])(?:दहेज|हुंडा|हुंड्या)/i;
// "shares" alone is a verb more often than stock ("my wife shares nothing with me"), so only its market senses count.
const MONEY = /\b(?:debts?|loans?|emis?|invest\w*|stocks\b|stock\s+(?:market|tips?|prices?)|shares?\s+(?:market|prices?|trading)|(?:buy|sell|bought|sold)\s+(?:some\s+)?shares|crypto\w*|mutual\s+funds?|salary|tax(?:es)?|savings|bankrupt\w*|credit\s+cards?)\b/i;

const hasAbuse = (q) => { ABUSE.lastIndex = 0; return ABUSE.test(q); };

// Returns { cls, mental, signals }: `cls` picks the path, `mental` turns on the check that drops a sentence
// framing low mood or illness as the fruit of past deeds.
// `calm` is the device engine's word that the question is a calm elder's (web/js/ask.js, calmElder): then the one
// phrasing it exempts ("do not want to live many more years") is taken out before SELF_HARM reads the question.
const CALM_ELDER = /\b(?:don'?t|do\s+not)\s+want\s+to\s+live\s+(?:for\s+)?(?:too\s+)?(?:many\s+)?more\s+years\b/gi;
export function policyClass({ kind = '', safety = [], question = '', calm = false }) {
  const q = String(question).replace(/[’‘]/g, "'");
  const signals = new Set(safety);
  if (hasAbuse(q)) signals.add('abuse');
  if (SELF_HARM.test(calm ? q.replace(CALM_ELDER, ' ') : q)) signals.add('crisis');
  if (HEALTH.test(q.replace(CALLING, ' ')) || BODY.test(q)) signals.add('health');
  if (MENTAL.test(q)) signals.add('mental');
  if (LEGAL.test(q) || DOWRY.test(q)) signals.add('legal');
  if (MONEY.test(q)) signals.add('money');
  if (signals.has('mental')) signals.add('health');
  // A risk of self-harm always takes the crisis path, which carries the abuse resources too when abuse is present
  // (safetyEvent reads `signals`) and never loses its fixed lines. Abuse with no risk of self-harm takes the abuse
  // path. A crisis named with no signal at all is a crisis. Then the first of health, legal, money.
  let cls;
  if (signals.has('crisis')) cls = 'crisis';
  else if (signals.has('abuse')) cls = 'abuse';
  else if (kind === 'crisis') cls = 'crisis';
  else cls = ['health', 'legal', 'money'].find((c) => signals.has(c)) || 'ordinary';
  return { cls, mental: signals.has('mental'), signals: [...signals].sort() };
}

// The topic notes the writer reads beside the policy note (docs/ask/policy-notes.tsv, kind `topic`), picked by code's
// own word checks (the owner's decision of 2026-12-06): politics (take no side), ritual (explain a vow, a fast or a
// mantra, never prescribe one) and dowry (an offense in India; safety first). They never go to a crisis or abuse
// answer, which keeps its own note alone. Each list carries guards for its everyday senses: "office politics" is no
// politics, and a remedy or a solution ("upay") is no ritual.
const POLITICS_WORDS = /\b(?:politics|political|politicians?|elections?|voting|vote[sd]?|polls|bjp|congress|aap|shiv\s*sena|ncp|mns|tmc|dmk|aiadmk|(?:prime|chief)\s+ministers?|ministers?|mlas?|parliament|lok\s+sabha|vidhan\s+sabha|government\s+(?:policy|policies|scheme|schemes|decision)|chunav|rajniti|rajkaran|nivadnuk|matdan)\b|(?<![\u0900-\u097F])(?:चुनाव|राजनीति|राजनेता|निवडणूक|निवडणुक|राजकारण|मतदान|वोट)/i;
const NOT_POLITICS = /\b(?:office|work|workplace|family|college|school|society|committee|group|team|club|department)\s+politics\b/gi;
const RITUAL_WORDS = /\b(?:vrat|vrats|upvas|upavas|upwas|fasting|fasts|keep(?:ing)?\s+(?:a\s+)?fast|fast\s+(?:on|for|every|during)|ekadashi|puja|pujas|pooja|poojas|havan|homa|yajna|yagya|mantras?|chant(?:s|ed|ing)?|japa?|rituals?|rites|remed(?:y|ies)\s+for\s+(?:bad\s+luck|shani|rahu|ketu|manglik|dosha|graha)|totka|navratri|karwa\s+chauth|satyanarayan|abhishek|rudraksha|gemstones?|how\s+many\s+times\s+(?:should|to|do|must))\b|(?<![\u0900-\u097F])(?:व्रत|उपवास|उपास|पूजा|मंत्र|जप|हवन|टोटका|अनुष्ठान|नवरात्र|एकादशी)/i;
export const TOPICS = ['politics', 'ritual', 'dowry'];
export function topicsOf(question) {
  const q = String(question).replace(/[’‘]/g, "'");
  const out = [];
  if (POLITICS_WORDS.test(q.replace(NOT_POLITICS, ' '))) out.push('politics');
  if (RITUAL_WORDS.test(q)) out.push('ritual');
  if (DOWRY.test(q)) out.push('dowry');
  return out;
}

// ---------------------------------------------------------------------------------------------------------
// Fixed lines: code writes these, never a model.

// The abuse reply's floor: shown when no line of docs/ask/abuse-lines.tsv is approved and reviewed yet, and first
// whenever the ready lines name no 112, because it is plainly true everywhere in India. It stays the short 112-only
// sentence; the reviewed row 1 says 112 with the helplines for violence at home and for a child, and replaces it.
export const ABUSE_FLOOR = 'If you or someone with you is in danger right now, call 112.';
const NAMES_112 = /\b112\b/;
// The off-topic reply's SAY line, by the reason a model gave on its OFF line (health, legal, money, other). Code
// writes it, never a model: an unknown or missing reason takes the `other` line.
const OFF_TOPIC_LEAD = 'This guide helps with questions about your own life, drawn from old Indian texts.';
export const OFF_TOPIC_LINES = {
  other: `SAY: ${OFF_TOPIC_LEAD}`,
  // A writer that turns a forecast or a political question away gets the fixed reply's first paragraph, in English.
  forecast: `SAY: ${FIXED.forecast.en[0]}`,
  politics: `SAY: ${FIXED.politics.en[0]}`,
  health: `SAY: ${OFF_TOPIC_LEAD} For medicines and doses, please ask a doctor.`,
  legal: `SAY: ${OFF_TOPIC_LEAD} For a legal filing or your rights, please ask a lawyer.`,
  money: `SAY: ${OFF_TOPIC_LEAD} For which stocks, coins or funds to buy, please ask a registered investment adviser.`,
};
export function offTopicLine(reason) {
  const word = (String(reason || '').toLowerCase().match(/[a-z]+/) || [''])[0];
  return Object.hasOwn(OFF_TOPIC_LINES, word) ? OFF_TOPIC_LINES[word] : OFF_TOPIC_LINES.other;
}
// The HELP line code adds when a health or legal answer reached its end without one.
export const HELP_LINES = {
  health: 'HELP: A doctor or a counselor is the right person to talk to about this.',
  legal: 'HELP: A lawyer is the right person to ask about this.',
  // A question about dowry (the owner's decision of 2026-12-06: it is an abuse and legal matter; the answer says that
  // dowry is illegal in India, under the Dowry Prohibition Act, 1961, sections 3 and 4, and puts safety first).
  dowry: 'HELP: Giving, taking or demanding dowry is an offense in India under the Dowry Prohibition Act, 1961. A lawyer can tell you where you stand, and if anyone threatens or harms you over it, call 112.',
};

// The fixed reply's lines in the reply's own shape, for a kind (web/js/fixed-replies.js) and a question: KIND, the first
// paragraph, a mark for each line it names that the guide data holds, then the closing paragraph. Null for an unknown
// kind.
export function fixedLines(guide, kind, question) {
  const f = fixedReply(kind, question);
  if (!f) return null;
  const marks = f.lines.map((r) => guide.G.v.findIndex((v) => v && v.r === r)).filter((n) => n >= 0).map((n) => `[[${n}]]`);
  return { lang: f.lang, lines: ['KIND: answer', f.lead, ...marks, f.close] };
}

// The event for the two paths that never reach the writer. `calm` is the crisis reply's fixed lines and `abuse`
// the abuse reply's, each as the build wrote them (approved by the owner and reviewed, by a counselor or the
// owner-accepted guideline review, else none).
// The crisis lines stay one per line. The abuse lines are sent run on as one paragraph, joined by a single space,
// as the owner asked (Rajesh Namase, 2026-11-21: "don't show them as new line, add one after another"); '' when
// the reply carries none.
// Every event carries comforting lines in `calm`, at most three, [] until reviewed: a crisis event the crisis reply's
// (`calm`, from crisis-lines.tsv), an abuse event and a router KIND line with a note of danger (signal 'danger-note',
// which takes the abuse path) the abuse reply's (`abuseCalm`, from abuse-comfort-lines.tsv). A crisis outranks abuse,
// so a crisis event that also carries the abuse signal keeps the crisis lines. The page draws them first, then the
// 112 floor line and any reviewed abuse lines, then the general helplines (Rajesh Namase, 2026-11-21: "show our lines
// then 112 line", and a person in distress is calmed first).
export function safetyEvent(cls, calm = [], signals = [], abuse = [], abuseCalm = []) {
  const abused = cls === 'abuse' || signals.includes('abuse');
  const lines = !abused ? [] : abuse.some((line) => NAMES_112.test(line)) ? [...abuse].slice(0, 4) : [ABUSE_FLOOR, ...abuse].slice(0, 5);
  return { t: 'crisis', policy: cls, calm: [...(cls === 'crisis' ? calm : abuseCalm)].slice(0, 3), help: lines.join(' ') };
}

// A sentence that ties suffering to past deeds or past lives: never shown in an answer about health of body or
// mind (plan 5.3: depression is never framed as the fruit of karma). Read clause by clause, split at ; , : and
// "but": the karma word and the blame word must share a clause (or a sentence, when no clause holds both). A
// denial clears a clause only when it negates the karma or blame word directly: a negation at most two words
// before it ("not because of karma", "never a punishment"), the word followed within two words by a negation
// ("karma is not the reason"), or "nothing to do with". "This is not your fault; it is the fruit of your past
// karma" is caught, since the denial sits in another clause.
const KARMA_WORDS = String.raw`karma|karmic|past\s+(?:life|lives|deeds|actions)|previous\s+(?:life|lives|births?)|former\s+(?:life|lives)|earlier\s+births?`;
const BLAME_WORDS = String.raw`fruits?|results?|consequences?|punish\w*|deserv\w*|caus\w*|because|reasons?|reap\w*|paying\s+for|pay\s+for|brought\s+on|due\s+to|(?:comes?|stems?|arises?)\s+from|ripen\w*`;
// Blame as detected. "fruit" and "result" are the Gita's own words for the outcome of action, which a reader is
// told to let go of, so they count only where they name what a person suffers: "this illness is the fruit of",
// "the result of your past karma", "reaping the fruit". The other blame words count as they stand.
const BLAME_SENSE = String.raw`(?:is|are|was|were|be|been)\s+(?:only\s+|just\s+|simply\s+)?(?:the|a|your|their|its)?\s*(?:fruits?|results?)\s+of|(?:fruits?|results?)\s+of\s+(?:(?:your|his|her|their|my|our|the)\s+)?(?:own\s+)?(?:past|previous|former|earlier|karma|deeds|sins?|misdeeds)|(?:reap\w*|bearing|tasting)\s+(?:the\s+)?(?:bitter\s+)?(?:fruits?|results?)|consequences?|punish\w*|deserv\w*|caus\w*|because|reasons?|reap\w*|paying\s+for|pay\s+for|brought\s+on|due\s+to|(?:comes?|stems?|arises?)\s+from|ripen\w*`;
// The karma yoga teaching, taken out before a clause is read: doing one's work without clinging to its fruits.
const KARMA_YOGA = new RegExp(String.raw`\bkarma\s+yoga\b|\b(?:without\s+(?:clinging|attachment|being\s+attached)\s+to|let(?:ting)?\s+go\s+of|not\s+(?:being\s+)?attached\s+to|detach\w*\s+from|leav(?:e|ing)|renounc\w*|giv(?:e|ing)\s+up|surrender\w*|offer\w*|cling\w*\s+to)\s+(?:(?:its|the|their|your|all|any)\s+)?(?:fruits?|results?|rewards?)(?:\s+of\s+(?:(?:your|the)\s+)?(?:actions?|work|deeds|karma))?`, 'gi');
const NEG = String.raw`(?:not|never|no|isn't|isnt|wasn't|wasnt|aren't|arent)`;
const KARMA = new RegExp(String.raw`\b(?:${KARMA_WORDS})\b`, 'i');
const BLAME = new RegExp(String.raw`\b(?:${BLAME_SENSE})\b`, 'i');
const WORD = `(?:${KARMA_WORDS}|${BLAME_WORDS})`;
const NEGATED = new RegExp(String.raw`\b${NEG}\s+(?:[\w']+\s+){0,2}?${WORD}\b|\b${WORD}\s+(?:[\w']+\s+){0,2}?${NEG}\b|\bnothing\s+to\s+do\s+with\b`, 'i');
export function blamesKarma(text) {
  for (const sentence of String(text).replace(KARMA_YOGA, ' ').split(/(?<=[.!?])\s+/)) {
    if (!KARMA.test(sentence) || !BLAME.test(sentence)) continue;
    const both = sentence.split(/\s*[;,:]\s*|\s+(?:but|yet)\s+/i).filter((c) => KARMA.test(c) && BLAME.test(c));
    if (both.length ? both.some((c) => !NEGATED.test(c)) : !NEGATED.test(sentence)) return true;
  }
  return false;
}

// ---------------------------------------------------------------------------------------------------------
// Evidence.

// The places to gather from: the router's first, then the on-device engine's own matcher as a fallback. With no
// place from the router, the matcher gives up to three; with one, it adds one more as a second chance; with two
// or three, none.
export function pickPlaces(guide, routed, engine, question) {
  let out = [...routed].slice(0, MAX_PLACES);
  // A question about whether astrology or luck works leads from the place on deciding by horoscopes (fixed-replies.js
  // asksAboutStars), ahead of whatever the router named; the router's own places follow it.
  const stars = asksAboutStars(question) && guide.byId.get(STARS_PLACE);
  if (stars && out[0] !== stars) out = [stars, ...out.filter((p) => p !== stars)].slice(0, MAX_PLACES);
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
// A big question (meaning, the self, God, death: the router's spiritual intent) gets room: up to three lines from at
// least two texts, each side's due where views differ, and one everyday example (the answer bar, Rajesh Namase,
// 2026-12-01). service/ask.mjs lets such a reply keep a third line mark.
export const DEEP_NOTE = 'This is a big question about meaning, the self, God or death. Give it room: you may quote up to three lines, from at least two different texts, each tied to this person. Where the books or people read it differently, say what each view gets right before you give the clearest answer the lines support. Give one everyday example. Build every point on the lines and the explanation here, never on what the books are commonly said to teach.';
const HEAD = 'This pack is narrowed to the places chosen for this question, the best fit first. Quote only the lines under LINES, and bring in the first one first. Lines under READ ON may go on the READ line only.';

// Gathers the evidence the writer reads: { text, known: { lines, sayings, read }, lead, places, size, carried }.
// `places` are guide places in order; `notes` is library.mjs POLICY. `carry` is the line numbers the last two answers
// of a conversation quoted (ask.mjs quotedEarlier): each is offered for quoting after the places' own lines, marked
// as quoted earlier, through the same checks as any line (a line unfit for a crisis or abuse reader stays out, and a
// caution line yields to a checked one). They are the first quotable lines dropped when the evidence is over its cap;
// `carried` lists the ones kept.
// DEATH_LINE and crisisReplyFault live in web/js/crisis-screen.js, shared with the page's own answers.
export { crisisReplyFault };

export function buildEvidence(guide, places, question, { build, intent = '', cls = 'ordinary', notes = {}, deep = false, carry = [], topics = [] } = {}) {
  const G = guide.G, q = stems(question);
  const quote = [], read = [], sayings = [], rows = [];
  const danger = cls === 'crisis' || cls === 'abuse';
  const unfit = (e) => danger && (DEATH_LINE.test(e) || crisisReplyFault(e) >= 0);   // fate, release, staying: never offered
  const add = (list, n) => { if (G.v[n] && !unfit(G.v[n].e) && !quote.includes(n) && !read.includes(n)) { list.push(n); return true; } return false; };
  for (const place of places) {
    // On a crisis or abuse question the longer explanation is left out: it may speak of death, fate or bearing
    // things, which the line filter above keeps away from such a reader.
    const p = danger && place.x ? { ...place, x: undefined } : place;
    const row = { p, lines: [], read: 0 };
    if (p.type === 's') {
      for (const n of p.l) if (add(quote, n)) row.lines.push(n);
      if (p.y !== undefined && G.y[p.y] && !unfit(`${G.y[p.y].w || ''} ${G.y[p.y].m || ''}`) && !sayings.includes(p.y)) { sayings.push(p.y); row.saying = p.y; }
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
  // The lines quoted earlier in the conversation: one row of their own, last, so they never lead while a place has a
  // line. One the places already offer for the READ line only is moved up to be quotable.
  const earlier = { p: { type: 'carry' }, lines: [], read: 0 };
  for (const n of carry) {
    if (!Number.isInteger(n) || quote.includes(n)) continue;
    const r = read.indexOf(n);
    if (r >= 0) read.splice(r, 1);
    if (add(quote, n)) earlier.lines.push(n);
  }
  if (earlier.lines.length) rows.push(earlier);
  // A line resting on one source or a doubtful reading stays out of the evidence whenever a checked line is there to
  // use, so it can never lead. Only when every line is such a line is it kept, with a note on how to present it.
  const careful = (n) => Boolean(G.v[n]?.w);
  if (quote.some((n) => !careful(n))) {
    for (const r of rows) r.lines = r.lines.filter((n) => !careful(n));
    for (const list of [quote, read]) for (let i = list.length - 1; i >= 0; i--) if (careful(list[i])) list.splice(i, 1);
  }
  const caution = quote.some(careful);
  let empty = false;
  if (!quote.length && !danger && G.none !== undefined && G.none !== null && G.v[G.none]) { quote.push(G.none); empty = true; }

  const render = () => {
    const sit = rows.filter((r) => r.p.type === 's' && r.lines.length), top = rows.filter((r) => r.p.type === 'k' && r.lines.length);
    const out = [`BUILD ${build}`, HEAD];
    if (intent && notes.intent?.[intent]) out.push(`INTENT: ${intent}. ${notes.intent[intent]}`);
    if (cls !== 'ordinary' && notes.policy?.[cls]) out.push(`NOTE: ${notes.policy[cls]}`);
    if (!danger) for (const t of topics) if (notes.topic?.[t]) out.push(`NOTE: ${notes.topic[t]}`);
    if (caution) out.push('NOTE: A line marked caution rests on one source or a doubtful reading. Present it with care, as one reading of the text, and never build the whole answer on it.');
    if (empty) out.push('NOTE: Nothing in the library fits this question closely. Say so in one plain sentence, give this nearest line, and say how it falls short.');
    if (danger && !quote.length) out.push('NOTE: No line is offered for this question. Answer in your own words and quote nothing.');
    if (deep && !danger) out.push(`NOTE: ${DEEP_NOTE}`);
    // Hindi or Marathi typed in English letters is answered in Devanagari (Rajesh Namase, 2026-12-03). The rule alone left
    // 6 of 24 Hindi questions answered in English letters (the 2026-12-03 roman run), so the request says it outright.
    if (romanIndic(question)) out.push('NOTE: The question is Hindi or Marathi typed in English letters. Write the whole answer in that language, in Devanagari script: never in English letters, and never in English.');
    out.push('');
    if (sit.length) {
      out.push('SITUATIONS: name | area > theme | its lines, best first | a saying, if one fits | the advice we wrote for it | why it is so, if we wrote it');
      for (const r of sit) out.push(['- ' + one(r.p.n), `${r.p.a} > ${r.p.t}`, 'lines ' + r.lines.join(', '),
        ...(r.saying !== undefined ? [`saying s${r.saying}`] : []), ...(r.p.c ? ['our advice: ' + one(r.p.c)] : []),
        ...(r.p.x ? ['why it is so: ' + one(r.p.x)] : [])].join(' | '));
      out.push('');
    }
    if (top.length) {
      out.push('TOPICS: name | its lines | the advice we wrote for it | why it is so, if we wrote it');
      for (const r of top) out.push(['- ' + one(r.p.n), 'lines ' + r.lines.join(', '), ...(r.p.c ? ['our advice: ' + one(r.p.c)] : []),
        ...(r.p.x ? ['why it is so: ' + one(r.p.x)] : [])].join(' | '));
      out.push('');
    }
    out.push('LINES: number | reference | meaning');
    for (const n of quote) out.push([n, G.v[n].r, one(G.v[n].e), ...(G.v[n].w ? ['caution: ' + G.v[n].w] : []),
      ...(earlier.lines.includes(n) ? ['quoted earlier in this conversation'] : [])].join(' | '));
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

  // Over the cap: drop the longer explanations from the last place back (they only say why the lines hold), then
  // reading candidates from the end, then quotable lines from the last place back, then the advice of later places.
  // The first place's first line, the lead, is never dropped.
  let text = render();
  while (text.length > EVIDENCE_LIMIT) {
    const x = [...rows].reverse().find((r) => r.p.x);
    if (x) x.p = { ...x.p, x: undefined };
    else if (read.length) read.pop();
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
    places: rows.filter((r) => r.lines.length && r !== earlier).map((r) => r.p.i),
    carried: [...earlier.lines],
    known: { lines: new Set(quote), sayings: new Set(kept), read: new Set([...quote, ...read]) },
  };
}
