// Voice typing for a question box: a microphone button that fills the box from speech, for a reader who finds typing
// Hindi or Marathi hard. It uses the browser's own speech recognition, so it is offered only where the browser has
// one. It never asks the question by itself: the words land in the box, and the reader checks them and presses
// Enter or the arrow.
//
// The browser, not this site, turns the speech into text, and most browsers do that on their maker's servers. So the
// first press says where the speech goes and waits for a second press before the microphone opens. This script
// sends nothing anywhere and keeps only two things on the device: the language chosen and that the line was shown.
//
// Another box (a follow-up question) gets the same control with attachVoice(box, { bar, before, after }).

const Recognition = window.SpeechRecognition || window.webkitSpeechRecognition;
// Brave and Opera ship the constructor with no speech service behind it: every start ends in a network error. Firefox
// has none. Browsers that hide their name the same way (Vivaldi) are caught by the network message, which names them.
export const canListen = Boolean(Recognition) && !navigator.brave && !/\bOPR\//.test(navigator.userAgent || '');

const LANGS = [['en-IN', 'English', 'en', 'English'], ['hi-IN', 'हिन्दी', 'hi', 'Hindi'], ['mr-IN', 'मराठी', 'mr', 'Marathi']];
const LANG_KEY = 'voice-lang', TOLD_KEY = 'voice-told';
const MIC = '<svg class="ui-ic" viewBox="0 0 24 24" width="24" height="24" aria-hidden="true" focusable="false">'
  + '<rect x="9" y="3.5" width="6" height="11" rx="3"/><path d="M5.5 11.5a6.5 6.5 0 0 0 13 0M12 18v2.5"/></svg>';
// While it listens the button shows a square: the sign of "press to stop", so the state is a shape and not only a color.
const SQUARE = '<svg class="ui-ic voice-stop" viewBox="0 0 24 24" width="24" height="24" aria-hidden="true" focusable="false">'
  + '<rect x="7.5" y="7.5" width="9" height="9" rx="1.5"/></svg>';

const stored = (key) => { try { return localStorage.getItem(key); } catch (e) { return null; } };
const store = (key, value) => { try { localStorage.setItem(key, value); return true; } catch (e) { return false; } };

// The language to listen in: the one chosen before, else the page's, else the first of the browser's own list
// that is Hindi or Marathi, else English as spoken in India.
function firstLanguage() {
  const known = (code) => LANGS.find((l) => l[0] === code || l[2] === String(code || '').toLowerCase().split('-')[0]);
  const saved = LANGS.find((l) => l[0] === stored(LANG_KEY));
  if (saved) return saved[0];
  const page = known(document.documentElement.lang);
  if (page && page[2] !== 'en') return page[0];
  const mine = (navigator.languages || [navigator.language]).map(known).find((l) => l && l[2] !== 'en');
  return (mine || LANGS[0])[0];
}

