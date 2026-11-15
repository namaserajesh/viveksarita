"""Builds the Wisdom Library site into _site/ from docs/graph.json and docs/areas.tsv.

    python3 -I -B tools/build_site.py                 write _site/
    python3 -I -B tools/build_site.py --out DIR       write somewhere else
    python3 -I -B tools/build_site.py --single FILE   write the home page as one file with its styles and
                                                      scripts inside, for a private preview; _site/ is untouched

Standard library only. The same inputs always give the same bytes: nothing here reads the clock, and
every list is sorted before it is written.
"""
import argparse
import os
import re
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Under -I Python leaves the script's own folder off the path, so the builder's modules are added by hand.
sys.path.insert(0, os.path.join(ROOT, 'tools'))

from sitegen import pages_home  # noqa: E402
from sitegen.layout import Site  # noqa: E402
from sitegen.model import BuildError, Library  # noqa: E402

MARK_FILE = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" fill="#151210"/>'
             '<path d="M2 16h28" stroke="#e24a2e" stroke-width="2.5"/><circle cx="16" cy="16" r="6.5" fill="#151210" stroke="#efe9dc" stroke-width="2.5"/></svg>')


def write(out, path, text):
    full = os.path.join(out, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)


def single_file(html, styles, scripts, note):
    """One page as a fragment that carries its own styles and scripts: a title, the font link, a style
    block, the body and one module script. Module imports and exports are dropped, since the scripts
    share one scope here; `scripts` must list a module after the ones it imports from."""
    read = lambda *parts: open(os.path.join(ROOT, 'web', *parts), encoding='utf-8').read()
    title = re.search(r'<title>.*?</title>', html, re.S).group(0)
    fonts = ''.join(re.findall(r'<link rel="(?:preconnect|stylesheet)" href="https://fonts[^>]*>', html))
    boot = re.search(r'<script>document\.documentElement.*?</script>', html, re.S).group(0)
    body = re.search(r'<body[^>]*>(.*)</body>', html, re.S).group(1)
    body = re.sub(r'<script type="module"[^>]*></script>', '', body).replace('href="./"', 'href="#main"')
    css = '\n'.join(read('css', f'{name}.css') for name in styles)
    js = '\n'.join(re.sub(r'^import .*$', '', read('js', f'{name}.js'), flags=re.M).replace('\nexport ', '\n') for name in scripts)
    bar = ('<p class="preview-bar surface-cover">' + note + '</p>'
           '<style>.preview-bar{margin:0;padding:.5rem var(--gutter);font-size:var(--text-xs);text-align:center;'
           'color:var(--s-muted);border-bottom:1px solid var(--s-border)}</style>') if note else ''
    return f'{title}{fonts}<style>{css}</style>{boot}{bar}{body}<script type="module">{js}</script>'


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--out', default=os.path.join(ROOT, '_site'))
    ap.add_argument('--single', metavar='FILE')
    ap.add_argument('--note', default='', help='a line shown above a --single preview')
    args = ap.parse_args()
    try:
        lib = Library(ROOT)
        pages = {'': pages_home.build}          # folder address -> builder
        site = Site(lib, pages)
        rendered = {path: build(site) for path, build in sorted(pages.items())}
    except (BuildError, ValueError) as e:
        sys.exit(f'build_site: {e}')
    if args.single:
        text = single_file(rendered[''], ('tokens', 'base', 'chrome', 'home', 'verse'), ('ask-core', 'site', 'home'), args.note)
        with open(args.single, 'w', encoding='utf-8', newline='\n') as f:
            f.write(text)
        print(f'one-file preview written: {len(text):,} characters')
        return
    if os.path.isdir(args.out):
        shutil.rmtree(args.out)
    for path, text in rendered.items():
        write(args.out, os.path.join(path, 'index.html'), text)
    for folder in ('css', 'js'):
        shutil.copytree(os.path.join(ROOT, 'web', folder), os.path.join(args.out, 'assets', folder))
    write(args.out, 'assets/mark.svg', MARK_FILE)
    print(f'{len(rendered)} page(s) written to {os.path.relpath(args.out, ROOT)}')


if __name__ == '__main__':
    main()
