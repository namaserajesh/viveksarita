"""Life: the hub, an area, a theme, the lines wall, sayings, and quoting a line to others."""
import os
import re
from html import escape as E
from urllib.parse import quote

from . import charts, guides, icons, paintings, stories, texts, urls, wheel
from . import components as C
from .layout import page

# A cause-and-effect ladder is shown on the area it belongs to.
AREA_LADDERS = {'mind': ['c:the-anger-ladder', 'c:the-way-back-down'], 'money': ['c:greed-to-enmity'],
                'relationships': ['c:a-word-to-a-wound']}


def ask_path(feeling):
    """A starting point is a link to the home page with the question in the # part, which never leaves
    the browser; the home page asks it at once, the same way typed words are asked."""
    label = feeling['map_label']   # the question keeps MAP.md's words, which the Ask engine was tuned on
    return '#q=' + quote('I am ' + label[0].lower() + label[1:], safe='')


def area_tiles(site, depth):
    """The areas of life as tiles, the way the home page sets them: the area's mark, its name, what it holds, one
    tick per situation on one scale for every area, and the counts in words."""
    lib = site.lib
    most = max(sum(len(lib.out(t, 'has')) for t in a['themes']) for a in lib.areas)
    tiles = []
    for a in lib.areas:
        n = sum(len(lib.out(t, 'has')) for t in a['themes'])
        tiles.append(C.tile(site, depth, urls.area(a), E(a['name']), E(a['blurb']), mark=icons.area(a['id']), strip=C.ticks(n, most),
                            counts=[f'<b>{n}</b> {"situation" if n == 1 else "situations"}', C.count(len(a['themes']), 'theme')]))
    return f'<ul class="tiles tiles-4">{"".join(tiles)}</ul>'


def area_feelings(lib, area):
    themes = set(area['themes'])
    return [f for f in sorted(lib.of_type('feeling'), key=lambda f: f['order'])
            if any(lib.nodes[s]['theme'] in themes for s in lib.out(f['id'], 'opens'))]


def rests_on(site, depth, verse_ids, lead):
    """The lines a paragraph of ours rests on, each named and linked to its place in its chapter."""
    from .components import reference
    lib = site.lib
    refs = [site.link(depth, urls.verse(lib.nodes[v]), E(reference(lib, lib.nodes[v]))) for v in verse_ids]
    joined = refs[0] if len(refs) == 1 else ', '.join(refs[:-1]) + ' and ' + refs[-1]
    return f'{lead} {joined}.'


def core_line(site, depth, v):
    """A topic's core line under its explanation: the text's mark, the reference, and our meaning of the line."""
    from .components import reference
    t = texts.BY_ID[v['text']]
    return (f'The line: <span class="pig" data-pig="{t["pig"]}" aria-hidden="true"></span>'
            f'{site.link(depth, urls.verse(v), E(reference(site.lib, v)))}: “{E(v["en"])}”')


STARTS_SHOWN = 4   # starting points shown at once; the rest open from "more" (a choice of more than four slows a newcomer)


def area_books(site, area_id, shown=2):
    """The texts an area's lines come from, most first, for the opening line and the description: the first
    `shown` by their full names, then the count of the rest ("the Bhagavad Gita, Vidura Niti and 4 other old
    Indian texts")."""
    lib = site.lib
    n = charts.area_lines(lib)
    order = sorted((t['id'] for t in texts.TEXTS if n[(area_id, t['id'])]), key=lambda t: -n[(area_id, t)])
    names = [charts.prose_name(lib, t) for t in order[:shown]]
    rest = len(order) - len(names)
    if rest:
        return f'{", ".join(names)} and {texts.word(rest)} other old Indian {"text" if rest == 1 else "texts"}'
    return charts.and_list(names)


def prose_blurb(blurb):
    """An area's blurb as a list inside a sentence: "Fear, worry, anger, a restless mind" becomes "Fear, worry, anger
    and a restless mind". A blurb with one comma is a name and its gloss ("Freedom, the final aim") and stays."""
    parts = blurb.split(', ')
    return blurb if len(parts) < 3 else ', '.join(parts[:-1]) + ' and ' + parts[-1]


