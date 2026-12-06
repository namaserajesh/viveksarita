"""Stories: old stories retold in our own words, one page each, built from docs/stories/<slug>.md.

Story of the day (Rajesh Namase, 2026-12-05: "Good idea"; the plan's nine questions answered by Rajesh Namase,
2026-12-06). A story is a sibling of a guide: written by hand, a few at a time, checked against the verses it rests on,
and read by the owner before its header says `released: true`. The plan is ~/.claude/plans/story-of-the-day.md
(outside the repository); its decisions are in the CHANGELOG and docs/DESIGN.md.

The file is a small header between two `---` lines, then three parts under fixed headings:

    ---
    title: The hunter and the silent sage
    description: One or two sentences for search results and the opening band (50 to 158 characters).
    source: Yoga Vasistha 6.1.124
    names: Vasistha, Rama
    verses: Yoga Vasistha 6.1.124.29; Yoga Vasistha 6.1.124.32
    areas: mind, moksha
    situations: s:L4:no-peace-inside
    topics: k:mauna, k:atmajnana
    care: none
    checked: claim map reviewed 2026-12-06
    released: false
    ---
    ## The story
    Paragraphs of our retelling, 300 to 600 words, no links, no verse typed in.

    ## The lines it rests on
    [[Yoga Vasistha 6.1.124.29]]

    [[Yoga Vasistha 6.1.124.32]]

    ## What it says to your life
    80 to 150 words said to the reader, with links to a listed [situation](s:...) or [topic](k:...).

Rules the builder holds a story to:

- `source` is one passage (a sarga, `Yoga Vasistha 6.1.124`); every card is a verse of it, checked against a second
  source or a print, under no caution label. A story line need not be fit for guidance: a story quotes what the hunter
  asked as readily as what the sage taught, and those lines carry `Guide: no` in their chapter files.
- Every sentence of "The story" is a row of the claim map beside the file, `docs/stories/<slug>.claims.tsv` (columns
  sentence, verses, support), whose verses lie inside the source. The map never ships; it is how a second reader
  checks that nothing was invented.
- `names` lists the characters the story may name (the text's own people); any other capitalized word mid-sentence
  must be a book's name. No living person is ever named.
- `care` is `none` or labels from tools/sitegen/caution.py, separated by "; ". A story with a care mark says so at its
  top and never takes a turn as the story of the day (Rajesh Namase, 2026-12-06). No age labels and no age filter.
- The story of the day (a band on the home page after "Read today") runs only once DAILY_MIN released stories have no
  care mark (Rajesh Namase, 2026-12-06). Below that the home page has no band, no link and no data file for it.

A story marked `released: false` is built only by build_site.py --preview, as an unreleased guide is.
"""
import hashlib
import os
import re
from html import escape as E

from . import guides
from .model import NO_AUTHOR, BuildError, PERSON, SENTENCE_START, _known, _titles, book_words, library_words, plain_problem

FOLDER = os.path.join('docs', 'stories')
SECTION = 'stories/'
NAME = 'Stories'
KEYS = ('title', 'description', 'source', 'names', 'verses', 'areas', 'situations', 'topics', 'care', 'checked', 'released')
PARTS = ('The story', 'The lines it rests on', 'What it says to your life')
STORY_WORDS = (300, 600)
LIFE_WORDS = (80, 150)
CARDS = (2, 4)
DAILY_MIN = 15                 # released stories with no care mark before the home page gets its daily story
CHECKED = guides.CHECKED
RUN = guides.RUN
LINK, CARD = guides.LINK, guides.CARD
# A sentence runs to its stop; text after the last stop is a sentence too, so the claim map covers every character told.
SENTENCE = re.compile(r'[^.?]+(?:[.?]+["”’)]*|$)')


# ------------------------------------------------------------------ reading the files

def files(root):
    folder = os.path.join(root, FOLDER)
    if not os.path.isdir(folder):
        return []
    return sorted(os.path.join(folder, n) for n in os.listdir(folder) if n.endswith('.md') and n != 'README.md')


def split_list(value, sep=','):
    return [x.strip() for x in value.split(sep) if x.strip()]


