"""Reading plans: a whole text read a day at a time. The plans are a few lines of docs/plans.tsv (which text, and how
much a day); the days themselves are worked out here from the text's own chapters, so they stay right if a chapter
gains or loses a verse. A plan is built only while its text is released (texts.TEXTS), and only for a text the library
holds whole. The reader's progress lives in the browser (web/js/plans.js); the pages work without it as plain lists.

Every build checks each plan: every day's first and last verse exist in their chapter, in order, and the days cover
the whole text once, verse by verse, in reading order.
"""
import math
import os
import re
from html import escape as E

from . import chapters, texts, urls
from . import components as C
from .layout import page
from .model import BuildError
from .tsv import tsv_rows

FILE = os.path.join('docs', 'plans.tsv')
HEADER = ['id', 'text', 'per_day', 'description']
SECTION = 'scriptures/plans/'
NAME = 'Reading plans'
CAP = 40          # a chapter longer than this is split when the plan counts verses
SHOWN = []        # the plans this build writes, set by load()


def read(root):
    """The rows of docs/plans.tsv, checked for shape."""
    out, seen = [], set()
    for n, (pid, tid, per_day, description) in tsv_rows(os.path.join(root, FILE), HEADER):
        where = f'plans.tsv line {n}'
        if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', pid) or pid in seen:
            raise BuildError(f'{where}: the id {pid!r} must be a unique lowercase slug')
        seen.add(pid)
        if tid not in texts.BY_ID:
            raise BuildError(f'{where}: {tid!r} is not a text in docs/texts.json')
        if per_day != 'chapter' and not (per_day.isdigit() and 10 <= int(per_day) <= CAP):
            raise BuildError(f'{where}: per_day must be "chapter" or a number from 10 to {CAP}')
        if not 40 <= len(description) <= 150 or re.search('[‒-―]|--', description):
            raise BuildError(f'{where}: the description must be 40 to 150 characters, with no dash glyphs')
        out.append({'id': pid, 'text': tid, 'per_day': per_day, 'description': description})
    return out


def whole(root, text_id):
    """True when scriptures/README.md lists the text without calling it a selection or a pilot."""
    folder = texts.FOLDER[text_id]
    rel = folder[len('scriptures/'):] if folder.startswith('scriptures/') else folder
    with open(os.path.join(root, 'scriptures', 'README.md'), encoding='utf-8') as f:
        row = next((line for line in f if f'({rel}/README.md)' in line), None)
    return row is not None and texts.SHELF[text_id] != 'short' and not re.search(r'selection|pilot', row, re.I)


def days(lib, plan):
    """The plan's days in order: each {'n', 'file', 'first', 'last'} (indexes into the chapter's verses)."""
    out = []
    for f in chapters.files(lib, plan['text']):
        n = len(lib.by_file[f])
        parts = 1 if plan['per_day'] == 'chapter' or n <= CAP else math.ceil(n / int(plan['per_day']))
        size, extra = divmod(n, parts)
        start = 0
        for k in range(parts):
            end = start + size + (1 if k < extra else 0)
            out.append({'n': len(out) + 1, 'file': f, 'first': start, 'last': end - 1})
            start = end
    return out


def check(lib, plan, ds):
    """Every day's range exists and the days cover the text once, in reading order."""
    seen = []
    for d in ds:
        verses = lib.by_file.get(d['file'])
        if not verses or not 0 <= d['first'] <= d['last'] < len(verses):
            raise BuildError(f'plan {plan["id"]}: day {d["n"]} names a range that does not exist in {d["file"]}')
        seen += [v['id'] for v in verses[d['first']:d['last'] + 1]]
    order = [v['id'] for f in chapters.files(lib, plan['text']) for v in lib.by_file[f]]
    if seen != order:
        raise BuildError(f'plan {plan["id"]}: its days do not cover {plan["text"]} once, verse by verse, in reading order')


def load(lib):
    """Reads and checks every plan; keeps those whose text this build shows."""
    shown = texts.shown()
    SHOWN.clear()
    for plan in read(lib.root):
        if not whole(lib.root, plan['text']):
            raise BuildError(f'plan {plan["id"]}: {plan["text"]} is not stored whole (scriptures/README.md), so it cannot have a plan')
        plan['days'] = days(lib, plan)
        check(lib, plan, plan['days'])
        if plan['text'] in shown:
            SHOWN.append(plan)


