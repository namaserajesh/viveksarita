// Listen: a verse read aloud. A Bhagavad Gita verse first plays its recorded recitation (Samskrita Samvadah's
// parayana, one clip per verse, served from this site); then our meaning is read with an English voice the reader's
// browser offers (its speech synthesis). The button stands beside "Copy as a quote", so it is on every verse that has
// its actions: the reader, today's verse, an answer, a theme, a topic, an area and the wall of lines. The only things
// fetched are recordings: a Gita clip from this site and the meaning from our audio site; nothing is recorded. The most natural voice the browser offers reads the
// meaning, even an online one: the meaning is our own published text and says nothing about the reader, so sending it
// to a voice's maker costs no privacy (the Privacy page says so).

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
const CLIP_BASE = '/assets/audio/gita/';
// The recorded English meanings (Kokoro af_aoede, Rajesh Namase, 2026-12-10), one clip per meaning, served by our own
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
let voices = { en: null, enLocal: null, sa: null, mr: null };

const live = (text) => { const l = document.getElementById('copy-live'); if (l) { l.textContent = ''; l.textContent = text; } };
function name(button, on) {
  const ref = button.dataset.ref;
  // Fixed markup written here (a drawn sign and one of two words); the verse's own words only ever go into an attribute.
  button.innerHTML = (on ? STOP : SPEAKER) + '<span>' + (on ? 'Stop' : 'Listen') + '</span>';
  button.setAttribute('aria-label', (on ? 'Stop reading ' : 'Listen to ') + ref);
  button.toggleAttribute('data-playing', on);
}
function clearNote(row) { row.querySelector('.listen-note')?.remove(); }

function stop() {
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
  const status = button.parentElement.querySelector('.copy-status');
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
  words.textContent = withOriginal && v.clip
    ? (voices.en ? 'Playing the recitation by Samskrita Samvadah, then the meaning.' : 'Playing the recitation by Samskrita Samvadah.')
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
  const copy = button.parentElement.querySelector('.copy-quote');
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
  playing = { button, id, said: [], audio: null };   // the utterances stay referenced: a browser may drop one it thinks unused, and its end with it
  name(button, true);
  note(button, { ...v, clip: recorded ? v.clip : null }, withOriginal, canOriginal);
  // A browser that never starts (its voices gone, sound refused) must not leave the button saying "Stop" for good.
  let started = false;
  // An online voice that fails (no network, its service down) gives way to the best voice kept on the device, once,
  // for the rest of the visit.
  const fallBack = () => {
    if (!voices.en || voices.en.localService || !voices.enLocal) return false;
    voices.en = voices.enLocal;
    stop();
    play(button);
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
    meaningClip(v.en).then((url) => {
      if (!current()) return;
      if (!url) { if (queue.length) speakMeaning(); else fail(button); return; }
      clip(url, id, () => { started = true; }, stop, () => {
        meaningFailed.add(url);
        if (queue.length) speakMeaning(); else fail(button);
      });
    });
  };
  if (withOriginal && recorded) {
    // The recitation first; a clip that fails (missing, offline) or never starts is remembered for the visit, and the
    // meaning follows straight away.
    clip(v.clip, id, () => { started = true; }, meaning, () => { clipFailed.add(v.clip); note(button, { ...v, clip: null }, false, false); meaning(); });
    return;
  }
  if (withOriginal) { speakMeaning(); return; }   // the device-voice original path (ORIGINAL_ALOUD), unused
  meaning();
}

// One recorded clip: `onEnd` when it finishes, `onFail` when it errors or has not started after 8 seconds.
function clip(url, id, onStart, onEnd, onFail) {
  const current = () => playing && playing.id === id;
  const audio = new Audio(url);
  playing.audio = audio;
  let started = false, done = false;
  const failOnce = () => { if (done || !current()) return; done = true; playing.audio = null; audio.pause(); onFail(); };
  audio.addEventListener('playing', () => { started = true; onStart(); }, { once: true });
  audio.addEventListener('error', failOnce, { once: true });
  audio.addEventListener('ended', () => { if (done || !current()) return; done = true; playing.audio = null; onEnd(); }, { once: true });
  setTimeout(() => { if (!started) failOnce(); }, 8000);
  audio.play().catch((err) => { if (err.name !== 'AbortError') failOnce(); });
}

// The recorded meaning's address: its file is named by the first 16 hex digits of the SHA-256 of the meaning exactly as
// shown (tools/recitation/meanings.py), so a meaning edited after it was recorded finds no clip and is read by the
// browser's voice instead of playing old words. No address without the Web Crypto API (an insecure page).
async function meaningClip(en) {
  if (!MEANING_BASE || !window.crypto?.subtle) return null;
  try {
    const bytes = new TextEncoder().encode(en.normalize('NFC'));
    const hash = await crypto.subtle.digest('SHA-256', bytes);
    const key = [...new Uint8Array(hash)].slice(0, 8).map((b) => b.toString(16).padStart(2, '0')).join('');
    const url = `${MEANING_BASE}${key}.m4a`;
    return meaningFailed.has(url) ? null : url;
  } catch (e) { return null; }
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
      if (i === queue.length - 1) u.onend = () => { if (playing && playing.id === id) stop(); };
      playing.said.push(u);
      synth.speak(u);
    });
  } catch (err) {
    console.error('Vivek Sarita: the line could not be read aloud', err);
    fail(button);
  }
}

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
      play(button);
      button.focus();   // the choice pressed has been replaced by its opposite: focus stays on the verse's own button
      return;
    }
    const b = e.target.closest('.listen-line');
    if (!b) return;
    if (playing && playing.button === b) stop(); else play(b);
  });
  // Escape stops the reading from anywhere on the page; speech must also never run on into the next page.
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && playing) stop(); });
  addEventListener('pagehide', stop);
}