def parse(path, text=None):
    """One story file as a dict. Raises BuildError naming the file on any malformed line."""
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
    s = {'slug': slug, 'file': where, 'path': path, 'title': head['title'], 'description': head['description'],
         'source': head['source'], 'names': split_list(head['names']), 'verses': split_list(head['verses'], ';'),
         'areas': split_list(head['areas']), 'situations': split_list(head['situations']),
         'topics': split_list(head['topics']), 'checked': head['checked'], 'released': head['released'] == 'true',
         'care': [] if head['care'] == 'none' else split_list(head['care'], ';'), 'parts': []}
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
            blocks = []
            s['parts'].append((line[3:].strip(), blocks))
            continue
        if blocks is None:
            if line:
                raise BuildError(f'{where} line {n}: the body starts with "## {PARTS[0]}"')
            continue
        if not line:
            flush()
        elif CARD.fullmatch(line):
            flush()
            blocks.append(('verse', CARD.fullmatch(line).group(1).strip()))
        elif line.startswith('- '):
            flush()
            if blocks and blocks[-1][0] == 'ul':
                blocks[-1][1].append(line[2:].strip())
            else:
                blocks.append(('ul', [line[2:].strip()]))
        elif line.startswith(('#', '>', '|', '* ', '1.')) or CARD.search(line):
            raise BuildError(f'{where} line {n}: a story takes paragraphs, "- " lists and [[reference]] on a line of its own')
        else:
            para.append(line)
    if blocks is not None:
        flush()
    heads = tuple(h for h, _ in s['parts'])
    if heads != PARTS:
        raise BuildError(f'{where}: the parts are {", ".join(repr(p) for p in PARTS)}, in that order; found {heads}')
    story, lines, life = (b for _, b in s['parts'])
    if any(kind != 'p' for kind, _ in story):
        raise BuildError(f'{where}: "{PARTS[0]}" takes paragraphs only')
    if any(LINK.search(body) for _, body in story):
        raise BuildError(f'{where}: "{PARTS[0]}" takes no links; the library is linked from the last part')
    if any(kind != 'verse' for kind, _ in lines):
        raise BuildError(f'{where}: "{PARTS[1]}" takes [[reference]] cards only')
    if any(kind == 'verse' for kind, _ in life):
        raise BuildError(f'{where}: "{PARTS[2]}" takes no card; set every verse under "{PARTS[1]}"')
    return s


def read(root):
    return [parse(p) for p in files(root)]


def claims_path(s):
    return s['path'][:-3] + '.claims.tsv'


def read_claims(s):
    """The claim map beside a story: [(sentence, [verse numbers]), ...]."""
    path = claims_path(s)
    where = os.path.relpath(path, os.path.dirname(os.path.dirname(os.path.dirname(path))))
    if not os.path.isfile(path):
        raise BuildError(f'{s["file"]}: no claim map at {where}; every sentence of the story needs a row there')
    rows = []
    with open(path, encoding='utf-8') as f:
        for n, line in enumerate(f, 1):
            line = line.rstrip('\n')
            if not line or line.startswith('#'):
                continue
            cells = line.split('\t')
            if n == 1 or cells[0] == 'sentence':
                if cells != ['sentence', 'verses', 'support']:
                    raise BuildError(f'{where}: the first row names the columns sentence, verses, support')
                continue
            if len(cells) != 3 or not all(c.strip() for c in cells):
                raise BuildError(f'{where} line {n}: three filled cells, sentence, verses and support')
            refs = []
            for part in split_list(cells[1]):
                mm = re.fullmatch(r'(\d+(?:\.\d+)*)\.(\d+)(?:-(\d+))?', part)
                if not mm:
                    raise BuildError(f'{where} line {n}: verses as 6.1.124.29 or 6.1.124.29-31, comma separated')
                lo, hi = int(mm.group(2)), int(mm.group(3) or mm.group(2))
                refs += [f'{mm.group(1)}.{i}' for i in range(lo, hi + 1)]
            rows.append((cells[0].strip(), refs))
    return rows


def sentences(text):
    return [x.strip() for x in SENTENCE.findall(text) if x.strip()]


def label_text(text):
    return guides.label_text(text)


def part_words(blocks):
    out = []
    for kind, body in blocks:
        if kind == 'p':
            out.append(label_text(body))
        elif kind == 'ul':
            out.extend(label_text(x) for x in body)
    return out


def count(lines):
    return sum(len(re.findall(r"[A-Za-z0-9']+", s)) for s in lines)


def cards(s):
    return [body for _, blocks in s['parts'] for kind, body in blocks if kind == 'verse']


# ------------------------------------------------------------------ checking against the library

def verse_problem(v, source):
    """Why a verse node cannot stand on a story page, or ''."""
    if v is None:
        return 'is not a verse this build shows'
    if not v['label'].startswith(source + '.'):
        return f'is not a verse of the story\'s source, {source}'
    if v.get('flag'):
        return 'wears a caution label'
    if v['status'] not in CHECKED:
        return f'is {v["status"]}; a story quotes only lines checked against a second source or a print'
    return ''


