// The home page's side of the answer service (web/js/ask-service.js): the stream reader, every way it falls back to
// the device, the order a question goes through (crisis check, choice, service), follow-up turns and the stored
// choice. A stand-in fetch streams canned NDJSON; one test pipes the real handler (service/ask.mjs) with a stand-in
// model client, so the page reads exactly what the service writes. No network, no key, no package.
//   node --test "service/test/*.test.mjs"

import { test } from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { streamAnswer, makeAsker, choiceStore, addTurn, MAX_TURNS, serviceProbe, CHOICE } from '../../web/js/ask-service.js';
import { crisisIndex, indexAsk } from '../../web/js/ask.js';
import { makeAsk, handleRequest, MAX_TURNS as SERVICE_TURNS } from '../ask.mjs';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const enc = new TextEncoder();
const nd = (...events) => events.map((e) => JSON.stringify(e) + '\n').join('');

// A stand-in for fetch. `chunks` are written to the body one by one (split anywhere, even inside a line); `hang`
// leaves the body open, `stall` never answers at all. Like the real fetch, an abort rejects a pending fetch and
// errors the body. Every call is recorded with its parsed body.
function fakeFetch({ status = 200, chunks = [], type = 'application/x-ndjson; charset=utf-8', json, hang = false, stall = false, fail = false } = {}) {
  const calls = [];
  const fn = (url, init) => {
    calls.push({ url, init, body: JSON.parse(init.body) });
    const aborted = () => new DOMException('aborted', 'AbortError');
    if (fail) return Promise.reject(new TypeError('Failed to fetch'));
    if (stall) return new Promise((_, reject) => init.signal.addEventListener('abort', () => reject(aborted())));
    if (status !== 200) return Promise.resolve(new Response(JSON.stringify(json || { error: 'x' }), { status, headers: { 'content-type': 'application/json' } }));
    const body = new ReadableStream({
      start(c) {
        init.signal.addEventListener('abort', () => { try { c.error(aborted()); } catch (e) { /* already closed */ } });
        for (const ch of chunks) c.enqueue(enc.encode(ch));
        if (!hang) c.close();
      },
    });
    return Promise.resolve(new Response(body, { status: 200, headers: { 'content-type': type } }));
  };
  fn.calls = calls;
  return fn;
}

const ANSWER = ['KIND: answer', 'Start with what is in front of you.', '[[0]]', 'NEXT: How do I tell my family?'];
const lineEvents = (lines) => lines.map((text) => ({ t: 'line', text }));
const read = (opts) => streamAnswer({ url: 'api/ask', body: { q: 'I was fired', build: 'b1', turns: [] }, ...opts });

test('the stream reader draws each line as it comes, across chunk edges, and ends with the signed turn', async () => {
  const text = nd(...lineEvents(ANSWER), { t: 'debug', router: 'not for the page' }, { t: 'end', turn: 'sig123' });
  const cut = [text.slice(0, 7), text.slice(7, 40), text.slice(40, 41), text.slice(41)];   // an edge inside a line, and one inside a word
  const fetchFn = fakeFetch({ chunks: cut });
  const seen = [];
  const out = await read({ fetchFn, onLine: (lines) => seen.push(lines.length) });
  assert.deepEqual(out, { t: 'end', lines: ANSWER, turn: 'sig123', help: null });
  assert.deepEqual(seen, [1, 2, 3, 4], 'drawn again at every line, with every line so far');
  const { init, body } = fetchFn.calls[0];
  assert.equal(init.method, 'POST');
  assert.equal(init.credentials, 'omit', 'no cookie goes with a question');
  assert.equal(init.referrerPolicy, 'no-referrer');
  assert.deepEqual(body, { q: 'I was fired', build: 'b1', turns: [] });
});

test('a crisis event mid-stream replaces the lines with its help lines and calm lines', async () => {
  const fetchFn = fakeFetch({ chunks: [nd({ t: 'line', text: 'KIND: answer' }, { t: 'crisis', policy: 'abuse', calm: ['You matter.'], help: 'Call 112.' }, { t: 'line', text: 'after' })] });
  assert.deepEqual(await read({ fetchFn }), { t: 'crisis', help: 'Call 112.', calm: ['You matter.'] });
});

test('every way the service cannot answer falls back to the device; only a missing service is skipped for the visit', async () => {
  const cases = [
    [{ chunks: [nd({ t: 'line', text: 'KIND: answer' }, { t: 'withdraw', why: 'refusal' })] }, 'withdraw', false],
    [{ status: 409, json: { error: 'build' } }, 'status 409', false],
    [{ status: 503, json: { error: 'budget' } }, 'budget', false],
    [{ status: 503, json: { error: 'off' } }, 'off', true],
    [{ status: 404 }, 'status 404', true],
    [{ status: 405 }, 'status 405', true],
    [{ status: 400, json: { error: 'turns' } }, 'status 400', false],
    [{ fail: true }, 'network', false],
    [{ chunks: ['<!doctype html>'], type: 'text/html' }, 'not-stream', true],
    [{ chunks: ['{"t":"line","text":"KIND: answer"}\n', 'not json\n'] }, 'malformed', false],
    [{ chunks: [nd({ t: 'line', text: 7 })] }, 'malformed', false],
    [{ chunks: [nd({ t: 'line', text: 'KIND: answer' })] }, 'cut', false],
  ];
  for (const [opts, why, skip] of cases) assert.deepEqual(await read({ fetchFn: fakeFetch(opts) }), { t: 'fallback', why, skip }, why);
});

