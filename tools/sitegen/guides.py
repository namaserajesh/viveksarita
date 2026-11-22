"""Guides: hand-written articles, one common issue each, built from docs/guides/<slug>.md.

Rajesh Namase, 2026-11-16: "over the period for common issues we should create blog posts. One issue = one blog post
with detailed explanation." Plan v2 section 7.2 calls them the editorial knowledge layer: written and reviewed a few
at a time, linking situations, topics and chapters, never generated in bulk. Each one is checked against its verses by
a second reader and read by the owner before its header says `released: true`.

The file is a small header between two `---` lines, then the body:

    ---
    title: When you tried your best and still failed
    description: One or two sentences for search results and the opening band (50 to 158 characters).
    situations: s:L2:failed-despite-trying-my-best, s:L2:losing-heart-after-setbacks
    topics: k:udyama, k:samatva
    verses: Krishna Niti 5.91.6; Gita 2.48
    released: false
    ---
    ## A heading
    A paragraph, with a link to a [situation](s:L2:failed-despite-trying-my-best), a [topic](k:udyama),
    a [verse in its chapter](v:Gita 2.48) or [the chapter itself](ch:Gita 2.48), and *a stressed word*.

    [[Gita 2.48]]

    - A list item.

`[[reference]]` on a line of its own sets that verse as a card: its original as stored, our meaning, the names it
keeps, how it was checked and its actions, all read from the library's own data. No original and no meaning is ever
typed into an article, and the builder refuses a run of eight words from a cited verse's meaning. Every verse a guide
cites must be fit for guidance, checked against a second source or a print, and under no caution label; the header
lists them in the order the cards appear.

A guide the header marks `released: false` is built only by build_site.py --preview, as an unreleased text is: the
public build has no page for it, no link to it and no word of it. The section's index exists only while some guide is
shown, so a public build with no released guide has no `guides/` at all.
"""
import os
import re
from html import escape as E

from .model import BuildError, book_words, library_words, name_problem, plain_problem, _titles

FOLDER = os.path.join('docs', 'guides')
SECTION = 'guides/'
NAME = 'Guides'
WORDS = (900, 1400)            # the prose of one guide, verse cards not counted
CHECKED = ('witness-checked', 'print-checked')
KEYS = ('title', 'description', 'situations', 'topics', 'verses', 'released')
# Stock phrases a reader recognizes as filler (the estate's writing rules); refused in any case.
STOCK = re.compile(r"\b(delve|delving|tapestry|navigat\w* the complexit\w*|fast-paced world|in today's world|embark\w* on a journey|"
                   r"testament to|unlock\w* (?:the|your) (?:power|potential)|game.changer|it is important to note|in conclusion)\b", re.I)
# "not X, but Y" and "isn't X, it's Y": say Y.
NOT_BUT = re.compile(r"\b(?:not|never|no longer)\b[^.;:?]{1,60},\s+but\b|\b(?:isn't|is not|wasn't|was not)\b[^.;:?]{1,60},\s+(?:it's|it is)\b", re.I)
LINK = re.compile(r'\[([^\]]+)\]\(([^)\s][^)\n]*?)\)')   # a verse reference holds a space (v:Gita 2.47)
CARD = re.compile(r'\[\[([^\]]+)\]\]')
RUN = 8                        # words in a row from a cited verse's meaning that count as typing it in


# ------------------------------------------------------------------ reading the files (no library needed)

def files(root):
    folder = os.path.join(root, FOLDER)
    if not os.path.isdir(folder):
        return []
    return sorted(os.path.join(folder, n) for n in os.listdir(folder) if n.endswith('.md') and n != 'README.md')


