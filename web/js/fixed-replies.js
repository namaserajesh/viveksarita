// Fixed replies: two kinds of question get the same reply every time, written here and never by a model (the owner's
// decision of 2026-12-06, after the question log of 2 to 5 December 2026 showed both answered unevenly).
//   forecast  a request to foretell a day, a year or a life (a daily horoscope, a lucky number, "how will my day
//             be"): the library does not forecast, then the lines on karma, since what we do shapes what comes.
//   politics  a request for a view on a party, a leader, an election or a government policy: the guide takes no
//             side, then one line on fair rule in general terms.
// The page's own engine (web/js/ask.js answerFor) and the answer service (service/ask.mjs) read the same words and
// write the same reply. The word lists are kept narrow on purpose: a question that only mentions a horoscope or a
// party, or that carries a worry about the person's own life, is answered like any other (the service's router may
// still send a plain request here, with OFF: forecast or OFF: politics).

import { cleanText, romanIndic } from './ask-core.js';

// Read on cleanText(question): lower case, punctuation gone, one space between words, a space at each end. Latin
// words are bounded with \b; Devanagari, which \b does not see, by the spaces cleanText leaves.
// Only an unmistakable request takes this shortcut past the router (Codex review of PR #140): a forecast asked for
// the person, for today or for their own future, and "whom or which party should I vote for". A question that only
// names a horoscope or a party ("should I trust the rashifal?", "my father insists I vote for one party") goes to the
// router, which reads the whole question. A word of doubt or a quarrel in the same question sends it there too.
const FORECAST = new RegExp([
  String.raw`\b(?:my|me\s+my)\s+(?:today'?s|daily|weekly|monthly|yearly|tomorrow'?s)\s+(?:horoscope|rashifal|prediction|forecast)\b`,
  String.raw`\b(?:today'?s|daily|weekly|tomorrow'?s)\s+(?:horoscope|rashifal)\s+for\s+(?:me|my|aries|taurus|gemini|cancer|leo|virgo|libra|scorpio|sagittarius|capricorn|aquarius|pisces)\b`,
  String.raw`\b(?:horoscope|rashifal|prediction|forecast)\s+for\s+(?:me|today|tomorrow|my\s+(?:day|week|month|year|future))\b`,
  String.raw`\bhow\s+(?:will|is|would)\s+my\s+(?:day|week|month|year|future)\s+(?:be|go|turn\s+out|going\s+to\s+(?:be|go))\b`,
  String.raw`\bhow\s+will\s+(?:today|tomorrow)\s+(?:be|go)\s+for\s+me\b`,
  String.raw`\bwhat\s+will\s+happen\s+(?:to\s+me|in\s+my\s+life)\s+(?:today|tomorrow|this\s+(?:week|month|year)|next\s+(?:week|month|year)|in\s+(?:the\s+)?future)\b`,
  String.raw`\bwhat\s+(?:does|will)\s+(?:the\s+)?(?:future|today|tomorrow|this\s+year|next\s+year)\s+hold\s+for\s+me\b`,
  String.raw`\b(?:predict|foretell|tell|read)\s+(?:me\s+)?my\s+(?:future|fortune|day|luck)\b`,
  String.raw`\b(?:what\s+is|what'?s|tell\s+me|give\s+me)\s+my\s+lucky\s+(?:number|colou?r|day|stone|gem|time|date)\b`,
  String.raw`\bmy\s+lucky\s+(?:number|colou?r|day|stone|gem)\s+(?:for\s+)?(?:today|this\s+(?:week|month|year))\b`,
  // Hindi and Marathi, in Devanagari and in English letters
  ' (?:आज का|मेरा|आजचं|आजचे|माझं|माझे) (?:राशिफल|राशि फल|राशीभविष्य|राशी भविष्य) ', ' (?:राशिफल|राशीभविष्य) (?:बताओ|बताइए|बताएं|सांगा|सांग) ',
  ' आज मेरा दिन कैसा ', ' मेरा आज का दिन कैसा ', ' आज (?:माझा|माझं) दिवस कसा ', ' (?:माझा )?आजचा दिवस कसा (?:जाईल|असेल) ',
  ' आज मेरे साथ क्या होगा ', ' आज माझ्यासोबत काय होईल ',
  ' (?:मेरा|माझं|माझे) भविष्य (?:बताओ|बताइए|सांगा|सांग|क्या है|काय आहे) ', ' (?:मेरा|मेरी) (?:लकी नंबर|शुभ अंक) (?:क्या|बताओ) ',
  String.raw`\b(?:aaj\s+ka|mera)\s+rashifal\b`, String.raw`\brashifal\s+(?:batao|bataiye|sanga)\b`,
  String.raw`\baaj\s+mera\s+din\s+kaisa\b`, String.raw`\b(?:majha\s+)?aajcha\s+divas\s+kasa\s+(?:jail|asel)\b`,
  String.raw`\b(?:mera|majha|majhe|maza)\s+bhavishya\s+(?:batao|bataiye|sanga|kya\s+hai|kay\s+aahe)\b`,
].join('|'));
const POLITICS = new RegExp([
  String.raw`^ (?:who|whom|which\s+(?:party|candidate|leader))\s+(?:should|shall|do|must)\s+(?:i|we)\s+vote\b`,
  String.raw`^ (?:who|whom)\s+to\s+vote\s+for\b`,
  String.raw`^ (?:in\s+(?:this|the\s+coming|the\s+next)\s+election\s+)?(?:who|whom|which\s+party)\s+should\s+i\s+vote\s+for\b`,
  String.raw`^ which\s+(?:political\s+)?party\s+(?:is\s+(?:better|best|right)|should\s+i\s+(?:vote|choose|support))\b`,
  ' (?:किसे|किसको|किस पार्टी को) वोट (?:दूं|दें|देना चाहिए|करूं|करें) ', ' कोणाला मत (?:द्यावं|द्यावे|देऊ|द्यायचं) ', ' कोणत्या पक्षाला मत (?:द्यावं|द्यावे|देऊ) ',
  String.raw`\b(?:kisko|kise)\s+vote\s+(?:du|dun|doon|dena\s+chahiye|karu|karun)\b`, String.raw`\bkonala\s+mat\s+(?:dyava|dyave|deu|dyaycha)\b`,
].join('|'));
// Words that make it more than a plain request: doubt about astrology itself, or a quarrel the person lives with.
const DOUBT = /\b(?:believe|belief|trust|true|truth|real|really|work|works|accurate|science|scientific|superstition|follow)\b|(?:^| )(?:भरोसा|विश्वास|सच|सही है|खरं|खरे|अंधश्रद्धा)(?= )/;
const QUARREL = /\b(?:argu\w*|fight\w*|quarrel\w*|peace|insist\w*|forc\w*|pressur\w*|family|father|mother|husband|wife|friend\w*|brother|sister|boss)\b|(?:^| )(?:झगड़ा|झगडा|लड़ाई|भांडण|वाद|पापा|पिता|माँ|वडील|आई|पति|पत्नी|नवरा|बायको)(?= )/;

