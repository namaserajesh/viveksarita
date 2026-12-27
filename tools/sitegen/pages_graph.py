"""The whole library as one graph: the page that turns it in the browser, the data that page fetches, the
verses' words it fetches on demand, and the still picture of it on the Wisdom Map.

Every point's place comes from docs/layout.json (tools/build_layout.py); nothing is laid out here or in
the browser. The ties, their words and their costs come from ties.py.
"""
import json
import math
import os
from html import escape as E

from . import caution, chapters, texts, ties, urls
from . import components as C
from .layout import page
from .model import BuildError
from .pages_life import ask_path, tradition_slug
from .pages_reader import step_path

KIND_CODE = {'text': 't', 'verse': 'v', 'concept': 'k', 'situation': 's', 'feeling': 'f', 'theme': 'h', 'saying': 'y', 'chain': 'c', 'arc': 'a'}
ORDER = ['text', 'concept', 'theme', 'situation', 'feeling', 'saying', 'chain', 'arc']   # verses come last, in reading order
# The routes offered as presets: (from, to). Each was chosen by running the route finder over every
# starting point and topic (tools/build_site.py stops if one finds no route), for routes of three to five
# steps that pass through a situation and a verse a reader can open.
PRESETS = [('f:3', 'k:samatva'), ('f:19', 'k:kshama'), ('f:4', 'k:anitya'), ('f:9', 'k:santosha'), ('f:18', 'k:udyama'), ('f:22', 'k:mitra')]


def layout(lib):
    """docs/layout.json, checked against the library: the builder stops when it is missing or stale."""
    import build_layout   # tools/ is on the path; the digest is computed by the tool that wrote the file
    path = os.path.join(lib.root, 'docs', 'layout.json')
    if not os.path.exists(path):
        raise BuildError('docs/layout.json is missing: run python3 -I -B tools/build_layout.py')
    if not hasattr(lib, '_layout') and not texts.shows_release():
        # docs/layout.json pictures the public build. A build that shows another set of texts (a preview build
        # with an unreleased text, or check_site's hold test) lays its own picture out here, in memory, by the
        # same tool and rules (under a second).
        lib._layout = json.loads(build_layout.build())
    if not hasattr(lib, '_layout'):
        data = json.load(open(path, encoding='utf-8'))
        graph, areas = build_layout.load()
        if data['meta'].get('digest') != build_layout.digest(graph, areas):
            raise BuildError('docs/layout.json is stale (the graph, the verses\' order or the areas changed since it was written): '
                             'run python3 -I -B tools/build_layout.py')
        if set(data['pos']) != set(lib.nodes):
            raise BuildError('docs/layout.json does not place every point of the graph: run python3 -I -B tools/build_layout.py')
        lib._layout = data
    return lib._layout


def reading(lib):
    """The library's verses in reading order: the texts in their order, each text's chapter files in theirs
    (chapter 2 before chapter 12, which the file names alone would not give), then the lines of each."""
    out = []
    for t in texts.TEXTS:
        rank = {f: i for i, f in enumerate(chapters.files(lib, t['id']))}
        out += sorted((v for v in lib.verses if v['text'] == t['id']), key=lambda v: (rank[v['file']], v['line']))
    if len(out) != len(lib.verses):
        raise BuildError('a verse belongs to a text that texts.TEXTS does not list')
    return out


def shown(lib, nid):
    """Whether a point reaches the public graph data. A saying reaches it only when its row is Verified:
    a Not verified saying, in any tradition, is never shown on the site (issue #114), so its words, meaning
    and place stay out of library.json, as they already stay out of the sayings pages, search and Ask."""
    n = lib.nodes[nid]
    return n['type'] != 'saying' or bool(n.get('verified'))


def node_order(lib):
    rest = sorted((n for n in lib.nodes.values() if n['type'] != 'verse' and shown(lib, n['id'])),
                  key=lambda n: (ORDER.index(n['type']), n['id']))
    return [n['id'] for n in rest] + [v['id'] for v in reading(lib)]