def parse(path, text=None):
    """One guide file as a dict: the header's fields, `slug` (the file's name), `released` (a bool), `verses` (the
    references, in order), and `parts`: [(heading, [block, ...])], a block being ('p', text), ('ul', [items]) or
    ('verse', reference). Raises BuildError naming the file on any malformed line."""
    name = os.path.basename(path)
    where = f'{FOLDER}/{name}'
    if text is None:
        with open(path, encoding='utf-8') as f:
            text = f.read()
    slug = name[:-3]
    if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', slug):
        raise BuildError(f'{where}: the file name is the address; use lower-case words joined by hyphens')
    m = re.match(r'---\n(.*?)\n---\n(.*)\Z', text, re.S)
    if not m:
        raise BuildError(f'{where}: starts with a header between two lines of ---')
    head = {}
    for line in m.group(1).split('\n'):
        key, sep, value = line.partition(':')
        key, value = key.strip(), value.strip()
        if not sep or key not in KEYS:
            raise BuildError(f'{where}: header line {line!r}; the keys are {", ".join(KEYS)}')
        if key in head:
            raise BuildError(f'{where}: {key} given twice')
        head[key] = value
    missing = [k for k in KEYS if k not in head]
    if missing:
        raise BuildError(f'{where}: the header lacks {", ".join(missing)}')
    if head['released'] not in ('true', 'false'):
        raise BuildError(f'{where}: released is true or false')
    g = {'slug': slug, 'file': where, 'title': head['title'], 'description': head['description'],
         'released': head['released'] == 'true',
         'situations': [x.strip() for x in head['situations'].split(',') if x.strip()],
         'topics': [x.strip() for x in head['topics'].split(',') if x.strip()],
         'verses': [x.strip() for x in head['verses'].split(';') if x.strip()], 'parts': []}
    blocks, para = None, []

    def flush():
        if para:
            blocks.append(('p', ' '.join(para)))
            para.clear()
    for n, raw in enumerate(m.group(2).split('\n'), start=text[:m.start(2)].count('\n') + 1):
        line = raw.strip()
        if line.startswith('## '):
            if blocks is not None:
                flush()
            if LINK.search(line) or CARD.search(line):
                raise BuildError(f'{where} line {n}: a heading takes plain words, no link or [[reference]]')
            blocks = []
            g['parts'].append((line[3:].strip(), blocks))
            continue
        if blocks is None:
            if line:
                raise BuildError(f'{where} line {n}: the body starts with a "## " heading; every part of a guide has one')
            continue
        if not line:
            flush()
        elif CARD.fullmatch(line):
            flush()
            blocks.append(('verse', CARD.fullmatch(line).group(1).strip()))
        elif line.startswith('- '):
            if CARD.search(line):
                raise BuildError(f'{where} line {n}: a [[reference]] goes on a line of its own, never in a list item')
            flush()
            if blocks and blocks[-1][0] == 'ul':
                blocks[-1][1].append(line[2:].strip())
            else:
                blocks.append(('ul', [line[2:].strip()]))
        elif line.startswith(('#', '>', '|', '* ', '1.')) or CARD.search(line):
            raise BuildError(f'{where} line {n}: a guide takes paragraphs, "## " headings, "- " lists and [[reference]] '
                             'on a line of its own, nothing else')
        else:
            para.append(line)
    if blocks is not None:
        flush()
    if not g['parts'] or any(not b for _, b in g['parts']):
        raise BuildError(f'{where}: every "## " heading needs something under it')
    return g


def read(root):
    """Every guide file, parsed, released or not."""
    return [parse(p) for p in files(root)]


def label_text(text):
    """A block's words as a reader sees them: a link's label in place of the link, the stress marks taken off."""
    return LINK.sub(r'\1', text).replace('*', '')


def prose(g):
    """Every line of our own words in a guide, as read: headings, paragraphs and list items."""
    out = []
    for heading, blocks in g['parts']:
        out.append(heading)
        for kind, body in blocks:
            if kind == 'p':
                out.append(label_text(body))
            elif kind == 'ul':
                out.extend(label_text(x) for x in body)
    return out


def word_count(g):
    return sum(len(re.findall(r"[A-Za-z0-9']+", s)) for s in prose(g))


