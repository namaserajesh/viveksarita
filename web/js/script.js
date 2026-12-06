// The script a verse is shown in. Every verse is stored in Devanagari; a reader who reads Latin letters (IAST),
// Telugu or Tamil better can see it in that script instead. The change is made here, in the browser, from the
// stored text: nothing is fetched, and the stored Devanagari is put back when Devanagari is chosen again.
// The choice is kept on this device only.

export const SCRIPTS = { deva: 'Devanagari', latn: 'IAST (Latin letters)', telu: 'Telugu', taml: 'Tamil' };
const TAG = { latn: 'Latn', telu: 'Telu', taml: 'Taml' };   // the script subtag added to the verse's language tag
const KEY = 'reader-script';

const VIRAMA = '\u094D', NUKTA = '\u093C';

// IAST: one Latin spelling per Devanagari letter, a consonant carrying its inherent a unless a sign follows.
const IAST_CONS = {
  'क': 'k', 'ख': 'kh', 'ग': 'g', 'घ': 'gh', 'ङ': 'ṅ', 'च': 'c', 'छ': 'ch', 'ज': 'j', 'झ': 'jh', 'ञ': 'ñ',
  'ट': 'ṭ', 'ठ': 'ṭh', 'ड': 'ḍ', 'ढ': 'ḍh', 'ण': 'ṇ', 'त': 't', 'थ': 'th', 'द': 'd', 'ध': 'dh', 'न': 'n',
  'प': 'p', 'फ': 'ph', 'ब': 'b', 'भ': 'bh', 'म': 'm', 'य': 'y', 'र': 'r', 'ऱ': 'ṟ', 'ल': 'l', 'ळ': 'ḷ', 'व': 'v',
  'श': 'ś', 'ष': 'ṣ', 'स': 's', 'ह': 'h',
};
const IAST_VOWEL = {
  'अ': 'a', 'आ': 'ā', 'इ': 'i', 'ई': 'ī', 'उ': 'u', 'ऊ': 'ū', 'ऋ': 'ṛ', 'ॠ': 'ṝ', 'ऌ': 'ḷ', 'ए': 'e', 'ऐ': 'ai', 'ओ': 'o', 'औ': 'au',
};
const IAST_SIGN = { 'ा': 'ā', 'ि': 'i', 'ी': 'ī', 'ु': 'u', 'ू': 'ū', 'ृ': 'ṛ', 'ॄ': 'ṝ', 'ॢ': 'ḷ', 'े': 'e', 'ै': 'ai', 'ो': 'o', 'ौ': 'au' };
const IAST_OTHER = { 'ं': 'ṃ', 'ः': 'ḥ', 'ँ': 'm̐', 'ऽ': '’', 'ॐ': 'oṃ', '।': '|', '॥': '||', '\u200C': '', '\u200D': '' };

function iast(text) {
  let out = '';
  for (let i = 0; i < text.length; i++) {
    const c = text[i];
    if (IAST_CONS[c]) {
      out += IAST_CONS[c];
      let n = text[i + 1];
      if (n === NUKTA) { i++; n = text[i + 1]; }
      if (n === VIRAMA) i++;
      else if (IAST_SIGN[n]) { out += IAST_SIGN[n]; i++; }
      else out += 'a';
    } else if (IAST_VOWEL[c]) out += IAST_VOWEL[c];
    else if (c in IAST_OTHER) out += IAST_OTHER[c];
    else if (c >= '०' && c <= '९') out += String(c.charCodeAt(0) - 0x0966);
    else if (c === NUKTA) { /* no Latin mark for it */ }
    else out += c;
  }
  return out;
}

// Telugu: the Devanagari and Telugu blocks share one layout, so a letter moves by a fixed distance. Sanskrit's
// e and o are long, and the long Telugu letters sit at the same places as the Devanagari ones. Telugu has no
// letter for Om, so it is spelled out; the dandas are shared by both scripts and stay as they are.
const TELUGU_OTHER = { 'ॐ': 'ఓం', [NUKTA]: '', '\u200C': '\u200C' };
function telugu(text) {
  let out = '';
  for (const c of text) {
    const code = c.charCodeAt(0);
    if (c in TELUGU_OTHER) out += TELUGU_OTHER[c];
    else if ((code >= 0x0901 && code <= 0x094D) || (code >= 0x0960 && code <= 0x0963) || (code >= 0x0966 && code <= 0x096F)) {
      out += String.fromCharCode(code + 0x300);
    } else out += c;
  }
  return out;
}

