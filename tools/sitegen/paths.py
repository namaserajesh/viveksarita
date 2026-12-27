"""Reading paths: a theme a day at a time, each day one verse and one step to take. They live beside the whole-text
reading plans (plans.py) at scriptures/plans/<id>/ and keep the same interaction model: start, mark each day read,
carry on from the next day, start over. Progress lives in the same browser storage as the plans (web/js/plans.js),
so a path id may never be a plan id.

docs/paths.tsv holds a path as rows: its name, its one line, then its days in order. A day names a verse and the
situation or topic (docs/counsel.tsv) whose last sentence, "A step to take", is the day's step; no advice is written
for a path. Every build checks every path, shown or not: each verse exists, is fit for guidance, wears no caution
label, was checked against a second source or a print and belongs to a text this build shows, and it is one of the
step's own lines, so a step always stands on its verse.
"""
import os
import re
from html import escape as E

from . import texts, urls
from . import components as C
from .guides import NOT_BUT, verse_problem
from .layout import page
from .model import BuildError
from .tsv import tsv_rows

FILE = os.path.join('docs', 'paths.tsv')
HEADER = ['path', 'day', 'words', 'verse', 'step']
LENGTHS = (7, 21)
DASH = re.compile('[‒-―]|--')
SHOWN = []        # the paths this build writes, set by load()


def _prose(where, text, low, high):
    if not low <= len(text) <= high or DASH.search(text) or NOT_BUT.search(text):
        raise BuildError(f'{where}: {low} to {high} characters of plain prose, with no dash glyphs and no "not X, but Y"')


def read(root):
    """The paths in docs/paths.tsv, in file order, checked for shape: [{'id', 'name', 'about', 'days'}]."""
    out, by_id = [], {}
    for n, (pid, day, words, verse, step) in tsv_rows(os.path.join(root, FILE), HEADER):
        where = f'paths.tsv line {n}'
        if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', pid):
            raise BuildError(f'{where}: the path {pid!r} must be a lowercase slug')
        p = by_id.get(pid)
        if p is None:
            if day != 'name':
                raise BuildError(f'{where}: a path starts with its "name" row, and its rows stay together')
            p = by_id[pid] = {'id': pid, 'name': '', 'about': '', 'days': []}
            out.append(p)
        elif out[-1] is not p:
            raise BuildError(f'{where}: the rows of path {pid} must stay together')
        if day in ('name', 'about'):
            if verse or step or p[day] or (day == 'about' and not p['name']):
                raise BuildError(f'{where}: one "name" row, then one "about" row, with only the words column filled')
            _prose(where, words, *((10, 48) if day == 'name' else (40, 150)))
            p[day] = words
            continue
        if not p['about'] or day != str(len(p['days']) + 1):
            raise BuildError(f'{where}: the days of path {pid} follow its "about" row as 1, 2, 3 ... in order')
        if not verse or not step:
            raise BuildError(f'{where}: a day names its verse and the situation or topic its step comes from')
        if words:
            _prose(where, words, 20, 160)
        p['days'].append({'n': len(p['days']) + 1, 'verse': verse, 'step': step, 'words': words})
    for p in out:
        if len(p['days']) not in LENGTHS:
            raise BuildError(f'paths.tsv: path {p["id"]} has {len(p["days"])} days; a path has {" or ".join(map(str, LENGTHS))}')
    return out


def lines_of(lib, node):
    """The verse ids a situation or a topic gives as its own lines: a situation's best and further lines, a topic's
    verses that teach it."""
    if node['type'] == 'situation':
        return {v['id'] for v in lib.guidance(node['id'], 'best') + lib.guidance(node['id'], 'also')}
    return set(lib.into(node['id'], 'teaches'))


def check(lib, path):
    """Stops the build on a day the site may not show; attaches each day's verse and step nodes."""
    shown = texts.shown()
    seen_v, seen_s = set(), set()
    for d in path['days']:
        where = f'path {path["id"]}, day {d["n"]}'
        v = lib.nodes.get('v:' + d['verse'])
        if v is not None and v.get('type') != 'verse':
            v = None
        problem = verse_problem(v) or ('' if v['text'] in shown else 'belongs to a text this build does not show')
        if problem:
            raise BuildError(f'{where}: {d["verse"]} {problem}')
        node = lib.nodes.get(d['step'])
        if node is None or node['type'] not in ('situation', 'concept') or not node.get('counsel'):
            raise BuildError(f'{where}: {d["step"]} is not a situation or topic with counsel in docs/counsel.tsv')
        if v['id'] not in lines_of(lib, node):
            raise BuildError(f'{where}: {d["verse"]} is not one of the lines of {d["step"]}, so its step would not stand on it')
        if v['id'] in seen_v or node['id'] in seen_s:
            raise BuildError(f'{where}: the path already has {d["verse"] if v["id"] in seen_v else d["step"]}')
        seen_v.add(v['id'])
        seen_s.add(node['id'])
        d['v'], d['node'] = v, node


def load(lib, plan_ids):
    """Reads and checks every path; all of them are shown once checked (a path stands only on shown texts)."""
    SHOWN.clear()
    for path in read(lib.root):
        if path['id'] in plan_ids:
            raise BuildError(f'paths.tsv: {path["id"]} is also a plan in docs/plans.tsv; plans and paths share addresses and storage')
        check(lib, path)
        SHOWN.append(path)


def address(path):
    from .plans import SECTION
    return f'{SECTION}{path["id"]}/'