def path(plan):
    return f'{SECTION}{plan["id"]}/'


def text_name(lib, plan):
    return lib.nodes['t:' + plan['text']]['label']


def title(lib, plan):
    """'The Bhagavad Gita in 18 days', from the name a sentence uses."""
    said = texts.IN_SENTENCE[plan['text']]
    return f'{said[0].upper()}{said[1:]} in {len(plan["days"])} days'


def size(lib, d):
    return d['last'] - d['first'] + 1


def label(lib, d):
    """What a day reads: the chapter, and the verses when the chapter is split."""
    verses = lib.by_file[d['file']]
    name = chapters.title(lib, d['file'])['short']
    if d['first'] == 0 and d['last'] == len(verses) - 1:
        return name
    return f'{name}, verses {verses[d["first"]]["ref"]} to {verses[d["last"]]["ref"]}'


def first_verse(lib, d):
    return lib.by_file[d['file']][d['first']]


def last_verse(lib, d):
    return lib.by_file[d['file']][d['last']]


def counts(lib, plan):
    sizes = [size(lib, d) for d in plan['days']]
    return sum(sizes), min(sizes), max(sizes)


def for_text(text_id):
    """The plan this build shows for a text, or None."""
    return next((p for p in SHOWN if p['text'] == text_id), None)


def nav_item():
    """The way to the plans in the menu, the footer and the Scriptures bar, only while some plan or path is shown."""
    from . import paths
    return [(SECTION, NAME)] if SHOWN or paths.SHOWN else []


def index(site):
    from . import paths
    lib = site.lib
    depth = SECTION.count('/')
    cover = C.cover(site, depth, [('scriptures/', 'Scriptures'), (SECTION, NAME)], NAME,
                    'A day at a time: a short path through one trouble, a verse and a step each day, or a whole text in daily readings. '
                    'No account, and nothing is sent anywhere.')
    themed = (C.band('Reading paths', f'<ul class="tiles">{"".join(paths.tile(site, depth, p) for p in paths.SHOWN)}</ul>', ident='paths',
                     note='One trouble at a time: each day is one verse and one step to take. '
                          '<span data-plan-js hidden>Start a path and this browser keeps your place, on this device only.</span>')
              if paths.SHOWN else '')
    tiles = []
    for plan in SHOWN:
        total, low, high = counts(lib, plan)
        each = f'{low} to {high} verses a day' if low != high else f'{low} verses a day'
        tiles.append(C.tile(site, depth, path(plan), E(title(lib, plan)), E(plan['description']),
                            counts=[f'<b>{len(plan["days"])}</b> days', f'{total:,} verses', each,
                                    f'<span class="plan-progress" data-plan-progress="{E(plan["id"])}" data-days="{len(plan["days"])}" hidden></span>']))
    listed = C.band('Whole texts', f'<ul class="tiles">{"".join(tiles)}</ul>', ident='all-plans',
                    note='Read at your own pace: a day is one sitting, whenever you have it. '
                         '<span data-plan-js hidden>Start a plan and this browser keeps your place and checks off each day you read, on this device only.</span>')
    nxt = C.where_next(site, depth, [('scriptures/', 'Scriptures', 'Every text on the shelf, to read in any order'),
                                     ('life/', 'Life areas', 'Every situation, with its advice and verses'),
                                     ('', 'Ask', 'Say what weighs on you in your own words')])
    return page(site, path=SECTION, title=['Reading plans: short paths and whole texts, a day at a time', NAME],
                description='Short reading paths for anger, worry, grief and more, and the Bhagavad Gita and other whole texts a day at a time. '
                            'Your browser keeps your place.' if 'Gita' in texts.shown() else
                            'Short reading paths and whole texts, a day at a time. Your browser keeps your place; nothing is sent anywhere.',
                body=cover + themed + (listed if SHOWN else '') + nxt, styles=('cover', 'plans'), scripts=('plans',), section='scriptures/')


