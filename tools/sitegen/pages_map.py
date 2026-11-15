"""Wisdom Map: the library's graphs in one place."""
from html import escape as E

from . import charts, texts, urls, wheel
from . import components as C
from .layout import page

LADDERS = ['c:the-anger-ladder', 'c:greed-to-enmity', 'c:a-word-to-a-wound', 'c:the-three-gates-and-the-exit']


def home(site):
    lib = site.lib
    path, depth = 'wisdom-map/', 1
    counts = lib.meta['nodes']
    busiest = max(lib.topics, key=lambda t: lib.topic_lines[t['id']])
    (a, b), shared = max(lib.topic_pairs.items(), key=lambda kv: (kv[1], kv[0]))
    cover = C.cover(site, depth, [(path, 'Wisdom Map')], 'Wisdom Map',
                    f'{counts["concept"]} topics, {counts["verse"]:,} verses and the threads between them. Every picture here is drawn '
                    'from the library’s own data and has the same facts beside it as a table.')
    take = (f'{E(busiest["label"])} has the most lines ({lib.topic_lines[busiest["id"]]}). The strongest tie is between '
            f'{E(lib.nodes[a]["label"].lower())} and {E(lib.nodes[b]["label"].lower())}, which share {shared} lines.')
    topics = (f'<section class="band surface-cover map-wheel" aria-labelledby="topics-map"><div class="wrap thread-in">'
              f'<h2 class="band-title knot" id="topics-map">What the library talks about</h2>'
              f'<p class="band-note">Each dot is a topic, sized by its lines and grouped by area of life. A thread joins two topics that '
              f'share three or more lines. Point at a topic, or move through them with the arrow keys, to see what it is tied to.</p>'
              f'<p class="chart-take">{take}</p>'
              f'<div class="map-wheel-box">{wheel.box(site, depth)}</div>{charts.wheel_table(site, depth)}</div></section>')

    first, *rest = LADDERS
    ladders = C.band('How one thing leads to the next', f'<div class="ladders">{"".join(charts.ladder(site, depth, c) for c in LADDERS[:2])}</div>',
                     ident='ladders', cls='band-raised',
                     note=f'{counts["chain"]} cause-and-effect passages, read one step at a time. Two are shown here; the rest are under Cause and effect.')

    order = [t['id'] for t in texts.TEXTS]
    groups = [(area['name'], sorted(area['topics'], key=lambda k: (-lib.topic_lines[k], k))) for area in lib.areas]
    lead = charts.leaders(lib, order, [t['id'] for t in lib.topics])
    says = '; '.join(f'{E(texts.BY_ID[t]["short"])}: {E(lib.nodes[k]["label"].lower())} ({n})' for t, k, n in lead)
    heat = charts.heatmap(site, depth, order, groups, topic_path=lambda k: urls.topic(lib, k),
                          caption='Lines on each topic, by text. A deeper cell is a larger share of that text’s lines.')
    by_text = C.band('Which text teaches what', f'<p class="chart-take">The topic each text says most about. {says}.</p>{heat}', ident='by-text',
                     note='Only lines fit for guidance are counted. Shading compares within a text, so a short text is not always pale.')
    nxt = C.where_next(site, depth, [
        ('topics/', 'Topics A to Z', 'Every topic in everyday words, with its lines'),
        ('niti/', 'Niti', 'The same chart for the three Niti teachers'),
        ('', 'Ask', 'Type a question and watch the topics it touches light up')])
    return page(site, path=path, title='Wisdom Map: how the topics and texts connect | Wisdom Library',
                description=f'The Wisdom Map: {counts["concept"]} topics on one wheel with the threads between them, cause-and-effect ladders, '
                            'and which text teaches what, each with a table of the same facts.',
                body=cover + topics + ladders + by_text + nxt, styles=('cover', 'wheel', 'charts', 'map'), scripts=('map',), section='wisdom-map/')
