"""The topics wheel: every topic on one ring, grouped by area of life, with a thread between two
topics for the lines they share. Laid out here, at build time, so the picture never jumps in the
browser and reads the same with scripts off.

Angles run clockwise from twelve o'clock, in degrees. On a phone the same drawing is shown without
the topic names (the stylesheet enlarges the ring to fill their space), so each area name is drawn
twice: once for the full wheel and once, larger, for the compact one.

The areas are laid out in two halves, one over the top from nine o'clock to three and one under the
bottom, so a gap between two areas always sits at nine and at three o'clock. On the home page the wheel
is the dial: the thread runs across the page at the height of its hub and enters through the gap at
nine o'clock, and the ties to the topics a question touches run from the hub inside the ring of dots.
So the thread and the ties never cross a name, by construction; `layout` stops the build if a name
ever reaches into either gap.

Sizes are in the drawing's units. A topic name is set 12 units high; the home page shows the dial at a
scale of 1 or more at a 1024 to 1440 wide window, so a name is never under 12 CSS pixels there.
"""
import math
from html import escape as E

RING = 141        # radius of the ring the topics sit on
LABEL_GAP = 10    # ring to the start of a topic name
ARC = 236         # radius of the thin arc that brackets an area: past the longest topic name
HUB = 54          # radius of the hub disc that holds the readout
BOX = 262         # half the viewBox, and the dial's rim: room for the names and the area labels
MIN_SHARED = 3    # two topics get a thread when they share at least this many lines
LONGEST = 15      # characters of a topic name that fit between the ring and the area arc
NAME_HIGH = 13.5  # room one topic name needs across, at its inner end (a 12 unit name and its spacing)
CLEAR = 6         # room kept between the thread at nine and three o'clock and the nearest name or dot
KNOT = 5          # radius of the knots where the thread meets the dial's rim

