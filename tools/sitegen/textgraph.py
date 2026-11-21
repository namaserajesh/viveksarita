"""A text's own graph, on the text's home page: the topics wheel's picture and interaction, drawn for one text.

The points stand on one ring in four groups, clockwise from twelve o'clock: the text's chapters (or passages) in
reading order, the topics its lines teach, the situations its lines answer, and the other texts it meets. The
text itself is the hub. Threads inside the ring are the ties between them, each in the look the whole library's
graph gives its group (ties.py): a topic tag in yellow, a tie from the map in the light line, the same line found
in the Sanskrit dotted. Pointing at a point, or moving to it with the arrow keys, lights its threads and names it in
the hub, by the wheel's own script (web/js/wheel.js).

Everything is laid out here, at build time, from the library this build shows: a text the registry holds back is
not in `lib`, so it can never stand on another text's ring. Every list is sorted with a tie break, so the drawing
is the same bytes on every build. A text with fewer than MIN_POINTS points besides its chapters (a pilot whose
meanings wait for a reader, a two-verse selection) gets no band: a ring of chapters alone is not a graph. A text the
ring cannot hold (more than MOST_CHAPTERS parts, or names that will not fit) gets no band either, so a large text added
later never stops the build.

Each point is keyed on the page by its graph id (`k:...`, `s:...`, `t:...`), a chapter by its place (`c1`).

Sizes are in the drawing's units, as in wheel.py: a name is set 12 units high.
"""
import collections
import math
from html import escape as E

from . import chapters, texts, urls
from . import components as C
from .wheel import _arc_path, _f, _off, _xy, short as topic_short

RING = 150        # radius of the ring the points sit on
LABEL_GAP = 10    # ring to the start of a point's name
ARC = 322         # radius of the thin arc that brackets a group: past the longest name
HUB = 74          # radius of the hub, the text itself, which holds the readout
BOX = 350         # half the viewBox
NAME_HIGH = 13.5  # room one name needs across, at its inner end
LONGEST = 24      # characters of a name that fit between the ring and the group arc
NAME_RADII = {'full': (7, 18, 15), 'compact': (6, 21, 21)}   # a group name's baseline past its arc, and its size
NAME_ROOM = 10    # units kept between two group names

TOPICS, SITUATIONS, OTHERS = 10, 8, 6     # how many of each the ring holds, the strongest first
MOST_CHAPTERS = 30                        # a text with more parts than this needs another drawing
TOPIC_TIES, SITUATION_TIES, OTHER_TIES = 3, 2, 3
MIN_POINTS = 3
LISTED = 5        # how many topics and situations the list beside the picture shows open; the rest are in a fold


def fit(name):
    """A name as the ring shows it: whole when it fits, else cut at a word and marked with an ellipsis. The full name
    stays in the link's label and in the hub."""
    if len(name) <= LONGEST:
        return name
    head = name.partition(', ')[0]
    if len(head) <= LONGEST:
        return head
    cut = name[:LONGEST - 1]
    cut = cut[:cut.rfind(' ')] if ' ' in cut else cut
    return cut.rstrip(',;: ') + '…'


def _guidance(lib, text_id):
    """This text's lines fit for guidance."""
    return [v for v in lib.verses if v['text'] == text_id and v.get('guide_ok')]


