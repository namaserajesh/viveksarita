"""The topics wheel: every topic on one ring, grouped by area of life, with a thread between two
topics for the lines they share. Laid out here, at build time, so the picture never jumps in the
browser and reads the same with scripts off.

Angles run clockwise from twelve o'clock, in degrees. On a phone the same drawing is shown without
the topic names (the stylesheet enlarges the ring to fill their space), so each area name is drawn
twice: once for the full wheel and once, larger, for the compact one.
"""
import math
from html import escape as E

RING = 172        # radius of the ring the topics sit on
LABEL_GAP = 12    # ring to the start of a topic name
ARC = 286         # radius of the thin arc that brackets an area
HUB = 62          # radius of the hub disc that holds the readout
BOX = 318         # half the viewBox: room for the names and the area labels
MIN_SHARED = 3    # two topics get a thread when they share at least this many lines
LONGEST = 19      # characters of a topic name that fit between the ring and the area arc
COMPACT_LETTER = 13   # width of one letter of an area's name on the phone, in the drawing's units

# Shorter names for the ring only, where a long name would run into the area arc. The full name stays
# in the link's label, the hub readout and the topic page.
SHORT = {
    'Action without clinging to results': 'Action, not results', 'Forgiveness and forbearance': 'Forgiveness',
    'Discipline and punishment': 'Punishment', 'Enemies and false friends': 'False friends',
    'Patience and steadiness': 'Patience', 'Quarrel and division': 'Quarrel', 'The company one keeps': 'Company',
    'Counsel and secrecy': 'Counsel', 'Pride and arrogance': 'Pride', 'Desire and craving': 'Desire',
    'Respect for elders': 'Elders', 'The restless mind': 'Restless mind', 'The wise person': 'The wise',
    'The good person': 'The good', 'A sense of shame': 'Shame', 'Astrology and prediction': 'Astrology',
}


def short(label):
    name = SHORT.get(label, label)
    if len(name) > LONGEST:
        raise ValueError(f'topic name {label!r} is too long for the wheel: add a short name in wheel.SHORT')
    return name


def _xy(radius, angle):
    a = math.radians(angle)
    return radius * math.sin(a), -radius * math.cos(a)


def _f(x):
    s = f'{x:.1f}'.rstrip('0').rstrip('.')
    return '0' if s in ('-0', '') else s


def layout(lib):
    """Place each topic. Returns (arcs, places, threads): each area with its arc, places keyed by
    topic id, and threads as (a, b, shared lines)."""
    # An area gets one slot per topic, and at least as many as its own name needs on the phone, where the
    # name is set largest: a long name on an area with few topics would otherwise run into its neighbor.
    # The name is measured on the smaller of the two circles it may be set on, and against the slot the
    # padded wheel really has: padding one area shrinks every slot, so the sizing repeats until it settles.
    need = {a['id']: math.degrees((len(a['name']) * COMPACT_LETTER + 12) / (ARC + 10)) * 1.05 for a in lib.areas}
    slot = 360 / (len(lib.topics) + len(lib.areas))
    for _ in range(8):
        units = {a['id']: max(len(a['topics']), math.ceil(need[a['id']] / slot)) for a in lib.areas}
        settled = 360 / (sum(units.values()) + len(lib.areas))
        if settled == slot:
            break
        slot = settled
    angle = slot / 2
    places, arcs = {}, []
    for area in lib.areas:
        topics = sorted(area['topics'], key=lambda k: (-lib.topic_lines[k], k))
        start = angle
        spare = slot * (units[area['id']] - len(topics)) / 2   # the topics sit in the middle of a padded arc
        angle += spare
        for k in topics:
            places[k] = {'angle': angle + slot / 2, 'area': area['id'], 'lines': lib.topic_lines[k]}
            angle += slot
        angle += spare
        arcs.append({'area': area, 'from': start + slot * 0.12, 'to': angle - slot * 0.12})
        angle += slot
    threads = {pair: n for pair, n in lib.topic_pairs.items() if n >= MIN_SHARED}
    # No topic is left without a thread: each keeps its strongest tie, however thin.
    for k in places:
        if not any(k in pair for pair in threads):
            ties = sorted(((n, pair) for pair, n in lib.topic_pairs.items() if k in pair), key=lambda t: (-t[0], t[1]))
            if ties:
                threads[ties[0][1]] = ties[0][0]
    return arcs, places, sorted((a, b, n) for (a, b), n in threads.items())


def _arc_path(radius, a0, a1, flip):
    """An arc from a0 to a1; a flipped arc runs the other way, so text on the lower half stays upright."""
    (x0, y0), (x1, y1) = _xy(radius, a0), _xy(radius, a1)
    large = 1 if a1 - a0 > 180 else 0
    if flip:
        return f'M{_f(x1)} {_f(y1)}A{radius} {radius} 0 {large} 0 {_f(x0)} {_f(y0)}'
    return f'M{_f(x0)} {_f(y0)}A{radius} {radius} 0 {large} 1 {_f(x1)} {_f(y1)}'