def name_problem(text, titles, words, books, names):
    """Why `text` may name someone the story does not list, or ''. The guides' rule, with the story's own characters
    (its `names` header) allowed."""
    if NO_AUTHOR.search(text):
        return 'names a person who is not in the story'
    bare = text
    for t in titles:
        bare = bare.replace(t, 'the book')
    for hit in PERSON.finditer(bare):
        if hit.group(0) not in names:
            return f'names {hit.group(0)}, whom the header\'s names do not list'
    for m in re.finditer(r"[A-Za-z]+(?:'[A-Za-z]+)?", bare):
        word = re.sub(r"'s$", '', m.group(0))
        if not word[:1].isupper() or word in books or word in names:
            continue
        if SENTENCE_START.search(bare[:m.start()]) and _known(word.lower(), words):
            continue
        return f"'{word}' looks like a name the header's names do not list"
    return ''


def check(lib, s):
    """Stops the build on anything in a story the site does not allow. Returns the story with its nodes attached."""
    from . import caution, texts
    where = s['file']
    nodes = lib.nodes
    if not 10 <= len(s['title']) <= 60:
        raise BuildError(f'{where}: a title of 10 to 60 characters')
    if not 50 <= len(s['description']) <= 158:
        raise BuildError(f'{where}: a description of 50 to 158 characters')
    if not re.fullmatch(r'.+ \d+(?:\.\d+)*', s['source']):
        raise BuildError(f'{where}: source names one passage, such as "Yoga Vasistha 6.1.124"')
    areas = {a['id'] for a in lib.areas}
    if not s['areas'] or any(a not in areas for a in s['areas']):
        raise BuildError(f'{where}: areas are ids from docs/areas.tsv ({", ".join(sorted(areas))})')
    for sid in s['situations']:
        if nodes.get(sid, {}).get('type') != 'situation':
            raise BuildError(f'{where}: unknown situation {sid}')
    for kid in s['topics']:
        if nodes.get(kid, {}).get('type') != 'concept':
            raise BuildError(f'{where}: unknown topic {kid}')
    for label in s['care']:
        if label not in caution.KNOWN:
            raise BuildError(f'{where}: care label {label!r} is not one of tools/sitegen/caution.py\'s labels')
    if not s['checked'].strip():
        raise BuildError(f'{where}: checked says how the claim map was reviewed, and when')
    verses = []
    for ref in s['verses']:
        v = nodes.get('v:' + ref)
        problem = verse_problem(v if v and v['type'] == 'verse' else None, s['source'])
        if problem:
            raise BuildError(f'{where}: {ref} {problem}')
        verses.append(v)
    if cards(s) != s['verses']:
        raise BuildError(f'{where}: the header lists the verses {s["verses"]}, and the body sets {cards(s)}; '
                         'list each [[reference]] once, in the order the cards appear')
    if not CARDS[0] <= len(verses) <= CARDS[1]:
        raise BuildError(f'{where}: a story sets {CARDS[0]} to {CARDS[1]} verse cards')
    story, _, life = (b for _, b in s['parts'])
    told, said = part_words(story), part_words(life)
    for (lo, hi), lines, what in ((STORY_WORDS, told, PARTS[0]), (LIFE_WORDS, said, PARTS[2])):
        n = count(lines)
        if not lo <= n <= hi:
            raise BuildError(f'{where}: "{what}" has {n} words; it takes {lo} to {hi}')
    # Our words: plain speech, no one named but the story's own characters, no stock phrase, no "not X, but Y".
    lines = [s['title'], s['description']] + told + said
    titles, books = _titles(texts.RECORDS), book_words(texts.RECORDS)
    words = library_words(nodes, *lines)
    names = set(s['names'])
    for line in lines:
        problem = plain_problem(line) or name_problem(line, titles, words, books, names)
        if problem:
            raise BuildError(f'{where}: {problem}: {line[:80]!r}')
        for rx, what in ((guides.STOCK, 'a stock phrase'), (guides.NOT_BUT, 'a "not X, but Y" turn; say Y')):
            hit = rx.search(line)
            if hit:
                raise BuildError(f'{where}: {what} ({hit.group(0)!r})')
    flat = ' '.join(re.findall(r"[a-z']+", ' '.join(lines).lower().replace('’', "'")))
    for v in verses:
        mine = re.findall(r"[a-z']+", v['en'].lower().replace('’', "'"))
        for i in range(len(mine) - RUN + 1):
            run = ' '.join(mine[i:i + RUN])
            if f' {run} ' in f' {flat} ':
                raise BuildError(f'{where}: types in {RUN} words of the meaning of {v["label"]} ({run!r}); the card sets it')
    # The claim map: every sentence of the story is a row, and every row rests on verses of the source.
    rows = read_claims(s)
    mapped = {sentence for sentence, _ in rows}
    prefix = s['source'].rsplit(' ', 1)[1] + '.'
    for sentence, refs in rows:
        for r in refs:
            if not r.startswith(prefix):
                raise BuildError(f'{where}: the claim map cites {r}, outside the source {s["source"]}')
    for para in told:
        for sentence in sentences(para):
            if sentence not in mapped:
                raise BuildError(f'{where}: the sentence {sentence[:70]!r} has no row in the claim map')
    # Links in the last part: only to a situation or topic the header lists.
    for kind, body in life:
        for item in (body if kind == 'ul' else [body]):
            for label, target in LINK.findall(item):
                if not ((target.startswith('s:') and target in s['situations']) or (target.startswith('k:') and target in s['topics'])):
                    raise BuildError(f'{where}: the link [{label}]({target}) points at nothing the header names')
    return {**s, 'nodes': verses}