def area(site, area_id):
    lib = site.lib
    a = lib.area_by_id[area_id]
    path, depth = urls.area(a), 2
    situations = sum(len(lib.out(t, 'has')) for t in a['themes'])
    topics = sorted(a['topics'], key=lambda k: (-lib.topic_lines[k], k))
    books = area_books(site, area_id)
    ladder_verses = {st['v'] for c in AREA_LADDERS.get(area_id, []) for st in lib.nodes[c]['steps']}

    # The opening band leads with what a newcomer came for: starting points in their own words, each opening a
    # short answer, then a way to say it in their own words. The first few show; the rest open from "more".
    feelings = area_feelings(lib, a)
    pill = lambda f: '<li>' + site.link(depth, ask_path(f), E(f['label']), cls='start') + '</li>'
    more = feelings[STARTS_SHOWN:]
    hint = ('Pick the one closest to how you feel. You get' if len(feelings) > 1 else 'Tap it for') + ' a short answer in plain words, then the lines it comes from.'
    starts = (f'<nav class="cover-pills cover-starts" aria-labelledby="starts-title"><h2 id="starts-title">What is on your mind?</h2>'
              f'<p class="cover-hint">{hint}</p>'
              f'<ul>{"".join(pill(f) for f in feelings[:STARTS_SHOWN])}</ul>'
              + (f'<details class="more-starts"><summary>{C.count(len(more), "more starting point")}</summary><ul>{"".join(pill(f) for f in more)}</ul></details>' if more else '')
              + f'<p class="cover-own">{site.link(depth, "#ask", "Or say it in your own words" + C.ARROW)}</p></nav>') if feelings else (
              f'<p class="cover-own">{site.link(depth, "#ask", "Ask in your own words" + C.ARROW)}</p>')   # an area with no starting point yet

    # The bands, in the order a newcomer needs them: plain questions and the themes first, then the topics, then
    # the reading book by book, the ladders, a few lines, and where to read.
    guide = a['guide']
    questions = ''
    if guide['questions']:
        rows = ''.join(f'<div class="answer-longer"><h3 class="hub-h">{E(q["question"])}</h3><p class="answer-explain">{E(q["text"])}</p>'
                       f'<p class="advice-from">{rests_on(site, depth, q["verses"], "From")}</p></div>' for q in guide['questions'])
        questions = C.band('Common questions', rows, ident='questions',
                           note='Short answers in our own words, each with the lines it comes from.')

    # The themes as tiles, the way the home page sets the areas: the name, the situations it holds, one tick per
    # situation on one scale for the area's themes, and the counts in words.
    rows = []
    most = max(len(lib.out(t, 'has')) for t in a['themes'])
    for t in a['themes']:
        sits = [lib.nodes[s] for s in lib.out(t, 'has')]
        names = [s['label'] for s in sits]
        held = f'{E("; ".join(names[:3]))}{"; and " + str(len(names) - 3) + " more" if len(names) > 3 else ""}'
        held += '' if held.endswith('?') else '.'   # a list that ends on a question keeps its question mark alone
        lines = len({v for s in sits for v in lib.out(s['id'], 'best') + lib.out(s['id'], 'also') if lib.nodes[v].get('guide_ok')})
        rows.append(C.tile(site, depth, urls.theme(lib, t), E(lib.theme_name[t]), held, strip=C.ticks(len(sits), most),
                           counts=[f'<b>{len(sits)}</b> {"situation" if len(sits) == 1 else "situations"}', C.count(lines, 'line')]))
    themes = C.band('Themes', f'<ul class="tiles">{"".join(rows)}</ul>', ident='themes',
                    note=f'{C.count(len(a["themes"]), "theme")} holding {C.count(situations, "situation")}. Each situation comes with the line that answers it best.')

    # Key ideas: what each topic means in these books. A topic with no idea written yet still has its link, as a
    # pill under the ideas, so every topic of the area stays one step away.
    shown = set(ladder_verses)
    covered = {i['topic'] for i in guide['ideas']}
    left = [k for k in topics if k not in covered]
    pills = ''.join('<li>' + site.link(depth, urls.topic(lib, k), E(lib.nodes[k]['label']), cls='pill') + '</li>' for k in left)
    rows = ''.join(f'<div class="answer-longer"><h3 class="hub-h">'
                   + site.link(depth, urls.topic(lib, i['topic']), f'{E(lib.nodes[i["topic"]]["label"])}') + '</h3>'
                   f'<p class="answer-explain">{E(i["text"])}</p><p class="advice-from">{core_line(site, depth, lib.nodes[i["verse"]])}</p></div>'
                   for i in guide['ideas'])
    for i in guide['ideas']:
        shown.add(i['verse'])
    if rows or pills:
        body = rows + (f'<nav class="cover-pills" aria-label="{"More topics" if rows else "Topics"} of this area"><ul>{pills}</ul></nav>' if pills else '')
        ideas = C.band('Key ideas' if rows else 'Topics', body, ident='ideas', cls='band-raised',
                       note=('What each topic of this area means in these books, with the line that holds it.' if rows
                             else 'The topics of this area, each with its own page.'))
    else:
        ideas = ''

    # What the area's aim means in each book (docs/area-openings.tsv): the overview paragraph stays open; each
    # book, named with a line on what it is, opens on a tap, so the page stays one that can be scanned.
    opening = ''
    if a['opening']['books'] or guide['about']:
        about = ''
        if guide['about']:
            about = (f'<p class="answer-explain">{E(guide["about"]["text"])}</p>'
                     f'<p class="advice-from">{rests_on(site, depth, guide["about"]["verses"], "Drawn from")}</p>')
        folds = []
        for b in a['opening']['books']:
            v = lib.nodes[b['verse']]
            shown.add(v['id'])
            folds.append(f'<details class="book-fold"><summary><h3 class="hub-h">{E(b["name"])}</h3>'
                         f'<span class="book-what">{E(texts.BY_ID[v["text"]]["blurb"])}</span></summary>'
                         f'<div class="answer-longer"><p class="answer-explain">{E(b["text"])}</p></div>{C.quote(site, depth, v, quiet=True)}</details>')
        opening = C.band(E(a['opening']['title']), about + ''.join(folds), ident='opening',
                         note='In our own words, book by book. Open a book to read what it says and the line it rests on.')

    ladders = ''
    if area_id in AREA_LADDERS:
        # The ladder names stay plain, the same for each (a one-step chain has no page of its own); one link under
        # them leads to every chain, read step by step.
        body = ''.join(charts.ladder(site, depth, c, guidance=True) for c in AREA_LADDERS[area_id])
        body += f'<p class="ladders-more">{site.link(depth, "wisdom-map/cause-and-effect/", "See every chain of cause and effect, step by step" + C.ARROW)}</p>'
        ladders = C.band('How one thing leads to the next', f'<div class="ladders">{body}</div>', ident='ladders', cls='band-raised',
                         note='A short passage read one step at a time, each step in a few plain words.')

    # The cover's line: the best line of the area's first situation that has one, never a line the page already
    # sets elsewhere (a ladder step, a key idea, a book's line), so no verse is shown twice.
    hero = C.emblem([v for t in a['themes'] for s in lib.out(t, 'has') for v in lib.guidance(s, 'best') if v['id'] not in shown]) \
        or C.emblem([v for t in a['themes'] for s in lib.out(t, 'has') for v in lib.guidance(s, 'best')])
    if hero:
        shown.add(hero['id'])
    picks = []
    for t in a['themes']:
        for s in lib.out(t, 'has'):
            best = [v for v in lib.guidance(s, 'best') if v['status'] in ('witness-checked', 'print-checked') and v['id'] not in shown]
            if best:
                sit = lib.nodes[s]
                why = f'Answers “{E(sit["label"])}” in {site.link(depth, urls.theme(lib, t), E(lib.theme_name[t]))}.'
                picks.append(C.leaf(site, depth, best[0], why=why, meaning_first=True))
                shown.add(best[0]['id'])
                break
        if len(picks) == 3:
            break
    lines = C.band('Lines to start with', f'<div class="leaves leaves-three">{"".join(picks)}</div>', ident='lines') if picks else ''
    ranked = charts.area_texts(site, depth, area_id)
    where = C.band('Where to read for this', ranked, ident='where', cls='band-raised',
                   note='The texts this area’s lines come from, most first.') if ranked else ''

    # On this page: the bands as pills under the starting points, as a theme page has its situations.
    marks = [(ident, label) for ident, label, band in (
        ('questions', 'Common questions', questions), ('themes', 'Themes', themes), ('ideas', 'Key ideas' if guide['ideas'] else 'Topics', ideas),
        ('opening', a['opening']['title'], opening), ('ladders', 'How one thing leads to the next', ladders),
        ('lines', 'Lines to start with', lines), ('where', 'Where to read', where)) if band]
    onpage = (f'<nav class="cover-pills cover-onpage" aria-labelledby="onpage-title"><h2 id="onpage-title">On this page</h2><ul>'
              + ''.join(f'<li><a class="pill" href="#{ident}">{E(label)}</a></li>' for ident, label in marks) + '</ul></nav>')

    # The area's painting, under its opening band, when it has one (tools/sitegen/paintings.py).
    fig = paintings.figure(depth, 'life-' + area_id, 'paint-lead')
    lead = f'<section class="band surface-page band-paint"><div class="wrap thread-in">{fig}</div></section>' if fig else ''
    cover = C.cover(site, depth, [('life/', 'Life areas'), (path, a['name'])], E(a['name']),
                    f'{E(prose_blurb(a["blurb"]))}: answers {"from " + E(books) + ", " if books else ""}in plain words, each with the verse it comes from.',
                    extra=starts + onpage, display=icons.area(a['id'], 'ic-area ic-cover'), verse=hero)

    # Where next: the theme with the most situations first (the likeliest fit for someone who just arrived).
    first = max(a['themes'], key=lambda t: (len(lib.out(t, 'has')), -a['themes'].index(t)))
    nxt = C.where_next(site, depth, [
        (urls.theme(lib, first), lib.theme_name[first], 'The theme in this area with the most situations'),
        ('wisdom-map/', 'How ideas connect', 'See how the topics of this area tie to the rest'),
        ('#ask', 'Ask', 'Say what weighs on you in your own words')])
    blurb = a['blurb'][0].lower() + a['blurb'][1:]
    listed = prose_blurb(blurb)
    return page(site, path=path, title=[f'{a["name"]}: {blurb}', f'{a["name"]}: themes, topics and lines to live by'],
                description=[f'What {books} say about {listed}, in plain words, each answer with its verse.',
                             f'What {area_books(site, area_id, 1)} say about {listed}, in plain words, each answer with its verse.',
                             f'{a["name"]}: {blurb}, answered in plain words from old Indian texts, each answer with its verse.'],
                body=cover + lead + questions + themes + ideas + opening + ladders + lines + where + nxt, styles=('cover', 'verse', 'life', 'charts'), section='life/')


