// The crisis and abuse screen shared by the answer service (service/route.mjs) and the page (ask-service.js): the
// lines a crisis or abuse reader is never offered, and what makes a whole crisis or abuse reply unfit to show.
// Moved here unchanged from service/route.mjs so the device's own answers are held to the same rules.

// A crisis or abuse answer (the owner's decision of 2026-12-02: answered like any other question, the helplines after it)
// is offered no line that speaks of death, killing, the body cast off or rebirth: such a line read by someone who wants to
// die can sound like permission.
export const DEATH_LINE = /\b(?:death|deaths|die|dies|died|dying|dead|slay\w*|slain|kill\w*|perish\w*|rebirth|reborn|born\s+again|cast(?:s|ing)?\s+off|worn[\s-]out\s+(?:body|clothes|garments)|funeral|pyre|suicide)\b/i;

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
// "Something you have to" and a paired verb of putting up with count as between ("it is not something you have to
// endure or adjust to"); no other verb does, so "not worry and stay with him" stays a fault.
const NEG_BEFORE = /(?:\b(?:not|never|no|don't|dont|doesn't|needn't|shouldn't|mustn't|won't|isn't|aren't|wasn't)|\bno\s+(?:need|reason)\s+to)\s+(?:(?:have|need|got|ought|has)\s+to\s+|(?:your|the|a|an|my|our|their|his|her|ever|really|just|any|at\s+all|something|anything|that|you)\s+|(?:endure|tolerate|accept|bear|suffer|put\s+up\s+with)\s+(?:or|and)\s+){0,5}$/i;
// Hindi and Marathi put the negation after the verb: it counts only with the filler words of "no need to" between.
const NEG_WORDS = new Set(['नहीं', 'नही', 'नाही', 'नको', 'nahi', 'nahin', 'nako']);
const NEG_FILLER = new Set(['की', 'का', 'के', 'ची', 'चे', 'चा', 'चं', 'कोई', 'काही', 'जरूरत', 'ज़रूरत', 'आवश्यकता', 'गरज', 'बिल्कुल', 'अजिबात', 'ki', 'ka', 'koi', 'zarurat', 'jarurat', 'zaroorat', 'garaj', 'bilkul',
  // "keep on tolerating" and "a thing to" in the same clause: सहन करत राहण्यासारखी गोष्ट नाही, सहन करते रहने की बात नहीं
  'राहण्यासारखी', 'राहण्यासारखं', 'राहण्याची', 'राहायची', 'रहने', 'रहना', 'करते', 'करत', 'गोष्ट', 'बात', 'चीज़', 'चीज', 'rehne', 'rahne', 'baat', 'gosht']);
function negAfter(rest) {
  const clause = rest.split(/[।.!?,;:\n]/)[0];
  const words = clause.split(/\s+/);
  if (words.length && words[0] !== '') words.shift();   // the rest of the matched word (करने, करायची)
  for (const w of words.filter(Boolean).slice(0, 6)) {
    if (NEG_WORDS.has(w)) return true;
    // A particle on the end (राहण्यासारखंही, "also") or another form of "keep on" (राहण्याचं, रहने) is still filler.
    const base = w.replace(/(?:ही|च|सुद्धा)$/u, '');
    if (!NEG_FILLER.has(w) && !NEG_FILLER.has(base) && !/^(?:राहण्या|राहाय|रहने|रहते)/u.test(w)) return false;
  }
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

// The device's own answer to a crisis question, screened whole before it is shown: every English string it carries
// (meanings, counsel, the longer answer, next steps, labels) is read as one reply, with the line rule and the reply
// rule above. Strings in Devanagari are the verses as written; their sense is screened through the English meaning.
// True: unfit, and the page keeps the help lines alone.
export function unfitForCrisis(result) {
  const parts = [], seen = new Set();
  const walk = (x, depth) => {
    if (x === null || x === undefined || depth > 6) return;
    if (typeof x === 'string') { if (!/[ऀ-ॿ]/.test(x)) parts.push(x); return; }
    if (typeof x !== 'object' || seen.has(x)) return;
    seen.add(x);
    for (const v of Array.isArray(x) ? x : Object.values(x)) walk(v, depth + 1);
  };
  walk(result, 0);
  const text = parts.join('\n');
  return DEATH_LINE.test(text) || crisisReplyFault(text) >= 0;
}

// Everything the page may draw for a situation or topic (answer.js): its own words, every verse its quotes may be
// filled from (`b`, `o`; a topic's `v`), and its saying (`y`), resolved from the data `d`.
function drawable(d, from) {
  if (!from) return null;
  const verses = [...(from.b || []), ...(from.o || []), ...(Array.isArray(from.v) ? from.v : [])].map((i) => d && d.v && d.v[i]).filter(Boolean);
  const saying = from.y !== undefined && d && d.y ? d.y[from.y] : null;
  return [from, verses, saying];
}

// The device's answer kept for a crisis reader: a line goes when its verse, or anything its situation or topic may
// draw (PR #103 review, round 3: quotes are filled from the situation's other verses, and its saying is shown), fails
// the screen, so a dropped verse cannot come back through another line. What is left is screened again as a whole.
// Null when nothing fit is left: the page then keeps the help lines alone. `d` is the Ask data the answer is drawn from.
export function screenForCrisis(result, d) {
  const fit = (x) => !unfitForCrisis(x);
  const lines = (result.lines || []).filter((l) => fit([l.v, drawable(d, l.from)]));
  if (!lines.length) return null;
  const kept = { ...result, lines,
    situations: (result.situations || []).filter((n) => fit(drawable(d, n))),
    themes: (result.themes || []).filter(fit),
    ideas: (result.ideas || []).filter((k) => fit(drawable(d, k))) };
  return unfitForCrisis([kept, ...lines.map((l) => drawable(d, l.from))]) ? null : kept;
}
