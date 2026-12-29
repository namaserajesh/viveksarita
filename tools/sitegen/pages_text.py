"""A text's home, the shelf of texts, and the Scriptures section's first page."""
import re
from html import escape as E

from . import chapters, charts, covers, plans, textfacts, textgraph, texts, urls
from . import components as C
from .model import BuildError
from .layout import page


# The home page's shelf in its bento, by place among the full texts: the first large, four medium, then wide.
BENTO = ['book-big', 'book-m', 'book-m', 'book-m', 'book-m']


def _tail(at, total):
    """The classes that keep the bento's last row full (Rajesh Namase, 2026-12-11: a lone cover in the last row left an
    empty space beside it). Wide, the covers after the first five go three to a row: one left over makes the last
    four go four to a row (`book-w4`), two left over go half and half (`book-w2`). Medium, the covers after the
    first go two to a row: an odd one out spans the row (`book-wide-m`)."""
    rest, i = total - len(BENTO), at - len(BENTO)   # i: place among the covers after the first five
    out = ''
    if rest > 0 and i >= 0:
        if rest % 3 == 1 and rest >= 4 and i >= rest - 4:
            out += ' book-w4'
        elif rest % 3 == 2 and i >= rest - 2:
            out += ' book-w2'
    if (total - 1) % 2 == 1 and at == total - 1 and at > 0:
        out += ' book-wide-m'
    return out


def shelf(site, depth, text_ids, place=True, bento=False):
    """The texts as covers, one per text, each on its own pigment's deep tone with a drawing made from its
    own numbers (covers.py). Above it, a line the site script fills with the chapter and verse this reader
    last read, if there is one; `place` False leaves that line out, for a page that offers the way back in a
    card of its own (the home page). `bento` lays the covers out as the home page does: the first text large
    over two rows, then covers of varied widths; otherwise the shelf is a regular grid. The first cover says,
    in one line, what a mark of its drawing stands for."""
    lib = site.lib
    stats = texts.stats(lib)
    books, slim = [], []
    # Two or more short selections stand together in one place as slim covers: a selection of a few verses
    # does not claim the room of the Gita.
    short = [tid for tid in text_ids if tid in texts.SHORT]
    stack = short if len(short) > 1 else []
    full = [tid for tid in text_ids if tid not in stack]
    for tid in text_ids:
        t, s = texts.BY_ID[tid], stats[tid]
        name = lib.nodes['t:' + tid]['label']
        count = f'{s["verses"]:,} verses in {texts.parts(tid, len(s["files"]))}'
        p = covers.paint(tid)
        up = site.up(depth)
        art = f'<div class="book-art">{covers.drawing(lib, tid)}</div>'
        if tid in stack:
            sa = f'<span class="book-sa" lang="{texts.lang(tid)}">{E(t["sa"])}</span>' if t['sa'] else ''   # its own title too, as on the tall covers
            if p and p.get('square'):
                pic = covers.painting(up, tid, sizes='10rem', square=True)
                slim.append(f'<div class="book book-slim has-paint" data-pig="{t["pig"]}" style="{covers.wear(tid, square=True)}">'
                            f'<h3>{site.link(depth, urls.TEXT_HOME[tid] + "/", sa + f'<span class="book-name">{E(name)}</span>')}</h3>'
                            f'<p class="book-count">{count}</p><div class="book-art">{pic}</div></div>')
                continue
            slim.append(f'<div class="book book-slim" data-pig="{t["pig"]}">'
                        f'<h3>{site.link(depth, urls.TEXT_HOME[tid] + "/", sa + f'<span class="book-name">{E(name)}</span>')}</h3>'
                        f'<p class="book-count">{count}</p>{art}</div>')
            continue
        at = full.index(tid)
        size = (' ' + (BENTO[at] if at < len(BENTO) else 'book-w') + _tail(at, len(full))) if bento else ''
        long = ' book-sa-long' if len(t['sa'] or '') > 12 else ''   # a long name is set smaller, never broken inside a word
        title = (f'<span class="book-sa{long}" lang="{texts.lang(tid)}">{E(t["sa"])}</span>' if t['sa'] else '') + f'<span class="book-name">{E(name)}</span>'
        # The line under the drawing that says what its marks stand for describes a picture a screen reader skips.
        key = f'<p class="book-key" aria-hidden="true">{covers.key(tid)}</p>' if at == 0 and not p else ''
        first = chapters.files(lib, tid)[0]
        worn = ''
        if p:
            # How wide the cover is drawn, so the browser fetches the smaller file where it is enough.
            big = bento and at == 0
            sizes = ('(min-width: 72rem) 37rem, 92vw' if big else '(min-width: 72rem) 24rem, (min-width: 40rem) 46vw, 92vw')
            art = f'<div class="book-art">{covers.painting(up, tid, sizes=sizes)}</div>'
            size += ' has-paint'
            worn = f' style="{covers.wear(tid, big=big)}"'
        books.append(
            f'<li class="book{size}" data-pig="{t["pig"]}"{worn}>{art}<h3>{site.link(depth, urls.TEXT_HOME[tid] + "/", title)}</h3>'
            f'<p class="book-blurb">{E(t["blurb"])}</p>{key}'
            f'<div class="book-foot"><p class="book-count">{count}</p>'
            f'<p class="book-start">{site.link(depth, chapters.path(lib, first), "Start reading")}</p></div></li>')
    if slim:
        books.append(f'<li class="book-stack">{"".join(slim)}</li>')
    kind = 'shelf-bento' if bento else 'shelf-grid'
    return (f'<p class="continue" data-continue hidden></p>' if place else '') + f'<ul class="shelf {kind}">{"".join(books)}</ul>'