SHOWN = []


def load(lib, preview=False):
    """Reads and checks every story (released or not, so a bad draft fails every build), then keeps those this build
    shows: the released ones, or all of them in a preview build."""
    every = [check(lib, s) for s in read(lib.root)]
    SHOWN[:] = [s for s in every if preview or s['released']]
    return SHOWN


def path(s):
    return f'{SECTION}{s["slug"]}/'


def daily(minimum=DAILY_MIN):
    """The stories that take turns as the story of the day: released ones with no care mark, in a fixed order set by
    a hash of each slug, so every build gives the same round. Empty below `minimum` (decision 4)."""
    pool = sorted((s for s in SHOWN if s['released'] and not s['care']),
                  key=lambda s: hashlib.sha256(s['slug'].encode('utf-8')).hexdigest())
    return pool if len(pool) >= minimum else []


def about(node_id):
    return [s for s in SHOWN if node_id in s['situations'] or node_id in s['topics']]


def links_line(site, depth, node_id, cls):
    """One quiet line naming the stories on this situation or topic, or ''."""
    mine = about(node_id)
    if not mine:
        return ''
    return (f'<p class="{cls}">A story on this: '
            + '; '.join(site.link(depth, path(s), E(s['title'])) for s in mine) + '</p>')


# ------------------------------------------------------------------ pages

def care_line(s):
    if not s['care']:
        return ''
    return f'<p class="story-care"><strong>Read with care.</strong> {E("; ".join(s["care"]))}.</p>'


def area_names(lib, s):
    by = {a['id']: a['name'] for a in lib.areas}
    return [by[a] for a in s['areas']]


def card(site, depth, v):
    """A cited verse as the card a guide sets: the reference, our meaning, the names it keeps, the original as stored,
    how it was checked and its actions. Never typed into the story file."""
    from . import components as C
    from . import texts, urls
    t = texts.BY_ID[v['text']]
    return (f'<figure class="quote guide-quote story-quote"><figcaption class="quote-by"><span class="pig" data-pig="{t["pig"]}" aria-hidden="true"></span>'
            f'{site.link(depth, urls.verse(v), E(C.reference(site.lib, v)))}</figcaption>'
            f'<blockquote class="quote-en">“{C.tail(v["en"])}</blockquote>{C.gloss(site.lib, v)}{C.verse_text(v)}'
            + C.actions(site, depth, v) + '</figure>')


