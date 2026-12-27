"""The home page: the question and the topics wheel, then today's reading, the areas of life and the texts."""
import collections
import hashlib
import json
import os
import re
from html import escape as E

from . import components as C
from . import icons, pages_text, texts, urls, wheel
from .layout import page
from .model import BuildError, tsv_rows

# The starting points shown on the home page, from the "What are you facing?" list in MAP.md.
# The starting points shown on the home page, by their MAP.md label (a feeling's id is its place in the
# map's list, which moves when a row is added).
GLOSS_SKIP = {'help', 'helps', 'helping'}
STARTS = ['Afraid of failing', 'Grieving someone', 'Unable to decide', 'Unable to settle my mind', 'Burnt out', 'Worried about money']
TODAY = 'v:Gita 2.47'   # the line the page is built with; the home script puts the day's own line in its place
DAYS = 366              # at most one line for each day of a year before the round starts again
# No help line box on the home page (Rajesh Namase, 2026-12-11: "remove this, it's not required", and off the Mind and
# Life and death area pages too). The helplines stay at the end of an answer to a crisis or abuse question (answer.js
# helpBlock; Rajesh Namase, 2026-12-02).
LINES_SHOWN = 12        # the lines the home page's small turner steps through, the first of them shown without JavaScript
PREVIEW = False         # build_site.py --preview sets it: draft rows of docs/myth-checks.tsv are shown only then
VERDICT_KEY = {'Not in the text': 'absent', 'In the text, but different': 'different', 'In the text': 'present'}


_ui = C.ui
ARROW = C.ARROW
BACK = _ui('<path d="M19 12H5M11 6l-6 6 6 6"/>')
UP = _ui('<path d="M12 19V5M5.5 11.5 12 5l6.5 6.5"/>')
LOCK = _ui('<rect x="5" y="10.5" width="14" height="10" rx="2.5"/><path d="M8.5 10.5V7.5a3.5 3.5 0 0 1 7 0v3"/>')
PREV = _ui('<path d="m14.5 6-6 6 6 6"/>')
NEXT = _ui('<path d="m9.5 6 6 6-6 6"/>')


WHEEL_TOPICS = ('docs', 'ask', 'wheel-topics.tsv')


def wheel_topics(lib):
    """docs/ask/wheel-topics.tsv: situation id -> the topics (ids without `k:`) it lights on the wheel in place of
    the three its lines teach most. An unknown id, a situation listed twice or one with no lexicon row stops the build."""
    in_lexicon = {row['target'] for row in lib.meta['ask_lexicon']}
    out = {}
    for n, (sid, topics) in tsv_rows(os.path.join(lib.root, *WHEEL_TOPICS), ['situation', 'topics']):
        ids = [t.strip() for t in topics.split(',') if t.strip()]
        if lib.nodes.get(sid, {}).get('type') != 'situation':
            raise BuildError(f'wheel-topics.tsv line {n}: unknown situation {sid}')
        if sid in out:
            raise BuildError(f'wheel-topics.tsv line {n}: {sid} listed twice')
        if sid not in in_lexicon:
            raise BuildError(f'wheel-topics.tsv line {n}: {sid} has no row in docs/ask/lexicon.tsv, so nothing lights it')
        bad = [t for t in ids if lib.nodes.get(t, {}).get('type') != 'concept']
        if not ids or bad:
            raise BuildError(f'wheel-topics.tsv line {n}: {"unknown topic " + ", ".join(bad) if bad else "no topics"}')
        if len(set(ids)) != len(ids):
            raise BuildError(f'wheel-topics.tsv line {n}: a topic is listed twice for {sid}')
        out[sid] = [t[2:] for t in ids]
    return out