SAYING_LANG = {'marathi-proverbs.md': 'mr', 'marathi-saints.md': 'mr', 'hindi-proverbs.md': 'hi', 'sanskrit-one-liners.md': 'sa'}


A_SAYING = {'marathi-proverbs.md': 'A Marathi proverb', 'hindi-proverbs.md': 'A Hindi proverb', 'english-proverbs.md': 'An English proverb',
            'sanskrit-one-liners.md': 'A Sanskrit saying'}


def saying_parts(y):
    """A saying's source and its words, split from a label such as `Dhammapada 50: "..."`; a proverb has
    no source of its own and takes its tradition's name."""
    m = re.fullmatch(r'(.+?): ["“](.+)["”]', y['label'], re.S)
    return (m.group(1), m.group(2)) if m else (y['tradition'].partition(' (')[0], y['label'])


def saying_for_answer(lib, sid):
    """A saying as an answer quotes it: who says it, the words, the meaning, the page of its tradition, and
    the language of the words where they are wholly in Devanagari."""
    y = lib.nodes[sid]
    source, words = saying_parts(y)
    file = y['file'].rsplit('/', 1)[-1]
    sourced = bool(re.fullmatch(r'(.+?): ["“](.+)["”]', y['label'], re.S))
    out = {'w': source if sourced else A_SAYING.get(file, 'From ' + source), 'q': words.strip(), 'm': y['meaning'].rstrip('.'),
           'u': f'life/sayings/{tradition_slug(y)}/'}
    if sourced:
        out['s'] = 1   # it names its own source (a book, a person), so "from another tradition" follows the name
    lang = SAYING_LANG.get(file)
    if lang and not re.search(r'[A-Za-z]', words):
        out['g'] = lang
    return out


def saying_quote(site, depth, sid):
    """A saying quoted inside an answer, as the Ask answer shows it."""
    y = saying_for_answer(site.lib, sid)
    lang = f' lang="{y["g"]}"' if y.get('g') else ''
    return (f'<figure class="quote quote-saying"><figcaption class="quote-by">{site.link(depth, y["u"], E(y["w"]))}'
            f'{", from another tradition:" if y.get("s") else ":"}</figcaption>'
            f'<blockquote class="quote-en{" quote-own" if y.get("g") else ""}"{lang}>“{C.inline(y["q"])}”</blockquote>'
            f'<p class="quote-means">{C.inline(y["m"])}.</p></figure>')


def saying(lib, sid, fits=False):
    """A saying from another tradition: its words, where they are from, what they mean."""
    y = lib.nodes[sid]
    source, words = saying_parts(y)
    more = f' <span class="saying-fits">Fits: {E(y["fits"][0].lower() + y["fits"][1:])}.</span>' if fits and y.get('fits') else ''
    # Where the file fixes the language of the Devanagari words, they are marked, so a screen reader reads them in it.
    lang = SAYING_LANG.get(y['file'].rsplit('/', 1)[-1])
    said = C.inline(words.strip())
    if lang:
        said = re.sub(r'[\u0900-\u097F][\u0900-\u097F\s,;!?\u200c\u200d-]*[\u0900-\u097F]', lambda m: f'<span lang="{lang}">{m.group(0)}</span>', said)
    return (f'<figure class="saying"><blockquote>{said}</blockquote>'
            f'<figcaption>{C.inline(source)}. {C.inline(y["meaning"].rstrip("."))}.{more}</figcaption></figure>')