def point_counts(lib):
    """How many points of each kind the public graph holds, so the page counts what it draws."""
    counts = {}
    for nid in node_order(lib):
        kind = lib.nodes[nid]['type']
        counts[kind] = counts.get(kind, 0) + 1
    return counts


def point_name(lib, nid):
    """A point's name as the page tells it: a verse by its reference, a theme by its site name."""
    n = lib.nodes[nid]
    if n['type'] == 'verse':
        return C.reference(lib, n)
    if n['type'] == 'theme':
        return lib.theme_name[nid]
    if n['type'] in ('chain', 'arc'):
        return n['label'].partition(' (')[0]
    if n['type'] == 'text':
        return n['label']
    return n['label']


def point_path(lib, nid):
    """The site page a point opens, or '' when the site has none. Only a Verified saying reaches here."""
    n = lib.nodes[nid]
    kind = n['type']
    if kind == 'verse':
        return urls.verse(n)
    if kind == 'concept':
        return urls.topic(lib, nid)
    if kind == 'situation':
        return urls.situation(lib, n)
    if kind == 'theme':
        return urls.theme(lib, nid)
    if kind == 'feeling':
        return ask_path(n)
    if kind == 'saying':
        return f'life/sayings/{tradition_slug(n)}/' if n.get('verified') else ''
    if kind in ('chain', 'arc'):
        return step_path(lib, nid)
    if kind == 'text':
        return urls.TEXT_HOME[nid[2:]] + '/'
    raise BuildError(f'no page for {nid}')


def point_area(lib, nid):
    """The area of life a point belongs to, or '' (a text, a saying, a ladder)."""
    n = lib.nodes[nid]
    if n['type'] == 'concept':
        return lib.topic_area[nid]
    if n['type'] == 'theme':
        return lib.theme_area[nid]
    if n['type'] == 'situation':
        return lib.theme_area[n['theme']]
    if n['type'] == 'feeling':
        for sid in lib.out(nid, 'opens'):
            return lib.theme_area[lib.nodes[sid]['theme']]
    if n['type'] == 'verse':
        for k in lib.verse_topics(nid):
            return lib.topic_area[k]
    return ''


def edges_of(lib):
    return [(s, t, typ) for s, t, typ in ties.all_edges(lib) if shown(lib, s) and shown(lib, t)]


def check_presets(lib):
    """Each preset finds a route of three to five steps over the default ties: the map, the tags, the derived."""
    adj = ties.adjacency(edges_of(lib))
    out = []
    for a, b in PRESETS:
        if a not in lib.nodes or b not in lib.nodes:
            raise BuildError(f'pages_graph.PRESETS names a point that is not in the graph: {a} or {b}')
        hops = ties.route(adj, a, b, ('map', 'tagged', 'derived'))
        if not hops or not 2 <= len(hops) <= 5:
            raise BuildError(f'pages_graph.PRESETS: {a} to {b} finds {"no route" if not hops else str(len(hops)) + " steps"}; choose another pair')
        out.append(hops)
    return out