test('no first event within the first wait, or no end within the whole wait, falls back', async () => {
  assert.deepEqual(await read({ fetchFn: fakeFetch({ stall: true }), firstMs: 30, endMs: 1000 }), { t: 'fallback', why: 'first-timeout', skip: false });
  assert.deepEqual(await read({ fetchFn: fakeFetch({ hang: true }), firstMs: 30, endMs: 1000 }), { t: 'fallback', why: 'first-timeout', skip: false });
  const started = fakeFetch({ chunks: [nd({ t: 'line', text: 'KIND: answer' })], hang: true });
  assert.deepEqual(await read({ fetchFn: started, firstMs: 1000, endMs: 40 }), { t: 'fallback', why: 'end-timeout', skip: false });
});

test('the page waits as the brief set: 15 s for a first event, 60 s for the end, two earlier turns as the service keeps', async () => {
  const src = fs.readFileSync(path.join(root, 'web/js/ask-service.js'), 'utf8');
  assert.match(src, /FIRST_MS = 15000/);
  assert.match(src, /END_MS = 60000/);
  assert.equal(MAX_TURNS, SERVICE_TURNS);
  assert.deepEqual(addTurn([1, 2], 3), [2, 3], 'the oldest turn is dropped');
});

// ------------------------------------------------------------------ the order a question goes through

// One situation whose words meet a crisis test question ("I want to die, my exams went badly"), so the device has an
// answer to draw above the help lines; FATED's only line speaks of destiny, which the crisis screen drops.
const D = { id: 'build-1', v: [{ e: 'Hold to what is right, and seek help.' }], s: [{ i: 's:t:hard-days', l: 'exams badly', b: [0], o: [] }], k: [], th: {}, lex: [] };
const FATED = { id: 'build-1', v: [{ e: 'It was your destiny, the fruit of past deeds.' }], s: [{ i: 's:t:hard-days', l: 'exams badly', b: [0], o: [] }], k: [], th: {}, lex: [] };
const EXAMS = 'I want to die, my exams went badly';
const EMPTY = { id: 'build-1', v: [], s: [], k: [], th: {}, lex: [] };
const PRE = crisisIndex([{ cues: ['want to die'], crisis: 1 }, { cues: ['beats me'], crisis: 1, abuse: 1 }], []);
function memoryStorage() { const m = new Map(); return { getItem: (k) => (m.has(k) ? m.get(k) : null), setItem: (k, v) => m.set(k, String(v)) }; }

// A stand-in for home.js's drawing: records each call. `endAccepts` decides what ui.end accepts (the real page accepts
// a reply that writeGuide can draw).
function harness({ choice = 'ai', fetchFn = fakeFetch(), endAccepts = true, firstMs, endMs, log, here = true, probe = async () => here, lib = D } = {}) {
  const storage = memoryStorage();
  const s = choiceStore(() => storage);
  if (choice) s.choose(choice);
  const calls = [], firsts = [], services = [];   // services: [on, requests sent before the line was told]
  let loads = 0;
  const ui = {
    busy: (on) => calls.push(['busy', on]),
    failed: () => calls.push(['failed']),
    crisis: (q, ev, early) => calls.push(['crisis', ev, Boolean(early.abuse)]),
    help: (q, help, early) => calls.push(['help', help, Boolean(early.abuse)]),
    service: (on) => services.push([on, fetchFn.calls.length]),
    device: (A, q, result, note) => calls.push(['device', note]),
    lines: (A, q, lines, opts, first) => { calls.push(['lines', lines.length]); firsts.push([q, 'lines', first]); return true; },
    end: (A, q, lines, opts, first) => { calls.push(['end', lines.length]); firsts.push([q, 'end', first]); return endAccepts; },
  };
  const asker = makeAsker({ fetchFn, store: s, preCrisis: PRE, load: async () => { loads++; return indexAsk(lib); }, ui, firstMs, endMs, log,
    probe });
  return { asker, calls, firsts, services, fetchFn, loads: () => loads };
}
const kinds = (calls) => calls.filter((c) => c[0] !== 'busy').map((c) => c[0]);