def tile(site, depth, path):
    """A path on the plans index: its name, its line, its days and how far the reader has got."""
    n = len(path['days'])
    texts_used = len({d['v']['text'] for d in path['days']})
    return C.tile(site, depth, address(path), E(path['name']), E(path['about']),
                  counts=[f'<b>{n}</b> days', 'a verse and a step each day',
                          f'{C.count(texts_used, "text")}' if texts_used > 1 else E(site.lib.nodes['t:' + path['days'][0]['v']['text']]['label']),
                          f'<span class="plan-progress" data-plan-progress="{E(path["id"])}" data-days="{n}" hidden></span>'])


def home_band(site):
    """The home page's band of paths, right after Read today: each path as a compact row with its day count, and the
    way to every plan. Empty while no path is shown."""
    from .plans import SECTION, NAME
    if not SHOWN:
        return ''
    items = ''.join(
        f'<li class="path-item">{site.link(0, address(p), f"<span class=" + chr(34) + "path-name" + chr(34) + f">{E(p["name"])}</span>")}'
        f'<span class="path-days">{len(p["days"])} days</span>'
        f'<span class="plan-progress" data-plan-progress="{E(p["id"])}" data-days="{len(p["days"])}" hidden></span></li>'
        for p in SHOWN)
    return ('<section class="home-band surface-page home-paths" aria-labelledby="paths-title"><div class="wrap">'
            # the heading and its note on one row, as the other home bands have them; the way to every plan under the list
            '<div class="band-head"><h2 class="band-title" id="paths-title">Reading paths</h2>'
            '<p class="band-note">A verse and one small step each day, for a hard week or a fresh start. '
            '<span data-plan-js hidden>Start one and this browser keeps your place, on this device only.</span></p></div>'
            f'<ul class="path-list">{items}</ul>'
            f'<p class="card-foot">{site.link(0, SECTION, "All " + NAME.lower() + C.ARROW, cls="card-link")}</p></div></section>')


def path_page(site, pid):
    from .plans import SECTION, NAME
    lib = site.lib
    path = next(p for p in SHOWN if p['id'] == pid)
    here = address(path)
    depth = here.count('/')
    n = len(path['days'])
    # The tools work in the browser and are written hidden, so a page without scripts is a plain list of days.
    tools = (f'<div class="plan-tools" id="plan-tools" data-plan="{E(pid)}" data-days="{n}" data-kind="path" '
             f'data-name="{E(path["name"])} path" data-path="{E(here)}" hidden>'
             '<p class="plan-status" id="plan-status">This browser keeps your place in the path.</p>'
             '<p class="plan-actions"><button class="btn" type="button" id="plan-start">Start this path</button>'
             '<a class="btn" id="plan-continue" hidden>Continue</a>'
             f'<a class="btn" id="plan-other" href="{E(site.href(depth, SECTION))}" hidden>Choose another path</a></p></div>')
    cover = C.cover(site, depth, [('scriptures/', 'Scriptures'), (SECTION, NAME), (here, path['name'])], E(path['name']),
                    f'{E(path["about"])} {n} days, a verse and one step to take each day.', extra=tools)
    rows = []
    for d in path['days']:
        v, node = d['v'], d['node']
        where = urls.situation(lib, node) if node['type'] == 'situation' else urls.topic(lib, node['id'])
        lead = f'<p class="path-day-lead">{E(d["words"])}</p>' if d['words'] else ''
        rows.append(
            f'<li class="plan-day path-day" id="day-{d["n"]}" data-day="{d["n"]}">'
            f'<div class="path-day-head"><span class="plan-day-num">Day {d["n"]}</span>'
            f'<h3 class="path-day-title">{site.link(depth, where, E(node["label"]))}</h3>'
            f'<label class="plan-check" hidden><input type="checkbox" autocomplete="off" data-day="{d["n"]}"> <span>Read<span class="vh">: day {d["n"]}</span></span></label></div>'
            f'{lead}{C.quote(site, depth, v)}'
            f'<div class="answer-step"><p class="counsel-step"><span class="counsel-step-label">{C.STEP}</span> {E(node["counsel_parts"][1])}</p></div></li>')
    reset = ('<p class="plan-reset" id="plan-reset" hidden><button class="btn btn-quiet" type="button" id="plan-reset-ask">Start over</button>'
             '<span id="plan-reset-sure" hidden> Clear every day you marked in this path? '
             '<button class="btn btn-quiet" type="button" id="plan-reset-yes">Yes, start over</button> '
             '<button class="btn btn-quiet" type="button" id="plan-reset-no">No, keep my place</button></span></p>')
    listed = C.band('The days', f'<ol class="plan-days path-days" id="plan-days">{"".join(rows)}</ol>{reset}', ident='days',
                    note='Each day is one verse and one step. The heading names where the step comes from. '
                         '<span data-plan-js hidden>Mark a day once you have read it and tried the step.</span>')
    nxt = C.where_next(site, depth, [(SECTION, NAME, 'Other paths, and whole texts a day at a time'),
                                     ('life/', 'Life areas', 'Every situation, with its advice and verses'),
                                     ('', 'Ask', 'Say what weighs on you in your own words')])
    return page(site, path=here, title=[f'{path["name"]}: a {n}-day reading path', path['name']],
                description=[f'{path["name"]}: {n} days, each with one verse in the original and in plain English, and one small step to take. '
                             'Your browser keeps your place.',
                             f'{path["name"]}: {n} days, a verse and a step each day. Your browser keeps your place.'],
                body=cover + listed + nxt, styles=('cover', 'verse', 'plans'), scripts=('plans',), section='scriptures/',
                ask=False)   # "Start this path" is the page's one primary action, so the header's Ask steps aside


def pages(lib):
    """The path pages this build writes, as {folder address: builder}."""
    return {address(p): (lambda s, pid=p['id']: path_page(s, pid)) for p in SHOWN}
