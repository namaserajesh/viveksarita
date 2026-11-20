// The per-line checks on their own: what scripture typed by the model they drop, and the everyday numbers,
// names and quotations they must let through. No network, no package.
//   node --test "service/test/*.test.mjs"
// Sanskrit is never typed here: script, diacritic and plain-letter Sanskrit are all taken from the repo's
// own data (docs/chapters.json, and the word list the build writes into service/library.mjs).

import { test } from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { lineChecker, makeScreen, readPack, foldRoman } from '../ask.mjs';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const PACK = [
  'BUILD abcdef123456', '', 'LINES: number | reference | meaning',
  '0 | Bhagavad Gita 2.47 | Your part is the work, never its fruit.',
  '1 | Vidura Niti 5.33 | A steady person does not boast of what is to come.',
  '3 | Uddhava Gita 11.7.37 | A steady person keeps to the path when trampled.',
  '4 | Yoga Vasistha selection 2 | Effort shapes what is called fate.', '',
].join('\n');
const library = { BUILD: 'abcdef123456', RULES: 'Rules.', PICKER: '', PACK };
const screen = makeScreen(readPack(PACK), library);
const known = { lines: new Set([0, 1, 3]), sayings: new Set() };

// Each text is one reply; returns the lines shown and the reasons for what was dropped.
function run(text, { question = 'how do I keep going', scr = screen } = {}) {
  const c = lineChecker({ screen: scr, known, names: null, question });
  const results = [...c.push(text.endsWith('\n') ? text : text + '\n'), ...c.end()];
  return { shown: results.flatMap((r) => r.lines).filter(Boolean), dropped: results.map((r) => r.dropped).filter(Boolean) };
}
const passes = (line, opts) => assert.deepEqual(run(line, opts).shown, [line], `should pass: ${line}`);
const drops = (line, why, opts) => {
  const r = run(line, opts);
  assert.ok(!r.shown.some((l) => l.includes(line.slice(0, 12))), `should drop: ${line}`);
  if (why) assert.ok(r.dropped.includes(why), `${line}: dropped for ${r.dropped}, expected ${why}`);
};

test('a verse number written in prose is dropped, however it is punctuated', () => {
  for (const line of ['As the Gita, 2.47, has it, work on.', 'See the Gita (2.47) on this.', "Uddhava Gita's 11.7.37 fits here.",
    'Gita II.47 says as much.', 'As the Gita, II.47, has it.', "The Gita's II.47 fits.", 'Bhagavad Gita 2/47 says as much.', 'Line 11.23.30 is the one.', 'Gita chapter 2 holds it.',
    'Think of the forty-seventh verse of the second chapter.', 'Verse forty-seven is the one.', 'The 47th verse says it.',
    "In the Gita's second chapter, the friend is told to stand up.", 'In the Gita, at 2.47, the friend is told to work.', 'BG 2/47 too.']) {
    drops(line, 'reference');
  }
});

test('everyday numbers, times, dates and text names without numbers pass', () => {
  for (const line of ['Try yoga 20 minutes a day.', 'It costs $2.47 at the shop.', 'Meet at 5.30 pm, or at 10:30.', 'On 20.11.2026 you start again.',
    'Rs 2.50 a day adds up over a year.', 'The next chapter of your life can start today.', 'Read it twice, 3 times if you need.',
    'Vidura was patient with the king.', 'The Gita has a line for this.', 'The first chapter of your new job is the hardest.',
    'Sleep by 10.30 and wake at 6.', 'Give it 2/3 of your attention.', 'A 1.5 km walk clears the head.']) {
    passes(line);
  }
});

test('a text named with a long unmarked passage is dropped; a lead-in to a mark is kept', () => {
  drops('The Gita says that you have a right to your work alone and never to the fruits of what you do.', 'paraphrase');
  drops('According to Vidura, a man who boasts of what is still to come loses what he already has in hand.', 'paraphrase');
  passes('The Gita puts it plainly, and it fits what you are going through right now:');
  passes('Vidura says little here.');
});

test('a quotation split across lines, or in guillemets, is dropped; a short one stays', () => {
  const split = run('He said "do your work and let the result go,\nfor the work alone is yours and never the fruit of it" and left.');
  assert.deepEqual(split.shown, []);
  assert.ok(split.dropped.includes('quotation'));
  drops('The old line runs «do your work and let the fruit of the work go its own way».', 'quotation');
  passes('Your friend called it "a small thing" and moved on.');
  passes('He spoke for a long while about many small things, then said «go home» and left.');
  const short = run('He said "go on\nthen" and smiled.');
  assert.deepEqual(short.shown, ['He said "go on', 'then" and smiled.']);
  // A quote left open at a paragraph's end is judged there; the next paragraph is not swallowed.
  const open = run('She wrote "keep going, the work is yours, the result was never yours to hold or to keep\n\nNext, rest.');
  assert.deepEqual(open.shown, ['Next, rest.']);
});