def data(site):
    """`library.json`: every public point (kind, name, place) and every tie between public points (by type,
    as pairs of point numbers), with the tie table, the areas and texts, and the presets. A saying is a
    public point only when Verified (see `shown`). A verse's words are fetched apart (`words`)."""
    lib = site.lib
    ties.check(lib)
    pos = layout(lib)['pos']
    order = node_order(lib)
    index = {nid: i for i, nid in enumerate(order)}
    area_ids = [a['id'] for a in lib.areas]
    text_ids = [t['id'] for t in texts.TEXTS]
    chap_files = [f for t in text_ids for f in chapters.files(lib, t)]
    chap_index = {f: i for i, f in enumerate(chap_files)}
    sentences, caution_of = [], {}
    first_verse = len(order) - len(lib.verses)
    guide = []
    for i, v in enumerate(reading(lib)):
        mark = caution.mark(v)
        if mark:
            if mark[1] not in sentences:
                sentences.append(mark[1])
            caution_of[str(first_verse + i)] = [sentences.index(mark[1]), int(mark[0] == 'hard')]
        guide.append('1' if v['guide_ok'] else '0')
    edges = {}
    for s, t, typ in edges_of(lib):
        edges.setdefault(typ, []).extend((index[s], index[t]))
    names, paths, extra = [], [], {}
    for nid in order:
        n = lib.nodes[nid]
        if n['type'] == 'verse':
            names.append(n['ref'])   # the page puts the text's name in front from `vt`
            paths.append('')
            continue
        names.append(point_name(lib, nid))
        paths.append(point_path(lib, nid))
        if n['type'] == 'concept':
            extra[str(index[nid])] = {'sa': n['sa'], 'g': n['gloss'], 'n': lib.topic_lines[nid]}
        elif n['type'] == 'saying':
            extra[str(index[nid])] = {'m': n.get('meaning', ''), 't': n.get('tradition', '')}
    # A verse's id is its text and reference ('v:Gita 2.47'; a Vedic line by its reference alone), so only the
    # other points list theirs; the page rebuilds the rest. The builder stops if that rule ever fails.
    for v in reading(lib):
        if v['id'] != 'v:' + (v['ref'] if v['text'] in texts.HEADED else v['text'] + ' ' + v['ref']):
            raise BuildError(f'{v["id"]}: a verse id is no longer its text and reference; pages_graph.data and graph.js must change together')
    out = {
        'ids': order[:first_verse],
        'k': ''.join(KIND_CODE[lib.nodes[nid]['type']] for nid in order),
        'l': names,
        'u': paths,
        'p': [c for nid in order for c in pos[nid]],
        'ar': [area_ids.index(point_area(lib, nid)) if point_area(lib, nid) else -1 for nid in order],
        'vt': [text_ids.index(v['text']) for v in reading(lib)],          # each verse's text, by its place in `texts`
        'vc': [chap_index[v['file']] for v in reading(lib)],              # each verse's chapter, by its place in `chap`
        'g': ''.join(guide),                                            # 1: fit for guidance, so it may be a center or an answer
        'caution': caution_of, 'cs': sentences,
        'chap': [[chapters.title(lib, f)['name'], chapters.path(lib, f)] for f in chap_files],
        # Short names a reader may type before a number in "Show another point" (one word each, from the registry's
        # search names), and the texts cited by their own chapter count: graph.js keeps no list of texts.
        'alias': {a: t['id'].lower() for t in texts.TEXTS for a in texts.ALIASES[t['id']] if ' ' not in a},
        'own': {tid: c for tid, c in texts.OWN_CHAPTERS.items() if tid in texts.shown()},
        'texts': [{'id': t['id'], 'name': lib.nodes['t:' + t['id']]['label'], 'cite': C.cite_name(lib, t['id']), 'short': t['short'], 'pig': t['pig'],
                   'lang': texts.lang(t['id']), **({'headed': 1} if t['id'] in texts.HEADED else {})} for t in texts.TEXTS],
        'areas': [a['name'] for a in lib.areas],
        'areap': [urls.area(a) for a in lib.areas],
        'x': extra,
        'e': edges,
        'presets': [[a, b] for a, b in PRESETS],
        'first': index['v:Gita 2.47'],
        'extent': layout(lib)['meta']['extent'],
        'built': sorted(site.paths),
        **ties.table(),
    }
    return json.dumps(out, ensure_ascii=False, separators=(',', ':'), sort_keys=True)


