"""Builds the Vivek Sarita site into _site/ from docs/graph.json and docs/areas.tsv.

    python3 -I -B tools/build_site.py                 write _site/
    python3 -I -B tools/build_site.py --out DIR       write somewhere else
    python3 -I -B tools/build_site.py --preview       the same site for a private preview host, unreleased texts and guides included (see --help)
    python3 -I -B tools/build_site.py --site-url https://example.org/   with the public address: canonical links,
                                                      breadcrumb data, sitemap.xml and robots.txt

Standard library only. The same inputs always give the same bytes: nothing here reads the clock, and
every list is sorted before it is written. Every build ends by printing the content audit and writing
_site/build-manifest.json (tools/sitegen/audit.py): what it was built from, the audit, and a sha256 per file.
"""
import argparse
import copy
import json
import os
import re
import shutil
import sys
from urllib.parse import urlsplit
from xml.sax.saxutils import escape as X

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Under -I Python leaves the script's own folder off the path, so the builder's modules are added by hand.
sys.path.insert(0, os.path.join(ROOT, 'tools'))

from sitegen import audit, caution, covers, release, chapters, design, guides, indexes, lastmod, layout, pages_about, pages_graph, pages_home, pages_life, pages_map, pages_niti, pages_reader, pages_text, pages_topics, paths, plans, shelf, stories, texts, urls  # noqa: E402 -- imported after the sys.path insert above, which -I needs
from sitegen.layout import Site  # noqa: E402
from sitegen.model import BuildError, Library  # noqa: E402

MARK_FILE = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" fill="#151210"/>'
             '<path d="M2 16h28" stroke="#e24a2e" stroke-width="2.5"/><circle cx="16" cy="16" r="6.5" fill="#151210" stroke="#efe9dc" stroke-width="2.5"/></svg>')


ENDPOINT = os.path.join(ROOT, 'functions', 'api', 'ask.js')


def endpoint_mode():
    """The answer endpoint's default mode, read from functions/api/ask.js (`env.ASK_MODE || '<mode>'`). Unreadable
    gives picker+writer, the stricter reading: the pack must then fit."""
    try:
        m = re.search(r"env\.ASK_MODE\s*\|\|\s*'([^']+)'", open(ENDPOINT, encoding='utf-8').read())
    except OSError:
        m = None
    return m.group(1) if m else 'picker+writer'


def write(out, path, text):
    full = os.path.join(out, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)


def fragment(html):
    """A page without its document wrapper, for a host that supplies its own: the title, the font
    and style links, the theme script and the body's contents."""
    head = re.search(r'<head>(.*)</head>', html, re.S).group(1)
    keep = ''.join(re.findall(r'<title>.*?</title>|<link rel="(?:preconnect|stylesheet)"[^>]*>|<script(?: src="[^"]*")?>.*?</script>', head, re.S))
    return keep + re.search(r'<body[^>]*>(.*)</body>', html, re.S).group(1)


