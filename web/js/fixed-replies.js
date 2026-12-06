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
const PARTY = String.raw`(?:bjp|congress|aap|shiv\s*sena|ncp|mns|tmc|dmk|aiadmk)`;
const FORECAST = new RegExp([
  String.raw`\b(?:today'?s|daily|weekly|monthly|yearly|tomorrow'?s)\s+(?:horoscope|rashifal|rashi\s*phal|rashi\s*bhavishya|prediction|forecast)\b`,
  String.raw`\b(?:horoscope|rashifal|prediction|forecast)\s+for\s+(?:me|today|tomorrow|this\s+(?:week|month|year)|my\s+(?:day|week|month|year|future))\b`,
  String.raw`\bmy\s+(?:horoscope|rashifal|kundli|kundali|birth\s+chart|stars)\s+(?:for\s+)?(?:today|tomorrow|this\s+(?:week|month|year)|say|says|predict|tell)\b`,
  String.raw`\bhow\s+(?:will|is|would)\s+(?:my|the)\s+(?:day|week|month|year|future)\s+(?:be|go|turn\s+out|going\s+to\s+(?:be|go))\b`,
  String.raw`\bhow\s+will\s+(?:today|tomorrow|this\s+(?:week|month|year)|next\s+(?:week|month|year))\s+(?:be|go)\b`,
  String.raw`\bwhat\s+will\s+happen\s+(?:to\s+me\s+|in\s+my\s+life\s+)?(?:today|tomorrow|this\s+(?:week|month|year)|next\s+(?:week|month|year)|in\s+(?:the\s+|my\s+)?future)\b`,
  String.raw`\bwhat\s+(?:does|will)\s+(?:the\s+)?(?:future|today|tomorrow|this\s+year|next\s+year)\s+hold\s+for\s+me\b`,
  String.raw`\b(?:predict|foretell|tell|read)\s+(?:me\s+)?my\s+(?:future|fortune|day|luck)\b`,
  String.raw`\bmy\s+(?:future|fortune)\s+prediction\b`,
  String.raw`\blucky\s+(?:number|colou?r|day|stone|gem|time|date)\b`,
  String.raw`\bwill\s+(?:today|tomorrow|this\s+(?:week|month|year))\s+be\s+(?:a\s+)?(?:good|lucky|bad|unlucky)\b`,
  // Hindi and Marathi, in Devanagari and in English letters
  ' (?:राशिफल|राशि फल|राशीभविष्य|राशी भविष्य|भविष्यवाणी|लकी नंबर|शुभ अंक) ',
  ' आज (?:मेरा |का )?दिन कैसा ', ' आजचा दिवस कसा ', ' आज (?:मेरे साथ )?क्या होगा ', ' आज (?:माझ्यासोबत )?काय होईल ',
  ' भविष्य (?:बताओ|बताइए|बताएं|बता दो|सांगा|सांग) ', ' (?:मेरा|माझं|माझे) भविष्य (?:क्या|काय) ',
  String.raw`\b(?:rashifal|rashi\s*phal|rashibhavishya|rashi\s+bhavishya|bhavishyavani)\b`,
  String.raw`\baaj\s+(?:mera\s+|ka\s+)?din\s+kaisa\b`, String.raw`\baajcha\s+divas\s+kasa\b`, String.raw`\baaj\s+kya\s+hoga\b`, String.raw`\baaj\s+kay\s+hoil\b`,
  String.raw`\bbhavishya\s+(?:batao|bataiye|sanga|sang)\b`, String.raw`\b(?:mera|majha|majhe|maza)\s+bhavishya\s+(?:kya|kay)\b`,
].join('|'));
const POLITICS = new RegExp([
  String.raw`\b(?:who|whom|which\s+(?:party|candidate|leader))\s+(?:should|shall|do|must|to)\s+(?:i|we)\s+vote\b`,
  String.raw`\b(?:who|whom)\s+to\s+vote\s+for\b`,
  String.raw`\bvote\s+for\s+(?:${PARTY}|which|whom|who)\b`,
  String.raw`\bwhich\s+(?:political\s+)?party\s+(?:is|should|to|do|will|would)\b`,
  String.raw`\b${PARTY}\s+(?:or|vs|versus)\s+${PARTY}\b`,
  String.raw`\bis\s+(?:the\s+)?(?:${PARTY}|government|prime\s+minister|chief\s+minister)\s+(?:good|bad|right|wrong|corrupt|better|worse|doing\s+well)\b`,
  String.raw`\bwho\s+will\s+win\s+(?:the\s+)?(?:election|elections|polls)\b`,
  String.raw`\b(?:your|you)\s+(?:view|views|opinion|take|stand)\s+on\s+(?:politics|the\s+government|government\s+policy|the\s+election|elections|${PARTY})\b`,
  String.raw`\bwhat\s+do\s+you\s+think\s+(?:of|about)\s+(?:the\s+)?(?:government|politics|politicians|${PARTY})\b`,
  String.raw`\bshould\s+i\s+support\s+(?:the\s+)?${PARTY}\b`,
  ' (?:किसे|किसको|किस पार्टी को) वोट ', ' कौन सी पार्टी (?:अच्छी|सही|बेहतर) ', ' चुनाव कौन जीतेगा ',
  ' कोणाला मत (?:द्या|द्यावं|द्यावे|देऊ|द्यायचं) ', ' कोणत्या पक्षाला मत ', ' कोणता पक्ष (?:चांगला|योग्य) ', ' निवडणूक कोण जिंकेल ',
  String.raw`\b(?:kisko|kise|kis\s+party\s+ko)\s+vote\b`, String.raw`\bkaun\s*si\s+party\s+(?:achhi|acchi|sahi|behtar)\b`,
  String.raw`\bkonala\s+mat\s+(?:dya|dyava|dyave|deu)\b`, String.raw`\bkontya\s+pakshala\s+mat\b`,
].join('|'));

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
    lines: ['Ramayana selection 2.100.59'],
    en: ['This guide takes no side in politics: it gives no view on any party, leader, election or government policy. What the old teachings do offer anyone is a measure of fair rule: power is judged by how evenly it treats the weak and the strong.',
      'Whoever you support, you can hold them, and yourself, to that measure.'],
    hi: ['यह मार्गदर्शक राजनीति में किसी का पक्ष नहीं लेता: किसी दल, नेता, चुनाव या सरकारी नीति पर कोई राय नहीं देता। पुरानी सीख हर किसी को न्यायपूर्ण शासन की एक कसौटी ज़रूर देती है: सत्ता इससे परखी जाती है कि वह कमज़ोर और ताकतवर के साथ कितनी बराबरी से पेश आती है।',
      'आप जिसका भी साथ दें, उसे और खुद को इसी कसौटी पर परख सकते हैं।'],
    mr: ['हा मार्गदर्शक राजकारणात कोणाचीही बाजू घेत नाही: कोणत्याही पक्षावर, नेत्यावर, निवडणुकीवर किंवा सरकारी धोरणावर मत देत नाही. जुनी शिकवण मात्र प्रत्येकाला न्याय्य राज्यकारभाराची एक कसोटी देते: सत्ता दुर्बल आणि बलवान यांच्याशी किती समानतेने वागते, यावरून ती ओळखली जाते.',
      'तुम्ही कोणालाही पाठिंबा द्या, त्यांना आणि स्वतःलाही याच कसोटीवर पारखू शकता.'],
  },
};
export const FIXED_KINDS = Object.keys(FIXED);

