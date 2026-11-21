#!/usr/bin/env python3
"""Where every point of the library's graph sits in space: docs/layout.json, read by the site builder for
the whole-library graph and the still picture on the Wisdom Map.

    python3 -I -B tools/build_layout.py           write docs/layout.json
    python3 -I -B tools/build_layout.py --check   exit 1 if docs/layout.json is out of date

Worked out here, once, so the browser never runs a simulation and the picture is the same on every visit.
Standard library only, a fixed seed, every number rounded to a whole unit: two runs give the same bytes.

The shape. The plane of the picture is x and z; y is up.
  - The texts stand on a ring, in the library's fixed text order (docs/texts.json), the first at
    twelve o'clock, going clockwise.
  - Each text's verses open outward from it as a petal: a sunflower spiral in reading order, chapter after
    chapter, with a little gap between two chapters, so a chapter reads as a band of the petal. The petal's
    size follows the text's count; its rim dips slightly, so the petals have depth when the picture turns.
    No force acts on a verse.
  - The other points (topics, situations, themes, starting points, sayings, ladders and dialogues) sit in
    the disc inside the ring, placed by a small simulation: each is pulled toward the verses it is tied to
    and along its ties to the others, pushed away from its neighbors, and pulled toward the plane. Topics
    are also drawn toward a place of their own area of life on an inner circle, so the areas read as
    groups, in the order of docs/areas.tsv.

The simulation uses only addition, multiplication, division and square roots, which give the same result
on every machine; sines and cosines are taken only for the fixed places and rounded at once.

The file records a digest of what the layout depends on (the points, their ties, the verses' order and
the areas' topics). The site builder stops when the digest no longer matches the library, and `--check`
stops CI when the file is not what this tool would write now.
"""
import hashlib
import json
import math
import os
import random
import sys
import time
import types

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))

from sitegen import chapters, texts  # noqa: E402
from sitegen.model import AREAS_COLUMNS, on_site  # noqa: E402
from sitegen.tsv import BuildError, tsv_rows  # noqa: E402

OUT = os.path.join(ROOT, 'docs', 'layout.json')
SEED = 20261120
RING = 900          # radius of the ring the texts stand on
PETAL = 9.5         # spacing of a petal's spiral: a petal's radius is PETAL times the root of its count
PETAL_GAP = 46      # from a text to the near edge of its petal
CHAPTER_GAP = 5     # empty places in the spiral between two chapters, plus a share of the count so far
DIP = 70            # how far a petal's rim dips below the ring's plane
DISC = 0.8 * RING   # the free points stay inside this radius
AREA_RING = 0.42 * RING
STEPS = 260
GOLDEN = math.pi * (3 - math.sqrt(5))
FREE = ('concept', 'situation', 'theme', 'feeling', 'saying', 'chain', 'arc')


def load():
    graph = json.load(open(os.path.join(ROOT, 'docs', 'graph.json'), encoding='utf-8'))
    # The picture is of the site's graph, so it leaves out what the site leaves out (sitegen.model.on_site): the
    # off-site files, and the texts this build does not show. The file holds the public build's picture; a
    # build that shows another set of texts lays its picture out afresh (sitegen.pages_graph.layout).
    shown = {t['id'] for t in texts.TEXTS}
    graph['nodes'] = [n for n in graph['nodes'] if on_site(n, shown)]
    kept = {n['id'] for n in graph['nodes']}
    graph['edges'] = [e for e in graph['edges'] if e['s'] in kept and e['t'] in kept]
    areas = []
    try:
        rows = tsv_rows(os.path.join(ROOT, 'docs', 'areas.tsv'), AREAS_COLUMNS)
    except BuildError as e:
        sys.exit(f'build_layout: {e}')
    for _, cells in rows:
        if cells[0] != 'area':
            continue
        areas.append((cells[1].strip(), [f'k:{t.strip()}' for t in cells[5].split(',') if t.strip()]))
    return graph, areas


def verse_order(graph):
    """Each text's verses in reading order: its chapter files in their order, then the lines of each."""
    verses = sorted((n for n in graph['nodes'] if n['type'] == 'verse'), key=lambda v: (v['file'], v['line']))
    lib = types.SimpleNamespace(verses=verses)   # what chapters.files reads
    out = {}
    for t in texts.TEXTS:
        files = chapters.files(lib, t['id'])
        rank = {f: i for i, f in enumerate(files)}
        out[t['id']] = sorted((v for v in verses if v['text'] == t['id']), key=lambda v: (rank[v['file']], v['line']))
    return out


