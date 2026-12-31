"""Checks the built site (run after tools/build_site.py):

    python3 -I -B tools/check_site.py            check _site/
    python3 -I -B tools/check_site.py --strict   also fail on links to pages not built yet

Every internal link and anchor resolves; every verse has exactly one anchor; each page has one h1, a
title of its own and a description of its own, and is reached from the home page by plain links (no orphan); a
build with a public address passes the technical SEO gate (seo_gate: self-canonicals, a sitemap of exactly the
indexable pages with real lastmod dates, a not-found page marked noindex, breadcrumb data that matches the visible
breadcrumbs and no other structured data) and is the same bytes when built twice; every image has width, height and alt; no line unfit for guidance is on a leaf, in the Ask data, able to
stand at the center of a connection map or on a ladder among answers; the addresses in the data files resolve;
nothing a reader types can be sent anywhere (no named text field, no form action); no garbled text; the crisis
reply's comforting lines reach the page only approved and reviewed, and the build refuses a bad table;
every TSV the site, graph and layout builders read row by row (all but the concept tags and the Ask lexicon) refuses
a row with the wrong number of columns;
the answer service's pack carries the site's build id, holds only lines fit for guidance and names each
by its place in ask.json; a second build equals _site byte for byte and leaves service/ as it is; the preview
build's links resolve; a text, a guide or a draft common claim marked unreleased, or a verse headline marked draft, reaches only the preview build, and a guide cites only
lines fit for guidance and checked, set from the library's data; and the build manifest lists
every file with its sha256 while its audit finds no verse without a base edition and no broken relationship; the
social kit's gates hold on fixed cases and no week's manifest names anyone behind the site. It reads the built files and
does not run the scripts. Standard library only.
"""
import collections
import filecmp
import importlib.util
import json
import os
import posixpath
import re
import subprocess
import sys
import tempfile
from html import unescape
from urllib.parse import urljoin

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import check_shelf  # noqa: E402 -- tools/ goes on sys.path above
from sitegen import audit  # noqa: E402
from sitegen import caution  # noqa: E402
from sitegen import components as C  # noqa: E402
from sitegen import guides  # noqa: E402
from sitegen import stories  # noqa: E402 -- imported after the sys.path insert above, which -I needs
from sitegen import indexes  # noqa: E402
from sitegen import pages_graph  # noqa: E402
from sitegen import pages_life  # noqa: E402
from sitegen import paths, plans  # noqa: E402 -- imported after the sys.path insert above, which -I needs
from sitegen import release  # noqa: E402 -- imported after the sys.path insert above, which -I needs
from sitegen import textfacts  # noqa: E402 -- imported after the sys.path insert above, which -I needs
from sitegen import textgraph  # noqa: E402
from sitegen import texts  # noqa: E402
from sitegen import urls  # noqa: E402
from sitegen.model import NO_AUTHOR, WHOLE_TEXTS, BuildError, Library, read_area_guide, read_area_openings, read_theme_openings, read_topic_intros, tsv_rows  # noqa: E402 -- tools/ goes on sys.path above, so this import must follow it

SITE = os.path.join(ROOT, '_site')
MAX_PAGE = 900_000      # bytes of HTML; the longest chapter sets the need
problems = []


def bad(msg):
    problems.append(msg)


def _lum(L, C, h):
    """Relative luminance of an OKLCH color (the form the tokens are written in)."""
    import math
    a, b = C * math.cos(math.radians(h)), C * math.sin(math.radians(h))
    l, m, s = (L + .3963377 * a + .2158037 * b) ** 3, (L - .1055613 * a - .0638541 * b) ** 3, (L - .0894841 * a - 1.2914855 * b) ** 3
    r = 4.0767416 * l - 3.3077115 * m + .2309699 * s
    g = -1.2684380 * l + 2.6097574 * m - .3413193 * s
    bl = -.0041960 * l - .7034186 * m + 1.7076147 * s
    return .2126 * max(r, 0) + .7152 * max(g, 0) + .0722 * max(bl, 0)


# The colors a painted cover's words wear (web/css/shelf.css and tokens.css): the second text, and the dimmer of the two Sanskrit yellows.
COVER_TEXT = {'second text': _lum(.87, .03, 85), 'Sanskrit name': _lum(.81, .135, 82)}


def painted_covers(out):
    """Every picture the builder names is in the built site, and a cover's words keep 4.5:1 on the brightest
    ground of its painting that a word can meet (measured by tools/make_covers.py)."""
    path = os.path.join(ROOT, 'docs', 'covers.json')
    if not os.path.exists(path):
        return
    covers = json.load(open(path, encoding='utf-8'))
    registered = {t['id'] for t in texts.RECORDS if t['cover']}   # a text with `cover: null` keeps its drawn cover
    if set(covers) != registered:
        bad(f'docs/covers.json and docs/texts.json name different texts: {sorted(set(covers) ^ registered)} (run tools/make_covers.py)')
    for text_id, p in covers.items():
        if text_id not in texts.shown():
            continue   # an unreleased text's cover is not built
        if not p.get('alt'):
            bad(f'painted cover {text_id}: no words for the picture (alt)')
        for kind, part in (('painting', p), ('square', p.get('square'))):
            if not part:
                continue
            for x in part['files']:
                if not os.path.isfile(os.path.join(out, 'assets', 'img', 'covers', x['file'])):
                    bad(f'painted cover {text_id}: {x["file"]} is not in the built site')
            for name, lum in COVER_TEXT.items():
                ratio = (lum + .05) / (part['bright'] + .05)
                if ratio < 4.5:
                    bad(f'painted cover {text_id} ({kind}): the {name} has {ratio:.2f}:1 on the picture\'s brightest ground, under 4.5:1')


# The site names no author (Rajesh Namase, 2026-11-17). No file a visitor's browser can fetch may carry the
# owner's name or his own site's name, in a page, a data file, a stylesheet comment or a script. The pattern,
# NO_AUTHOR, lives in sitegen/model.py beside OFF_SITE, so the social kit (tools/make_social.py) reads the same one.
READABLE = ('.html', '.css', '.js', '.mjs', '.json', '.xml', '.txt', '.svg', '.webmanifest')


def reading_paintings(out):
    """Every painting a reading page names (docs/paintings.json, tools/make_site_paintings.py) has its file and words
    for the picture, and every picture a built page shows from web/img/paintings/ is in the built site."""
    path = os.path.join(ROOT, 'docs', 'paintings.json')
    if not os.path.exists(path):
        return
    for key, p in json.load(open(path, encoding='utf-8')).items():
        if not p.get('alt'):
            bad(f'painting {key}: no words for the picture (alt)')
        for f in p.get('files') or [p]:
            if not os.path.exists(os.path.join(ROOT, 'web', 'img', 'paintings', f['file'])):
                bad(f'painting {key}: {f["file"]} is missing from web/img/paintings/ (run tools/make_site_paintings.py)')
    for root, _, files in os.walk(out):
        for name in files:
            if name.endswith('.html'):
                for src in re.findall(r'assets/img/paintings/([^"?, ]+)', open(os.path.join(root, name), encoding='utf-8').read()):
                    if not os.path.exists(os.path.join(out, 'assets', 'img', 'paintings', src)):
                        bad(f'{os.path.relpath(os.path.join(root, name), out)}: names a painting not in the build: {src}')


def crisis_gates(out):
    """The safety replies' fixed lines (the crisis reply's comforting lines, the abuse reply's helplines and its
    comforting lines) reach the page and the service only approved and reviewed, and the build refuses a placeholder
    marked yes, a malformed row and more approved rows than the reply shows. Run on temporary copies of each table;
    the real ones are only read. The built ask.json and service/library.mjs carry exactly the rows that are ready."""
    head = 'approved\treviewed\tline\tstatus\n'
    for rel, load, most in ((indexes.CRISIS_LINES, indexes.crisis_lines, 3), (indexes.ABUSE_LINES, indexes.abuse_lines, 4),
                            (indexes.ABUSE_CALM_LINES, indexes.abuse_comfort_lines, 3)):
        name = os.path.basename(rel)
        cases = [   # (rows under the header, the lines expected, or None when the build must refuse)
            ('no\tno\tPLACEHOLDER: one\tpending owner approval\n', []),
            ('yes\tno\tYou are not alone.\tapproved, not reviewed\n', []),
            ('no\tyes\tCall 112.\treviewed, not approved\n', []),
            ('yes\tyes\tYou are not alone.\tready\nno\tno\tPLACEHOLDER: two\tpending\n', ['You are not alone.']),
            ('yes\tyes\tPLACEHOLDER: one\tpending\n', None),
            ('yes\tno\tPLACEHOLDER: one\tpending\n', None),
            ('no\tyes\t\tpending\n', None),
            ('yes\tyes\tA line.\n', None),
            ('maybe\tno\tA line.\tpending\n', None),
            (''.join(f'yes\tno\tLine {i}.\tapproved\n' for i in range(most)), []),
            (''.join(f'yes\tno\tLine {i}.\tapproved\n' for i in range(most + 1)), None),
        ]
        with tempfile.TemporaryDirectory() as tmp:
            table = os.path.join(tmp, rel)
            os.makedirs(os.path.dirname(table))
            for rows, want in cases:
                with open(table, 'w', encoding='utf-8') as f:
                    f.write(head + rows)
                try:
                    got = load(tmp)
                except BuildError:
                    got = None
                if got != want:
                    bad(f'{name} gate: {rows.strip()!r} gave {got!r}, expected {"a failed build" if want is None else want!r}')
            with open(table, 'w', encoding='utf-8') as f:
                f.write('approved\tline\tstatus\nyes\tA line.\tready\n')   # the header before the reviewed column
            try:
                load(tmp)
                bad(f'{name} gate: a table without the reviewed column was accepted')
            except BuildError:
                pass
    ready = indexes.crisis_lines(ROOT)
    data = json.load(open(os.path.join(out, 'assets', 'data', 'ask.json'), encoding='utf-8'))
    for key, want, what in (('cl', ready, 'crisis lines'), ('acl', indexes.abuse_comfort_lines(ROOT), 'abuse comfort lines'),
                            ('al', indexes.abuse_lines(ROOT), 'abuse lines')):
        sent = data.get(key)
        if (sent or []) != want or (sent is not None and not sent):
            bad(f'ask.json carries {what} {sent!r}; the table has {want!r} approved and reviewed')
    module = os.path.join(ROOT, 'service', 'library.mjs')
    if os.path.exists(module):
        text = open(module, encoding='utf-8').read()
        for const, want in (('CALM', ready), ('ABUSE', indexes.abuse_lines(ROOT)), ('ABUSE_CALM', indexes.abuse_comfort_lines(ROOT))):
            m = re.search(rf'^export const {const} = (.*);$', text, re.M)
            if not m or json.loads(m.group(1)) != want:
                bad(f'service/library.mjs carries {const} {m.group(1) if m else "nothing"}; the table has {want!r} approved and reviewed')


def guides_gate(lib, public, preview, held_guides):
    """Guides (docs/guides/, tools/sitegen/guides.py). From the files and docs/graph.json, without the builder's own
    check: every verse a guide cites exists, is fit for guidance, is checked against a second source or a print and
    wears no caution label, and no original is typed into the file. A guide marked unreleased (or held back by the
    release-flag test) has no page in `_site` or in the public build of that test, and no file of either names its
    address or its title; while no guide is released neither build has `guides/` at all. The preview build has every
    guide's page, and on it each cited verse's meaning and original as the library stores them. Then the builder's
    check is run on altered copies of a guide, so each refusal is proved."""
    graph = {n['id']: n for n in json.load(open(os.path.join(ROOT, 'docs', 'graph.json'), encoding='utf-8'))['nodes']}
    every = guides.read(ROOT)
    for g in every:
        with open(os.path.join(ROOT, g['file']), encoding='utf-8') as f:
            if re.search(r'[\u0900-\u097f]', f.read()):
                bad(f'guides: {g["file"]} has Devanagari typed in; a verse is set with [[reference]] from the library')
        for ref in g['verses']:
            v = graph.get('v:' + ref)
            if v is None or v['type'] != 'verse':
                bad(f'guides: {g["file"]} cites {ref}, which is not a verse of the library')
            elif not v.get('guide_ok') or v.get('flag') or v['status'] not in guides.CHECKED:
                bad(f'guides: {g["file"]} cites {ref}, which is not guide-eligible (fit {v.get("guide_ok")}, caution {v.get("flag")}, {v["status"]})')
        if guides.cards(g) != g['verses']:
            bad(f'guides: {g["file"]} lists other verses in its header than its body sets')
    hidden = [g for g in every if not g['released'] or g['slug'] in held_guides]
    for out, name in ((SITE, '_site'), (public, 'the public build')):
        held_here = hidden if name != '_site' else [g for g in every if not g['released']]
        if all(g in held_here for g in every) and os.path.exists(os.path.join(out, 'guides')):
            bad(f'guides: {name} has guides/ though no guide it shows is released')
        for g in held_here:
            if os.path.exists(os.path.join(out, 'guides', g['slug'])):
                bad(f'guides: {name} has a page for {g["slug"]}, which is unreleased')
        marks = [f'guides/{g["slug"]}' for g in held_here] + [E_attr(g['title']) for g in held_here]
        if all(g in held_here for g in every):
            marks.append('guides/')
        for folder, _, names in os.walk(out):
            for fname in sorted(names):
                if fname.endswith(TEXT_FILES):
                    body = open(os.path.join(folder, fname), encoding='utf-8').read()
                    hit = next((m for m in marks if m in body), None)
                    if hit:
                        bad(f'guides: {name}, {os.path.relpath(os.path.join(folder, fname), out)} carries "{hit}" of an unreleased guide')
        for g in every:
            if g not in held_here and not os.path.isfile(os.path.join(out, 'guides', g['slug'], 'index.html')):
                bad(f'guides: {name} has no page for {g["slug"]}, which is released')
    for g in every:
        page = os.path.join(preview, 'guides', g['slug'], 'index.html')
        if not os.path.isfile(page):
            bad(f'guides: the preview build has no page for {g["slug"]}')
            continue
        html = open(page, encoding='utf-8').read()
        for ref in g['verses']:
            v = graph.get('v:' + ref)
            if v and C.tail(v['en']) not in html:
                bad(f'guides: the preview page of {g["slug"]} does not set the meaning of {ref} from the library')
            if v and C.sanskrit(v['sa'], 'sa', texts.lang(v['text'])) not in html:
                bad(f'guides: the preview page of {g["slug"]} does not set the original of {ref} from the library')
    # The builder's refusals, each on an altered copy of a guide.
    if not every:
        return
    base = open(os.path.join(ROOT, every[0]['file']), encoding='utf-8').read()
    first = every[0]['verses'][0]
    unfit = next(v for v in lib.verses if not v.get('guide_ok'))
    flagged = next(v for v in lib.verses if v.get('guide_ok') and v.get('flag'))
    loose = unchecked_verse(lib)
    swap = lambda ref: base.replace(f'[[{first}]]', f'[[{ref}]]', 1).replace(f'verses: {first}', f'verses: {ref}', 1)
    meaning = ' '.join(graph['v:' + first]['en'].split()[:guides.RUN])
    para = next(line for line in base.split('\n') if line and not line.startswith(('#', '-', '[[', '---')) and ':' not in line.split(' ')[0])
    cases = [('the guide as it is', base, True),
             ('a verse the library lacks', swap('Gita 99.99'), 'is not a verse'),
             ('a line unfit for guidance', swap(unfit['label']), 'not fit for guidance'),
             ('a line under a caution label', swap(flagged['label']), 'caution label'),
             ('a line not checked against a second source', swap(loose['label']) if loose else base, 'a guide quotes only lines checked'),
             ('a card the header does not list', base.replace(f'verses: {first}; ', 'verses: ', 1), 'list each [[reference]] once'),
             ('a meaning typed in', base.replace(para, para + ' ' + meaning[0].upper() + meaning[1:] + '.', 1), 'types in'),
             ('a dash in our words', base.replace(para, para + ' One more thing \u2014 this.', 1), 'no dash'),
             ('a person named', base.replace(para, para + ' Arjuna knew this.', 1), 'names a person'),
             ('a stock phrase', base.replace(para, para + ' Let us delve into it.', 1), 'stock phrase'),
             ('a link to a situation the header does not list', base.replace(para, para + ' See [this](s:L3:grieving-someone-i-lost).', 1), 'points at nothing'),
             ('released left blank', base.replace('released: false', 'released: ', 1).replace('released: true', 'released: ', 1), 'released is true or false')]
    with tempfile.TemporaryDirectory() as tmp:
        run_cases('guides', lambda path: guides.check(lib, guides.parse(path)), os.path.join(tmp, 'case-guide.md'), cases)


