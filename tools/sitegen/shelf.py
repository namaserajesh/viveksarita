"""The reading shelf: whole books copied from an e-text and not yet checked against a printed book (issue #234).

The books live in shelf/ and are listed in shelf/books.json, apart from scriptures/ and docs/texts.json, which every
tool that makes answers, topics, the graph and the search reads. So a line on the shelf has no node, no topic, no
English and no way into an answer; tools/check_shelf.py proves that on every build. Every page says "Not yet checked".

A book is built only in a preview build until it is `released` (then its folder, shelf/, still waits for docs/release.json
before search engines may index it).
"""
import json
import os
import re
from html import escape as E

from . import components as C
from .layout import page
from .model import BuildError

SECTION = 'shelf/'
NOT_CHECKED = ('This text was copied from Sanskrit Wikisource and has not been compared with a printed book. It may have wrong letters and missing '
               'verses. It is here to be read, and it is never used for answers.')
DIGITS = str.maketrans('०१२३४५६७८९', '0123456789')
# A verse ends on its number, between dandas as a rule: "॥ १,१०८.१ ॥", "।। 1.1।।", "॥१ ॥".
NUMBER = re.compile(r'[॥।]\s*((?:[०-९0-9]+[,.\s-]*)+)[॥।]*\s*$')
BARE = re.compile(r'\s([०-९]+)\s*$')   # the whole of Achara 207 has its numbers without dandas; elsewhere a bare number is part of a mantra
COLOPHON = re.compile(r'^[॥।\s]*इति? ?.*(?:ध्याय|गारुडे)')


def books(root):
    with open(os.path.join(root, 'shelf', 'books.json'), encoding='utf-8') as f:
        return json.load(f)['books']


def shown(root, preview):
    return [b for b in books(root) if b['released'] or preview]


def read(root, book, part, n):
    """One chapter: its source line and its blocks, [(kind, number, lines)], kind 'verse', 'colophon' or 'loose' (lines the
    source leaves without a number)."""
    where = f'shelf/{book["id"]}/{part["id"]}-{n:03d}.md'
    with open(os.path.join(root, where), encoding='utf-8') as f:
        head, status, text = f.read().split('\n\n', 2)
    if 'Status: single-source' not in status:
        raise BuildError(f'{where}: a chapter on the shelf is single-source, whatever has been compared with it')
    m = re.search(r'^Source: .*"(.+)", revision (\d+) of ([\d-]+)$', status, re.M)
    if not m:
        raise BuildError(f'{where}: no source line')
    blocks, cur, lines = [], [], text.strip().split('\n')
    number = NUMBER if any(map(NUMBER.search, lines)) else BARE
    for line in lines:
        if COLOPHON.match(line):
            blocks += [('loose', None, cur)] if cur else []
            blocks.append(('colophon', None, [line]))
            cur = []
            continue
        cur.append(line)
        num = number.search(line)
        if num:
            blocks.append(('verse', int(re.findall(r'\d+', num[1].translate(DIGITS))[-1]), cur))
            cur = []
    blocks += [('loose', None, cur)] if cur else []
    return {'title': m[1], 'rev': m[2], 'date': m[3], 'blocks': blocks}


def path(book, part=None, n=None):
    return f'{SECTION}{book["id"]}/' + (f'{part["id"]}-{n}/' if part else '')


def notice():
    return f'<p class="rv-caution"><span class="sign" aria-hidden="true">!</span><span><b>Not yet checked.</b> {NOT_CHECKED}</span></p>'


def pages(root, preview):
    out = {}
    for book in shown(root, preview):
        order = [(part, n) for part in book['parts'] for n in range(1, part['chapters'] + 1)]
        text = {(part['id'], n): read(root, book, part, n) for part, n in order}
        out[path(book)] = lambda s, b=book, t=text: _home(s, b, t)
        for i, (part, n) in enumerate(order):
            out[path(book, part, n)] = lambda s, b=book, o=order, i=i, t=text: _chapter(s, b, o, i, t)
    return out


def verses(chapter):
    return sum(kind == 'verse' for kind, _, _ in chapter['blocks'])