def digest(graph, areas):
    """What the layout depends on, as one hash: every point's id and kind, every tie, each text's verses in
    reading order with their files, and each area's topics."""
    order = verse_order(graph)
    parts = [json.dumps(sorted((n['id'], n['type']) for n in graph['nodes'])),
             json.dumps(sorted((e['s'], e['t'], e['type']) for e in graph['edges'])),
             json.dumps({t: [(v['id'], v['file']) for v in vs] for t, vs in order.items()}, sort_keys=True),
             json.dumps(areas), json.dumps([t['id'] for t in texts.TEXTS])]
    params = json.dumps([SEED, RING, PETAL, PETAL_GAP, CHAPTER_GAP, DIP, DISC, AREA_RING, STEPS])
    return hashlib.sha256('\n'.join(parts + [params]).encode('utf-8')).hexdigest()[:20]


def place_texts_and_verses(graph):
    pos = {}
    order = verse_order(graph)
    n = len(texts.TEXTS)
    for i, t in enumerate(texts.TEXTS):
        angle = -math.pi / 2 + 2 * math.pi * i / n
        ux, uz = math.cos(angle), math.sin(angle)
        pos[f"t:{t['id']}"] = [round(RING * ux), 0, round(RING * uz)]
        verses = order[t['id']]
        # The spiral's places, with a gap at each change of chapter.
        slots, k, last = [], 0, None
        for v in verses:
            if last is not None and v['file'] != last:
                k += CHAPTER_GAP + int(0.012 * k)
            slots.append(k)
            last = v['file']
            k += 1
        radius = PETAL * math.sqrt(k + 1)
        cx, cz = (RING + PETAL_GAP + radius) * ux, (RING + PETAL_GAP + radius) * uz
        for v, s in zip(verses, slots):
            rho = PETAL * math.sqrt(s + 0.5)
            phi = s * GOLDEN + angle   # turned with the text, so every petal starts its spiral the same way round
            pos[v['id']] = [round(cx + rho * math.cos(phi)), round(-DIP * (rho / radius) ** 2), round(cz + rho * math.sin(phi))]
    return pos