// Whose servers hear the speech, where the browser tells us enough to say. Every browser on an iPhone or iPad uses Apple's.
function service() {
  const ua = navigator.userAgent || '';
  if (/iPhone|iPad|iPod/.test(ua) || (/Macintosh/.test(ua) && navigator.maxTouchPoints > 1)) return 'Apple';
  if (/Edg\//.test(ua)) return 'Microsoft';
  if (/Chrome\//.test(ua)) return 'Google';
  if (/Safari\//.test(ua) && /Apple/.test(navigator.vendor || '')) return 'Apple';
  return '';
}
// How to allow a blocked microphone, in the words of the browser in hand.
function unblock() {
  const ua = navigator.userAgent || '';
  if (/iPhone|iPad|iPod/.test(ua) || (/Macintosh/.test(ua) && navigator.maxTouchPoints > 1))
    return 'The microphone is blocked for this site. Tap the "aA" or page menu beside the address, choose Website Settings, set Microphone to Allow, then press the microphone again.';
  if (service() === 'Apple')
    return 'The microphone is blocked for this site. In the Safari menu choose Settings for This Website, set Microphone to Allow, then press the microphone again.';
  return 'The microphone is blocked for this site. To allow it, open the site settings from the icon beside the address at the top of the browser, set Microphone to Allow, then press the microphone again.';
}
function firstLine() {
  const who = service();
  return (who ? `Voice typing sends what you say to ${who}'s speech service, which turns it into text.`
    : 'Voice typing sends what you say to the speech service of the company that makes your browser, which turns it into text.')
    + ' This site stores none of it.';
}

const WORDS = {
  opening: 'Opening the microphone…',
  listening: 'Listening. Speak now, and press the microphone again when you are done.',
  done: 'Check the words, then press Enter or the arrow to ask.',
  'no-speech': 'Nothing was heard. Press the microphone and speak again, a little closer.',
  'not-allowed': unblock,
  'service-not-allowed': 'Voice typing is switched off on this device. On an iPhone, iPad or Mac, turn on Dictation in Settings, then press the microphone again.',
  'audio-capture': 'No microphone was found. Connect one, or type your question.',
  network: 'The speech service could not be reached. Check your connection, or type your question. Some browsers, such as Vivaldi, have no speech service at all.',
  'language-not-supported': (name) => `This browser cannot listen in ${name}. Choose another language, or type your question.`,
  error: 'Voice typing stopped unexpectedly. Press the microphone to try again, or type your question.',
};

const announce = (text) => { const l = document.getElementById('copy-live'); if (l) { l.textContent = ''; l.textContent = text; } };
let told = stored(TOLD_KEY) === '1';
let current = null;   // the box that is listening now: one at a time on a page

export function attachVoice(box, { bar, before = null, after = bar } = {}) {
  if (!canListen || !box || !bar || bar.querySelector('.voice')) return null;
  const room = Number(box.maxLength) > 0 ? Number(box.maxLength) : 500;

  // The controls: the language, then the microphone. Fixed markup, written here.
  const wrap = document.createElement('div');
  wrap.className = 'voice';
  const select = document.createElement('select');
  select.className = 'voice-lang';
  select.setAttribute('aria-label', 'Language for voice typing');
  for (const [code, label, lang] of LANGS) {
    const o = document.createElement('option');
    o.value = code; o.textContent = label; o.lang = lang;
    select.append(o);
  }
  select.value = firstLanguage();
  const mic = document.createElement('button');
  mic.type = 'button';
  mic.className = 'icon-btn voice-mic';
  mic.setAttribute('aria-pressed', 'false');
  mic.setAttribute('aria-label', 'Speak your question');
  mic.innerHTML = MIC;
  wrap.append(select, mic);
  bar.insertBefore(wrap, before);
  // A click on the controls is theirs: the box around them treats a click on its bar as "put the cursor in the question".
  wrap.addEventListener('click', (e) => e.stopPropagation());

  // Under the box: the line shown before the first use, and what the microphone is doing or why it stopped.
  const panel = document.createElement('div');
  panel.className = 'voice-panel';
  panel.hidden = true;
  const status = document.createElement('p');
  status.className = 'voice-status';
  const first = document.createElement('div');
  first.className = 'voice-first';
  first.hidden = true;
  const line = document.createElement('p');
  line.textContent = firstLine();
  line.id = 'voice-first-' + (box.id || 'box');
  const go = document.createElement('button');
  go.type = 'button'; go.className = 'btn btn-quiet'; go.textContent = 'Start listening';
  go.setAttribute('aria-describedby', 'voice-first-' + (box.id || 'box'));
  const no = document.createElement('button');
  no.type = 'button'; no.className = 'btn btn-text'; no.textContent = 'Not now';
  const choices = document.createElement('div');
  choices.className = 'voice-choices';
  choices.append(go, no);
  first.append(line, choices);
  panel.append(first, status);
  after.after(panel);

  let rec = null, base = '', heard = false, problem = '', voiced = false;

  function say(text, failed = false, aloud = true) {
    first.hidden = true;
    status.textContent = text;
    status.toggleAttribute('data-error', failed);
    panel.hidden = !text;
    if (text && aloud) announce(text);
  }
  const listening = () => current === api && rec !== null;
  const gone = () => !box.isConnected || Boolean(box.closest('[hidden]'));

  function write(words) {
    const joined = (base && words ? base + ' ' : base) + words;
    box.value = joined.slice(0, room);
    box.dispatchEvent(new Event('input', { bubbles: true }));   // the page follows the words as it does typed ones
  }

  function finish() {
    const was = rec;
    rec = null;
    if (current === api) current = null;
    mic.setAttribute('aria-pressed', 'false');
    mic.innerHTML = MIC;
    // Words that came through the speech service stay marked while they are in the box, even if the question is
    // turned back (a Hindi or Marathi question with answers set to this device): the "stays on this device" line
    // returns only once the box is emptied.
    voiced = Boolean(box.value) && (voiced || heard);
    if (!voiced) box.form?.removeAttribute('data-voiced');
    if (!was) return;
    if (problem === 'aborted') say('', false, false);
    else if (problem) {
      const words = WORDS[problem] || WORDS.error;
      say(typeof words === 'function' ? words(LANGS.find((l) => l[0] === select.value)[3]) : words, true);   // unblock() ignores the name
    } else say(heard ? WORDS.done : WORDS['no-speech'], !heard);
  }

  function start() {
    if (current && current !== api) current.stop();
    document.dispatchEvent(new Event('voice-start'));   // Listen stops its reading and resets its button (web/js/listen.js)
    try { window.speechSynthesis?.cancel(); } catch (e) { /* nothing was being read */ }   // a verse read aloud would land in the box
    const r = new Recognition();
    r.lang = select.value;
    r.interimResults = true;      // the words show as they are heard
    r.continuous = false;         // one stretch of speech a press; a second press adds to it
    r.maxAlternatives = 1;
    base = box.value.trim();
    heard = false;
    problem = '';
    r.onresult = (e) => {
      if (rec !== r) return;
      if (gone()) { stopListening(true); return; }   // the box was put away (a new conversation): nothing is written into it
      let words = '';
      for (let i = 0; i < e.results.length; i++) words += ' ' + e.results[i][0].transcript;   // by index: not every browser's list can be looped over
      words = words.replace(/\s+/g, ' ').trim();
      if (words) heard = true;
      write(words);
    };
    r.onerror = (e) => { if (rec === r) problem = e.error || 'error'; };
    // "Listening" is said only once the microphone is open: before that, a permission prompt may still be on screen.
    r.onstart = () => { if (rec === r) say(WORDS.listening); };
    r.onend = () => { if (rec === r) finish(); };
    try {
      r.start();
    } catch (err) {
      console.error('Vivek Sarita: voice typing did not start', err);
      say(WORDS.error, true);
      return;
    }
    rec = r;
    current = api;
    mic.setAttribute('aria-pressed', 'true');
    mic.innerHTML = SQUARE;
    // What is said now, and words the speech service wrote, do not stay on this device: a line that says the question
    // does steps back (web/css/voice.css) until the box is emptied.
    box.form?.setAttribute('data-voiced', '');
    say(WORDS.opening, false, false);
  }

  function stopListening(abort = false) {
    if (!rec) return;
    const r = rec;
    if (abort) r.onresult = null;   // a result still on its way must not write over typed words or a question already asked
    try { if (abort) { problem = 'aborted'; r.abort(); } else r.stop(); } catch (e) { finish(); return; }
    // A browser that never says the listening ended must not leave the button pressed.
    setTimeout(() => { if (rec === r) finish(); }, 2500);
  }
  const api = { stop: () => stopListening(true) };

  mic.addEventListener('click', () => {
    if (listening()) { stopListening(); return; }
    if (told) { start(); return; }
    // The first use: say where the speech goes, and open the microphone only on a second, deliberate press.
    status.textContent = '';
    first.hidden = false;
    panel.hidden = false;
    go.focus();
  });
  go.addEventListener('click', () => {
    told = true;
    store(TOLD_KEY, '1');
    mic.focus();
    start();
  });
  no.addEventListener('click', () => { first.hidden = true; panel.hidden = true; mic.focus(); });
  select.addEventListener('change', () => {
    store(LANG_KEY, select.value);
    if (listening()) stopListening(true);   // the language in use cannot change mid-sentence: the next press listens in the new one
  });
  // Typing by hand takes the box back: listening stops and what was typed stays.
  box.addEventListener('input', (e) => {
    if (!box.value && !listening()) { voiced = false; box.form?.removeAttribute('data-voiced'); }
    if (!e.isTrusted) return;
    if (listening()) stopListening(true);
    else if (!first.hidden) return;
    else if (!panel.hidden) say('', false, false);
  });
  // Asking ends the listening; the question goes as it stands in the box.
  box.form?.addEventListener('submit', () => { stopListening(true); if (first.hidden) say('', false, false); });
  // "Start a new conversation" empties the boxes without an input event (home.js rest()): the microphone closes, and
  // the emptied box drops its mark.
  document.addEventListener('click', (e) => {
    if (!e.target.closest('.ask-again')) return;
    stopListening(true);
    setTimeout(() => { if (!box.value) { voiced = false; box.form?.removeAttribute("data-voiced"); } }, 0);   // after the page has emptied it
  });
  // Escape stops it from the box or from the controls themselves (focus sits on the microphone after a press).
  const escape = (e) => { if (e.key === 'Escape' && listening()) { e.preventDefault(); e.stopPropagation(); stopListening(); } };
  box.addEventListener('keydown', escape);
  wrap.addEventListener('keydown', escape);
  addEventListener('pagehide', () => stopListening(true));
  // The box can be put away without a submit or an input event: "New conversation" hides and empties the follow-up
  // box, and Back or Forward redraws the answer. Either way the microphone closes at once.
  addEventListener('popstate', () => stopListening(true));
  document.addEventListener('listen-start', () => stopListening(true));   // a verse is about to be read aloud (web/js/listen.js)
  const area = box.closest('section, form') || document.body;
  new MutationObserver(() => { if (listening() && gone()) stopListening(true); })
    .observe(area.closest('section') || area, { attributes: true, attributeFilter: ['hidden'], subtree: true });
  return api;
}

// The home page's question box, and the follow-up box under the latest answer (task #213).
const question = document.getElementById('ask-q');
if (question) attachVoice(question, { bar: question.closest('.askline')?.querySelector('.ask-bar'), before: question.closest('.askline')?.querySelector('.ask-send'), after: question.closest('.askline') });
const followUp = document.getElementById('ask-follow-q');
if (followUp) { const line = followUp.closest('.ask-follow-line'); attachVoice(followUp, { bar: line, before: line?.querySelector('.ask-send'), after: line }); }
