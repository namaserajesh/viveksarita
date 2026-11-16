"""The home page: the question, the topics wheel, the seven areas, today's verse."""
import collections
import hashlib
import json
from html import escape as E

from . import components as C
from . import pages_text, texts, urls, wheel
from .layout import page

# The starting points shown on the home page, from the "What are you facing?" list in MAP.md.
STARTS = ['f:2', 'f:3', 'f:1', 'f:4', 'f:5', 'f:12']
TODAY = 'v:Gita 2.47'   # the line the page is built with; the home script puts the day's own line in its place
DAYS = 366              # at most one line for each day of a year before the round starts again
CRISIS = ('In crisis, or thinking of harming yourself? Call <a href="tel:14416">Tele-MANAS 14416</a> '
          '(free, 24 hours, India) or <a href="tel:112">112</a> in an emergency.')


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
    topics = ''.join(
        '<li>' + site.link(0, urls.topic(lib, k), f'{E(lib.nodes[k]["label"])} <span lang="sa">{E(lib.nodes[k]["sa"])}</span>') + '</li>'
        for k in lib.verse_topics(v['id']))
    answers = []
    for sid in lib.verse_situations(v['id']):
        s = lib.nodes[sid]
        if lib.themes[s['theme']]['part'] != 'life':
            continue
        a = lib.area_by_id[lib.theme_area[s['theme']]]
        answers.append('<li>' + site.link(0, urls.situation(lib, s), E(s['label'])) + ', in ' + site.link(0, urls.area(a), E(a['name'])) + '</li>')
    links = ''
    if topics:
        links += f'<div class="verse-links"><h3>Topic</h3><ul>{topics}</ul></div>'
    if answers:
        links += f'<div class="verse-links"><h3>Answers</h3><ul>{"".join(answers)}</ul></div>'
    return (f'<article class="verse verse-feature"><div class="verse-main">'
            f'<p class="verse-ref">{site.link(0, urls.verse(v), E(C.reference(lib, v)))}</p>'
            f'{C.sanskrit(v["sa"])}<p class="verse-en">{E(v["en"])}</p></div><div class="verse-side">{links}'
            f'<div class="verse-links"><h3>Record</h3><p class="verse-record">'
            f'{site.link(0, "about/how-lines-are-checked/", E(C.STATUS[v["status"]]))}</p></div>'
            f'<div class="verse-actions">{site.link(0, urls.verse(v), "Read it in its chapter", cls="btn btn-quiet")}'
            f'{C.copy_button(lib, v)}</div></div></article>')


def daily(lib):
    """The lines that take turns as today's verse: the best line of every situation in MAP.md, fit for
    guidance and checked against a second source or a print. The order is fixed by a hash of each
    verse's id, so the texts are mixed and every build gives the same round."""
    pool = set()
    for s in lib.of_type('situation'):
        for vid in lib.out(s['id'], 'best'):
            v = lib.nodes[vid]
            if v.get('guide_ok') and v['status'] in ('print-checked', 'witness-checked'):
                pool.add(vid)
    return sorted(pool, key=lambda vid: hashlib.sha256(vid.encode('utf-8')).hexdigest())[:DAYS]


def days(site):
    """One small file per line of the round. The home script fetches the one for the reader's own date."""
    return {f'assets/data/today/{i}.html': verse_feature(site, site.lib.nodes[vid]) for i, vid in enumerate(daily(site.lib))}


def build(site):
    lib = site.lib
    counts = lib.meta['nodes']
    starts = ''.join(f'<li><button class="start" type="button" data-ask="I am {E(lib.nodes[f]["label"][0].lower() + lib.nodes[f]["label"][1:])}">'
                     f'{E(lib.nodes[f]["label"])}</button></li>' for f in STARTS)
    feelings = len(lib.of_type('feeling'))
    doors = ''.join('<li>' + site.link(0, urls.area(a), f'<span class="door-name">{E(a["name"])}</span>'
                                                         f'<span class="door-blurb">{E(a["blurb"])}</span>') + '</li>' for a in lib.areas)
    data = json.dumps(wheel_data(lib), ensure_ascii=False, separators=(',', ':'), sort_keys=True).replace('</', '<\\/')
    body = (
        '<section class="cover surface-cover home-cover" id="top"><div class="wrap home-cover-in"><div class="home-left">'
        '<form class="ask" id="ask" novalidate>'
        '<h1><label for="ask-q">What weighs on you today?</label></h1>'
        '<div class="askline"><span class="thread-node" aria-hidden="true"></span>'
        '<textarea id="ask-q" rows="1" maxlength="500" autocomplete="off" enterkeyhint="send" '
        'data-gramm="false" data-gramm_editor="false" data-enable-grammarly="false" '   # a writing-helper extension would send the words to its own servers: it is asked to stay out
        'placeholder="Tell it as you would to a friend" aria-describedby="ask-returns ask-error"></textarea>'
        '<button class="btn" type="submit">Ask</button></div>'
        '<p class="ask-error" id="ask-error" role="alert"></p>'
        '<p class="ask-touches" id="ask-touches" role="status">As you type, the topics your words touch are named here.</p>'
        '<p class="ask-returns" id="ask-returns">Up to three verses come back from the Gita, the Niti texts, the Ramayana and the Upanishads, '
        'each with its Sanskrit, a plain English meaning and why it fits. Your question stays on this page.</p></form>'
        f'<p class="crisis">{CRISIS}</p>'
        f'<div class="starts"><h2 id="starts-title">Or start from where you are</h2><ul aria-labelledby="starts-title">{starts}'
        f'<li>{site.link(0, "life/", f"All {feelings} starting points", cls="start-all")}</li></ul></div>'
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
        '<h2 id="today-title" tabindex="-1">Today’s verse</h2><p class="today-date" id="today-date" hidden></p>'
        f'{verse_feature(site, lib.nodes[TODAY])}</div></section>'
        + C.band('The texts', pages_text.shelf(site, 0, [t['id'] for t in texts.TEXTS]), ident='texts',
                 note=f'{counts["verse"]:,} verses in {counts["text"]} texts, {counts["situation"]} situations people bring to them, '
                      f'{counts["concept"]} topics and {sum(1 for y in lib.of_type("saying") if y.get("verified"))} sayings from other traditions.')
        + f'<script type="application/json" id="wheel-data">{data}</script>')
    return page(site, path='', title='Wisdom Library: a life guide from the Gita, the Niti texts and the Upanishads',
                description='Ask what weighs on you and get up to three verses from the Bhagavad Gita, Vidura, Chanakya, Krishna, '
                            'the Ramayana and the Upanishads, each with its Sanskrit, a plain English meaning and how it was checked.',
                body=body, styles=('wheel', 'home', 'verse', 'answer', 'cover', 'shelf'), scripts=('home',), body_class='home', ask=False)
