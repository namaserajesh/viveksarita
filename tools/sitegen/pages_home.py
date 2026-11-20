"""The home page: the question, the topics wheel, the areas of life, today's verse."""
import collections
import hashlib
import json
from html import escape as E

from . import components as C
from . import design, icons, pages_text, texts, urls, wheel
from .layout import page
from .model import BuildError

# The starting points shown on the home page, from the "What are you facing?" list in MAP.md.
# The starting points shown on the home page, by their MAP.md label (a feeling's id is its place in the
# map's list, which moves when a row is added).
STARTS = ['Afraid of failing', 'Grieving someone', 'Unable to decide', 'Unable to settle my mind', 'Burnt out', 'Worried about money']
TODAY = 'v:Gita 2.47'   # the line the page is built with; the home script puts the day's own line in its place
DAYS = 366              # at most one line for each day of a year before the round starts again
# The site is read anywhere, so the line names what works anywhere first: the local emergency number and a
# directory of free helplines by country. The Indian numbers follow.
HELPLINES = 'https://findahelpline.com/'
CRISIS = ('In crisis, or thinking of harming yourself? Call your local emergency number, or find a free helpline in your '
          f'country at <a href="{HELPLINES}" rel="noopener">findahelpline.com</a>. In India: '
          '<a href="tel:14416">Tele-MANAS 14416</a> or <a href="tel:112">112</a>.')


def wheel_data(lib):
    """What the page needs to light topics as a question is typed: the everyday-word lexicon, each
    topic's own words, and for a theme or situation the topics its lines teach most."""
    def topics_of(verses):
        seen = collections.Counter(k for v in verses for k in lib.out(v, 'teaches') if lib.nodes[v].get('guide_ok'))
        return [k[2:] for k, _ in sorted(seen.items(), key=lambda kv: (-kv[1], kv[0]))[:3]]

    lines = lambda s: lib.out(s, 'best') + lib.out(s, 'also')
    rows = []
    for row in lib.meta['ask_lexicon']:
        target = row['target']
        if target.startswith('k:'):
            lit = [target[2:]]
        elif target.startswith('th:'):
            lit = topics_of([v for s in lib.out(target, 'has') for v in lines(s)])
        elif target.startswith('s:'):
            lit = topics_of(lines(target))
        else:
            lit = []   # a crisis phrase lights nothing
        rows.append({'cues': row['cues'], 'topics': lit})
    words = {t['id'][2:]: f"{t['label']} {t['gloss']}" for t in lib.topics}
    return {'rows': rows, 'words': words}


def verse_feature(site, v):
    lib = site.lib
    if not v.get('guide_ok'):
        raise ValueError(f'{v["id"]} is not fit for guidance and cannot be today\'s verse')
    topics = ' <span class="sep" aria-hidden="true">·</span> '.join(
        site.link(0, urls.topic(lib, k), f'{E(lib.nodes[k]["label"])} <span lang="sa">{E(lib.nodes[k]["sa"])}</span>')
        for k in lib.verse_topics(v['id']))
    answers = []
    for sid in lib.verse_situations(v['id']):
        s = lib.nodes[sid]
        if lib.themes[s['theme']]['part'] != 'life':
            continue
        a = lib.area_by_id[lib.theme_area[s['theme']]]
        answers.append('<li>' + site.link(0, urls.situation(lib, s), E(s['label'])) + ', in ' + site.link(0, urls.area(a), E(a['name'])) + '</li>')
    # The situation this line is the best answer to, with what its lines advise: a verse alone asks the
    # reader to work out what to do with it, and most will not.
    use = ''
    for sid in lib.verse_situations(v['id']):
        s = lib.nodes[sid]
        if s['counsel'] and v['id'] in lib.out(sid, 'best'):
            use = (f'<div class="verse-use"><h3>A line for: {site.link(0, urls.situation(lib, s), E(s["label"]))}</h3>'
                   f'{C.counsel(s)}</div>')
            break
    # Left: the verse and what can be done with it. Right: what to do about it in one's own life, set as a
    # card, so the verse and its use sit side by side. The topics and the text check close the left side in
    # one quiet line each: they are for the reader who wants to go further, not the first thing to read.
    rows = ([('Topics' if ' · ' in topics or 'class="sep"' in topics else 'Topic', topics)] if topics else []) + [
        ('Check', site.link(0, 'about/how-lines-are-checked/', E(C.STATUS[v['status']])))]
    more = ''.join(f'<div><dt>{k}</dt><dd>{val}</dd></div>' for k, val in rows)
    side = use or (f'<div class="verse-links"><h3>Helps with</h3><ul>{"".join(answers)}</ul></div>' if answers else '')
    # The verse says which text it is from in its attribute too: a picture made of it wears that text's pigment.
    return (f'<article class="verse verse-feature" data-pig="{texts.BY_ID[v["text"]]["pig"]}"><div class="verse-main">'
            f'<p class="verse-ref">{site.link(0, urls.verse(v), E(C.reference(lib, v)))}</p>'
            f'<p class="verse-en">{E(v["en"])}</p>{C.gloss(lib, v)}{C.sanskrit(v["sa"])}'
            f'<div class="verse-actions">{site.link(0, urls.verse(v), "Read it in its chapter", cls="btn btn-quiet")}'
            f'{C.copy_button(lib, v)}</div>'
            f'</div><div class="verse-side">{side}</div>'
            f'<dl class="verse-more">{more}</dl></article>')