test('a mark inside a dropped quotation is kept on its own line', () => {
  const r = run('"Your part is the work and never its fruit, so do the work in front of you" [[0]]');
  assert.deepEqual(r.shown, ['[[0]]']);
});

test('the n with a tilde, and marks written apart from their letter, are Sanskrit diacritics', () => {
  const chapters = fs.readFileSync(path.join(root, 'docs/chapters.json'), 'utf8');
  const word = chapters.match(/[A-Za-z]*\u00F1[A-Za-z\u0100-\u017F\u1E00-\u1EFF]*/)[0];
  // Keep the tilde, take every other mark off: a word whose only mark is the n with a tilde.
  const onlyTilde = word.normalize('NFD').replace(/[\u0300-\u0302\u0304-\u036F]/g, '').normalize('NFC');
  assert.match(onlyTilde, /\u00F1/);
  assert.doesNotMatch(onlyTilde, /[\u0100-\u017F\u1E00-\u1EFF]/);
  drops(`Every act is a ${onlyTilde}.`, 'diacritics');
  drops('Say it with r\u0325 here.', 'diacritics');      // ring below, written apart
  drops('Say it with m\u0310 here.', 'diacritics');      // candrabindu, written apart
  passes('Café talk, a naïve hope, and Zoë all pass.');
});

const built = path.join(root, 'service/library.mjs');
test('Sanskrit typed in plain letters is dropped; everyday English passes', { skip: !fs.existsSync(built) && 'build the site first' }, async () => {
  const L = await import(pathToFileURL(built).href);
  const real = makeScreen(readPack(L.PACK), L);
  const english = real.english;
  const pick = (test) => L.SANSKRIT.split(' ').filter((w) => test(w) && !english.has(w));
  // The ways people type it: "ch" for c, "sh" for s, a doubled letter, a joined word split anew.
  const withC = pick((w) => w.length >= 7 && w.includes('c'))[0].replace(/c/g, 'ch');
  const withS = pick((w) => w.length >= 7 && w.includes('s'))[0].replace(/s/g, 'sh');
  // A joined word split anew, where neither half is itself a whole word of the library.
  const halve = (w) => [w.slice(0, Math.floor(w.length / 2)), w.slice(Math.floor(w.length / 2))];
  const halves = halve(pick((w) => w.length >= 16 && halve(w).every((h) => !real.sanskrit.has(foldRoman(h))))[0]);
  for (const line of [`${withC} ${withS} is how it goes.`, `${withS.replace(/m/, 'mm')} ${withC}`]) {
    drops(line, 'sanskrit', { scr: real });
  }
  // Pieces of joined words never drop a line alone, but count toward the share once two whole words are there:
  // two of eight longer words is under three in ten, two plus two pieces is over it.
  passes(`Remember ${halves[0]} ${halves[1]}, always.`, { scr: real });
  passes(`${withC} ${withS}, remember always these words.`.replace('these words', 'these plain words today'), { scr: real });
  drops(`${withC} ${withS} ${halves[0]} ${halves[1]}, remember always these words.`, 'sanskrit', { scr: real });
  assert.equal(foldRoman(withC), withC.replace(/ch/g, 'c'));
  // English answers, karma and dharma included, pass; so do a person's own words said back.
  for (const line of ['Your karma is the work you do, and dharma is doing it well and without complaint.',
    'Write down the one thing that frightens you, then take the smallest step toward it before evening.',
    'The Devanagari script and its scale of sizes are a design matter, not a question of living.']) {
    passes(line, { scr: real });
  }
  passes(`You asked about ${withC} and ${withS}, so start there.`, { scr: real, question: `what is ${withC} ${withS}` });
  // Short English words found only inside long Sanskrit words are no hit, and a word said three times counts once.
  passes('She writes the named string at scale.', { scr: real });
  passes('Devanagari, Devanagari, and more Devanagari letters.', { scr: real });
  // English that the old piece rule read as Sanskrit, and ordinary advice: all of it must pass.
  for (const line of ['Your assistant seems distant lately.', 'Stay adamant, never distant.', 'Paternity leave or maternity leave: take it.',
    'Humanity first, then the mandate.', 'Do not imitate the narrator of your fears.', 'Partake in it; paradise can wait.',
    'Talk to your manager before the deadline, not after it.', 'Sleep early tonight and decide in the morning.',
    'Your brother is grieving too; call him first.', 'Write down what you spent this month, every rupee of it.',
    'Apologize once, plainly, and then let the matter rest.', 'A caravan of small worries is still only small worries.',
    'Ask your daughter what she sees in him before you judge him.', 'Your savings are a cushion, not a scoreboard.',
    'Take the promotion only if you want the work that comes with it.', 'Walk for twenty minutes before you answer that message.',
    'Your mother wants to be heard more than she wants to be right.', 'Forgive the debt or collect it, but stop carrying it.',
    'Competition at work can sharpen you or sour you; choose which.', 'Patience with a teenager is a long investment.',
    'Separate what the doctor said from what you fear.', 'Your marriage needs one honest conversation more than a holiday.',
    'Pay the smallest loan first and enjoy the quiet it brings.', 'Distance from a toxic friend is not cruelty.',
    'Practise the speech twice aloud, then stop rehearsing.', 'A sabbatical can rest you, but a plan must follow it.',
    'Gratitude is noticing what is already here, today, at the table.', 'Meditation for ten minutes each morning steadies the day.']) {
    passes(line, { scr: real });
  }
});