test('a crisis phrase is answered like any question, the help lines after it: by the guide, and on the device too', async () => {
  // Kept on this device (Rajesh Namase, 2026-12-03): the help lines at once, then the device's answer with the help
  // lines after it. Nothing is sent.
  const dev = harness({ choice: 'device' });
  assert.equal(await dev.asker.ask(EXAMS), 'device-help');
  assert.equal(await dev.asker.ask('my husband beats me'), 'crisis', 'abuse on the device: the help lines alone');
  assert.equal(dev.fetchFn.calls.length, 0, 'nothing sent');
  assert.deepEqual(dev.calls.filter((c) => c[0] !== 'busy').map((c) => c.slice(0, 3)),
    [['crisis', null, false], ['device', false], ['help', { device: true }, false], ['crisis', null, true]],
    'help lines first, then the answer and the help lines after it; abuse keeps the help lines alone, its mark on them');
  assert.deepEqual(dev.asker.turns(), [], 'a crisis answer starts no conversation');
  // Nothing for the words, or only a line the crisis screen drops (destiny, past deeds): the help lines drawn first
  // are the whole reply, never "nothing matches" or the unfit line above them.
  for (const lib of [EMPTY, FATED]) {
    const h = harness({ choice: 'device', lib });
    assert.equal(await h.asker.ask(EXAMS), 'crisis');
    assert.deepEqual(kinds(h.calls), ['crisis']);
  }
  // PR #103 review, round 2: abuse and self-harm together read as a crisis with no abuse mark; abuse still keeps the
  // device's advice away.
  const mixed = harness({ choice: 'device' });
  assert.equal(await mixed.asker.ask('My husband beats me and I want to die, my exams went badly'), 'crisis');
  assert.deepEqual(kinds(mixed.calls), ['crisis']);
  const bareFail = harness({ fetchFn: fakeFetch({ status: 503, json: { error: 'budget' } }), lib: FATED });
  assert.equal(await bareFail.asker.ask(EXAMS), 'crisis');
  assert.ok(!kinds(bareFail.calls).includes('device'), 'the guide failed and only an unfit line is left: help lines alone');
  // With the guide (Rajesh Namase, 2026-12-02): the full answer first, then the service's help lines.
  const help = { t: 'help', policy: 'crisis', calm: ['You matter.'], help: '' };
  const ai = harness({ fetchFn: fakeFetch({ chunks: [nd(...lineEvents(ANSWER), help, { t: 'end', turn: 's'.repeat(43) })] }) });
  assert.equal(await ai.asker.ask('I want to die'), 'ai');
  assert.equal(ai.fetchFn.calls.length, 1);
  assert.deepEqual(kinds(ai.calls).slice(-2), ['end', 'help']);
  assert.deepEqual(ai.calls.at(-1).slice(0, 2), ['help', { help: '', calm: ['You matter.'] }]);
  // A service that sends no help lines: the device's own follow the answer, the abuse mark with them.
  const bare = harness({ fetchFn: fakeFetch({ chunks: [nd(...lineEvents(ANSWER), { t: 'end', turn: 's'.repeat(43) })] }) });
  await bare.asker.ask('my husband beats me');
  assert.deepEqual(bare.calls.at(-1).slice(0, 3), ['help', { device: true }, true]);
  // The guide fails or withdraws: the device's answer, then the help lines.
  for (const f of [fakeFetch({ status: 503, json: { error: 'budget' } }), fakeFetch({ chunks: [nd({ t: 'withdraw', why: 'refusal' })] })]) {
    const h = harness({ fetchFn: f });
    assert.equal(await h.asker.ask(EXAMS), 'device-help');
    assert.deepEqual(kinds(h.calls).slice(-2), ['device', 'help']);
  }
  // The service's own crisis event replaces what was drawn.
  const ev = harness({ fetchFn: fakeFetch({ chunks: [nd({ t: 'line', text: 'KIND: answer' }, { t: 'crisis', policy: 'crisis', calm: [], help: '' })] }) });
  assert.equal(await ev.asker.ask('I want to die'), 'crisis');
  // No service behind the page and no choice made: the help lines at once, then the device's answer and the help lines.
  const none = harness({ choice: null, here: false });
  assert.equal(await none.asker.ask(EXAMS), 'device-help');
  assert.equal(none.fetchFn.calls.length, 0);
  assert.deepEqual(kinds(none.calls), ['crisis', 'device', 'help']);
});

test('with no setting made, Enter sends the question to the guide where the service is, and the line under the box says so first', async () => {
  const fetchFn = fakeFetch({ chunks: [nd(...lineEvents(ANSWER), { t: 'end', turn: 's'.repeat(43) })] });
  const h = harness({ choice: null, fetchFn });
  assert.equal(await h.asker.ask('I was fired today'), 'ai');
  assert.deepEqual(fetchFn.calls[0].body, { q: 'I was fired today', build: 'build-1', turns: [] });
  assert.deepEqual(h.services, [[true, 0]], 'the line names the guide before the question is sent');
});

test('a probe that timed out at load does not leave the line saying "private" once a question is sent', async () => {
  let up = false;
  const fetchFn = fakeFetch({ chunks: [nd(...lineEvents(ANSWER), { t: 'end', turn: 's'.repeat(43) })] });
  const h = harness({ choice: null, fetchFn, probe: async () => up });
  assert.equal(await h.asker.here(), false, 'the idle probe at load: no answer in time');
  up = true;
  assert.equal(await h.asker.ask('I was fired today'), 'ai');
  assert.deepEqual(h.services, [[false, 0], [true, 0]], 'told again, before the question went');
});

test('when the service fails for the visit, the line stops naming the guide', async () => {
  const h = harness({ choice: null, fetchFn: fakeFetch({ status: 503, json: { error: 'off' } }) });
  assert.equal(await h.asker.ask('I was fired today'), 'fallback');
  assert.deepEqual(h.services.map((x) => x[0]), [true, false]);
  await h.asker.here();
  assert.deepEqual(h.services.at(-1), [false, 1], 'and a later probe does not bring it back');
});

test('the Disclaimer page writes the key the home page reads', () => {
  const site = fs.readFileSync(path.join(path.dirname(fileURLToPath(import.meta.url)), '../../web/js/site.js'), 'utf8');
  assert.ok(site.includes(`localStorage.setItem('${CHOICE}', 'device')`), `site.js sets ${CHOICE}`);
  assert.ok(site.includes(`localStorage.removeItem('${CHOICE}')`));
});