def wheel_data(lib):
    """What the page needs to light topics as a question is typed: the everyday-word lexicon, each
    topic's own words, and for a theme or situation the topics its lines teach most. It also lets the page
    find a crisis phrase on the device, with no request made."""
    def topics_of(verses):
        seen = collections.Counter(k for v in verses for k in lib.out(v, 'teaches') if lib.nodes[v].get('guide_ok'))
        return [k[2:] for k, _ in sorted(seen.items(), key=lambda kv: (-kv[1], kv[0]))[:3]]

    lines = lambda s: lib.out(s, 'best') + lib.out(s, 'also')
    named = wheel_topics(lib)
    rows = []
    for row in lib.meta['ask_lexicon']:
        target = row['target']
        if target.startswith('k:'):
            lit = [target[2:]]
        elif target.startswith('th:'):
            lit = topics_of([v for s in lib.out(target, 'has') for v in lines(s)])
        elif target in named:
            lit = named[target]
        elif target.startswith('s:'):
            lit = topics_of(lines(target))
        else:
            lit = []   # a crisis, abuse or exempt cue lights nothing
        mark = {'crisis': 1} if target == 'crisis' else {'crisis': 1, 'abuse': 1} if target == 'abuse' else {'exempt': target} if target.startswith('exempt') else {}
        if target in named:
            mark['named'] = 1   # its topics count as if their own names were typed (web/js/ask-core.js, touchedTopics)
        rows.append({'cues': row['cues'], 'topics': lit, **mark})
    # A topic lights from its name and its gloss; a gloss word that many questions carry for another reason is left out:
    # "help" opens many questions ("help me decide") and lit Gratitude ("Remembering help received") for all of them.
    words = {t['id'][2:]: t['label'] + ' ' + ' '.join(w for w in t['gloss'].split() if w.strip('.,;:').lower() not in GLOSS_SKIP) for t in lib.topics}
    # The situations' map labels, which the Ask engine also learns its words from: with them and the cues the
    # page reads a question for a crisis exactly as the engine does, before any data is fetched.
    sits = [s['map_label'] for s in (n for n in lib.nodes.values() if n['type'] == 'situation')]
    out = {'rows': rows, 'words': words, 'sits': sits}
    # The fixed lines a crisis or abuse reply shows, so the help lines the page draws from this check are whole even
    # when the Ask data cannot be fetched: the crisis reply's comforting lines (cl), the abuse reply's (acl) and its fixed
    # lines (al), from the same loaders and gates as ask.json, and each only once a row is approved and reviewed.
    from . import indexes
    for key, ready in (('cl', indexes.crisis_lines(lib.root)), ('acl', indexes.abuse_comfort_lines(lib.root)), ('al', indexes.abuse_lines(lib.root))):
        if ready:
            out[key] = ready
    return out