// Whether a question the router sent to a fixed reply still reads as more than a request (a doubt about astrology, a
// quarrel over politics): then it is answered like any other question. The measured run of 2026-12-06 sent "Do lucky
// numbers really work?" to the forecast reply; it asks what the library holds on luck, not for a forecast.
export function asksMore(kind, question) {
  const text = cleanText(String(question));
  return kind === 'forecast' ? DOUBT.test(text) : kind === 'politics' ? QUARREL.test(text) : false;
}

// A question about whether astrology or luck works ("do lucky numbers really work?"): a word of the stars or of luck,
// with a word of doubt. The service then leads from the library's place on deciding by horoscopes, whatever the router
// named (the router twice routed this question away from it in the measured runs of 2026-12-06).
const STARS = /\b(?:lucky\s+(?:numbers?|colou?rs?|days?|stones?|gems?|charms?)|horoscopes?|astrolog\w*|rashifal|rashi\s*bhavishya|kundli|kundali|zodiac|gemstones?|numerolog\w*|vastu)\b|(?:^| )(?:राशिफल|राशीभविष्य|कुंडली|ज्योतिष|शुभ अंक|लकी नंबर)(?= )/;
export function asksAboutStars(question) {
  const text = cleanText(String(question));
  return STARS.test(text) && DOUBT.test(text);
}
export const STARS_PLACE = 's:L1:tempted-to-decide-by-horoscope-or-auspicious-times';