def points(lib, text_id, shown=None):
    """The text's graph: groups of points, and threads as (a, b, weight, group), or None when the text has too few
    points or more parts than the ring holds. Points are dicts with a key (`key`, unique on the page), a ring name,
    a full name, a Sanskrit name, a fact (and a shorter one for the hub), a page and a kind. `shown` narrows the texts
    that may stand on the ring (check_site.py tests the release flag with it); by default, the texts this build shows."""
    files = chapters.files(lib, text_id)
    if len(files) > MOST_CHAPTERS:
        return None
    mine = _guidance(lib, text_id)
    chap_of = {v['id']: v['file'] for v in lib.verses if v['text'] == text_id}
    ckey = {f: f'c{i + 1}' for i, f in enumerate(files)}

    # Topics: by the guidance lines of this text that teach each, then by id.
    per_topic = collections.Counter()
    per_topic_chap = collections.Counter()
    for v in mine:
        for k in lib.out(v['id'], 'teaches'):
            per_topic[k] += 1
            per_topic_chap[(k, v['file'])] += 1
    topics = sorted(per_topic, key=lambda k: (-per_topic[k], k))[:TOPICS]

    # Situations: by the lines of this text the map gives them (a best line counts twice), then by id.
    per_sit = collections.Counter()
    sit_chap = collections.Counter()
    for vid, sits in lib.curated.items():
        if lib.nodes[vid]['text'] != text_id:
            continue
        for s in sits:
            w = 2 if vid in lib.out(s, 'best') else 1
            per_sit[s] += w
            sit_chap[(s, chap_of[vid])] += w
    sits = sorted(per_sit, key=lambda s: (-per_sit[s], s))[:SITUATIONS]
    sit_lines = {s: sum(1 for vid, ss in lib.curated.items() if s in ss and lib.nodes[vid]['text'] == text_id) for s in sits}

    # Other texts: the same line in the Sanskrit first, then the situations both answer, then the topics both teach.
    parallel = collections.Counter()
    parallel_chap = collections.Counter()
    for e in lib.edges:
        if e['type'] not in ('same_line', 'near_line'):
            continue
        a, b = lib.nodes[e['s']], lib.nodes[e['t']]
        for here, there in ((a, b), (b, a)):
            if here['text'] == text_id and there['text'] != text_id:
                parallel[there['text']] += 1
                parallel_chap[(there['text'], here['file'])] += 1
    theirs = collections.Counter()
    for e in lib.edges:
        if e['type'] == 'teaches' and lib.nodes[e['s']].get('guide_ok'):
            theirs[(e['t'], lib.nodes[e['s']]['text'])] += 1
    answers = collections.Counter()
    for vid, ss in lib.curated.items():
        for s in ss:
            answers[(s, lib.nodes[vid]['text'])] += 1
    others = []
    for t in texts.TEXTS:
        tx = t['id']
        if tx == text_id or (shown is not None and tx not in shown):
            continue
        shared_k = [k for k in topics if theirs[(k, tx)]]
        shared_s = [s for s in sits if answers[(s, tx)]]
        overlap = sum(min(per_topic[k], theirs[(k, tx)]) for k in shared_k)
        if not (parallel[tx] or shared_s or shared_k):
            continue
        others.append((tx, shared_k, shared_s, overlap))
    order = [t['id'] for t in texts.TEXTS]
    others.sort(key=lambda o: (-parallel[o[0]], -len(o[2]), -o[3], order.index(o[0])))
    others = others[:OTHERS]

    if len(topics) + len(sits) + len(others) < MIN_POINTS:
        return None

    marked = collections.Counter(chap_of[vid] for vid in lib.curated if vid in chap_of)
    groups = []
    chap_points = []
    for f in files:
        ti = chapters.title(lib, f)
        n = len(lib.by_file[f])
        fact = C.count(n, 'verse') + (f', {marked[f]} in the map' if marked[f] else '')
        chap_points.append({'key': ckey[f], 'kind': 'chapter', 'ring': fit(ti['short']), 'name': ti['short'], 'sa': ti['sa'],
                            'lang': texts.lang(text_id), 'fact': fact, 'path': chapters.path(lib, f), 'size': n})
    unit = texts.BY_ID[text_id]['unit']
    groups.append(('chapters', unit[0].upper() + unit[1:] if len(files) > 1 else unit[0].upper() + unit[1:-1], chap_points))
    if topics:
        groups.append(('topics', 'Topics', [
            {'key': k, 'kind': 'topic', 'ring': topic_short(lib.nodes[k]['label']), 'name': lib.nodes[k]['label'],
             'sa': lib.nodes[k]['sa'], 'lang': 'sa', 'fact': f'taught by {per_topic[k]} of its lines', 'path': urls.topic(lib, k),
             'size': per_topic[k]} for k in topics]))
    if sits:
        groups.append(('situations', 'Situations', [
            {'key': s, 'kind': 'situation', 'ring': fit(lib.nodes[s]['label']), 'name': lib.nodes[s]['label'],
             'sa': '', 'lang': 'sa', 'fact': f'answered by {sit_lines[s]} of its lines', 'path': urls.situation(lib, lib.nodes[s]),
             'size': per_sit[s]} for s in sits]))
    if others:
        pts = []
        for tx, shared_k, shared_s, _ in others:
            bits = ([C.count(parallel[tx], 'line')] if parallel[tx] else []) \
                + ([C.count(len(shared_s), 'situation')] if shared_s else []) \
                + ([C.count(len(shared_k), 'topic')] if shared_k else [])
            label = lib.nodes['t:' + tx]['label']
            # The list and the link's label say it in full; the hub, which is narrow, says it short.
            pts.append({'key': 't:' + tx, 'kind': 'text', 'ring': fit(label), 'name': label, 'sa': texts.BY_ID[tx]['sa'] or '',
                        'lang': texts.lang(tx), 'fact': texts.joined(b.replace(' ', ' shared ', 1) for b in bits),
                        'short': 'shares ' + ', '.join(bits), 'path': urls.TEXT_HOME[tx] + '/', 'pig': texts.BY_ID[tx]['pig'],
                        'size': 0})
        groups.append(('texts', 'Other texts', pts))

    # Threads.
    threads = {}

    def tie(a, b, w, group):
        threads[(a, b)] = (max(w, threads[(a, b)][0]) if (a, b) in threads else w, group)

    for k in topics:
        best = sorted(files, key=lambda f: (-per_topic_chap[(k, f)], files.index(f)))
        for f in [f for f in best if per_topic_chap[(k, f)]][:TOPIC_TIES]:
            tie(ckey[f], k, per_topic_chap[(k, f)], 'tagged')
    # No chapter is left without a thread when one of its lines teaches a topic on the ring.
    tied = {a for a, _ in threads}
    for f in files:
        if ckey[f] in tied:
            continue
        ks = sorted((k for k in topics if per_topic_chap[(k, f)]), key=lambda k: (-per_topic_chap[(k, f)], k))
        if ks:
            tie(ckey[f], ks[0], per_topic_chap[(ks[0], f)], 'tagged')
    for s in sits:
        best = sorted(files, key=lambda f: (-sit_chap[(s, f)], files.index(f)))
        for f in [f for f in best if sit_chap[(s, f)]][:SITUATION_TIES]:
            tie(ckey[f], s, sit_chap[(s, f)], 'map')
    for tx, shared_k, shared_s, _ in others:
        key, ties_left = 't:' + tx, OTHER_TIES
        for f in sorted(files, key=lambda f: (-parallel_chap[(tx, f)], files.index(f))):
            if parallel_chap[(tx, f)] and ties_left > 1:
                tie(ckey[f], key, parallel_chap[(tx, f)], 'derived')
                ties_left -= 1
        for s in sorted(shared_s, key=lambda s: (-answers[(s, tx)], s))[:1]:
            if ties_left:
                tie(s, key, answers[(s, tx)], 'map')
                ties_left -= 1
        for k in sorted(shared_k, key=lambda k: (-min(per_topic[k], theirs[(k, tx)]), k)):
            if not ties_left:
                break
            tie(k, key, min(per_topic[k], theirs[(k, tx)]), 'tagged')
            ties_left -= 1
    return {'groups': groups, 'threads': sorted((a, b, w, g) for (a, b), (w, g) in threads.items()),
            'topics': len(topics), 'situations': len(sits), 'others': len(others)}


