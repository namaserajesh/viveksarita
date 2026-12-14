// /api/report on the site's own address: a Cloudflare Pages Function that runs the report handler (service/report.mjs).
// It only connects the handler to its KV namespace; what is kept, and for how long, is decided there.
//
// Settings, on the Pages project and in wrangler.toml:
//   REPORT_KV   KV namespace "viveksarita-reports": the correction queue, read with tools/reports.py
// Rate limits are Cloudflare's own rule on this path, so no address is ever stored here.

import { handleReport } from '../../service/report.mjs';

// Every method comes here: the page asks with GET ?probe=1 whether reports can be sent, and shows the control only then.
export async function onRequest({ request, env }) {
  if (!env.REPORT_KV) return new Response(JSON.stringify({ error: 'off' }), { status: 503, headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' } });
  return handleReport(request, env.REPORT_KV);
}