def words(site):
    """`words/<n>.json`, one per text in the library's order: each verse's Sanskrit as stored and our meaning,
    by its point number. Fetched only when a verse is opened in a panel or set at the center of the cards."""
    lib = site.lib
    order = node_order(lib)
    first_verse = len(order) - len(lib.verses)
    files = {}
    for n, t in enumerate(texts.TEXTS):
        rows = [[first_verse + i, v['sa'], v['en']] for i, v in enumerate(reading(lib)) if v['text'] == t['id']]
        files[f'assets/data/words/{n}.json'] = json.dumps(rows, ensure_ascii=False, separators=(',', ':'))
    return files


# ------------------------------------------------------------------ the page

def _kind_rows(lib):
    counts = point_counts(lib)
    rows = []
    for t, name, _ in ties.KINDS:
        if t in ('chain', 'arc'):
            continue
        rows.append(f'<label class="lib-check"><input type="checkbox" data-kind="{KIND_CODE[t]}" checked>'
                    f'<span class="lib-swatch lib-swatch-{KIND_CODE[t]}" aria-hidden="true"></span>'
                    f'<span class="lib-check-name">{E(name)}</span><span class="lib-count">{counts[t]:,}</span></label>')
    ladders = counts['chain'] + counts['arc']
    rows.append(f'<label class="lib-check"><input type="checkbox" data-kind="ca" checked><span class="lib-swatch lib-swatch-c" aria-hidden="true"></span>'
                f'<span class="lib-check-name">Ladders and dialogues</span><span class="lib-count">{ladders}</span></label>')
    return ''.join(rows)


def _group_rows(lib):
    counts = {}
    for _, _, typ in edges_of(lib):
        g = ties.BY_TYPE[typ][3]
        counts[g] = counts.get(g, 0) + 1
    rows = []
    for g, name, what in ties.GROUPS:
        on = '' if g == 'structure' else ' checked'
        rows.append(f'<label class="lib-check"><input type="checkbox" data-group="{g}"{on}>'
                    f'<span class="lib-line lib-line-{g}" aria-hidden="true"></span>'
                    f'<span class="lib-check-name">{E(name)}<span class="lib-check-what">{E(what)}</span></span>'
                    f'<span class="lib-count">{counts.get(g, 0):,}</span></label>')
    return ''.join(rows)