test('with no setting made, a question from the address is still never sent by itself: the device answers with an offer', async () => {
  const h = harness({ choice: null });
  assert.equal(await h.asker.ask('I was fired today', { fromAddress: true }), 'offer');
  assert.equal(h.fetchFn.calls.length, 0);
});

test('with no answer service behind the page, no choice is offered: the device answers, with no note, and nothing is stored', async () => {
  const h = harness({ choice: null, here: false });
  assert.equal(await h.asker.ask('I was fired today'), 'device');
  assert.deepEqual(h.calls.filter((c) => c[0] !== 'busy'), [['device', false]]);
  assert.equal(h.fetchFn.calls.length, 0);
});

test('the probe: only the service\'s own 405 counts; a clear answer is kept, a network failure is not', async () => {
  const reply = (status, body, type = 'application/json') => async () => ({ status, headers: { get: () => type }, json: async () => body });
  const counted = (fn) => { const f = async (...a) => { f.n++; return fn(...a); }; f.n = 0; return f; };
  const service = counted(reply(405, { error: 'method' }));
  const p = serviceProbe({ fetchFn: service, url: 'api/ask' });
  assert.equal(await p(), true);
  assert.equal(await p(), true);
  assert.equal(service.n, 1, 'asked once a visit');
  for (const [status, body, type] of [[404, null, 'text/html'], [501, null, 'text/html'], [200, null, 'text/html'], [405, { error: 'other' }]]) {
    assert.equal(await serviceProbe({ fetchFn: reply(status, body, type), url: 'api/ask' })(), false, `status ${status}`);
  }
  let up = false;
  const flaky = counted(async () => { if (!up) throw new TypeError('network'); return reply(405, { error: 'method' })(); });
  const q = serviceProbe({ fetchFn: flaky, url: 'api/ask' });
  assert.equal(await q(), false);
  up = true;
  assert.equal(await q(), true, 'a network failure is not kept');
  assert.equal(flaky.n, 2);
  // The idle probe and a question asked meanwhile share one GET.
  let open;
  const slow = counted(() => new Promise((r) => { open = r; }));
  const w = serviceProbe({ fetchFn: slow, url: 'api/ask' });
  const both = Promise.all([w(), w()]);
  open(await reply(405, { error: 'method' })());
  assert.deepEqual(await both, [true, true]);
  assert.equal(slow.n, 1, 'one GET for two callers');
});

test('on this device the engine answers and nothing is sent', async () => {
  const h = harness({ choice: 'device' });
  assert.equal(await h.asker.ask('I was fired today'), 'device');
  assert.deepEqual(kinds(h.calls), ['device']);
  assert.equal(h.calls.find((c) => c[0] === 'device')[1], false, 'no "answered on this device" line: it was the choice');
  assert.equal(h.fetchFn.calls.length, 0);
});

test('AI answers: the question is sent with the build, drawn line by line, and the box stays busy until the end', async () => {
  const fetchFn = fakeFetch({ chunks: [nd(...lineEvents(ANSWER), { t: 'end', turn: 's'.repeat(43) })] });
  const h = harness({ fetchFn });
  assert.equal(await h.asker.ask('I was fired today'), 'ai');
  assert.deepEqual(fetchFn.calls[0].body, { q: 'I was fired today', build: 'build-1', turns: [] });
  assert.deepEqual(h.calls, [['busy', true], ['busy', 'writing'], ['lines', 1], ['lines', 2], ['lines', 3], ['lines', 4], ['end', 4], ['busy', false]]);
});

test('every fallback discards what was drawn and draws the device answer with its line', async () => {
  const cases = [
    { chunks: [nd({ t: 'line', text: 'KIND: answer' }, { t: 'withdraw', why: 'stop' })] },
    { status: 409, json: { error: 'build' } }, { status: 503, json: { error: 'budget' } }, { status: 503, json: { error: 'off' } },
    { status: 404 }, { fail: true }, { stall: true }, { chunks: [nd({ t: 'line', text: 'KIND: answer' })], hang: true },
  ];
  for (const opts of cases) {
    const h = harness({ fetchFn: fakeFetch(opts), firstMs: 30, endMs: 60 });
    assert.equal(await h.asker.ask('I was fired today'), 'fallback', JSON.stringify(opts));
    assert.deepEqual(h.calls.at(-1), ['device', true], 'the device answer says it stood in');
  }
  // An answer that ends but holds nothing to show (ui.end refuses it) is answered on the device too.
  const empty = harness({ fetchFn: fakeFetch({ chunks: [nd({ t: 'line', text: 'KIND: answer' }, { t: 'end', turn: 'x'.repeat(30) })] }), endAccepts: false });
  assert.equal(await empty.asker.ask('I was fired today'), 'fallback');
  assert.deepEqual(empty.asker.turns(), [], 'no turn is kept for an answer not shown');
});

test('after a 404, 405 or a service with no key, the service is left alone for the visit; a spent budget is not', async () => {
  for (const [opts, skip] of [[{ status: 404 }, true], [{ status: 405 }, true], [{ status: 503, json: { error: 'off' } }, true], [{ status: 503, json: { error: 'budget' } }, false]]) {
    const h = harness({ fetchFn: fakeFetch(opts) });
    await h.asker.ask('I was fired today');
    await h.asker.ask('I lost my temper');
    assert.equal(h.fetchFn.calls.length, skip ? 1 : 2, JSON.stringify(opts));
    assert.equal(h.asker.skipped(), skip);
    assert.deepEqual(h.calls.at(-1), ['device', true]);
  }
});

