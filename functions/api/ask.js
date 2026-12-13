// /api/ask on the site's own address: a Cloudflare Pages Function that runs the answer service's one
// handler (service/ask.mjs). Nothing here decides anything about an answer; it only connects the handler
// to the key, the month's spend and the question log. Live on viveksarita.com from launch (Rajesh Namase, 2026-12-02).
//
// Settings, all on the Pages project, none in the repo:
//   ANTHROPIC_API_KEY  secret: the API key (its workspace carries the Console spend limit, the hard stop)
//   TURN_KEY           secret: signs earlier turns, so a follow-up cannot carry words the guide never said
//   VOICE_NAMES        secret: names no line of an answer may carry, one a line
//   ASK_MODE           'router' (default, the measured mode since 2026-11-21), 'picker+writer' or 'single'
//   ASK_OFF            '1' switches the service off: every question is answered on the device
//   ASK_KV             KV namespace: the month's spend and the thirty-day question log
// Rate limits are Cloudflare's own rule on this path, so no address is ever stored here.

import { makeAsk, handleRequest } from '../../service/ask.mjs';
import * as library from '../../service/library.mjs';
import { makeClient } from '../../service/client.mjs';

const DAY = 86_400;
let ask = null;   // built once for each running copy of the function

function build(env) {
  const month = () => 'spend:' + new Date().toISOString().slice(0, 7);
  return makeAsk({
    library,
    client: env.ASK_OFF === '1' || !env.ANTHROPIC_API_KEY ? null : makeClient(env.ANTHROPIC_API_KEY),
    mode: env.ASK_MODE || 'router',
    names: String(env.VOICE_NAMES || '').split('\n').map((n) => n.trim()).filter(Boolean),
    turnKey: env.TURN_KEY,
    // The month's cap: answers switch to the device at 90% of it (Rajesh Namase, 2026-12-05: "increase it to 30 USD
    // for the API and guide"; it was $10 from 2026-12-02). The Console spend limit on the key's workspace (Wisdom
    // Library, set to $30 the same day) must be at least this, and is the hard stop.
    capUsd: 30,
    // Not atomic: two answers at once can both read the same total, and KV takes about one write a second
    // to the same key, so a put under concurrent answers may throw. The handler catches any error from
    // add(): that spend is missed by the count, and the answer, the crisis handling and the log go on as
    // if nothing happened. The count also misses output a broken-off stream wrote after the break (see
    // write() in service/ask.mjs). It switches answers off near the cap; the Console spend limit is what
    // cannot be passed.
    budget: {
      spent: async () => Number(await env.ASK_KV.get(month())) || 0,
      add: async (usd) => {
        const key = month();
        await env.ASK_KV.put(key, String((Number(await env.ASK_KV.get(key)) || 0) + usd), { expirationTtl: 40 * DAY });
      },
    },
    // Each question is its own entry under a random name: nothing links one person's questions.
    log: { put: (entry) => env.ASK_KV.put(`log:${entry.day}:${crypto.randomUUID()}`, JSON.stringify(entry), { expirationTtl: 30 * DAY }) },
  });
}

// Every method comes here, not only POST: the page asks with a GET whether the guide is present. Today's page sends
// GET ?probe=1 and the handler answers 200 {service: 'ask'}; a tab opened before that change sends a bare GET and
// counts the handler's own 405 {error: 'method'} as present (web/js/ask-service.js serviceProbe). A Pages Function
// that exported only onRequestPost would answer either GET with Pages' own 404, and the page would never use the guide.
export async function onRequest({ request, env }) {
  ask ||= build(env);
  return handleRequest(ask, request);
}