def without_comments(css):
    """A stylesheet with its comments taken out. Quoted strings are copied whole, so a comment mark inside one
    (a data address, a `content` value) is left alone; lines a comment emptied are dropped."""
    out, i, n = [], 0, len(css)
    while i < n:
        c = css[i]
        if c in '"\'':
            j = i + 1
            while j < n and css[j] != c:
                j += 2 if css[j] == '\\' else 1
            out.append(css[i:j + 1])
            i = j + 1
        elif css.startswith('/*', i):
            j = css.find('*/', i + 2)
            if j < 0:
                raise BuildError('a stylesheet has a comment that never closes')
            i = j + 2
        else:
            out.append(c)
            i += 1
    lines = [line.rstrip() for line in ''.join(out).split('\n')]
    return '\n'.join(line for line in lines if line) + '\n'


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--out', default=os.path.join(ROOT, '_site'))
    ap.add_argument('--preview', action='store_true',
                    help='for a private preview host: folder links name index.html, the home page is written without its document wrapper, '
                         'and texts the registry (docs/texts.json) marks unreleased are built too, as are guides (docs/guides/) marked released: false '
                         'and verse headlines (docs/headlines.tsv) marked draft. Never for publishing')
    ap.add_argument('--design', action='store_true',
                    help='for judging open design choices: each page carries the live and the upgraded version of every open choice, '
                         'and a panel that switches between them (tools/sitegen/design.py). Never for publishing')
    ap.add_argument('--site-url', default='',
                    help='the public address of the site, such as https://example.org/ or https://example.org/library/; '
                         'adds canonical links, breadcrumb data, sitemap.xml and robots.txt, and tells the not-found page where the top is')
    ap.add_argument('--hold', action='append', default=[], metavar='TEXT_ID',
                    help='build as if this text were unreleased (repeatable); for tools/check_site.py\'s test of the release flag')
    ap.add_argument('--hold-guide', action='append', default=[], metavar='SLUG',
                    help='build as if this guide (docs/guides/SLUG.md) were unreleased (repeatable); for tools/check_site.py\'s test of the release flag')
    ap.add_argument('--service-out', default=os.path.join(ROOT, 'service'),
                    help='where the answer service\'s pack.txt and library.mjs go (default: service/)')
    ap.add_argument('--propose-labels', action='store_true',
                    help='add a drafted row to docs/caution-labels.tsv for each stored reason that has none, then stop; review the new rows by hand')
    args = ap.parse_args()
    base = args.site_url.rstrip('/') + '/' if args.site_url else ''
    if base and not (urlsplit(base).scheme in ('http', 'https') and urlsplit(base).netloc):
        sys.exit('build_site: --site-url must be a full address, such as https://example.org/')
    try:
        indexed = release.load(ROOT)
    except (OSError, ValueError, KeyError) as e:
        sys.exit(f'build_site: {e}')
    unknown = sorted(set(args.hold) - set(texts.BY_ID))
    if unknown:
        sys.exit(f'build_site: --hold names a text the registry does not list: {unknown}')
    # Which texts this build shows: the released ones; a preview build shows every text (docs/texts.json, `released`).
    texts.select(preview=args.preview, hold=args.hold)
    try:
        lib = Library(ROOT, drafts=args.preview)   # a preview build shows the verse headlines still in draft (docs/headlines.tsv)
        texts.check(lib)
        if args.propose_labels:
            path = os.path.join(ROOT, caution.FILE)
            table = caution.table_text(lib, caution.read(ROOT))   # read before the file is opened for writing: reviewed rows must survive
            with open(path, 'w', encoding='utf-8', newline='\n') as f:
                f.write(table)
            print(f'{os.path.relpath(path, ROOT)} written: review any new rows')
            return
        caution.load(lib)
        # Guides (docs/guides/): every file is checked; the released ones are built, or all of them in a preview build.
        guides.load(lib, preview=args.preview, hold=args.hold_guide)
        # Stories (docs/stories/): every file is checked; the released ones are built, or all of them in a preview build.
        stories.load(lib, preview=args.preview)
        # Reading plans (docs/plans.tsv): every plan is checked; those whose text this build shows are built.
        plans.load(lib)
        # Reading paths (docs/paths.tsv): every path is checked, verse by verse, and built beside the plans.
        paths.load(lib, {p['id'] for p in plans.read(ROOT)})
        pages = {'': pages_home.build}              # folder address -> builder
        pages['life/'] = pages_life.hub
        for a in lib.areas:
            pages[urls.area(a)] = lambda s, aid=a['id']: pages_life.area(s, aid)
            for tid in a['themes']:
                pages[urls.theme(lib, tid)] = lambda s, tid=tid: pages_life.theme(s, tid)
        pages['life/lines/'] = pages_life.lines
        pages['life/sayings/'] = pages_life.sayings
        for slug in pages_life.traditions(lib):
            pages[f'life/sayings/{slug}/'] = lambda s, slug=slug: pages_life.tradition(s, slug)
        pages['life/quoting-a-line/'] = pages_life.quoting
        pages['life/kept/'] = pages_life.kept
        pages['topics/'] = pages_topics.index
        for t in lib.topics:
            pages[urls.topic(lib, t['id'])] = lambda s, k=t['id']: pages_topics.topic(s, k)
        pages['search/'] = pages_about.search
        pages['about/'] = pages_about.about
        pages['about/how-lines-are-checked/'] = pages_about.checked
        pages['about/sources/'] = pages_about.sources
        pages['about/editorial-standards/'] = pages_about.editorial
        pages['about/corrections/'] = pages_about.corrections
        pages['about/disclaimer/'] = pages_about.disclaimer
        pages['about/privacy/'] = pages_about.privacy
        pages['scriptures/'] = pages_text.scriptures
        chapter_files, home_files = {}, {}   # what these pages are made from, for the sitemap's dates
        for t in texts.TEXTS:
            pages[urls.TEXT_HOME[t['id']] + '/'] = lambda s, tid=t['id']: pages_text.home(s, tid)
            home_files[urls.TEXT_HOME[t['id']] + '/'] = chapters.files(lib, t['id'])
            for f in chapters.files(lib, t['id']):
                pages[chapters.path(lib, f)] = lambda s, f=f: pages_reader.chapter(s, f)
                chapter_files[chapters.path(lib, f)] = f
        pages.update(guides.pages(lib))
        pages.update(stories.pages(lib))
        pages.update(plans.pages(lib))
        pages.update(shelf.pages(ROOT, args.preview))   # books not yet checked (shelf/): apart from the library, so none reaches an answer
        pages['niti/'] = pages_niti.home
        pages['niti/topics/'] = pages_niti.topics
        pages['niti/shared-lines/'] = pages_niti.shared
        for k in pages_niti.niti_topics(lib):
            pages[pages_niti.topic_path(lib, k)] = lambda s, k=k: pages_niti.topic(s, k)
        pages['wisdom-map/'] = pages_map.home
        pages['wisdom-map/library/'] = pages_graph.library
        pages['wisdom-map/connections/'] = pages_map.connections
        pages['wisdom-map/cause-and-effect/'] = pages_map.cause_and_effect
        pages['wisdom-map/dialogues/'] = pages_map.dialogues
        for node in pages_map.chains(lib) + pages_map.arcs(lib):
            if pages_map.own_page(node):
                pages[f'wisdom-map/{node["id"][2:]}/'] = lambda s, n=node['id']: pages_map.passage(s, n)
        # Common claims, checked (docs/myth-checks.tsv): a draft row is shown only in a preview build.
        pages_home.PREVIEW = args.preview
        if args.preview:
            pages_home.DAYS = 14   # the preview host takes a limited number of files: two weeks of daily lines is enough to try the page
        site = Site(lib, pages, explicit=args.preview, base=base, design=args.design)
        rendered = {path: build(site) for path, build in sorted(pages.items())}
        # A miss can be at any depth, so the not-found page names every address from the top of the site.
        # The preview host has one level only, and there the page keeps relative addresses.
        lost = copy.copy(site)
        if not args.preview:
            lost.absolute = urlsplit(base).path if base else '/'
        data = {'assets/data/ask.json': indexes.ask(site), 'assets/data/answer-text.json': indexes.answer_text(site),
                'assets/data/search.json': indexes.search(site),
                'assets/data/library.json': pages_graph.data(site), 'assets/data/paint.json': covers.picture_map(lib), '404.html': pages_about.missing(lost)}
        data.update(pages_home.days(site))
        data.update(stories.days(site))   # empty until the round has its stories (stories.DAILY_MIN)
        data.update(pages_graph.words(site))
        if args.design:
            if base:
                sys.exit('build_site: --design is for looking at open choices and cannot be combined with --site-url')
            data.update(design.files(lib.meta['library_version']))
        if base:
            # Every page search engines may index, each with the date its sources last changed in git (sitegen/lastmod.py).
            # A page marked noindex (the search page, which waits for a word; the reader's own saved lines) stays out.
            # A page in a folder not yet released (docs/release.json) is live but served with noindex (_headers), so it stays out too.
            listed = [p for p in sorted(pages) if '<meta name="robots" content="noindex">' not in rendered[p] and release.released(p, indexed)]
            known = lastmod.dates(ROOT)
            if not known:
                print('build_site: no git history to date the pages; sitemap.xml is written without lastmod', file=sys.stderr)
            elif lastmod.shallow(ROOT):
                print('build_site: a shallow clone gives every page the newest commit\'s date; build for publishing from a full clone', file=sys.stderr)
            day_of = {p: lastmod.newest(known, lastmod.sources(p, chapter_files, home_files)) for p in listed}
            undated = [p for p in listed if not day_of[p]]
            if known and undated:
                print(f'build_site: {len(undated)} page(s) have no lastmod because their sources are not committed yet, '
                      f'for example {undated[0]}', file=sys.stderr)
            stamp = lambda p: f'<lastmod>{day_of[p]}</lastmod>' if day_of[p] else ''
            data['sitemap.xml'] = ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                   + ''.join(f'<url><loc>{X(site.url(p))}</loc>{stamp(p)}</url>\n' for p in listed) + '</urlset>\n')
            data['robots.txt'] = f'User-agent: *\nAllow: /\n\nSitemap: {site.url("sitemap.xml")}\n'
            data['llms.txt'] = pages_home.llms_txt(site, listed)
        # What Cloudflare Pages serves with the files: security headers and the noindex of unreleased folders (_headers),
        # and the one path that runs the answer service (_routes.json), so a page is never a Function call.
        data['_headers'] = release.headers(urlsplit(base).path if base else '/', pages, indexed)[0]
        data['_routes.json'] = json.dumps({'version': 1, 'include': ['/api/*'], 'exclude': []}) + '\n'
    except (BuildError, ValueError) as e:
        sys.exit(f'build_site: {e}')
    if os.path.isdir(args.out):
        shutil.rmtree(args.out)
    for path, text in rendered.items():
        write(args.out, os.path.join(path, 'index.html'), fragment(text) if args.preview and not path else text)
    for path, text in data.items():
        write(args.out, path, text)
    # Painted covers ship only for the texts this build shows: an unreleased text's pictures stay out of a public build.
    with open(os.path.join(ROOT, 'docs', 'covers.json'), encoding='utf-8') as f:
        painted = json.load(f)
    hidden = {x['file'] for tid, p in painted.items() if tid not in texts.shown()
              for x in p['files'] + p.get('square', {}).get('files', [])}
    for folder in ('css', 'js', 'img', 'fonts', 'audio'):   # audio: the recorded Gita recitation (web/js/listen.js)
        shutil.copytree(os.path.join(ROOT, 'web', folder), os.path.join(args.out, 'assets', folder),
                        ignore=lambda where, names: [n for n in names if os.path.basename(where) == 'covers' and n in hidden])
    # A stylesheet's comments are notes for whoever edits it (the reason for a rule, who decided it and when).
    # They stay in web/css/ and never ship: the site names no one, and a reader's browser has no use for them.
    for name in sorted(os.listdir(os.path.join(args.out, 'assets', 'css'))):
        if name.endswith('.css'):
            sheet = os.path.join(args.out, 'assets', 'css', name)
            with open(sheet, encoding='utf-8') as f:
                text = f.read()
            with open(sheet, 'w', encoding='utf-8') as f:
                f.write(without_comments(text))
    # Every import between scripts names the same ?v= as the page's own script tags (layout.asset_version), so a module
    # is loaded once under one address and a code change reaches browsers that hold the old files.
    v = layout.asset_version()
    for name in sorted(os.listdir(os.path.join(args.out, 'assets', 'js'))):
        if name.endswith('.js'):
            script = os.path.join(args.out, 'assets', 'js', name)
            with open(script, encoding='utf-8') as f:
                text = f.read()
            versioned = re.sub(r"""(\bfrom\s*|\bimport\s*\(\s*|\bimport\s+)(['"])(\.\.?/[^'"?]+\.js)\2""",
                               lambda m: f'{m[1]}{m[2]}{m[3]}?v={v}{m[2]}', text)
            if versioned != text:
                with open(script, 'w', encoding='utf-8') as f:
                    f.write(versioned)
    write(args.out, 'assets/mark.svg', MARK_FILE)
    # Feed readers, crawlers and bookmark tools still ask the site's root for /favicon.ico: it gets the 32px mark.
    shutil.copyfile(os.path.join(ROOT, 'web', 'img', 'icon-32.png'), os.path.join(args.out, 'favicon.ico'))
    # What a phone needs to keep the site on its home screen: the name and the mark. Addresses are relative to this file.
    # It installs as an app of its own window (install as an app, 2026-12-05): `display` standalone, and a stable `id`
    # (the site's root), which the browser's install button and navigator.install() need. Never change the id: an
    # installed copy is known by it.
    write(args.out, 'assets/site.webmanifest', json.dumps({
        'id': '/', 'name': 'Vivek Sarita', 'short_name': 'Vivek Sarita', 'lang': 'en',
        'description': 'A life guide from the Gita, the Niti texts and other old Indian wisdom.',
        'start_url': '../', 'scope': '../', 'display': 'standalone',
        'background_color': '#f9f2e7', 'theme_color': '#f9f2e7',
        'icons': [{'src': 'img/icon-192.png', 'sizes': '192x192', 'type': 'image/png'}, {'src': 'img/icon-512.png', 'sizes': '512x512', 'type': 'image/png'},
                  # The same emblem inside the safe zone, for a device that crops icons to its own shape.
                  {'src': 'img/icon-maskable-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'maskable'}]},
        indent=1) + '\n')
    # The answer service's copy of the library. It sits outside the site folder: nothing in it is secret, but the
    # site serves only what a page loads.
    # library.mjs is the same pack with the rules and the crisis check's lexicon, as the service imports it.
    read = lambda rel: open(os.path.join(ROOT, rel), encoding='utf-8').read()
    # The pack's ceiling limits only the two modes that read the whole pack (picker+writer, single). While the
    # endpoint's default mode is one of them (functions/api/ask.js), a pack past the ceiling fails the build, so the
    # live default can never start without its pack. Once the default is router mode, the build goes on with a pack
    # of its build line alone, those two modes refuse to start, and router mode, which reads the router index and the
    # guide data instead, serves every question (plan v2 section 5.1).
    default = endpoint_mode()
    try:
        pack = indexes.pack(data['assets/data/ask.json'])
    except ValueError as e:
        if 'ceiling' not in str(e) or default != 'router':
            sys.exit(f'build_site: {e}' + (f' (the endpoint\'s default mode is {default}, which reads the pack)' if 'ceiling' in str(e) else ''))
        print(f'build_site: {e}; picker+writer and single are off until it fits, router mode is unaffected')
        pack = None
    try:
        module = indexes.service_module(data['assets/data/ask.json'], pack, read('docs/ask/guide-rules.md'), read('docs/ask/picker-rules.md'),
                                        indexes.sanskrit_words(lib), read('docs/ask/router-rules.md'), read(indexes.POLICY_NOTES),
                                        indexes.crisis_lines(ROOT), indexes.abuse_lines(ROOT), indexes.abuse_comfort_lines(ROOT),
                                        deva=indexes.deva_filter(lib), explain=indexes.explain_map(site))
    except (ValueError, BuildError) as e:
        sys.exit(f'build_site: {e}')
    if pack is None:
        pack = f"BUILD {json.loads(data['assets/data/ask.json'])['id']}\n"
    write(args.service_out, 'pack.txt', pack)
    write(args.service_out, 'library.mjs', module)
    # The audit and the manifest come last, so the manifest can name every file the build wrote.
    # The manifest carries the audit of the texts this build shows (a public build names no unreleased text, and a
    # held text is only counted); the full audit, unreleased texts included, is printed for whoever runs the build.
    report = audit.audit(ROOT)
    options = {'preview': args.preview, 'design': args.design, 'site_url': base, 'held': len(args.hold)}
    if args.hold_guide:   # named only when used, so a plain build's manifest is the same bytes as before guides existed
        options['held_guides'] = len(args.hold_guide)
    write(args.out, audit.NAME, audit.manifest(ROOT, args.out, options, audit.public(report, texts.shown()), args.service_out))
    print(audit.report(report))
    print(f'{len(rendered)} page(s) written to {os.path.relpath(args.out, ROOT)}')


if __name__ == '__main__':
    main()