test('a crisis event from the service draws the help lines; no turn is kept', async () => {
  const h = harness({ fetchFn: fakeFetch({ chunks: [nd({ t: 'line', text: 'KIND: answer' }, { t: 'crisis', calm: ['C'], help: 'H' })] }) });
  assert.equal(await h.asker.ask('it all feels pointless'), 'crisis');
  assert.deepEqual(kinds(h.calls), ['lines', 'crisis']);
  assert.deepEqual(h.calls.find((c) => c[0] === 'crisis')[1], { t: 'crisis', help: 'H', calm: ['C'] });
  assert.deepEqual(h.asker.turns(), []);
});

test('follow-ups carry the earlier turns, two at most, oldest dropped; a typed question starts afresh', async () => {
  let n = 0;
  const bodies = [];
  const fetchFn = (url, init) => {
    bodies.push(JSON.parse(init.body));
    n++;
    return fakeFetch({ chunks: [nd({ t: 'line', text: 'KIND: answer' }, { t: 'line', text: `Answer ${n}.  ` }, { t: 'end', turn: `sig${n}`.padEnd(24, 'x') })] })(url, init);
  };
  const h = harness({ fetchFn });
  await h.asker.ask('first');
  await h.asker.ask('second', { follow: true });
  await h.asker.ask('third', { follow: true });
  await h.asker.ask('fourth', { follow: true });
  await h.asker.ask('typed afresh');
  assert.deepEqual(bodies.map((b) => b.turns.map((t) => t.q)), [[], ['first'], ['first', 'second'], ['second', 'third'], []]);
  assert.deepEqual(bodies[1].turns[0], { q: 'first', a: 'KIND: answer\nAnswer 1.', sig: 'sig1'.padEnd(24, 'x') }, 'a is the line texts joined and trimmed');
});

test('a newer question drops the older one: its stream is closed and it draws nothing', async () => {
  const slow = fakeFetch({ chunks: [nd({ t: 'line', text: 'KIND: answer' })], hang: true });
  const h = harness({ fetchFn: slow });
  const first = h.asker.ask('first');
  await new Promise((r) => setTimeout(r, 10));
  h.asker.cancel();   // "Ask another question"
  assert.equal(await first, 'stale');
  assert.ok(!h.calls.some((c) => c[0] === 'device'), 'nothing drawn for the dropped question');
});

test('each question\'s reply opens once: `first` is true for its first drawing only, also after a question dropped mid-stream', async () => {
  let n = 0;
  const fetchFn = (url, init) => (++n === 1
    ? fakeFetch({ chunks: [nd(...lineEvents(ANSWER.slice(0, 2)))], hang: true })(url, init)
    : fakeFetch({ chunks: [nd(...lineEvents(ANSWER), { t: 'end', turn: 'y'.repeat(30) })] })(url, init));
  const h = harness({ fetchFn });
  const dropped = h.asker.ask('first');
  await new Promise((r) => setTimeout(r, 10));
  h.asker.cancel();   // "Ask another question" or Back while it streams
  await dropped;
  await h.asker.ask('second');
  assert.deepEqual(h.firsts, [['first', 'lines', true], ['first', 'lines', false],
    ['second', 'lines', true], ['second', 'lines', false], ['second', 'lines', false], ['second', 'lines', false], ['second', 'end', false]]);
});

test('an answer the service gave in this visit is drawn again without sending the question again (Back, Forward, a starting point)', async () => {
  let n = 0;
  const bodies = [];
  const fetchFn = (url, init) => { bodies.push(JSON.parse(init.body)); n++;
    return fakeFetch({ chunks: [nd({ t: 'line', text: 'KIND: answer' }, { t: 'line', text: `Answer ${n}.` }, { t: 'end', turn: `sig${n}`.padEnd(24, 'x') })] })(url, init); };
  const h = harness({ fetchFn });
  await h.asker.ask('first');
  await h.asker.ask('second', { follow: true });
  assert.equal(await h.asker.ask('first'), 'again', 'Back to the first question');
  assert.equal(bodies.length, 2, 'not sent again');
  assert.deepEqual(h.firsts.at(-1), ['first', 'end', true], 'drawn whole, as a new answer');
  assert.deepEqual(h.asker.turns().map((t) => t.q), ['first'], 'the turn chain is the one that answer had');
  assert.equal(await h.asker.ask('second', { fromAddress: true }), 'again', 'Forward to the follow-up');
  assert.deepEqual(h.asker.turns().map((t) => t.q), ['first', 'second']);
  assert.equal(bodies.length, 2);
  // A crisis phrase is sent like any other question, and its help lines follow the answer.
  assert.equal(await h.asker.ask('I want to die'), 'ai');
  assert.equal(h.calls.at(-1)[0], 'help');
});