def svg(lib, topic_attrs, area_attrs):
    """The wheel as inline SVG. `topic_attrs(topic_id)` and `area_attrs(area)` give a link's href
    (and its not-built-yet mark) as an attribute string."""
    arcs, places, threads = layout(lib)
    most = max(n for _, _, n in threads)
    out = [f'<svg class="wheel" viewBox="{-BOX} {-BOX} {BOX * 2} {BOX * 2}" width="{BOX * 2}" height="{BOX * 2}" '
           'role="group" aria-label="The topics of the library on a wheel, grouped by area of life. '
           'A thread joins two topics that share lines. Use the arrow keys to move from topic to topic.">']
    out.append('<g class="wheel-threads" aria-hidden="true">')
    for a, b, n in threads:
        (x0, y0), (x1, y1) = _xy(RING, places[a]['angle']), _xy(RING, places[b]['angle'])
        # The control point pulls each thread toward the hub; nearer neighbors bend less.
        spread = abs(places[a]['angle'] - places[b]['angle'])
        spread = min(spread, 360 - spread) / 180
        cx, cy = (x0 + x1) / 2 * (1 - spread) * 0.55, (y0 + y1) / 2 * (1 - spread) * 0.55
        width = 0.6 + 1.8 * ((n - 1) / max(1, most - 1)) ** 0.6
        out.append(f'<path d="M{_f(x0)} {_f(y0)}Q{_f(cx)} {_f(cy)} {_f(x1)} {_f(y1)}" stroke-width="{width:.2f}" '
                   f'data-a="{a[2:]}" data-b="{b[2:]}"/>')
    out.append('</g><g class="wheel-areas">')
    for i, arc in enumerate(arcs):
        mid = (arc['from'] + arc['to']) / 2
        flip = 90 < mid < 270
        name = E(arc['area']['name'])
        out.append(f'<path class="wheel-arc" d="{_arc_path(ARC, arc["from"], arc["to"], False)}"/>')
        # The baseline sits outside the arc; on the lower half the letters stand toward the hub, so it sits further out.
        # A name longer than its own arc (a long name on an area with few topics) would be cut off, so the
        # baseline reaches as far past the arc's ends as the name needs, centered on the arc.
        for kind, upright, flipped, letter in (('full', 8, 19, 9.5), ('compact', 10, 30, COMPACT_LETTER)):
            radius = ARC + (flipped if flip else upright)
            half = max((arc['to'] - arc['from']) / 2, math.degrees((len(arc['area']['name']) * letter + 12) / 2 / radius))
            out.append(f'<path id="wheel-{kind}-{i}" d="{_arc_path(radius, mid - half, mid + half, flip)}" fill="none"/>')
        # Not a tab stop: the same areas are listed as links right under the question.
        out.append(f'<a class="wheel-area" data-area="{arc["area"]["id"]}"{area_attrs(arc["area"])} tabindex="-1" aria-label="{name}">'
                   f'<text class="wheel-area-full" aria-hidden="true"><textPath href="#wheel-full-{i}" startOffset="50%" text-anchor="middle">{name}</textPath></text>'
                   f'<text class="wheel-area-compact" aria-hidden="true"><textPath href="#wheel-compact-{i}" startOffset="50%" text-anchor="middle">{name}</textPath></text></a>')
    out.append(f'</g><circle class="wheel-hub" r="{HUB}"/><g class="wheel-topics">')
    for area in lib.areas:
        for k in sorted(area['topics'], key=lambda k: places[k]['angle']):
            p, node = places[k], lib.nodes[k]
            x, y = _xy(RING, p['angle'])
            r = 2.2 + 4.4 * math.sqrt(p['lines'] / max(lib.topic_lines.values()))
            right = p['angle'] < 180
            turn = p['angle'] - 90 if right else p['angle'] + 90
            lx = (RING + LABEL_GAP) if right else -(RING + LABEL_GAP)
            out.append(
                f'<a class="wheel-topic"{topic_attrs(k)} data-topic="{k[2:]}" data-area="{p["area"]}" '
                f'data-sa="{E(node["sa"])}" data-name="{E(node["label"])}" data-lines="{p["lines"]}" '
                f'aria-label="{E(node["label"])} ({E(node["sa"])}), {p["lines"]} lines">'
                f'<circle cx="{_f(x)}" cy="{_f(y)}" r="{r:.1f}"/>'
                f'<text aria-hidden="true" transform="rotate({_f(turn)})" x="{_f(lx)}" y="0" dy="0.34em" text-anchor="{"start" if right else "end"}">'
                f'{E(short(node["label"]))}</text></a>')
    out.append('</g></svg>')
    return ''.join(out)


def box(site, depth):
    """The wheel with its hub readout, ready to place on a page."""
    from . import urls
    lib = site.lib
    counts = lib.meta['nodes']
    drawing = svg(lib, lambda k: site.attrs(depth, urls.topic(lib, k)), lambda a: site.attrs(depth, urls.area(a)))
    return (f'<div class="wheel-box">{drawing}<p class="wheel-readout" aria-hidden="true"><span class="wheel-readout-sa" lang="sa"></span>'
            f'<span class="wheel-readout-name">{counts["concept"]} topics</span>'
            f'<span class="wheel-readout-count">{counts["verse"]:,} verses</span></p></div>')