def stories_gate(lib, public, preview):
    """Stories (docs/stories/, tools/sitegen/stories.py; Story of the day, Rajesh Namase, 2026-12-06). From the files
    and docs/graph.json, without the builder's own check: every card is a verse of the story's source, checked against
    a second source or a print and under no caution label; no original is typed into the file; a claim map sits beside
    it. An unreleased story has no page in `_site` or the public build and no file of either names its address or its
    title; while none is released neither build has `stories/`. The home page has no story band and no daily file while
    fewer than DAILY_MIN released stories carry no care mark (decision 4), in the preview build too. The preview build
    has every story's page with each card's meaning and original from the library. Then the builder's refusals are run
    on altered copies of a story, and the daily round's threshold on stand-in stories."""
    graph = {n['id']: n for n in json.load(open(os.path.join(ROOT, 'docs', 'graph.json'), encoding='utf-8'))['nodes']}
    every = stories.read(ROOT)
    for st in every:
        with open(os.path.join(ROOT, st['file']), encoding='utf-8') as f:
            if re.search(r'[\u0900-\u097f]', f.read()):
                bad(f'stories: {st["file"]} has Devanagari typed in; a verse is set with [[reference]] from the library')
        if not os.path.isfile(stories.claims_path(st)):
            bad(f'stories: {st["file"]} has no claim map beside it')
        for ref in st['verses']:
            v = graph.get('v:' + ref)
            if v is None or v['type'] != 'verse':
                bad(f'stories: {st["file"]} cites {ref}, which is not a verse of the library')
            elif not ref.startswith(st['source'] + '.') or v.get('flag') or v['status'] not in stories.CHECKED:
                bad(f'stories: {st["file"]} cites {ref}, which a story may not quote (source {st["source"]}, caution {v.get("flag")}, {v["status"]})')
        if stories.cards(st) != st['verses']:
            bad(f'stories: {st["file"]} lists other verses in its header than its body sets')
    released = [st for st in every if st['released']]
    daily_on = len([st for st in released if not st['care']]) >= stories.DAILY_MIN
    for out, name in ((SITE, '_site'), (public, 'the public build'), (preview, 'the preview build')):
        home = open(os.path.join(out, 'index.html'), encoding='utf-8').read()
        if not daily_on and ('story-today' in home or os.path.exists(os.path.join(out, 'assets', 'data', 'story-days'))):
            bad(f'stories: {name} has a story of the day, though fewer than {stories.DAILY_MIN} released stories carry no care mark')
        if 'story-today' in home and 'assets/css/guide.css' not in home:
            bad(f'stories: {name} shows the story band but its home page does not load guide.css, which styles the card')
        if name == 'the preview build':
            continue
        held = [st for st in every if not st['released']]
        if not released and os.path.exists(os.path.join(out, 'stories')):
            bad(f'stories: {name} has stories/ though no story is released')
        marks = [f'stories/{st["slug"]}' for st in held] + [E_attr(st['title']) for st in held] + ([] if released else ['stories/'])
        for folder, _, names in os.walk(out):
            for fname in sorted(names):
                if fname.endswith(TEXT_FILES):
                    body = open(os.path.join(folder, fname), encoding='utf-8').read()
                    hit = next((m for m in marks if m in body), None)
                    if hit:
                        bad(f'stories: {name}, {os.path.relpath(os.path.join(folder, fname), out)} carries "{hit}" of an unreleased story')
        for st in released:
            if not os.path.isfile(os.path.join(out, 'stories', st['slug'], 'index.html')):
                bad(f'stories: {name} has no page for {st["slug"]}, which is released')
    if every and not os.path.isfile(os.path.join(preview, 'stories', 'index.html')):
        bad('stories: the preview build has no stories/ index')
    for st in every:
        page = os.path.join(preview, 'stories', st['slug'], 'index.html')
        if not os.path.isfile(page):
            bad(f'stories: the preview build has no page for {st["slug"]}')
            continue
        html = open(page, encoding='utf-8').read()
        for ref in st['verses']:
            v = graph.get('v:' + ref)
            if v and C.tail(v['en']) not in html:
                bad(f'stories: the preview page of {st["slug"]} does not set the meaning of {ref} from the library')
            if v and C.sanskrit(v['sa'], 'sa', texts.lang(v['text'])) not in html:
                bad(f'stories: the preview page of {st["slug"]} does not set the original of {ref} from the library')
    # The daily round on stand-in stories: empty below the threshold, care-marked and unreleased stories never in it.
    kept = list(stories.SHOWN)
    try:
        fake = lambda i, **kw: {'slug': f'stand-in-{i}', 'released': True, 'care': [], **kw}
        stories.SHOWN[:] = [fake(i) for i in range(stories.DAILY_MIN - 1)] + [fake('care', care=['Violence or a threat']), fake('draft', released=False)]
        if stories.daily():
            bad(f'stories: the daily round runs with {stories.DAILY_MIN - 1} plain released stories (a care-marked and a draft one beside them)')
        stories.SHOWN.append(fake(stories.DAILY_MIN))
        pool = stories.daily()
        if len(pool) != stories.DAILY_MIN or any(x['care'] or not x['released'] for x in pool):
            bad(f'stories: the daily round at {stories.DAILY_MIN} plain released stories holds {len(pool)}, or a care-marked or draft one')
    finally:
        stories.SHOWN[:] = kept
    # The builder's refusals, each on an altered copy of a story (its claim map copied beside it).
    if not every:
        return
    first = every[0]
    base = open(os.path.join(ROOT, first['file']), encoding='utf-8').read()
    claims = open(stories.claims_path(first), encoding='utf-8').read()
    ref = first['verses'][0]
    other = next(v['label'] for v in lib.verses if v['text'] == graph['v:' + ref]['text'] and not v['label'].startswith(first['source'] + '.'))
    para = next(line for line in base.split('## The story', 1)[1].split('\n') if line.strip())
    cases = [('the story as it is', base, True),
             ('a card from outside the source', base.replace(f'[[{ref}]]', f'[[{other}]]', 1).replace(f'verses: {ref}', f'verses: {other}', 1), "not a verse of the story's source"),
             ('a care label not on the list', base.replace('care: none', 'care: Frightening', 1), 'is not one of'),
             ('a sentence with no row in the claim map', base.replace(para, para + ' The forest was very old.', 1), 'has no row in the claim map'),
             ('a closing sentence with no stop and no row', base.replace(para, para + ' The forest was very old', 1), 'has no row in the claim map'),
             ('a dash in our words', base.replace(para, para + ' One more thing \u2014 this.', 1), 'no dash'),
             ('a person the header does not list', base.replace(para, para + ' Krishna was not there.', 1), 'names do not list'),
             ('a link inside the story', base.replace(para, para + ' See [this](k:mauna).', 1), 'takes no links'),
             ('a card the header does not list', base.replace(f'verses: {ref}; ', 'verses: ', 1), 'list each [[reference]] once'),
             ('released left blank', base.replace('released: false', 'released: ', 1).replace('released: true', 'released: ', 1), 'released is true or false')]
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, 'case-story.md')
        with open(path[:-3] + '.claims.tsv', 'w', encoding='utf-8') as f:
            f.write(claims)
        run_cases('stories', lambda p: stories.check(lib, stories.parse(p)), path, cases)


def E_attr(text):
    """Text as the builder escapes it into a page."""
    from html import escape
    return escape(text)


def run_cases(name, load, path, cases):
    """Each case is (what it proves, file content, expected): True when the loader must accept the file, or a piece of
    the message it must refuse with, so a refusal for the wrong reason (a name taken off the list, a check removed
    while another happens to catch the row) fails the gate."""
    for what, content, want in cases:
        with open(path, 'w', encoding='utf-8') as f:
            f.write(content)
        try:
            load(path)
            got = True
        except BuildError as e:
            got = str(e)
        if want is True and got is not True:
            bad(f'{name} gate: {what} was refused: {got}')
        elif want is not True and (got is True or want not in got):
            bad(f'{name} gate: {what} was {"accepted" if got is True else "refused with " + repr(got)}; expected a refusal naming {want!r}')


def unchecked_verse(lib):
    """A line fit for guidance, with no caution label, whose Sanskrit is not print- or witness-checked: picked from the
    data at run time, so the case keeps testing the status rule however the verses change."""
    v = next((v for v in lib.verses if v.get('guide_ok') and not v.get('flag') and v['status'] not in ('witness-checked', 'print-checked')), None)
    if v is None:
        bad('area gates: no line fit for guidance is unchecked, so the status rule has no case; add one by hand')
    return v


def opening_gates():
    """docs/area-openings.tsv: the loader refuses every malformed row the other hub pages could write, for the right
    reason, and accepts the real file. Run on temporary copies; the real file is only read."""
    lib = Library(ROOT)
    load = lambda path: read_area_openings(path, lib.area_by_id, lib.nodes, texts.RECORDS)
    try:
        load(os.path.join(ROOT, 'docs', 'area-openings.tsv'))
    except BuildError as e:
        bad(f'area-openings.tsv gate: the real file was refused: {e}')
    head = 'area\tbook\tlabel\tverse\ttext\n'
    title = 'moksha\t\t\t\tWhat moksha means in each book\n'
    para = ('In the Bhagavad Gita, liberation appears as a settled state the book calls the state of Brahman. The book '
            'says whoever reaches it is never deluded again, and so on for long enough.')
    row = lambda book='Gita', label='', ref='Gita 2.72', text=para: f'moksha\t{book}\t{label}\t{ref}\t{text}\n'
    loose = unchecked_verse(lib)
    cases = [
        ('a title and one row', head + title + row(), True),
        ('a label in place of the registry name', head + title + row(label='The Bhagavad Gita'), True),
        ('a label that is a book title holding a name', head + title + row(book='Chanakya', ref='Chanakya 13.12', label='Chanakya Niti'), True),
        ('a title naming the Vedas', head + 'moksha\t\t\t\tRelease in the Gita and the Vedas\n' + row(), True),
        ('a file of comments only', '# only a comment\n', 'no header row'),
        ('a title with a spaced hyphen', head + 'moksha\t\t\t\tWhat moksha means - in each book\n', 'plain speech'),
        ('a title with an exclamation mark', head + 'moksha\t\t\t\tWhat moksha means in each book!\n', 'plain speech'),
        ('a title too short', head + 'moksha\t\t\t\tShort\n', 'a title of 10 to 80'),
        ('a title naming a person', head + 'moksha\t\t\t\tWhat Nachiketa learns of moksha\n', 'names a person'),
        ('a verse with no book', head + title + row(book=''), 'needs both a book and a verse'),
        ('a book with no verse', head + title + row(ref=''), 'needs both a book and a verse'),
        ('a book that is not a text id', head + title + row(book='Bhagavad Gita'), 'unknown book'),
        ('a verse of another book', head + title + row(book='Vidura'), 'is a verse of'),
        ('two rows for one book', head + title + row() + row(ref='Gita 5.28'), 'has two rows'),
        ('a paragraph with a spaced hyphen', head + title + row(text=para.replace(', and so', ' - and so')), 'plain speech'),
        ('a paragraph with a Unicode hyphen', head + title + row(text=para.replace('settled state', 'well\u2010settled state')), 'ASCII hyphen'),
        ('a paragraph naming a person', head + title + row(text=para.replace('The book says', 'Krishna says')), 'names a person'),
        ('a paragraph naming someone no list holds', head + title + row(text=para.replace('The book says', 'As Gargi learns,')), 'looks like a name'),
        ('a label too short', head + title + row(label='Up'), 'a label of 3 to 40'),
        ('a label too long', head + title + row(label='The very long label over this short paragraph'), 'a label of 3 to 40'),
        ('a label with a dash', head + title + row(label='Gita \u2013 the song'), 'plain speech'),
        ('a label with an exclamation mark', head + title + row(label='The Gita!'), 'plain speech'),
        ('a label naming a person', head + title + row(label='What Krishna says'), 'names a person'),
        ('a label naming someone no list holds', head + title + row(label='What Gargi asks'), 'looks like a name'),
        ('a label with a marked letter', head + title + row(label='\u015aiva on release'), 'only plain English letters'),
        ('a title in Devanagari', head + 'moksha\t\t\t\tWhat \u0915\u0943\u0937\u094d\u0923 says of moksha\n', 'only plain English letters'),
        ('book rows with no title', head + row(), 'no title row'),
        ('a sixth column', head + title + row().rstrip('\n') + '\tmore words\n', '6 columns'),
        ('the error names the file line', head + '# a comment line\n' + title + row(ref='Gita 99.1'), 'area-openings.tsv line 4:'),
    ]
    if loose:   # a line fit for guidance but not checked: only the status rule refuses it
        cases.append(('a line fit for guidance but not checked', head + title + row(book=loose['text'], ref=loose['id'][2:]),
                      'not a checked line'))
    with tempfile.TemporaryDirectory() as tmp:
        run_cases('area-openings.tsv', load, os.path.join(tmp, 'area-openings.tsv'), cases)