def _home(site, book, text):
    here, depth = path(book), 2
    total = sum(verses(c) for c in text.values())
    # 240 numbers stand between the top of a phone's page and the second part: the way past them.
    parts = '<nav class="part-links" aria-label="Parts">' + ''.join(f'<a href="#{p["id"]}">{E(p["name"])}</a>' for p in book['parts']) + '</nav>'
    cover = C.cover(site, depth, [('scriptures/', 'Scriptures'), (here, book['name'])], E(book['name']),
                    f'{E(book["blurb"])} {C.count(total, "verse")} in {C.count(len(text), "chapter")}, as the source numbers them.',
                    display=f'<p class="cover-sa" lang="sa" style="--sa:{len(book["sa"])}">{E(book["sa"])}</p>', extra=notice() + parts)
    bands = ''
    for part in book['parts']:
        cells = ''.join('<li>' + site.link(depth, path(book, part, n), str(n), extra=f' aria-label="Chapter {n}"') + '</li>'
                        for n in range(1, part['chapters'] + 1))
        bands += C.band(f'{E(part["name"])} <span class="chapter-sa" lang="sa">{E(part["sa"])}</span>', f'<ol class="chapter-grid">{cells}</ol>',
                        ident=part['id'], note=C.count(part['chapters'], 'chapter') + '.')
    measured = ''.join(f'<p class="prose">{E(p)}</p>' for p in book.get('measured', []))
    source = C.band('Where the text comes from', f'{measured}<p class="prose">Copied from <a href="{E(book["home"])}" rel="noopener noreferrer">Sanskrit Wikisource</a> '
                    f'under <a href="{E(book["license_url"])}" rel="license noopener noreferrer">{E(book["license"])}</a>, the license of this copy too. Each chapter names '
                    'the page and the version it was copied from. Wiki markup, pictures, footnotes and outside links were left out; no letter was changed.</p>',
                    ident='source', cls='band-raised')
    nxt = C.where_next(site, depth, [
        (path(book, book['parts'][0], 1), f'{book["parts"][0]["name"]}, chapter 1', 'Start at the beginning'),
        ('scriptures/', 'Scriptures', 'The checked texts, each with a plain English meaning'),
        ('about/how-lines-are-checked/', 'How lines are checked', 'What a checked line has been through')])
    return page(site, path=here, title=[f'{book["name"]} in Sanskrit, not yet checked', f'{book["name"]}, not yet checked'],
                description=f'The {book["name"]} in Sanskrit, {C.count(len(text), "chapter")}, copied from Sanskrit Wikisource and not yet compared with a printed book.',
                body=cover + bands + source + nxt, styles=('cover', 'verse', 'reader', 'shelf'), section='scriptures/')


def _chapter(site, book, order, i, text):
    part, n = order[i]
    here, depth, ch = path(book, part, n), 3, text[part['id'], n]
    name = f'{part["name"]}, chapter {n}'
    link = f'https://sa.wikisource.org/w/index.php?oldid={ch["rev"]}'
    cover = C.cover(site, depth, [('scriptures/', 'Scriptures'), (path(book), book['name']), (here, name)], E(name),
                    f'{E(book["name"])}. {C.count(verses(ch), "verse")}, in Sanskrit only.',
                    extra=notice() + f'<p class="reader-note">Copied from <a href="{link}" rel="noopener noreferrer">this version of the page</a> on Sanskrit Wikisource '
                    f'({ch["date"]}), <a href="{E(book["license_url"])}" rel="license noopener noreferrer">{E(book["license"])}</a>.</p>')
    blocks = ''.join(f'<div class="rv"><div class="rv-sa">{C.sanskrit(chr(10).join(lines))}</div></div>' for _, _, lines in ch['blocks'])
    pager = ''
    for step, word in ((-1, 'Previous'), (1, 'Next')):
        if 0 <= i + step < len(order):
            p, k = order[i + step]
            pager += site.link(depth, path(book, p, k), f'<span class="pager-word">{word}</span><span class="pager-name">{E(p["name"])}, chapter {k}</span>',
                               cls=f'pager-{word.lower()}')
    body = (f'<section class="reader surface-page" data-show="sa" data-size="1" aria-labelledby="text-title"><div class="wrap thread-in">'
            f'<h2 class="vh" id="text-title">The text</h2><div class="rvs">{blocks}</div>'
            f'<nav class="pager" aria-label="Chapters">{pager}</nav></div></section>')
    return page(site, path=here, title=[f'{book["name"]}, {name}: Sanskrit, not yet checked', f'{book["name"]}, {name}', name],
                description=f'{book["name"]}, {name}, in Sanskrit: {C.count(verses(ch), "verse")} copied from Sanskrit Wikisource, not yet compared with a printed book.',
                body=cover + body, styles=('cover', 'verse', 'reader'), section='scriptures/')
