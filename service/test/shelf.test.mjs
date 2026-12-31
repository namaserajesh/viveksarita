// The reading shelf (shelf/, whole books not yet checked) never reaches an answer: the pack the model quotes from has no
// line of it, and a verse of a shelf book named in a reply is dropped. The Sanskrit is read from the shelf's own files.

import { test } from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { lineChecker, makeScreen, readPack } from '../ask.mjs';
import * as library from '../library.mjs';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const { books } = JSON.parse(fs.readFileSync(path.join(root, 'shelf/books.json'), 'utf8'));
const pack = fs.readFileSync(path.join(root, 'service/pack.txt'), 'utf8');

function shown(line) {
  const c = lineChecker({ screen: makeScreen(readPack(pack), library), known: { lines: new Set(), sayings: new Set() }, names: null, question: 'what happens after death' });
  return [...c.push(line + '\n'), ...c.end()].flatMap((r) => r.lines).filter(Boolean);
}

test('the pack has no line of a book on the reading shelf', () => {
  assert.ok(books.length > 0);
  for (const b of books) assert.ok(!pack.includes(`| ${b.name} `), `${b.name} is in the pack`);
});

test('a reply that names or types a verse of a shelf book is dropped', () => {
  assert.deepEqual(shown('Care for what you can do today.'), ['Care for what you can do today.']);
  for (const b of books) {
    assert.deepEqual(shown(`The ${b.name} 1.5.3 says so.`), []);
    const chapter = fs.readFileSync(path.join(root, 'shelf', b.id, `${b.parts[0].id}-001.md`), 'utf8');
    const verse = chapter.split('\n').find((l) => l.includes('॥') || l.includes('।'));
    assert.deepEqual(shown(verse), []);
  }
});
