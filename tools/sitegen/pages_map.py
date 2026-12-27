"""Wisdom Map: the library's graphs in one place, the connection map for any line, the
cause-and-effect ladders and the dialogues."""
from html import escape as E

from . import charts, pages_graph, paintings, texts, urls, wheel
from . import components as C
from .layout import page
from .pages_reader import step_path

FEATURED = 'v:Gita 2.47'   # the line the connection map opens on when none is named


def chains(lib):
    return lib.of_type('chain')


def arcs(lib):
    return lib.of_type('arc')


def own_page(node):
    return node['type'] == 'arc' or len(node['steps']) > 1


def home(site):
    lib = site.lib
    path, depth = 'wisdom-map/', 1
    counts = lib.meta['nodes']
    busiest = max(lib.topics, key=lambda t: lib.topic_lines[t['id']])
    (a, b), shared = max(lib.topic_pairs.items(), key=lambda kv: (kv[1], kv[0]))
    cover = C.cover(site, depth, [(path, 'How ideas connect')], 'How ideas connect',
                    f'{counts["concept"]} topics, {counts["verse"]:,} verses and the threads between them. Every picture here is drawn '
                    'from the library’s own data and has the same facts beside it as a table.')
    take = (f'{E(busiest["label"])} has the most lines ({lib.topic_lines[busiest["id"]]}). The strongest tie is between '
            f'{E(lib.nodes[a]["label"].lower())} and {E(lib.nodes[b]["label"].lower())}, which share {shared} lines.')
    topics = (f'<section class="band surface-page map-wheel" aria-labelledby="topics-map"><div class="wrap thread-in">'
              f'<h2 class="band-title knot" id="topics-map">What the library talks about</h2>'
              f'<p class="band-note">Each dot is a topic, sized by its lines and grouped by area of life. A thread joins two topics that '
              f'share three or more lines; a topic with no such tie keeps its strongest one. Point at a topic, or move through them with the arrow keys (Page Up and Page Down go area to area), to see what it is tied to.</p>'
              f'<p class="chart-take">{take}</p>'
              f'<div class="map-wheel-box wheel-disc surface-cover">{wheel.box(site, depth)}</div>{charts.wheel_table(site, depth)}</div></section>')

    whole = C.band('The whole library on one picture', (
        f'<div class="map-whole"><a class="map-still" {site.attrs(depth, "wisdom-map/library/").strip()}>'
        f'<span class="map-still-disc">{pages_graph.still(site, depth)}</span>'
        f'<span class="map-still-go">Turn it, find a point, find a path{C.ARROW}</span></a>'
        f'<div class="map-whole-words"><p class="prose">The {counts["text"]} texts stand on a ring with their {counts["verse"]:,} verses opening out from each; '
        f'the {counts["concept"]} topics, {counts["situation"]} situations and {counts["feeling"]} starting points sit in the middle, tied to the lines that answer them. '
        f'The picture here shows the texts and the topics, with a line from each topic to the two texts that teach it most.</p>'
        f'<p class="prose">{site.link(depth, "wisdom-map/library/", "Open the whole library")}: turn it, choose any point to see its ties, '
        f'or find the path from a feeling to a topic, told step by step. {site.link(depth, "wisdom-map/connections/", "The connection map")} puts one point '
        'in the middle and its ties around it as cards.</p></div></div>'), ident='whole')
    featured = lib.nodes[FEATURED]
    one = C.band('What one line is tied to', (
        f'<p class="prose">Every verse in the map has its own picture: its topics, the situations it answers, the same line in another text and '
        f'the ladder it is a step of. Open it from any verse in the reader, or start with '
        f'{site.link(depth, "wisdom-map/connections/#id=" + urls.anchor_id(featured), E(C.reference(lib, featured)))}.</p>'), ident='one')

    shown = [c['id'] for c in chains(lib) if own_page(c)][:2]
    ladders = C.band('How one thing leads to the next', f'<div class="ladders">{"".join(charts.ladder(site, depth, c, link=True) for c in shown)}</div>'
                     f'<p class="chart-foot">{site.link(depth, "wisdom-map/cause-and-effect/", f"All {len(chains(lib))} cause-and-effect passages")} · '
                     f'{site.link(depth, "wisdom-map/dialogues/", f"The {len(arcs(lib))} dialogues, step by step")}</p>',
                     ident='ladders', cls='band-raised', note='Short passages read one step at a time.')

    order = [t['id'] for t in texts.TEXTS]
    groups = [(area['name'], sorted(area['topics'], key=lambda k: (-lib.topic_lines[k], k))) for area in lib.areas]
    big = charts.counted(lib, texts.compared())
    lead = charts.leaders(lib, big, [t['id'] for t in lib.topics])
    heat = charts.heatmap(site, depth, big, groups, topic_path=lambda k: urls.topic(lib, k),
                          caption='Lines on each topic, by text. A deeper cell is a larger share of that text’s lines.')
    by_text = C.band('Which text teaches what', f'<p class="chart-take">The topic each text says most about:</p>{charts.leaders_list(lib, lead)}{heat}', ident='by-text',
                     note='Only lines fit for guidance are counted. Shading compares within a text, so a short text is not always pale. '
                          'The short selections are left out: a few passages are too few to compare'
                          + ('; so is a text with no line fit for guidance yet.' if len(big) < len(texts.compared()) else '.'))

    areas = C.band('Where to read for each area of life', charts.area_bars(site, depth, [x['id'] for x in lib.areas]), ident='areas', cls='band-raised',
                   note='The lines the map gives as answers, by area and by the text they come from.')

    pairs = charts.parallels(lib)
    cross = [p for p in pairs if p[0]['text'] != p[1]['text']]
    same = C.band('The same line in two places', (
        f'<p class="chart-take">{len(pairs)} pairs of verses give the same line: {len(cross)} cross from one text to another, '
        f'{len(pairs) - len(cross)} repeat inside one text.</p>{charts.shared_grid(lib, order, pairs)}'
        # The pairs themselves are a long list on a page of pictures: they open on request.
        f'<details class="map-pairs"><summary>Read the {len(cross)} pairs that cross between texts</summary>{charts.pair_list(site, depth, cross)}</details>'), ident='same',
        note='Found by comparing the Sanskrit of every verse with every other. A pair is either the same line or nearly the same; each says which.')
    nxt = C.where_next(site, depth, [
        ('topics/', 'Topics A to Z', 'Every topic in everyday words, with its lines'),
        ('niti/', 'Niti', 'Topic by teacher for the three Niti texts'),
        ('', 'Ask', 'Type a question and watch the topics it touches light up')])
    return page(site, path=path, title='How ideas connect: the topics and texts on one map | Vivek Sarita',
                description=f'{counts["concept"]} topics on one wheel with the threads between them, cause-and-effect ladders, '
                            'which text teaches what, and the lines two texts share.',
                body=cover + whole + ladders + one + topics + by_text + areas + same + nxt,
                styles=('cover', 'verse', 'wheel', 'shelf', 'life', 'charts', 'map'), scripts=('map',), section='wisdom-map/')


