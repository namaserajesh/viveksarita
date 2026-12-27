// Word handling shared by everything that reads a question: the home page's topics wheel now, the
// Ask engine next. Moved unchanged from the explorer page (docs/index.html).

// Hindi and Marathi typed in English letters: the little words of a question ("mujhe ... aata hai", "mala ... vatate").
// Unknown to the engine they were read as near spellings of English cues ("karta" as karma, "paise" as praise), so
// they are stop words; none is an English word or a cue in docs/ask/lexicon.tsv.
export const ROMAN_WORDS = (
  'mujhe mujhko mujh mujhme mera meri mere hamara hamari humko hai hain tha thi kya kaise kaisa kaisi kyun ' +
  'kyon kyu karu karun karoon karna karta karti karte rehta rehti raha rahi rahe hota hoti hote gaya gayi ' +
  'gaye nahi nahin bahut bohot bahot aata aati aate mein aur bhi yeh woh kuch kuchh kahan apna apni apne ' +
  'iski uski koi kisi sakta sakti sakte chahiye chahta chahti lagta lagti baat liye wajah mala majha majhi ' +
  'majhe majhya mazha mazhi maza mazi amhi aahe aahet ahet nahiye kasa kashi kase karto kartoy karaycha ' +
  'karayche hoto zala zali zale zalo khup ajun nehmi konta konala kahi kahich vatate vatta vatato vattat ' +
  'yeto yete gheto ghete aste asto yachi yacha ' +
  // Seen in the question log of 2-5 Dec 2026, typed so and missed ("mazya navryala job kadhi lagel" was answered in
  // Devanagari, then every line dropped as script): 'my' as mazya, 'when' and the future tense of both languages.
  'mazya mazhya majya aaplya aplya kadhi kevha hoil lagel pahije kab hoga hogi lagega lagegi milega milegi').split(' ');

// Words that carry no topic. "should" and "not" stay out of single-word matching but still count inside
// phrase cues such as "should i" and "do not want to live", which are matched on the whole sentence.
export const STOP = new Set([...('i im ive me my mine myself we our us you your he him his she her it its they them their a an the and or but if so of to in on at for with ' +
  'about from by as is am are was were be been being have has had do does did not no nor very really just can cant could would should will wont shall may might must ' +
  'this that these those there here what which who whom how why when where all any some more most such than too also only own same into over under again then once ' +
  'up out off get got feel feels feeling felt keep keeps know like make going go want much many even still ever every something anything nothing everything one way ' +
  // Verbs and fillers of a "how to" question. They say nothing about its subject, and matched on their own they
  // pulled answers from situations that merely share the word ("deal with my wife", "dealing falsely").
  'deal dealing dealt handle handling raise raised raising better become becoming became improve improving need needs thing things person good reach reaching reached').split(' '), ...ROMAN_WORDS]);

// A question in Hindi or Marathi typed in English letters is answered in Devanagari, in its own language (the
// owner's decision of 2026-12-03). It is one when it holds no
// Devanagari and at least two different little words of those languages: ROMAN_WORDS, or a short one too common in
// them to be chance (hai, ka, ki, ahe), one of them not also an English word; in a question of six words or fewer
// that one is enough. An English question with one borrowed
// word ("what is karma") stays English.
const ROMAN_SHORT = ['hai', 'ka', 'ki', 'ke', 'ko', 'se', 'ne', 'mi', 'la', 'ahe', 'kay', 'ani', 'aani', 'tu', 'tum', 'aap', 'mhanje', 'yaar',
  // the everyday verb endings, pronouns and joining words of both languages
  'hoon', 'hun', 'hu', 'main', 'hum', 'deta', 'deti', 'dete', 'rahta', 'rahti', 'rahto', 'rahte', 'lagat', 'lagte', 'vatte', 'vatat',
  'karave', 'karava', 'kara', 'milel', 'milta', 'milti', 'ashi', 'asa', 'ase', 'aamhi', 'amhala', 'aamchya', 'roj', 'pe', 'kal', 'ab',
  'abhi', 'phir', 'agar', 'lekin', 'magar', 'kyunki', 'kyonki', 'jaise', 'majhyat', 'majhyavar', 'majhyakadun', 'tujhe', 'tujha',
  'tumhala', 'tumcha', 'mujhse', 'usse', 'unse', 'hota', 'yetay', 'jaata', 'jaati', 'jato', 'jate'];
const ROMAN_MARKERS = new Set([...ROMAN_WORDS, ...ROMAN_SHORT]);
const ROMAN_SHORT_WORDS = 6;   // a question this short needs only one marker that is no English word
// Markers that are also English words or names ("Is Kay the main one?"): they count, but never alone.
const ROMAN_ALSO_ENGLISH = new Set(['main', 'kay', 'pe', 'ab', 'hum', 'kal', 'la', 'mi', 'ne', 'se', 'ko', 'tu', 'hu', 'ka', 'ki', 'ke',
  'asa', 'ase', 'kara', 'ashi', 'kab', 'kadhi']);   // Kab, a name; kadhi, a dish
