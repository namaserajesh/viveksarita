// Listen: a verse read aloud. A Bhagavad Gita verse first plays its recorded recitation (Samskrita Samvadah's
// parayana, one clip per verse, served from this site); then our meaning is read with an English voice the reader's
// browser offers (its speech synthesis). The button stands beside "Copy as a quote", so it is on every verse that has
// its actions: the reader, today's verse, an answer, a theme, a topic, an area and the wall of lines. The only things
// fetched are recordings: a Gita clip from this site and the meaning from our audio site; nothing is recorded. The most natural voice the browser offers reads the
// meaning, even an online one: the meaning is our own published text and says nothing about the reader, so sending it
// to a voice's maker costs no privacy (the Privacy page says so).
// Two more ways in (issue #95 item 9): "Listen to the chapter" in the reader's tools plays its verses one after another,
// each as its own Listen would; "Listen to the answer" reads an answer's own words (not its verses, which have their
// Listen) with voices kept on the device only, because an answer comes from the reader's own question and must not be
// sent to a voice's maker. A device with no such voice gets no button.

const synth = window.speechSynthesis;
const MODE_KEY = 'listen-mode';            // 'both' (the original, then the meaning) or 'meaning'; read only where the original can be heard
const DEFAULT_MODE = 'both';
// The original is not read aloud for now (2026-12-06): the voices devices offer for Hindi and Marathi drop most of a
// Sanskrit verse (macOS Lekha ended each half-verse in about 0.2 s, measured in Brave) and do not pronounce it as it
// is recited. Listen reads the meaning only.
// The Gita now has recorded recitation (RECITED below, issue #147); every other text's original stays silent.
// shortcut: the device-voice path for the original stays behind this flag, unused; delete it once recordings cover
// the other texts, or if device voices never read Sanskrit well enough.
const ORIGINAL_ALOUD = false;
const DEVANAGARI = /[ऀ-ॿ]/;
// The recorded recitation: one clip per Gita verse, named by chapter and verse. A verse whose clip is missing or fails
// to load is read with its meaning only.
const RECITED = /^Bhagavad Gita (\d{1,2})\.(\d{1,2})$/;
// Resolved from this script's own address, so a build for a subfolder (--site-url .../library/) finds them too.
const CLIP_BASE = new URL('../audio/gita/', import.meta.url).href;
// The recorded English meanings (Kokoro af_aoede), one clip per meaning, served by our own
// audio site, a separate Cloudflare Pages project (allowed in the Content-Security-Policy media-src, tools/sitegen/release.py).
const MEANING_BASE = 'https://audio.viveksarita.com/meaning/';
const clipFor = (ref) => { const m = RECITED.exec(ref); return m ? `${CLIP_BASE}${Number(m[1])}.${Number(m[2])}.m4a` : null; };
// macOS lists these novelty voices as English: none of them should read a verse.
const NOVELTY = /^(Albert|Bad News|Bahh|Bells|Boing|Bubbles|Cellos|Good News|Jester|Organ|Superstar|Trinoids|Whisper|Wobble|Zarvox|Fred|Junior|Kathy|Ralph)\b/;
const SPEAKER = '<svg class="ui-ic listen-ic" viewBox="0 0 24 24" width="24" height="24" aria-hidden="true" focusable="false">'
  + '<path d="M4 9.5v5h3.5l4.5 4v-13l-4.5 4z"/><path class="listen-wave" d="M15.5 9.2a4 4 0 0 1 0 5.6"/><path class="listen-wave" d="M18 6.6a7.6 7.6 0 0 1 0 10.8"/></svg>';
const STOP = '<svg class="ui-ic listen-ic" viewBox="0 0 24 24" width="24" height="24" aria-hidden="true" focusable="false">'
  + '<rect x="7" y="7" width="10" height="10" rx="1.5"/></svg>';

const tag = (v) => (v.lang || '').replace('_', '-').toLowerCase();   // Android writes en_IN