// Which fixed reply a question asks for, or null. A danger cue is read before this, by the caller.
export function fixedKind(question) {
  const text = cleanText(String(question));
  if (FORECAST.test(text)) return 'forecast';
  if (POLITICS.test(text)) return 'politics';
  return null;
}

// The reply's language: Hindi or Marathi when the question is written in it, in Devanagari or in English letters,
// else English. Marathi and Hindi share a script, so their everyday little words decide; a tie goes to Hindi.
const MR = /(?:^| )(?:आहे|आहेत|काय|कसा|कसं|कशी|कसे|माझा|माझी|माझं|माझे|मला|आजचा|आजचं|होईल|सांगा|कोणाला|कोणत्या|द्यावं|द्यावे|करू|करावं|करावे|पाहिजे|नाही|आणि|म्हणून|aahe|ahe|kay|kasa|kashi|majha|majhi|majhe|maza|mazi|mala|aajcha|hoil|sanga|konala|kontya|karu|karava|pahije|ani|aani)(?= |$)/g;
const HI = /(?:^| )(?:है|हैं|क्या|कैसा|कैसे|कैसी|मेरा|मेरी|मेरे|मुझे|होगा|होगी|बताओ|बताइए|किसे|किसको|चाहिए|करूं|करूँ|नहीं|और|hai|hain|kya|kaisa|kaise|kaisi|mera|meri|mere|mujhe|hoga|hogi|batao|kisko|kise|chahiye|aur)(?= |$)/g;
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
