"""The texts of the library, in one fixed order. A text keeps its place and its pigment everywhere:
on covers, tags and charts. The texts, their order and every fact about them come from the registry,
docs/texts.json (tools/registry.py explains each field); adding a text is one record there plus its files.

`sa` is the text's own title in Devanagari, copied from where the repo attests it (never typed from
memory); a text without an attested title shows its English name alone. A collection we named ourselves (Krishna
Niti) is attested by its own README, which says the name is ours.

`lang` is the language its verses and title are written in, as an HTML language tag: 'sa' (Sanskrit) unless the
record says otherwise. The Dasbodh is Marathi ('mr'), added 2026-11-20; the site marks its text lang="mr".

A text the registry marks `released: false` is built only by build_site.py --preview (plan v2, 2026-11-21:
production never links to or exposes it). `TEXTS` lists the texts this build shows, `ALL` every text.
"""
import collections
import importlib.util
import os
import re

_spec = importlib.util.spec_from_file_location('registry', os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'registry.py'))
registry = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(registry)

RECORDS = registry.load()


def _row(r):
    """A registry record in the shape the pages read (`pig` for the pigment, `lang` only when not Sanskrit)."""
    row = {'id': r['id'], 'pig': r['pigment'], 'short': r['short'], 'sa': r['sa'], 'attested': r['attested'],
           'blurb': r['blurb'], 'unit': r['unit'], 'numbering': r['numbering']}
    if r['lang'] != 'sa':
        row['lang'] = r['lang']
    if r.get('part_of'):
        row['part_of'] = r['part_of']
    return row


ALL = [_row(r) for r in RECORDS]          # every text, released or not, in shelf order
BY_ID = {t['id']: t for t in ALL}
RELEASED = [r['id'] for r in RECORDS if r['released']]
TEXTS = [t for t in ALL if t['id'] in RELEASED]   # the texts this build shows; select() changes it in place
PREVIEW = [False]   # whether this is a preview build; select() sets it. Draft wording (docs/topic-intros.tsv) shows only there
SHELF = {r['id']: r['shelf'] for r in RECORDS}
# The texts this build shows on each shelf; select() changes them in place with TEXTS.
NITI = [tid for tid in RELEASED if SHELF[tid] == 'niti']
SCRIPTURES = [tid for tid in RELEASED if SHELF[tid] == 'scriptures']
# Short selections: a few passages each. They sit on the shelf after the others and share one quiet
# pigment (slate) until one grows into a text of its own.
SHORT = [tid for tid in RELEASED if SHELF[tid] == 'short']
IN_SENTENCE = {r['id']: r['in_sentence'] for r in RECORDS}
OWN_CHAPTERS = {r['id']: r['own_chapters'] for r in RECORDS if r.get('own_chapters')}
HEADED = {r['id'] for r in RECORDS if r.get('parts')}       # verses keyed by their full heading ('Rigveda 10.191.2')
PLUS_NUMBERS = {r['id'] for r in RECORDS if r.get('plus_numbers')}
HOME = {r['id']: r['url'] for r in RECORDS}     # each text's section and folder name on the site
NAV = [(r['id'], r['nav']) for r in RECORDS if r['nav']]
ICON = {r['id']: r['icon'] for r in RECORDS}
ALIASES = {r['id']: r['aliases'] for r in RECORDS}
EDITIONS = {r['id']: r['editions'] for r in RECORDS}   # each text's source editions, ids into docs/editions.json
FOLDER = {r['id']: r['folder'] for r in RECORDS}       # where each text's files and README live in the repo
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def introduction(text_id):
    """A text's hand-written introduction, from the `## Introduction` section of its README: (paragraphs, draft).
    The introduction is the quoted block (`> ` lines) under that heading, paragraphs split at a bare `>`; anything
    else in the section (a note on when it was written) stays in the README. `draft` is True while the heading still
    says it awaits approval ("## Introduction (draft ...)"). A text with no such section returns ([], False)."""
    path = os.path.join(ROOT, FOLDER[text_id], 'README.md')
    if not os.path.exists(path):
        return [], False
    paras, cur, draft, inside = [], [], False, False
    with open(path, encoding='utf-8') as f:
        for line in f:
            line = line.rstrip()
            if re.match(r'#{1,6} ', line):
                if inside:
                    break          # any heading ends the section, a ### subheading included
                inside = re.fullmatch(r'## introduction(?: \(.*\))?', line, re.I) is not None
                draft = inside and 'draft' in line.lower()
                continue
            if not inside:
                continue
            if line.strip() and not line.startswith('>'):
                if paras or cur:
                    break          # the block is over: a note or a second quote after it is not part of it
                continue           # a note before the block (when it was written) is skipped
            body = line[1:].strip() if line.startswith('>') else ''
            if body:
                cur.append(body)
            elif cur:              # a bare `>` or a blank line ends the paragraph
                paras.append(' '.join(cur))
                cur = []
    if cur:
        paras.append(' '.join(cur))
    return paras, draft