def _name_half(name, kind, mid):
    upright, flipped, size = NAME_RADII[kind]
    radius = ARC + (flipped if 90 < mid % 360 < 270 else upright)
    return math.degrees((len(name) * 0.46 * size + 0.93 * size) / 2 / radius), radius


def layout(groups):
    """Each point's angle and each group's arc, or None when the ring cannot hold them. One slot per point and one empty
    slot after each group; a group whose name is wider than its points gets more slots, padded on both sides, until
    every name fits."""
    units = [len(pts) for _, _, pts in groups]
    for _ in range(200):
        slot = 360 / (sum(units) + len(groups))
        grow = None
        for i, (_, name, _) in enumerate(groups):
            need = max(2 * _name_half(name, kind, 0)[0] + math.degrees(NAME_ROOM / ARC) for kind in NAME_RADII)
            if slot * units[i] < need:
                grow = i
                break
        if grow is None:
            break
        units[grow] += 1
    else:
        return None   # the group names do not fit on the ring
    if (RING + LABEL_GAP) * math.radians(slot) < NAME_HIGH:
        return None   # the slots would crowd the names
    angle, places, arcs = slot / 2, {}, []
    for i, (gid, name, pts) in enumerate(groups):
        begin = angle
        angle += slot * (units[i] - len(pts)) / 2
        for p in pts:
            places[p['key']] = angle + slot / 2
            angle += slot
        angle += slot * (units[i] - len(pts)) / 2
        arcs.append({'id': gid, 'name': name, 'from': begin + slot * 0.12, 'to': angle - slot * 0.12})
        angle += slot
    return places, arcs