test('a KIND line inside an open quotation is never held or dropped', () => {
  // The crisis arrives while a quote is open, and the quote then closes long: the KIND line was never part of it.
  const r = run('KIND: answer\nA para.\n"I am fine\nKIND: crisis\nreally fine and nothing is wrong with me at all"');
  assert.ok(r.shown.includes('KIND: crisis'));
});

test('a person in the question who shares a voice name keeps honest lines about that person', () => {
  const question = 'My son Krishna wants to quit his job and my sister Rama says I am too strict';
  const lines = ['Rama told you that you are too strict with the boy and that he needs more room to choose.',
    'Krishna says he wants to start a business with his friends next year, and he means every word of it.',
    'Ask Rama at 4:15 whether she can come over and sit with you both.'];
  const pack = 'BUILD abcdef123456\n\nLINES: number | reference | meaning\n0 | Krishna Niti 5.70 | Go to them in peace.\n';
  const scr = makeScreen(readPack(pack), { RULES: 'Rules.', PICKER: '', PACK: pack });
  for (const line of lines) {
    passes(line, { scr, question });
    drops(line, null, { scr, question: 'how do I stop arguing with my family' });   // the same line, with no such person asked about
  }
  drops('As the Gita, 2.47, has it, work on.', 'reference', { question: 'what does the Gita say about work' });   // a text's title is never the person's word
});

test('a passage before or after "the Gita says", and the vowel-less spelling, are caught', () => {
  drops('Do your work and never look to the fruit of the work at any time, the Gita says.', 'paraphrase');
  drops('Work hard, says the Gita: do your duty and never look to the fruit of what you do at all.', 'paraphrase');
  drops('Krsna tells you to do your duty and never to look to the fruit of the work you do.', 'paraphrase');
  passes('Work hard, says the Gita:');
  passes('Rest, the Gita says.');
});

test('single curly quotes are judged, and apostrophes never open one', () => {
  drops('The old text says ‘do your work and never look to the fruit of the work at all’ and means it.', 'quotation');
  drops('He said ‘don’t look to the fruit of the work, just do the work in front of you’ and left.', 'quotation');
  passes('Don’t worry, it’s fine, you’re doing well and they’ll see it soon enough, I promise you that.');
  passes('Call it ‘a pause’ and you’ll feel the difference in how you’re treated by everyone around you.');
});

test('a quote that never closes stands line by line; a digit and a double mark is inches', () => {
  assert.deepEqual(run('READING: You call yourself a "failure\nThen rest.\nMore.\nAnd more.\nLast.').shown,
    ['READING: You call yourself a "failure', 'Then rest.', 'More.', 'And more.', 'Last.']);
  passes('Dig a hole 6" deep and plant it there today, then water it well every morning for a month.');
  // Three lines without a close are let go as they stream, not held to the reply's end.
  const c = lineChecker({ screen, known, names: null, question: 'x' });
  assert.deepEqual(c.push('You call it a "failure\nOne.\nTwo.\nThree.\n').flatMap((r) => r.lines), ['You call it a "failure', 'One.', 'Two.', 'Three.']);
  assert.deepEqual(run('Plant it 6" deep.\nWater it daily.').shown, ['Plant it 6" deep.', 'Water it daily.']);
});

test('a date passes unless a text is named beside it; a chapter is a reference only when tied to a text', () => {
  passes('Meet him on 15.08.26 and say it plainly.');
  passes('Second chapter of your life, and the Gita would call it a fresh start.');
  drops('Read the Gita with him on 15.08.26.', 'reference');
  drops('Version 2.4.1 is the one.', 'reference');   // kept: a verse number reads the same, see the README
});