def page(site, slug):
    from . import components as C
    from . import urls
    from .layout import page as shell
    lib = site.lib
    s = next(x for x in SHOWN if x['slug'] == slug)
    here, depth = path(s), 2
    chip = f'<p class="story-meta"><span class="story-source">{E(s["source"])}</span>{care_line(s)}</p>'
    cover = C.cover(site, depth, [(SECTION, NAME), (here, s['title'])], E(s['title']), E(s['description']), extra=chip)
    by_ref = {v['label']: v for v in s['nodes']}
    bands = []
    for i, (heading, blocks) in enumerate(s['parts']):
        body = ''
        for kind, x in blocks:
            if kind == 'p':
                body += f'<p class="prose">{guides._inline(site, depth, s, x)}</p>'
            elif kind == 'ul':
                body += '<ul class="guide-list">' + ''.join(f'<li>{guides._inline(site, depth, s, item)}</li>' for item in x) + '</ul>'
            else:
                body += card(site, depth, by_ref[x])
        note = 'Each line is set from the library’s own record, with how it was checked.' if i == 1 else ''
        bands.append(C.band(E(heading), f'<div class="guide-body story-body">{body}</div>', ident=f'part-{i + 1}', note=note))
    sits = ''.join(f'<li>{site.link(depth, urls.situation(lib, lib.nodes[x]), E(lib.nodes[x]["label"]))}</li>' for x in s['situations'])
    tops = ''.join(f'<li>{site.link(depth, urls.topic(lib, k), E(lib.nodes[k]["label"]))}</li>' for k in s['topics'])
    chapter = urls.chapter(s['nodes'][0])
    chaps = f'<li>{site.link(depth, chapter, E("The chapter these lines come from"))}</li>'
    cols = [('Situations', sits), ('Topics', tops), ('In the book', chaps)]
    source = C.band('In the library', '<div class="guide-from">' + ''.join(
        f'<div><h3>{h}</h3><ul>{items}</ul></div>' for h, items in cols if items) + '</div>', ident='from', cls='band-raised',
        note='The story is retold in our own words; every sentence rests on the verses of its chapter.')
    links = [(SECTION, 'All stories', 'More old stories, retold')]
    if s['situations']:
        first = lib.nodes[s['situations'][0]]
        links.append((urls.situation(lib, first), first['label'], 'The situation this story speaks to'))
    links.append(('', 'Ask', 'Say what weighs on you in your own words'))
    return shell(site, path=here, title=s['title'], description=s['description'],
                 body=cover + ''.join(bands) + source + C.where_next(site, depth, links[:3]),
                 styles=('cover', 'shelf', 'verse', 'guide'), section=None)


def index(site):
    from . import components as C
    from .layout import page as shell
    depth = 1
    lede = 'Old stories retold in plain words, each with the verses it rests on and what it says to a life today.'
    cover = C.cover(site, depth, [(SECTION, NAME)], NAME, lede)
    tiles = ''.join(C.tile(site, depth, path(s), E(s['title']), E(s['description']),
                           counts=[E(s['source']), E(', '.join(area_names(site.lib, s)))]
                           + (['Read with care'] if s['care'] else []))
                    for s in SHOWN)
    listed = C.band('All stories', f'<ul class="tiles">{tiles}</ul>', ident='all-stories')
    nxt = C.where_next(site, depth, [('life/', 'Life areas', 'Every situation, with its advice and verses'),
                                     ('scriptures/', 'The texts', 'Read the books the stories come from'),
                                     ('', 'Ask', 'Say what weighs on you in your own words')])
    return shell(site, path=SECTION, title=['Stories: old Indian stories, retold', NAME],
                 description='Old Indian stories retold in plain words, each with the verses it rests on, checked against '
                             'a print, and what it says to a life today.',
                 body=cover + listed + nxt, styles=('cover', 'shelf', 'guide'), section=None)


def story_card(site, depth, s):
    """The home page's card for one story: an article whose heading holds the link, the source, the teaser and a
    "Read the story" link with the title in its accessible name."""
    more = 'Read the story<span class="vh">: ' + E(s['title']) + '</span>'
    return (f'<article class="story-card"><p class="story-source">{E(s["source"])}</p>'
            f'<h3>{site.link(depth, path(s), E(s["title"]))}</h3><p class="story-teaser">{E(s["description"])}</p>'
            f'<footer>{site.link(depth, path(s), more, cls="btn btn-quiet")}</footer></article>')


def home_band(site):
    """The band after "Read today": the first story of the round, which the home script swaps for the reader's day.
    Empty (no band, no link) while fewer than DAILY_MIN released stories have no care mark."""
    round_ = daily()
    if not round_:
        return ''
    return ('<section class="home-band surface-page story-today" id="story" aria-labelledby="story-title" '
            f'data-days="{len(round_)}"><div class="wrap"><div class="band-head"><h2 class="band-title" id="story-title">A story for today</h2>'
            f'{site.link(0, SECTION, "All stories", cls="card-link")}</div>{story_card(site, 0, round_[0])}</div></section>')


def days(site):
    """One small file per story of the round, for the home script; none while the band is hidden."""
    return {f'assets/data/story-days/{i}.html': story_card(site, 0, s) for i, s in enumerate(daily())}


def pages(lib):
    if not SHOWN:
        return {}
    out = {SECTION: index}
    for s in SHOWN:
        out[path(s)] = lambda site, slug=s['slug']: page(site, slug)
    return out