def guide_gates():
    """docs/area-guide.tsv: the loader refuses every malformed row a hub page could write, for the right reason, and
    accepts the real file and the plain sentences the name rule must let through. Run on temporary copies; the real
    file is only read."""
    lib = Library(ROOT)
    load = lambda path: read_area_guide(path, lib.area_by_id, lib.nodes, texts.RECORDS, lib.topic_area, lambda v: lib.out(v, 'teaches'))
    try:
        load(os.path.join(ROOT, 'docs', 'area-guide.tsv'))
    except BuildError as e:
        bad(f'area-guide.tsv gate: the real file was refused: {e}')
    head = 'area\tkind\theading\tverses\ttext\n'
    about = ('This area is about the inner weather that decides how a day goes. The books treat it as something that can be '
             'trained. The Bhagavad Gita grants that the mind is restless and hard to hold, and says practice brings it under '
             'control. Those three sentences and this one give enough words for a test of the length rule here.')
    idea = ('Anger, in these books, is a fire that clouds judgment. The Bhagavad Gita traces its course from delusion to the '
            'ruin of understanding.')
    answer = ('The Bhagavad Gita says anger is the last link in a chain that starts with dwelling on what you want. By the '
              'time anger comes, the earlier links have done their work.')
    row = lambda kind='about', heading='', refs='Gita 6.35', text=about, area='mind': f'{area}\t{kind}\t{heading}\t{refs}\t{text}\n'
    one_idea = lambda **k: row(kind='idea', heading=k.get('heading', 'krodha'), refs=k.get('refs', 'Gita 2.63'), text=k.get('text', idea))
    ask = lambda **k: row(kind='question', heading=k.get('heading', 'Why can\'t I control my anger?'), refs=k.get('refs', 'Gita 2.62'),
                          text=k.get('text', answer))
    says = lambda words: head + row(text=about.replace('The Bhagavad Gita grants', words))
    # every topic of a small area, so a file that explains topics can pass the "every topic" rule
    money = ''.join(row(area='money', kind='idea', heading=t, refs=r, text=idea.replace('Anger', 'This'))
                    for t, r in (('artha', 'Chanakya 5.9'), ('lobha', 'Uddhava 11.23.16'), ('dana', 'Gita 17.20')))
    loose = unchecked_verse(lib)
    cases = [
        ('an explanation', head + row(), True),
        ('an explanation on three verses', head + row(refs='Gita 6.35; Gita 2.62; Uddhava 11.23.42'), True),
        ('a question', head + ask(), True),
        ('ideas for every topic of an area', head + money, True),
        # plain sentences the name rule must let through: a question word, a feeling, an abstract noun, a book
        ('a question that opens with What', head + ask(heading='What holds me back\u2026?'), True),
        ('a question that opens with Who', head + ask(heading='Who asks for help when anger takes over?'), True),
        ('a feeling as the subject', says('Anger tells you'), True),
        ('an abstract noun as the subject', says('Experience grants'), True),
        ('nobody as the subject', says('Nobody says'), True),
        ('a book as the subject mid-sentence', says('In the end the Mahabharata grants'), True),
        ('a book title holding a name', says('The Krishna Niti grants'), True),
        ('an Upanishad no registry name carries', says('The Katha Upanishad grants'), True),
        ('a Veda', says('The Rigveda grants'), True),
        ('a state the books name, hyphenated', says('Of brahma-nirvana the book grants'), True),
        ('a file of comments only', '# only a comment\n', 'no header row'),
        ('a wrong header', 'area\tkind\tverses\ttext\n' + row(), 'unexpected header'),
        ('an unknown area', head + row(area='nowhere'), 'unknown area'),
        ('an unknown kind', head + row(kind='essay'), 'unknown kind'),
        ('two explanations', head + row() + row(), 'two explanations'),
        ('an explanation with a heading', head + row(heading='The mind'), 'has no heading'),
        ('an explanation on four verses', head + row(refs='Gita 6.35; Gita 2.62; Gita 2.63; Gita 6.26'), '1 to 3 verses'),
        ('an explanation too short', head + row(text='The mind matters. It can be trained. Practice helps.'), 'full sentences of 300'),
        ('an unknown verse', head + row(refs='Gita 99.1'), 'unknown verse'),
        ('a verse listed twice', head + row(refs='Gita 6.35; Gita 6.35'), 'listed twice'),
        ('a verse under a caution label', head + row(refs='Chanakya 7.7'), 'not a checked line'),
        ('a spaced hyphen', head + row(text=about.replace('. The books', ' - the books')), 'plain speech'),
        ('a figure dash', head + row(text=about.replace('. The books', '\u2012 the books')), 'plain speech'),
        ('a full-width hyphen-minus', head + row(text=about.replace('. The books', ' \uff0d the books')), 'plain speech'),
        ('a two-em dash', head + row(text=about.replace('. The books', '\u2e3a the books')), 'plain speech'),
        ('a Unicode hyphen', head + row(text=about.replace('inner weather', 'inner\u2011weather')), 'ASCII hyphen'),
        ('an exclamation mark', head + row(text=about.replace('can be trained.', 'can be trained!')), 'plain speech'),
        ('a person named', says('Krishna grants'), 'names a person'),
        ('a person from the wider list', says('Nachiketa grants'), 'names a person'),
        ('a person named, not speaking', says('As Nachiketa learns, the book grants'), 'names a person'),
        ('a person named in the possessive', says('In Bhishma\'s counsel, the book grants'), 'names a person'),
        ('a deity named', says('Indra grants'), 'names a person'),
        ('a person no list holds, as the speaker', says('Gargi grants'), 'looks like a name'),
        ('a god named with a marked letter', says('\u015aiva grants'), 'only plain English letters'),
        ('a god named with a marked letter, not speaking', says('As \u015aiva teaches, the book grants'), 'only plain English letters'),
        ('a name with a long vowel', says('\u0100nanda grants'), 'only plain English letters'),
        ('a name in Devanagari', says('\u0915\u0943\u0937\u094d\u0923 grants'), 'only plain English letters'),
        ('the creator named', says('Brahma, the creator, grants'), 'names a person'),
        ('a soft hyphen', head + row(text=about.replace('restless', 'rest\u00adless')), 'soft hyphen'),
        ('a person no list holds, not speaking', says('In the story of Gargi, the book grants'), 'looks like a name'),
        ('a book title holding a name, cut to the name', says('The Krishna grants'), 'names a person'),
        ('an idea for a topic of another area', head + one_idea(heading='artha', refs='Chanakya 5.9'), 'must be a topic id of mind'),
        ('an idea for an unknown topic', head + one_idea(heading='anger'), 'must be a topic id of mind'),
        ('an idea on a verse not tagged with its topic', head + one_idea(refs='Gita 6.35'), 'is not tagged with the topic'),
        ('an idea on two verses', head + one_idea(refs='Gita 2.63; Gita 2.62'), '1 to 1 verses'),
        ('an idea in four sentences', head + one_idea(text=idea + ' It burns. It passes.'), 'found 4 sentences'),
        ('two ideas for one topic', head + money + money.splitlines(True)[0], 'that topic has two rows'),
        ('an area that explains some topics but not all', head + money.splitlines(True)[0], 'explains some of its topics'),
        ('a question with no question mark', head + ask(heading='Why I cannot control my anger'), 'ending in a question mark'),
        ('a question asked twice', head + ask() + ask(), 'asked twice'),
        ('a question asked twice in another case', head + ask() + ask(heading='why  CAN\'T i control my anger?'), 'asked twice'),
        ('a question asked twice with a curly apostrophe', head + ask() + ask(heading='Why can\u2019t I control my anger?'), 'asked twice'),
        ('a question asked twice with a left quote mark', head + ask() + ask(heading='Why can\u2018t I control my anger?'), 'asked twice'),
        ('a question asked twice with a modifier apostrophe', head + ask() + ask(heading='Why can\u02bct I control my anger?'), 'asked twice'),
        ('a question asked twice with a space before the mark', head + ask() + ask(heading='Why can\'t I control my anger ?'), 'asked twice'),
        ('a question on three verses', head + ask(refs='Gita 2.62; Gita 2.63; Gita 6.35'), '1 to 2 verses'),
        ('a question naming a person', head + ask(heading='What does Arjuna ask about anger?'), 'names a person'),
        ('an answer with no full stop', head + ask(text=answer.rstrip('.')), 'ending in a full stop'),
        ('a sixth column', head + row().rstrip('\n') + '\tmore words\n', '6 columns'),
        ('the error names the file line', head + '# a comment line\n' + row(refs='Gita 99.1'), 'area-guide.tsv line 3:'),
    ]
    if loose:   # a line fit for guidance but not checked: only the status rule refuses it
        cases.append(('a line fit for guidance but not checked', head + row(refs=loose['id'][2:]), 'not a checked line'))
    with tempfile.TemporaryDirectory() as tmp:
        run_cases('area-guide.tsv', load, os.path.join(tmp, 'area-guide.tsv'), cases)


def intro_gates(public, preview):
    """docs/topic-intros.tsv: the loader refuses every malformed row a topic page could write, for the right reason, and
    accepts the real file; a draft reaches only a preview build. Then the builds: no draft's words are in `_site` or in
    the public build of the release-flag test, every draft's words are on its topic page in the preview build, and every
    approved row's words are on its topic page in `_site`. Run on temporary copies; the real file is only read."""
    lib = Library(ROOT)
    path = os.path.join(ROOT, 'docs', 'topic-intros.tsv')
    prose = [i['text'] for a in lib.areas for i in a['guide']['ideas']]
    load = lambda p, preview=True, lines=lib.topic_guide_lines, held=lib.held_verses: read_topic_intros(
        p, lib.nodes, texts.RECORDS, lines, held, prose, preview=preview)
    try:
        rows = load(path)
    except BuildError as e:
        bad(f'topic-intros.tsv gate: the real file was refused: {e}')
        return
    head = 'topic\tstatus\tverses\ttext\n'
    text = ('Anger, in a test row, is a fire that ruins judgment. The Uddhava Gita says anger born of quarrels brings a darkness '
            'that swallows understanding, and Chanakya Niti allows only anger that matches one\'s strength.')
    refs = 'Uddhava 11.21.20; Chanakya 14.15'
    row = lambda topic='krodha', status='draft', refs=refs, text=text: f'{topic}\t{status}\t{refs}\t{text}\n'
    tagged = set(lib.into('k:krodha', 'teaches'))
    unfit = next(v for v in lib.verses if not v.get('guide_ok'))
    flagged = next(v for v in lib.verses if v.get('guide_ok') and v.get('flag'))
    other = next(v for v in lib.verses if v.get('guide_ok') and not v.get('flag') and v['status'] in ('witness-checked', 'print-checked')
                 and v['id'] not in tagged)
    copied = next(i['text'] for a in lib.areas for i in a['guide']['ideas'] if i['topic'] == 'k:krodha')
    real = {ln.split('\t', 1)[0]: ln for ln in open(path, encoding='utf-8') if ln.strip() and not ln.startswith('#')}
    cases = [
        ('a plain row', head + row(), True),
        ('an unknown topic', head + row(topic='nosuch'), 'unknown topic'),
        ('a topic twice', head + row() + row(), 'two rows'),
        ('an unknown status', head + row(status='ready'), 'status is draft or approved'),
        ('a verse the library lacks', head + row(refs='Gita 99.99; Chanakya 14.15'), 'unknown verse'),
        ('a line unfit for guidance', head + row(refs=f'{unfit["id"][2:]}; Chanakya 14.15'), 'not a checked line fit for guidance'),
        ('a line under a caution label', head + row(refs=f'{flagged["id"][2:]}; Chanakya 14.15'), 'not a checked line fit for guidance'),
        ('a line not tagged with the topic', head + row(refs=f'{other["id"][2:]}; Chanakya 14.15'), 'not tagged with the topic'),
        ('a verse listed twice', head + row(refs='Chanakya 14.15; Chanakya 14.15'), 'listed twice'),
        ('four verses', head + row(refs='Uddhava 11.21.20; Chanakya 14.15; Dasbodh 12.10.10; Gita 2.62'), '1 to 3 verses'),
        ('one book for a topic taught by several', head + row(refs='Chanakya 14.15'), 'lines of at least two'),
        ('one sentence', head + row(text=text.split('. ')[1]), 'full sentences'),
        ('no full stop', head + row(text=text.rstrip('.')), 'ending in a full stop'),
        ('a dash in our words', head + row(text=text.replace(', and', ' \u2014 and')), 'no dash'),
        ('an exclamation mark', head + row(text=text[:-1] + '!'), 'no exclamation mark'),
        ('a person named', head + row(text=text.replace('The Uddhava Gita says', 'Arjuna hears that')), 'names a person'),
        ('a person no list holds', head + row(text=text.replace('The Uddhava Gita says', 'As Gargi learns,')), 'looks like a name'),
        ('Sanskrit typed in', head + row(text=text.replace('a fire', 'a fire (\u0915\u094d\u0930\u094b\u0927)')), 'plain English letters'),
        ('a sentence already on another page', head + row(text=copied.split('. ')[0] + '. ' + text.split('. ', 1)[1]), 'already on another page'),
        ('the error names the file line', head + '# a comment line\n' + row(topic='nosuch'), 'topic-intros.tsv line 3:'),
        ('one intro\'s words copied into another topic', head + real['ahimsa'] + real['aikya'].rsplit('\t', 1)[0] + '\t'
         + real['ahimsa'].rsplit('\t', 1)[1], 'already on another page'),
    ]
    with tempfile.TemporaryDirectory() as tmp:
        case = os.path.join(tmp, 'topic-intros.tsv')
        run_cases('topic-intros.tsv', load, case, cases)
        # A topic with too few lines for a page of its own: one book and fewer than five lines.
        one_line = lambda k: [v for v in lib.topic_guide_lines(k) if v['id'] == 'v:Chanakya 14.15']
        run_cases('topic-intros.tsv', lambda p: load(p, lines=one_line), case,
                  [('a topic with one line', head + row(refs='Chanakya 14.15'), 'an intro needs')])
        # A row resting on a text the build does not show: held back as a draft, refused once it would be shown.
        held = {'v:Chanakya 14.15': 'Chanakya'}
        run_cases('topic-intros.tsv', lambda p: load(p, preview=False, held=held), case,
                  [('a draft on a held text', head + row(), True),
                   ('an approved row on a held text', head + row(status='approved'), 'does not show')])
        with open(case, 'w', encoding='utf-8') as f:
            f.write(head + row())
        if load(case, preview=False) or not load(case, preview=True):
            bad('topic-intros.tsv gate: a draft is shown outside a preview build, or not shown in one')
    # The builds. The public builds show approved rows only; the preview build shows every row.
    every = {}
    for n, cells in tsv_rows(path, ['topic', 'status', 'verses', 'text']):
        every[f'k:{cells[0]}'] = (cells[1], E_attr(cells[3]))
    for k, (status, words) in sorted(every.items()):
        if k not in lib.nodes:
            continue
        page = urls.topic(lib, k) + 'index.html'
        for out, name in ((SITE, '_site'), (public, 'the public build')):
            body = open(os.path.join(out, page), encoding='utf-8').read()
            if status == 'draft' and words in body:
                bad(f'topic intros: {name}, {page} shows the draft intro of {k[2:]}')
            if status == 'approved' and name == '_site' and words not in body:
                bad(f'topic intros: _site, {page} lacks the approved intro of {k[2:]}')
        if words not in open(os.path.join(preview, page), encoding='utf-8').read():
            bad(f'topic intros: the preview build, {page} lacks the intro of {k[2:]}')
    drafts = sum(1 for s, _ in every.values() if s == 'draft')
    print(f'topic intros: {len(every)} rows ({len(every) - drafts} approved, {drafts} draft); {len(rows)} shown in a preview build', file=sys.stderr)