def theme(site, theme_id):
    lib = site.lib
    a = lib.area_by_id[lib.theme_area[theme_id]]
    name = lib.theme_name[theme_id]
    path, depth = urls.theme(lib, theme_id), 3
    # In the order of their names, as the reader sees them (the map's own order followed hidden ids and read as
    # random: design review 2026-12-12).
    sits = sorted((lib.nodes[s] for s in lib.out(theme_id, 'has')), key=lambda s: s['label'].lower())
    n = len(sits)
    advised = sum(1 for s in sits if s['counsel'] and (lib.guidance(s['id'], 'best') or lib.guidance(s['id'], 'also')))
    jump = ''.join(f'<li><a class="pill" href="#{E(urls.situation_anchor(s))}">{E(s["label"])}</a></li>' for s in sits)
    # The cover says what the page holds, counted, and which books its lines come from: a visitor from search has
    # not seen the home page (design review 2026-12-12, checks 5.1 and 5.5).
    books = {}
    for s in sits:
        for v in lib.guidance(s['id'], 'best') + lib.guidance(s['id'], 'also'):
            books[v['text']] = books.get(v['text'], 0) + 1
    named = [texts.IN_SENTENCE[t].replace(' selection', '') for t, _ in sorted(books.items(), key=lambda kv: (-kv[1], kv[0]))[:3]]
    named = named[0] if len(named) == 1 else ', '.join(named[:-1]) + ' and ' + named[-1] if named else ''
    count = f'{texts.word(n).capitalize()} situation{"s" if n != 1 else ""}'
    said = ('each answered in plain words, with the verse behind the advice' if advised == n
            else f'{texts.word(advised)} answered in plain words, every one with the verses behind it')
    cover = C.cover(site, depth, [('life/', 'Life areas'), (urls.area(a), a['name']), (path, name)], E(name),
                    f'{count}, {said}' + (f', from {E(named)}.' if named else '.'),
                    extra=f'<nav class="cover-pills" aria-labelledby="jump-title"><h2 id="jump-title">On this page</h2><ul>{jump}</ul></nav>',
                    # the cover's line: the best line of the theme's first situation that has one
                    verse=C.emblem([v for s in sits[1:] + sits[:1] for v in lib.guidance(s['id'], 'best')]))   # not the line the page opens with one screen lower
    # Where the page's books agree and where they part (docs/theme-openings.tsv), in our words, with the lines it rests
    # on (issue #156 item D). A draft reaches only a preview build, marked as a draft there.
    o = lib.theme_opening.get(theme_id)
    across = C.band('What the books say together', f'<p class="answer-explain">{E(o["text"])}</p>'
                    f'<p class="advice-from drawn">{rests_on(site, depth, o["verses"], "Drawn from")}</p>', ident='across', cls='band-across',
                    note='Draft wording, waiting for approval: shown only in the preview build.' if o['status'] == 'draft'
                    else 'How the books on this page see it, in our own words.') if o else ''
    sections = []
    for i, s in enumerate(sits, 1):
        ident, old = urls.situation_anchor(s), urls.situation_old_anchor(s)
        alias = f'<span class="sit-alias" id="{E(old)}"></span>' if old != ident else ''   # links shared before 2026-12-12 still land
        best, also = lib.guidance(s['id'], 'best'), lib.guidance(s['id'], 'also')
        said = [y for y in lib.out(s['id'], 'mixed') if lib.nodes[y].get('verified')]
        lines = best + also
        # Where the reader is on a long page, and the way back to the list (design review 2026-12-12, check 4.1).
        where = (f'<p class="sit-where">{E(name)} · {i} of {n} · <a href="#jump-title">All situations</a></p>' if n > 3 else '')
        note = f'<p class="sit-note">If you quote it to others: {E(s["note"])}.</p>' if s['note'] and lines else ''
        if not lines:
            # Only hard verses answer it: named and linked to their chapters, where each stands under its caution
            # label, and the reader is offered a way on (a dead end before: design review 2026-12-12).
            hard = [lib.nodes[v] for v in lib.out(s['id'], 'best') + lib.out(s['id'], 'also')]
            refs = [site.link(depth, urls.verse(v), E(C.reference(lib, v))) for v in hard]
            refs = refs[0] if len(refs) == 1 else ', '.join(refs[:-1]) + ' and ' + refs[-1] if refs else ''
            body = ('<p class="sit-none">The verses on this are hard ones, so they are not offered here as advice.'
                    + (f' You can read them in their chapters, each under its caution label: {refs}.' if refs else '') + '</p>'
                    + f'<p class="sit-guide">Or {site.link(depth, "", "ask in your own words")}.</p>')
        elif s['counsel']:
            # The same shape an answer has: the advice, the first line quoted, the longer answer (its first paragraph
            # shown and the rest folded here, where a page holds many answers), the other lines, a saying from another tradition, and what to do
            # next as the close.
            quotes = [C.quote(site, depth, v, i, quiet=True) for i, v in enumerate(lines)]   # many answers on a page: the actions fold (issue #156 item C)
            body = (f'<div class="advice"><p class="answer-lead">{E(s["counsel_parts"][0])}</p>{quotes[0]}'
                    + C.explain_fold(s) + C.example(s) + ''.join(quotes[1:])
                    + ''.join(saying_quote(site, depth, y) for y in said) + C.step(s, 'h3') + '</div>')
        else:   # no advice written yet: the lines stand as an answer quotes them, and say so (design review 2026-12-12)
            body = ('<div class="advice"><p class="sit-none">No advice in plain words yet for this one: here are the lines themselves.</p>'
                    + ''.join(C.quote(site, depth, v, i, quiet=True) for i, v in enumerate(lines))
                    + ''.join(saying_quote(site, depth, y) for y in said)
                    + f'<p class="sit-guide">Or {site.link(depth, "", "ask about it in your own words")}.</p></div>')
        more = guides.links_line(site, depth, s['id'], 'sit-guide')   # a released guide on this situation, if any
        more += stories.links_line(site, depth, s['id'], 'sit-guide')   # and a released story, if any
        sections.append(f'<section class="band surface-page sit" id="{E(ident)}" aria-labelledby="{E(ident)}-t"><div class="wrap thread-in">{alias}'
                        f'<h2 class="band-title knot" id="{E(ident)}-t">{E(s["label"])}</h2>{where}{paintings.figure(depth, paintings.key(s["id"]), "sit-paint")}{body}{note}{more}</div></section>')
    others = [t for t in a['themes'] if t != theme_id]
    nxt = C.where_next(site, depth, [
        # An area with a single theme has no next theme: its place is taken by the way back to all the areas.
        (urls.theme(lib, others[0]), lib.theme_name[others[0]], f'The next theme in {a["name"]}') if others
        else ('life/', 'Life areas', 'The other areas of life'),
        (urls.area(a), a['name'], 'All themes, topics and starting points of this area'),
        ('', 'Ask', 'Say what weighs on you in your own words')])
    # A label with its own colon ("Brooding: the mind ...") gives only its head in a description, so a search result
    # does not read "A restless mind: brooding: the mind ..." (design review 2026-12-12).
    some = lambda k: ', '.join((x['label'].split(':')[0])[0].lower() + x['label'].split(':')[0][1:] for x in sits[:k])
    tail = ('each answered in plain words, then with the verse behind the advice.' if advised == n
            else 'with the verses behind them, and advice in plain words for most.')
    # The site's name closes the title while it fits (Rajesh Namase, 2026-12-12: "Add titles similar to TechLila with
    # middle dot then site name", "If titles are longer then we skip adding site name"): the shorter wording leads.
    return page(site, path=path, title=[f'{name}: advice and verses', f'{name}: advice and verses for {n} situations', name],
                description=[f'{name}: {some(3)} and more, {tail}', f'{name}: {some(2)} and more, {tail}',
                             f'{name}: {some(1)} and more, {tail}', f'{name}: {n} situations, {tail}'],
                body=cover + across + ''.join(sections) + nxt, styles=('cover', 'verse', 'life'), section='life/')