def library(site):
    lib = site.lib
    path, depth = 'wisdom-map/library/', 2
    counts = point_counts(lib)
    total = sum(counts.values())
    hops = check_presets(lib)
    cover = C.cover(site, depth, [('wisdom-map/', 'How ideas connect'), (path, 'The whole library')], 'The whole library',
                    f'All {total:,} points of the library on one picture: the {counts["text"]} texts on a ring, their {counts["verse"]:,} verses '
                    'opening out from each, and the topics, situations and starting points in the middle. Turn it, choose a point to see its ties, '
                    'or find the way from one point to another.', cls='cover-tool')
    presets = ''.join(f'<li><button class="pill lib-preset" type="button" data-from="{E(a)}" data-to="{E(b)}">'
                      f'<span>{E(point_name(lib, a))} <span aria-hidden="true">→</span><span class="vh">to</span> {E(point_name(lib, b))}</span></button></li>'
                      for (a, b), _ in zip(PRESETS, hops))
    areas = ''.join(f'<li><span class="lib-area-dot" data-area="{i}" aria-hidden="true"></span>{E(a["name"])}</li>' for i, a in enumerate(lib.areas))
    noscript = (f'<noscript><div class="lib-noscript"><p class="prose">This picture is drawn by the browser, and JavaScript is off. '
                f'The same library is laid out in tables on the {site.link(depth, "wisdom-map/", "Wisdom Map")}: which text teaches what, '
                f'the topics wheel with its table, and the lines two texts share. Every topic and its lines are in {site.link(depth, "topics/", "Topics A to Z")}, '
                f'and every starting point in {site.link(depth, "life/", "Life areas")}.</p></div></noscript>')
    # What stands above the picture: the search, then what is drawn (the filters) and the path finder as menus
    # that open under their buttons (Rajesh Namase, 2026-11-20: full screen, filters at the top).
    find = (
        '<section class="lib-card lib-find" aria-labelledby="lib-find-title"><h3 class="lib-card-title" id="lib-find-title">Find a point</h3>'
        '<form class="lib-form" id="lib-find" novalidate><label for="lib-q">A verse, topic, situation or starting point</label>'
        '<span class="lib-field"><input id="lib-q" type="text" list="lib-names" autocomplete="off" spellcheck="false" placeholder="Gita 2.47, Effort, Afraid of failing" enterkeyhint="go">'
        '<button class="btn btn-quiet" type="submit">Show</button></span><p class="lib-say" id="lib-find-say"></p></form></section>')
    # The chosen point's card: over the picture's right side on a wide screen, under the picture on a narrow one.
    focus = (
        '<section class="lib-card lib-focus" id="lib-focus" aria-labelledby="lib-focus-title" hidden>'
        '<p class="lib-kind" id="lib-focus-kind"></p><h3 class="lib-card-title" id="lib-focus-title" tabindex="-1"></h3>'
        '<div id="lib-focus-words"></div><div id="lib-focus-ties"></div>'
        f'<p class="lib-focus-actions"><a class="btn btn-quiet" id="lib-focus-cards"{site.attrs(depth, "wisdom-map/connections/")}>Open its ties as cards</a>'
        f'<a class="btn-text lib-open" id="lib-focus-page"{site.attrs(depth, "wisdom-map/library/")}>Open its page</a>'
        '<button class="btn-text" type="button" id="lib-focus-clear">Clear</button></p></section>')
    path_menu = (
        '<details class="lib-menu" id="lib-menu-path"><summary>Find a path</summary>'
        '<section class="lib-card lib-pop" aria-labelledby="lib-path-title"><h3 class="lib-card-title" id="lib-path-title">Find a path</h3>'
        '<p class="lib-card-note">The shortest way between two points over the ties that are switched on. Ties from the map count cheapest, '
        'topic tags next, ties found in the Sanskrit dearer, the text’s order dearest.</p>'
        '<form class="lib-form" id="lib-path" novalidate>'
        '<label for="lib-from">From</label><input id="lib-from" type="text" list="lib-names" autocomplete="off" spellcheck="false" placeholder="Afraid of failing">'
        '<label for="lib-to">To</label><input id="lib-to" type="text" list="lib-names" autocomplete="off" spellcheck="false" placeholder="Equanimity">'
        '<button class="btn" type="submit">Find the path</button></form>'
        f'<p class="lib-card-note lib-presets-title" id="lib-presets-title">Or try one of these</p><ul class="lib-presets" aria-labelledby="lib-presets-title">{presets}</ul>'
        '<div class="lib-route" id="lib-route"></div></section></details>')
    drawn_menu = (
        '<details class="lib-menu" id="lib-menu-drawn"><summary>What is drawn</summary>'
        '<section class="lib-card lib-pop" aria-labelledby="lib-legend-title"><h3 class="lib-card-title" id="lib-legend-title">What is drawn</h3>'
        f'<fieldset class="lib-set"><legend>Points</legend>{_kind_rows(lib)}</fieldset>'
        f'<fieldset class="lib-set"><legend>Ties</legend>{_group_rows(lib)}</fieldset>'
        '<fieldset class="seg lib-color" id="lib-color"><legend>Color by</legend><div class="seg-in">'
        '<label><input type="radio" name="lib-color" value="kind" checked><span>Kind</span></label>'
        '<label><input type="radio" name="lib-color" value="text"><span>Text</span></label>'
        '<label><input type="radio" name="lib-color" value="area"><span>Area of life</span></label></div></fieldset>'
        '<div class="lib-key" id="lib-key-kind"><p>Each kind has its own shape: a text is a large ring, a topic a yellow dot, a situation a light dot, '
        'a starting point a small ring, a theme a square, a saying a small gray dot, a ladder or a dialogue a diamond, a verse a speck.</p></div>'
        '<div class="lib-key" id="lib-key-text" hidden><ul class="lib-key-list">'
        + ''.join(f'<li>{texts.tag(t["id"], E(lib.nodes["t:" + t["id"]]["label"]))}</li>' for t in texts.TEXTS)
        + '</ul><p>Verses take their text’s color; the other points stay as they are.</p></div>'
        f'<div class="lib-key" id="lib-key-area" hidden><ul class="lib-key-list lib-areas">{areas}</ul>'
        '<p>A verse takes the area of the first topic it teaches; a text, a saying and a ladder have no area and stay gray.</p></div>'
        '</section></details>')
    bar = f'<div class="lib-bar">{find}{drawn_menu}{path_menu}</div>'
    stage = (
        f'{noscript}<div class="lib-app" id="lib-app">'
        f'<div class="lib-stage">{bar}'
        '<div class="lib-disc surface-cover" id="lib-disc">'
        '<canvas class="lib-canvas" id="lib-canvas" aria-hidden="true"></canvas>'
        '<p class="lib-status" id="lib-status" role="status">Loading the library.</p>'
        '<div class="lib-tools">'
        '<button class="icon-btn" type="button" id="lib-pause" aria-pressed="false">'
        + C.ui('<path d="M9 6v12M15 6v12"/>', 'ui-ic lib-ic-pause') + C.ui('<path d="M8 5.5v13l10-6.5z"/>', 'ui-ic lib-ic-play')
        + '<span class="vh" id="lib-pause-name">Stop turning</span></button>'
        '<button class="icon-btn" type="button" id="lib-zoom-in" aria-label="Zoom in">' + C.ui('<path d="M12 6v12M6 12h12"/>') + '</button>'
        '<button class="icon-btn" type="button" id="lib-zoom-out" aria-label="Zoom out">' + C.ui('<path d="M6 12h12"/>') + '</button>'
        '<button class="icon-btn" type="button" id="lib-reset" aria-label="Show the whole library">' + C.ui('<path d="M4 12a8 8 0 1 0 2.4-5.7M4 4v4h4"/>') + '</button>'
        '<button class="icon-btn" type="button" id="lib-full" aria-pressed="false" aria-label="Fill the screen" hidden>' + C.ui('<path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/>') + '</button>'
        '</div>'
        '<p class="lib-hint" id="lib-hint" aria-hidden="true">Drag to turn. Pinch, or hold Ctrl and scroll, to zoom. Click a point to see its ties.</p>'
        '</div>'
        f'{focus}</div><datalist id="lib-names"></datalist></div>')
    body = (cover + '<section class="band surface-page lib" aria-labelledby="lib-title"><div class="wrap thread-in">'
            '<h2 class="band-title knot vh" id="lib-title">The graph</h2>' + stage + '</div></section>')
    nxt = C.where_next(site, depth, [
        ('wisdom-map/connections/', 'Connection map', 'One point in the middle, its ties around it as cards'),
        ('wisdom-map/', 'How ideas connect', 'All graphs, with their tables'),
        ('topics/', 'Topics A to Z', 'Every topic, with its lines')])
    return page(site, path=path, title=('The whole library as one graph | Vivek Sarita', 'The whole library as one graph'),
                description=f'All {counts["verse"]:,} verses, {counts["concept"]} topics and {counts["situation"]} situations on one graph you can turn: '
                            'choose a point to see its ties, or find the path between two.',
                body=body + nxt, styles=('cover', 'verse', 'charts', 'library'), scripts=('library',), section='wisdom-map/')