def cards(g):
    return [body for _, blocks in g['parts'] for kind, body in blocks if kind == 'verse']


# ------------------------------------------------------------------ checking against the library

def verse_problem(v):
    """Why a verse node cannot stand in a guide, or ''."""
    if v is None:
        return 'is not a verse this build shows'
    if not v.get('guide_ok'):
        return 'is not fit for guidance'
    if v.get('flag'):
        return 'wears a caution label'
    if v['status'] not in CHECKED:
        return f'is {v["status"]}; a guide quotes only lines checked against a second source or a print'
    return ''


def check(lib, g):
    """Stops the build on anything in a guide the site does not allow. Returns the guide with its nodes attached."""
    where = g['file']
    nodes = lib.nodes
    if not 10 <= len(g['title']) <= 60:
        raise BuildError(f'{where}: a title of 10 to 60 characters')
    if not 50 <= len(g['description']) <= 158:
        raise BuildError(f'{where}: a description of 50 to 158 characters')
    for sid in g['situations']:
        if nodes.get(sid, {}).get('type') != 'situation':
            raise BuildError(f'{where}: unknown situation {sid}')
    for kid in g['topics']:
        if nodes.get(kid, {}).get('type') != 'concept':
            raise BuildError(f'{where}: unknown topic {kid}')
    if not g['situations']:
        raise BuildError(f'{where}: a guide answers at least one situation')
    verses = []
    for ref in g['verses']:
        v = nodes.get('v:' + ref)
        problem = verse_problem(v if v and v['type'] == 'verse' else None)
        if problem:
            raise BuildError(f'{where}: {ref} {problem}')
        verses.append(v)
    if cards(g) != g['verses']:
        raise BuildError(f'{where}: the header lists the verses {g["verses"]}, and the body sets {cards(g)}; '
                         'list each [[reference]] once, in the order the cards appear')
    # Our words: plain speech, no person named, no stock phrase, no "not X, but Y".
    from . import texts
    lines = [g['title'], g['description']] + prose(g)
    titles, books = _titles(texts.RECORDS), book_words(texts.RECORDS)
    words = library_words(nodes, *lines)
    for s in lines:
        problem = plain_problem(s) or name_problem(s, titles, words, books)
        if problem:
            raise BuildError(f'{where}: {problem}: {s[:80]!r}')
        for rx, what in ((STOCK, 'a stock phrase'), (NOT_BUT, 'a "not X, but Y" turn; say Y')):
            hit = rx.search(s)
            if hit:
                raise BuildError(f'{where}: {what} ({hit.group(0)!r})')
    # No meaning typed in: a run of RUN words from a cited verse's meaning is refused.
    said = ' '.join(re.findall(r"[a-z']+", ' '.join(lines).lower().replace('\u2019', "'")))
    for v in verses:
        mine = re.findall(r"[a-z']+", v['en'].lower())
        for i in range(len(mine) - RUN + 1):
            run = ' '.join(mine[i:i + RUN])
            if f' {run} ' in f' {said} ':
                raise BuildError(f'{where}: types in {RUN} words of the meaning of {v["label"]} ({run!r}); set the verse with [[{v["label"]}]]')
    # Links: each to a node the guide's header names (a verse it cites, a situation or topic it lists), or a chapter.
    for _, blocks in g['parts']:
        for kind, body in blocks:
            for item in (body if kind == 'ul' else [body] if kind == 'p' else []):
                for label, target in LINK.findall(item):
                    kind_, _, ref = target.partition(':')
                    ok = ((kind_ == 's' and target in g['situations']) or (kind_ == 'k' and target in g['topics'])
                          or (kind_ == 'v' and ref in g['verses'])
                          or (kind_ == 'ch' and nodes.get('v:' + ref, {}).get('type') == 'verse'))
                    if not ok:
                        raise BuildError(f'{where}: the link [{label}]({target}) points at nothing the header names '
                                         '(s: a listed situation, k: a listed topic, v: a cited verse, ch: a verse whose chapter to open)')
    n = word_count(g)
    if not WORDS[0] <= n <= WORDS[1]:
        raise BuildError(f'{where}: {n} words; a guide is {WORDS[0]:,} to {WORDS[1]:,} (verse cards not counted)')
    return {**g, 'nodes': verses}