def verse_feature(site, v):
    """Today's verse as the card shows it: the reference, our meaning as the headline, the Sanskrit, what the
    line is for and the step it advises, then what can be done with it. The day's own file holds the same."""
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
            use = (f'<div class="verse-use"><h4>A line for: {site.link(0, urls.situation(lib, s), E(s["label"]))}</h4>'
                   f'{C.counsel(s)}</div>')
            break
    side = use or (f'<div class="verse-use verse-links"><h4>Helps with</h4><ul>{"".join(answers)}</ul></div>' if answers else '')
    # The topics and the text check close the card in one quiet row: they are for the reader who wants to go
    # further, not the first thing to read.
    rows = ([('Topics' if 'class="sep"' in topics else 'Topic', topics)] if topics else []) + [
        ('Check', site.link(0, 'about/how-lines-are-checked/', E(C.STATUS[v['status']])))]
    more = ''.join(f'<div><dt>{k}</dt><dd>{val}</dd></div>' for k, val in rows)
    # The verse says which text it is from in its attribute too: the card and a picture made of it wear that text's pigment.
    return (f'<article class="verse verse-feature" data-pig="{texts.BY_ID[v["text"]]["pig"]}">'
            f'<p class="verse-ref">{site.link(0, urls.verse(v), E(C.reference(lib, v)))}</p>'
            f'<p class="verse-en">{E(v["en"])}</p>{C.gloss(lib, v)}{C.verse_text(v)}{side}'
            f'<div class="verse-actions">{site.link(0, urls.verse(v), "Read it in its chapter" + ARROW, cls="btn")}'
            f'{C.copy_button(lib, v)}</div>'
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


def start_area(lib, feeling):
    """The area of life a starting point opens into first: its pill wears that area's mark."""
    for sid in lib.out(feeling['id'], 'opens'):
        return lib.theme_area[lib.nodes[sid]['theme']]
    return ''


def lines_card(site):
    """Lines to live by, as a small turner: a fixed set of the map's curated lines in the wall's own order,
    the ones marked fine to forward. Without JavaScript the first line shows, with the way to all of them."""
    from . import pages_life
    lib = site.lib
    order = pages_life.wall_order(lib)
    picked = [vid for vid in order if lib.nodes[vid].get('group_ok') and lib.nodes[vid].get('guide_ok')][:LINES_SHOWN]
    items = []
    for i, vid in enumerate(picked):
        v = lib.nodes[vid]
        sits = [lib.nodes[s] for s in lib.curated[vid]]
        why = f'Answers “{E(sits[0]["label"])}”' + (f' and {len(sits) - 1} more' if len(sits) > 1 else '') + '.'
        pig = texts.BY_ID[v['text']]['pig']
        items.append(f'<li class="line-item" data-pig="{pig}"{" hidden" if i else ""}>'
                     f'<p class="leaf-ref"><span class="pig" aria-hidden="true"></span>{site.link(0, urls.verse(v), E(C.reference(lib, v)))}</p>'
                     f'{C.verse_text(v)}<p class="leaf-en">{E(v["en"])}</p>'
                     f'<p class="line-why">{site.link(0, urls.situation(lib, sits[0]), why)}</p></li>')
    pager = (f'<div class="pager" hidden><button class="icon-btn" type="button" data-step="-1" aria-label="Previous line">{PREV}</button>'
             f'<span class="pager-count" aria-hidden="true">1 of {len(items)}</span>'
             f'<button class="icon-btn" type="button" data-step="1" aria-label="Next line">{NEXT}</button></div>')
    return (f'<article class="home-card lines-card" aria-labelledby="lines-title"><div class="card-head"><h3 id="lines-title">Lines to live by</h3>{pager}</div>'
            f'<p class="vh" id="lines-live" role="status"></p><ol class="lines-list">{"".join(items)}</ol>'
            f'<p class="card-foot">{site.link(0, "life/lines/", f"All {len(order)} lines" + ARROW, cls="card-link")}</p></article>')


def strip(n, at):
    """A text's chapters as ticks on a thread, the kept chapter (counted from 0) marked by a ring and the ones
    before it drawn as read. home.js draws the same strip for the place a reader kept; keep the two alike."""
    w, pad = 440, 8
    step = (w - pad * 2) / max(1, n - 1)
    x = lambda i: pad + i * step
    marks = ''.join(f'<line class="{"read" if i <= at else "tick"}" x1="{x(i):.1f}" x2="{x(i):.1f}" y1="10" y2="26"/>' for i in range(n))
    return (f'<svg class="cont-strip" viewBox="0 0 {w} 36" aria-hidden="true" focusable="false">'
            f'<line class="base" x1="{pad}" x2="{w - pad}" y1="18" y2="18"/><line class="done" x1="{pad}" x2="{x(at):.1f}" y1="18" y2="18"/>'
            f'{marks}<circle class="ring" cx="{x(at):.1f}" cy="18" r="6"/></svg>')


def cont_card(site):
    """Continue reading: the chapter and verse this reader last read, kept on the device by the reader page, with
    its text's chapters as a strip. At rest (nothing kept yet, or storage switched off) it offers the first chapter
    of the Gita, the marker at its start. The page carries each text's chapter addresses, so the script can find
    the kept chapter's place among them."""
    from . import chapters
    lib = site.lib
    s = texts.stats(lib)['Gita']
    gita = chapters.files(lib, 'Gita')
    books = [[t['unit'], [chapters.path(lib, f) for f in chapters.files(lib, t['id'])]]
             for t in texts.TEXTS if texts.stats(lib)[t['id']]['verses']]
    data = json.dumps(books, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    return ('<article class="home-card cont-card" aria-labelledby="cont-title"><div class="card-head"><h3 id="cont-title">Continue reading</h3>'
            '<span class="tag">On this device</span></div>'
            '<div class="cont-body" id="cont-rest"><p class="cont-note">Open any chapter and your place is kept here, on this device only.</p>'
            f'<p class="cont-name"><b>{E(lib.nodes["t:Gita"]["label"])}</b><span>{s["verses"]:,} verses in {texts.parts("Gita", len(gita))}</span></p>'
            f'{strip(len(gita), 0)}'
            f'<p class="card-foot">{site.link(0, chapters.path(lib, gita[0]), "Start reading" + ARROW, cls="btn btn-quiet")}</p></div>'
            '<div class="cont-body" id="cont-place" hidden><p class="cont-note">The place you stopped, kept on this device.</p>'
            '<p class="cont-name"><b id="cont-name"></b><span id="cont-ref"></span></p><div id="cont-strip"></div>'
            # the script sets the address of the kept place; until then the link opens the same first chapter
            f'<p class="card-foot">{site.link(0, chapters.path(lib, gita[0]), "Continue" + ARROW, cls="btn btn-quiet", extra=" id=" + chr(34) + "cont-go" + chr(34))}</p></div>'
            f'<script type="application/json" id="cont-data">{data}</script></article>')


def topic_list(site):
    """Every topic on the dial as a link, grouped by area, in a disclosure under it: the way to the topics on a
    phone, where the dial is a picture without names, and a plain list for anyone who prefers one."""
    lib = site.lib
    groups = []
    for a in lib.areas:
        items = ''.join(f'<li>{site.link(0, urls.topic(lib, k), E(lib.nodes[k]["label"]))}</li>'
                        for k in sorted(a['topics'], key=lambda k: lib.nodes[k]['label'].lower()))
        groups.append(f'<li class="topic-group">{site.link(0, urls.area(a), E(a["name"]), cls="topic-area")}<ul>{items}</ul></li>')
    return (f'<details class="topic-list"><summary>List the {len(lib.topics)} topics</summary>'
            f'<ul class="topic-groups">{"".join(groups)}</ul></details>')


def claims(lib):
    """The rows of docs/myth-checks.tsv this build shows: the approved ones, or every row in a preview build."""
    return [r for r in lib.myth_checks if PREVIEW or r['status'] == 'approved']


def claim_scope(lib, r, counts=None):
    """What a check of a common claim was set against, in one sentence: every verse of a text held whole, or the
    verses of a selection. The home page and the social kit's myth-check posts (tools/make_social.py) both say it."""
    from .model import WHOLE_TEXTS
    n, name = (counts or texts.stats(lib))[r['text']]['verses'], texts.IN_SENTENCE[r['text']]
    return (f'Checked against all {n:,} verses of {name}, which the library holds whole.' if r['text'] in WHOLE_TEXTS
            else f'Checked against the {n:,} verses of {name} the library holds.')


def claims_band(site):
    """Common claims, checked: popular claims about a text the library holds, each a disclosure that opens without
    script to our check, the text it was checked against and the verses it cites, with our meaning of each. Empty
    (no band at all) while no row is shown, so a public build never carries a draft's words."""
    lib = site.lib
    rows = claims(lib)
    if not rows:
        return ''
    counts = texts.stats(lib)
    items = []
    for r in rows:
        scope = E(claim_scope(lib, r, counts))
        # A meaning that opens in lower case finishes the verse before it: an ellipsis says so.
        refs = ''.join(f'<li>{site.link(0, urls.verse(v), E(C.reference(lib, v)))}'
                       f'<span class="claim-en">{"…" if v["en"][:1].islower() else ""}{E(v["en"])}</span></li>'
                       for v in (lib.nodes[vid] for vid in r['verses']))
        items.append(f'<li><details class="claim-fold" id="claim-{r["id"]}"><summary>'
                     f'<span class="claim-verdict" data-verdict="{VERDICT_KEY[r["verdict"]]}">{E(r["verdict"])}</span>'
                     f'<h3 class="claim-q">\u201c{E(r["claim"])}\u201d</h3></summary>'   # quoted, so a skimming reader never takes a claim for our own statement
                     f'<div class="claim-body"><p class="claim-check">{E(r["check"])}</p><p class="claim-scope">{scope}</p>'
                     f'<ul class="claim-refs" aria-label="Verses cited">{refs}</ul></div></details></li>')
    draft = any(r['status'] != 'approved' for r in rows)
    note = ('Draft wording, waiting for approval: preview builds only. ' if draft else '') + \
        'Lines often credited to these texts, set against the text itself. Open one to see why, and the verses.'
    return ('<section class="home-band surface-page home-claims" aria-labelledby="claims-title"><div class="wrap">'
            '<div class="band-head"><h2 class="band-title" id="claims-title">Common claims, checked</h2>'
            f'<p class="band-note">{note}</p></div><ul class="claims">{"".join(items)}</ul></div></section>')


def site_data(site):
    """The site itself as data for a search engine (WebSite and Organization, the home page only), once the build has
    a public address. No search action: search engines no longer show a site search box, and no sameAs while the site
    has no profiles elsewhere (specification.website checklist, Rajesh Namase, 2026-12-12)."""
    if not site.base:
        return ''
    home = site.url('')
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'WebSite', '@id': home + '#website', 'url': home, 'name': 'Vivek Sarita', 'inLanguage': 'en',
         'description': 'A life guide from the Gita, the Niti texts and other old Indian wisdom.',
         'publisher': {'@id': home + '#organization'}},
        {'@type': 'Organization', '@id': home + '#organization', 'name': 'Vivek Sarita', 'url': home,
         'logo': {'@type': 'ImageObject', 'url': site.url('assets/img/icon-512.png'), 'width': 512, 'height': 512}}]}
    return '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + '</script>'