def theme_opening_gates(public, preview):
    """docs/theme-openings.tsv: the loader refuses every malformed row a theme page could write, for the right reason,
    and accepts the real file; a draft reaches only a preview build. Then the builds: no draft's words are in `_site` or
    in the public build of the release-flag test, every draft's words are on its theme page in the preview build, and
    every approved row's words are on its theme page in `_site`. Run on temporary copies; the real file is only read."""
    lib = Library(ROOT)
    path = os.path.join(ROOT, 'docs', 'theme-openings.tsv')
    prose = [i['text'] for a in lib.areas for i in a['guide']['ideas']]
    by_path = {urls.theme(lib, t)[len('life/'):].strip('/'): t for t in lib.theme_name}
    load = lambda p, preview=True, lines=lib.theme_lines, held=lib.held_verses: read_theme_openings(
        p, lib.nodes, texts.RECORDS, by_path, lines, held, prose, preview=preview)
    try:
        rows = load(path)
    except BuildError as e:
        bad(f'theme-openings.tsv gate: the real file was refused: {e}')
        return
    head = 'theme\tstatus\tverses\ttext\n'
    text = ('In a test row, the books on this page agree that anger harms the angry first. The Bhagavad Gita traces how anger '
            'clouds memory and then judgment, and it asks for a mind that stays even under praise and blame. Vidura Niti treats '
            'anger as a bitter drink the good swallow without letting it rule them. The test ends by saying the books part only '
            'on how far a person can go in mastering the feeling, and on where the remedy begins.')
    refs = 'Gita 2.63; Gita 12.19; Vidura 5.36.66'
    row = lambda theme='mind/anger-and-calm', status='draft', refs=refs, text=text: f'{theme}\t{status}\t{refs}\t{text}\n'
    anger = by_path['mind/anger-and-calm']
    quoted = lib.theme_lines(anger)
    fit = [v for v in quoted if not v.get('flag') and v['status'] in ('witness-checked', 'print-checked')]
    unfit = next(v for v in lib.verses if not v.get('guide_ok'))
    flagged = next(v for v in lib.verses if v.get('guide_ok') and v.get('flag'))
    other = next(v for v in lib.verses if v.get('guide_ok') and not v.get('flag') and v['status'] in ('witness-checked', 'print-checked')
                 and v not in quoted)
    copied = next(i['text'] for a in lib.areas for i in a['guide']['ideas'] if len(i['text'].split('. ')[0]) > 40)
    real = {ln.split('\t', 1)[0]: ln for ln in open(path, encoding='utf-8') if ln.strip() and not ln.startswith('#')}
    cases = [
        ('a plain row', head + row(), True),
        ('an unknown theme', head + row(theme='mind/nosuch'), 'unknown theme'),
        ('a theme twice', head + row() + row(), 'two rows'),
        ('an unknown status', head + row(status='ready'), 'status is draft or approved'),
        ('a verse the library lacks', head + row(refs='Gita 99.99; Vidura 5.36.66'), 'unknown verse'),
        ('a line unfit for guidance', head + row(refs=f'{unfit["id"][2:]}; Vidura 5.36.66'), 'not a checked line fit for guidance'),
        ('a line under a caution label', head + row(refs=f'{flagged["id"][2:]}; Vidura 5.36.66'), 'not a checked line fit for guidance'),
        ('a line the page does not quote', head + row(refs=f'{other["id"][2:]}; Vidura 5.36.66'), 'not quoted on the theme page'),
        ('a verse listed twice', head + row(refs='Gita 2.63; Gita 2.63'), 'listed twice'),
        ('one verse', head + row(refs='Gita 2.63'), '2 to 7 verses'),
        ('eight verses', head + row(refs='; '.join(v['id'][2:] for v in fit[:8])), '2 to 7 verses'),
        ('one book for a page quoting several', head + row(refs='Gita 2.63; Gita 12.19'), 'lines of at least two'),
        ('two sentences', head + row(text='. '.join(text.split('. ')[:2]) + '.'), 'full sentences'),
        ('no full stop', head + row(text=text.rstrip('.')), 'ending in a full stop'),
        ('a dash in our words', head + row(text=text.replace(', and it', ' \u2014 and it')), 'no dash'),
        ('an exclamation mark', head + row(text=text[:-1] + '!'), 'no exclamation mark'),
        ('a person named', head + row(text=text.replace('Vidura Niti treats', 'Arjuna hears')), 'names a person'),
        ('a person no list holds', head + row(text=text.replace('Vidura Niti treats', 'As Gargi learns, the books treat')), 'looks like a name'),
        ('Sanskrit typed in', head + row(text=text.replace('anger harms', 'anger (\u0915\u094d\u0930\u094b\u0927) harms')), 'plain English letters'),
        ('a sentence already on another page', head + row(text=copied.split('. ')[0] + '. ' + text.split('. ', 1)[1]), 'already on another page'),
        ('the error names the file line', head + '# a comment line\n' + row(theme='mind/nosuch'), 'theme-openings.tsv line 3:'),
    ]
    if 'mind/anger-and-calm' in real and 'money/earning-the-right-way' in real:
        cases.append(('one opening\'s words copied into another theme', head + real['mind/anger-and-calm']
                      + real['money/earning-the-right-way'].rsplit('\t', 1)[0] + '\t' + real['mind/anger-and-calm'].rsplit('\t', 1)[1],
                      'already on another page'))
    with tempfile.TemporaryDirectory() as tmp:
        case = os.path.join(tmp, 'theme-openings.tsv')
        run_cases('theme-openings.tsv', load, case, cases)
        # A row resting on a text the build does not show: held back as a draft, refused once it would be shown.
        held = {'v:Vidura 5.36.66': 'Vidura'}
        run_cases('theme-openings.tsv', lambda p: load(p, preview=False, held=held), case,
                  [('a draft on a held text', head + row(), True),
                   ('an approved row on a held text', head + row(status='approved'), 'does not show')])
        with open(case, 'w', encoding='utf-8') as f:
            f.write(head + row())
        if load(case, preview=False) or not load(case, preview=True):
            bad('theme-openings.tsv gate: a draft is shown outside a preview build, or not shown in one')
    # The builds. The public builds show approved rows only; the preview build shows every row.
    every = {}
    for n, cells in tsv_rows(path, ['theme', 'status', 'verses', 'text']):
        every[cells[0]] = (cells[1], E_attr(cells[3]))
    for where, (status, words) in sorted(every.items()):
        if where not in by_path:
            continue
        page = urls.theme(lib, by_path[where]) + 'index.html'
        for out, name in ((SITE, '_site'), (public, 'the public build')):
            body = open(os.path.join(out, page), encoding='utf-8').read()
            if status == 'draft' and words in body:
                bad(f'theme openings: {name}, {page} shows the draft opening of {where}')
            if status == 'approved' and name == '_site' and words not in body:
                bad(f'theme openings: _site, {page} lacks the approved opening of {where}')
        if words not in open(os.path.join(preview, page), encoding='utf-8').read():
            bad(f'theme openings: the preview build, {page} lacks the opening of {where}')
    drafts = sum(1 for s, _ in every.values() if s == 'draft')
    print(f'theme openings: {len(every)} rows ({len(every) - drafts} approved, {drafts} draft); {len(rows)} shown in a preview build', file=sys.stderr)

def sayings_gate():
    """The sayings page names its traditions in one sentence; the build stops when the files hold one it does not
    name. Proved with the list cut short, then restored."""
    groups = pages_life.traditions(Library(ROOT))
    try:
        pages_life.traditions_said(groups)
    except BuildError as e:
        bad(f'sayings gate: the real traditions were refused: {e}')
    kept = pages_life.TRADITIONS_SAID
    try:
        pages_life.TRADITIONS_SAID = kept[:-1]
        pages_life.traditions_said(groups)
        bad('sayings gate: a tradition the sentence does not name was accepted')
    except BuildError:
        pass
    finally:
        pages_life.TRADITIONS_SAID = kept


# The TSV files sitegen/model.py loads, each read by sitegen.tsv.tsv_rows with exactly its header's columns.
LIBRARY_TSV = ('areas.tsv', 'area-openings.tsv', 'area-guide.tsv', 'situation-names.tsv', 'glossary.tsv', 'counsel.tsv', 'explain.tsv', 'examples.tsv',
               'next.tsv', 'myth-checks.tsv', 'headlines.tsv', 'topic-intros.tsv', 'theme-openings.tsv')


