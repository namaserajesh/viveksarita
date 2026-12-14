"""List the correction queue: the reports readers sent with "Report a problem" (functions/api/report.js).

    python3 -I tools/reports.py                 # every report waiting, oldest first
    python3 -I tools/reports.py --since 2026-12-01
    python3 -I tools/reports.py --tsv out.tsv   # the same, as a sheet
    python3 -I tools/reports.py --done KEY ...  # remove reports an editor has dealt with

Reads the KV namespace bound as REPORT_KV in wrangler.toml through Cloudflare's API. The token comes from the
environment variable named by --token-env (default CLOUDFLARE_API_TOKEN_TECHLILA, the Rajesh Personal account's
token, which needs Workers KV Storage read, and edit for --done); it is never printed or written. A report keeps only
what the reader wrote and where (service/report.mjs), and lives 180 days unless removed here first.

A report is a lead, never a correction: check it against the source and the page images before changing a line, the
way every line is checked (CONTRIBUTING.md)."""
import argparse, csv, json, os, re, sys, unicodedata, urllib.parse, urllib.request
from pathlib import Path

ACCOUNT = '0c3ac6ca33292553992152c718e5348c'   # Rajesh Personal Cloudflare account (wrangler.toml: the Pages project)
API = 'https://api.cloudflare.com/client/v4'
ROOT = Path(__file__).resolve().parent.parent


def namespace():
    text = (ROOT / 'wrangler.toml').read_text()
    for block in text.split('[[kv_namespaces]]')[1:]:
        if re.search(r'binding\s*=\s*"REPORT_KV"', block):
            m = re.search(r'\bid\s*=\s*"([0-9a-f]{32})"', block)
            if m:
                return m.group(1)
    sys.exit('wrangler.toml has no REPORT_KV namespace id yet')


def call(token, path, method='GET'):
    req = urllib.request.Request(API + path, method=method, headers={'Authorization': 'Bearer ' + token, 'User-Agent': 'viveksarita-reports'})
    with urllib.request.urlopen(req, timeout=30) as r:
        body = r.read()
    return body


def keys(token, ns):
    out, cursor = [], ''
    while True:
        q = urllib.parse.urlencode({'prefix': 'report:', 'limit': 1000, **({'cursor': cursor} if cursor else {})})
        j = json.loads(call(token, f'/accounts/{ACCOUNT}/storage/kv/namespaces/{ns}/keys?{q}'))
        out += [k['name'] for k in j['result']]
        cursor = (j.get('result_info') or {}).get('cursor') or ''
        if not cursor:
            return out


def shown(text):
    """A field as it may be printed: any control or format character (other than a line break) is written as its
    code, so a stored note can never move the terminal's cursor or reverse a line."""
    return ''.join(c if c == '\n' or not unicodedata.category(c).startswith('C') else f'<U+{ord(c):04X}>' for c in str(text))


def cell(text):
    """A field as a sheet cell: one that a spreadsheet would read as a formula gets a leading apostrophe."""
    text = shown(text).replace('\n', ' / ')
    return "'" + text if text[:1] in ('=', '+', '-', '@', '\t', '\r') else text


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--since', help='only reports from this day on (YYYY-MM-DD)')
    ap.add_argument('--tsv', help='also write the list to this file')
    ap.add_argument('--done', nargs='+', metavar='KEY', help='remove these reports (keys as listed)')
    ap.add_argument('--token-env', default='CLOUDFLARE_API_TOKEN_TECHLILA')
    a = ap.parse_args()
    token = os.environ.get(a.token_env)
    if not token:
        sys.exit(f'set {a.token_env} (a token with Workers KV Storage access on the Rajesh Personal account)')
    ns = namespace()
    if a.done:
        for k in a.done:
            if not k.startswith('report:'):
                sys.exit(f'not a report key: {k}')
            call(token, f'/accounts/{ACCOUNT}/storage/kv/namespaces/{ns}/values/{urllib.parse.quote(k, safe="")}', 'DELETE')
            print('removed', k)
        return
    names = sorted(k for k in keys(token, ns) if not a.since or k.split(':')[1] >= a.since)
    rows = []
    for k in names:
        v = json.loads(call(token, f'/accounts/{ACCOUNT}/storage/kv/namespaces/{ns}/values/{urllib.parse.quote(k, safe="")}'))
        rows.append({'key': k, **{f: shown(v.get(f, '')) for f in ('at', 'kind', 'context', 'ref', 'where', 'note')}})
    for r in rows:
        print(f"{r['at']}  {r['kind']:<8} {r['context']:<6} {r['ref'] or '-'}  https://viveksarita.com{r['where']}")
        if r['note']:
            print('    ' + r['note'].replace('\n', '\n    '))
        print('    ' + r['key'])
    print(f'{len(rows)} report(s) waiting')
    if a.tsv:
        with open(a.tsv, 'w', newline='') as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]) if rows else ['key', 'at', 'kind', 'context', 'ref', 'where', 'note'], delimiter='\t')
            w.writeheader()
            w.writerows({k: cell(v) for k, v in r.items()} for r in rows)


if __name__ == '__main__':
    main()
