// The answer service on this machine: the built site and /api/ask on one address, so the page calls the
// service exactly as it will on the real site. Node's own http, nothing else but the SDK.
//   python3 -I -B tools/build_site.py && (cd service && npm install) && node service/dev.mjs
//
// The key is read from ~/.config/wisdom-library/anthropic.key when the server starts, and never printed.
// Without the file the service is off and every question is answered on the device. Names no line may
// carry are read from ~/.config/wisdom-library/voice-names.txt (one a line), kept out of the repo.
// Spend and the question log live in memory here and end with the process; the Console spend limit is the
// hard stop on the key.

import fs from 'node:fs';
import http from 'node:http';
import os from 'node:os';
import path from 'node:path';
import { randomBytes } from 'node:crypto';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { MAX_BODY, makeAsk, handleRequest } from './ask.mjs';
import { handleReport } from './report.mjs';

const here = path.dirname(fileURLToPath(import.meta.url));
const site = path.join(here, '..', '_site');
const config = path.join(os.homedir(), '.config', 'wisdom-library');
const PORT = Number(process.env.PORT || 8771);

const libraryFile = path.join(here, 'library.mjs');
if (!fs.existsSync(libraryFile)) {
  console.error('service/library.mjs is missing: run python3 -I -B tools/build_site.py first');
  process.exit(1);
}
const library = await import(pathToFileURL(libraryFile).href);

const keyFile = path.join(config, 'anthropic.key');
let client = null;
if (fs.existsSync(keyFile)) {
  const { makeClient } = await import('./client.mjs');
  client = makeClient(fs.readFileSync(keyFile, 'utf8').trim());
}
const namesFile = path.join(config, 'voice-names.txt');
const names = fs.existsSync(namesFile)
  ? fs.readFileSync(namesFile, 'utf8').split('\n').map((l) => l.trim()).filter((l) => l && !l.startsWith('#')) : [];

let spent = 0;
const log = [];
const ask = makeAsk({
  library, client, names, mode: process.env.ASK_MODE || 'router',
  turnKey: randomBytes(32).toString('hex'),   // a fresh key each start: earlier turns do not outlive the process
  budget: { spent: async () => spent, add: async (usd) => { spent += usd; } },
  log: { put: async (entry) => { log.push(entry); } },
});

const TYPES = { '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.js': 'text/javascript', '.json': 'application/json',
  '.svg': 'image/svg+xml', '.xml': 'application/xml', '.txt': 'text/plain; charset=utf-8', '.woff2': 'font/woff2' };

function serveFile(req, res) {
  const url = new URL(req.url, 'http://localhost');
  let file = path.normalize(path.join(site, decodeURIComponent(url.pathname)));
  if (!file.startsWith(site + path.sep) && file !== site) { res.writeHead(403).end(); return; }
  if (fs.existsSync(file) && fs.statSync(file).isDirectory()) file = path.join(file, 'index.html');
  const found = fs.existsSync(file);
  const body = fs.readFileSync(found ? file : path.join(site, '404.html'));
  res.writeHead(found ? 200 : 404, { 'content-type': TYPES[path.extname(file)] || 'application/octet-stream' }).end(body);
}

// Reports (service/report.mjs) are kept in memory here and printed, so a report sent from a page can be seen.
const reports = new Map();
const reportStore = { get: async (k) => reports.get(k) ?? null, put: async (k, v) => { reports.set(k, v); if (k.startsWith('report:')) console.log('report', v); } };

http.createServer(async (req, res) => {
  if (req.url.startsWith('/api/report')) {
    const chunks = [];
    for await (const chunk of req) chunks.push(chunk);
    const request = new Request(`http://${req.headers.host}${req.url}`, {
      method: req.method, headers: { origin: req.headers.origin || '', 'content-type': req.headers['content-type'] || '' },
      body: req.method === 'POST' ? Buffer.concat(chunks) : undefined,
    });
    const response = await handleReport(request, reportStore);
    res.writeHead(response.status, Object.fromEntries(response.headers)).end(await response.text());
    return;
  }
  if (!req.url.startsWith('/api/ask')) { serveFile(req, res); return; }
  const chunks = [];
  let size = 0;
  for await (const chunk of req) {
    size += chunk.length;
    if (size > MAX_BODY) { res.writeHead(413, { 'content-type': 'application/json' }).end('{"error":"length"}'); return; }
    chunks.push(chunk);
  }
  const headers = new Headers();   // the handler checks where a question comes from, so it gets what the browser sent
  for (const name of ['origin', 'sec-fetch-site', 'content-type']) if (req.headers[name]) headers.set(name, req.headers[name]);
  const request = new Request(`http://${req.headers.host}${req.url}`, {
    method: req.method, headers, body: req.method === 'POST' ? Buffer.concat(chunks) : undefined,
  });
  const response = await handleRequest(ask, request);
  res.writeHead(response.status, Object.fromEntries(response.headers));
  if (response.body) for await (const part of response.body) res.write(part);
  res.end();
}).listen(PORT, '127.0.0.1', () => {
  console.log(`site and answer service at http://127.0.0.1:${PORT}/ (service ${client ? 'on' : 'off: no key file'}, build ${library.BUILD})`);
});