def simulate(graph, areas, fixed):
    """The free points in the inner disc. Returns their places, rounded."""
    rng = random.Random(SEED)
    free = sorted(n['id'] for n in graph['nodes'] if n['type'] in FREE)
    index = {nid: i for i, nid in enumerate(free)}
    kind = {n['id']: n['type'] for n in graph['nodes']}
    m = len(free)
    # Start each point at a seeded random place in the disc, a little off the plane.
    x, y, z = [0.0] * m, [0.0] * m, [0.0] * m
    for i in range(m):
        r = DISC * math.sqrt(rng.random()) * 0.9
        a = 2 * math.pi * rng.random()
        x[i], z[i], y[i] = round(r * math.cos(a)), round(r * math.sin(a)), round(40 * (rng.random() - 0.5))
    # The verses each free point is tied to: the pull is toward their center, scaled in toward the disc.
    anchor = [None] * m
    pulls = {}
    links = []
    for e in graph['edges']:
        s, t = e['s'], e['t']
        if s in index and t in index:
            links.append((index[s], index[t]))
        elif s in index and t in fixed:
            pulls.setdefault(index[s], []).append(fixed[t])
        elif t in index and s in fixed:
            pulls.setdefault(index[t], []).append(fixed[s])
    for i, pts in pulls.items():
        cx = sum(p[0] for p in pts) / len(pts)
        cz = sum(p[2] for p in pts) / len(pts)
        anchor[i] = (0.72 * cx, 0.72 * cz, min(len(pts), 6) / 6)
    # Each topic's own place on the inner circle, its area's topics side by side in the order of areas.tsv.
    home = [None] * m
    topics = [t for _, ts in areas for t in ts if t in index]
    for j, t in enumerate(topics):
        a = -math.pi / 2 + 2 * math.pi * (j + 0.5) / len(topics)
        home[index[t]] = (round(AREA_RING * math.cos(a)), round(AREA_RING * math.sin(a)))
    size = {'concept': 1.6, 'theme': 1.3, 'feeling': 1.2, 'situation': 1.0, 'chain': 1.0, 'arc': 1.0, 'saying': 0.8}
    weight = [size[kind[nid]] for nid in free]
    cell = 120.0
    for step in range(STEPS):
        heat = 1 - step / STEPS
        fx, fy, fz = [0.0] * m, [0.0] * m, [0.0] * m
        # Push apart, between neighbors within reach only (a grid of cells keeps this quick).
        grid = {}
        for i in range(m):
            grid.setdefault((int((x[i] + 2000) // cell), int((z[i] + 2000) // cell)), []).append(i)
        for (gx, gz), members in grid.items():
            near = []
            for dx in (-1, 0, 1):
                for dz in (-1, 0, 1):
                    near.extend(grid.get((gx + dx, gz + dz), ()))
            for i in members:
                for j in near:
                    if j <= i:
                        continue
                    ddx, ddy, ddz = x[i] - x[j], y[i] - y[j], z[i] - z[j]
                    d2 = ddx * ddx + ddy * ddy + ddz * ddz + 1.0
                    if d2 > cell * cell:
                        continue
                    f = 5200.0 * weight[i] * weight[j] / d2
                    d = math.sqrt(d2)
                    ux, uy, uz = ddx / d * f, ddy / d * f, ddz / d * f
                    fx[i] += ux; fy[i] += uy; fz[i] += uz
                    fx[j] -= ux; fy[j] -= uy; fz[j] -= uz
        # Ties between free points: springs with a short rest length.
        for i, j in links:
            ddx, ddy, ddz = x[j] - x[i], y[j] - y[i], z[j] - z[i]
            d = math.sqrt(ddx * ddx + ddy * ddy + ddz * ddz) + 0.01
            f = 0.04 * (d - 36.0) / d
            fx[i] += ddx * f; fy[i] += ddy * f; fz[i] += ddz * f
            fx[j] -= ddx * f; fy[j] -= ddy * f; fz[j] -= ddz * f
        for i in range(m):
            if anchor[i] is not None:
                ax, az, k = anchor[i]
                fx[i] += 0.05 * k * (ax - x[i]); fz[i] += 0.05 * k * (az - z[i])
            if home[i] is not None:
                hx, hz = home[i]
                fx[i] += 0.06 * (hx - x[i]); fz[i] += 0.06 * (hz - z[i])
            fy[i] -= 0.05 * y[i]
            # Move, no further than the heat allows.
            limit = 4.0 + 26.0 * heat
            f2 = fx[i] * fx[i] + fy[i] * fy[i] + fz[i] * fz[i]
            if f2 > limit * limit:
                s = limit / math.sqrt(f2)
                fx[i] *= s; fy[i] *= s; fz[i] *= s
            x[i] += fx[i]; y[i] += fy[i]; z[i] += fz[i]
            r2 = x[i] * x[i] + z[i] * z[i]
            if r2 > DISC * DISC:
                s = DISC / math.sqrt(r2)
                x[i] *= s; z[i] *= s
    return {nid: [round(x[i]), round(y[i]), round(z[i])] for nid, i in index.items()}


def build():
    graph, areas = load()
    pos = place_texts_and_verses(graph)
    pos.update(simulate(graph, areas, pos))
    missing = sorted(n['id'] for n in graph['nodes'] if n['id'] not in pos)
    if missing:
        sys.exit(f'build_layout: no place for {missing[:5]}')
    extent = max(max(abs(c) for c in p) for p in pos.values())
    data = {'meta': {'built_by': 'tools/build_layout.py', 'digest': digest(graph, areas), 'extent': extent,
                     'axes': 'x and z are the plane of the picture, y is up; units are arbitrary, whole numbers',
                     'points': len(pos)},
            'pos': {nid: pos[nid] for nid in sorted(pos)}}
    return json.dumps(data, ensure_ascii=False, separators=(',', ':'), sort_keys=True) + '\n'


def main():
    start = time.monotonic()
    text = build()
    took = time.monotonic() - start
    if '--check' in sys.argv:
        now = open(OUT, encoding='utf-8').read() if os.path.exists(OUT) else ''
        if now != text:
            sys.exit('build_layout: docs/layout.json is out of date; run python3 -I -B tools/build_layout.py and commit it')
        print(f'docs/layout.json is up to date ({took:.1f}s)')
        return
    with open(OUT, 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)
    print(f'docs/layout.json written: {len(text):,} bytes in {took:.1f}s')


if __name__ == '__main__':
    main()
