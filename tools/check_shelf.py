#!/usr/bin/env python3
"""Proves that no line of the reading shelf (shelf/, books not yet checked) can reach an answer, the graph, the search or the map.

    python3 -I -B tools/check_shelf.py      check the repo's own files and _site/
tools/check_site.py runs the same checks on its public and preview builds.

Two tests, over every file an answer, a topic, the graph, the search or the map is made from:
  1. No file names a page of the shelf (`shelf/<book>`).
  2. No file holds a line found only on the shelf. A line the checked library also has (the Garuda shares verses with
     Chanakya Niti and others) proves nothing either way, so those are left out of the test and counted.
A made-up leak is put through the same tests on every run: a check that has stopped seeing is itself a failure.
"""
import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
from sitegen import shelf  # noqa: E402 -- imported after the sys.path insert above, which -I needs

SHORTEST = 16   # letters: a shorter line may stand anywhere by chance
SOURCES = ['MAP.md', 'docs/graph.json', 'docs/texts.json', 'docs/chapters.json', 'docs/layout.json', 'docs/*.tsv', 'docs/concepts/*.tsv',
           'docs/ask/*', 'docs/guides/*', 'docs/stories/*', 'service/pack.txt', 'service/library.mjs']


def letters(line):
    """A line's Devanagari letters alone: no marks, numbers, spaces or avagraha."""
    return re.sub(r'[^\u0900-\u0963\u0971-\u097f]|\u093d', '', line)


def lines_of(text):
    """The Devanagari lines of any file: cut at dandas, quotes, tags, numbers and written-out line breaks."""
    return {x for x in map(letters, re.split(r'[।॥\n"<>|०-९0-9]|\\n', text)) if len(x) >= SHORTEST}


def file_problems(root):
    """A shelf file is a source line and Sanskrit: nothing in it may make a line quotable, checked or explained."""
    out = []
    for book in shelf.books(root):
        want = {f'{part["id"]}-{n:03d}.md' for part in book['parts'] for n in range(1, part['chapters'] + 1)}
        there = {f for f in os.listdir(os.path.join(root, 'shelf', book['id'])) if f.endswith('.md')} - {'README.md'}
        out += [f'shelf/{book["id"]}/{f}: {"missing" if f in want else "not a chapter shelf/books.json lists"}' for f in sorted(want ^ there)]
        for name in sorted(want & there):
            where = f'shelf/{book["id"]}/{name}'
            with open(os.path.join(root, where), encoding='utf-8') as f:
                head, status, text = f.read().split('\n\n', 2)
            if len(re.findall(r'^Status: ', head + '\n' + status, re.M)) != 1 or not status.startswith('Status: single-source ('):
                out.append(f'{where}: a chapter on the shelf has one status, single-source')
            if re.search(r'\bGuide:|[A-Za-z]{2}|^\s*[#|]', text, re.M):
                out.append(f'{where}: something other than the Sanskrit text (a Guide line, English, a table or a heading)')
    return out


def shelf_lines(root):
    own = set()
    for book in shelf.books(root):
        for path in glob.glob(os.path.join(root, 'shelf', book['id'], '*.md')):
            if not path.endswith('README.md'):
                with open(path, encoding='utf-8') as f:
                    own |= lines_of(f.read().split('\n\n', 2)[2])
    library, running = set(), []
    for path in glob.glob(os.path.join(root, 'scriptures', '**', '*.md'), recursive=True) + glob.glob(os.path.join(root, 'sayings', '**', '*.md'), recursive=True):
        with open(path, encoding='utf-8') as f:
            text = f.read()
        library |= lines_of(text)
        running.append(letters(text))
    return own - library, len(own & library), '\n'.join(running)


def leaks(name, text, own, books, running=''):
    """`running` is the checked library with no line breaks: it may break a long verse at the quarter where the shelf and
    the built pages do not, so a line found there is the library's own."""
    # A page may link to the shelf (its label says what it is); the data an answer is made from may not name it.
    found = [] if name.endswith('.html') else [f'{name}: names a page of the reading shelf ({b["id"]})' for b in books if shelf.path(b) in text]
    lines = {x for x in lines_of(text) & own if x not in running}
    if lines:
        found.append(f'{name}: holds {len(lines)} line(s) of the reading shelf, which is not checked: {sorted(lines)[0][:60]}')
    return found


def problems(root, public, preview=None, service=()):
    """`public` and `preview` are built sites; `service` more files the answer service is made of. Returns (problems, a line to print)."""
    books = shelf.books(root)
    own, shared, running = shelf_lines(root)
    out, seen = file_problems(root), 0
    files = [p for pattern in SOURCES for p in glob.glob(os.path.join(root, pattern)) if os.path.isfile(p)] + list(service)
    for site in filter(None, (public, preview)):
        files += glob.glob(os.path.join(site, 'assets', 'data', '**', '*'), recursive=True)
        # Every page outside the shelf is read too: an answer, a topic or a map page must not carry a line of it.
        files += [p for p in glob.glob(os.path.join(site, '**', '*.html'), recursive=True) if not os.path.relpath(p, site).startswith(shelf.SECTION)]
        files.append(os.path.join(site, 'llms.txt'))
    for path in files:
        if os.path.isfile(path):
            with open(path, encoding='utf-8') as f:
                out += leaks(os.path.relpath(path, root), f.read(), own, books, running)
            seen += 1
    built = {b['id'] for b in books if os.path.isdir(os.path.join(public, shelf.path(b)))}
    for b in books:
        if b['id'] in built and not b['released']:
            out.append(f'{b["id"]}: a public build shows this book, and it is not released')
    for site in filter(None, (public, preview)):
        for page in glob.glob(os.path.join(site, shelf.SECTION, '**', 'index.html'), recursive=True):
            with open(page, encoding='utf-8') as f:
                if f'<b>Not yet checked.</b> {shelf.NOT_CHECKED}' not in f.read():
                    out.append(f'{os.path.relpath(page, site)}: no "Not yet checked" notice')
    # The tests can still see: a planted line and a planted address are both caught.
    if own:
        line = next(x for x in sorted(own) if x not in running)
        for what, text in (('line', f'{{"sa": "{line}"}}'), ('address', f'"{shelf.path(books[0])}"')):
            if not leaks('planted', text, own, books, running):
                out.append(f'check_shelf: a planted {what} was not caught: the check no longer works')
    return out, f'reading shelf: {len(own):,} lines found only there ({shared} shared with the library), none in {seen:,} files'


if __name__ == '__main__':
    found, said = problems(ROOT, os.path.join(ROOT, '_site'))
    print('\n'.join(found) or said)
    print(f'{len(found)} problem(s)')
    sys.exit(1 if found else 0)