def daily(lib):
    """The lines that take turns as today's verse: the best line of every situation in MAP.md, fit for
    guidance and checked against a second source or a print. The order is fixed by a hash of each
    verse's id, so the texts are mixed and every build gives the same round."""
    pool = set()
    for s in lib.of_type('situation'):
        for vid in lib.out(s['id'], 'best'):
            v = lib.nodes[vid]
            # A meaning that stops on a comma is half a sentence, finished by the next verse: it cannot stand alone here.
            if v.get('guide_ok') and v['status'] in ('print-checked', 'witness-checked') and v['en'].rstrip()[-1:] in '.?!"”’\'':
                pool.add(vid)
    return sorted(pool, key=lambda vid: hashlib.sha256(vid.encode('utf-8')).hexdigest())[:DAYS]


def days(site):
    """One small file per line of the round. The home script fetches the one for the reader's own date."""
    return {f'assets/data/today/{i}.html': verse_feature(site, site.lib.nodes[vid]) for i, vid in enumerate(daily(site.lib))}


def build(site):
    lib = site.lib
    counts = lib.meta['nodes']
    by_label = {f['map_label']: f for f in lib.of_type('feeling')}
    missing = [s for s in STARTS if s not in by_label]
    if missing:
        raise BuildError(f'pages_home.py: MAP.md has no starting point named {missing}')
    starts = ''.join(f'<li><button class="start" type="button" data-ask="I am {E(f["map_label"][0].lower() + f["map_label"][1:])}">'
                     f'{E(f["label"])}</button></li>' for f in (by_label[s] for s in STARTS))
    feelings = len(lib.of_type('feeling'))
    doors = ''.join('<li>' + site.link(0, urls.area(a), icons.area(a['id']) + f'<span class="door-name">{E(a["name"])}</span>'
                                                         f'<span class="door-blurb">{E(a["blurb"])}</span>') + '</li>' for a in lib.areas)
    data = json.dumps(wheel_data(lib), ensure_ascii=False, separators=(',', ':'), sort_keys=True).replace('</', '<\\/')
    body = (
        '<section class="cover surface-cover home-cover" id="top"><div class="wrap home-cover-in"><div class="home-left">'
        '<form class="ask" id="ask" novalidate>'
        '<h1><label for="ask-q">What weighs on you today?</label></h1>'
        # What the site is, for someone who has never seen it: said once, in plain words, before the box.
        f'<p class="ask-lede" id="ask-lede">Plain advice for your situation, from the Bhagavad Gita, Chanakya, Vidura '
        f'and {texts.word(len(texts.TEXTS) - 3)} more Sanskrit texts.</p>'
        '<div class="askline"><span class="thread-node" aria-hidden="true"></span>'
        '<textarea id="ask-q" rows="1" maxlength="500" autocomplete="off" enterkeyhint="send" '
        'data-gramm="false" data-gramm_editor="false" data-enable-grammarly="false" '   # a writing-helper extension would send the words to its own servers: it is asked to stay out
        'placeholder="Say it in your own words" aria-describedby="ask-lede ask-touches ask-error"></textarea>'
        '<button class="btn" type="submit">Ask</button></div>'
        '<p class="ask-error" id="ask-error" role="alert"></p>'
        # One line under the box. At rest it says the question is private; while a question is typed it names what the words are about.
        '<p class="ask-touches" id="ask-touches" role="status">Private: your question stays on this device.</p></form>'
        f'<div class="starts"><h2 id="starts-title">Not sure how to put it? Start from one of these</h2><ul aria-labelledby="starts-title">{starts}'
        f'<li>{site.link(0, "life/", f"All {feelings} starting points", cls="start-all")}</li></ul></div>'
        f'<p class="crisis">{CRISIS}</p>'
        f'<nav class="doors" id="doors" aria-labelledby="doors-title"><h2 id="doors-title">Or open an area of life</h2><ul>{doors}</ul></nav></div>'
        f'<div class="home-wheel"><a class="skip-inline" href="#today-title">Skip the topic wheel</a>{wheel.box(site, 0)}'
        '<p class="wheel-note">A thread joins two topics that share lines. Type a question and the topics it touches light up.</p></div>'
        '</div></section>'
        # The answer is written here by the Ask script. Empty and hidden until a question is asked.
        '<section class="answer surface-page" id="answer" aria-labelledby="answer-title" hidden><div class="wrap answer-in">'
        '<h2 id="answer-title" tabindex="-1"></h2><div id="answer-body"></div></div></section>'
        '<noscript><p class="noscript surface-page">Asking a question needs JavaScript. Everything else on this site reads without it: '
        'open an area of life above, or today’s verse below.</p></noscript>'
        f'<section class="today surface-page" aria-labelledby="today-title" data-days="{len(daily(lib))}"><div class="wrap today-in">'
        '<div class="today-head"><div><h2 id="today-title" tabindex="-1">A verse to begin with</h2><p class="today-date" id="today-date" hidden></p></div>'
        + design.pick(site, 'today', '', '<div class="today-week" id="today-week" hidden></div>') +
        '<button class="btn btn-quiet" id="today-next" type="button" hidden>Another verse</button></div>'
        f'{verse_feature(site, lib.nodes[TODAY])}</div></section>'
        + C.band('The texts', pages_text.shelf(site, 0, [t['id'] for t in texts.TEXTS]), ident='texts',
                 note=f'{counts["verse"]:,} verses in {counts["text"]} texts, {counts["situation"]} situations people bring to them, '
                      f'{counts["concept"]} topics and {sum(1 for y in lib.of_type("saying") if y.get("verified"))} sayings from other traditions.')
        + f'<script type="application/json" id="wheel-data">{data}</script>')
    return page(site, path='', title='Wisdom Library: a life guide from the Gita and Niti texts',
                description='Say what weighs on you and get advice in plain words, then the verses it comes from: the Bhagavad Gita, '
                            'Vidura, Chanakya, the Ramayana and the Upanishads.',
                body=body, styles=('wheel', 'home', 'verse', 'answer', 'cover', 'shelf'), scripts=('home',), body_class='home', ask=False)