def _column_cases(lines):
    """The first data row with every column, and three changes to it that a loader must refuse for their columns: a tab
    put into its longest cell (before the first space past the middle, or after the first character when the cell has
    no such space, as the topic lists of areas.tsv do not), a column too many, and a column too few."""
    rows = [i for i, l in enumerate(lines) if l.strip() and not l.startswith('#')]
    width = len(lines[rows[0]].split('\t'))
    full = [j for j in rows[1:] if len(lines[j].split('\t')) == width]
    if not full:
        return None, []
    i = full[0]
    cells = lines[i].split('\t')
    c = max(range(len(cells)), key=lambda k: len(cells[k]))
    cut = max(cells[c].find(' ', len(cells[c]) // 2), 1)
    inside = cells[:c] + [cells[c][:cut] + '\t' + cells[c][cut:]] + cells[c + 1:]
    return i, [('a tab inside a text', '\t'.join(inside)), ('a column too many', lines[i] + '\tmore words'),
               ('a column too few', '\t'.join(cells[:-1]))]


def _column_verdict(label, i, what, run):
    """Runs one changed file through its loader (`run` returns the error text, or None when it accepted the file) and
    reports a case that was accepted, refused for another reason, or crashed."""
    try:
        err = run()
    except Exception as e:   # a loader reverted to padding and cutting may crash on the changed row instead
        bad(f'column gate: {label}, {what} on line {i + 1}, crashed: {type(e).__name__}: {e}')
        return
    name = os.path.basename(label)   # the graph names the file with its folder in front (docs/concepts/vocabulary.tsv)
    if err is None or not re.match(rf'(?:[\w./-]*/)?{re.escape(name)} line {i + 1}: ', err) or 'columns' not in err:
        bad(f'column gate: {label}, {what} on line {i + 1}, was {"accepted" if err is None else "refused as " + repr(err)}'
            f'; it must be refused for its columns, naming the line')


def column_gates():
    """Every TSV loader refuses a row whose number of columns is wrong, naming the file and the row's line in it. A
    loader that padded and cut its cells instead would read a text with a stray tab in it as the words before the tab,
    and that shorter text can still pass its other checks. Each case runs the loader on a temporary root whose docs/
    links to the real files but for the one under test, which is the real file with one row changed: the library's
    files through Library, and docs/concepts/vocabulary.tsv through build_graph.build_concepts."""
    with open(os.path.join(ROOT, 'tools', 'sitegen', 'model.py'), encoding='utf-8') as f:
        loaded = set(re.findall(r"""['"]([\w-]+\.tsv)['"]""", f.read()))   # any quoted file name, however the path is joined
    if loaded != set(LIBRARY_TSV):
        bad(f'column gate: sitegen/model.py names {sorted(loaded)}, the gate tests {sorted(LIBRARY_TSV)}')
    for tool in ('build_graph.py', 'build_layout.py'):   # their reads are proved below (vocabulary) or through Library (areas)
        with open(os.path.join(ROOT, 'tools', tool), encoding='utf-8') as f:
            if 'tsv_rows(' not in f.read():
                bad(f'column gate: tools/{tool} no longer reads its TSV through tsv_rows')

    def mirror(tmp, real, keep_out):
        """tmp gets a link to each entry of the folder `real` but `keep_out`."""
        os.makedirs(tmp, exist_ok=True)
        for entry in os.listdir(real):
            link = os.path.join(tmp, entry)
            if os.path.lexists(link):
                os.remove(link)
            if entry != keep_out:
                os.symlink(os.path.join(real, entry), link)

    def library_error(tmp):
        try:
            Library(tmp)
        except BuildError as e:
            return str(e)
        return None

    docs = os.path.join(ROOT, 'docs')
    with tempfile.TemporaryDirectory() as tmp:
        for name in LIBRARY_TSV:
            mirror(os.path.join(tmp, 'docs'), docs, name)
            lines = open(os.path.join(docs, name), encoding='utf-8').read().split('\n')
            i, cases = _column_cases(lines)
            if not cases:
                bad(f'column gate: {name} has no full data row to change')
            for what, row in cases:
                with open(os.path.join(tmp, 'docs', name), 'w', encoding='utf-8') as f:
                    f.write('\n'.join(lines[:i] + [row] + lines[i + 1:]))
                _column_verdict(name, i, what, lambda: library_error(tmp))

    spec = importlib.util.spec_from_file_location('build_graph_gate', os.path.join(ROOT, 'tools', 'build_graph.py'))
    graph = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(graph)
    real = os.path.join(docs, 'concepts')
    lines = open(os.path.join(real, 'vocabulary.tsv'), encoding='utf-8').read().split('\n')
    i, cases = _column_cases(lines)
    if not cases:
        bad('column gate: concepts/vocabulary.tsv has no full data row to change')
    with tempfile.TemporaryDirectory() as tmp:
        concepts = os.path.join(tmp, 'docs', 'concepts')
        mirror(concepts, real, 'vocabulary.tsv')
        for keep_out in ('tags.tsv', 'review.json'):   # only the vocabulary is read: no tag reaches the empty graph
            if os.path.lexists(os.path.join(concepts, keep_out)):
                os.remove(os.path.join(concepts, keep_out))
        graph.ROOT = tmp

        def graph_error():
            graph.ERRORS.clear()
            graph.build_concepts({}, [], {})
            return graph.ERRORS[0] if graph.ERRORS else None

        for what, row in cases:
            with open(os.path.join(concepts, 'vocabulary.tsv'), 'w', encoding='utf-8') as f:
                f.write('\n'.join(lines[:i] + [row] + lines[i + 1:]))
            _column_verdict('concepts/vocabulary.tsv', i, what, graph_error)


def plans_gate(lib, pages):
    """Reading plans (docs/plans.tsv): each plan the build shows has its page, listing every day once, and the plans'
    check refuses a day whose range is missing, a day dropped, and two days swapped."""
    plans.load(lib)
    if not plans.SHOWN:
        bad('plans gate: no reading plan is shown')
    for plan in plans.SHOWN:
        html = pages.get(plans.path(plan), '')
        found = [int(n) for n in re.findall(r'data-plan-day="(\d+)"', html)]
        if found != list(range(1, len(plan['days']) + 1)):
            bad(f'plans gate: {plans.path(plan)} does not list days 1 to {len(plan["days"])} once each')
    plan = plans.SHOWN[0]
    real = plan['days']
    broken = [dict(real[0], last=len(lib.by_file[real[0]['file']]))] + real[1:]
    for what, ds in (('a range past the chapter end', broken), ('a day dropped', real[1:]), ('two days swapped', [real[1], real[0]] + real[2:])):
        try:
            plans.check(lib, plan, ds)
        except BuildError:
            continue
        bad(f'plans gate: {what} in {plan["id"]} was accepted')


def paths_gate(lib, pages):
    """Reading paths (docs/paths.tsv): each path has its page with every day once, and the paths' check refuses a verse
    that does not exist, one unfit for guidance, one under a caution label, a verse its step's item does not give as a
    line, a step with no counsel, and a verse or a step used twice in one path."""
    paths.load(lib, {p['id'] for p in plans.read(lib.root)})
    if not paths.SHOWN:
        bad('paths gate: no reading path is shown')
        return
    for path in paths.SHOWN:
        html = pages.get(paths.address(path), '')
        found = [int(n) for n in re.findall(r'<li class="plan-day path-day" id="day-(\d+)"', html)]
        if found != list(range(1, len(path['days']) + 1)):
            bad(f'paths gate: {paths.address(path)} does not show days 1 to {len(path["days"])} once each')
    real = paths.SHOWN[0]
    unfit = next(v for v in lib.verses if not v.get('guide_ok'))
    flagged = next(v for v in lib.verses if v.get('guide_ok') and v.get('flag'))
    elsewhere = next(v for v in lib.verses if v.get('guide_ok') and not v.get('flag') and v['status'] in ('print-checked', 'witness-checked')
                     and v['id'] not in paths.lines_of(lib, real['days'][0]['node']))
    swap = lambda **kw: [dict(real['days'][0], **kw)] + [dict(d) for d in real['days'][1:]]
    cases = (('a verse that does not exist', swap(verse='Gita 99.99')),
             ('a verse unfit for guidance', swap(verse=unfit['id'][2:])),
             ('a verse under a caution label', swap(verse=flagged['id'][2:])),
             ('a verse its step does not give as a line', swap(verse=elsewhere['id'][2:])),
             ('a step with no counsel', swap(step='k:no-such-topic')),
             ('a verse used twice', swap(verse=real['days'][1]['verse'], step=real['days'][1]['step'])))
    for what, ds in cases:
        try:
            paths.check(lib, dict(real, days=ds))
        except BuildError:
            continue
        bad(f'paths gate: {what} in {real["id"]} was accepted')


def social_gates(lib):
    """The social kit (tools/make_social.py): its gates on fixed cases (verse gates on real lines, the allowlist's
    refusals, X captions refused and never cut, the no-repeat window across simulated weeks, an exhausted pool left
    empty, a name planted in a caption, alt text, file name or address caught, PNG metadata stripped), with no browser
    and no network; and the no-author rule on every week's manifest made on this machine (social/out/, git-ignored)."""
    import make_social
    for p in make_social.self_test(lib):
        bad(f'social kit: {p}')
    out = make_social.OUT
    for week in sorted(os.listdir(out)) if os.path.isdir(out) else []:
        path = os.path.join(out, week, 'manifest.json')
        if not os.path.isfile(path):
            continue
        m = json.load(open(path, encoding='utf-8'))
        shipped = [{k: p.get(k) for k in ('title', 'link', 'alt', 'channels', 'images')} for p in m['posts'] + (m.get('proposed') or [])]
        for where, hit in make_social.behind_hits(shipped):
            bad(f'social/out/{week}/manifest.json: {where} names someone behind the site ("{hit}")')


def names_no_one(out):
    for folder, _, files in os.walk(out):
        for name in sorted(files):
            if not name.endswith(READABLE):
                continue
            path = os.path.join(folder, name)
            with open(path, encoding='utf-8') as f:
                hit = NO_AUTHOR.search(f.read())
            if hit:
                bad(f'{os.path.relpath(path, out)}: the built site names its owner ("{hit.group(0)}"); the site names no author')


# No built page loads a file from another host. A page may link out (an <a>), and may name its own public address
# (canonical, the share card). The one outside script, Cloudflare Web Analytics, is added by Cloudflare Pages at the
# edge, never written into a built page, and the privacy page names it (Rajesh Namase, 2026-12-05).
LOADS = re.compile(r'<(?:link|script|img|source|iframe|video|audio|object|embed)\b[^>]*?\s(?:src|href|srcset|poster|data)="(https?:)?//[^"]*"[^>]*>', re.I)
OWN_ADDRESS = re.compile(r'<link\b[^>]*\srel="(?:canonical|alternate)"', re.I)


def loads_nothing_from_outside(out):
    for folder, _, files in os.walk(out):
        for name in sorted(files):
            path = os.path.join(folder, name)
            rel = os.path.relpath(path, out)
            if name.endswith('.html'):
                with open(path, encoding='utf-8') as f:
                    for m in LOADS.finditer(f.read()):
                        if not OWN_ADDRESS.match(m.group(0)):
                            bad(f'{rel}: loads a file from another host: {m.group(0)[:120]}')
            elif name.endswith('.css'):
                with open(path, encoding='utf-8') as f:
                    css = f.read()
                if re.search(r'url\(\s*["\']?(?:https?:)?//', css) or re.search(r'@import', css):
                    bad(f'{rel}: a stylesheet loads a file from another host or imports another sheet')
                for ref in re.findall(r'url\("(\.\./fonts/[^"]+)"\)', css):
                    if not os.path.isfile(os.path.normpath(os.path.join(folder, ref))):
                        bad(f'{rel}: names a font file that was not built: {ref}')


def build_manifest(out, strict):
    """The build's manifest names every file it wrote with the file's sha256 (the answer service's two files too), and its audit finds no verse without a
    base edition and no broken relationship (both must be 0; with --strict a non-zero count fails the check)."""
    path = os.path.join(out, audit.NAME)
    if not os.path.isfile(path):
        bad(f'{audit.NAME} is missing (run tools/build_site.py)')
        return
    m = json.load(open(path, encoding='utf-8'))
    if m.get('files') != audit.files(out):
        bad(f'{audit.NAME} does not list every built file with its sha256 (run tools/build_site.py)')
    if m.get('service') != audit.service_files(os.path.join(ROOT, 'service')):
        bad(f'{audit.NAME} does not match service/pack.txt and service/library.mjs (run tools/build_site.py)')
    for key, n in m['audit']['must_be_zero'].items():
        if n and strict:
            bad(f'audit: {key.replace("_", " ")} is {n}, and must be 0 (tools/build_site.py prints which)')


TEXT_FILES = ('.html', '.json', '.xml', '.txt', '.js', '.mjs', '.css', '.svg', '.webmanifest')


def leaks(out, held):
    """Every trace of the held texts in a build: a file named after one of their covers, and in every text file their
    address, a cover file name, or any of their names (id, display name, short name, header label, the name a
    sentence uses), matched as whole words."""
    covers = json.load(open(os.path.join(ROOT, 'docs', 'covers.json'), encoding='utf-8'))
    found = []
    for tid in held:
        r = next(x for x in texts.RECORDS if x['id'] == tid)
        files = {x['file'] for x in covers.get(tid, {}).get('files', []) + covers.get(tid, {}).get('square', {}).get('files', [])}
        names = sorted({tid, r['name'], r['short'], r['in_sentence']} | ({r['nav']} if r['nav'] else set()), key=len, reverse=True)
        words = re.compile(r'(?<![A-Za-z])(?:' + '|'.join(re.escape(n) for n in names) + r')(?![A-Za-z])')
        marks = [texts.HOME[tid] + '/'] + sorted(files)
        for folder, _, names_here in os.walk(out):
            for name in sorted(names_here):
                rel = os.path.relpath(os.path.join(folder, name), out)
                if name in files:
                    found.append(f'{rel} is a cover picture of {tid}')
                if not name.endswith(TEXT_FILES):
                    continue
                with open(os.path.join(folder, name), encoding='utf-8') as f:
                    body = f.read()
                hit = next((m for m in marks if m in body), None) or (words.search(body) or [None])[0]
                if hit:
                    found.append(f'{rel} carries "{hit}" of {tid}')
    return found


def ring_leaks(out, held):
    """A text's own graph (`.tg`, textgraph.py) in a build never holds a held text: not its key on a point or a
    thread, not its name in the ring or in the list of connections beside it."""
    found = []
    for tid in held:
        r = next(x for x in texts.RECORDS if x['id'] == tid)
        marks = [f'"t:{tid}"', f'#id=t:{tid.replace(" ", "%20")}"'] + [f'>{n}<' for n in {r['name'], r['short']}]
        for folder, _, names in os.walk(out):
            if 'index.html' not in names:
                continue
            html = open(os.path.join(folder, 'index.html'), encoding='utf-8').read()
            start = html.find('aria-labelledby="connects"')
            if start < 0:
                continue
            band = html[start:html.find('</section>', html.find('class="tg-words"', start))]
            for m in marks:
                if m in band:
                    found.append(f'{os.path.relpath(folder, out)}/: the text\'s own graph carries {m} of {tid}')
    return found


def text_facts_gate(lib):
    """The two rows of "At a glance" that are not plain counts. Meter: the Gita scans as 646 shloka verses and 55 in
    the long meters, the printed count for the 700 (645 and 55) plus Arjuna's added question (13.0), a shloka; ॐ counts
    as a syllable (17.23). Prose (the Yoga Sutras) gets no row. Part of: a placement without the file that states it,
    naming a file that is not there, or a path outside the repo stops the registry, proved on altered copies of
    docs/texts.json."""
    if textfacts.meters(lib, 'Gita') != (646, 55, 0):
        bad(f'text facts: the Gita scans as {textfacts.meters(lib, "Gita")}, not (646, 55, 0)')
    if textfacts.meters(lib, 'Yoga Sutras') is not None:
        bad('text facts: the Yoga Sutras, prose aphorisms, got a meter row')
    with open(texts.registry.PATH, encoding='utf-8') as f:
        data = json.load(f)
    cases = 0
    for change, why in ((lambda t: t.pop('part_of_from'), 'part_of with no part_of_from'),
                        (lambda t: t.update(part_of_from='scriptures/no-such-file.md'), 'part_of_from naming a missing file'),
                        (lambda t: t.update(part_of_from='../README.md'), 'part_of_from outside the repo')):
        copy = json.loads(json.dumps(data))
        change(next(t for t in copy['texts'] if t.get('part_of')))
        with tempfile.NamedTemporaryFile('w', suffix='.json', delete=False, encoding='utf-8') as tmp:
            json.dump(copy, tmp)
        try:
            texts.registry.load(tmp.name)
            bad(f'text facts: the registry accepted {why}')
        except texts.registry.RegistryError:
            cases += 1
        finally:
            os.unlink(tmp.name)
    return cases


def rings_hold_back(lib):
    """The build can hold back only the texts no advice or ladder rests on, and none of those stands on another text's
    ring, so the held build above cannot show the graph's own filter at work. This does: for every text on some ring,
    each ring it stands on is laid out again with that text taken out of the shown set, and must not carry it."""
    tried = 0
    for t in texts.TEXTS:
        g = textgraph.points(lib, t['id'])
        if g is None:
            continue
        on_ring = [p['key'][2:] for _, _, pts in g['groups'] for p in pts if p['kind'] == 'text']
        for x in on_ring:
            g2 = textgraph.points(lib, t['id'], shown=texts.shown() - {x})
            if g2 is None:
                continue
            tried += 1
            name = lib.nodes['t:' + x]['label']
            keys = {p['key'] for _, _, pts in g2['groups'] for p in pts} | {k for a, b, _, _ in g2['threads'] for k in (a, b)}
            if 't:' + x in keys or any(p['name'] == name for _, _, pts in g2['groups'] for p in pts):
                bad(f'text graph: {t["id"]}\'s ring still shows {x} with {x} held back')
    if not tried:
        bad('text graph: no text stands on another text\'s ring, so the hold-back test of the rings tested nothing')
    return tried


def claims_gate(lib, public, preview):
    """Common claims, checked (docs/myth-checks.tsv, the home page's claims band). A draft row reaches only the
    preview build: no file of `_site` or of the public build of the release-flag test carries its claim or its
    anchor, and while no row is approved neither home page has the band at all. The preview home page has every
    row, each citing its verses by their own addresses. Then the loader's refusals are proved on altered copies of
    the file: a claim of absence from a text the library holds only in part, a verse the library lacks, a verse of
    another text, an unknown status and a dash in the check."""
    rows = lib.myth_checks
    held = [r for r in rows if r['status'] != 'approved']
    for out, name in ((SITE, '_site'), (public, 'the public build')):
        marks = [E_attr(r['claim']) for r in held] + [f'id="claim-{r["id"]}"' for r in held]
        if len(held) == len(rows):
            marks.append('home-claims')
        for folder, _, names in os.walk(out):
            for fname in sorted(names):
                if fname.endswith(TEXT_FILES) and not fname.endswith('.css'):   # the stylesheet names the band's classes in every build
                    body = open(os.path.join(folder, fname), encoding='utf-8').read()
                    hit = next((m for m in marks if m in body), None)
                    if hit:
                        bad(f'claims: {name}, {os.path.relpath(os.path.join(folder, fname), out)} carries "{hit[:60]}" of a draft claim')
    home = open(os.path.join(preview, 'index.html'), encoding='utf-8').read()
    for r in rows:
        if f'id="claim-{r["id"]}"' not in home or E_attr(r['claim']) not in home:
            bad(f'claims: the preview home page lacks the claim {r["id"]}')
        for vid in r['verses']:
            if '#' + urls.anchor(lib.nodes[vid]) + '"' not in home:
                bad(f'claims: the preview home page does not link {vid[2:]} for the claim {r["id"]}')
    if not rows:
        return
    real = os.path.join(ROOT, 'docs', 'myth-checks.tsv')
    lines = open(real, encoding='utf-8').read().split('\n')
    i = next(j for j, line in enumerate(lines) if line.startswith(rows[0]['id'] + '\t'))
    cells = lines[i].split('\t')
    part = next(t for t in texts.ALL if t['id'] not in WHOLE_TEXTS
                and t['id'] in lib.shown and any(v['text'] == t['id'] and v.get('guide_ok') and not v.get('flag') for v in lib.verses))
    part_verse = next(v for v in lib.verses if v['text'] == part['id'] and v.get('guide_ok') and not v.get('flag'))
    other = next(v for v in lib.verses if v['text'] != cells[3] and v['text'] in WHOLE_TEXTS
                 and v.get('guide_ok') and not v.get('flag'))

    def change(**kw):
        c = list(cells)
        for k, val in kw.items():
            c[lib.MYTH_COLUMNS.index(k)] = val
        return '\t'.join(c)
    cases = [('absence from a text held in part', change(verdict='Not in the text', text=part['id'], verses=part_verse['id'][2:]), 'selection'),
             ('a verse the library lacks', change(verses=cells[5] + '; ' + cells[3] + ' 99.99'), 'not a verse of the library'),
             ('a verse of another text', change(verses=other['id'][2:]), 'not a verse of'),
             ('an unknown status', change(status='done'), 'draft or approved'),
             ('a dash in the check', change(check=cells[4].replace(' ', ' -- ', 1)), 'no dash')]
    docs = os.path.join(ROOT, 'docs')
    with tempfile.TemporaryDirectory() as tmp:
        os.makedirs(os.path.join(tmp, 'docs'))
        for entry in os.listdir(docs):
            if entry != 'myth-checks.tsv':
                os.symlink(os.path.join(docs, entry), os.path.join(tmp, 'docs', entry))
        for what, row, want in cases:
            with open(os.path.join(tmp, 'docs', 'myth-checks.tsv'), 'w', encoding='utf-8') as f:
                f.write('\n'.join(lines[:i] + [row] + lines[i + 1:]))
            try:
                Library(tmp)
                bad(f'claims: the loader accepted {what}')
            except BuildError as e:
                if want not in str(e):
                    bad(f'claims: {what} was refused for another reason: {e}')


def release_flag(tmp):
    """A text the registry marks unreleased never reaches the public build, and a preview build brings it in. No
    real text is unreleased today, so the test holds two back (build_site.py --hold): the smallest released text
    that no ladder or dialogue steps into, and the largest one the library can do without (a text whose lines alone
    stand behind some advice, or that a ladder steps into, cannot be held: the build stops, which is its own guard).
    The public build must then carry no trace of either (leaks() above: pages, addresses, data, scripts, stylesheets,
    pictures and names), no verse of them in the search, Ask or graph data, and no line of them in the answer pack;
    the preview build must have their home pages and cover pictures."""
    graph = json.load(open(os.path.join(ROOT, 'docs', 'graph.json'), encoding='utf-8'))
    stepped = {st['v'] for n in graph['nodes'] for st in n.get('steps', [])}
    by_text = collections.defaultdict(list)
    for n in graph['nodes']:
        if n['type'] == 'verse':
            by_text[n['text']].append(n['id'])
    # A text that shares an edition with another released text cannot be held: the shared edition's credit on the
    # Sources page names both (the Niti and Vairagya Shatakas share Telang's 1874 print).
    users = collections.Counter(e for r in texts.RECORDS if r['released'] for e in set(r.get('editions') or []))
    shared = {r['id'] for r in texts.RECORDS if any(users[e] > 1 for e in set(r.get('editions') or []))}
    # Nor can one that the notes of another released text's edition name (the 1925 print of the 108 Upanishads is a base
    # for some texts and the witness for others): that note stays on the Sources page while the text is held.
    editions = {e['id']: json.dumps(e, ensure_ascii=False) for e in json.load(open(os.path.join(ROOT, 'docs', 'editions.json'), encoding='utf-8'))['editions']}
    shared |= {r['id'] for r in texts.RECORDS if any(re.search(rf"\b{re.escape(r['id'])}\b", editions[e]) for e in users if e not in (r.get('editions') or []))}
    plain = sorted((r['id'] for r in texts.RECORDS if r['released'] and not r.get('parts') and r['id'] not in shared
                    and not stepped & set(by_text[r['id']])),
                   key=lambda t: (len(by_text[t]), t))
    if len(plain) < 2:
        sys.exit('check_site: fewer than two released texts are free of ladders and dialogues to hold back for the release-flag test')
    build = os.path.join(ROOT, 'tools', 'build_site.py')
    out, svc, prev = (os.path.join(tmp, name) for name in ('held', 'held-service', 'held-preview'))
    # A released guide is held back the same way, so the guide flag is tested even once every guide is released.
    held_guides = [g['slug'] for g in guides.read(ROOT) if g['released']][:1]
    hg = [a for slug in held_guides for a in ('--hold-guide', slug)]
    held = None
    for big in reversed(plain[1:]):   # the largest the build accepts
        run = subprocess.run([sys.executable, '-I', '-B', build, '--hold', plain[0], '--hold', big, *hg, '--site-url', 'https://example.org/library',
                              '--out', out, '--service-out', svc], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if run.returncode == 0:
            held = [plain[0], big]
            break
    if held is None:
        sys.exit(f'check_site: the build refused to hold back {plain[0]} with any other text')
    subprocess.run([sys.executable, '-I', '-B', build, *[a for t in held for a in ('--hold', t)], '--preview', '--out', prev, '--service-out', svc + '-p'],
                   check=True, stdout=subprocess.DEVNULL)
    print(f'release flag: held back {" and ".join(f"{t} ({len(by_text[t])} verses)" for t in held)}', file=sys.stderr)
    for problem in leaks(out, held):
        bad(f'release flag: {problem}, which is unreleased')
    for problem in ring_leaks(out, held):
        bad(f'release flag: {problem}, which is unreleased')
    data = os.path.join(out, 'assets', 'data')
    search = json.load(open(os.path.join(data, 'search.json'), encoding='utf-8'))
    ask = json.load(open(os.path.join(data, 'ask.json'), encoding='utf-8'))
    library = json.load(open(os.path.join(data, 'library.json'), encoding='utf-8'))
    pack = open(os.path.join(svc, 'pack.txt'), encoding='utf-8').read()
    covers = json.load(open(os.path.join(ROOT, 'docs', 'covers.json'), encoding='utf-8'))
    for tid in held:
        home = texts.HOME[tid] + '/'
        if any(v['x'] == tid for v in search['v']) or any(t == tid for _, t in search['alias']) or tid in search['pig'] or tid in ask['pig']:
            bad(f'release flag: the search or Ask data names {tid}, which is unreleased')
        if f't:{tid}' in library['ids']:
            bad(f'release flag: the graph data lists {tid}, which is unreleased')
        if any(row.split(' | ')[1].startswith(tid + ' ') for row in pack.split('\n') if re.match(r'\d+ \| ', row)):
            bad(f'release flag: the answer pack holds a line of {tid}, which is unreleased')
        if not os.path.isfile(os.path.join(prev, *home.split('/'), 'index.html')):
            bad(f'release flag: the preview build has no home page for {tid}')
        for x in covers.get(tid, {}).get('files', []):
            if not os.path.isfile(os.path.join(prev, 'assets', 'img', 'covers', x['file'])):
                bad(f'release flag: the preview build lacks the cover picture {x["file"]}')
    return out, prev, held_guides


# The technical SEO gate (plan v2, 7.3.5) builds the site with this address. The real one waits on the domain
# (Rajesh Namase, 2026-11-20: localhost until the domain is chosen); the gate tests the mechanism, not the name.
GATE_URL = 'https://example.org/library/'
NOINDEX = re.compile(r'<meta name="robots" content="[^"]*\bnoindex\b')
# Structured data the site may carry: each type only where it repeats what the page shows. Organization waited on the
# site's name (Rajesh Namase, 2026-11-21); with the name chosen, the home page carries WebSite and Organization as one
# @graph (specification.website checklist, Rajesh Namase, 2026-12-12). No type is added for a rich result alone.
SCHEMA_TYPES = {'BreadcrumbList'}
SITE_TYPES = ['WebSite', 'Organization']


def _headline_rows():
    """docs/headlines.tsv as verse id -> (headline, status), read here without the builder's checks."""
    from sitegen.tsv import tsv_rows
    return {cells[0]: (cells[1], cells[2]) for _, cells in tsv_rows(os.path.join(ROOT, 'docs', 'headlines.tsv'), ['id', 'headline', 'status'])}


HEAD = re.compile(r'<article class="rv[^"]*" id="([^"]+)"><h3 class="rv-num"><a [^>]*>[^<]*</a>(?: <span class="rv-head">([^<]*)</span>)?</h3>')


def headline_gates(lib, site, preview):
    """Verse headlines (docs/headlines.tsv). In the public build (`site`) every verse heading carries its headline
    exactly when the row is approved, and no file the build writes holds the words of a headline still marked draft:
    pages, data, scripts and the not-found page alike. The preview build carries every row, draft or approved, on its
    verse. Then the builder's check is run on altered copies of the file, so each refusal is proved."""
    rows = _headline_rows()
    drafts = sorted({h for h, status in rows.values() if status == 'draft'})
    for name, out, shown in (('_site', site, ('approved',)), ('preview build', preview, ('approved', 'draft'))):
        pages = built_pages(out)
        seen = 0
        for v in lib.verses:
            page = pages.get(urls.chapter(v))
            if page is None:
                continue
            found = {a: h for a, h in HEAD.findall(page)}
            anchor = urls.anchor(v)
            if anchor not in found:
                bad(f'headlines: {name}, {v["id"]} has no verse heading the gate can read')
                continue
            want = rows[v['id']][0] if v['id'] in rows and rows[v['id']][1] in shown else ''
            got = unescape(found[anchor] or '')
            if got != want:
                bad(f'headlines: {name}, {v["id"]} shows {got!r}, and its row asks for {want!r}')
            seen += bool(got)
        if name == 'preview build' and rows and not seen:
            bad('headlines: the preview build shows no headline at all, so the draft gate tested nothing')
    blobs = []
    for folder, _, files in os.walk(site):
        for f in files:
            if f.endswith(('.html', '.json', '.js', '.mjs', '.txt', '.xml', '.css')):
                blobs.append(open(os.path.join(folder, f), encoding='utf-8', errors='replace').read())
    every = '\x00'.join(blobs)
    # A headline that repeats words of a meaning or another of our texts word for word (A lamp sheltered from the wind
    # does not flicker) is found in those texts too: for it, only the headline standing as a whole value counts, as an
    # element's whole text or a whole string in a data file.
    words = '\x00'.join(n.get('en', '') + '\x00' + n.get('label', '') for n in lib.all_verses.values())
    leaked = [h for h in drafts if (f'>{h}<' in every or f'"{h}"' in every) if h in words] + \
             [h for h in drafts if h not in words and h in every]
    if leaked:
        bad(f'headlines: _site holds {len(leaked)} headline(s) still marked draft, for example {leaked[0]!r}')
    # The builder's refusals, each proved on an altered copy of the file.
    real = open(os.path.join(ROOT, 'docs', 'headlines.tsv'), encoding='utf-8').read().split('\n')
    first = next(i for i, line in enumerate(real) if line.startswith('v:'))
    vid, text, status = real[first].split('\t')
    other = next(n['id'] for n in lib.all_verses.values() if n['text'] != vid.split(' ')[0][2:] and n['text'] not in lib.HEADLINE_TEXTS)
    cases = [('an unknown verse', [f'v:Nowhere 1.1\t{text}\t{status}'], 'unknown verse'),
             ('a verse listed twice', [real[first]], 'listed twice'),
             ('a status of its own', [f'{vid}\t{text}\tdone'], 'status is draft or approved'),
             ('ten words', [f'{vid}\tOne two three four five six seven eight nine ten\t{status}'], '10 words'),
             ('two words', [f'{vid}\tToo short\t{status}'], '2 words'),
             ('a full stop', [f'{vid}\t{text}.\t{status}'], 'letters, digits, spaces'),
             ('a quotation mark', [f'{vid}\tThe word "this" stands here\t{status}'], 'letters, digits, spaces'),
             ('an apostrophe', [f'{vid}\tThe teacher\'s word stands here\t{status}'], 'letters, digits, spaces'),
             ('a spaced hyphen', [f'{vid}\tWords here - and words there\t{status}'], 'plain speech'),
             ('an em dash', [f'{vid}\tWords here\u2014and words there\t{status}'], 'plain speech'),
             ('a capital the meaning lacks', [f'{vid}\tWords about the Moonbeam here\t{status}'], 'sentence case'),
             ('a lower-case opening', [f'{vid}\twords about the theme here\t{status}'], 'opens with a capital'),
             ('a headline on one verse of another text', [f'{other}\tWords about the theme here\tdraft'], 'no headline')]
    lines_without = real[:first] + real[first + 1:]
    def library_error(tmp):
        try:
            Library(tmp)
        except BuildError as e:
            return str(e)
        return None
    with tempfile.TemporaryDirectory() as tmp:
        docs = os.path.join(tmp, 'docs')
        os.makedirs(docs)
        for entry in os.listdir(os.path.join(ROOT, 'docs')):
            if entry != 'headlines.tsv':
                os.symlink(os.path.join(ROOT, 'docs', entry), os.path.join(docs, entry))
        for what, add, expect in cases:
            body = (real if what == 'a verse listed twice' else lines_without)[:]
            body[first:first] = add
            with open(os.path.join(docs, 'headlines.tsv'), 'w', encoding='utf-8') as f:
                f.write('\n'.join(body))
            err = library_error(tmp)
            if err is None or expect not in err:
                bad(f'headlines: a file with {what} was {"accepted" if err is None else "refused as " + repr(err)}; it must be refused ({expect})')
        with open(os.path.join(docs, 'headlines.tsv'), 'w', encoding='utf-8') as f:
            f.write('\n'.join(lines_without))
        err = library_error(tmp)
        if err is None or 'no headline' not in err:
            bad(f'headlines: a file missing one verse of a text with headlines was {"accepted" if err is None else "refused as " + repr(err)}')
    return len(drafts), len(rows) - len(drafts)


def built_pages(out):
    """Every page of a build: folder address -> HTML."""
    found = {}
    for folder, _, files in os.walk(out):
        if 'index.html' in files:
            rel = os.path.relpath(folder, out).replace(os.sep, '/')
            found['' if rel == '.' else rel + '/'] = open(os.path.join(folder, 'index.html'), encoding='utf-8').read()
    return found


def images_sized(out):
    """Every <img> in every HTML file of a build carries width, height and alt (alt="" for a picture that only decorates)."""
    flagged = 0
    for folder, _, files in os.walk(out):
        for name in sorted(files):
            if not name.endswith('.html'):
                continue
            path = os.path.join(folder, name)
            for tag in re.findall(r'<img\b[^>]*>', open(path, encoding='utf-8').read()):
                missing = [a for a in ('width', 'height', 'alt') if not re.search(rf'\s{a}="', tag)]
                if missing:
                    flagged += 1
                    bad(f'{os.path.relpath(path, out)}: an image without {", ".join(missing)}: {tag[:100]}')
    return flagged


def orphans(pages, links):
    """Pages no crawler can reach: every page must be reachable from the home page through plain <a href> links
    (`links`: page -> the built pages it links to, as main() collects them)."""
    seen, todo = {''}, ['']
    while todo:
        for target in links.get(todo.pop(), ()):
            if target not in seen:
                seen.add(target)
                todo.append(target)
    lost = sorted(set(pages) - seen)
    for p in lost:
        bad(f'{p}: an orphan page, reached by no <a href> from the home page')
    return len(lost)


# An executable inline script: no src, and not a JSON data block. The Content-Security-Policy refuses every one.
INLINE_SCRIPT = re.compile(r'<script(?![^>]*\ssrc=)(?![^>]*\stype="application/(?:ld\+)?json")[^>]*>')


def headers_gate(out, prefix):
    """The _headers file Cloudflare Pages serves (sitegen/release.py): the security headers on every path, noindex on
    both pages.dev addresses and on every built folder docs/release.json has not released, none on a released one; no
    page carries an executable inline script, which the Content-Security-Policy would refuse. Returns the count flagged."""
    n = 0

    def flag(msg):
        nonlocal n
        n += 1
        bad(msg)

    path = os.path.join(out, '_headers')
    if not os.path.exists(path):
        flag('_headers is missing')
        return n
    text = open(path, encoding='utf-8').read()
    rules, current = {}, None
    for line in text.splitlines():
        if len(line) > release.MAX_LINE:
            flag(f'_headers: a line over {release.MAX_LINE} characters')
        if line and not line.startswith(' '):
            current = rules.setdefault(line.strip(), [])
        elif line.strip() and current is not None:
            current.append(line.strip())
    if len(rules) > release.MAX_RULES:
        flag(f'_headers: {len(rules)} rules, over {release.MAX_RULES}')
    if not any(h.startswith('Content-Security-Policy:') for h in rules.get('/*', [])):
        flag('_headers: no Content-Security-Policy on /*')
    noindex = lambda rule: 'X-Robots-Tag: noindex' in rules.get(rule, [])
    for rule in ('https://:project.pages.dev/*', 'https://:version.:project.pages.dev/*', f'{prefix}assets/*'):
        if not noindex(rule):
            flag(f'_headers: {rule} is not noindex')
    indexed = release.load(ROOT)
    folders = {release.folder(p) for p in built_pages(out)} - {''}
    for f in sorted(folders):
        if (f in indexed) == noindex(f'{prefix}{f}/*'):
            flag(f'_headers: {prefix}{f}/ is {"released" if f in indexed else "not released"} in docs/release.json, '
                 f'yet its noindex rule says the opposite')
    for folder, _, files in os.walk(out):
        for name in files:
            if name.endswith('.html'):
                with open(os.path.join(folder, name), encoding='utf-8') as fh:
                    if INLINE_SCRIPT.search(fh.read()):
                        flag(f'{os.path.relpath(os.path.join(folder, name), out)}: an inline script, which the Content-Security-Policy refuses')
    return n


def seo_gate(out):
    """The technical SEO gate on a build made with a public address (GATE_URL): a self-referencing canonical on every
    page search engines may index and none on a page marked noindex; a sitemap that lists exactly the indexable pages,
    once each, each with its canonical address and a real lastmod; the not-found page marked noindex and kept out of
    the sitemap; robots.txt naming the sitemap; structured data of an allowed type only, the breadcrumb data saying what
    the visible breadcrumbs say. Returns the count each part flagged."""
    import datetime
    counts = collections.Counter(dict.fromkeys(('canonical', 'sitemap', 'lastmod', '404', 'schema'), 0))

    def flag(part, msg):
        counts[part] += 1
        bad(msg)

    pages = built_pages(out)
    noindex = {p for p, html in pages.items() if NOINDEX.search(html)}
    # Pages in a folder not yet released (docs/release.json): live, served with an X-Robots-Tag noindex header, kept
    # out of the sitemap, yet they keep their self-canonical, which is right on the day the folder is released.
    indexed = release.load(ROOT)
    held = {p for p in pages if not release.released(p, indexed)} - noindex
    for p, html in sorted(pages.items()):
        canon = re.findall(r'<link rel="canonical" href="([^"]*)"', html)
        if p in noindex:
            if canon:
                flag('canonical', f'{p}: marked noindex, yet names a canonical address')
        elif canon != [GATE_URL + p]:
            flag('canonical', f'{p}: canonical {canon!r}, expected one, its own address {GATE_URL + p}')
    lost = open(os.path.join(out, '404.html'), encoding='utf-8').read() if os.path.exists(os.path.join(out, '404.html')) else ''
    if not NOINDEX.search(lost):
        flag('404', '404.html is not marked noindex')
    if re.search(r'<link rel="canonical"', lost):
        flag('404', '404.html names a canonical address')
    # The sitemap: exactly the indexable pages, each once, with its canonical address and a date that is real.
    path = os.path.join(out, 'sitemap.xml')
    entries = re.findall(r'<url>(.*?)</url>', open(path, encoding='utf-8').read(), re.S) if os.path.exists(path) else []
    if not entries:
        flag('sitemap', 'sitemap.xml is missing or empty')
    today = datetime.datetime.now(datetime.timezone.utc).date().isoformat()   # lastmod dates are UTC (sitegen/lastmod.py)
    listed = collections.Counter()
    for e in entries:
        loc = re.search(r'<loc>([^<]*)</loc>', e)
        mod = re.search(r'<lastmod>([^<]*)</lastmod>', e)
        loc = unescape(loc.group(1)) if loc else ''
        p = loc[len(GATE_URL):] if loc.startswith(GATE_URL) else None
        listed[p] += 1
        if p is None or p not in pages:
            flag('sitemap', f'sitemap.xml lists {loc!r}, which is not a page of the build')
        elif p in noindex:
            flag('sitemap', f'sitemap.xml lists {loc}, a page marked noindex')
        elif p in held:
            flag('sitemap', f'sitemap.xml lists {loc}, in a folder docs/release.json has not released')
        if not mod or not re.fullmatch(r'\d{4}-\d{2}-\d{2}', mod.group(1)) or not '2025-01-01' <= mod.group(1) <= today:
            flag('lastmod', f'sitemap.xml: {loc} has no real lastmod ({mod.group(1) if mod else "none"})')
    for p, n in listed.items():
        if n > 1:
            flag('sitemap', f'sitemap.xml lists {GATE_URL}{p} {n} times')
    for p in sorted(set(pages) - noindex - held - set(listed)):
        flag('sitemap', f'sitemap.xml leaves out {p}, a page search engines may index')
    robots = os.path.join(out, 'robots.txt')
    if not os.path.exists(robots) or f'Sitemap: {GATE_URL}sitemap.xml' not in open(robots, encoding='utf-8').read():
        flag('sitemap', 'robots.txt does not name the sitemap')
    # Structured data: an allowed type, and breadcrumb data that is the visible trail, step by step.
    for p, html in sorted(pages.items()):
        blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)
        for raw in blocks:
            try:
                ld = json.loads(raw)
            except ValueError:
                flag('schema', f'{p}: structured data that is not JSON')
                continue
            if '@graph' in ld:
                kinds = [x.get('@type') for x in ld['@graph']]
                if p != '' or kinds != SITE_TYPES:
                    flag('schema', f'{p}: a @graph of {kinds}; the home page alone carries {SITE_TYPES}')
                elif any(x.get('url') != GATE_URL or x.get('name') != 'Vivek Sarita' for x in ld['@graph']):
                    flag('schema', f'{p}: the site data names a different site or address than {GATE_URL}')
                continue
            kind = ld.get('@type')
            if kind not in SCHEMA_TYPES:
                flag('schema', f'{p}: structured data of type {kind!r}, which the site does not carry ({sorted(SCHEMA_TYPES)})')
                continue
            nav = re.search(r'<nav class="crumbs"[^>]*><ol>(.*?)</ol></nav>', html, re.S)
            if not nav:
                flag('schema', f'{p}: breadcrumb data with no visible breadcrumbs')
                continue
            seen = []
            for item in re.findall(r'<li[^>]*>(.*?)</li>', nav.group(1), re.S):
                a = re.fullmatch(r'<a\b[^>]*\shref="([^"]*)"[^>]*>(.*?)</a>', item, re.S)
                if a:
                    seen.append((unescape(re.sub(r'<[^>]+>', '', a.group(2))), urljoin(GATE_URL + p, unescape(a.group(1)))))
                else:
                    seen.append((unescape(re.sub(r'<[^>]+>', '', item)), GATE_URL + p))
            data = [(x.get('name'), x.get('item')) for x in sorted(ld.get('itemListElement', []), key=lambda x: x.get('position', 0))]
            if data != seen:
                flag('schema', f'{p}: the breadcrumb data says {data}, the page shows {seen}')
    return counts


def main():
    strict = '--strict' in sys.argv
    lib = Library(ROOT)
    caution.load(lib)
    print(f'text graph: {rings_hold_back(lib)} rings laid out again with a text held back, none shows it', file=sys.stderr)
    print(f'text facts: Gita meter pinned, prose unscanned, {text_facts_gate(lib)} unsourced placements refused', file=sys.stderr)
    pages = built_pages(SITE)
    ids = {path: set(re.findall(r'\sid="([^"]+)"', html)) for path, html in pages.items()}
    titles, descriptions, links, soon, sizes = collections.Counter(), collections.Counter(), collections.defaultdict(set), 0, []

    for path, html in sorted(pages.items()):
        sizes.append((len(html.encode('utf-8')), path))
        if '�' in html:
            bad(f'{path}: garbled text (a replacement character)')
        if ' data-was="' in html or 'assets/design/' in html:
            bad(f'{path}: this is a build made with --design, which is for judging open choices and never for publishing')
        if len(re.findall(r'<h1[\s>]', html)) != 1:
            bad(f'{path}: {len(re.findall(r"<h1[ >]", html))} h1 elements')
        title = re.search(r'<title>(.*?)</title>', html, re.S)
        titles[title.group(1) if title else ''] += 1
        if title and title.group(1).count('Vivek Sarita') > 1:
            bad(f'{path}: the title names the site twice: {title.group(1)!r}')
        description = re.search(r'<meta name="description" content="([^"]*)"', html)
        descriptions[description.group(1) if description else ''] += 1
        if not description or len(description.group(1)) < 40:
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
            links[path].add(folder)
            if folder not in pages:
                bad(f'{path}: link to a missing page: {href}')
            elif frag and not frag.startswith(('q=', 'id=')) and frag not in ids[folder]:
                bad(f'{path}: link to a missing anchor: {href}')

    for title, n in titles.items():
        if n > 1 or not title:
            bad(f'{n} pages share the title {title!r}')
    for description, n in descriptions.items():
        if n > 1:
            bad(f'{n} pages share the description {description[:80]!r}')
    gate = collections.Counter(description=sum(n for n in descriptions.values() if n > 1), orphan=orphans(pages, links))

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
    data = {name: json.load(open(os.path.join(SITE, 'assets', 'data', name + '.json'), encoding='utf-8')) for name in ('ask', 'search', 'library')}
    for v in data['ask']['v']:
        if not by_ref[v['r']]['guide_ok']:
            bad(f'ask.json holds a line unfit for guidance: {v["r"]}')
    # library.json: a verse may stand at the center of the connection map, or be told as an answer, only when its
    # flag says it is fit for guidance; the flag must match the graph, verse by verse.
    lg = data['library']
    first = len(lg['ids'])
    reading = pages_graph.reading(lib)
    if len(lg['g']) != len(reading) or lg['l'][first:] != [v['ref'] for v in reading]:
        bad('library.json: its verses are not the library\'s verses in reading order')
    else:
        for v, flag in zip(reading, lg['g']):
            if (flag == '1') != bool(v['guide_ok']):
                bad(f'library.json marks {v["id"]} as {"fit" if flag == "1" else "unfit"} for guidance, and the graph does not')
    # library.json: a saying is a public point only when its row is Verified, in every tradition. A Not
    # verified saying stays out whole: no point, no words, no tie to it.
    listed = [nid for nid, kind in zip(lg['ids'], lg['k']) if kind == 'y']
    verified = sorted(n['id'] for n in lib.of_type('saying') if n.get('verified'))
    if sorted(listed) != verified:
        bad(f'library.json: its sayings are not the Verified sayings ({len(listed)} listed, {len(verified)} verified)')
    raw_library = open(os.path.join(SITE, 'assets', 'data', 'library.json'), encoding='utf-8').read()
    for n in lib.of_type('saying'):
        if not n.get('verified') and n['label'] in raw_library:
            bad(f'library.json holds the words of a Not verified saying: {n["id"]}')
    # The longer answers and the next steps live in answer-text.json, never in ask.json (whose guidance content
    # names the build the answer service's pack carries); each belongs to a situation or topic that has advice.
    text = json.load(open(os.path.join(SITE, 'assets', 'data', 'answer-text.json'), encoding='utf-8'))
    advised = {x['i'] for group in ('s', 'k') for x in data['ask'][group] if 'c' in x}
    for x in (x for group in ('s', 'k') for x in data['ask'][group]):
        if 'x' in x or 'n' in x:
            bad(f'ask.json carries a longer answer or next steps for {x["i"]}; they belong in answer-text.json')
    for i, row in text.items():
        if i not in advised:
            bad(f'answer-text.json has text for {i}, which has no advice in ask.json to open the answer')
        if 'n' in row and len(row['n']) != 2:
            bad(f'answer-text.json: {i} has {len(row["n"])} next steps; a course has two after today\'s')

    # The answer service's copy of the library: the pack carries the site's build id, holds only lines fit
    # for guidance, and names each by its place in ask.json (so a mark the model writes draws that very line
    # on the page); library.mjs carries the same pack, byte for byte.
    service = {name: os.path.join(ROOT, 'service', name) for name in ('pack.txt', 'library.mjs')}
    if not all(map(os.path.exists, service.values())):
        bad('service/pack.txt or service/library.mjs is missing (run tools/build_site.py)')
    else:
        packed = open(service['pack.txt'], encoding='utf-8').read()
        if packed.partition('\n')[0] != f"BUILD {data['ask']['id']}":
            bad(f"the answer pack is not build {data['ask']['id']} (run tools/build_site.py)")
        section, rows = '', 0
        for row in packed.split('\n'):
            if row.startswith('LINES:'):
                section = 'lines'
            elif not row.strip():
                section = ''
            elif section == 'lines':
                rows += 1
                num, ref = row.split(' | ')[:2]
                v = data['ask']['v'][int(num)] if int(num) < len(data['ask']['v']) else None
                if v is None or v['r'] != ref:
                    bad(f'the answer pack names a line by a number that means another line on the page: {row[:60]}')
                elif not by_ref[ref]['guide_ok']:
                    bad(f'the answer pack holds a line unfit for guidance: {ref}')
        if not rows:
            bad('the answer pack holds no lines')
        # Every saying the pack lists says something, and a situation names only a saying the pack lists.
        listed = set()
        for row in packed.split('\n'):
            m = re.fullmatch(r's(\d+) \| ([^|]+) \|(.*)', row)
            if m:
                listed.add(int(m.group(1)))
                if not m.group(3).strip():
                    bad(f'the answer pack lists a saying with nothing after its name: {row}')
        for n, y in enumerate(data['ask']['y']):   # one with a meaning, or English words that are their own meaning
            if (y['m'] or not y.get('g')) and n not in listed:
                bad(f'the answer pack leaves out saying s{n}, which has something to say: {y["w"]}')
        for n in re.findall(r'\| saying s(\d+) \|', packed):
            if int(n) not in listed:
                bad(f'a situation in the answer pack names saying s{n}, which the pack does not list')
        module = open(service['library.mjs'], encoding='utf-8').read()
        if f'export const BUILD = "{data["ask"]["id"]}";' not in module or f'export const PACK = {json.dumps(packed, ensure_ascii=False)};' not in module:
            bad('service/library.mjs does not carry the same build and pack (run tools/build_site.py)')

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
    # The pages library.json names: every point's page, every chapter and area, and every verse's place, which the
    # page builds as the chapter's address and 'v' plus the reference made into a slug (graph.js, slug()).
    for target in lg['u']:
        if target and not target.startswith('#'):
            data_path('library.json', target)
    for _, target in lg['chap']:
        data_path('library.json', target)
    for target in lg['areap']:
        data_path('library.json', target)
    js_slug = lambda r: re.sub(r'^-+|-+$', '', re.sub(r'[^a-z0-9]+', '-', r.lower().replace("'", '')))
    for k, v in enumerate(reading):
        built = lg['chap'][lg['vc'][k]][1] + '#v' + js_slug(v['ref'])
        if built != urls.verse(v):
            bad(f'library.json: the page would send {v["id"]} to {built}, and its place is {urls.verse(v)}')
            break
    for a, b in lg['presets']:
        if a not in lg['ids'] or b not in lg['ids']:
            bad(f'library.json: a preset names a point that is not listed: {a} or {b}')
    missing = os.path.join(SITE, '404.html')
    lost = open(missing, encoding='utf-8').read() if os.path.exists(missing) else ''
    if not re.search(r'<meta name="description" content="[^"]{40,}"', lost):
        bad('404.html is missing, or its description is very short')
    # A miss can be at any depth, so every address on the not-found page starts at the top of the site.
    for href in re.findall(r'(?:href|src)="([^"]*)"', lost):
        if re.match(r'[a-z][a-z0-9+.-]*:', href) or href.startswith('#'):
            continue
        if not href.startswith('/'):
            bad(f'404.html: an address that depends on where the miss happened: {href}')
        elif not os.path.exists(os.path.join(SITE, href.lstrip('/').partition('#')[0].partition('?')[0])):
            bad(f'404.html: address of a missing file: {href}')

    # Scripts and stylesheets carry ?v=<hash of web/js and web/css> (layout.asset_version), so a browser holding an
    # old copy fetches the new one; every import between scripts carries the same version, or a module would load twice.
    ver = set(re.findall(r'assets/(?:js|css)/[\w.-]+\.(?:js|css)\?v=([0-9a-f]{10})"', pages['']))
    if len(ver) != 1:
        bad(f'home page: scripts and stylesheets must carry one ?v= version, found {sorted(ver) or "none"}')
    for p, html in pages.items():
        if re.search(r'assets/(?:js|css)/[\w.-]+\.(?:js|css)"', html):
            bad(f'{p or "home"}: a script or stylesheet address without ?v=')
            break
    for name in sorted(os.listdir(os.path.join(SITE, 'assets', 'js'))):
        code = open(os.path.join(SITE, 'assets', 'js', name), encoding='utf-8').read()
        for spec in re.findall(r"""(?:\bfrom\s*|\bimport\s*\(\s*|\bimport\s+)['"](\.\.?/[^'"]+\.js[^'"]*)['"]""", code):
            if ver and not spec.endswith(f'?v={next(iter(ver))}'):
                bad(f'assets/js/{name}: an import without this build\'s ?v=: {spec}')

    # Today's verse: one file per line of the round, each fit for guidance, each link good from the home page.
    days = os.path.join(SITE, 'assets', 'data', 'today')
    round_ = int(re.search(r'data-days="(\d+)"', pages['']).group(1))
    if sorted(os.listdir(days), key=lambda f: int(f.partition('.')[0])) != [f'{i}.html' for i in range(round_)] or round_ < 28:
        bad(f'today: the home page promises {round_} lines and the files do not match, or the round is under four weeks')
    for name in os.listdir(days):
        html = open(os.path.join(days, name), encoding='utf-8').read()
        ref = re.search(r'<p class="verse-ref"><a[^>]*>([^<]+)</a>', html)
        v = by_ref.get(ref.group(1).replace('&#x27;', "'").replace('&amp;', '&')) if ref else None
        if v is None or not v['guide_ok']:
            bad(f'today/{name}: no verse, or a line unfit for guidance')
        for href in re.findall(r'<a\b[^>]*?\shref="([^"]*)"', html):
            data_path(f'today/{name}', href)

    # The same inputs give the same bytes. Each build also rewrites the service's files, which must come out
    # the same every time and match what is there now (a cache hit needs the very same prefix bytes).
    def service_bytes():
        return {name: open(p, 'rb').read() if os.path.exists(p) else None for name, p in service.items()}
    service_now = service_bytes()
    build = os.path.join(ROOT, 'tools', 'build_site.py')
    with tempfile.TemporaryDirectory() as tmp:
        # Determinism: a second build, made now, equals _site byte for byte (the first build: CI's, or the one you
        # just ran). A difference means the build is not deterministic, or _site is stale.
        second = os.path.join(tmp, 'second')
        subprocess.run([sys.executable, '-I', '-B', build, '--out', second], check=True, stdout=subprocess.DEVNULL)
        if service_bytes() != service_now:
            bad('the second build wrote other bytes to service/ than are there now (run tools/build_site.py, then check again)')

        def differ(cmp):
            return cmp.diff_files + cmp.left_only + cmp.right_only + [f for sub in cmp.subdirs.values() for f in differ(sub)]
        changed = differ(filecmp.dircmp(second, SITE))
        if changed:
            bad(f'a second build differs from _site: the build is not deterministic, or _site is stale (run tools/build_site.py): {changed[:5]}')
        # The two builds of the release-flag test, with one text held back, serve the other checks too: the public
        # one is built with the public address, the other is the preview build.
        named, preview, held_guides = release_flag(tmp)
        guides_gate(lib, named, preview, held_guides)
        stories_gate(lib, named, preview)
        claims_gate(lib, named, preview)
        # Books not yet checked (shelf/) stay out of everything an answer is made from, in the public and the preview build.
        found, said = check_shelf.problems(ROOT, SITE, preview, service=[os.path.join(tmp, 'held-service-p', f) for f in ('pack.txt', 'library.mjs')])
        for p in found:
            bad(p)
        print(said if not found else 'reading shelf: see the problems below', file=sys.stderr)
        print('headlines: {} draft, {} approved; drafts only in the preview build'.format(*headline_gates(lib, SITE, preview)), file=sys.stderr)
        intro_gates(named, preview)
        theme_opening_gates(named, preview)
        # With the public address given, the not-found page starts its addresses at the site's own folder.
        if 'href="/library/search/"' not in open(os.path.join(named, '404.html'), encoding='utf-8').read():
            bad('with --site-url, the not-found page does not start its addresses at the site folder')
        # The technical SEO gate runs on a whole public build, every text shown, made twice: the sitemap's dates come
        # from git, and two builds of one checkout must still be the same bytes.
        public = [os.path.join(tmp, name) for name in ('public', 'public-again')]
        for where in public:
            subprocess.run([sys.executable, '-I', '-B', build, '--site-url', GATE_URL, '--out', where, '--service-out', where + '-service'],
                           check=True, stdout=subprocess.DEVNULL)
        changed = differ(filecmp.dircmp(*public))
        if changed:
            bad(f'two builds with a public address differ: the build is not deterministic: {changed[:5]}')
        gate.update(seo_gate(public[0]))
        gate['headers'] = headers_gate(public[0], '/library/')
        gate['image'] = images_sized(public[0])
        print('seo gate: ' + ', '.join(f'{k} {v}' for k, v in sorted(gate.items())), file=sys.stderr)
        # The preview build names index.html in every folder link: each must be a file that exists.
        for folder, _, files in os.walk(preview):
            if 'index.html' not in files:
                continue
            html = open(os.path.join(folder, 'index.html'), encoding='utf-8').read()
            for href in re.findall(r'<a\b[^>]*?\shref="([^"#]+)', html):
                if not re.match(r'[a-z][a-z0-9+.-]*:', href) and not os.path.isfile(os.path.normpath(os.path.join(folder, href))):
                    bad(f'preview build, {os.path.relpath(folder, preview)}: link to a missing file: {href}')

    build_manifest(SITE, strict)
    painted_covers(SITE)
    reading_paintings(SITE)
    crisis_gates(SITE)
    opening_gates()
    column_gates()
    guide_gates()
    sayings_gate()
    social_gates(lib)
    plans_gate(lib, pages)
    paths_gate(lib, pages)
    names_no_one(SITE)
    loads_nothing_from_outside(SITE)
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