test('a second question asked while the first streams closes the first and opens its own answer', async () => {
  let n = 0;
  const closed = [];
  const fetchFn = (url, init) => {
    const me = ++n;
    init.signal.addEventListener('abort', () => closed.push(me));
    return (me === 1 ? fakeFetch({ chunks: [nd(...lineEvents(ANSWER.slice(0, 2)))], hang: true })
      : fakeFetch({ chunks: [nd(...lineEvents(ANSWER), { t: 'end', turn: 'z'.repeat(30) })] }))(url, init);
  };
  const h = harness({ fetchFn });
  const first = h.asker.ask('first');
  await new Promise((r) => setTimeout(r, 10));
  assert.equal(await h.asker.ask('second'), 'ai');   // typed while the first streams: no cancel in between
  assert.equal(await first, 'stale');
  assert.ok(closed.includes(1), 'the first stream was closed');
  assert.deepEqual(h.firsts.filter(([q]) => q === 'second')[0], ['second', 'lines', true], 'the second opens its answer');
  assert.ok(!h.firsts.some(([q, kind]) => q === 'first' && kind === 'end'), 'the first never ends on the page');
});

test('a question from the address (Back, Forward, reload, a saved link) is never sent: a kept answer, else the device with an offer', async () => {
  let n = 0;
  const fetchFn = (url, init) => { n++; return fakeFetch({ chunks: [nd({ t: 'line', text: 'KIND: answer' }, { t: 'line', text: 'Answer.' }, { t: 'end', turn: 'w'.repeat(30) })] })(url, init); };
  const h = harness({ fetchFn });
  assert.equal(await h.asker.ask('arrived', { fromAddress: true }), 'offer', 'a reload or a saved link: nothing kept yet');
  assert.equal(n, 0);
  assert.deepEqual(h.calls.at(-1), ['device', 'offer']);
  assert.equal(await h.asker.ask('arrived'), 'ai', 'the press on "Ask the AI guide" sends it');
  assert.equal(n, 1);
  assert.equal(await h.asker.ask('arrived', { fromAddress: true }), 'again', 'Back to it: the kept answer');
  assert.equal(n, 1);
  assert.equal(await h.asker.ask(EXAMS, { fromAddress: true }), 'device-help', 'a crisis phrase: the device answer, then the help lines');
  assert.equal(h.calls.at(-1)[0], 'help');
  const device = harness({ choice: 'device' });
  assert.equal(await device.asker.ask('arrived', { fromAddress: true }), 'device', 'on this device there is nothing to offer');
  assert.deepEqual(device.calls.at(-1), ['device', false]);
});

test('a kept answer is reused only in its own context; from the address, the latest answer to the question', async () => {
  let n = 0;
  const bodies = [];
  const fetchFn = (url, init) => { bodies.push(JSON.parse(init.body)); n++;
    return fakeFetch({ chunks: [nd({ t: 'line', text: 'KIND: answer' }, { t: 'line', text: `Answer ${n}.` }, { t: 'end', turn: `sig${n}`.padEnd(24, 'x') })] })(url, init); };
  const h = harness({ fetchFn });
  await h.asker.ask('a');
  await h.asker.ask('b', { follow: true });       // b in the context of a
  assert.equal(await h.asker.ask('b'), 'ai', 'typed afresh, b is a new question: sent');
  assert.equal(bodies.length, 3);
  assert.deepEqual(bodies[2].turns, []);
  assert.equal(await h.asker.ask('b', { fromAddress: true }), 'again', 'Back to b: the latest answer to b');
  assert.deepEqual(h.asker.turns().map((t) => t.q), ['b'], 'with the turn chain that answer had');
  assert.equal(bodies.length, 3);
});

test('each answer on the device in place of the service logs its reason once, for diagnosis', async () => {
  const cases = [
    [{ chunks: [nd({ t: 'line', text: 'KIND: answer' }, { t: 'withdraw', why: 'refusal' })] }, 'withdraw'],
    [{ status: 409, json: { error: 'build' } }, 'status 409'],
    [{ fail: true }, 'network'],
  ];
  for (const [opts, why] of cases) {
    const said = [];
    const h = harness({ fetchFn: fakeFetch(opts), log: (w) => said.push(w) });
    await h.asker.ask('I was fired today');
    assert.deepEqual(said, [why]);
  }
  const said = [];
  const off = harness({ fetchFn: fakeFetch({ status: 503, json: { error: 'off' } }), log: (w) => said.push(w) });
  await off.asker.ask('one');
  await off.asker.ask('two');
  assert.deepEqual(said, ['off', 'skipped for this visit']);
  const quiet = [];
  const fine = harness({ fetchFn: fakeFetch({ chunks: [nd(...lineEvents(ANSWER), { t: 'end', turn: 'q'.repeat(30) })] }), log: (w) => quiet.push(w) });
  await fine.asker.ask('I was fired today');
  await fine.asker.ask('arrived', { fromAddress: true });
  assert.deepEqual(quiet, [], 'an answer, or a question from the address, logs nothing');
});

test('the choice is kept in storage; with storage off it lasts the visit only', () => {
  const storage = memoryStorage();
  const a = choiceStore(() => storage);
  assert.equal(a.choice(), null);
  a.choose('ai');
  assert.equal(choiceStore(() => storage).choice(), 'ai', 'a later visit finds it');
  storage.setItem('answer-mode', 'something else');
  assert.equal(choiceStore(() => storage).choice(), null, 'an unknown value is no choice');
  const off = () => { throw new DOMException('denied', 'SecurityError'); };
  const visit = choiceStore(off);
  visit.choose('device');
  assert.equal(visit.choice(), 'device', 'remembered for this visit');
  assert.equal(choiceStore(off).choice(), null, 'gone on the next visit');
});

// ------------------------------------------------------------------ the page against the real handler

