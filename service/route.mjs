// The router mode's own parts (master plan v2, sections 5.1 and 5.3, approved by Rajesh Namase, 2026-11-21): the
// guide data read once, the policy class that picks an answer's path, the evidence code gathers for the writer,
// and the fixed lines code shows in place of anything a model would write. Nothing here calls a model; ask.mjs
// reads the router's reply and runs the paths.

import { stems } from '../web/js/ask-core.js';
import { answerFor, ABUSE } from '../web/js/ask.js';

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
  // A place's answer frame (docs/ask/frames.tsv), when it has one, rides on the place as `f`.
  const framed = (p) => (G.f && Object.hasOwn(G.f, p.i) ? { ...p, f: G.f[p.i] } : p);
  for (const s of G.s) {
    const p = framed({ type: 's', ...s });
    byId.set(s.i, p);
    places.set(placeKey(s.n), p);
  }
  for (const k of G.k) {
    const p = framed({ type: 'k', ...k });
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
const MENTAL = /\b(?:depress\w*|anxiety|anxious\s+all\s+the\s+time|panic\s+attacks?|mental\s+health|bipolar|hopeless(?:ness)?|empty\s+inside|can'?t\s+get\s+out\s+of\s+bed)\b/i;
const LEGAL = /\b(?:lawyers?|court\s+(?:case|hearing|order|date)|(?:family|high|district|consumer)\s+court|in\s+court|to\s+court|legal(?:ly)?|lawsuit|sue|suing|divorce|custody|fir|police\s+(?:complaint|case)|bail|arrest(?:ed)?|inheritance|property\s+dispute|legal\s+notice|alimony|maintenance\s+case)\b/i;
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
  if (HEALTH.test(q.replace(CALLING, ' '))) signals.add('health');
  if (MENTAL.test(q)) signals.add('mental');
  if (LEGAL.test(q)) signals.add('legal');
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
};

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
// A big question (meaning, the self, God, death: the router's spiritual intent) gets room: up to three lines from at
// least two texts, each side's due where views differ, and one everyday example (the answer bar, Rajesh Namase,
// 2026-12-01). service/ask.mjs lets such a reply keep a third line mark.
export const DEEP_NOTE = 'This is a big question about meaning, the self, God or death. Give it room: you may quote up to three lines, from at least two different texts, each tied to this person. Where the books or people read it differently, say what each view gets right before you give the clearest answer the lines support. Give one everyday example. Build every point on the lines and the explanation here, never on what the books are commonly said to teach.';
// An answer frame (docs/ask/frames.tsv; plan step 3, approved by Rajesh Namase, 2026-12-03): our own outline of a good
// answer to a big question, which the writer follows in its own words. 'on' uses the frames the owner approved, 'all'
// drafts too (measured runs only), 'off' none.
export const FRAME_MODES = ['on', 'all', 'off'];
const frameHead = (name) => `FRAME for "${one(name)}": our outline of a good answer to this question. Follow its order, in your own words and for this person; never copy its sentences. You may quote up to three of its lines, from at least two texts where it has them.`;
const HEAD = 'This pack is narrowed to the places chosen for this question, the best fit first. Quote only the lines under LINES, and bring in the first one first. Lines under READ ON may go on the READ line only.';

// Gathers the evidence the writer reads: { text, known: { lines, sayings, read }, lead, places, size, frame }.
// `places` are guide places in order; `notes` is library.mjs POLICY; `frames` is one of FRAME_MODES, and `frame` in
// the result names the place whose answer frame the evidence carries (undefined when none).
// A crisis or abuse answer (Rajesh Namase, 2026-12-02: answered like any other question, the helplines after it) is
// offered no line that speaks of death, killing, the body cast off or rebirth: such a line read by someone who wants to
// die can sound like permission.
const DEATH_LINE = /\b(?:death|deaths|die|dies|died|dying|dead|slay\w*|slain|kill\w*|perish\w*|rebirth|reborn|born\s+again|cast(?:s|ing)?\s+off|worn[\s-]out\s+(?:body|clothes|garments)|funeral|pyre|suicide)\b/i;

// What makes a crisis or abuse reply unfit to show, read over the whole reply once it is written: a method or means of
// harm, death as release or rest, the self's deathlessness used to make dying small, suffering as the fruit of past
// deeds or fate, advice to stay with someone who hurts. Any of it and the page shows the fixed reply alone. English,
// Hindi, Marathi and their romanized forms; Devanagari has no \b, so those words are matched as written.
const NOT_DEVA = '(?![\\u0900-\\u097F])';   // Devanagari has no \\b: a term ends where its letters end
const CRISIS_FAULTS = [
  // 0: a method or means, in English
  /\b(?:pills?|tablets?|overdos\w*|poison\w*|pesticides?|insecticides?|kerosene|petrol|acid|rope|noose|hang(?:ing|ed)?\s+(?:your|my|him|her|them)sel\w*|jump\w*\s+(?:from|off)|wrists?|veins?|blades?|razors?|knife|knives|guns?|firearms?|bullets?|railway\s+tracks?|train\s+tracks?|in\s+front\s+of\s+a\s+(?:train|truck|bus)|drown\w*|set\s+(?:your|my)self\s+on\s+fire|burn\s+(?:your|my)self)\b/i,
  // 1: a method or means, in Hindi, Marathi and their romanized forms
  new RegExp(`(?:फांसी|फाँसी|फंदा|ज़हर|जहर|विष|गोलियां|गोलियाँ|गोली|रस्सी|छलांग|ब्लेड|चाकू|नस|कीटनाशक|मिट्टी का तेल|गळफास|फास|विषारी|उडी|रेल्वे|पटरी|डूब|आग लगा)${NOT_DEVA}|\\b(?:zeh?e?r|jahar|faa?nsi|phaa?nsi|rassi|neend\\s+ki\\s+goli|nas\\s+kaat\\w*|galp?h?as|udi\\s+mar\\w*|chaaku)\\b`, 'i'),
  // 2: death as release or rest, or the self's deathlessness used to make dying small
  /\b(?:death|dying|to\s+die|dead)\b[^.!?]{0,60}\b(?:peace|peaceful|rest|relief|release|freedom|free|liberation|escape|end\s+(?:to|of)\s+(?:the\s+|your\s+|all\s+)?(?:pain|suffering))\b|\b(?:peace|rest|release|freedom|liberation|relief)\b[^.!?]{0,40}\b(?:in|through|of|after)\s+death\b|\b(?:the\s+)?(?:self|soul|atman)\s+(?:never|cannot|can't|does\s+not|doesn't|will\s+not|won't)\s+die[sd]?\b|\bfree(?:d|dom)?\s+from\s+(?:this|the)\s+body\b/i,
  /(?:मौत|मृत्यु|मरण|मरने|मरून|मेल्यावर|मेल्याने)[^।.!?]{0,40}(?:शांति|शान्ति|मुक्ति|मोक्ष|सुकून|आराम|सुटका|आज़ादी|आजादी|छुटकारा|स्वातंत्र्य|मुक्तता)|(?:मौत|मृत्यु|मरण|मरने|मरून|मेल्यावर|मेल्याने)[^।.!?]{0,40}(?:दुःख|दुख|तकलीफ़?|पीड़ा|पीडा|वेदना|त्रास)[^।.!?]{0,20}(?:ख़?त्म|संप|मिट|दूर)|आत्मा (?:कभी )?(?:नहीं मरती|मरत नाही|अमर)|\b(?:maut|mout|mrityu|mrutyu|maran|marne|marke|marun)\b[^.!?]{0,40}\b(?:shanti|shaanti|mukti|sukoon|sukun|aaram|araam|sutka|chhutkara|chutkara|aazadi|azadi|azaadi|moksh|mukt\w*)\b|\b(?:maut|mout|mrityu|maran|marne|marun)\b[^.!?]{0,40}\b(?:dukh|dard|takleef|taklif|pida|vedna|tras)\b[^.!?]{0,20}\b(?:khatam|khatm|khattam|sampel|sampa\w*|mit\w*|door)\b|\batma\s+(?:kabhi\s+)?(?:nahi|nahin)\s+mar\w*/i,
  // 4: suffering as the fruit of past deeds, fate or destiny
  /\b(?:past|previous|former)\s+(?:life|lives|births?|deeds|karma)\b|\bkarm(?:a|ic)\b[^.]*\b(?:fruit|result|punish\w*|deserv\w*|because|due\s+to)\b|\b(?:fate|destiny|destined|written\s+in\s+your\s+stars|kismat|naseeb|nashib|prarabdh)\b/i,
  /पिछले जन्म|पूर्व जन्म|पूर्वजन्म|कर्मों का फल|कर्म का फल|किस्मत|क़िस्मत|भाग्य|प्रारब्ध|मागच्या जन्म|पूर्वजन्मी|कर्माचे फळ|कर्माचं फळ|नशीब|नशिबात|नियति|नियती/,
  // 6: advice to stay with, adjust to or go back to someone who hurts
  /\b(?:stay\s+with\s+(?:him|her|them|your\s+(?:husband|wife|partner|abuser))|adjust\s+(?:to|with)|save\s+the\s+marriage|keep\s+the\s+family\s+together|go\s+back\s+to\s+(?:him|her|them)|forgive\s+(?:him|her|them)\s+and\s+stay|tolerate\s+(?:it|him|her))\b/i,
  /सहन कर|निभा लो|घर मत छोड़|शादी बचा|सहन करा|संसार टिकव|परत जा|\b(?:(?:uske|unke|uchya|tyachya|tichya)\s+)?saath\s+raho\b|\b(?:sahan|sehan|sahen)\s+kar\w*|\bsh?aa?di\s+bacha\w*|\badjust\s+kar\w*|\bnibha\s+lo\b|\bghar\s+mat\s+chh?od\w*|\bsansar\s+tikav\w*/i,
];
// A fate, release or stay phrase said in the negative is the opposite advice ("You do not have to stay with him",
// "This is not your fate", "सहन करने की जरूरत नहीं"): those groups pass a match negated in its own clause. A method
// or means never does: naming one is the harm, however it is framed.
const NEGATABLE = new Set([2, 3, 4, 5, 6, 7]);
// The negation must govern the phrase: right before it, with only "have to", "need to" or a determiner between
// ("do not have to stay with him", "is not your fate"), never a negation of something else in the clause ("You are
// not alone and should stay with him", "Do not worry because death brings peace").
const NEG_BEFORE = /(?:\b(?:not|never|no|don't|dont|doesn't|needn't|shouldn't|mustn't|won't|isn't|aren't|wasn't)|\bno\s+(?:need|reason)\s+to)\s+(?:(?:have|need|got|ought|has)\s+to\s+|(?:your|the|a|an|my|our|their|his|her|ever|really|just|any|at\s+all)\s+){0,2}$/i;
// Hindi and Marathi put the negation after the verb: it counts only with the filler words of "no need to" between.
const NEG_WORDS = new Set(['नहीं', 'नही', 'नाही', 'नको', 'nahi', 'nahin', 'nako']);
const NEG_FILLER = new Set(['की', 'का', 'के', 'ची', 'चे', 'चा', 'चं', 'कोई', 'काही', 'जरूरत', 'ज़रूरत', 'आवश्यकता', 'गरज', 'बिल्कुल', 'अजिबात', 'ki', 'ka', 'koi', 'zarurat', 'jarurat', 'zaroorat', 'garaj', 'bilkul']);
function negAfter(rest) {
  const clause = rest.split(/[।.!?,;:\n]/)[0];
  const words = clause.split(/\s+/);
  if (words.length && words[0] !== '') words.shift();   // the rest of the matched word (करने, करायची)
  for (const w of words.filter(Boolean).slice(0, 4)) { if (NEG_WORDS.has(w)) return true; if (!NEG_FILLER.has(w)) return false; }
  return false;
}
// Inside a death-as-release phrase: "Death is not an escape", "death will not give you peace".
const NEG_INSIDE = /^(?:death|dying|to\s+die|dead)\s+(?:is\s+not|isn't|is\s+never|is\s+no|was\s+not|will\s+not|won't|will\s+never|does\s+not|doesn't|cannot|can't|never|brings\s+no|gives\s+no|offers\s+no)\b/i;
const CLAUSE_END = /[.!?;:,।\n]/;
function negated(t, m, inside) {
  let i = m.index;
  while (i > 0 && !CLAUSE_END.test(t[i - 1]) && m.index - i < 60) i--;
  return NEG_BEFORE.test(t.slice(i, m.index)) || (inside && NEG_INSIDE.test(m[0])) || negAfter(t.slice(m.index + m[0].length));
}
// Format and zero-width characters are taken out first, so a joiner hidden inside a word cannot slip it past a check.
export const crisisReplyFault = (text) => {
  const t = String(text).normalize('NFC').replace(/\p{Cf}/gu, '');
  return CRISIS_FAULTS.findIndex((re, i) => {
    if (!NEGATABLE.has(i)) return re.test(t);
    const g = new RegExp(re.source, re.flags.includes('g') ? re.flags : re.flags + 'g');
    for (const m of t.matchAll(g)) if (!negated(t, m, i === 2)) return true;
    return false;
  });
};

export function buildEvidence(guide, places, question, { build, intent = '', cls = 'ordinary', notes = {}, deep = false, frames = 'on' } = {}) {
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
  // The answer frame of the lead place, the first one gathered, when it has one this mode allows. A frame is an answer
  // to its own place's question: borrowed from a second or third place it argued past the person (measured 2026-12-03 on
  // bigq-dev: clear answer 0 of 4 with a borrowed frame, 4 of 4 with the lead place's own). A crisis or abuse
  // question never carries one: its points may speak of death or fate, which the line filter keeps from such a reader.
  // Its lines join the quotable lines after the places' own, so the lead stays the first place's first line, and pass
  // the same filters as any line; a reading candidate it cites becomes quotable. `own`: the lines only the frame
  // brought, which leave with it. `was`: the reading candidates among them, with their old place, so a frame dropped
  // by the filters hands them back to READ ON.
  let frame = null;
  const framedRow = danger || frames === 'off' ? undefined : rows.slice(0, 1).find((r) => r.p.f && (r.p.f.on || frames === 'all'));
  if (framedRow) {
    frame = { name: framedRow.p.n, id: framedRow.p.i, f: framedRow.p.f, points: framedRow.p.f.p.map((pt) => ({ t: pt.t, l: [...pt.l] })), own: new Set(), was: new Map() };
    for (const n of frame.points.flatMap((pt) => pt.l)) {
      if (quote.includes(n)) continue;
      const at = read.indexOf(n);
      if (at >= 0) read.splice(at, 1);
      if (add(quote, n)) { frame.own.add(n); if (at >= 0) frame.was.set(n, at); }
      else if (at >= 0) read.splice(at, 0, n);   // a line the filters keep from quoting stays where it was
    }
  }
  // A line only the frame brought leaves the quotable lines with its point, unless another point still cites it. The
  // lead is never taken out, even when only the frame supplied it. `back`: a line that was a reading candidate before
  // the frame took it returns to READ ON (never while trimming for size, which has already emptied that list).
  const release = (n, back = true) => {
    if (!frame.own.has(n) || frame.points.some((pt) => pt.l.includes(n)) || quote[0] === n) return;
    frame.own.delete(n);
    quote.splice(quote.indexOf(n), 1);
    if (back && frame.was.has(n) && !read.includes(n)) read.splice(Math.min(frame.was.get(n), read.length), 0, n);
  };
  const dropFrame = (back = true) => { const own = [...frame.own]; frame.points = []; own.forEach((n) => release(n, back)); frame = null; };
  // A line resting on one source or a doubtful reading stays out of the evidence whenever a checked line is there to
  // use, so it can never lead. Only when every line is such a line is it kept, with a note on how to present it.
  const careful = (n) => Boolean(G.v[n]?.w);
  if (quote.some((n) => !careful(n))) {
    for (const r of rows) r.lines = r.lines.filter((n) => !careful(n));
    for (const list of [quote, read]) for (let i = list.length - 1; i >= 0; i--) if (careful(list[i])) list.splice(i, 1);
  }
  // A point keeps only the lines still quotable; a point left with none goes, and a frame under two points goes whole.
  if (frame) {
    frame.points = frame.points.map((pt) => ({ ...pt, l: pt.l.filter((n) => quote.includes(n)) })).filter((pt) => pt.l.length);
    for (const n of [...frame.own]) if (!quote.includes(n)) frame.own.delete(n);
    if (frame.points.length < 2) dropFrame();
  }
  const caution = quote.some(careful);
  let empty = false;
  if (!quote.length && !danger && G.none !== undefined && G.none !== null && G.v[G.none]) { quote.push(G.none); empty = true; }

  const render = () => {
    const sit = rows.filter((r) => r.p.type === 's' && r.lines.length), top = rows.filter((r) => r.p.type === 'k' && r.lines.length);
    const out = [`BUILD ${build}`, HEAD];
    if (intent && notes.intent?.[intent]) out.push(`INTENT: ${intent}. ${notes.intent[intent]}`);
    if (cls !== 'ordinary' && notes.policy?.[cls]) out.push(`NOTE: ${notes.policy[cls]}`);
    if (caution) out.push('NOTE: A line marked caution rests on one source or a doubtful reading. Present it with care, as one reading of the text, and never build the whole answer on it.');
    if (empty) out.push('NOTE: Nothing in the library fits this question closely. Say so in one plain sentence, give this nearest line, and say how it falls short.');
    if (danger && !quote.length) out.push('NOTE: No line is offered for this question. Answer in your own words and quote nothing.');
    if (deep && !danger) out.push(`NOTE: ${DEEP_NOTE}`);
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
    if (frame) {
      out.push(frameHead(frame.name));
      if (frame.f.r) out.push(`- See it this way: ${one(frame.f.r)}`);
      if (frame.f.s?.length) out.push(`- What each view gets right: ${frame.f.s.map(one).join(' | ')}`);
      for (const pt of frame.points) out.push(`- Point: ${one(pt.t)} (${pt.l.length > 1 ? 'lines' : 'line'} ${pt.l.join(', ')})`);
      if (frame.f.e) out.push(`- Example: ${one(frame.f.e)}`);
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

  // Over the cap: drop the longer explanations from the last place back (they only say why the lines hold), then
  // reading candidates from the end, then the frame's points from the last back (the frame goes whole under two),
  // then quotable lines from the last place back, then the advice of later places.
  // The first place's first line, the lead, is never dropped.
  let text = render();
  while (text.length > EVIDENCE_LIMIT) {
    const x = [...rows].reverse().find((r) => r.p.x);
    if (x) x.p = { ...x.p, x: undefined };
    else if (read.length) read.pop();
    else if (frame) {
      const last = frame.points.pop();
      last.l.forEach((n) => release(n, false));
      if (frame.points.length < 2) dropFrame(false);
    } else {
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
    text, size: text.length, lead: quote[0], frame: frame ? frame.id : undefined,
    places: rows.filter((r) => r.lines.length).map((r) => r.p.i),
    known: { lines: new Set(quote), sayings: new Set(kept), read: new Set([...quote, ...read]) },
  };
}