export function romanIndic(question) {
  const text = String(question);
  if (/[\u0900-\u097F]/.test(text)) return false;
  const words = cleanText(text).split(' ').filter(Boolean);
  const found = new Set(words.filter((w) => ROMAN_MARKERS.has(w)));
  const sure = [...found].some((w) => !ROMAN_ALSO_ENGLISH.has(w));
  // A short question has few little words ("karj aahe", "yashanantar garv vatato"): one that is no English word is enough.
  return sure && (found.size >= 2 || words.length <= ROMAN_SHORT_WORDS);
}

export function stem(w) {
  w = w.replace(/'s$/, '').replace(/'/g, '');
  if (w.length > 4 && /ies$|ied$/.test(w)) return w.slice(0, -3) + 'y';
  if (w.length > 6 && w.endsWith('ful')) w = w.slice(0, -3);   // successful, peaceful
  if (w.length > 5 && w.endsWith('ing')) w = w.slice(0, -3);
  else if (w.length > 4 && w.endsWith('ed')) w = w.slice(0, -2);
  else if (w.length > 3 && w.endsWith('s') && !w.endsWith('ss')) w = w.slice(0, -1);
  return w.length > 3 ? w.replace(/e$/, '') : w;
}

// Devanagari letters stay, so a question in Hindi or Marathi can meet the crisis cues on
// the device; the danda and double danda are word breaks. One spelling is kept for the forms a keyboard varies: the
// nukta is dropped (ख़ reads as ख), chandrabindu reads as anusvara, and zero-width joiners go.
const deva = (t) => t.normalize('NFD').replace(/\u093C/g, '').replace(/\u0901/g, '\u0902').replace(/[\u200C\u200D]/g, '').normalize('NFC');
export const cleanText = (t) => ' ' + deva(t.toLowerCase()).replace(/[’‘]/g, "'").replace(/[^a-z0-9\u0900-\u0963\u0966-\u097F' -]+/g, ' ').replace(/-/g, ' ').replace(/\s+/g, ' ').trim() + ' ';

// True when two words differ by one letter changed, added, dropped, or two neighbors swapped.
export function oneSlip(a, b) {
  if (a === b || Math.abs(a.length - b.length) > 1) return false;
  let i = 0;
  while (i < a.length && i < b.length && a[i] === b[i]) i++;
  const rest = (x, y) => a.slice(i + x) === b.slice(i + y);
  if (a.length === b.length) return rest(1, 1) || (a[i] === b[i + 1] && a[i + 1] === b[i] && rest(2, 2));
  return a.length > b.length ? rest(1, 0) : rest(0, 1);
}

export const stems = (t) => new Set(cleanText(t).split(' ').filter((w) => w && !STOP.has(w.replace(/'/g, ''))).map(stem));

// The topics wheel's reading of a question, moved from home.js so tools/check_ask.mjs can test it: `data` is the
// wheel data the home page carries (tools/sitegen/pages_home.py, wheel_data). A lexicon row lights its topics; a
// topic's own words (its name and gloss) light it most. A row marked `named` (docs/ask/wheel-topics.tsv) names its
// topics outright, so they count as if their own names were typed: once, however many ways the question names them.
export function wheelIndex(data) {
  return {
    rows: data.rows.map((r) => ({
      topics: r.topics, named: Boolean(r.named),
      phrases: r.cues.filter((c) => c.includes(' ')).map((c) => ' ' + cleanText(c).trim() + ' '),
      words: r.cues.filter((c) => !c.includes(' ')).map(stem),
    })),
    own: Object.entries(data.words).map(([id, text]) => [id, [...stems(text)]]),
  };
}

// Topic id -> how strongly the typed words point at it (a phrase counts double, the topic's own name most).
// "Giving up" is one idea and has nothing to do with the topic Giving, so the pair is read as "quit".
const GIVE_UP = /\b(?:giv(?:e|es|ing|en)|gave)(?:\s+(?:it|them|this|that))?\s+up\b/gi;
export function touchedTopics(W, question) {
  const text = cleanText(question), q = stems(question.replace(GIVE_UP, ' quit ')), lit = new Map(), own = new Set();
  if (!q.size) return lit;
  const add = (t, n) => lit.set(t, (lit.get(t) || 0) + n);
  for (const r of W.rows) {
    const n = r.phrases.filter((p) => text.includes(p)).length * 2 + r.words.filter((w) => q.has(w)).length;
    if (n) r.topics.forEach((t) => { add(t, n); if (r.named) own.add(t); });
  }
  for (const [id, words] of W.own) if (words.some((w) => q.has(w))) own.add(id);
  for (const id of own) add(id, 3);
  return lit;
}