def _shape(p, x, y, angle, biggest):
    """A point's mark, in the whole library's shapes: a topic a yellow dot, a situation a light dot, a text a ring with a
    dot; a chapter, which that graph has no mark for, a short bar along the ray as long as its share of the verses."""
    hit = f'<circle class="tg-hit" cx="{_f(x)}" cy="{_f(y)}" r="11"/>'
    if p['kind'] == 'chapter':
        half = 3 + 6 * math.sqrt(p['size'] / biggest)
        (x0, y0), (x1, y1) = _xy(RING - half, angle), _xy(RING + half, angle)
        return hit + f'<path class="tg-mark" d="M{_f(x0)} {_f(y0)}L{_f(x1)} {_f(y1)}"/>'
    if p['kind'] == 'topic':
        return hit + f'<circle class="tg-mark" cx="{_f(x)}" cy="{_f(y)}" r="{2.6 + 4.2 * math.sqrt(p["size"] / biggest):.1f}"/>'
    if p['kind'] == 'situation':
        return hit + f'<circle class="tg-mark" cx="{_f(x)}" cy="{_f(y)}" r="3.6"/>'
    return hit + f'<circle class="tg-mark" cx="{_f(x)}" cy="{_f(y)}" r="7"/><circle class="tg-core" cx="{_f(x)}" cy="{_f(y)}" r="2.4"/>'


def summary(lib, text_id, g):
    """What the ring holds, in the order the list beside it gives: "the 10 topics its lines teach most, the 8 situations
    its lines answer, the 6 other texts it meets and its 18 chapters". The svg's label and the list say the same."""
    by = {gid: pts for gid, _, pts in g['groups']}
    out = []
    if by.get('topics'):
        n = len(by['topics'])
        out.append(f'the {n} topics its lines teach most' if n > 1 else 'the topic its lines teach')
    if by.get('situations'):
        n = len(by['situations'])
        out.append(f'the {n} situations its lines answer' if n > 1 else 'the situation its lines answer')
    if by.get('texts'):
        n = len(by['texts'])
        out.append(f'the {n} other texts it meets' if n > 1 else 'the other text it meets')
    n, unit = len(by['chapters']), texts.BY_ID[text_id]['unit']
    out.append(f'its {n} {unit}' if n > 1 else f'its {unit[:-1]}')
    return texts.joined(out)