# ------------------------------------------------------------------ the still picture on the hub

def _project(p, yaw, pitch, dist):
    x, y, z = p
    cy, sy, cp, sp = math.cos(yaw), math.sin(yaw), math.cos(pitch), math.sin(pitch)
    x1, z1 = x * cy - z * sy, x * sy + z * cy
    y2, z2 = y * cp - z1 * sp, y * sp + z1 * cp
    s = dist / (dist + z2)
    return x1 * s, -y2 * s, z2


def still(site, depth):
    """The whole library as a still picture, drawn here from the saved places: the texts on their ring, the
    topics in the middle, and for each topic a line to the two texts whose verses teach it most. No verses:
    the picture is a door to the page that turns. Hidden from a screen reader, which has the link's words."""
    lib = site.lib
    pos = layout(lib)['pos']
    yaw, pitch, dist = -0.35, 1.0, 5200.0
    pts = {nid: _project(pos[nid], yaw, pitch, dist) for nid in pos}
    # The two texts that teach each topic most (lines fit for guidance), from the topic tags.
    share = {}
    for e in lib.edges:
        if e['type'] == 'teaches' and lib.nodes[e['s']]['guide_ok']:
            key = (e['t'], lib.nodes[e['s']]['text'])
            share[key] = share.get(key, 0) + 1
    lines = []
    for t in lib.topics:
        best = sorted(((n, tx) for (k, tx), n in share.items() if k == t['id']), key=lambda x: (-x[0], x[1]))[:2]
        for _, tx in best:
            a, b = pts[t['id']], pts['t:' + tx]
            lines.append(f'<path d="M{a[0]:.0f} {a[1]:.0f}L{b[0]:.0f} {b[1]:.0f}"/>')
    xs = [p[0] for p in pts.values()]
    ys = [p[1] for p in pts.values()]
    pad = 60
    box = (min(xs) - pad, min(ys) - pad, max(xs) - min(xs) + 2 * pad, max(ys) - min(ys) + 2 * pad)
    # The petals as faint fields: each text's verses as one soft ellipse, so the shape reads without a verse drawn.
    fields = []
    for t in texts.TEXTS:
        vs = [pts[v['id']] for v in reading(lib) if v['text'] == t['id']]
        cx, cy = sum(p[0] for p in vs) / len(vs), sum(p[1] for p in vs) / len(vs)
        rx = max(12, max(abs(p[0] - cx) for p in vs))
        ry = max(8, max(abs(p[1] - cy) for p in vs))
        fields.append(f'<ellipse cx="{cx:.0f}" cy="{cy:.0f}" rx="{rx:.0f}" ry="{ry:.0f}" data-pig="{t["pig"]}"/>')
    topics = ''.join(f'<circle cx="{pts[t["id"]][0]:.0f}" cy="{pts[t["id"]][1]:.0f}" r="12"/>' for t in lib.topics)
    rings = []
    for t in texts.TEXTS:
        x, y, _ = pts['t:' + t['id']]
        rings.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="20"/>')
    # A text's name stands above its ring; where it would run into a name already placed, it stands below the ring
    # instead (the names are 50 units tall, map.css; a letter is taken as 0.56 of that wide, a little over the face's
    # average, so the test errs toward moving a name).
    names, placed = [], []
    for t in texts.TEXTS:
        x, y, _ = pts['t:' + t['id']]
        w = len(t['short']) * 50 * 0.56
        for ty in (y - 40, y + 78):
            rect = (x - w / 2 - 8, ty - 42, x + w / 2 + 8, ty + 10)
            if not any(rect[0] < b[2] and b[0] < rect[2] and rect[1] < b[3] and b[1] < rect[3] for b in placed):
                break
        placed.append(rect)
        names.append(f'<text x="{x:.0f}" y="{ty:.0f}" text-anchor="middle">{E(t["short"])}</text>')
    return (f'<svg class="still" viewBox="{box[0]:.0f} {box[1]:.0f} {box[2]:.0f} {box[3]:.0f}" aria-hidden="true" focusable="false">'
            f'<g class="still-fields">{"".join(fields)}</g><g class="still-ties">{"".join(lines)}</g><g class="still-topics">{topics}</g>'
            f'<g class="still-texts">{"".join(rings)}</g><g class="still-names">{"".join(names)}</g></svg>')
