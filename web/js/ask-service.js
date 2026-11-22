// The home page's side of the answer service (service/ask.mjs, POST /api/ask): the reader's one-time choice between
// AI answers and answers worked out on this device, the stream reader, the earlier turns a follow-up carries, and the
// order a question goes through. Nothing here touches the page: home.js hands in what draws (`ui`), so the order can be
// tested in Node with a stand-in fetch.
//
// The order, for every question, typed, a starting point, a follow-up or one carried in the address:
//   1. the crisis check on the device answers at once, and such a question is never sent;
//   2. with no choice made yet, the choice is shown and nothing is sent, but only where the service is there: a page
//      served with no /api (a plain static server) answers on this device and never offers the AI guide;
//   3. on this device (chosen, or the service skipped for this visit): the engine as before;
//   4. AI answers: { q, build, turns } is sent and the reply drawn as it streams. A withdraw, any status but 200, a
//      reply that is not the stream, a network failure, no first event within 15 s or no end within 60 s: what was
//      shown is discarded and the device answer drawn, with a quiet line that says so.

import { answerFor } from './ask.js';

export const FIRST_MS = 15000;   // no first event by then: the device answers
export const END_MS = 60000;     // no end by then: the device answers
export const MAX_TURNS = 2;      // earlier turns a follow-up carries, as service/ask.mjs accepts
export const PROBE_MS = 3000;    // the one GET that asks whether the service is here

const CHOICE = 'answer-mode';    // 'ai' or 'device'
const TOLD = 'answer-ai-told';   // set once the first AI answer on this device has said it was written by an AI guide

// The choice and the disclosure flag, kept in localStorage. With storage off (a private window, blocked site data) they
// live for this visit only, so the choice is asked once per visit. `get` returns the storage, or throws.
export function choiceStore(get = () => globalThis.localStorage) {
  const mem = new Map();
  const read = (k) => { try { const v = get().getItem(k); if (v !== null) return v; } catch (e) { /* storage is off */ } return mem.has(k) ? mem.get(k) : null; };
  const write = (k, v) => { mem.set(k, v); try { get().setItem(k, v); } catch (e) { /* kept for this visit only */ } };
  return {
    choice: () => { const v = read(CHOICE); return v === 'ai' || v === 'device' ? v : null; },
    choose: (v) => write(CHOICE, v === 'ai' ? 'ai' : 'device'),
    told: () => read(TOLD) === '1',
    tell: () => write(TOLD, '1'),
  };
}

// The last answer as a turn the service signed, added to the earlier ones; the oldest is dropped past MAX_TURNS.
export const addTurn = (turns, turn) => [...turns, turn].slice(-MAX_TURNS);

