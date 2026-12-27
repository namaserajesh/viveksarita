// The Pages Function must take every method. The page asks with a GET whether the guide is present, and only the
// handler's own 405 {error: 'method'} reply counts (web/js/ask-service.js serviceProbe); a Function that exported
// only onRequestPost would leave that GET to Pages' 404 and the page would never use the guide. Read as source,
// because importing the Function pulls in the API package, which CI does not install.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';

const source = readFileSync(new URL('../../functions/api/ask.js', import.meta.url), 'utf8');

test('the Pages Function answers every method through the one handler', () => {
  assert.match(source, /export async function onRequest\(/);
  assert.doesNotMatch(source, /export (?:async )?function onRequest(?:Get|Post|Put|Delete|Head|Options|Patch)\(/);
  assert.match(source, /handleRequest\(ask, request\)/);
});
