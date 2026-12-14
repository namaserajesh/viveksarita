// "Report a problem" on a verse or an answer (issue #95 item 4; master plan 7.4): a reader says a line is wrong, and the
// report waits in a correction queue until an editor checks it against the source. Backend as decided (Rajesh Namase,
// 2026-12-14, "Sure"): this service, its own KV namespace, no address kept, and a script that lists the queue
// (tools/reports.py).
//
// What is kept is only what the reader wrote and where: the page, the verse's reference, the kind of problem and the
// note, with the minute it came. No address, no browser string, no cookie, nothing that links two reports. A report
// lives 180 days; the listing script is how an editor reads and clears it before then.
//
// The handler is a plain function of (request, store, now) so it is tested without Cloudflare (service/test).

export const KINDS = {
  word: 'A wrong word in the original',
  meaning: 'The meaning is wrong or unclear',
  source: 'The source or reference is wrong',
  other: 'Something else',
};
export const LIMITS = { body: 4096, note: 1000, ref: 80, where: 300, perDay: 200 };
const DAY = 86_400;
const KEEP_DAYS = 180;

const json = (status, body) => new Response(JSON.stringify(body), {
  status,
  headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store', 'x-content-type-options': 'nosniff' },
});

// A page of this site, with an optional anchor: "/scriptures/gita/2/#v2-47". Anything else (another site, a script,
// a query string) is refused, so the queue only ever points at our own pages.
const WHERE = /^\/(?:[a-z0-9-]+\/)*(?:#[a-z0-9-]{1,60})?$/;
// Control characters (C0 but the line break, C1) and the direction marks that reorder what an editor reads are
// dropped, so a note prints as the reader typed it, never as terminal codes or reversed text.
const clean = (s, max) => String(s ?? '').replace(/\r\n?/g, '\n')
  .replace(/[\u0000-\u0009\u000b-\u001f\u007f-\u009f\u200e\u200f\u202a-\u202e\u2066-\u2069]/g, '').trim().slice(0, max);

export async function handleReport(request, store, now = new Date()) {
  const url = new URL(request.url);
  if (request.method === 'GET' && url.searchParams.get('probe') === '1') return json(200, { service: 'report' });
  if (request.method !== 'POST') return json(405, { error: 'method' });
  // Only this site's own pages may send: a form on another site cannot fill the queue in a visitor's name.
  const origin = request.headers.get('origin');
  if (!origin || origin !== url.origin) return json(403, { error: 'origin' });
  if (!/^application\/json\b/i.test(request.headers.get('content-type') || '')) return json(415, { error: 'type' });
  // The size is checked before the body is read: by its stated length, then while reading, so an oversized or
  // unstated body is never held in memory whole.
  if (Number(request.headers.get('content-length')) > LIMITS.body) return json(413, { error: 'size' });
  let text = '';
  if (request.body) {
    const reader = request.body.getReader(), dec = new TextDecoder();
    let bytes = 0;
    for (;;) {
      const { done, value } = await reader.read();
      if (done) break;
      bytes += value.byteLength;
      if (bytes > LIMITS.body) { await reader.cancel(); return json(413, { error: 'size' }); }
      text += dec.decode(value, { stream: true });
    }
    text += dec.decode();
  }
  let b;
  try { b = JSON.parse(text); } catch (e) { return json(400, { error: 'json' }); }
  if (!b || typeof b !== 'object' || Array.isArray(b)) return json(400, { error: 'json' });
  // A field no person fills in (it is hidden from people and from screen readers): a form robot fills every field. It
  // is told the report went in, so it learns nothing, and nothing is kept.
  if (clean(b.website, 200)) return json(202, { ok: true });
  const kind = String(b.kind || '');
  if (!Object.hasOwn(KINDS, kind)) return json(400, { error: 'kind' });
  const where = clean(b.where, LIMITS.where);
  if (!WHERE.test(where)) return json(400, { error: 'where' });
  const note = clean(b.note, LIMITS.note), ref = clean(b.ref, LIMITS.ref);
  if (kind === 'other' && !note) return json(400, { error: 'note' });
  const context = b.context === 'answer' ? 'answer' : 'verse';

  // A ceiling on the day's reports, so a flood cannot fill the namespace or spend the day's free writes; the
  // per-visitor limit is Cloudflare's own rate rule on this path, so no address is ever seen here. The count is a
  // rough guard, not an exact one: KV takes about one write a second to a key and serves cached reads, so two reports
  // at once may both pass at the ceiling or one count may be lost. Its write comes after the report is saved and never
  // fails the report, so a reader is never told a saved report failed.
  const day = now.toISOString().slice(0, 10);
  const countKey = `count:${day}`;
  const count = Number(await store.get(countKey)) || 0;
  if (count >= LIMITS.perDay) return json(429, { error: 'busy' });
  const entry = { at: now.toISOString().slice(0, 16) + 'Z', kind, where, ref, note, context };
  await store.put(`report:${day}:${crypto.randomUUID()}`, JSON.stringify(entry), { expirationTtl: KEEP_DAYS * DAY });
  try { await store.put(countKey, String(count + 1), { expirationTtl: 2 * DAY }); } catch (e) { /* the count misses one */ }
  return json(201, { ok: true });
}
