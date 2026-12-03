// The order search shows verses in (web/js/search-rank.js): whole words first, and within that a line offered
// as guidance before a line that only holds the words. Then the built search data: guide lines are marked, hard verses never.
//   node --test "service/test/*.test.mjs"

import { test } from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { orderVerses, termHit } from '../../web/js/search-rank.js';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const ids = (list) => list.map((v) => v.id);

test('a guide line comes before a raw hit that matches as well', () => {
  const verses = [
    { id: 'raw', en: 'anger burns the one who holds it' },
    { id: 'guide', en: 'let anger pass before you speak', g: 1 },
  ];
  assert.deepEqual(ids(orderVerses(verses, ['anger'])), ['guide', 'raw']);
});

test('a whole-word match still beats a guide line that only holds the word inside another', () => {
  const verses = [
    { id: 'inside', en: 'the angered mind sees nothing', g: 1 },
    { id: 'whole', en: 'anger is a fire' },
  ];
  assert.deepEqual(ids(orderVerses(verses, ['anger'])), ['whole', 'inside']);
});

test('the full order: whole guide, whole raw, inside guide, inside raw, then the rest; reading order kept within each', () => {
  const verses = [
    { id: 'rest', en: 'nothing here' },
    { id: 'inside-raw', en: 'fearless' },
    { id: 'whole-raw-1', en: 'fear is a guest' },
    { id: 'inside-guide', en: 'fearful hearts', g: 1 },
    { id: 'whole-guide', en: 'face fear', g: 1 },
    { id: 'whole-raw-2', en: 'fear passes' },
  ];
  assert.deepEqual(ids(orderVerses(verses, ['fear'])),
    ['whole-guide', 'whole-raw-1', 'whole-raw-2', 'inside-guide', 'inside-raw', 'rest']);
});

test('the input list is left as it was', () => {
  const verses = [{ id: 'a', en: 'x' }, { id: 'b', en: 'fear', g: 1 }];
  orderVerses(verses, ['fear']);
  assert.deepEqual(ids(verses), ['a', 'b']);
});

test('the built search data marks guide lines and never a hard verse', { skip: !fs.existsSync(path.join(root, '_site/assets/data/search.json')) && 'no build' }, () => {
  const data = JSON.parse(fs.readFileSync(path.join(root, '_site/assets/data/search.json'), 'utf8'));
  const guide = data.v.filter((v) => v.g === 1);
  assert.ok(guide.length > 100, `only ${guide.length} guide lines marked`);
  assert.ok(guide.length < data.v.length, 'every verse marked as a guide line');
  assert.equal(data.v.filter((v) => v.g === 1 && v.c === 1).length, 0, 'a hard verse is marked as a guide line');
});

test('an idea is found by its term, whole or by a prefix, never inside another word', () => {
  const data = path.join(root, '_site/assets/data/search.json');
  if (!fs.existsSync(data)) return;
  const d = JSON.parse(fs.readFileSync(data, 'utf8'));
  const found = (w) => d.k.filter((x) => termHit({ term: x.r }, w)).map((x) => x.l);
  assert.ok(found('dharma').includes('Right conduct'));
  assert.ok(found('karma').includes('Action without clinging to results'));
  assert.ok(found('moksha').includes('Liberation'));
  assert.ok(found('krodh').includes('Anger'), 'a prefix of four letters or more');
  for (const w of ['harm', 'him', 'man', 'day', 'hair', 'art', 'mad', 'hit', 'rod'])
    assert.deepEqual(found(w), [], `"${w}" reaches a topic only through a term`);
});