// Reads the service's answer to one question. `onLine(lines)` is called with every 'line' text so far, each time one
// arrives. Resolves to one of:
//   { t: 'end', lines, turn }          the answer is whole; `turn` signs it for a follow-up
//   { t: 'crisis', help, calm }        the help lines replace anything shown
//   { t: 'fallback', why, skip }       answer on the device; `skip`: leave the service alone for the rest of the visit
// Never rejects. `signal` aborts it (a newer question); it then resolves as a fallback the caller ignores.
export async function streamAnswer({ fetchFn, url, body, onLine = () => {}, signal, firstMs = FIRST_MS, endMs = END_MS }) {
  const ctl = new AbortController();
  const stop = () => ctl.abort();
  if (signal) { if (signal.aborted) ctl.abort(); else signal.addEventListener('abort', stop, { once: true }); }
  let late = '';
  const first = setTimeout(() => { late = 'first-timeout'; ctl.abort(); }, firstMs);
  const whole = setTimeout(() => { late = 'end-timeout'; ctl.abort(); }, endMs);
  const fallback = (why, skip = false) => ({ t: 'fallback', why, skip });
  const lines = [];
  try {
    let res;
    try {
      res = await fetchFn(url, { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(body),
        signal: ctl.signal, credentials: 'omit', cache: 'no-store', referrerPolicy: 'no-referrer' });
    } catch (e) { return fallback(late || (signal && signal.aborted ? 'cancel' : 'network')); }
    if (res.status !== 200) {
      let error = '';
      try { error = String((await res.json()).error || ''); } catch (e) { /* not the service's JSON */ }
      // A static server with no /api (404, 405), or a service with no key: nothing will answer this visit. A spent
      // budget, a build the service does not hold, a refused body: this question only.
      const skip = res.status === 404 || res.status === 405 || res.status === 501 || (res.status === 503 && error === 'off');
      return fallback(res.status === 503 && error ? error : 'status ' + res.status, skip);
    }
    // A host that answers every address with a page (200, text/html) has no service either.
    if (!/ndjson/i.test(res.headers.get('content-type') || '') || !res.body) return fallback('not-stream', true);
    const reader = res.body.getReader();
    const dec = new TextDecoder();
    let buf = '';
    for (;;) {
      const { value, done } = await reader.read();
      if (done) break;
      buf += dec.decode(value, { stream: true });
      for (let nl = buf.indexOf('\n'); nl >= 0; nl = buf.indexOf('\n')) {
        const raw = buf.slice(0, nl).trim();
        buf = buf.slice(nl + 1);
        if (!raw) continue;
        let ev;
        try { ev = JSON.parse(raw); } catch (e) { return fallback('malformed'); }
        if (!ev || typeof ev !== 'object') return fallback('malformed');
        clearTimeout(first);
        if (ev.t === 'line') {
          if (typeof ev.text !== 'string') return fallback('malformed');
          lines.push(ev.text);
          onLine(lines.slice());
        } else if (ev.t === 'crisis') return { t: 'crisis', help: ev.help, calm: ev.calm };
        else if (ev.t === 'withdraw') return fallback('withdraw');
        else if (ev.t === 'end') return { t: 'end', lines, turn: typeof ev.turn === 'string' ? ev.turn : '' };
        // any other event (the eval's debug view) is not for the page
      }
    }
    return fallback('cut');   // the stream closed with no end
  } catch (e) {
    return fallback(late || (signal && signal.aborted ? 'cancel' : 'network'));
  } finally {
    clearTimeout(first);
    clearTimeout(whole);
    if (signal) signal.removeEventListener('abort', stop);
    ctl.abort();   // a stream still open is closed
  }
}

// The question flow. `ui` draws; each call is made only while its question is still the newest:
//   ui.crisis(question, ev, early, opts)   help lines: ev is null for the device's own check (its result in `early`), or
//                                    the service's crisis event { help, calm }
//   ui.choose(question, opts)        the one-time choice; when made, home.js calls ask(question, opts) again
//   ui.busy(state)                   the "Asking…" state of the box: true, 'writing' (the service is asked), or false
//   ui.failed(err)                   the library's data did not load
//   ui.device(A, question, result, note)   the device answer; `note` true when AI answers were chosen and it stands in,
//                                    'offer' when it answers a question from the address (see below)
//   ui.lines(A, question, lines, opts, first)   the reply so far; returns true when something is drawn. `first` is true
//                                    until this question's reply has drawn once, so the page knows to open the answer
//   ui.end(A, question, lines, opts, first)     the whole reply; returns false when it holds no answer to show (the
//                                    device answers)
// The answers the service gave in this visit are kept by question (the last ANSWERS), so Back, Forward and a starting
// point asked again draw the same answer again without sending the question a second time. A question that comes from
// the address (`opts.fromAddress`: Back, Forward, a reload, a saved link) is never sent: with no kept answer the device
// answers it, and the page offers to ask the AI guide by a click.
// `opts` is passed through untouched (home.js keeps `moveFocus` there), apart from `follow`: true for a follow-up,
// which carries the earlier turns. `load()` returns the Ask data ({ d, ... } as loadAsk gives it); the build id sent is its `d.id`.
const ANSWERS = 8;
// `log(why)` hears once why a question the service was asked was answered on the device (home.js passes console.info).
// Whether the answer service is behind this page, asked once with a GET that carries nothing: the service answers any
// method but POST with 405 and its own JSON ({ error: 'method' }); a static server answers 404 or 501, and a host that
// serves a page for every address answers 200 with HTML. A clear answer is kept for the visit; a network failure or no
// answer within `ms` counts as absent for this question only, so a slow moment does not hide the guide for good.
export function serviceProbe({ fetchFn, url, ms = PROBE_MS }) {
  let known = null;
  return async () => {
    if (known !== null) return known;
    const ctl = new AbortController();
    const timer = setTimeout(() => ctl.abort(), ms);
    try {
      const res = await fetchFn(url, { method: 'GET', signal: ctl.signal, credentials: 'omit', cache: 'no-store', referrerPolicy: 'no-referrer' });
      let error = '';
      if (res.status === 405) { try { error = String((await res.json()).error || ''); } catch (e) { /* not the service's JSON */ } }
      known = res.status === 405 && error === 'method';
      return known;
    } catch (e) { return false; } finally { clearTimeout(timer); }
  };
}

