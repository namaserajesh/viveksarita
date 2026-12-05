// The home page's side of the answer service (service/ask.mjs, POST /api/ask): the reader's setting for answers worked
// out on this device (made on the Disclaimer page), whether the service is behind the page, the stream reader, the earlier turns a follow-up carries, and the
// order a question goes through. Nothing here touches the page: home.js hands in what draws (`ui`), so the order can be
// tested in Node with a stand-in fetch.
//
// The order, for every question, typed, a starting point, a follow-up or one carried in the address:
//   1. the crisis check runs on the device first; a crisis is answered like any question, its help lines after the
//      answer (on this device, they are drawn at once and stay under the answer when it comes);
//   2. with no setting made, the question goes to the AI guide when the service is behind the page (no choice
//      card: the reader types and presses Enter, decided 2026-11-22); a page served with no /api (a plain
//      static server) answers on this device. A reader who set "Answer on this device" (the Disclaimer page) is never sent;
//   3. on this device (chosen, or the service skipped for this visit): the engine as before;
//   4. AI answers: { q, build, turns } is sent and the reply drawn as it streams. A withdraw, any status but 200, a
//      reply that is not the stream, a network failure, no first event within 15 s or no end within 60 s: what was
//      shown is discarded and the device answer drawn, with a quiet line that says so.
//
// Two shapes of follow-up, chosen by what the service says it takes (plan item 6 of PR B, 2026-12-05): a service whose
// probe answer carries `v: 2` gets the conversation body { v: 2, q, build, conv, turns: [{ seq, q, memo, msig }] }, the
// last MAX_CONV_TURNS answers of the thread on screen; any other service the old body { q, build, turns: [{ q, a, sig }] },
// two turns at most. So the page keeps working if the service is rolled back, and an old tab keeps working against
// the new service.

import { answerFor, abuseCueIn } from './ask.js';
import { screenForCrisis } from './crisis-screen.js';

export const FIRST_MS = 15000;   // no first event by then: the device answers
export const END_MS = 60000;     // no end by then: the device answers
export const MAX_TURNS = 2;      // earlier turns a follow-up carries, as service/ask.mjs accepts
export const MAX_CONV_TURNS = 12;   // earlier answers a conversation follow-up carries (v2), as service/ask.mjs keeps
export const PROBE_MS = 3000;    // the one GET that asks whether the service is here

export const CHOICE = 'answer-mode';   // 'device': never send; 'ai' or no value: the guide answers where the service is.
// site.js writes the same key from the Disclaimer page.

// The setting, kept in localStorage. With storage off (a private window, blocked site data) a choice lives for this
// visit only. `get` returns the storage, or throws.
export function choiceStore(get = () => globalThis.localStorage) {
  const mem = new Map();
  const read = (k) => { try { const v = get().getItem(k); if (v !== null) return v; } catch (e) { /* storage is off */ } return mem.has(k) ? mem.get(k) : null; };
  const write = (k, v) => { mem.set(k, v); try { get().setItem(k, v); } catch (e) { /* kept for this visit only */ } };
  return {
    choice: () => { const v = read(CHOICE); return v === 'ai' || v === 'device' ? v : null; },
    choose: (v) => write(CHOICE, v === 'ai' ? 'ai' : 'device'),
  };
}

// The last answer as a turn the service signed, added to the earlier ones; the oldest is dropped past MAX_TURNS.
export const addTurn = (turns, turn) => [...turns, turn].slice(-MAX_TURNS);

// What the service signed for one answer, as the page keeps it: `q` the question, `a` the answer's lines joined and
// trimmed and `sig` its v1 signature; `conv`, `seq`, `memo` and `msig` the v2 ones, when the service sent them. Null
// when the end carried no signature at all (a crisis or abuse answer, or an old service with none).
export function tokenOf(question, lines, out) {
  const v2 = typeof out.memo === 'string' && typeof out.msig === 'string' && typeof out.conv === 'string' && Number.isSafeInteger(out.seq);
  if (!out.turn && !v2) return null;
  const token = { q: question, a: lines.join('\n').trim(), sig: out.turn || '' };
  if (v2) Object.assign(token, { conv: out.conv, seq: out.seq, memo: out.memo, msig: out.msig });
  return token;
}

// The earlier turns a follow-up sends, from the signed answers of the thread on screen, oldest first (`branch`; a
// device answer or a crisis answer has no token and is not in it). v2: the newest unbroken run of one conversation
// (one `conv`, each `seq` one after the one before), at most MAX_CONV_TURNS; so steps from two branches are never
// mixed, since a branch after Back is a prefix of the thread plus its own answers. v1: the last MAX_TURNS answers
// that carry a v1 signature.
export function turnsFor(branch, v2) {
  const signed = (branch || []).filter((t) => t && typeof t.q === 'string');
  if (!v2) return signed.filter((t) => t.sig).slice(-MAX_TURNS).map(({ q, a, sig }) => ({ q, a, sig }));
  const run = [];
  for (let i = signed.length - 1; i >= 0 && run.length < MAX_CONV_TURNS; i--) {
    const t = signed[i];
    if (typeof t.memo !== 'string') break;
    if (run.length && (t.conv !== run[0].conv || t.seq !== run[0].seq - 1)) break;
    run.unshift(t);
  }
  return run.map(({ conv, seq, q, memo, msig }) => ({ conv, seq, q, memo, msig }));
}