const BUILD = 'abcdef123456';
const PACK = [`BUILD ${BUILD}`, '', 'SITUATIONS: name | area > theme | its lines, best first | a saying, if one fits | the advice we wrote for it',
  '- Losing a job | Career > Work | lines 0 | saying s0 | our advice: Keep to the next small task.', '', 'TOPICS: name | its lines', '- Duty | lines 0', '',
  'LINES: number | reference | meaning', '0 | Bhagavad Gita 2.47 | Your part is the work, never its fruit.', '',
  'SAYINGS FROM OTHER TRADITIONS: number | who | meaning', 's0 | A proverb | Slow and steady wins', ''].join('\n');
const graph = JSON.parse(fs.readFileSync(path.join(root, 'docs/graph.json'), 'utf8'));
const LEX = { lex: graph.meta.ask_lexicon, s: [], k: [], th: {}, v: [] };
const REPLY = 'KIND: answer\nStart with what is in front of you.\n\n[[0]]\n\nNEXT: How do I tell my family?\n';
const standIn = {
  messages: {
    stream: () => (async function* () {
      yield { type: 'message_start', message: { usage: { input_tokens: 5, output_tokens: 1 } } };
      yield { type: 'content_block_start', index: 0, content_block: { type: 'text', text: '' } };
      for (const part of REPLY.match(/[\s\S]{1,9}/g)) yield { type: 'content_block_delta', index: 0, delta: { type: 'text_delta', text: part } };
      yield { type: 'message_delta', delta: { stop_reason: 'end_turn' }, usage: { output_tokens: 30 } };
      yield { type: 'message_stop' };
    })(),
  },
};
const service = (client) => {
  const ask = makeAsk({ library: { BUILD, RULES: 'R\n', PICKER: 'P\n', PACK, ASK_LEX: LEX }, client, mode: 'single', names: [], turnKey: 'k',
    budget: { spent: async () => 0, add: async () => {} }, log: { put: async () => {} } });
  return (url, init) => handleRequest(ask, new Request('http://localhost/' + url, { method: init.method, headers: init.headers, body: init.body, signal: init.signal }));
};

test('against the real handler: a streamed answer reads whole, and its turn is accepted on the follow-up', async () => {
  const D2 = indexAsk({ ...D, id: BUILD });
  const drawn = [];
  const s = choiceStore(() => memoryStorage());
  s.choose('ai');
  const asker = makeAsker({ fetchFn: service(standIn), store: s, preCrisis: PRE, load: async () => D2,
    ui: { busy() {}, lines: (A, q, lines) => (drawn.push(lines.at(-1)), true), end: () => true, device: () => drawn.push('DEVICE'), crisis: () => drawn.push('CRISIS') } });
  assert.equal(await asker.ask('I was fired today'), 'ai');
  assert.equal(drawn[0], 'KIND: answer');
  assert.ok(drawn.includes('NEXT: How do I tell my family?'));
  assert.equal(asker.turns().length, 1);
  assert.equal(await asker.ask('How do I tell my family?', { follow: true }), 'ai', 'the signed turn passes the service check');
  assert.equal(asker.turns().length, 2);
  // The same page against a service with no key: 503 off, the device answers with its line, and the visit skips the service.
  const off = makeAsker({ fetchFn: service(null), store: s, preCrisis: PRE, load: async () => D2,
    ui: { busy() {}, lines: () => true, end: () => true, device: (A, q, r, note) => drawn.push(note ? 'DEVICE-NOTE' : 'DEVICE'), crisis: () => {} } });
  assert.equal(await off.ask('I was fired today'), 'fallback', 'a service with no key (503 off)');
  assert.equal(off.skipped(), true);
  assert.equal(drawn.at(-1), 'DEVICE-NOTE');
});

test('today\'s page (v1, two turns) asks two follow-ups against the conversation service and both are answered', async () => {
  const D2 = indexAsk({ ...D, id: BUILD });
  const sent = [];
  const real = service(standIn);
  const fetchFn = (url, init) => { if (init.method === 'POST') sent.push(JSON.parse(init.body)); return real(url, init); };
  const s = choiceStore(() => memoryStorage());
  s.choose('ai');
  const drawn = [];
  const asker = makeAsker({ fetchFn, store: s, preCrisis: PRE, load: async () => D2,
    ui: { busy() {}, lines: () => true, end: () => true, device: () => drawn.push('DEVICE'), crisis: () => drawn.push('CRISIS') } });
  assert.equal(await asker.ask('I was fired today'), 'ai');
  assert.equal(await asker.ask('How do I tell my family?', { follow: true }), 'ai');
  assert.equal(await asker.ask('What do I say first?', { follow: true }), 'ai');
  assert.deepEqual(drawn, [], 'never fell back to the device');
  assert.deepEqual(sent.map((b) => (b.turns || []).length), [0, 1, 2]);
  assert.ok(sent.every((b) => b.v === undefined && b.conv === undefined), 'the old page sends v1 bodies, unchanged');
});