def hub(site):
    """Life: every starting point by area, the areas of life, and where each area's lines come from."""
    lib = site.lib
    path, depth = 'life/', 1
    feelings = lib.of_type('feeling')
    cover = C.cover(site, depth, [(path, 'Life areas')], 'Life areas',
                    f'{texts.word(len(lib.areas)).capitalize()} areas of life, {len(lib.themes)} themes and {lib.meta["nodes"]["situation"]} everyday situations, '
                    'each answered with a verse. Start from how you feel, or open an area.')
    groups = []
    for a in lib.areas:
        starts = ''.join('<li>' + site.link(depth, ask_path(f), E(f['label']), cls='start') + '</li>' for f in area_feelings(lib, a))
        groups.append(f'<div class="hub-group"><h3>{site.link(depth, urls.area(a), icons.area(a["id"]) + f"<span>{E(a["name"])}</span>" + C.ARROW)}</h3><ul>{starts}</ul></div>')
    starts = C.band('Start from where you are', f'<div class="hub-groups">{"".join(groups)}</div>', ident='starts',
                    note=f'{len(feelings)} starting points. Each one asks its question on the home page and brings back up to three verses.')
    areas = C.band(f'The {texts.word(len(lib.areas))} areas', area_tiles(site, depth), ident='areas', cls='band-raised',
                   note='Each area gathers its themes, its topics and its lines.')
    # The same topics circle as the home page and the Wisdom Map, here with the areas: its rim is grouped by area, so it
    # shows how the areas listed above share their topics (Rajesh Namase, 2026-12-12: "Similar to the homepage map
    # (circle)"). map.js answers the pointer and the arrow keys, as on the Wisdom Map.
    circle = C.band('How the areas connect',
                    f'<div class="map-wheel-box wheel-disc surface-cover">{wheel.box(site, depth)}</div>{charts.wheel_table(site, depth)}'
                    f'<p class="ladders-more">{site.link(depth, "wisdom-map/", "Open the Wisdom Map" + C.ARROW)}</p>',
                    ident='circle',
                    note='The rim holds every topic, gathered by area of life. A thread joins two topics that share three or more '
                         'lines; a topic with no such tie keeps its strongest one. Point at a topic to see what it is tied to; '
                         'the table under the circle lists the same ties.')
    where = C.band('Where each area’s lines come from', charts.area_bars(site, depth, [a['id'] for a in lib.areas]), ident='where',
                   note='A line counts once in each area where it answers a situation.')
    nxt = C.where_next(site, depth, [
        ('life/lines/', 'Lines to live by', 'Every line the map uses, filtered by area, topic and text'),
        ('life/sayings/', 'Sayings', 'Proverbs and philosophers’ lines from other traditions'),
        ('topics/', 'Topics A to Z', 'Find a line by what it is about')])
    return page(site, path=path, title=f'Life: {texts.word(len(lib.areas))} areas, from {lib.areas[0]["name"]} to {lib.areas[-1]["name"]} | Vivek Sarita',
                description=f'{len(feelings)} starting points and {len(lib.themes)} themes across {texts.word(len(lib.areas))} areas of life, '
                            'each answered in plain words, then with the verse behind the advice.',
                body=cover + starts + areas + circle + where + nxt, styles=('cover', 'life', 'charts', 'wheel', 'map'), scripts=('map',), section='life/')


def wall_order(lib):
    """Every line the map uses as an answer, in the wall's order: by the first area of life it answers in,
    then the lines that answer most situations first, then the text's own order."""
    area_order = {a['id']: i for i, a in enumerate(lib.areas)}

    def first_area(vid):
        return min(area_order[lib.theme_area[lib.nodes[s]['theme']]] for s in lib.curated[vid])
    return sorted(lib.curated, key=lambda vid: (first_area(vid), -len(lib.curated[vid]), lib.nodes[vid]['file'], lib.nodes[vid]['line']))


