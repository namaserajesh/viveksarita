// Answers in Hindi or Marathi (Rajesh Namase, 2026-12-02): a question written in Devanagari may be answered in
// it, but a verse typed out is still dropped. No network, no package; needs the built service/library.mjs.
//   node --test "service/test/*.test.mjs"
// Verse text is never typed here: every verse line is taken from the repo's own data (docs/graph.json). The prose
// lines below are everyday Hindi and Marathi, not scripture; other scripts are written as escapes.

import { test } from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { lineChecker, makeScreen, readPack } from '../ask.mjs';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const built = path.join(root, 'service/library.mjs');
const skip = !fs.existsSync(built) && 'build the site first';

const MARATHI_Q = 'मला खूप काळजी वाटते, काय करू?';
const HINDI_Q = 'मुझे बहुत चिंता होती है, क्या करूँ?';
const MARATHI = 'तुमची काळजी समजते, आज एक छोटी गोष्ट करून पहा.';
const HINDI = 'आपकी चिंता समझ में आती है, आज एक छोटा कदम उठाइए।';

async function setup() {
  const library = await import(pathToFileURL(built).href);
  const screen = makeScreen(readPack(library.PACK), library);
  const nodes = JSON.parse(fs.readFileSync(path.join(root, 'docs/graph.json'), 'utf8')).nodes;
  const sa = (id) => nodes.find((n) => n.id === id).sa;
  return { screen, sa };
}
function run(screen, text, question) {
  const c = lineChecker({ screen, known: { lines: new Set(), sayings: new Set() }, names: null, question });
  const results = [...c.push(text + '\n'), ...c.end()];
  return { shown: results.flatMap((r) => r.lines).filter(Boolean), dropped: results.map((r) => r.dropped).filter(Boolean) };
}

test('everyday Hindi and Marathi pass when the question is in Devanagari, and are dropped when it is in English', { skip }, async () => {
  const { screen } = await setup();
  assert.deepEqual(run(screen, MARATHI, MARATHI_Q).shown, [MARATHI]);
  assert.deepEqual(run(screen, HINDI, HINDI_Q).shown, [HINDI]);
  for (const line of [MARATHI, HINDI]) {
    const r = run(screen, line, 'I worry a lot, what should I do?');
    assert.deepEqual(r.shown, []);
    assert.ok(r.dropped.includes('script'), r.dropped.join());
  }
});

// Hindi or Marathi typed in English letters is answered in Devanagari too (Rajesh Namase, 2026-12-03).
const HINDI_ROMAN_Q = 'mujhe bahut chinta hoti hai, kya karun?';
const MARATHI_ROMAN_Q = 'mala khup kalji vatate, kay karu?';

test('everyday Hindi and Marathi pass when the question is Hindi or Marathi typed in English letters', { skip }, async () => {
  const { screen } = await setup();
  assert.deepEqual(run(screen, HINDI, HINDI_ROMAN_Q).shown, [HINDI]);
  assert.deepEqual(run(screen, MARATHI, MARATHI_ROMAN_Q).shown, [MARATHI]);
  // Two questions from the question log that were missed, so their Devanagari answers were dropped, and one in
  // Hindi of the same shape (2026-12-13).
  for (const q of ['mazya navryala job kadhi lagel', 'mazya bhavach pratham lagn kadhi hoil', 'beti ki naukri kab lagegi'])
    assert.deepEqual(run(screen, MARATHI, q).shown, [MARATHI], q);
  // A short question with one little word that is no English word (Codex review of PR #110).
  for (const q of ['karj aahe', 'yashanantar garv vatato', 'gussa bahut'])
    assert.deepEqual(run(screen, MARATHI, q).shown, [MARATHI], q);
  // An English question with one borrowed word is still English: Devanagari prose is dropped.
  for (const q of ['What is karma?', 'Is Kay the main one in my family?', 'I have tension at work', 'what is karma', 'Kay is here', 'Kab and I fight a lot', 'is kadhi curry healthy']) {
    const r = run(screen, HINDI, q);
    assert.deepEqual(r.shown, [], q);
    assert.ok(r.dropped.includes('script'), `${q}: ${r.dropped.join()}`);
  }
});

test('a verse line from the library is dropped for a question typed in English letters too', { skip }, async () => {
  const { screen, sa } = await setup();
  const node = sa('v:Gita 2.47');
  const first = node.split('\n')[0].replace(/[।॥०-९\d]/g, ' ').trim();
  const r = run(screen, `${HINDI} ${first}`, HINDI_ROMAN_Q);
  assert.deepEqual(r.shown, []);
  assert.ok(r.dropped.includes('script'), r.dropped.join());
});

test('a verse line from the library is dropped even for a Devanagari question', { skip }, async () => {
  const { screen, sa } = await setup();
  for (const id of ['v:Gita 2.47', 'v:Gita 6.5', 'v:Vidura 5.33.25', 'v:Dasbodh 11.5.1']) {
    const node = sa(id);
    if (!node) continue;
    const first = node.split('\n')[0].replace(/[।॥०-९\d]/g, ' ').trim();
    const r = run(screen, `${MARATHI} ${first}`, MARATHI_Q);
    assert.deepEqual(r.shown, [], `${id} should be dropped`);
    assert.ok(r.dropped.includes('script'), `${id}: ${r.dropped.join()}`);
  }
});

test('verse marks, other Indic scripts, Vedic accents and verse numbers are dropped', { skip }, async () => {
  const { screen } = await setup();
  const why = (line) => run(screen, line, MARATHI_Q).dropped;
  assert.ok(why(`${MARATHI} ॥`).includes('script'), 'double danda');
  assert.ok(why(`${MARATHI} । १`).includes('script'), 'danda before a number');
  assert.ok(why(`${MARATHI} அம்`).includes('script'), 'Tamil');
  assert.ok(why(`${MARATHI.replace('आज', 'आ॑ज')}`).includes('script'), 'Vedic accent');
  assert.ok(why(`${MARATHI} २.४७`).includes('reference'), 'Devanagari verse number');
  assert.ok(why(`${MARATHI} 2.47`).includes('reference'), 'Roman verse number in a Devanagari line');
});

test('a clock time in Hindi or Marathi passes; a bare verse number does not', { skip }, async () => {
  const { screen } = await setup();
  for (const line of ['आज रात ९:३० बजे सोने की कोशिश करें।', 'आज 4:15 बजे टहलने जाएँ।', 'सकाळी ६:३० वाजता थोडे चालून या.']) {
    const q = /बजे/.test(line) ? HINDI_Q : MARATHI_Q;
    assert.deepEqual(run(screen, line, q).shown, [line], line);
  }
  assert.ok(run(screen, `${MARATHI} २.४७`, MARATHI_Q).dropped.includes('reference'));
});

test('a long quotation in Devanagari is dropped; a short one stays', { skip }, async () => {
  const { screen } = await setup();
  const long = `“${'आज एक छोटी गोष्ट करून पहा आणि उद्या पुन्हा करा'}”`;
  assert.deepEqual(run(screen, long, MARATHI_Q).shown, []);
  const short = 'त्यांनी “थोडा धीर धरा” असे म्हटले.';
  assert.deepEqual(run(screen, short, MARATHI_Q).shown, [short]);
});

test('English questions keep the old rule: any Indic script drops the line', { skip }, async () => {
  const { screen } = await setup();
  assert.ok(run(screen, 'Keep going, one step at a time क.', 'how do I keep going').dropped.includes('script'));
});