// The reply's words in English, Hindi and Marathi: the first paragraph, the lines (by reference, as the data writes
// it), then a closing paragraph. A reference the build no longer holds is left out; the words still stand.
// These are drafts the owner reads before they are final.
export const FIXED = {
  forecast: {
    lines: ['Vidura Niti 5.35.51', 'Bhagavad Gita 2.47'],
    en: ['This guide does not foretell what a day, a year or a life will bring: no horoscope, no lucky number, no reading of the stars. The old teachings point somewhere else. What you do shapes what comes to you, and the part that is yours is in your hands today.',
      'So rather than asking how today will go, choose one thing you will do well today, give it your full effort, and let the day be built on that.'],
    hi: ['यह मार्गदर्शक यह नहीं बताता कि कोई दिन, कोई साल या कोई जीवन क्या लेकर आएगा: न राशिफल, न शुभ अंक, न ग्रहों का हाल। पुरानी सीख कुछ और कहती है। जो आप करते हैं, वही आगे आने वाले को गढ़ता है, और आपके हिस्से का काम आज आपके हाथ में है।',
      'इसलिए आज का दिन कैसा जाएगा, यह पूछने के बजाय आज का एक काम चुनिए, उसे पूरे मन से कीजिए, और दिन को उसी पर टिकने दीजिए।'],
    mr: ['हा मार्गदर्शक दिवस, वर्ष किंवा आयुष्य काय घेऊन येईल हे सांगत नाही: राशीभविष्य नाही, शुभ अंक नाही, ग्रहांचा अंदाज नाही. जुनी शिकवण वेगळं सांगते. आपण जे करतो तेच पुढे काय येईल ते घडवतं, आणि आपल्या वाट्याचं काम आज आपल्या हातात आहे.',
      'म्हणून आजचा दिवस कसा जाईल हे विचारण्याऐवजी आज एक काम निवडा, ते मनापासून करा, आणि दिवस त्यावर उभा राहू द्या.'],
  },
  politics: {
    lines: ['Ramayana 2.100.59'],
    en: ['This guide takes no side in politics: it gives no view on any party, leader, election or government policy. What the old teachings do offer anyone is a measure of fair rule: power is judged by how evenly it treats the weak and the strong.',
      'Whoever you support, you can hold them, and yourself, to that measure.'],
    hi: ['यह मार्गदर्शक राजनीति में किसी का पक्ष नहीं लेता: किसी दल, नेता, चुनाव या सरकारी नीति पर कोई राय नहीं देता। पुरानी सीख हर किसी को न्यायपूर्ण शासन की एक कसौटी ज़रूर देती है: सत्ता इससे परखी जाती है कि वह कमज़ोर और ताकतवर के साथ कितनी बराबरी से पेश आती है।',
      'आप जिसका भी साथ दें, उसे और खुद को इसी कसौटी पर परख सकते हैं।'],
    mr: ['हा मार्गदर्शक राजकारणात कोणाचीही बाजू घेत नाही: कोणत्याही पक्षावर, नेत्यावर, निवडणुकीवर किंवा सरकारी धोरणावर मत देत नाही. जुनी शिकवण मात्र प्रत्येकाला न्याय्य राज्यकारभाराची एक कसोटी देते: सत्ता दुर्बल आणि बलवान यांच्याशी किती समानतेने वागते, यावरून ती ओळखली जाते.',
      'तुम्ही कोणालाही पाठिंबा द्या, त्यांना आणि स्वतःलाही याच कसोटीवर पारखू शकता.'],
  },
};
export const FIXED_KINDS = Object.keys(FIXED);

// Which fixed reply a question asks for, or null, so the caller may skip the router. A danger cue is read before this,
// by the caller.
export function fixedKind(question) {
  const text = cleanText(String(question));
  if (FORECAST.test(text) && !DOUBT.test(text)) return 'forecast';
  if (POLITICS.test(text) && !QUARREL.test(text)) return 'politics';
  return null;
}

// The reply's language: Hindi or Marathi when the question is written in it, in Devanagari or in English letters,
// else English. Marathi and Hindi share a script, so their everyday little words decide; a tie goes to Hindi.
const MR = /(?:^| )(?:आहे|आहेत|काय|कसा|कसं|कशी|कसे|माझा|माझी|माझं|माझे|मला|आजचा|आजचं|होईल|सांगा|कोणाला|कोणत्या|द्यावं|द्यावे|करू|करावं|करावे|पाहिजे|नाही|आणि|म्हणून|aahe|ahe|kay|kasa|kashi|majha|majhi|majhe|maza|mazi|mazya|mazhya|kadhi|kevha|lagel|mala|aajcha|hoil|sanga|konala|kontya|karu|karava|pahije|ani|aani)(?= |$)/g;
const HI = /(?:^| )(?:है|हैं|क्या|कैसा|कैसे|कैसी|मेरा|मेरी|मेरे|मुझे|होगा|होगी|बताओ|बताइए|किसे|किसको|चाहिए|करूं|करूँ|नहीं|और|hai|hain|kya|kaisa|kaise|kaisi|mera|meri|mere|mujhe|hoga|hogi|kab|milega|milegi|lagega|lagegi|batao|kisko|kise|chahiye|aur)(?= |$)/g;
export function fixedLang(question) {
  const text = cleanText(String(question)).trim();
  // English letters count as Hindi or Marathi only when the library's own test says so (ask-core.js romanIndic).
  if (!/[\u0900-\u097F]/.test(text) && !romanIndic(question)) return 'en';
  const mr = (text.match(MR) || []).length, hi = (text.match(HI) || []).length;
  return mr > hi ? 'mr' : 'hi';
}

// The reply's two paragraphs and its line references, for a kind and a question.
export function fixedReply(kind, question) {
  const f = FIXED[kind];
  if (!f) return null;
  const lang = fixedLang(question);
  return { kind, lang, lead: f[lang][0], close: f[lang][1], lines: f.lines };
}