def select(preview=False, hold=()):
    """Which texts this build shows: the released ones, or every text in a preview build. `hold` treats the named
    texts as unreleased (tools/check_site.py's test of the release flag builds once without them and once in
    preview with them). Call it before the library is loaded: model.Library leaves out the verses of every text
    not shown."""
    TEXTS[:] = [t for t in ALL if preview or (t['id'] in RELEASED and t['id'] not in hold)]
    PREVIEW[0] = bool(preview)
    for shelf, ids in (('niti', NITI), ('scriptures', SCRIPTURES), ('short', SHORT)):
        ids[:] = [t['id'] for t in TEXTS if SHELF[t['id']] == shelf]


def joined(words):
    """Words joined for a sentence: 'A', 'A and B', 'A, B and C'."""
    words = list(words)
    return words[0] if len(words) == 1 else ', '.join(words[:-1]) + ' and ' + words[-1]


def shown():
    """The ids of the texts this build shows."""
    return {t['id'] for t in TEXTS}


def shows_release():
    """True when this build shows exactly the texts the registry releases: a public build. A preview build, or
    a test that holds a text back, shows another set (and lays out its own graph picture)."""
    return [t['id'] for t in TEXTS] == RELEASED


_WORDS = ['no', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve']


def word(n):
    """A small count in words, as the site's copy writes it."""
    return _WORDS[n] if n < len(_WORDS) else str(n)


def parts(text_id, n):
    """'18 chapters', '1 passage': a count of a text's parts in its own unit."""
    unit = BY_ID[text_id]['unit']
    return f'{n:,} {unit[:-1] if n == 1 else unit}'


LANGUAGES = {'sa': 'Sanskrit', 'mr': 'Marathi'}


def lang(text_id):
    """The HTML language tag of a text's verses and title: 'sa' unless its row names another."""
    return BY_ID[text_id].get('lang', 'sa')


def language(text_id):
    """The name of a text's language, as the site's copy writes it: 'Sanskrit', 'Marathi'."""
    return LANGUAGES[lang(text_id)]


def languages():
    """The library's languages in shelf order, joined for a sentence: 'Sanskrit and Marathi'."""
    return joined(dict.fromkeys(language(t['id']) for t in TEXTS))


def in_sanskrit():
    """The texts written in Sanskrit, in shelf order."""
    return [t['id'] for t in TEXTS if lang(t['id']) == 'sa']


def compared():
    """The texts large enough to compare in a chart of shares: every text but the short selections."""
    return [t['id'] for t in TEXTS if t['id'] not in SHORT]


def count_word():
    """How many texts the library holds, in words."""
    return word(len(TEXTS))
NITI_WORD = ('नीति', 'scriptures/niti/vidura-niti/README.md')   # the section's name in Devanagari, and where the repo attests it


# Devanagari written in the builder's own source, and a file of the repo that attests each word.
ATTESTED = [('इति', 'scriptures/niti/krishna-niti/karna-8-49-truth-and-falsehood.md'), ('क्रोध', 'docs/concepts/vocabulary.tsv'), NITI_WORD]


def check(lib):
    """Stops the build if a Devanagari title is not in the file that is said to attest it."""
    from .model import BuildError
    for word, where in ATTESTED:
        if word not in open(os.path.join(lib.root, where), encoding='utf-8').read():
            raise BuildError(f'texts.py: {word} is not in {where}')
    for t in TEXTS:
        if t.get('lang', 'sa') not in LANGUAGES:
            raise BuildError(f"texts.py: {t['id']} has a language the site cannot name: {t['lang']}")
        if t['sa'] and t['sa'] not in open(os.path.join(lib.root, t['attested']), encoding='utf-8').read():
            raise BuildError(f"texts.py: {t['sa']} is not in {t['attested']}")
        if f"t:{t['id']}" not in lib.nodes:
            raise BuildError(f"texts.py: unknown text {t['id']}")
    missing = registry.unsourced(RECORDS, registry.editions())
    if missing:
        raise BuildError(f'docs/texts.json: {", ".join(missing)} name no source edition, or one docs/editions.json does not list')
    from .icons import TEXT_MARKS
    for tid, name in ICON.items():
        if name and name not in TEXT_MARKS:
            raise BuildError(f'docs/texts.json: {tid} wears the mark {name!r}, which tools/sitegen/icons.py does not draw')


def section(text_id):
    return 'niti/' if text_id in NITI else 'scriptures/'


def stats(lib):
    """Per text: verses, files, verses fit for guidance, and verses by check status."""
    out = {t['id']: {'verses': 0, 'files': set(), 'guide': 0, 'status': collections.Counter()} for t in TEXTS}
    for v in lib.of_type('verse'):
        s = out[v['text']]
        s['verses'] += 1
        s['files'].add(v['file'])
        s['guide'] += bool(v['guide_ok'])
        s['status'][v['status']] += 1
    return out


def tag(text_id, label=None):
    """A text's name with its pigment beside it. The name is always written; the color only repeats it."""
    t = BY_ID[text_id]
    return f'<span class="text-tag"><span class="pig" data-pig="{t["pig"]}" aria-hidden="true"></span>{label or t["short"]}</span>'