def svg(site, depth, text_id, g, places, arcs):
    name = site.lib.nodes['t:' + text_id]['label']
    most = max(w for _, _, w, _ in g['threads']) if g['threads'] else 1
    out = [f'<svg class="wheel tg" viewBox="{-BOX} {-BOX} {BOX * 2} {BOX * 2}" width="{BOX * 2}" height="{BOX * 2}" role="group" '
           f'aria-label="How {E(name)} connects: {E(summary(site.lib, text_id, g))}. '
           'Use the arrow keys to move from point to point, and Page Up or Page Down to move from group to group.">'
           '<g class="wheel-threads" aria-hidden="true">']
    for a, b, w, group in g['threads']:
        (x0, y0), (x1, y1) = _xy(RING, places[a]), _xy(RING, places[b])
        spread = _off(places[a], places[b]) / 180
        cx, cy = (x0 + x1) / 2 * (1 - spread) * 0.55, (y0 + y1) / 2 * (1 - spread) * 0.55
        width = 0.8 + 1.8 * ((w - 1) / max(1, most - 1)) ** 0.6
        out.append(f'<path class="tg-tie-{group}" d="M{_f(x0)} {_f(y0)}Q{_f(cx)} {_f(cy)} {_f(x1)} {_f(y1)}" stroke-width="{width:.2f}" '
                   f'data-a="{a}" data-b="{b}"/>')
    out.append('</g><g class="wheel-areas" aria-hidden="true">')
    for i, arc in enumerate(arcs):
        mid = (arc['from'] + arc['to']) / 2
        flip = 90 < mid % 360 < 270
        out.append(f'<path class="wheel-arc" d="{_arc_path(ARC, arc["from"], arc["to"], False)}"/>')
        for kind in NAME_RADII:
            half, radius = _name_half(arc['name'], kind, mid)
            half = max(half, (arc['to'] - arc['from']) / 2)
            out.append(f'<path id="tg-{kind}-{i}" d="{_arc_path(radius, mid - half, mid + half, flip)}" fill="none"/>')
        # The group's name is a label of the picture, not a link: data-area lets the script light it with its points.
        out.append(f'<g class="wheel-area" data-area="{arc["id"]}">'
                   f'<text class="wheel-area-full"><textPath href="#tg-full-{i}" startOffset="50%" text-anchor="middle">{E(arc["name"])}</textPath></text>'
                   f'<text class="wheel-area-compact"><textPath href="#tg-compact-{i}" startOffset="50%" text-anchor="middle">{E(arc["name"])}</textPath></text></g>')
    pig = texts.BY_ID[text_id]['pig']
    out.append(f'</g><circle class="wheel-hub tg-hub" data-pig="{pig}" r="{HUB}"/><g class="wheel-topics">')
    for gid, _, pts in g['groups']:
        biggest = max(p['size'] for p in pts) or 1
        for p in pts:
            angle = places[p['key']]
            x, y = _xy(RING, angle)
            right = angle < 180
            turn = angle - 90 if right else angle + 90
            lx = (RING + LABEL_GAP) if right else -(RING + LABEL_GAP)
            sa = f' ({E(p["sa"])})' if p['sa'] else ''
            # Every point is a link; with the script on, wheel.js makes the ring one stop in the tab order.
            out.append(
                f'<a class="wheel-topic tg-{p["kind"]}"{site.attrs(depth, p["path"])} '
                f'data-topic="{p["key"]}" data-area="{gid}" data-sa="{E(p["sa"])}"' + (f' data-lang="{p["lang"]}"' if p['lang'] != 'sa' else '') + f' data-name="{E(p["name"])}" '
                f'data-count="{E(p.get("short", p["fact"]))}"' + (f' data-pig="{p["pig"]}"' if p.get('pig') else '')
                + f' aria-label="{E(p["name"])}{sa}: {E(p["fact"])}">{_shape(p, x, y, angle, biggest)}'
                f'<text aria-hidden="true" transform="rotate({_f(turn)})" x="{_f(lx)}" y="0" dy="0.34em" text-anchor="{"start" if right else "end"}">'
                f'{E(p["ring"])}</text></a>')
    out.append('</g></svg>')
    return ''.join(out)