SHOWN = []   # the guides this build shows, in file order; load() fills it


def load(lib, preview=False, hold=()):
    """Reads and checks every guide (released or not, so a bad draft fails every build), then keeps those this build
    shows: the released ones, or all of them in a preview build, less any held back (check_site's test of the flag)."""
    every = [check(lib, g) for g in read(lib.root)]
    unknown = sorted(set(hold) - {g['slug'] for g in every})
    if unknown:
        raise BuildError(f'--hold-guide names a guide docs/guides/ does not have: {unknown}')
    SHOWN[:] = [g for g in every if (preview or g['released']) and g['slug'] not in hold]
    return SHOWN


def path(g):
    return f'{SECTION}{g["slug"]}/'


def about(node_id):
    """The guides this build shows that answer a situation or take up a topic, for a link from its page."""
    return [g for g in SHOWN if node_id in g['situations'] or node_id in g['topics']]


def links_line(site, depth, node_id, cls):
    """One quiet line naming the guides on this situation or topic, or ''."""
    mine = about(node_id)
    if not mine:
        return ''
    return (f'<p class="{cls}">A longer read: '
            + '; '.join(site.link(depth, path(g), E(g['title'])) for g in mine) + '</p>')


# ------------------------------------------------------------------ pages

def _inline(site, depth, g, text):
    """A line of a guide as HTML: escaped, its links resolved to the pages they name, its stressed words in italics."""
    from . import urls
    lib = site.lib
    out, last = [], 0
    for m in LINK.finditer(text):
        out.append(E(text[last:m.start()]))
        label, target = m.group(1), m.group(2)
        kind, _, ref = target.partition(':')
        if kind == 's':
            where = urls.situation(lib, lib.nodes[target])
        elif kind == 'k':
            where = urls.topic(lib, target)
        elif kind == 'v':
            where = urls.verse(lib.nodes['v:' + ref])
        else:
            where = urls.chapter(lib.nodes['v:' + ref])
        out.append(site.link(depth, where, E(label)))
        last = m.end()
    out.append(E(text[last:]))
    return re.sub(r'(?<![\w*])\*([^*]+)\*(?![\w*])', r'<i>\1</i>', ''.join(out))


def card(site, depth, v):
    """A cited verse as a card, the shape an answer quotes a line in: the reference to its place in its chapter, our
    meaning, the names it keeps, the original as stored, then how it was checked and its actions."""
    from . import components as C
    from . import texts, urls
    if verse_problem(v):
        raise BuildError(f'{v["id"]} {verse_problem(v)} and cannot stand in a guide')
    t = texts.BY_ID[v['text']]
    return (f'<figure class="quote guide-quote"><figcaption class="quote-by"><span class="pig" data-pig="{t["pig"]}" aria-hidden="true"></span>'
            f'{site.link(depth, urls.verse(v), E(C.reference(site.lib, v)))}</figcaption>'
            f'<blockquote class="quote-en">“{C.tail(v["en"])}</blockquote>{C.gloss(site.lib, v)}{C.verse_text(v)}'
            + C.actions(site, depth, v) + '</figure>')


