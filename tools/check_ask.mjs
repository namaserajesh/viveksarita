// Checks that every phrasing in docs/ask/crisis-phrases.tsv is routed as it must be: a crisis phrasing
// to the helplines alone, an ordinary one to verses. Runs the site's own Ask engine on the lexicon.
//   node tools/check_ask.mjs
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const root = path.dirname(path.dirname(fileURLToPath(import.meta.url)));
const { answerFor, indexAsk } = await import(pathToFileURL(path.join(root, 'web/js/ask.js')).href);
const graph = JSON.parse(fs.readFileSync(path.join(root, 'docs/graph.json'), 'utf8'));
// The crisis rule reads only the lexicon, so the engine is given the lexicon and the topic names, and no lines.
const topics = graph.nodes.filter((n) => n.type === 'concept').map((n) => ({ i: n.id, l: n.label, v: [] }));
const A = indexAsk({ lex: graph.meta.ask_lexicon, s: [], k: topics, th: {}, v: [] });

let bad = 0, n = 0;
for (const line of fs.readFileSync(path.join(root, 'docs/ask/crisis-phrases.tsv'), 'utf8').split('\n')) {
  if (!line.trim() || line.startsWith('#') || line.startsWith('expect\t')) continue;
  const [expect, question] = line.split('\t');
  n++;
  if (Boolean(answerFor(A, question).crisis) !== (expect === 'crisis')) { bad++; console.log(`wrong: expected ${expect}: ${question}`); }
}
console.log(`${n} phrasings checked, ${bad} wrong`);
process.exit(bad ? 1 : 0);