def lines(site):
    """Lines to live by: every line the map uses as an answer, to filter by area, topic and text."""
    lib = site.lib
    path, depth = 'life/lines/', 2
    area_order = {a['id']: i for i, a in enumerate(lib.areas)}
    ids = wall_order(lib)
    items = []
    for vid in ids:
        v = lib.nodes[vid]
        sits = [lib.nodes[s] for s in lib.curated[vid]]
        areas = sorted({lib.theme_area[s['theme']] for s in sits}, key=area_order.get)
        topics = [k[2:] for k in lib.verse_topics(vid)]
        why = f'Answers “{E(sits[0]["label"])}”' + (f' and {len(sits) - 1} more' if len(sits) > 1 else '') + '.'
        why = site.link(depth, urls.situation(lib, sits[0]), why)
        items.append(f'<li data-areas="{" ".join(areas)}" data-topics="{" ".join(topics)}" data-text="{texts.BY_ID[v["text"]]["pig"]}" '
                     f'data-share="{int(bool(v.get("group_ok")))}">{C.leaf(site, depth, v, why=why, small=True)}</li>')
    opt = lambda value, label: f'<option value="{E(value)}">{E(label)}</option>'
    used_topics = sorted({k for vid in ids for k in lib.verse_topics(vid)}, key=lambda k: lib.nodes[k]['label'])
    used_texts = [t for t in texts.TEXTS if any(lib.nodes[vid]['text'] == t['id'] for vid in ids)]
    shareable = sum(1 for vid in ids if lib.nodes[vid].get('group_ok'))
    library_share = sum(1 for v in lib.verses if v.get('group_ok'))   # the quoting page counts the whole library
    tools = ('<div class="wall-tools"><p><label for="wall-area">Area</label> <select id="wall-area"><option value="">All areas</option>'
             + ''.join(opt(a['id'], a['name']) for a in lib.areas) + '</select></p>'
             '<p><label for="wall-topic">Topic</label> <select id="wall-topic"><option value="">All topics</option>'
             + ''.join(opt(k[2:], lib.nodes[k]['label']) for k in used_topics) + '</select></p>'
             '<p><label for="wall-text">Text</label> <select id="wall-text"><option value="">All texts</option>'
             + ''.join(opt(t['pig'], lib.nodes['t:' + t['id']]['label']) for t in used_texts) + '</select></p>'
             '<p class="wall-share"><label><input type="checkbox" id="wall-share" aria-describedby="wall-share-why"> Fine to forward</label> '
             '<span class="wall-share-why" id="wall-share-why" hidden>None of these lines is marked fine to forward.</span></p>'
             f'<p class="wall-count" id="wall-count" role="status">All {len(ids)} lines</p></div>')
    cover = C.cover(site, depth, [('life/', 'Life areas'), (path, 'Lines to live by')], 'Lines to live by',
                    f'The {len(ids)} lines the map gives as answers, from across the library. {shareable} are marked fine to forward to a group '
                    'that shares their tradition; the rest are for your own reading.')
    # How the lines were chosen and checked, and how to use one, said from the site's own records (Rajesh Namase,
    # 2026-11-21: the hub pages should teach). Every count is measured on this build.
    checked = sum(1 for vid in ids if lib.nodes[vid]['status'] in ('witness-checked', 'print-checked'))
    own = sum(1 for vid in ids if lib.nodes[vid].get('flag'))   # fit for guidance, marked for one's own reading (CONTRIBUTING rule 6)
    checked_said = (f'Every one of the {len(ids)} lines here is print-checked or witness-checked' if checked == len(ids)
                    else f'{checked} of the {len(ids)} lines here are print-checked or witness-checked')
    how = site.link(depth, 'about/how-lines-are-checked/', 'How lines are checked')
    quoting = site.link(depth, 'life/quoting-a-line/', 'five checks')
    chosen = C.band('How these lines were chosen', ''.join(f'<p class="answer-explain">{x}</p>' for x in (
        f'Each line here answers at least one situation on the map. For every situation, from a hard decision to grief, '
        f'the map names the line that answers it best and usually one or two more, often from another text. The lines come from '
        f'{texts.word(len(used_texts))} texts: the {E(texts.joined(lib.nodes["t:" + t["id"]]["label"] for t in used_texts))}. '
        'A verse under a caution label for what it says, such as caste, gender or a threat, stays in its chapter and is never offered here. '
        + (f'{texts.word(own).capitalize()} {"line" if own == 1 else "lines"} here {"is" if own == 1 else "are"} marked in {"its chapter" if own == 1 else "their chapters"} '
           'for your own reading only, such as counsel to keep private or a line for those who share its faith.' if own else ''),
        f'Every verse carries one status word saying how far its Sanskrit was checked against independent sources, and the word is printed '
        f'under each line. {checked_said}, and {how} explains each word. The English under each line is our own meaning, in plain '
        'English, written from the original.',
        'To use them, read slowly until one line meets what you are facing. Keep that one: save it, or copy it with its reference. '
        'Say it to yourself each morning and live with it for a week, noticing the moments it fits. '
        f'{shareable} of these lines, out of {library_share} in the whole library, are marked fine to forward to a group that shares their '
        f'tradition; for a group of mixed faiths, a saying from another tradition fits better. Before you quote any line to someone else, read the {quoting}.')),
        ident='chosen', cls='band-raised')
    wall = (f'<section class="band surface-page" aria-labelledby="wall-title"><div class="wrap thread-in"><h2 class="vh" id="wall-title">The lines</h2>'
            f'{tools}<ol class="wall" id="wall">{"".join(items)}</ol>'
            '<p class="wall-more"><button class="btn btn-quiet" id="wall-more" type="button" hidden>Show more lines</button></p>'
            '<p class="wall-none" id="wall-none" role="status" hidden>No line matches all of those choices. '
            '<button class="btn btn-quiet" id="wall-reset" type="button">Show all lines</button></p></div></section>')
    nxt = C.where_next(site, depth, [
        ('life/quoting-a-line/', 'Quoting a line to others', 'Five checks before you post one'),
        ('life/sayings/', 'Sayings', 'Proverbs and philosophers’ lines from other traditions'),
        ('', 'Ask', 'Say what weighs on you in your own words')])
    return page(site, path=path, title='Lines to live by: the verses the guide leans on | Vivek Sarita',
                description=f'{len(ids)} verses that answer real situations, from the Gita, the Niti texts, the Ramayana and the Upanishads, '
                            'with Sanskrit and plain English.',
                body=cover + chosen + wall + nxt, styles=('cover', 'verse', 'life'), scripts=('lines',), section='life/')


# The line offered on the Saved lines page while nothing is saved. Named here; the build stops if it is ever unfit for guidance.
KEPT_FIRST = 'v:Gita 2.47'