// How natural a voice sounds, from its name: the neural voices first (Edge's "Natural", Apple's downloaded
// "Premium" and "Enhanced", Chrome's online "Google" voices), the old compact voices last (macOS lists its
// Eloquence voices as "Eddy (English (United States))" and so on; they sound the most robotic).
const NATURAL = /\b(Natural|Neural|Premium|Enhanced)\b/i;
const ELOQUENCE = /^(Eddy|Flo|Grandma|Grandpa|Reed|Rocko|Sandy|Shelley) \(/;
// Safari may leave the suffix off a name, so the voice's id (com.apple.voice.premium..., ...eloquence...) is read too.
const quality = (v) => {
  const id = v.voiceURI || '';
  if (NATURAL.test(v.name) || /\.(premium|enhanced)\./i.test(id)) return 3;
  if (/^Google\b/.test(v.name)) return 2;
  if (ELOQUENCE.test(v.name) || /eloquence/i.test(id)) return 0;
  return 1;
};

// The best voice for `wanted`, a list of languages in order of preference: the most natural voice first, then the
// earlier language, then one kept on the device, then the browser's default. With `languageFirst` the language
// order wins over naturalness (the original must be read in its own language); with `localOnly` only voices kept
// on the device count (the fallback when an online voice fails). Online voices are allowed because only public text
// is read: our meanings, and on the original's path the verse itself.
function pick(voices, wanted, { languageFirst = false, localOnly = false } = {}) {
  const rank = (v) => wanted.findIndex((lang) => tag(v) === lang || tag(v).startsWith(lang + '-'));
  const fit = voices.filter((v) => !NOVELTY.test(v.name) && rank(v) >= 0 && (!localOnly || v.localService));
  if (!fit.length) return null;
  const score = (v) => (languageFirst ? quality(v) * 10 - rank(v) * 1000 : quality(v) * 1000 - rank(v) * 10)
    + (v.localService ? 2 : 0) + (v.default ? 1 : 0);
  return fit.reduce((best, v) => (score(v) > score(best) ? v : best));
}
function voicesNow() {
  let all = [];
  try { all = synth.getVoices(); } catch (e) { /* no voices: the control stays away */ }
  return {
    en: pick(all, ['en-in', 'en-gb', 'en-us', 'en']),
    enLocal: pick(all, ['en-in', 'en-gb', 'en-us', 'en'], { localOnly: true }),
    // Sanskrit has no voice of its own on most devices; a Hindi voice reads the same letters. Marathi text asks
    // for a Marathi voice first.
    sa: pick(all, ['sa', 'hi', 'mr'], { languageFirst: true }),
    mr: pick(all, ['mr', 'hi'], { languageFirst: true }),
    // For an answer's own words: voices kept on the device only (see the note at the top).
    hiLocal: pick(all, ['hi', 'mr'], { languageFirst: true, localOnly: true }),
    mrLocal: pick(all, ['mr', 'hi'], { languageFirst: true, localOnly: true }),
  };
}

function mode() {
  try { const m = localStorage.getItem(MODE_KEY); if (m === 'both' || m === 'meaning') return m; } catch (e) { /* storage is off */ }
  return DEFAULT_MODE;
}
function setMode(m) { try { localStorage.setItem(MODE_KEY, m); } catch (e) { /* not remembered */ } held = m; }
let held = null;   // the choice for this page when storage is off

// What a verse's row of buttons says about it. The quote is `reference: "original" (meaning)`, as picture.js reads it.
function parts(copy) {
  const quote = copy.dataset.quote || '';
  const open = quote.indexOf(': "'), close = quote.indexOf('" (', open);
  if (open < 0 || close < 0) return null;
  let box = copy.parentElement;
  while (box && box !== document.body && !box.querySelector('.sa')) box = box.parentElement;
  const own = box && box.querySelector('.sa');
  const ref = quote.slice(0, open);
  return { ref, clip: clipFor(ref), original: quote.slice(open + 3, close), en: quote.slice(close + 3, -1), marathi: Boolean(own && (own.dataset.lang || own.lang) === 'mr')   /* a verse shown in another script keeps its own language in data-lang */ };
}

// The original as a voice should say it: a verse number between double dandas is left out, and a danda is a pause.
// It is spoken a half-line at a time, one utterance for each part between dandas: Chrome's online voices stop a single
// utterance after about 15 seconds, and a whole verse recited slowly runs longer than that.
const spoken = (text) => text.replace(/॥\s*[०-९0-9][०-९0-9.:\s-]*॥/g, ' । ').split(/[।॥\n]+/)
  .map((part) => part.replace(/\s+/g, ' ').trim()).filter(Boolean);
// The meaning in sentences, one utterance each: some browsers cut off a long one. An editor's opening dots and
// square brackets are for the eye.
function sentences(text) {
  const clean = text.replace(/^\s*(?:\.\.\.|…)\s*/, '').replace(/[[\]]/g, '').trim();
  return (clean.match(/[^.!?]+(?:[.!?]+["”’')]*\s*|$)/g) || [clean]).map((s) => s.trim()).filter(Boolean);
}

let playing = null;   // { button, id, said, audio }
const clipFailed = new Set();      // recitation clips that would not play on this visit: those verses go straight to the meaning
const meaningFailed = new Set();   // meaning clips that would not play (none recorded yet, offline): read by the browser's voice
let turn = 0;
let voices = { en: null, enLocal: null, sa: null, mr: null, hiLocal: null, mrLocal: null };
// Listen to the chapter: the verses' own Listen buttons in page order, the one playing, the chapter's button, and the
// audio element made inside the reader's tap, reused for every clip after it (Safari plays only such an element).
let chain = null;   // { buttons, i, control, audio, advancing }

const live = (text) => { const l = document.getElementById('copy-live'); if (l) { l.textContent = ''; l.textContent = text; } };
function name(button, on) {
  const ref = button.dataset.ref;
  // Fixed markup written here (a drawn sign and one of two words); the verse's own words only ever go into an attribute.
  button.innerHTML = (on ? STOP : SPEAKER) + '<span>' + (on ? 'Stop' : (button.dataset.word || 'Listen')) + '</span>';
  button.setAttribute('aria-label', (on ? 'Stop reading ' : 'Listen to ') + ref);
  button.toggleAttribute('data-playing', on);
}
function clearNote(row) { row.querySelector('.listen-note')?.remove(); }

function stop() {
  if (chain && !chain.advancing) endChain();
  if (!playing) return;
  const { button, audio } = playing;
  playing = null;
  turn++;
  if (audio) { audio.pause(); audio.removeAttribute('src'); audio.load(); }   // stops the download too
  try { synth.cancel(); } catch (e) { /* nothing was speaking */ }
  if (button.isConnected) {
    if (button.parentElement.querySelector('.listen-note')?.contains(document.activeElement)) button.focus();   // the choice is about to go
    name(button, false);
    clearNote(button.parentElement);
  }
}

function fail(button) {
  stop();
  const said = 'This browser could not read the line aloud. Its voices may be switched off or still loading.';
  const status = button.parentElement.querySelector(':scope > .copy-status');   // the button's own row, never a quoted verse's
  for (const s of document.querySelectorAll('.copy-status')) { s.textContent = ''; s.removeAttribute('data-error'); }
  if (status) { status.textContent = said; status.setAttribute('data-error', ''); }
  live(said);
}

// One line under the buttons while a verse is read: what is being read (and, only when ORIGINAL_ALOUD, the choice).
function note(button, v, withOriginal, canOriginal) {
  const row = button.parentElement;
  clearNote(row);
  const language = v.marathi ? 'Marathi' : 'Sanskrit';
  const line = document.createElement('span');
  line.className = 'listen-note';
  const words = document.createElement('span');
  // a recorded clip may take a few seconds to arrive: the line says it is loading until it plays (listen() swaps it)
  if (withOriginal && v.clip) words.dataset.when = voices.en ? 'Playing the recitation by Samskrita Samvadah, then the meaning.' : 'Playing the recitation by Samskrita Samvadah.';
  words.textContent = withOriginal && v.clip
    ? 'Loading the recitation by Samskrita Samvadah…'
    : withOriginal ? (voices.en ? `Reading the ${language}, then the meaning.` : `Reading the ${language}.`)
    : canOriginal || !ORIGINAL_ALOUD ? 'Reading the meaning.' : `Reading the meaning. This device has no voice for the ${language}.`;
  line.append(words);
  if (canOriginal && voices.en) {
    const b = document.createElement('button');
    b.type = 'button';
    b.className = 'listen-opt';
    b.dataset.mode = withOriginal ? 'meaning' : 'both';
    b.textContent = withOriginal ? 'Read the meaning only' : v.clip ? 'Play the recitation too' : `Read the ${language} too`;
    line.append(' ', b);
  }
  row.append(line);
}

function play(button) {
  const copy = button.parentElement.querySelector('.copy-quote, .listen-quote');
  const v = copy && parts(copy);
  if (!v) { fail(button); return; }
  stop();   // only one verse at a time
  // A microphone listening for a question would hear the verse from the speakers and type it into the box.
  document.dispatchEvent(new Event('listen-start'));
  const original = v.marathi ? voices.mr : voices.sa;
  const recorded = Boolean(v.clip) && !clipFailed.has(v.clip);
  const canOriginal = recorded || (ORIGINAL_ALOUD && Boolean(original) && DEVANAGARI.test(v.original));
  const withOriginal = canOriginal && (!voices.en || (held || mode()) === 'both');
  const queue = [];
  if (withOriginal && !recorded) for (const part of spoken(v.original)) queue.push({ text: part, voice: original, rate: 0.8 });   // a verse is recited slowly
  if (voices.en) for (const s of sentences(v.en)) queue.push({ text: s, voice: voices.en, rate: 0.95 });
  if (!queue.length && !MEANING_BASE && !(withOriginal && recorded)) { fail(button); return; }
  const id = ++turn;
  // The utterances stay referenced (a browser may drop one it thinks unused, and its end with it); the audio element is
  // made here, inside the tap, and reused for every clip of this press (Safari lets only a tap-started element play).
  const audio = (withOriginal && recorded) || MEANING_BASE ? (chain && chain.advancing && chain.audio) || new Audio() : null;
  playing = { button, id, said: [], audio };
  if (chain && chain.advancing) chain.audio = audio;
  name(button, true);
  note(button, { ...v, clip: recorded ? v.clip : null }, withOriginal, canOriginal);
  // A browser that never starts (its voices gone, sound refused) must not leave the button saying "Stop" for good.
  let started = false;
  // An online voice that fails (no network, its service down) gives way to the best voice kept on the device, once,
  // for the rest of the visit.
  const fallBack = () => {
    if (!voices.en || voices.en.localService || !voices.enLocal) return false;
    voices.en = voices.enLocal;
    keepChain(() => { stop(); play(button); });
    return true;
  };
  const current = () => playing && playing.id === id;
  // The steps in order: the recorded recitation (a Gita verse), then the recorded meaning, which falls back to the
  // browser's voice when it has no clip yet or fails to play.
  const speakMeaning = () => {
    setTimeout(() => { if (!started && current() && !fallBack()) fail(button); }, 8000);
    speak(queue, id, button, fallBack, () => { started = true; });
  };
  const meaning = () => {
    if (!current()) return;
    started = false;
    const url = meaningClip(v.en);
    if (!url) { if (queue.length) speakMeaning(); else fail(button); return; }
    clip(url, id, () => { started = true; }, done, (refused) => {
      if (!refused) meaningFailed.add(url);   // a refusal (autoplay rules) says nothing about the clip
      if (queue.length) speakMeaning(); else fail(button);
    });
  };
  if (withOriginal && recorded) {
    // The recitation first; a clip that fails (missing, offline) or never starts is remembered for the visit, and the
    // meaning follows straight away.
    const playingNow = () => { const w = button.parentElement.querySelector('.listen-note [data-when]'); if (w) { w.textContent = w.dataset.when; delete w.dataset.when; } };
    clip(v.clip, id, () => { started = true; playingNow(); }, meaning, (refused) => {
      if (!refused) clipFailed.add(v.clip);
      note(button, { ...v, clip: null }, false, false);
      meaning();
    });
    return;
  }
  if (withOriginal) { speakMeaning(); return; }   // the device-voice original path (ORIGINAL_ALOUD), unused
  meaning();
}

// One recorded clip on the press's own audio element: `onEnd` when it finishes, `onFail(refused)` when it errors, is
// refused (autoplay rules: refused is true) or has not started after 8 seconds. The element is made inside the tap and
// reused for the next clip, because Safari lets an element play only once the reader's gesture has started it.
function clip(url, id, onStart, onEnd, onFail) {
  const current = () => playing && playing.id === id;
  const audio = playing.audio || (playing.audio = new Audio());
  const ctl = new AbortController();
  let started = false, done = false;
  const finish = () => { done = true; ctl.abort(); };
  const failOnce = (refused = false) => { if (done || !current()) return; finish(); audio.pause(); onFail(refused); };
  audio.addEventListener('playing', () => { started = true; onStart(); }, { once: true, signal: ctl.signal });
  audio.addEventListener('error', () => failOnce(), { once: true, signal: ctl.signal });
  audio.addEventListener('ended', () => { if (done || !current()) return; finish(); onEnd(); }, { once: true, signal: ctl.signal });
  setTimeout(() => { if (!started) failOnce(); }, 8000);
  audio.src = url;
  audio.play().catch((err) => { if (err.name !== 'AbortError') failOnce(err.name === 'NotAllowedError'); });
}

// SHA-256 computed synchronously (FIPS 180-4): the first clip must start inside the reader's tap, and Safari refuses
// sound started after an awaited promise such as the Web Crypto API's.
const K256 = [0x428a2f98, 0x71374491, 0xb5c0fbcf, 0xe9b5dba5, 0x3956c25b, 0x59f111f1, 0x923f82a4, 0xab1c5ed5, 0xd807aa98,
  0x12835b01, 0x243185be, 0x550c7dc3, 0x72be5d74, 0x80deb1fe, 0x9bdc06a7, 0xc19bf174, 0xe49b69c1, 0xefbe4786, 0x0fc19dc6,
  0x240ca1cc, 0x2de92c6f, 0x4a7484aa, 0x5cb0a9dc, 0x76f988da, 0x983e5152, 0xa831c66d, 0xb00327c8, 0xbf597fc7, 0xc6e00bf3,
  0xd5a79147, 0x06ca6351, 0x14292967, 0x27b70a85, 0x2e1b2138, 0x4d2c6dfc, 0x53380d13, 0x650a7354, 0x766a0abb, 0x81c2c92e,
  0x92722c85, 0xa2bfe8a1, 0xa81a664b, 0xc24b8b70, 0xc76c51a3, 0xd192e819, 0xd6990624, 0xf40e3585, 0x106aa070, 0x19a4c116,
  0x1e376c08, 0x2748774c, 0x34b0bcb5, 0x391c0cb3, 0x4ed8aa4a, 0x5b9cca4f, 0x682e6ff3, 0x748f82ee, 0x78a5636f, 0x84c87814,
  0x8cc70208, 0x90befffa, 0xa4506ceb, 0xbef9a3f7, 0xc67178f2];
function sha256(bytes) {
  const len = bytes.length, total = ((len + 9 + 63) >> 6) << 6;
  const m = new Uint8Array(total);
  m.set(bytes);
  m[len] = 0x80;
  const bits = len * 8;
  for (let i = 0; i < 8; i++) m[total - 1 - i] = Math.floor(bits / 2 ** (8 * i)) & 0xff;
  const h = [0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a, 0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19];
  const w = new Uint32Array(64);
  const rot = (x, n) => (x >>> n) | (x << (32 - n));
  for (let o = 0; o < total; o += 64) {
    for (let i = 0; i < 16; i++) w[i] = (m[o + 4 * i] << 24) | (m[o + 4 * i + 1] << 16) | (m[o + 4 * i + 2] << 8) | m[o + 4 * i + 3];
    for (let i = 16; i < 64; i++) {
      const a = w[i - 15], b = w[i - 2];
      w[i] = (w[i - 16] + (rot(a, 7) ^ rot(a, 18) ^ (a >>> 3)) + w[i - 7] + (rot(b, 17) ^ rot(b, 19) ^ (b >>> 10))) | 0;
    }
    let [A, B, C, D, E, F, G, H] = h;
    for (let i = 0; i < 64; i++) {
      const t1 = (H + (rot(E, 6) ^ rot(E, 11) ^ rot(E, 25)) + ((E & F) ^ (~E & G)) + K256[i] + w[i]) | 0;
      const t2 = ((rot(A, 2) ^ rot(A, 13) ^ rot(A, 22)) + ((A & B) ^ (A & C) ^ (B & C))) | 0;
      H = G; G = F; F = E; E = (D + t1) | 0; D = C; C = B; B = A; A = (t1 + t2) | 0;
    }
    [A, B, C, D, E, F, G, H].forEach((x, i) => { h[i] = (h[i] + x) | 0; });
  }
  return h.map((x) => (x >>> 0).toString(16).padStart(8, '0')).join('');
}

// The recorded meaning's address: its file is named by the first 16 hex digits of the SHA-256 of the meaning exactly as
// shown (tools/recitation/meanings.py), so a meaning edited after it was recorded finds no clip and is read by the
// browser's voice instead of playing old words.
function meaningClip(en) {
  if (!MEANING_BASE) return null;
  const url = `${MEANING_BASE}${sha256(new TextEncoder().encode(en.normalize('NFC'))).slice(0, 16)}.m4a`;
  return meaningFailed.has(url) ? null : url;
}

// The queued parts read aloud, one utterance each, by the browser's voices.
function speak(queue, id, button, fallBack, onStart) {
  try {
    if (synth.speaking || synth.pending) synth.cancel();
    queue.forEach((part, i) => {
      const u = new SpeechSynthesisUtterance(part.text);
      u.voice = part.voice;
      u.lang = part.voice.lang.replace('_', '-');
      u.rate = part.rate;
      u.onstart = onStart;
      u.onerror = (e) => {
        if (!playing || playing.id !== id) return;
        // Cancelled from outside (voice typing starting, another tab): the reading is over, so the button goes back to
        // Listen. Our own stop() clears `playing` before it cancels, so it never reaches here.
        if (e.error === 'interrupted' || e.error === 'canceled') { stop(); return; }
        if (part.voice === voices.en && fallBack()) return;
        console.error('Vivek Sarita: the line could not be read aloud', e.error);
        fail(button);
      };
      if (i === queue.length - 1) u.onend = () => { if (playing && playing.id === id) done(); };
      playing.said.push(u);
      synth.speak(u);
    });
  } catch (err) {
    console.error('Vivek Sarita: the line could not be read aloud', err);
    fail(button);
  }
}

// A reading came to its own end: the chapter goes on to its next verse; anything else simply stops.
function done() {
  if (chain && playing && chain.buttons[chain.i] === playing.button) advance(chain.i + 1); else stop();
}

// The verse box a Listen button belongs to: the nearest element holding the verse's original.
function verseBox(button) {
  let box = button.parentElement;
  while (box && box !== document.body && !box.querySelector('.sa')) box = box.parentElement;
  return box;
}

// Run `f` (a stop and a new play) without ending the chapter.
function keepChain(f) {
  if (!chain) { f(); return; }
  chain.advancing = true;
  try { f(); } finally { if (chain) { chain.advancing = false; if (!playing) endChain(); } }   // a play that failed at once ends it
}

// Play the chapter's verse at or after `from`, skipping one whose verse is not shown; past the last verse the
// chapter ends.
function advance(from) {
  const i = chain.buttons.findIndex((b, k) => k >= from && b.isConnected && verseBox(b)?.getClientRects().length);
  if (i < 0) { stop(); return; }
  chain.i = i;
  const button = chain.buttons[i];
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  verseBox(button)?.scrollIntoView({ block: 'start', behavior: reduce ? 'auto' : 'smooth' });
  keepChain(() => play(button));
}

// A verse with no Listen of its own (only lines fit for guidance carry the row of actions) gets a hidden one, made
// from the verse as the page shows it, so the chapter is read whole: the same parts its own row would give.
function helperFor(article, name) {
  const sa = article.querySelector('.sa'), en = article.querySelector('.rv-meaning'), num = article.querySelector('.rv-num a');   // the number only, never the verse's heading
  if (!en || !num) return null;
  const row = document.createElement('span');
  row.className = 'listen-auto';
  const quote = document.createElement('span');
  quote.className = 'listen-quote';   // its own class: the share buttons look for copy-quote and must not find this
  quote.hidden = true;
  const ref = `${name} ${num.textContent.trim()}`;
  const lines = sa ? [...sa.querySelectorAll('.sa-line')].map((l) => l.textContent) : [];
  const original = lines.length ? lines.join('\n') : (sa ? sa.textContent : '');
  quote.dataset.quote = `${ref}: "${original}" (${en.textContent.trim()})`;
  const b = document.createElement('button');
  b.type = 'button';
  b.className = 'listen-line';
  b.hidden = true;
  b.dataset.ref = ref;
  name_(b);
  row.append(b, quote);
  en.after(row);
  return b;
}
const name_ = (b) => name(b, false);

// The text's name as its verses are cited ("Bhagavad Gita"), from a verse's own quote, else the page's heading.
function textName() {
  const q = document.querySelector('.rv .copy-quote');
  const ref = q && parts(q)?.ref;
  if (ref) return ref.replace(/\s+\S+$/, '');
  return (document.querySelector('h1')?.textContent || '').split(',')[0].trim();
}

function chapterWords(control, on) {
  control.textContent = on ? 'Stop listening' : 'Listen to the chapter';   // its words say its state, so no aria-pressed
  control.toggleAttribute('data-playing', on);
}
function endChain() {
  const { control } = chain;
  chain = null;
  if (control.isConnected) chapterWords(control, false);
}

// The reader's verses from the first one on screen (or the one already playing), one after another.
function playChapter(control) {
  const name = textName();
  const buttons = [...document.querySelectorAll('article.rv')].filter((a) => !a.closest('dialog'))   // not the leaf-by-leaf view's own
    .map((a) => a.querySelector('.listen-line') || helperFor(a, name)).filter(Boolean);
  if (!buttons.length) { fail(control); return; }
  // on screen: below the tools' bar where it stands at the top (a sticky bar covers the verses under it)
  const bar = document.querySelector('#reader-tools')?.getBoundingClientRect();
  const top = bar && bar.top < 40 ? bar.bottom : 0;
  const shown = (b) => { const r = verseBox(b)?.getBoundingClientRect(); return r && r.bottom > top + 40; };
  let start = playing ? buttons.indexOf(playing.button) : -1;
  if (start < 0) start = Math.max(0, buttons.findIndex(shown));
  stop();   // a verse already playing outside the chapter stops; the chapter starts at it
  chain = { buttons, i: start, control, audio: null, advancing: false };
  chapterWords(control, true);
  advance(start);
}

// An answer's own words, in page order, each with a voice kept on the device for its language. None when a part has
// no such voice: the answer is read whole or not at all.
const PROSE = '.answer-reading, .answer-lead, .answer-explain, .counsel-lead, .counsel-step, .answer-course li, .answer-help';
function answerParts(article) {
  const out = [];
  for (const p of article.querySelectorAll(PROSE)) {
    if (p.closest('article.advice') !== article || p.closest('.leaf, .quote, .saying')) continue;
    // A labeled line ("Today", "A step to take", "Who can help") pauses after its label.
    const text = (p.matches('li, .counsel-step, .answer-help') ? [...p.childNodes].map((n) => n.textContent.trim()).filter(Boolean).join('. ')
      : p.textContent).replace(/\s+/g, ' ').trim();
    if (!text) continue;
    const lang = (p.closest('[lang]')?.lang || '').toLowerCase();
    const voice = DEVANAGARI.test(text) ? (lang.startsWith('mr') ? voices.mrLocal : voices.hiLocal) : voices.enLocal;
    if (!voice) return null;
    for (const s of sentences(text.replace(/।/g, '. '))) out.push({ text: s, voice, rate: 0.95 });
  }
  return out.length ? out : null;
}

function playAnswer(button) {
  const article = button.closest('article.advice');
  const queue = article && answerParts(article);
  if (!queue) { fail(button); return; }
  stop();
  document.dispatchEvent(new Event('listen-start'));
  const id = ++turn;
  playing = { button, id, said: [], audio: null };
  name(button, true);
  let started = false;
  setTimeout(() => { if (!started && playing && playing.id === id) fail(button); }, 8000);
  speak(queue, id, button, () => false, () => { started = true; });
}

let retry = 0;
function addButtons() {
  if (playing && !playing.button.isConnected) stop();   // the verse being read has left the page (another leaf, another day's line)
  for (const copy of document.querySelectorAll('.copy-quote')) {
    const row = copy.parentElement;
    if (row.querySelector('.listen-line')) continue;
    const v = parts(copy);
    if (!v) continue;
    // With no English voice, a line whose original this device cannot read has nothing to listen to.
    if (!voices.en && !v.clip && !(ORIGINAL_ALOUD && (v.marathi ? voices.mr : voices.sa) && DEVANAGARI.test(v.original))) continue;
    const b = document.createElement('button');
    b.type = 'button';
    b.className = copy.className.replace('copy-quote', 'listen-line');
    b.dataset.ref = v.ref;
    name(b, false);
    copy.before(b);
  }
  // A reply still streaming is drawn again with every line, so its button waits until the reply is whole.
  const busy = document.querySelector('[aria-busy="true"]');
  if (busy) { clearTimeout(retry); retry = setTimeout(addButtons, 700); }
  for (const article of busy ? [] : document.querySelectorAll('article.advice:not(.advice-also)')) {
    if (article.querySelector(':scope > .listen-answer') || !answerParts(article)) continue;
    const b = document.createElement('button');
    b.type = 'button';
    b.className = 'btn btn-quiet listen-answer';
    b.dataset.ref = 'the answer';
    b.dataset.word = 'Listen to the answer';
    name(b, false);
    const head = article.querySelector(':scope > .advice-about');
    if (head) head.after(b); else article.prepend(b);
  }
  // The chapter's button shows once a verse on the page can be listened to.
  const row = document.querySelector('[data-listen-row]');
  if (row && row.hidden && document.querySelector('.listen-line')) row.hidden = false;
}

if (synth && typeof SpeechSynthesisUtterance === 'function') {
  // Voices arrive late in most browsers, and some never say when: asked now, on the browser's own signal, and twice more.
  const ready = () => { voices = voicesNow(); addButtons(); };
  ready();
  synth.addEventListener?.('voiceschanged', ready);
  for (const wait of [400, 1500]) setTimeout(() => { if (!voices.en) ready(); }, wait);
  document.addEventListener('leaves', addButtons);
  document.addEventListener('voice-start', stop);   // voice typing opened the microphone (web/js/voice.js)
  document.addEventListener('click', (e) => {
    const opt = e.target.closest('.listen-opt');
    if (opt) {
      const button = opt.closest('.listen-note').parentElement.querySelector('.listen-line');
      setMode(opt.dataset.mode);
      if (chain && chain.buttons[chain.i] === button) keepChain(() => play(button)); else play(button);
      button.focus();   // the choice pressed has been replaced by its opposite: focus stays on the verse's own button
      return;
    }
    const all = e.target.closest('[data-listen-chapter]');
    if (all) { if (chain) stop(); else playChapter(all); return; }
    const ans = e.target.closest('.listen-answer');
    if (ans) { if (playing && playing.button === ans) stop(); else playAnswer(ans); return; }
    const b = e.target.closest('.listen-line');
    if (!b) return;
    if (playing && playing.button === b) stop(); else play(b);
  });
  // Escape stops the reading from anywhere on the page; speech must also never run on into the next page.
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && playing) stop(); });
  addEventListener('pagehide', stop);
}