def llms_txt(site, listed):
    """/llms.txt (llmstxt.org): the site in a few lines for a language model, linking only to pages this build lists in
    its sitemap (specification.website checklist, Rajesh Namase, 2026-12-12)."""
    from .layout import ABOUT, MORE, SECTIONS
    shown = set(listed)
    row = lambda path, name, note='': f'- [{name}]({site.url(path)})' + (f': {note}' if note else '') + '\n' if path in shown else ''
    # A heading only over rows: the texts' folders join once docs/release.json releases them.
    section = lambda name, rows: f'\n## {name}\n\n{rows}' if rows else ''
    notes = {'life/': 'everyday situations, each with advice in plain words and the verses it comes from',
             'topics/': 'every topic the verses touch, A to Z', 'wisdom-map/': 'how the ideas and the texts connect'}
    out = ('# Vivek Sarita\n\n> A life guide from the Gita, the Niti texts and other old Indian wisdom. A reader says what weighs '
           'on them and gets advice in plain words, then the verses it comes from, each in the original with an English meaning.\n\n'
           '## Start here\n\n' + ''.join(row(p, n, notes.get(p, '')) for p, n in SECTIONS + MORE[:2]) +
           section('Texts', ''.join(row(texts.HOME[t['id']] + '/', site.lib.nodes['t:' + t['id']]['label'], t['blurb']) for t in texts.TEXTS)) +
           section('About', ''.join(row(p, n) for p, n in ABOUT)))
    return out