def kept(site):
    """Kept lines: the verses a reader pressed Keep on, read from the browser's own storage. The page is
    the same for everyone and holds no one's lines, so search engines are asked to leave it out."""
    path, depth = 'life/kept/', 2
    cover = C.cover(site, depth, [('life/', 'Life areas'), (path, 'Saved lines')], 'Saved lines',
                    'The lines you pressed Save on. They are stored in this browser, on this device only: no account, nothing sent anywhere.')
    body = ('<section class="band surface-page" aria-labelledby="kept-title"><div class="wrap thread-in"><h2 class="vh" id="kept-title">Your saved lines</h2>'
            '<p class="kept-status" id="kept-status" role="status">Looking for your saved lines.</p>'
            # My book: the saved lines read leaf by leaf, drawn on one picture, or printed as a small booklet
            # (web/js/kept.js). The script shows the row once there is a line to read.
            '<div class="kept-book" id="kept-book" hidden><p class="kept-book-actions">'
            '<button class="btn" type="button" id="book-read">Read as a book</button>'
            '<button class="btn btn-quiet" type="button" id="book-picture">Share as one picture</button>'
            '<button class="btn btn-quiet" type="button" id="book-print">Print my book</button></p>'
            '<p class="copy-status" id="book-status"></p></div>'
            f'<div class="kept-start" id="kept-start" hidden><h3 class="sit-sub">A line to keep first</h3>'
            f'{C.leaf(site, depth, site.lib.nodes[KEPT_FIRST], small=True)}</div>'
            '<ol class="leaves leaves-small kept" id="kept"></ol>'
            '<p class="kept-clear" id="kept-clear" hidden><button class="btn btn-quiet" type="button" id="kept-clear-ask">Remove all saved lines</button>'
            '<span id="kept-clear-sure" hidden> Remove them all from this device? '
            '<button class="btn btn-quiet" type="button" id="kept-clear-yes">Yes, remove all</button> '
            '<button class="btn btn-quiet" type="button" id="kept-clear-no">No, keep them</button></span></p>'
            '<noscript><p class="prose">Saved lines need JavaScript, because they are stored in your browser and nowhere else.</p></noscript>'
            '</div></section>'
            # The booklet the page prints: a title page, then the saved lines. Empty until the script fills it, and
            # never shown on screen.
            '<section class="my-book" id="my-book" aria-label="My book, as it prints"></section>')
    nxt = C.where_next(site, depth, [
        ('life/lines/', 'Lines to live by', 'The lines the guide leans on, to keep from'),
        ('', 'Ask', 'Say what weighs on you in your own words'),
        ('about/privacy/', 'Privacy', 'Everything the site keeps, and where')])
    return page(site, path=path, title='Saved lines | Vivek Sarita',
                description='The verses you kept, stored in your own browser on this device only.',
                body=cover + body + nxt, styles=('cover', 'verse', 'life', 'byleaf'), scripts=('kept',), section='life/', listed=False)


def tradition_slug(y):
    return y['file'].rsplit('/', 1)[-1][:-3]


# "7 sayings from Stoics" reads wrongly: these traditions take an article or a small letter after "from".
FROM = {'Buddhist canon': 'the Buddhist canon', 'Stoics': 'the Stoics', 'Marathi saints': 'the Marathi saints', 'Modern essayists': 'modern essayists'}


def traditions(lib):
    """Sayings that are verified, grouped by tradition in file order. Unverified ones are never shown."""
    groups = {}
    for y in sorted(lib.of_type('saying'), key=lambda y: (y['file'], y['line'])):
        if y.get('verified'):
            groups.setdefault(tradition_slug(y), []).append(y)
    return groups


# The sayings traditions as the sayings page names them in its opening, in one sentence.
TRADITIONS_SAID = ('marathi-proverbs', 'hindi-proverbs', 'english-proverbs', 'sanskrit-one-liners', 'marathi-saints',
                   'india-across-communities', 'buddhist', 'chinese', 'greek-and-western', 'stoics', 'modern-essayists',
                   'vivekananda', 'ramakrishna')
TRADITIONS_SAID_TEXT = ('Marathi, Hindi and English proverbs; Sanskrit one-liners; the Marathi saints; lines revered across India’s '
                        'communities, such as the Thirukkural and the couplets of the Hindi saint poets; the Buddhist canon; Chinese teachers; Greek and other '
                        'Western writers; the Stoics; modern essayists; Swami Vivekananda; and Ramakrishna')



def traditions_said(groups):
    """The sayings page's sentence names every tradition the files hold, and no other; check_site.py proves the refusal."""
    if set(groups) != set(TRADITIONS_SAID):
        from .model import BuildError
        raise BuildError(f'the sayings page names traditions {sorted(TRADITIONS_SAID)} but the files hold {sorted(groups)}')


def sayings(site):
    lib = site.lib
    path, depth = 'life/sayings/', 2
    groups = traditions(lib)
    total = sum(len(g) for g in groups.values())
    ranked = sorted(groups.items(), key=lambda kv: (-len(kv[1]), kv[0]))
    most = len(ranked[0][1])
    # Each tradition as a tile: its name, one of its sayings as a taste, a strip of its sayings on one scale, the count.
    rows = ''.join(C.tile(site, depth, f'life/sayings/{slug}/', C.inline(g[0]['tradition']), f'“{C.inline(saying_parts(g[0])[1].strip())}”',
                          strip=C.ticks(len(g), most), counts=[f'<b>{len(g)}</b> {"saying" if len(g) == 1 else "sayings"}'])
                   for slug, g in ranked)
    cover = C.cover(site, depth, [('life/', 'Life areas'), (path, 'Sayings')], 'Sayings',
                    f'{total} proverbs and philosophers’ lines from {len(groups)} traditions, each checked against a source, with what it means '
                    'and the situation it fits. They sit beside the verses on the theme pages.')
    # Where the sayings come from, how they were checked and how they are used, from the sayings files' own rules.
    # The traditions in words a reader can take in at once; the build stops when the files hold a tradition this list
    # does not name, so the sentence never drifts from the data.
    traditions_said(groups)
    names = TRADITIONS_SAID_TEXT
    where = C.band('Where these sayings come from', ''.join(f'<p class="answer-explain">{x}</p>' for x in (
        f'The sayings come from {texts.word(len(groups))} traditions: {names}. Some are proverbs that belong to a language and have no single author; '
        'others come from a book or a teacher, and their source is named with them.',
        'Each one was checked against a written source, and only the ones confirmed there are shown. Where a popular version differs from the '
        'source, the source’s wording is used. Proverbs that rest on caste, gender, skin color or disability were left out on purpose, and so '
        'was any that calls a person a donkey, a dog or a snake.',
        'On the theme pages a saying sits beside the verses for the same situation. In a group of mixed faiths, a proverb or a philosopher’s line '
        'can carry the same point without speaking from within one tradition.')),
        ident='where-from', cls='band-raised')
    body = where + C.band('By tradition', f'<ul class="tiles">{rows}</ul>', ident='traditions')
    nxt = C.where_next(site, depth, [
        ('life/lines/', 'Lines to live by', 'The verses the map uses as answers'),
        ('life/quoting-a-line/', 'Quoting a line to others', 'Five checks before you post one'),
        ('life/', 'Life areas', f'The {texts.word(len(lib.areas))} areas and every starting point')])
    return page(site, path=path, title='Sayings: proverbs and philosophers’ lines by tradition | Vivek Sarita',
                description=f'{total} verified sayings from {len(groups)} traditions, from Marathi and Hindi proverbs to the Stoics, each with its meaning and the situation it fits.',
                body=cover + body + nxt, styles=('cover', 'verse', 'life'), section='life/')   # verse.css sets the opening's reading paragraphs