export function makeAsker({ fetchFn, store, preCrisis, load, ui, url = 'api/ask', firstMs = FIRST_MS, endMs = END_MS, log = () => {},
  probe = serviceProbe({ fetchFn, url }) }) {
  let asked = 0, skipped = false, turns = [], ctl = null;
  // What the service answered in this visit, by the question and the earlier questions it was sent with, so a
  // follow-up never gets an answer written for another context. A question from the address takes the latest answer
  // to that question, whatever its context, since history returns to a page, not to a conversation.
  const answered = new Map();   // key -> { question, lines, turn, sent }
  const keyOf = (question, sent) => JSON.stringify([question, ...sent.map((t) => t.q)]);
  const keep = (key, entry) => { answered.delete(key); answered.set(key, entry); if (answered.size > ANSWERS) answered.delete(answered.keys().next().value); };
  const kept = (question, sent, any) => (any ? [...answered.values()].reverse().find((e) => e.question === question) : answered.get(keyOf(question, sent)));
  const chain = (question, { lines, turn, sent }) => (turn ? addTurn(sent, { q: question, a: lines.join('\n').trim(), sig: turn }) : []);
  const cancel = () => { asked++; if (ctl) ctl.abort(); ctl = null; };

  async function ask(question, opts = {}) {
    cancel();
    const mine = asked, live = () => mine === asked;
    const early = answerFor(preCrisis, question);
    if (early.crisis) { turns = []; ui.crisis(question, null, early, opts); return 'crisis'; }
    let choice = store.choice();
    ui.busy(true);
    if (!choice) {
      const here = await probe();
      if (!live()) return 'stale';
      if (here) { ui.busy(false); ui.choose(question, opts); return 'choose'; }
      log('no answer service behind this page');
      choice = 'device';   // for this question only; nothing is stored, so a page with the service still offers the choice
    }
    let A;
    try { A = await load(); } catch (err) { if (live()) { ui.busy(false); ui.failed(err); } return 'failed'; }
    if (!live()) return 'stale';
    const sent = opts.follow ? turns : [];
    turns = [];   // a typed question starts afresh; a follow-up carries what it was sent with, plus its own answer
    const device = (note) => { ui.busy(false); ui.device(A, question, answerFor(A, question), note, opts); return note === 'offer' ? 'offer' : note ? 'fallback' : 'device'; };
    if (choice !== 'ai') return device(false);
    const again = kept(question, sent, opts.fromAddress);
    if (again && ui.end(A, question, again.lines, opts, true)) { ui.busy(false); keep(keyOf(question, again.sent), again); turns = chain(question, again); return 'again'; }
    if (opts.fromAddress) return device('offer');
    if (skipped) { log('skipped for this visit'); return device(true); }
    ui.busy('writing');
    ctl = new AbortController();
    // The box stays busy until the reply is whole: the guide is still writing while its first lines show.
    let drawn = false;
    const out = await streamAnswer({ fetchFn, url, body: { q: question, build: A.d.id, turns: sent }, signal: ctl.signal, firstMs, endMs,
      onLine: (lines) => { if (live() && ui.lines(A, question, lines, opts, !drawn)) drawn = true; } });
    if (!live()) return 'stale';
    ctl = null;
    if (out.t === 'crisis') { ui.busy(false); ui.crisis(question, out, early, opts); return 'crisis'; }
    if (out.t === 'end' && ui.end(A, question, out.lines, opts, !drawn)) {
      ui.busy(false);
      const entry = { question, lines: out.lines, turn: out.turn, sent };
      keep(keyOf(question, sent), entry);
      turns = chain(question, entry);
      return 'ai';
    }
    if (out.t === 'fallback' && out.skip) skipped = true;
    log(out.t === 'fallback' ? out.why : 'nothing to show');   // an end whose reply held no answer to draw
    return device(true);
  }

  return { ask, cancel, turns: () => turns, skipped: () => skipped };
}