def band(site, depth, text_id):
    """The band on a text's home page: the picture on its night disc with the hub readout, and beside it the main
    connections as a list of links (what a screen reader, a phone and a page without scripts read), with the key
    and the way to the whole library's graph. '' when the text has too few points for a graph."""
    lib = site.lib
    g = points(lib, text_id)
    placed = layout(g['groups']) if g else None
    if placed is None:
        return ''
    t = texts.BY_ID[text_id]
    name = lib.nodes['t:' + text_id]['label']
    by = {gid: pts for gid, _, pts in g['groups']}
    s = texts.stats(lib)[text_id]
    picture = (f'<div class="tg-disc wheel-disc surface-cover"><div class="wheel-box">{svg(site, depth, text_id, g, *placed)}'
               f'<p class="wheel-readout" aria-hidden="true"><span class="wheel-readout-sa" lang="sa"></span>'
               f'<span class="wheel-readout-name">{E(t["short"])}</span>'
               f'<span class="wheel-readout-count">{s["verses"]:,} verses</span></p></div></div>')

    def item(p):
        return f'<li>{site.link(depth, p["path"], E(p["name"]))} <span class="tg-fact">{E(p["fact"])}</span></li>'

    def group(ident, title, pts, shown, words):
        """Every point of a group: the first `shown` open, the rest in a fold, so the list carries the whole ring."""
        head = ''.join(item(p) for p in pts[:shown])
        rest = pts[shown:]
        word = words[0] if len(rest) > 1 else words[1]
        fold = (f'<details class="tg-fold"><summary>{"All " + str(len(rest)) if not shown else str(len(rest)) + " more"} {word}</summary>'
                f'<ul class="tg-list">{"".join(item(p) for p in rest)}</ul></details>') if rest else ''
        return (f'<section class="tg-group" aria-labelledby="{ident}"><h3 class="tg-group-title" id="{ident}">{title}</h3>'
                + (f'<ul class="tg-list">{head}</ul>' if head else '') + fold + '</section>')

    unit, many = t['unit'], len(by['chapters']) > 1
    words = ''
    for gid, ident, (title, one), shown, plural in (
            ('topics', 'tg-topics', ('Topics it teaches most', 'The topic it teaches'), LISTED, ('topics', 'topic')),
            ('situations', 'tg-sits', ('Situations it answers', 'The situation it answers'), LISTED, ('situations', 'situation')),
            ('texts', 'tg-texts', ('Other texts it meets', 'The other text it meets'), OTHERS, ('other texts', 'other text'))):
        if by.get(gid):
            words += group(ident, title if len(by[gid]) > 1 else one, by[gid], shown, plural)
    words += group('tg-parts', f'Its {E(unit if many else unit[:-1])}', by['chapters'], 0 if many else 1, (E(unit), E(unit[:-1])))
    parts = (f'each of its {E(unit)} as a short bar as long as its share of the verses' if many else f'its {E(unit[:-1])} as a short bar')
    key = ('<p class="tg-key">Around the ring: ' + parts + ', '
           'a topic as a yellow dot, a situation as a light dot, another text as a ring. A yellow thread is a topic tag, a light one comes from '
           'the map, a dotted one is the same line found in the Sanskrit.</p>')
    more = (f'<p class="tg-more">{site.link(depth, "wisdom-map/library/#id=" + "t:" + text_id.replace(" ", "%20"), "See it in the whole library" + C.ARROW, cls="tg-go")}</p>')
    body = (f'<div class="tg-row">{picture}<div class="tg-words">{words}{key}{more}</div></div>')
    # What stands on the ring, in the order it is drawn: "Its chapters stand around the ring, with the topics its lines
    # teach most, the situations they answer and the other texts it meets."
    unit = t['unit'] if many else t['unit'][:-1]
    one = {k: len(by.get(k, ())) == 1 for k in ('topics', 'situations', 'texts')}
    rest = [w for k, w in (('topics', 'the topic its lines teach' if one['topics'] else 'the topics its lines teach most'),
                           ('situations', 'the situation they answer' if one['situations'] else 'the situations they answer'),
                           ('texts', 'the other text it meets' if one['texts'] else 'the other texts it meets')) if by.get(k)]
    note = (f'Its {E(unit)} {"stand around" if many else "stands on"} the ring, with {texts.joined(rest)}, the strongest first.'
            '<span class="tg-how"> Point at one, or move to it with the arrow keys, to light its threads.</span>')
    return C.band('How this text connects', body, ident='connects', note=note)