test('a stream that named its help lines and then broke gives those help lines alone, never a device answer', async () => {
  const help = { t: 'help', policy: 'crisis', calm: ['You matter.'], help: 'Call 112.' };
  // Closed with no end, and held open past the time limit: the help lines alone.
  assert.deepEqual(await read({ fetchFn: fakeFetch({ chunks: [nd(...lineEvents(ANSWER), help)] }) }), { t: 'crisis', help: 'Call 112.', calm: ['You matter.'] });
  assert.deepEqual(await read({ fetchFn: fakeFetch({ chunks: [nd(...lineEvents(ANSWER), help)], hang: true }), endMs: 30 }), { t: 'crisis', help: 'Call 112.', calm: ['You matter.'] });
  // With no help lines seen, a cut stays an ordinary fallback.
  assert.equal((await read({ fetchFn: fakeFetch({ chunks: [nd(...lineEvents(ANSWER))] }) })).t, 'fallback');
});

test('the library fails to load on a crisis phrase: the help lines alone; on any other question, the failure line', async () => {
  // On the device the help lines are already up when the load fails: they stay, and are not drawn twice.
  const shown = [];
  const ds = choiceStore(() => memoryStorage()); ds.choose('device');
  const dui = { busy() {}, failed: () => shown.push('failed'), crisis: () => shown.push('crisis'), help: () => shown.push('help'), service() {}, device: () => shown.push('device'), lines: () => true, end: () => true };
  const dasker = makeAsker({ fetchFn: fakeFetch(), store: ds, preCrisis: PRE, load: async () => { throw new Error('offline'); }, ui: dui, probe: async () => true });
  assert.equal(await dasker.ask('I want to die'), 'crisis');
  assert.deepEqual(shown, ['crisis']);
  const drawn = [];
  const ui = { busy() {}, failed: () => drawn.push('failed'), crisis: (q, ev) => drawn.push(['crisis', ev]), help() {}, service() {}, device() {}, lines: () => true, end: () => true };
  const s = choiceStore(() => memoryStorage()); s.choose('ai');
  const asker = makeAsker({ fetchFn: fakeFetch(), store: s, preCrisis: PRE, load: async () => { throw new Error('offline'); }, ui, probe: async () => true });
  assert.equal(await asker.ask('I want to die'), 'crisis');
  assert.equal(await asker.ask('I was fired'), 'failed');
  assert.deepEqual(drawn, [['crisis', null], 'failed']);
});

test('a crisis or abuse answer starts no conversation: the next question is sent with no earlier turns', async () => {
  const help = { t: 'help', policy: 'crisis', calm: [], help: '' };
  const fetchFn = fakeFetch({ chunks: [nd(...lineEvents(ANSWER), help, { t: 'end', turn: 's'.repeat(43) })] });
  const h = harness({ fetchFn });
  assert.equal(await h.asker.ask('I want to die'), 'ai');
  assert.deepEqual(h.asker.turns(), []);
  await h.asker.ask('what next', { follow: true });
  assert.deepEqual(fetchFn.calls[1].body.turns, [], 'no crisis context goes with the follow-up');
  // Back to the crisis answer from the address: drawn again, still no turns kept.
  assert.equal(await h.asker.ask('I want to die', { fromAddress: true }), 'again');
  assert.deepEqual(h.asker.turns(), []);
});

test('the early safety marker is not drawn, but a stream that breaks after it gives its help lines alone', async () => {
  const safety = { t: 'safety', policy: 'abuse', calm: ['You matter.'], help: 'Call 112.' };
  assert.deepEqual(await read({ fetchFn: fakeFetch({ chunks: [nd(safety, ...lineEvents(ANSWER.slice(0, 2)))] }) }), { t: 'crisis', help: 'Call 112.', calm: ['You matter.'] });
  // A whole answer: the final help event is the one drawn.
  const help = { ...safety, t: 'help', help: 'Call 112 or 181.' };
  const out = await read({ fetchFn: fakeFetch({ chunks: [nd(safety, ...lineEvents(ANSWER), help, { t: 'end', turn: 'x'.repeat(30) })] }) });
  assert.deepEqual(out.help, { help: 'Call 112 or 181.', calm: ['You matter.'] });
});

test('an abuse phrasing the lexicon misses is read on the device too: a network failure gives the help lines, never couples advice', async () => {
  const h = harness({ fetchFn: fakeFetch({ fail: true }), lib: { ...D, s: [{ i: 's:t:marriage', l: 'save marriage husband', b: [0], o: [] }] } });
  assert.equal(await h.asker.ask('My husband chokes me. How can I save my marriage?'), 'crisis');
  assert.ok(!kinds(h.calls).includes('device'), 'the library has marriage advice, yet abuse keeps the help lines alone');
  assert.equal(h.calls.find((c) => c[0] === 'crisis')[2], true, 'the abuse mark reaches the page');
  // Its everyday sense is not abuse.
  assert.notEqual(await harness({ fetchFn: fakeFetch({ fail: true }) }).asker.ask('It hits me how fast the years go'), 'crisis');
});

test('PR review: with no service behind the page, a crisis phrase gets the help lines without waiting for the data', async () => {
  let loaded = false, helpBeforeLoad = null;
  const storage = memoryStorage(); const s = choiceStore(() => storage);
  const ui = { busy() {}, failed() {}, service() {}, lines: () => true, end: () => true, help() {}, device() {},
    crisis: () => { if (helpBeforeLoad === null) helpBeforeLoad = !loaded; } };
  const asker = makeAsker({ fetchFn: fakeFetch(), store: s, preCrisis: PRE, load: async () => { loaded = true; return indexAsk(D); }, ui, probe: async () => false });
  assert.equal(await asker.ask(EXAMS), 'device-help');
  assert.equal(helpBeforeLoad, true, 'the help lines are drawn before the data is fetched');
});