def most_used(lib, text_id, count=3):
    """The lines of a text the map leans on most: by how many situations each answers."""
    mine = [(len(sits), vid) for vid, sits in lib.curated.items() if lib.nodes[vid]['text'] == text_id]
    return [lib.nodes[vid] for _, vid in sorted(mine, key=lambda x: (-x[0], lib.nodes[x[1]]['file'], lib.nodes[x[1]]['line']))[:count]]


def home(site, text_id):
    lib = site.lib
    t = texts.BY_ID[text_id]
    path, depth = urls.TEXT_HOME[text_id] + '/', 2
    name = lib.nodes['t:' + text_id]['label']
    section = texts.section(text_id)
    section_name = 'Niti' if section == 'niti/' else 'Scriptures'
    lang, language = texts.lang(text_id), texts.language(text_id)
    s = texts.stats(lib)[text_id]
    files = chapters.files(lib, text_id)
    used = sum(1 for v in lib.verses if v['text'] == text_id and v['id'] in lib.curated)
    plate = (covers.painting(site.up(depth), text_id, sizes='(min-width: 64rem) 30rem, 92vw', cls='cover-paint', lazy=False,
                             style=f'--fy:{covers.paint(text_id)["fy"]}')
             if covers.paint(text_id) else '')
    cover = C.cover(site, depth, [(section, section_name), (path, name)], E(name),
                    f'{E(t["blurb"])} {s["verses"]:,} verses in {texts.parts(text_id, len(files))}, each with its {language} and a plain English meaning.',
                    display=f'<p class="cover-sa" lang="{lang}" style="--sa:{max(len(w) for w in t["sa"].split())}">{E(t["sa"])}</p>' if t['sa'] else '', pig=t['pig'], art=plate if plate else covers.drawing(lib, text_id),
                    extra='<p class="cover-actions">' + site.link(depth, chapters.path(lib, files[0]), 'Start reading', cls='btn') + plan_note(site, depth, text_id) + '</p>')
    # The text's introduction, written by hand (plan v2, 7.2: a Reading Room text is released only with one). A draft
    # shows only in preview builds, marked as a draft; a released text whose introduction is still a draft stops the build.
    paras, draft = texts.introduction(text_id)
    if draft and text_id in texts.RELEASED:
        raise BuildError(f'{text_id}: its introduction is still a draft; approve it (drop "(draft ...)" from the heading) before release')
    # Beside the introduction, the text's details at a glance (textfacts.py); a text with no introduction yet has the
    # details alone.
    prose = ''.join(f'<p class="prose">{C.inline(p)}</p>' for p in paras)
    about = C.band('About this text', f'<div class="about-grid"><div class="about-prose">{prose}</div>{textfacts.facts(site, depth, text_id)}</div>', ident='about',
                   note='Draft introduction, waiting for approval: preview builds only.' if draft else '') if paras else \
        C.band('At a glance', textfacts.facts(site, depth, text_id, titled=False), ident='about')
    widest = max(len(lib.by_file[f]) for f in files)
    rows = []
    for f in files:
        ti, verses = chapters.title(lib, f), lib.by_file[f]
        marked = sum(1 for v in verses if v['id'] in lib.curated)
        intro = chapters.data(lib)[f]['intro']
        context = next((p for p in intro if p.startswith('**Context.**')), '')
        rows.append(
            f'<li class="chapter"><div class="chapter-head">{site.link(depth, chapters.path(lib, f), E(ti["short"]), cls="chapter-name")}'
            + (f' <span class="chapter-sa" lang="{lang}">{E(ti["sa"])}</span>' if ti['sa'] else '')   # an inline block: a long compound moves to the next line whole
            + (f'<p class="chapter-place">{C.deva_lang(E(_curly(ti["place"][0].upper() + ti["place"][1:])))}</p>' if ti['place'] else '') + '</div>'
            f'<div class="chapter-strip">{charts.strip(lib, verses, widest)}'
            f'<p class="chapter-count">{C.count(len(verses), "verse")}' + (f', {marked} in the map' if marked else '') + '</p></div>'
            + (f'<p class="chapter-context">{C.inline(context.replace("**Context.**", "").strip())}</p>' if context else '') + '</li>')
    unit = t['unit'][0].upper() + t['unit'][1:]
    parts = C.band(unit, f'<ol class="chapters">{"".join(rows)}</ol>', ident='chapters',
                   note=f'The line beside each one shows its length; a tick marks a verse the map gives as an answer to a situation ({used} in this text).')
    # The text's own graph, after its chapters (textgraph.py); a text with too few ties has none, and loads nothing for it.
    graph = textgraph.band(site, depth, text_id)
    numbering = C.band('How its verses are numbered', f'<p class="prose">{E(t["numbering"])}</p>', ident='numbering', cls='band-raised')
    lines = most_used(lib, text_id)
    used_band = C.band('Lines people lean on', f'<div class="leaves">{"".join(C.leaf(site, depth, v) for v in lines)}</div>', ident='lines') if lines else ''
    # The wash alternates with paper; a text with no lines in the map has no band between the two, so its last one stays paper.
    checked = C.band('How it was checked', charts.status_bars(site, depth, [text_id]), ident='checked', cls='band-raised' if used_band else '')
    others = [x for x in (texts.NITI if section == 'niti/' else texts.SCRIPTURES) if x != text_id]
    nxt = C.where_next(site, depth, [
        (chapters.path(lib, files[0]), chapters.title(lib, files[0])['name'], 'Start at the beginning'),
        (urls.TEXT_HOME[others[0]] + '/', lib.nodes['t:' + others[0]]['label'], 'The next text on this shelf'),
        ('topics/', 'Topics A to Z', 'Find lines by what they are about')])
    return page(site, path=path, title=[f'{name}: every verse in {language} and plain English', f'{name}: all verses in {language} and plain English',
                                         f'{name}: all verses, {language} and English', f'{name}: {language} and plain English'],
                description=f'{name} in Vivek Sarita: {s["verses"]:,} verses in {texts.parts(text_id, len(files))}, each in {language} with a plain English meaning, '
                            'its topics and how it was checked.',
                body=cover + about + parts + graph + numbering + used_band + checked + nxt,
                styles=('cover', 'verse', 'shelf', 'charts') + (('wheel', 'textgraph') if graph else ()),
                scripts=('textgraph',) if graph else (), section=section)