def plan_page(site, pid):
    lib = site.lib
    plan = next(p for p in SHOWN if p['id'] == pid)
    here = path(plan)
    depth = here.count('/')
    t = texts.BY_ID[plan['text']]
    name, heading = text_name(lib, plan), title(lib, plan)
    total, low, high = counts(lib, plan)
    n = len(plan['days'])
    each = f'{low} to {high} verses a day' if low != high else f'{low} verses a day'
    # The tools work in the browser; the builder writes them hidden, so a page without scripts is a plain list of days.
    tools = (f'<div class="plan-tools" id="plan-tools" data-plan="{E(pid)}" data-days="{n}" data-name="{E(t['short'])} plan" data-path="{E(here)}" hidden>'
             '<p class="plan-status" id="plan-status">This browser keeps your place in the plan.</p>'
             '<p class="plan-actions"><button class="btn" type="button" id="plan-start">Start this plan</button>'
             '<a class="btn" id="plan-continue" hidden>Continue</a>'
             f'<a class="btn" id="plan-other" href="{E(site.href(depth, SECTION))}" hidden>Choose another plan</a></p></div>')
    cover = C.cover(site, depth, [('scriptures/', 'Scriptures'), (SECTION, NAME), (here, heading)], E(heading),
                    f'{E(plan["description"])} {n} days, {total:,} verses, {each}.', extra=tools)
    rows = []
    for d in plan['days']:
        v = first_verse(lib, d)
        ch = chapters.path(lib, d['file'])
        rows.append(
            f'<li class="plan-day" data-day="{d["n"]}"><span class="plan-day-num">Day {d["n"]}</span>'
            f'<span class="plan-day-what">{site.link(depth, urls.verse(v), E(label(lib, d)), extra=f' data-plan-day="{d["n"]}" data-chapter="{E(ch)}" data-last="{E(urls.anchor(last_verse(lib, d)))}"')}'
            f'<span class="plan-day-count">{C.count(size(lib, d), "verse")}</span></span>'
            f'<label class="plan-check" hidden><input type="checkbox" autocomplete="off" data-day="{d["n"]}"> <span>Read<span class="vh">: day {d["n"]}</span></span></label></li>')
    reset = ('<p class="plan-reset" id="plan-reset" hidden><button class="btn btn-quiet" type="button" id="plan-reset-ask">Start over</button>'
             '<span id="plan-reset-sure" hidden> Clear every day you marked in this plan? '
             '<button class="btn btn-quiet" type="button" id="plan-reset-yes">Yes, start over</button> '
             '<button class="btn btn-quiet" type="button" id="plan-reset-no">No, keep my place</button></span></p>')
    listed = C.band('The days', f'<ol class="plan-days" id="plan-days">{"".join(rows)}</ol>{reset}', ident='days',
                    note='Each day opens its chapter at the first verse of the reading. '
                         '<span data-plan-js hidden>Mark a day once you have read it.</span>')
    nxt = C.where_next(site, depth, [(urls.TEXT_HOME[plan['text']] + '/', name, f'All its {t["unit"]}, and how it was checked'),
                                     (SECTION, NAME, 'The other texts you can read a day at a time'),
                                     ('', 'Ask', 'Say what weighs on you in your own words')])
    return page(site, path=here, title=[f'{heading}: a daily reading plan', heading],
                description=[f'{heading}: {total:,} verses in {n} short daily readings, each in the original with a plain English meaning. '
                             'Your browser keeps your place.',
                             f'{heading}: {total:,} verses in {n} short daily readings. Your browser keeps your place.'],
                body=cover + listed + nxt, styles=('cover', 'plans'), scripts=('plans',), section='scriptures/',
                ask=False)   # "Start this plan" is the page's one primary action, so the header's Ask steps aside


def pages(lib):
    """The plan and path pages this build writes, as {folder address: builder}; none while neither is shown."""
    from . import paths
    if not SHOWN and not paths.SHOWN:
        return {}
    out = {SECTION: index, **paths.pages(lib)}
    for plan in SHOWN:
        out[path(plan)] = lambda s, pid=plan['id']: plan_page(s, pid)
    return out