def cause_and_effect(site):
    lib = site.lib
    path, depth = 'wisdom-map/cause-and-effect/', 2
    found = chains(lib)
    cover = C.cover(site, depth, [('wisdom-map/', 'How ideas connect'), (path, 'Cause and effect')], 'Cause and effect',
                    f'{len(found)} passages in which the texts say how one thing leads to the next, read one step at a time on the thread.')
    body = C.band('The passages', f'<div class="ladders">{"".join(charts.ladder(site, depth, c["id"], link=True) for c in found)}</div>', ident='passages')
    nxt = C.where_next(site, depth, [
        ('wisdom-map/dialogues/', 'Dialogues', 'Four conversations, step by step'),
        ('life/mind/', 'Mind', 'Where the anger ladder belongs'),
        ('wisdom-map/', 'How ideas connect', 'All graphs')])
    return page(site, path=path, title='Cause and effect: how one thing leads to the next | Vivek Sarita',
                description=f'{len(found)} cause-and-effect passages from the Gita, the Uddhava Gita and Vidura, including the anger ladder, read one step at a time.',
                body=cover + body + nxt, styles=('cover', 'charts'), section='wisdom-map/')


def dialogues(site):
    lib = site.lib
    path, depth = 'wisdom-map/dialogues/', 2
    found = arcs(lib)
    most = max(len(a['steps']) for a in found)
    rows = ''.join(C.tile(site, depth, step_path(lib, a['id']), E(a['label'].partition(' (')[0]),
                          f'From “{E(a["steps"][0]["gloss"])}” to “{E(a["steps"][-1]["gloss"])}”.', strip=C.ticks(len(a['steps']), most),
                          counts=[E(a['label'].partition(' (')[2].rstrip(')')), f'<b>{len(a["steps"])}</b> steps'])
                   for a in found)
    cover = C.cover(site, depth, [('wisdom-map/', 'How ideas connect'), (path, 'Dialogues')], 'Dialogues',
                    f'{len(found)} conversations from the texts, each followed step by step: who is troubled, what is said, where it ends.')
    body = C.band('The dialogues', f'<ul class="tiles">{rows}</ul>', ident='dialogues')
    nxt = C.where_next(site, depth, [
        ('wisdom-map/cause-and-effect/', 'Cause and effect', 'How one thing leads to the next'),
        ('life/leadership/', 'Leadership', 'The area most of these speak to'),
        ('wisdom-map/', 'How ideas connect', 'All graphs')])
    return page(site, path=path, title='Dialogues, step by step | Vivek Sarita',
                description=f'{len(found)} dialogues from the Mahabharata and the Uddhava Gita, each followed step by step in Sanskrit and plain English.',
                body=cover + body + nxt, styles=('cover', 'life'), section='wisdom-map/')


