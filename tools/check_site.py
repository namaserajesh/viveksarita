"""Checks the built site (run after tools/build_site.py):

    python3 -I -B tools/check_site.py            check _site/
    python3 -I -B tools/check_site.py --strict   also fail on links to pages not built yet

Every internal link and anchor resolves; every verse has exactly one anchor; each page has one h1, a
title of its own and a description; no line unfit for guidance is on a leaf, in the Ask data, at the
center of a connection map or on a ladder among answers; the addresses in the data files resolve;
nothing a reader types can be sent anywhere (no named text field, no form action); no garbled text;
two builds give the same bytes; and the preview build's links resolve. It reads the built files and
does not run the scripts. Standard library only.
"""
import collections
import filecmp
import json
import os
import posixpath
import re
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
from sitegen import caution  # noqa: E402
from sitegen import components as C  # noqa: E402
from sitegen import urls  # noqa: E402
from sitegen.model import Library  # noqa: E402

SITE = os.path.join(ROOT, '_site')
MAX_PAGE = 900_000      # bytes of HTML; the longest chapter sets the need
problems = []


def bad(msg):
    problems.append(msg)


def main():
    strict = '--strict' in sys.argv
    lib = Library(ROOT)
    caution.load(lib)
    pages = {}
    for folder, _, files in os.walk(SITE):
        if 'index.html' in files:
            rel = os.path.relpath(folder, SITE).replace(os.sep, '/')
            pages['' if rel == '.' else rel + '/'] = open(os.path.join(folder, 'index.html'), encoding='utf-8').read()
    ids = {path: set(re.findall(r'\sid="([^"]+)"', html)) for path, html in pages.items()}
    titles, soon, sizes = collections.Counter(), 0, []

    for path, html in sorted(pages.items()):
        sizes.append((len(html.encode('utf-8')), path))
        if '�' in html:
            bad(f'{path}: garbled text (a replacement character)')
        if len(re.findall(r'<h1[\s>]', html)) != 1:
            bad(f'{path}: {len(re.findall(r"<h1[ >]", html))} h1 elements')
        title = re.search(r'<title>(.*?)</title>', html, re.S)
        titles[title.group(1) if title else ''] += 1
        if not re.search(r'<meta name="description" content="[^"]{40,}"', html):
            bad(f'{path}: no description, or a very short one')
        if re.search(r'<form[^>]*\saction=', html):
            bad(f'{path}: a form with an action')
        for tag in re.findall(r'<(?:input|textarea|select)\b[^>]*\sname="[^"]*"[^>]*>', html):
            if 'type="radio"' not in tag:
                bad(f'{path}: a named field could be submitted: {tag[:80]}')
        dupes = [i for i, n in collections.Counter(re.findall(r'\sid="([^"]+)"', html)).items() if n > 1]
        if dupes:
            bad(f'{path}: ids used twice: {dupes[:5]}')
        for tag, href in re.findall(r'(<a\b[^>]*?\shref="([^"]*)"[^>]*>)', html):
            if re.match(r'[a-z][a-z0-9+.-]*:', href):       # http:, tel:, mailto:
                continue
            target, _, frag = href.partition('#')
            folder = posixpath.normpath(posixpath.join('/' + path, target)).lstrip('/') if target else path
            folder = '' if folder in ('.', '') else folder.rstrip('/') + '/'
            if 'data-soon' in tag:
                soon += 1
                if folder in pages:
                    bad(f'{path}: a link marked "not built yet" points to a page that exists: {href}')
                continue
            if folder not in pages:
                bad(f'{path}: link to a missing page: {href}')
            elif frag and not frag.startswith(('q=', 'id=')) and frag not in ids[folder]:
                bad(f'{path}: link to a missing anchor: {href}')

    for title, n in titles.items():
        if n > 1 or not title:
            bad(f'{n} pages share the title {title!r}')

    # Every verse: exactly one anchor, on its own chapter page.
    for v in lib.verses:
        page, anchor = urls.chapter(v), urls.anchor(v)
        if page not in pages:
            bad(f'no chapter page for {v["id"]}')
        elif anchor not in ids[page]:
            bad(f'{v["id"]}: no anchor {anchor} on {page}')

    # Guidance surfaces: a leaf, the Ask data, today's verse. None may hold a line unfit for guidance.
    by_ref = {C.reference(lib, v): v for v in lib.verses}
    for path, html in pages.items():
        for ref in re.findall(r'<p class="(?:leaf-ref|verse-ref)">.*?<a[^>]*>([^<]+)</a>', html):
            v = by_ref.get(ref.replace('&#x27;', "'").replace('&quot;', '"').replace('&amp;', '&'))
            if v is None:
                bad(f'{path}: a leaf cites an unknown verse: {ref}')
            elif not v['guide_ok']:
                bad(f'{path}: a line unfit for guidance is shown as guidance: {ref}')
    # A ladder standing on an area page is among answers: its steps must be fit for guidance too.
    for path, html in pages.items():
        if re.fullmatch(r'life/[^/]+/', path):
            for ref in re.findall(r'<p class="rung-ref"><a[^>]*>([^<]+)</a>', html):
                if not by_ref[ref]['guide_ok']:
                    bad(f'{path}: a ladder step unfit for guidance stands among answers: {ref}')
    data = {name: json.load(open(os.path.join(SITE, 'assets', 'data', name + '.json'), encoding='utf-8')) for name in ('ask', 'search', 'conn')}
    for v in data['ask']['v']:
        if not by_ref[v['r']]['guide_ok']:
            bad(f'ask.json holds a line unfit for guidance: {v["r"]}')
    for v in data['conn']['v'].values():
        if not by_ref[v['r']]['guide_ok']:
            bad(f'conn.json has a line unfit for guidance at its center: {v["r"]}')

    # Addresses the scripts build from the data files resolve like any other link.
    def data_path(where, target):
        folder, _, frag = target.partition('#')
        if folder not in pages:
            bad(f'{where}: address of a missing page: {target}')
        elif frag and frag not in ids[folder]:
            bad(f'{where}: address of a missing anchor: {target}')
    for v in data['ask']['v']:
        data_path('ask.json', v['u'])
    for group in ('s', 'k'):
        for x in data['ask'][group]:
            data_path('ask.json', x['u'])
    for x in data['ask']['th'].values():
        data_path('ask.json', x['u'])
    for group in ('v', 's', 'k', 'th', 'y'):
        for x in data['search'][group]:
            data_path('search.json', x['u'])
    for v in data['conn']['v'].values():
        data_path('conn.json', v['u'])
        for group in ('k', 'a', 'o', 'c'):
            for _, target in v[group]:
                data_path('conn.json', target)
    missing = os.path.join(SITE, '404.html')
    if not os.path.exists(missing) or not re.search(r'<meta name="description" content="[^"]{40,}"', open(missing, encoding='utf-8').read()):
        bad('404.html is missing, or its description is very short')

    # The same inputs give the same bytes.
    with tempfile.TemporaryDirectory() as tmp:
        for name in ('a', 'b'):
            subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'tools', 'build_site.py'), '--out', os.path.join(tmp, name)],
                           check=True, stdout=subprocess.DEVNULL)

        def differ(cmp):
            return cmp.diff_files + cmp.left_only + cmp.right_only + [f for sub in cmp.subdirs.values() for f in differ(sub)]
        changed = differ(filecmp.dircmp(os.path.join(tmp, 'a'), os.path.join(tmp, 'b')))
        if changed:
            bad(f'two builds differ: {changed[:5]}')
        fresh = differ(filecmp.dircmp(os.path.join(tmp, 'a'), SITE))
        if fresh:
            bad(f'_site is not a fresh build (run tools/build_site.py): {fresh[:5]}')
        # The preview build names index.html in every folder link: each must be a file that exists.
        preview = os.path.join(tmp, 'p')
        subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'tools', 'build_site.py'), '--preview', '--out', preview],
                       check=True, stdout=subprocess.DEVNULL)
        for folder, _, files in os.walk(preview):
            if 'index.html' not in files:
                continue
            html = open(os.path.join(folder, 'index.html'), encoding='utf-8').read()
            for href in re.findall(r'<a\b[^>]*?\shref="([^"#]+)', html):
                if not re.match(r'[a-z][a-z0-9+.-]*:', href) and not os.path.isfile(os.path.normpath(os.path.join(folder, href))):
                    bad(f'preview build, {os.path.relpath(folder, preview)}: link to a missing file: {href}')

    for size, path in sorted(sizes, reverse=True)[:3]:
        if size > MAX_PAGE:
            bad(f'{path}: {size:,} bytes of HTML, over the {MAX_PAGE:,} budget')
    if strict and soon:
        bad(f'{soon} links still point to pages that are not built')
    for p in problems[:60]:
        print(p)
    biggest = ', '.join(f'{path or "home"} {size // 1024} KB' for size, path in sorted(sizes, reverse=True)[:3])
    print(f'{len(pages)} pages, {len(lib.verses):,} verse anchors, {soon} links to pages not built yet; largest: {biggest}', file=sys.stderr)
    print(f'{len(problems)} problem(s)', file=sys.stderr)
    sys.exit(1 if problems else 0)


if __name__ == '__main__':
    main()