# Shorter names for the ring only, where a long name would run into the area arc. The full name stays
# in the link's label, the hub readout and the topic page.
SHORT = {
    'Action without clinging to results': 'Selfless action', 'Forgiveness and forbearance': 'Forgiveness',
    'Discipline and punishment': 'Punishment', 'Enemies and false friends': 'False friends',
    'Patience and steadiness': 'Patience', 'Quarrel and division': 'Quarrel', 'The company one keeps': 'Company',
    'Counsel and secrecy': 'Counsel', 'Pride and arrogance': 'Pride', 'Desire and craving': 'Desire',
    'Respect for elders': 'Elders', 'The restless mind': 'Restless mind', 'The wise person': 'The wise',
    'The good person': 'The good', 'A sense of shame': 'Shame', 'Astrology and prediction': 'Astrology',
    'The free one while living': 'Living free',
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


# An area's name sits outside its arc on a baseline of its own: (upright radius, flipped radius, font size) for the
# full wheel and for the compact one on a phone. On the lower half the letters stand toward the hub, so the
# flipped baseline sits further out. The width of a name is estimated from its letters, on the generous side of
# what the reading face's italic measures (Chrome, 2026-11-20: 6.8 to 9.2 units a letter at 15 units).
NAME_RADII = {'full': (7, 18, 15), 'compact': (6, 21, 21)}
NAME_ROOM = 10    # units kept between two area names, and between a name and the thread's gap


def name_half(name, kind, mid):
    """Half the angle an area's name takes on its baseline, in degrees, centered on its arc's middle."""
    upright, flipped, size = NAME_RADII[kind]
    radius = ARC + (flipped if 90 < mid % 360 < 270 else upright)
    return math.degrees((len(name) * 0.46 * size + 0.93 * size) / 2 / radius), radius


def _split(units, n):
    """Where the ring of areas is cut into a half over the top and a half under the bottom. Each half holds a
    run of areas in the library's order, so the order goes once round the ring as before. The cut that needs
    the fewest slots in its fuller half wins; between equals, the one that keeps the first area (Mind) on top,
    then the earliest. Returns the areas on top and the areas below, each in clockwise order."""
    best = None
    for i in range(n):
        for k in range(1, n):
            top = [(i + j) % n for j in range(k)]
            bottom = [(i + j) % n for j in range(k, n)]
            demand = max(sum(units[a] for a in top) + len(top), sum(units[a] for a in bottom) + len(bottom))
            key = (demand, 0 if 0 in top else 1, i, k)
            if best is None or key < best:
                best = key
    i, k = best[2], best[3]
    return [(i + j) % n for j in range(k)], [(i + j) % n for j in range(k, n)]


def _place(lib, units, top, bottom):
    """Lay the areas out on their halves: returns the slot, each area's (start, end) and each topic's place."""
    slot = 180 / max(sum(units[a] for a in top) + len(top), sum(units[a] for a in bottom) + len(bottom))
    spans, places = {}, {}
    for half, start in ((top, 270.0), (bottom, 90.0)):
        # A half with slots to spare gives them to its two ends, so the gaps at nine and three o'clock widen.
        angle = start + (180 - slot * (sum(units[a] for a in half) + len(half))) / 2 + slot / 2
        for ai in half:
            area = lib.areas[ai]
            topics = sorted(area['topics'], key=lambda t: (-lib.topic_lines[t], t))
            begin = angle
            spare = slot * (units[ai] - len(topics)) / 2   # the topics sit in the middle of a padded arc
            angle += spare
            for t in topics:
                places[t] = {'angle': (angle + slot / 2) % 360, 'seq': len(places), 'area': area['id'], 'lines': lib.topic_lines[t]}
                angle += slot
            angle += spare
            spans[ai] = (begin, angle)
            angle += slot
    return slot, spans, places


def _crowded(lib, spans, top, bottom):
    """The first area whose name runs into a neighbor's name or into the thread's gap, or None. A name may
    reach past its own arc into a neighbor's spare room; it is the names that must keep apart."""
    for half, (lo, hi) in ((top, (270, 450)), (bottom, (90, 270))):
        for kind in NAME_RADII:
            prev_end = lo
            for n, ai in enumerate(half):
                b, e = spans[ai]
                mid = (b + e) / 2
                h, radius = name_half(lib.areas[ai]['name'], kind, mid)
                room = math.degrees(NAME_ROOM / radius)
                if mid - h - room < prev_end:
                    # the earlier one of the pair grows unless this is the first area of its half
                    return ai if n == 0 else min((ai, half[n - 1]), key=lambda x: len(lib.areas[x]['topics']))
                prev_end = mid + h
                if n == len(half) - 1 and mid + h + room > hi:
                    return ai
    return None


def layout(lib):
    """Place each topic. Returns (arcs, places, threads): each area with its arc, places keyed by
    topic id, and threads as (a, b, shared lines)."""
    n = len(lib.areas)
    # Each area starts with one slot per topic. While two areas' names would run into each other (a long name on
    # an area with few topics), or a name reaches into a gap, the area with fewer topics of the two gets one more
    # slot and the ring is laid out again.
    units = [len(a['topics']) for a in lib.areas]
    for _ in range(4 * n * 8):
        top, bottom = _split(units, n)
        slot, spans, places = _place(lib, units, top, bottom)
        grow = _crowded(lib, spans, top, bottom)
        if grow is None:
            break
        units[grow] += 1
    else:
        raise ValueError('wheel.py: the area names do not fit on the ring')
    if (RING + LABEL_GAP) * math.radians(slot) < NAME_HIGH:
        raise ValueError(f'wheel.py: {slot:.2f} degree slots crowd the topic names at radius {RING + LABEL_GAP}: '
                         'grow RING or shorten the ring')
    arcs = [{'area': lib.areas[ai], 'from': spans[ai][0] + slot * 0.12, 'to': spans[ai][1] - slot * 0.12} for ai in range(n)]
    _check_gaps(places)
    threads = {pair: c for pair, c in lib.topic_pairs.items() if c >= MIN_SHARED}
    # No topic is left without a thread: each keeps its strongest tie, however thin.
    for t in places:
        if not any(t in pair for pair in threads):
            ties = sorted(((c, pair) for pair, c in lib.topic_pairs.items() if t in pair), key=lambda x: (-x[0], x[1]))
            if ties:
                threads[ties[0][1]] = ties[0][0]
    return arcs, places, sorted((a, b, c) for (a, b), c in threads.items())


def _off(angle, gap):
    """How far an angle is from a gap's angle, in degrees, either way round."""
    d = abs(angle - gap) % 360
    return min(d, 360 - d)


def _check_gaps(places):
    """The thread crosses the ring at nine o'clock (and the right knot sits at three): no topic's name or dot may
    reach into either gap. A name runs out from its dot along a ray, so it is clear when its inner end is CLEAR
    units off the thread. Area names are kept out of the gaps as the ring is laid out."""
    for gap in (90, 270):
        for t, p in places.items():
            off = math.radians(_off(p['angle'], gap))
            if off >= math.pi / 2:
                continue
            if (RING + LABEL_GAP) * math.sin(off) < NAME_HIGH / 2 + CLEAR or RING * math.sin(off) < 6.6 + CLEAR / 2:
                raise ValueError(f'wheel.py: topic {t} sits in the thread\'s gap at {gap} degrees')


def _arc_path(radius, a0, a1, flip):
    """An arc from a0 to a1; a flipped arc runs the other way, so text on the lower half stays upright."""
    (x0, y0), (x1, y1) = _xy(radius, a0), _xy(radius, a1)
    large = 1 if a1 - a0 > 180 else 0
    if flip:
        return f'M{_f(x1)} {_f(y1)}A{radius} {radius} 0 {large} 0 {_f(x0)} {_f(y0)}'
    return f'M{_f(x0)} {_f(y0)}A{radius} {radius} 0 {large} 1 {_f(x1)} {_f(y1)}'


def svg(lib, topic_attrs, area_attrs, dial=False):
    """The wheel as inline SVG. `topic_attrs(topic_id)` and `area_attrs(area)` give a link's href
    (and its not-built-yet mark) as an attribute string. As the home page's dial it also carries its rim, the
    knots where the thread meets the rim, the thread's way in from nine o'clock to the hub, and a tie from the
    hub to each topic; the page shows the ties of the topics a question touches."""
    arcs, places, threads = layout(lib)
    most = max(c for _, _, c in threads)
    biggest = max(lib.topic_lines.values())
    dot = {t: 2.2 + 4.4 * math.sqrt(p['lines'] / biggest) for t, p in places.items()}
    out = [f'<svg class="wheel{" wheel-dial" if dial else ""}" viewBox="{-BOX} {-BOX} {BOX * 2} {BOX * 2}" width="{BOX * 2}" height="{BOX * 2}" '
           'role="group" aria-label="The topics of the library on a wheel, grouped by area of life. '
           'A thread joins two topics that share lines. Use the arrow keys to move from topic to topic, and Page Up or Page Down to move from area to area.">']
    if dial:
        out.append(f'<circle class="dial-rim" r="{BOX - 0.5}" aria-hidden="true"/>')
    out.append('<g class="wheel-threads" aria-hidden="true">')
    for a, b, c in threads:
        (x0, y0), (x1, y1) = _xy(RING, places[a]['angle']), _xy(RING, places[b]['angle'])
        # The control point pulls each thread toward the hub; nearer neighbors bend less.
        spread = _off(places[a]['angle'], places[b]['angle']) / 180
        cx, cy = (x0 + x1) / 2 * (1 - spread) * 0.55, (y0 + y1) / 2 * (1 - spread) * 0.55
        width = 0.6 + 1.8 * ((c - 1) / max(1, most - 1)) ** 0.6
        out.append(f'<path d="M{_f(x0)} {_f(y0)}Q{_f(cx)} {_f(cy)} {_f(x1)} {_f(y1)}" stroke-width="{width:.2f}" '
                   f'data-a="{a[2:]}" data-b="{b[2:]}"/>')
    out.append('</g>')
    if dial:
        # A tie runs straight out from the hub's edge to just short of its topic's dot, so it stays inside the
        # ring of dots, where no name is set.
        out.append('<g class="dial-ties" aria-hidden="true">')
        for t in sorted(places, key=lambda t: places[t]['seq']):
            (x0, y0), (x1, y1) = _xy(HUB, places[t]['angle']), _xy(RING - dot[t] - 3, places[t]['angle'])
            out.append(f'<path d="M{_f(x0)} {_f(y0)}L{_f(x1)} {_f(y1)}" data-topic="{t[2:]}"/>')
        out.append(f'</g><path class="dial-in" d="M{-BOX} 0H{-HUB}" aria-hidden="true"/>')
    out.append('<g class="wheel-areas">')
    for i, arc in enumerate(arcs):
        mid = (arc['from'] + arc['to']) / 2
        flip = 90 < mid % 360 < 270
        name = E(arc['area']['name'])
        out.append(f'<path class="wheel-arc" d="{_arc_path(ARC, arc["from"], arc["to"], False)}"/>')
        # A name longer than its own arc (a long name on an area with few topics) would be cut off, so the
        # baseline reaches as far past the arc's ends as the name needs, centered on the arc.
        for kind in NAME_RADII:
            half, radius = name_half(arc['area']['name'], kind, mid)
            half = max(half, (arc['to'] - arc['from']) / 2)
            out.append(f'<path id="wheel-{kind}-{i}" d="{_arc_path(radius, mid - half, mid + half, flip)}" fill="none"/>')
        # Not a tab stop: the same areas are listed as links right under the question.
        out.append(f'<a class="wheel-area" data-area="{arc["area"]["id"]}"{area_attrs(arc["area"])} tabindex="-1" aria-label="{name}">'
                   f'<text class="wheel-area-full" aria-hidden="true"><textPath href="#wheel-full-{i}" startOffset="50%" text-anchor="middle">{name}</textPath></text>'
                   f'<text class="wheel-area-compact" aria-hidden="true"><textPath href="#wheel-compact-{i}" startOffset="50%" text-anchor="middle">{name}</textPath></text></a>')
    out.append(f'</g><circle class="wheel-hub" r="{HUB}"/><g class="wheel-topics">')
    for area in lib.areas:
        for t in sorted(area['topics'], key=lambda t: places[t]['seq']):
            p, node = places[t], lib.nodes[t]
            x, y = _xy(RING, p['angle'])
            right = p['angle'] < 180
            turn = p['angle'] - 90 if right else p['angle'] + 90
            lx = (RING + LABEL_GAP) if right else -(RING + LABEL_GAP)
            out.append(
                f'<a class="wheel-topic"{topic_attrs(t)} data-topic="{t[2:]}" data-area="{p["area"]}" '
                f'data-sa="{E(node["sa"])}" data-name="{E(node["label"])}" data-lines="{p["lines"]}" '
                f'aria-label="{E(node["label"])} ({E(node["sa"])}), {p["lines"]} lines">'
                f'<circle cx="{_f(x)}" cy="{_f(y)}" r="{dot[t]:.1f}"/>'
                f'<text aria-hidden="true" transform="rotate({_f(turn)})" x="{_f(lx)}" y="0" dy="0.34em" text-anchor="{"start" if right else "end"}">'
                f'{E(short(node["label"]))}</text></a>')
    out.append('</g>')
    if dial:
        out.append(f'<g class="dial-knots" aria-hidden="true"><circle cx="{-BOX}" r="{KNOT}"/><circle cx="{BOX}" r="{KNOT}"/></g>')
    out.append('</svg>')
    return ''.join(out)


def box(site, depth, dial=False):
    """The wheel with its hub readout, ready to place on a page (as the home page's dial when `dial`)."""
    from . import urls
    lib = site.lib
    counts = lib.meta['nodes']
    drawing = svg(lib, lambda k: site.attrs(depth, urls.topic(lib, k)), lambda a: site.attrs(depth, urls.area(a)), dial)
    return (f'<div class="wheel-box">{drawing}<p class="wheel-readout" aria-hidden="true"><span class="wheel-readout-sa" lang="sa"></span>'
            f'<span class="wheel-readout-name">{counts["concept"]} topics</span>'
            f'<span class="wheel-readout-count">{counts["verse"]:,} verses</span></p></div>')