// Tamil has one letter where Sanskrit has four (k, kh, g, gh). The usual way of printing Sanskrit in Tamil keeps
// the difference with a small figure after the letter: க (k), க² (kh), க³ (g), க⁴ (gh). The figure follows the
// letter's vowel sign, so the sign still joins the letter. ṛ is written ரு after the consonant, as Tamil books
// print Krishna: க்ருஷ்ண. The anusvara is written ம், the visarga ஃ.
const TAMIL_CONS = {
  'क': ['க', ''], 'ख': ['க', '²'], 'ग': ['க', '³'], 'घ': ['க', '⁴'], 'ङ': ['ங', ''],
  'च': ['ச', ''], 'छ': ['ச', '²'], 'ज': ['ஜ', ''], 'झ': ['ஜ', '²'], 'ञ': ['ஞ', ''],
  'ट': ['ட', ''], 'ठ': ['ட', '²'], 'ड': ['ட', '³'], 'ढ': ['ட', '⁴'], 'ण': ['ண', ''],
  'त': ['த', ''], 'थ': ['த', '²'], 'द': ['த', '³'], 'ध': ['த', '⁴'], 'न': ['ந', ''],
  'प': ['ப', ''], 'फ': ['ப', '²'], 'ब': ['ப', '³'], 'भ': ['ப', '⁴'], 'म': ['ம', ''],
  'य': ['ய', ''], 'र': ['ர', ''], 'ऱ': ['ற', ''], 'ल': ['ல', ''], 'ळ': ['ள', ''], 'व': ['வ', ''],
  'श': ['ஶ', ''], 'ष': ['ஷ', ''], 'स': ['ஸ', ''], 'ह': ['ஹ', ''],
};
const TAMIL_VOWEL = {
  'अ': 'அ', 'आ': 'ஆ', 'इ': 'இ', 'ई': 'ஈ', 'उ': 'உ', 'ऊ': 'ஊ', 'ऋ': 'ரு', 'ॠ': 'ரூ', 'ऌ': 'லு', 'ए': 'ஏ', 'ऐ': 'ஐ', 'ओ': 'ஓ', 'औ': 'ஔ',
};
const TAMIL_SIGN = { 'ा': 'ா', 'ि': 'ி', 'ी': 'ீ', 'ु': 'ு', 'ू': 'ூ', 'े': 'ே', 'ै': 'ை', 'ो': 'ோ', 'ौ': 'ௌ' };
const TAMIL_R = { 'ृ': 'ரு', 'ॄ': 'ரூ', 'ॢ': 'லு' };   // a vowel Tamil writes as a letter after the consonant
const TAMIL_OTHER = { 'ं': 'ம்', 'ः': 'ஃ', 'ँ': 'ம்', 'ऽ': '’', 'ॐ': 'ஓம்', '\u200C': '', '\u200D': '' };

function tamil(text) {
  let out = '';
  for (let i = 0; i < text.length; i++) {
    const c = text[i];
    if (TAMIL_CONS[c]) {
      const [letter, figure] = TAMIL_CONS[c];
      let n = text[i + 1];
      if (n === NUKTA) { i++; n = text[i + 1]; }
      if (n === VIRAMA) { out += letter + '்' + figure; i++; }
      else if (TAMIL_SIGN[n]) { out += letter + TAMIL_SIGN[n] + figure; i++; }
      else if (TAMIL_R[n]) { out += letter + '்' + figure + TAMIL_R[n]; i++; }
      else out += letter + figure;
    } else if (TAMIL_VOWEL[c]) out += TAMIL_VOWEL[c];
    else if (c in TAMIL_OTHER) out += TAMIL_OTHER[c];
    else if (c >= '०' && c <= '९') out += String.fromCharCode(c.charCodeAt(0) - 0x0966 + 0x0BE6);
    else if (c === NUKTA) { /* no Tamil mark for it */ }
    else out += c;
  }
  return out;
}

const WRITE = { latn: iast, telu: telugu, taml: tamil };

/** The stored Devanagari `text` written in `script` ('deva' returns it unchanged). */
export function transliterate(text, script) {
  return WRITE[script] ? WRITE[script](text) : text;
}

// The stored text of every changed text node, so Devanagari can be put back exactly as it was stored.
const stored = new WeakMap();

/** Show every verse text inside `root` in `script`. A verse keeps its markup (the red dandas); only its letters
 * change, and its language tag gains the script (sa-Latn, mr-Telu), so a screen reader and the fonts follow. */
export function apply(root, script) {
  for (const el of root.querySelectorAll('.sa[lang], .rv-speaker[lang]')) {
    if (!el.dataset.lang) el.dataset.lang = el.getAttribute('lang');
    const base = el.dataset.lang;
    el.setAttribute('lang', TAG[script] ? `${base}-${TAG[script]}` : base);
    // Each line keeps its stored words, so a reader of the page (the picture, picture.js) can still use them.
    for (const line of el.querySelectorAll('.sa-line')) if (line.dataset.stored === undefined) line.dataset.stored = line.textContent;
    const walker = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
    for (let node = walker.nextNode(); node; node = walker.nextNode()) {
      if (!stored.has(node)) stored.set(node, node.data);
      node.data = transliterate(stored.get(node), script);
    }
  }
}

/** The script chosen on this device, 'deva' when none was chosen or storage is off. */
export function chosen() {
  try { const s = localStorage.getItem(KEY); if (s in SCRIPTS) return s; } catch (e) { /* storage is off */ }
  return 'deva';
}

export function keep(script) {
  try { if (script === 'deva') localStorage.removeItem(KEY); else localStorage.setItem(KEY, script); } catch (e) { /* this visit only */ }
}