def passage(site, node_id):
    """One ladder or one dialogue on its own page."""
    lib = site.lib
    node = lib.nodes[node_id]
    kind = 'dialogues' if node['type'] == 'arc' else 'cause-and-effect'
    kind_name = 'Dialogues' if node['type'] == 'arc' else 'Cause and effect'
    name, _, span = node['label'].partition(' (')
    path, depth = f'wisdom-map/{node_id[2:]}/', 2
    cover = C.cover(site, depth, [('wisdom-map/', 'How ideas connect'), (f'wisdom-map/{kind}/', kind_name), (path, name)], E(name),
                    f'{E(span.rstrip(")"))}. {len(node["steps"])} steps.')
    body = (f'<section class="band surface-page" aria-labelledby="steps-title"><div class="wrap thread-in"><h2 class="vh" id="steps-title">The steps</h2>'
            f'{paintings.figure(depth, "map-" + node_id[2:], "paint-lead")}<div class="ladders ladders-one">{charts.ladder(site, depth, node_id, heading="h3")}</div></div></section>')
    group = [n['id'] for n in (arcs(lib) if node['type'] == 'arc' else chains(lib)) if own_page(n)]
    after = group[(group.index(node_id) + 1) % len(group)]
    nxt = C.where_next(site, depth, [
        (step_path(lib, after), lib.nodes[after]['label'].partition(' (')[0], 'The next one'),
        (f'wisdom-map/{kind}/', kind_name, 'All of them'),
        (urls.chapter(lib.nodes[node['steps'][0]['v']]), 'Read it in its chapter', 'The first step, among its neighbors')])
    return page(site, path=path, title=f'{name}, step by step | Vivek Sarita',
                description=f'{name} ({span.rstrip(")")}): {len(node["steps"])} steps in Sanskrit and plain English, each linked to its verse.',
                body=cover + body + nxt, styles=('cover', 'charts'), section='wisdom-map/')


def connections(site):
    """The connection map: one point in the middle as a card, its ties around it as cards, read from the
    center outward (connections.js draws it from library.json, the same data as the whole-library graph)."""
    lib = site.lib
    path, depth = 'wisdom-map/connections/', 2
    v = lib.nodes[FEATURED]
    cover = C.cover(site, depth, [('wisdom-map/', 'How ideas connect'), (path, 'Connection map')], 'Connection map',
                    'One point in the middle and everything it is tied to, as cards: on the left what leads to it, on the right what follows '
                    'from it. A verse, a topic, a situation, a starting point or a theme can stand in the middle; any card can take its place.')
    body = ('<section class="band surface-page conn-band" aria-labelledby="conn-title"><div class="wrap thread-in">'
            f'<h2 class="band-title knot" id="conn-title" tabindex="-1">{E(C.reference(lib, v))}</h2>'
            '<p class="band-note" id="conn-note" role="status">Loading this point’s ties.</p>'
            '<form class="conn-pick" id="conn-pick" novalidate><label for="conn-ref">Show another point</label>'
            '<span class="conn-pick-line"><input id="conn-ref" type="text" list="conn-names" autocomplete="off" spellcheck="false" placeholder="Gita 2.47, Effort" enterkeyhint="go">'
            '<button class="btn btn-quiet" type="submit">Show</button></span></form><datalist id="conn-names"></datalist>'
            '<p class="conn-key" aria-hidden="true"><span class="conn-key-solid"></span>Solid: a tie from the map, a topic tag or the text’s own order '
            '<span class="conn-key-dotted"></span>Dotted: worked out, the same line found in the Sanskrit or a tie that runs through the point’s lines</p>'
            '<div class="conn-board" id="conn-board"><svg class="conn-wires" id="conn-wires" aria-hidden="true" focusable="false"></svg></div>'
            '<noscript><p class="prose">The connection map is drawn by the browser, and JavaScript is off. The same ties are listed under each verse in its chapter, '
            f'and every topic’s lines on its page in {site.link(depth, "topics/", "Topics A to Z")}.</p></noscript>'
            f'<p class="chart-foot">See the whole library at once on {site.link(depth, "wisdom-map/library/", "one graph you can turn")}, '
            f'or {site.link(depth, "search/", "search for a line")}.</p>'
            '</div></section>')
    nxt = C.where_next(site, depth, [
        ('wisdom-map/library/', 'The whole library', 'Every point on one graph, and the path between two'),
        ('life/lines/', 'Lines to live by', 'The lines the map uses as answers'),
        ('topics/', 'Topics A to Z', 'Every topic, with its lines')])
    return page(site, path=path, title='Connection map: one point and its ties | Vivek Sarita',
                description='Put a verse, topic or situation in the middle and see its ties as cards: what leads to it on the left, what follows from it on the right.',
                body=cover + body + nxt, styles=('cover', 'verse', 'charts', 'map'), scripts=('connections',), section='wisdom-map/')
