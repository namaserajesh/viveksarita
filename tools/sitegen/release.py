"""Which pages search engines may index, and the _headers file Cloudflare Pages serves with the site.

docs/release.json lists the top-level folders that are released ("" is the home page). Every built page is live;
a page in a folder not listed is served with `X-Robots-Tag: noindex` and stays out of sitemap.xml, so folders can be
released one at a time (Rajesh Namase, 2026-12-02). The header, not robots.txt, carries the noindex: a robots.txt
Disallow would stop the crawler from ever reading the header, and robots.txt has no noindex.
"""
import json
import os

FILE = os.path.join('docs', 'release.json')
MAX_RULES = 100     # Cloudflare Pages: at most 100 header rules
MAX_LINE = 2000     # and 2,000 characters a line

# Every response. 'unsafe-inline' for styles only: pages carry style="" attributes. Scripts come only from the site
# itself (the theme script is web/js/boot.js); JSON data blocks in a page are not scripts and are not executed. The one
# exception is Cloudflare Web Analytics, which Cloudflare Pages adds to each page at the edge: its beacon script comes from
# static.cloudflareinsights.com and reports to cloudflareinsights.com, with no cookie and nothing that identifies a reader
# (Rajesh Namase, 2026-12-05: "Cloudflare script", over a count of our own).
# Recorded English meanings come from our own audio project, a separate Cloudflare Pages site (web/js/listen.js;
# Rajesh Namase, 2026-12-10: "A separate Pages project for the audio seems fine").
AUDIO_HOST = 'https://audio.viveksarita.com'
ANALYTICS_SCRIPT, ANALYTICS_REPORT = 'https://static.cloudflareinsights.com', 'https://cloudflareinsights.com'
CSP = ("default-src 'self'; script-src 'self' " + ANALYTICS_SCRIPT + "; style-src 'self' 'unsafe-inline'; "
       "img-src 'self' data: blob:; media-src 'self' " + AUDIO_HOST + "; font-src 'self'; connect-src 'self' " + ANALYTICS_REPORT + "; manifest-src 'self'; "
       "object-src 'none'; base-uri 'self'; "
       "form-action 'self'; frame-ancestors 'none'")
SECURITY = [('Content-Security-Policy', CSP),
            ('Strict-Transport-Security', 'max-age=31536000'),
            ('X-Content-Type-Options', 'nosniff'),
            ('Referrer-Policy', 'strict-origin-when-cross-origin'),
            # The microphone is allowed to the site's own pages only: the question box's voice typing (web/js/voice.js)
            # asks the browser to listen, and a closed policy would refuse it before the reader is ever asked.
            ('Permissions-Policy', 'camera=(), microphone=(self), geolocation=()'),
            ('X-Frame-Options', 'DENY')]


def load(root):
    with open(os.path.join(root, FILE), encoding='utf-8') as f:
        indexed = json.load(f)['indexed']
    if not isinstance(indexed, list) or not all(isinstance(x, str) and '/' not in x for x in indexed):
        raise ValueError(f'{FILE}: "indexed" must be a list of top-level folder names')
    return set(indexed)


def folder(page):
    """The top-level folder of a page address ('' for the home page)."""
    return page.split('/', 1)[0]


def released(page, indexed):
    return folder(page) in indexed


def headers(prefix, pages, indexed):
    """The _headers file. `prefix` is the site's path ('/' or '/library/'). Folders of built pages that are not
    released get noindex; so do the pages.dev addresses (the custom domain is the only one to index), the data and
    asset files, and the build manifest."""
    held = sorted({folder(p) for p in pages} - indexed - {''})
    rules = [('/*', SECURITY)]
    robots = [('X-Robots-Tag', 'noindex')]
    rules += [('https://:project.pages.dev/*', robots), ('https://:version.:project.pages.dev/*', robots)]
    rules += [(f'{prefix}{f}/*', robots) for f in held]
    rules += [(f'{prefix}assets/*', robots), (f'{prefix}build-manifest.json', robots)]
    # Fonts never change under one name (a new face gets a new file), so they may stay cached; every other file keeps
    # Cloudflare's default, which revalidates, because CSS, JS and images keep their names across releases.
    rules.append((f'{prefix}assets/fonts/*', [('Cache-Control', 'public, max-age=31536000, immutable')]))
    if '' not in indexed:
        rules.append((prefix, robots))
    text = ''.join(f'{path}\n' + ''.join(f'  {k}: {v}\n' for k, v in values) for path, values in rules)
    if len(rules) > MAX_RULES:
        raise ValueError(f'_headers: {len(rules)} rules, over Cloudflare\'s {MAX_RULES}')
    long = [line for line in text.splitlines() if len(line) > MAX_LINE]
    if long:
        raise ValueError(f'_headers: a line over {MAX_LINE} characters: {long[0][:80]}')
    return text, held