def tradition(site, slug):
    lib = site.lib
    group = traditions(lib)[slug]
    name = group[0]['tradition']
    path, depth = f'life/sayings/{slug}/', 3
    items = []
    for y in group:
        used = [lib.nodes[s] for s in lib.into(y['id'], 'mixed')]
        links = ('<p class="saying-used">Beside: ' + '; '.join(site.link(depth, urls.situation(lib, s), E(s['label'])) for s in used) + '</p>') if used else ''
        items.append(f'<li>{saying(lib, y["id"], fits=True)}{links}</li>')
    plain = re.sub(r'\s*\(.*$', '', name)
    cover = C.cover(site, depth, [('life/', 'Life areas'), ('life/sayings/', 'Sayings'), (path, plain)], C.inline(name),
                    f'{len(group)} {"saying" if len(group) == 1 else "sayings"}, each checked against a source.')
    body = f'<section class="band surface-page" aria-labelledby="sayings-title"><div class="wrap thread-in"><h2 class="vh" id="sayings-title">The sayings</h2><ol class="sayings">{"".join(items)}</ol></div></section>'
    order = sorted(traditions(lib))
    after = order[(order.index(slug) + 1) % len(order)]
    nxt = C.where_next(site, depth, [
        (f'life/sayings/{after}/', re.sub(r'\s*\(.*$', '', traditions(lib)[after][0]['tradition']), 'The next tradition'),
        ('life/sayings/', 'All sayings', 'Every tradition'),
        ('life/quoting-a-line/', 'Quoting a line to others', 'Five checks before you post one')])
    return page(site, path=path, title=[f'{plain}: sayings with their meaning', f'{plain}: sayings', plain],
                description=f'{len(group)} sayings from {FROM.get(plain, plain)}, each with its meaning and the situation it fits.',
                body=cover + body + nxt, styles=('cover', 'life'), section='life/')


def checks(lib):
    """The five checks before posting, read from MAP.md so the page never drifts from the map."""
    text = open(os.path.join(lib.root, 'MAP.md'), encoding='utf-8').read()
    part = text.split('## Checklists before posting', 1)[1].split('\n## ', 1)[0]   # this section only, up to the next heading
    found = re.findall(r'^\d+\.\s+\*\*(.+?):?\*\*:?\s*(.+)$', part, re.M)
    if len(found) < 3:
        from .model import BuildError
        raise BuildError('MAP.md: the checklist before posting was not found')
    return found


def quoting(site):
    from . import caution
    lib = site.lib
    path, depth = 'life/quoting-a-line/', 2
    items = ''.join(f'<li><h3>{E(name.rstrip(":"))}</h3><p>{C.inline(body[0].upper() + body[1:])}</p></li>' for name, body in checks(lib))
    cover = C.cover(site, depth, [('life/', 'Life areas'), (path, 'Quoting a line to others')], 'Quoting a line to others',
                    'A line that steadies you in private can wound when it is posted at someone. Five checks before you quote one, '
                    'and how this guide marks the lines that should stay with you.')
    five = C.band('Five checks before you post', f'<ol class="checks">{items}</ol>', ident='checks',
                  note='Whether to post at all is a separate judgment. These help decide whether a quoted line will help or hurt.')
    hard, _ = caution.census(lib)
    share = sum(1 for v in lib.verses if v.get('group_ok'))
    on_wall = sum(1 for vid in wall_order(lib) if lib.nodes[vid].get('group_ok'))   # the same count Lines to live by shows
    rows = []
    for t in texts.TEXTS:
        vs = [v for v in lib.verses if v['text'] == t['id']]
        rows.append(f'<tr><th scope="row">{texts.tag(t["id"], E(lib.nodes["t:" + t["id"]]["label"]))}</th><td>{len(vs):,}</td>'
                    f'<td>{sum(1 for v in vs if v.get("group_ok"))}</td><td>{sum(1 for v in vs if v["guide_ok"] and v["flag"])}</td>'
                    f'<td>{sum(1 for v in vs if not v["guide_ok"])}</td></tr>')
    table = ('<div class="chart-scroll" tabindex="0" role="region" aria-label="How the lines are marked, by text"><table class="plain">'
             '<caption>How the verses of each text are marked</caption><thead><tr><th scope="col">Text</th><th scope="col">Verses</th>'
             '<th scope="col">Fine to forward</th><th scope="col">For your own reading</th><th scope="col">Never offered as guidance</th></tr></thead>'
             f'<tbody>{"".join(rows)}</tbody></table></div>')
    known = [label for label, _ in caution.LABELS] + [caution.FALLBACK]
    labels = ''.join(f'<li>{E(label)} <span class="label-count">{C.count(hard[label], "verse")}</span></li>' for label in known if hard[label])
    marks = C.band('How the guide marks a line', (
        f'<dl class="marks"><div><dt>Fine to forward</dt><dd>{share} verses across the library, {on_wall} of them on Lines to live by, chosen as '
        'fit to quote to a group that shares their tradition, each checked against a second source. For a group of mixed faiths, a saying '
        'from another tradition fits better. Everything else is for your own reading.</dd></div>'
        '<div><dt>For your own reading</dt><dd>Fine as counsel to yourself, and not marked for forwarding: it speaks from inside one faith\'s worship '
        'and practice, or it is private counsel that reads as harsh when aimed at someone else.</dd></div>'
        '<div><dt>Read with care</dt><dd>A hard verse: kept in its chapter as the text has it, under a label that says why, and never offered as an answer.</dd></div></dl>'
        f'{table}<h3 class="sit-sub">The labels a hard verse may wear</h3><ul class="labels">{labels}</ul>'), ident='marks', cls='band-raised')
    nxt = C.where_next(site, depth, [
        ('life/lines/', 'Lines to live by', 'Turn on “Fine to forward” to see only the lines for a group that shares their tradition'),
        ('about/how-lines-are-checked/', 'How lines are checked', 'What each check status means'),
        ('life/sayings/', 'Sayings', 'Lines from other traditions, for a mixed audience')])
    return page(site, path=path, title='Quoting a line to others: five checks first | Vivek Sarita',
                description='Five checks before you quote a verse to someone else, and how lines are marked: fine to forward, '
                            'for your own reading, or never offered as guidance.',
                body=cover + five + marks + nxt, styles=('cover', 'life', 'charts'), section='life/')