def build(site):
    lib = site.lib
    counts = lib.meta['nodes']
    by_label = {f['map_label']: f for f in lib.of_type('feeling')}
    missing = [s for s in STARTS if s not in by_label]
    if missing:
        raise BuildError(f'pages_home.py: MAP.md has no starting point named {missing}')
    starts = ''.join(f'<li><button class="start" type="button" data-ask="I am {E(f["map_label"][0].lower() + f["map_label"][1:])}">'
                     f'{icons.area(start_area(lib, f), "ic-start")}{E(f["label"])}</button></li>' for f in (by_label[s] for s in STARTS))
    feelings = len(lib.of_type('feeling'))
    data = json.dumps(wheel_data(lib), ensure_ascii=False, separators=(',', ':'), sort_keys=True).replace('</', '<\\/')

    # The hero, on paper: the question is the page's headline, the box under it carries its own label, and
    # the topics wheel stands beside it as the dial. An answer is written under the box, in the left column.
    hint = ('<p class="ask-hint" aria-hidden="true"><kbd>Enter</kbd> to ask'
            '<span class="ask-hint-more"><span class="ask-hint-dot"></span><kbd>Shift</kbd> + <kbd>Enter</kbd> for a new line</span>'
            '<span class="ask-hint-slash"><span class="ask-hint-dot"></span><kbd>/</kbd> to come back here</span></p>')
    form = (
        '<form class="ask" id="ask" novalidate><div class="askline">'
        '<label class="ask-label" for="ask-q"><span class="ask-ring" id="ask-ring" aria-hidden="true"></span>Your question</label>'
        '<textarea id="ask-q" rows="2" maxlength="500" autocomplete="off" enterkeyhint="send" '
        'data-gramm="false" data-gramm_editor="false" data-enable-grammarly="false" '   # a writing-helper extension would send the words to its own servers: it is asked to stay out
        'placeholder="Say it in your own words" aria-describedby="ask-lede ask-private ask-touches ask-error"></textarea>'
        f'<div class="ask-bar">{hint}<button class="ask-send" type="submit">{UP}<span class="vh" id="ask-send-name">Ask</span></button></div></div>'
        '<p class="ask-error" id="ask-error" role="alert"></p>'
        f'<p class="ask-private" id="ask-private">{LOCK}<span id="ask-private-text">Private: your question stays on this device.</span></p>'
        # While a question is typed this line names the topics its words touch; at rest it is empty and keeps its height.
        '<p class="ask-touches" id="ask-touches" role="status"></p>'
        # While an answer is prepared: one bar that moves on as the reply comes in; the answer is drawn once, whole.
        '<div class="ask-progress" id="ask-progress" role="progressbar" aria-label="Preparing your answer" aria-valuemin="0" '
        'aria-valuemax="100" aria-valuenow="0" hidden><span class="ask-progress-bar"></span></div></form>')
    # The answer is a conversation (task #213): a list of exchanges, each an article headed by its question; the first
    # is this heading and body, each follow-up adds one (home.js). Under the latest answer, a box asks a follow-up; a
    # thread written against an earlier library build offers a new conversation instead.
    answer = ('<section class="answer" id="answer" aria-labelledby="answer-title" hidden>'
              f'<p class="answer-top"><button class="btn btn-quiet ask-again" type="button">{BACK}Start a new conversation</button></p>'
              '<ol class="answer-thread" id="answer-thread" role="list"><li class="exchange"><article aria-labelledby="answer-title">'
              '<h2 id="answer-title" tabindex="-1"></h2><div id="answer-body"></div></article></li></ol>'
              '<div class="answer-follow" id="answer-follow" hidden>'
              '<form class="ask-follow" id="ask-follow" novalidate hidden>'
              # The way to a new conversation sits on the label's row, away from the box: under it, a reader who has just
              # typed reached for it by habit and lost the thread (Rajesh Namase, 2026-12-05). The button under the box
              # shows only when the box is gone (library updated, or a thread that ended).
              '<div class="ask-follow-head"><label class="ask-follow-label" for="ask-follow-q">Ask a follow-up</label>'
              '<button class="ask-again ask-follow-new" type="button">New conversation</button></div>'
              '<div class="ask-follow-line"><textarea id="ask-follow-q" rows="1" maxlength="500" autocomplete="off" enterkeyhint="send" '
              'data-gramm="false" data-gramm_editor="false" data-enable-grammarly="false" aria-describedby="ask-follow-error"></textarea>'
              f'<button class="ask-send" type="submit">{UP}<span class="vh" id="ask-follow-name">Ask</span></button></div>'
              '<p class="ask-follow-stage" id="ask-follow-stage"></p>'
              '<p class="ask-error" id="ask-follow-error" role="alert"></p></form>'
              '<p class="answer-stale" id="answer-stale" hidden>The library was updated.</p>'
              '<p class="answer-again"><button class="btn btn-quiet ask-again" type="button">Start a new conversation</button></p></div>'
              # Says once that a streamed answer is whole; the lines as they arrive are not read out one by one.
              '<p class="vh" id="answer-status" role="status"></p></section>')
    hero = (
        '<section class="hero surface-page" id="top" aria-labelledby="home-title"><div class="wrap hero-in"><div class="hero-main">'
        '<div class="hero-head"><h1 id="home-title">What weighs on you today?</h1>'
        # What the site is, for someone who has never seen it: said once, in plain words, before the box.
        f'<p class="ask-lede" id="ask-lede">Plain advice for your situation, from the Bhagavad Gita, Chanakya, Vidura '
        f'and {texts.word(len(texts.in_sanskrit()) - 3)} more Sanskrit texts.</p></div>'
        f'<div class="ask-flow" id="ask-flow">{form}{answer}</div>'
        '<noscript><p class="noscript">Asking a question needs JavaScript. Everything else on this site reads without it: '
        'start from today’s verse or an area of life below.</p></noscript>'
        f'<div class="starts"><h2 id="starts-title">Not sure how to put it? Start from one of these</h2><ul aria-labelledby="starts-title">{starts}'
        f'<li>{site.link(0, "life/", f"All {feelings} starting points" + ARROW, cls="start-all")}</li></ul></div>'
        '</div>'
        # The dial: the wheel on a disc of night, its hub on the thread that runs across the hero at the height of the
        # box's label ring. Under it, how to read it (the arrow keys named only where a keyboard is likely) and every topic as a link.
        f'<div class="home-wheel" id="home-wheel"><a class="skip-inline" href="#texts">Skip the topic dial</a>'
        f'<div class="home-dial wheel-disc surface-cover">{wheel.box(site, 0, dial=True)}</div>'
        '<p class="wheel-note">A thread joins two topics that share lines. Type a question and the topics it touches light up, '
        'tied to the hub.<span class="wheel-keys"> Point at a topic, or tab to the dial and use the arrow keys; Page Up and Page Down move from area to area.</span></p>'
        f'{topic_list(site)}</div>'
        '</div></section>')

    pig = texts.BY_ID[lib.nodes[TODAY]['text']]['pig']
    today = (f'<article class="today today-card surface-pig" aria-labelledby="today-title" data-days="{len(daily(lib))}" data-pig="{pig}">'
             '<div class="today-head"><div><h3 id="today-title" tabindex="-1">A verse to begin with</h3><p class="today-date" id="today-date" hidden></p></div>'
             '<div class="today-week" id="today-week" hidden></div></div>'
             f'{verse_feature(site, lib.nodes[TODAY])}'
             '<p class="today-more" id="today-more" hidden><button class="btn btn-quiet" id="today-next" type="button">Another verse</button></p></article>')
    read = ('<section class="home-band band-raised surface-page read-today" id="read" aria-labelledby="read-title"><div class="wrap">'
            '<div class="band-head"><h2 class="band-title" id="read-title" tabindex="-1">Read today</h2>'
            '<p class="band-note">A verse for each day, the place you stopped reading, and lines worth keeping.</p></div>'
            f'<div class="read-grid">{today}{cont_card(site)}{lines_card(site)}</div></div></section>')

    from . import pages_life
    areas = ('<section class="home-band surface-page home-areas" aria-labelledby="areas-title"><div class="wrap">'
             f'<div class="band-head"><h2 class="band-title" id="areas-title">{texts.word(len(lib.areas)).capitalize()} areas of life</h2>'
             f'{site.link(0, "life/", "All life areas" + ARROW, cls="card-link")}</div>'
             f'{pages_life.area_tiles(site, 0)}</div></section>')

    note = (f'{counts["verse"]:,} verses in {counts["text"]} texts, {counts["situation"]} everyday situations, '
            f'{counts["concept"]} topics and {sum(1 for y in lib.of_type("saying") if y.get("verified"))} sayings from other traditions.')
    shelf = ('<section class="home-band surface-cover home-texts" aria-labelledby="texts"><div class="wrap">'
             f'<div class="band-head"><h2 class="band-title" id="texts" tabindex="-1">The texts</h2><p class="band-note">{note}</p></div>'
             f'{pages_text.shelf(site, 0, [t["id"] for t in texts.TEXTS], place=False, bento=True)}</div></section>')

    from . import paths, stories
    story_band = stories.home_band(site)
    body = hero + shelf + read + story_band + paths.home_band(site) + claims_band(site) + areas + f'<script type="application/json" id="wheel-data">{data}</script>' + site_data(site)
    # Scroll reveal C (web/js/reveal.js): a band's title rises from behind its rule, so its words sit in a clipping span.
    body = re.sub(r'(<h2 class="band-title"[^>]*>)(.*?)(</h2>)', r'\1<span class="rv-mask"><span>\2</span></span>\3', body)
    return page(site, path='', title='Vivek Sarita: a life guide from the Gita and Niti texts',
                description='Say what weighs on you and get advice in plain words, then the verses it comes from: the Bhagavad Gita, '
                            'Vidura, Chanakya, the Ramayana and the Upanishads.',
                body=body, styles=('wheel', 'verse', 'answer', 'cover', 'shelf', 'home', 'voice') + (('guide',) if story_band else ()), scripts=('home', 'plans', 'voice', 'reveal') if paths.SHOWN else ('home', 'voice', 'reveal'), body_class='home', ask=False)