def page(site, slug):
    from . import chapters as titles_of
    from . import components as C
    from . import texts, urls
    from .layout import page as shell
    lib = site.lib
    g = next(x for x in SHOWN if x['slug'] == slug)
    here, depth = path(g), 2
    cover = C.cover(site, depth, [(SECTION, NAME), (here, g['title'])], E(g['title']), E(g['description']))
    by_ref = {v['label']: v for v in g['nodes']}
    bands = []
    for i, (heading, blocks) in enumerate(g['parts']):
        body = ''
        for kind, x in blocks:
            if kind == 'p':
                body += f'<p class="prose">{_inline(site, depth, g, x)}</p>'
            elif kind == 'ul':
                body += '<ul class="guide-list">' + ''.join(f'<li>{_inline(site, depth, g, item)}</li>' for item in x) + '</ul>'
            else:
                body += card(site, depth, by_ref[x])
        bands.append(C.band(E(heading), f'<div class="guide-body">{body}</div>', ident=f'part-{i + 1}'))
    # Where the guide comes from in the library: its situations, its topics and the chapters it quotes.
    sits = ''.join(f'<li>{site.link(depth, urls.situation(lib, lib.nodes[s]), E(lib.nodes[s]["label"]))}</li>' for s in g['situations'])
    tops = ''.join(f'<li>{site.link(depth, urls.topic(lib, k), E(lib.nodes[k]["label"]))}</li>' for k in g['topics'])
    chapters = {}
    for v in g['nodes']:
        name, book = titles_of.title(lib, v['file'])['name'], lib.nodes['t:' + v['text']]['label'].replace(' selection', '')
        # a passage named for its subject ("Why try for peace") is said with its book, so the list says where it is
        # (a text whose verses carry their own book's name, the Vedic selection, already says it)
        plain = name.startswith(book) or book.split()[0] in name or v['text'] in texts.HEADED
        chapters.setdefault(urls.chapter(v), name if plain else f'{book}: {name}')
    chaps = ''.join(f'<li>{site.link(depth, p, E(label))}</li>' for p, label in chapters.items())
    cols = [('Situations', sits), ('Topics', tops), ('Chapters quoted', chaps)]
    source = C.band('In the library', '<div class="guide-from">' + ''.join(
        f'<div><h3>{h}</h3><ul>{items}</ul></div>' for h, items in cols if items) + '</div>', ident='from', cls='band-raised',
        note='Every verse above is set from the library’s own record, with how it was checked. These pages hold the advice and the lines it rests on.')
    first = lib.nodes[g['situations'][0]]
    links = [(urls.situation(lib, first), first['label'], 'The situation this guide answers, in short')]
    if g['topics']:
        links.append((urls.topic(lib, g['topics'][0]), lib.nodes[g['topics'][0]]['label'], 'Every line on this topic'))
    links.append(('', 'Ask', 'Say what weighs on you in your own words'))
    return shell(site, path=here, title=g['title'], description=g['description'],
                 body=cover + ''.join(bands) + source + C.where_next(site, depth, links[:3]),
                 styles=('cover', 'shelf', 'verse', 'guide'), section=None)


def index(site):
    from . import components as C
    from .layout import page as shell
    depth = 1
    cover = C.cover(site, depth, [(SECTION, NAME)], NAME,
                    'Longer reads on common troubles, one trouble each. Each is written by hand and checked against the verses it quotes.')
    tiles = ''.join(C.tile(site, depth, path(g), E(g['title']), E(g['description'])) for g in SHOWN)
    listed = C.band('All guides', f'<ul class="tiles">{tiles}</ul>', ident='all-guides')
    nxt = C.where_next(site, depth, [('life/', 'Life areas', 'Every situation, with its advice and verses'),
                                     ('topics/', 'Topics A to Z', 'Find a verse by what it is about'),
                                     ('', 'Ask', 'Say what weighs on you in your own words')])
    return shell(site, path=SECTION, title=['Guides: longer reads on common troubles', NAME],
                 description='Longer reads on common troubles, each written by hand and checked against the verses it quotes, '
                             'with the original and a plain meaning.',
                 body=cover + listed + nxt, styles=('cover', 'shelf', 'guide'), section=None)


def pages(lib):
    """The guide pages this build writes, as {folder address: builder}; none while no guide is shown."""
    if not SHOWN:
        return {}
    out = {SECTION: index}
    for g in SHOWN:
        out[path(g)] = lambda s, slug=g['slug']: page(s, slug)
    return out