def plan_note(site, depth, text_id):
    """Beside "Start reading" on a text's home: its reading plan, when it has one (plans.py)."""
    plan = plans.for_text(text_id)
    if not plan:
        return ''
    return f'<span class="cover-actions-note">{site.link(depth, plans.path(plan), f"Or read it in {len(plan["days"])} days")}, a day at a time</span>'


def scriptures(site):
    lib = site.lib
    path, depth = 'scriptures/', 1
    order = [t['id'] for t in texts.TEXTS]
    total = lib.meta['nodes']['verse']
    cover = C.cover(site, depth, [(path, 'Scriptures')], 'Scriptures',
                    f'{texts.count_word().capitalize()} texts, {total:,} verses. Every verse is given in its own language ({texts.languages()}) with our own plain English meaning, '
                    'and says how it was checked.')
    books = C.band('All books', shelf(site, depth, order), ident='shelf', surface='cover',
                   note=f'The {texts.word(len(texts.SCRIPTURES))} here, the {texts.word(len(texts.NITI))} Niti texts, which also have a section of their own, '
                        f'and {texts.word(len(texts.SHORT))} short selections.')
    groups = [(area['name'], sorted(area['topics'], key=lambda k: (-lib.topic_lines[k], k))) for area in lib.areas]
    big = charts.counted(lib, texts.compared())
    lead = charts.leaders(lib, big, [t['id'] for t in lib.topics])
    heat = charts.heatmap(site, depth, big, groups, topic_path=lambda k: urls.topic(lib, k),
                          caption='Lines on each topic, by text. A deeper cell is a larger share of that text’s lines.')
    by_text = C.band('Which text teaches what', f'<p class="chart-take">The topic each text says most about:</p>{charts.leaders_list(lib, lead)}{heat}', ident='by-text',
                     note='Only lines fit for guidance are counted. Shading compares within a text, so a short text is not always pale. '
                          'The short selections are left out: a few passages are too few to compare'
                          + ('; so is a text with no line fit for guidance yet.' if len(big) < len(texts.compared()) else '.'))
    checked = C.band('How the texts were checked', charts.status_bars(site, depth, order), ident='checked', cls='band-raised')
    from .pages_niti import who
    gita = [(urls.TEXT_HOME['Gita'] + '/', 'Bhagavad Gita', 'Eighteen chapters, the best-known text here')] if 'Gita' in texts.SCRIPTURES else []
    nxt = C.where_next(site, depth, gita + [
        ('niti/', 'Niti', f'{who()} on living among people'),
        ('wisdom-map/', 'How ideas connect', 'How the texts and topics connect')])
    lead = texts.joined([texts.IN_SENTENCE[t] for t in texts.SCRIPTURES] + [f'{texts.word(len(texts.NITI))} Niti texts', 'more'])
    return page(site, path=path, title=[f'Scriptures: {texts.count_word()} texts with plain English meanings', f'Scriptures: {texts.count_word()} texts in plain English'],
                description=[f'{lead[0].upper()}{lead[1:]}: {total:,} verses, '
                             'each in its own language with a plain English meaning.',
                             f'{texts.count_word().capitalize()} texts, {total:,} verses, each in its own language with a plain English meaning.'],
                body=cover + books + by_text + checked + nxt, styles=('cover', 'shelf', 'charts'), section='scriptures/')


def _curly(s):
    """A chapter's English name is quoted in its source heading with straight quotes; the page sets curly ones, as its
    other quotations are."""
    return re.sub(r'"([^"]+)"', '\u201c\\1\u201d', s)