// The body for one question: v2 with the conversation's id and turns, or v1 as before.
export function bodyFor(question, build, sent, v2) {
  if (!v2) return { q: question, build, turns: sent };
  const body = { v: 2, q: question, build, turns: sent.map(({ seq, q, memo, msig }) => ({ seq, q, memo, msig })) };
  if (sent.length) body.conv = sent[0].conv;
  return body;
}

// Reads the service's answer to one question. `onLine(lines)` is called with every 'line' text so far, each time one
// arrives. Resolves to one of:
//   { t: 'end', lines, turn, help }    the answer is whole; `turn` signs it for a follow-up; `help` ({ help, calm }) is
//                                      the help lines a crisis or abuse answer carries after it, else null. A v2
//                                      service's end adds `conv`, `seq`, `memo` and `msig` (all four, or none)
//   { t: 'crisis', help, calm }        the help lines replace anything shown. `device: true` and `policy` when the
//                                      service could not answer at all: the page may draw its own screened answer
//   { t: 'fallback', why, skip }       answer on the device; `skip`: leave the service alone for the rest of the visit
// Never rejects. `signal` aborts it (a newer question); it then resolves as a fallback the caller ignores.
export async function streamAnswer({ fetchFn, url, body, onLine = () => {}, signal, firstMs = FIRST_MS, endMs = END_MS }) {
  const ctl = new AbortController();
  const stop = () => ctl.abort();
  if (signal) { if (signal.aborted) ctl.abort(); else signal.addEventListener('abort', stop, { once: true }); }
  let late = '';
  const first = setTimeout(() => { late = 'first-timeout'; ctl.abort(); }, firstMs);
  const whole = setTimeout(() => { late = 'end-timeout'; ctl.abort(); }, endMs);
  const lines = [];
  let help = null;
  // A stream that already named its help lines and then broke gives those help lines alone, never a device answer.
  const fallback = (why, skip = false) => (help ? { t: 'crisis', help: help.help, calm: help.calm } : { t: 'fallback', why, skip });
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
        } else if (ev.t === 'crisis') return { t: 'crisis', help: ev.help, calm: ev.calm, ...(ev.device === true ? { device: true, policy: ev.policy } : {}) };
        else if (ev.t === 'help') help = { help: ev.help, calm: ev.calm };
        else if (ev.t === 'safety') help = help || { help: ev.help, calm: ev.calm };   // not drawn: only a broken stream uses it
        else if (ev.t === 'withdraw') return fallback('withdraw');
        else if (ev.t === 'end') {
          const end = { t: 'end', lines, turn: typeof ev.turn === 'string' ? ev.turn : '', help };
          if (typeof ev.memo === 'string' && typeof ev.msig === 'string' && typeof ev.conv === 'string' && Number.isSafeInteger(ev.seq)) {
            Object.assign(end, { memo: ev.memo, msig: ev.msig, conv: ev.conv, seq: ev.seq });
          }
          return end;
        }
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
//   ui.help(question, help, early, opts)   the help lines drawn after a crisis or abuse answer: { help, calm } from the
//                                    service, or { device: true } for the device's own lines
//   ui.crisis(question, ev, early, opts)   help lines: ev is null for the device's own check (its result in `early`), or
//                                    the service's crisis event { help, calm }
//   ui.service(on)                   optional: whether questions now go to the AI guide (the service answered the probe
//                                    and has not failed for this visit), called before anything is sent, so the line
//                                    under the box never says otherwise
//   ui.busy(state)                   the "Asking…" state of the box: true, 'writing' (the service is asked), or false
//   ui.failed(err)                   the library's data did not load
//   ui.device(A, question, result, note)   the device answer; `note` true when it stands in for the guide's answer,
//                                    'offer' when it answers a question from the address (see below)
//   ui.lines(A, question, lines, opts, first)   the reply so far; returns true when something is drawn. `first` is true
//                                    until this question's reply has drawn once, so the page knows to open the answer
//   ui.end(A, question, lines, opts, first)     the whole reply; returns false when it holds no answer to show (the
//                                    device answers)
//   ui.settled(question, { via, token }, opts)   optional: the question is answered and drawn. `via` is what this
//                                    call returns ('ai', 'again', 'device', 'fallback', 'offer', 'crisis',
//                                    'device-help'); `token` what the service signed for it (tokenOf), or null for
//                                    a device answer and for any answer that carried the help lines
// The answers the service gave in this visit are kept by question (the last ANSWERS), so Back, Forward and a starting
// point asked again draw the same answer again without sending the question a second time. A question that comes from
// the address (`opts.fromAddress`: Back, Forward, a reload, a saved link) is never sent: with no kept answer the device
// answers it, and the page offers the full answer on a press ("Get the full answer").
// `opts` is passed through untouched (home.js keeps `moveFocus` there), apart from `branch` and `follow`. `branch`: the
// tokens of the thread on screen before this question, oldest first ([] for a new conversation); the turns sent come
// from it alone (turnsFor), so after Back only the branch on screen is sent. Without `branch`, `follow: true` carries
// the turns of the last answers asked here, as before conversations. `load()` returns the Ask data ({ d, ... } as
// loadAsk gives it); the build id sent is its `d.id`.
const ANSWERS = 8;
// `log(why)` hears once why a question the service was asked was answered on the device (home.js passes console.info).
// Whether the answer service is behind this page, asked once with a GET that carries nothing: the service answers any
// method but POST with 405 and its own JSON ({ error: 'method' }); a static server answers 404 or 501, and a host that
// serves a page for every address answers 200 with HTML. A clear answer is kept for the visit; a network failure or no
// answer within `ms` counts as absent for this question only, so a slow moment does not hide the guide for good. Calls
// made while one GET is on its way share it.
// `probe.version()` is 2 once the service has said it takes conversation bodies (`v: 2` in that answer), else 1.
export function serviceProbe({ fetchFn, url, ms = PROBE_MS }) {
  let known = null, pending = null, version = 1;
  const once = async () => {
    const ctl = new AbortController();
    const timer = setTimeout(() => ctl.abort(), ms);
    try {
      const res = await fetchFn(url, { method: 'GET', signal: ctl.signal, credentials: 'omit', cache: 'no-store', referrerPolicy: 'no-referrer' });
      let said = {};
      if (res.status === 405) { try { said = (await res.json()) || {}; } catch (e) { /* not the service's JSON */ } }
      known = res.status === 405 && String(said.error || '') === 'method';
      version = known && said.v === 2 ? 2 : 1;
      return known;
    } catch (e) { return false; } finally { clearTimeout(timer); pending = null; }
  };
  const probe = () => (known !== null ? Promise.resolve(known) : (pending ||= once()));
  probe.version = () => version;
  return probe;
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
  const chain = (question, { lines, turn, sent }) => (turn ? addTurn(sent.filter((t) => t.sig), { q: question, a: lines.join('\n').trim(), sig: turn }) : []);
  // Whether the service takes conversation bodies: only once its probe answer said so (a stand-in probe with no
  // version, or a service that never answered the probe, gets v1 bodies).
  const v2 = () => typeof probe.version === 'function' && probe.version() === 2;
  const cancel = () => { asked++; if (ctl) ctl.abort(); ctl = null; };
  // Tells the page whether questions now go to the guide; said before any question is sent.
  const report = (here) => { if (ui.service) ui.service(Boolean(here) && !skipped); return here; };
  const here = () => probe().then(report);

  async function ask(question, opts = {}) {
    cancel();
    const mine = asked, live = () => mine === asked;
    // A crisis phrase read on the device is answered like any other question, the answer first and the help lines
    // after it (the owner's decision: 2026-12-02 for the
    // guide, 2026-12-03 for the device). Answered on the device, the help lines are
    // drawn at once, before the data loads, and the device's answer then takes the page with them after it; if the
    // data cannot load, the help lines stay alone. The guide's own crisis event still gives the help lines alone.
    // Nothing about it enters the address or the log.
    const early = answerFor(preCrisis, question);
    // Every answer drawn is reported once, with what the service signed for it, so the page can keep its thread.
    const settled = (via, token = null) => { if (ui.settled && live()) ui.settled(question, { via, token }, opts); return via; };
    const fixed = (ev) => { turns = []; ui.busy(false); ui.crisis(question, ev, early, opts); return settled('crisis'); };
    let helpUp = false;
    // The help lines need no data: never wait on a load. Not settled yet: the answer above them may still come.
    const helpFirst = () => { if (!helpUp) { helpUp = true; turns = []; ui.busy(false); ui.crisis(question, null, early, opts); } };
    let choice = store.choice();
    if (early.crisis && choice === 'device') helpFirst(); else ui.busy(true);
    if (!choice) {
      const found = await here();
      if (!live()) return 'stale';
      if (!found) log('no answer service behind this page');
      choice = found ? 'ai' : 'device';   // for this question only; nothing is stored
      if (early.crisis && choice === 'device') helpFirst();
    }
    let A;
    try { A = await load(); } catch (err) { if (!live()) return 'stale'; if (early.crisis) return helpUp ? settled('crisis') : fixed(null); ui.busy(false); ui.failed(err); return 'failed'; }
    if (!live()) return 'stale';
    // A follow-up from the thread on screen needs to know which body the service takes. The probe's answer is kept
    // for the visit, so this waits only when the reader set "ai" and nothing has asked the probe yet.
    if (choice === 'ai' && opts.branch && opts.branch.length && typeof probe.version === 'function') { await probe(); if (!live()) return 'stale'; }
    const proto2 = v2();
    const sent = opts.branch ? turnsFor(opts.branch, proto2) : opts.follow ? turns : [];
    turns = [];   // a typed question starts afresh; a follow-up carries what it was sent with, plus its own answer
    const device = (note) => {
      ui.busy(false);
      if (early.crisis) {
        // The answer as for any question, then the device's own help lines; a crisis answer starts no conversation.
        // Lines that speak of death, fate or past deeds, a method, or staying with someone who hurts are dropped,
        // as the guide's evidence drops them, and what is left is screened whole (crisis-screen.js). The help lines
        // stay the whole reply when nothing fit is left (never "nothing matches" above them), and for abuse: the
        // device cannot tell advice for a couple from advice for someone being hurt; only the guide is told it.
        turns = [];
        // Abuse is read on its own: with a self-harm cue as well, the check's result carries no abuse mark.
        const abuse = early.abuse || abuseCueIn(preCrisis, question) || abuseCueIn(A, question);
        const plain = abuse ? null : screenForCrisis(answerFor(A, question, { ordinary: true }), A.d);
        if (!plain) return helpUp ? settled('crisis') : fixed(null);
        ui.device(A, question, plain, note, opts);
        ui.help(question, { device: true }, early, opts);
        return settled('device-help');
      }
      ui.device(A, question, answerFor(A, question), note, opts);
      return settled(note === 'offer' ? 'offer' : note ? 'fallback' : 'device');
    };
    if (choice !== 'ai') return device(false);
    const again = kept(question, sent, opts.fromAddress);
    if (again && ui.end(A, question, again.lines, opts, true)) {
      ui.busy(false); if (again.help) ui.help(question, again.help, early, opts);
      keep(keyOf(question, again.sent), again); turns = again.help ? [] : chain(question, again);
      return settled('again', again.help ? null : again.token || null);
    }
    if (opts.fromAddress) return device('offer');
    if (skipped) { log('skipped for this visit'); return device(true); }
    ui.busy('writing');
    ctl = new AbortController();
    // The box stays busy until the reply is whole: the guide is still writing while its first lines show.
    let drawn = false;
    const out = await streamAnswer({ fetchFn, url, body: bodyFor(question, A.d.id, sent, proto2), signal: ctl.signal, firstMs, endMs,
      onLine: (lines) => { if (live() && ui.lines(A, question, lines, opts, !drawn)) drawn = true; } });
    if (!live()) return 'stale';
    ctl = null;
    if (out.t === 'crisis') {
      // The service could not answer at all and read danger in the conversation (`device: true`): the device's own
      // screened answer with the service's help lines after it (the owner's decision, 2026-12-05), as for a crisis
      // phrase read here. An abuse reading, or abuse resources in the help lines, gets the help lines alone: the
      // device cannot tell advice for a couple from advice for someone being hurt.
      const abuse = out.policy === 'abuse' || Boolean(out.help) || early.abuse || abuseCueIn(preCrisis, question) || abuseCueIn(A, question);
      const plain = out.device && !abuse ? screenForCrisis(answerFor(A, question, { ordinary: true }), A.d) : null;
      if (!plain) return fixed(out);
      turns = [];
      ui.busy(false);
      ui.device(A, question, plain, true, opts);
      ui.help(question, { help: out.help, calm: out.calm }, early, opts);
      return settled('device-help');
    }
    if (out.t === 'end' && ui.end(A, question, out.lines, opts, !drawn)) {
      ui.busy(false);
      // The help lines follow the answer: the service's, or the device's own when the service sent none.
      const help = out.help || (early.crisis ? { device: true } : null);
      if (help) ui.help(question, help, early, opts);
      const token = help ? null : tokenOf(question, out.lines, out);
      const entry = { question, lines: out.lines, turn: out.turn, sent, help, token };
      keep(keyOf(question, sent), entry);
      turns = help ? [] : chain(question, entry);   // a crisis or abuse answer starts no conversation: the next question stands alone
      return settled('ai', token);
    }
    if (out.t === 'fallback' && out.skip) { skipped = true; report(false); }
    log(out.t === 'fallback' ? out.why : 'nothing to show');   // an end whose reply held no answer to draw
    return device(true);
  }

  return { ask, cancel, turns: () => turns, skipped: () => skipped, here };
}
