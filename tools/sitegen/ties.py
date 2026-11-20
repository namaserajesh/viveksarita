"""The ties of the graph in words, and what each costs to walk.

One row per edge type in docs/graph.json, plus `next`, the order of the verses in their chapter, which
the builder adds from the files' own order. A row gives:

  verb      how the tie reads from its source to its target: "Gita 2.40 teaches Effort"
  reverse   how it reads the other way: "Effort is taught by Gita 2.40"
  group     map (an editorial row of MAP.md: the hand-made map's answers, its starting points, its
            ladders and dialogues), tagged (a topic tag that passed the review), derived (found by a
            fixed rule from the Sanskrit) or structure (where a verse sits in its text)
  cost      the price of one step on a route: the map's ties cheapest, tagged next, derived dearer,
            structure dearest, so a route keeps to curated ties wherever it can
  basis     the basis every edge of this type carries in graph.json; the builder stops if one differs,
            so a derived tie can never be drawn or told as a curated one

The table goes to the pages as data (`table()`), so the sentences, the legend and the route finder all
read this one list. `route()` is the same shortest path the page computes, used here to choose and check
the preset routes.
"""
import heapq

from .model import BuildError

# (type, verb, reverse, group, cost, basis, symmetric)
TIES = [
    ('opens', 'opens', 'is opened by', 'map', 2, 'editorial', False),
    ('has', 'holds', 'is part of', 'map', 3, 'editorial', False),
    ('best', 'is best answered by', 'is the best answer to', 'map', 2, 'editorial', False),
    ('also', 'is also answered by', 'also answers', 'map', 3, 'editorial', False),
    ('mixed', 'is said another way by', 'says another way', 'map', 3, 'editorial', False),
    ('step', 'has the step', 'is a step of', 'map', 3, 'editorial', False),
    ('leads_to', 'leads to', 'follows from', 'map', 3, 'editorial', False),
    ('teaches', 'teaches', 'is taught by', 'tagged', 4, 'reviewed', False),
    ('same_line', 'gives the same line as', 'gives the same line as', 'derived', 6, 'derived', True),
    ('near_line', 'gives nearly the same line as', 'gives nearly the same line as', 'derived', 7, 'derived', True),
    ('next', 'is followed by', 'comes after', 'structure', 8, 'text', False),
    ('in_text', 'is in', 'holds', 'structure', 10, 'text', False),
]
BY_TYPE = {t[0]: t for t in TIES}
GROUPS = [('map', 'From the map', 'The hand-made map: starting points, the situations they open, the lines that answer them, its sayings, ladders and dialogues'),
          ('tagged', 'Topic tags', 'A verse tagged with the topic it teaches, after a review that proposed, challenged and decided each tag'),
          ('derived', 'Found in the Sanskrit', 'The same or nearly the same line in two places, found by comparing the Sanskrit of every verse'),
          ('structure', 'The text’s order', 'A verse in its text, and the verse that follows it in its chapter')]
# What a point is, in the site's words, for the legend and the panel. Order is the legend's.
KINDS = [('text', 'Texts', 'text'), ('verse', 'Verses', 'verse'), ('concept', 'Topics', 'topic'), ('situation', 'Situations', 'situation'),
         ('feeling', 'Starting points', 'starting point'), ('theme', 'Themes', 'theme'), ('saying', 'Sayings', 'saying'),
         ('chain', 'Ladders', 'cause-and-effect ladder'), ('arc', 'Dialogues', 'dialogue')]


def check(lib):
    """Every edge type has a row, and every edge carries the basis its row says."""
    for e in lib.edges:
        row = BY_TYPE.get(e['type'])
        if row is None or row[0] == 'next':
            raise BuildError(f'ties.py: no row for the edge type {e["type"]!r}; add it to TIES with its words, group and cost')
        if e.get('basis') != row[5]:
            raise BuildError(f'ties.py: a {e["type"]} edge has the basis {e.get("basis")!r}, and its row says {row[5]!r}')


def chapter_order(lib):
    """(verse, the verse after it) for every pair of neighbors in one chapter file, in reading order."""
    out = []
    for file in sorted(lib.by_file):
        verses = lib.by_file[file]
        out.extend((a['id'], b['id']) for a, b in zip(verses, verses[1:]))
    return out


def all_edges(lib):
    """(source, target, type) for every tie, the chapter order included, in a fixed order."""
    found = [(e['s'], e['t'], e['type']) for e in lib.edges]
    found += [(a, b, 'next') for a, b in chapter_order(lib)]
    return found


def table():
    """The table as the pages read it."""
    return {'ties': [{'type': t, 'verb': v, 'reverse': r, 'group': g, 'cost': c, 'sym': s} for t, v, r, g, c, _, s in TIES],
            'groups': [{'id': g, 'name': n, 'what': w} for g, n, w in GROUPS],
            'kinds': [{'type': t, 'name': n, 'one': o} for t, n, o in KINDS]}


def adjacency(edges):
    """node -> [(neighbor, type, forward)] in a fixed order; a tie may be walked both ways."""
    adj = {}
    for s, t, typ in edges:
        adj.setdefault(s, []).append((t, typ, True))
        adj.setdefault(t, []).append((s, typ, False))
    return adj


def route(adj, start, goal, groups=None):
    """The cheapest route from `start` to `goal` over the ties of the given groups: a list of
    (from, to, type, forward), or None. Ties of equal cost are broken by the order of the ids, so the
    route is the same on every run, here and on the page."""
    groups = set(groups or (g for g, _, _ in GROUPS))
    best, prev, seen = {start: 0}, {}, set()
    heap = [(0, start)]
    while heap:
        d, node = heapq.heappop(heap)
        if node in seen:
            continue
        seen.add(node)
        if node == goal:
            break
        for nb, typ, fwd in adj.get(node, ()):
            row = BY_TYPE[typ]
            if row[3] not in groups or nb in seen:
                continue
            nd = d + row[4]
            if nd < best.get(nb, float('inf')) or (nd == best[nb] and node < prev[nb][0]):
                best[nb], prev[nb] = nd, (node, typ, fwd)
                heapq.heappush(heap, (nd, nb))
    if goal not in seen:
        return None
    hops, node = [], goal
    while node != start:
        p, typ, fwd = prev[node]
        hops.append((p, node, typ, fwd))
        node = p
    return hops[::-1]


def sentence(hop, name):
    """One hop as a sentence: "<from> <verb> <to>", in the direction the route walks it."""
    a, b, typ, fwd = hop
    row = BY_TYPE[typ]
    return f'{name(a)} {row[1] if fwd else row[2]} {name(b)}'
