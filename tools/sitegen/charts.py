"""Charts, drawn at build time as plain HTML so they are sharp at any size, follow the theme and read
the same with scripts off. Each one is its own table: the numbers are in the cells, the color only
repeats them. A text is always named in words beside its pigment.
"""
import collections
from html import escape as E

from . import components as C
from . import texts, urls

# Heatmap steps: the share of a text's guidance lines that teach a topic. Fixed, so two charts compare.
STEPS = [(0.08, 5), (0.04, 4), (0.02, 3), (0.01, 2), (0.0, 1)]
STEP_WORDS = ['none', 'under 1%', '1 to 2%', '2 to 4%', '4 to 8%', '8% or more']


def topic_counts(lib):
    """Guidance lines per (topic, text)."""
    n = collections.Counter()
    for e in lib.edges:
        if e['type'] == 'teaches' and lib.nodes[e['s']].get('guide_ok'):
            n[(e['t'], lib.nodes[e['s']]['text'])] += 1
    return n


def _step(share):
    if share <= 0:
        return 0
    return next(step for floor, step in STEPS if share >= floor)


def legend():
    cells = ''.join(f'<li><span class="hm-key hm-{i}" aria-hidden="true"></span>{E(w)}</li>' for i, w in enumerate(STEP_WORDS))
    return f'<ul class="chart-legend" aria-label="Shading: share of a text’s lines">{cells}</ul>'


def heatmap(site, depth, text_ids, groups, *, caption, topic_path):
    """Topics down, texts across. `groups` is (group name or '', [topic ids]); `topic_path(topic_id)`
    gives each row's link. A cell shows the count and is shaded by the share of that text."""
    lib = site.lib
    counts, stats = topic_counts(lib), texts.stats(lib)
    head = ''.join(f'<th scope="col">{texts.tag(t)}</th>' for t in text_ids)
    body = []
    for name, topics in groups:
        rows = []
        for k in topics:
            node = lib.nodes[k]
            cells = []
            for t in text_ids:
                n = counts[(k, t)]
                share = n / stats[t]['guide'] if stats[t]['guide'] else 0
                cells.append(f'<td class="hm hm-{_step(share)}">{n}</td>')
            rows.append(f'<tr><th scope="row">{site.link(depth, topic_path(k), E(node["label"]))} '
                        f'<span class="hm-sa" lang="sa">{E(node["sa"])}</span></th>{"".join(cells)}</tr>')
        group = f'<tr class="hm-group"><th scope="colgroup" colspan="{len(text_ids) + 1}">{E(name)}</th></tr>' if name else ''
        body.append(f'<tbody>{group}{"".join(rows)}</tbody>')
    return (f'<div class="chart-scroll" tabindex="0" role="region" aria-label="{E(caption)}"><table class="heat">'
            f'<caption>{E(caption)}</caption><thead><tr><th scope="col">Topic</th>{head}</tr></thead>{"".join(body)}</table></div>{legend()}')


def leaders(lib, text_ids, topics):
    """For the sentence above a heatmap: each text's strongest topic, by count."""
    counts = topic_counts(lib)
    out = []
    for t in text_ids:
        k = max(topics, key=lambda k: (counts[(k, t)], k))
        out.append((t, k, counts[(k, t)]))
    return out


ORDER = [('witness-checked', 'Checked against a second source'), ('single-source', 'One source only'), ('doubtful', 'Reading in doubt')]


def status_bars(site, depth, text_ids):
    """How each text's lines were checked: one bar per text, the same three steps in the same order,
    with every count written beside it."""
    lib = site.lib
    stats = texts.stats(lib)
    rows = []
    for t in text_ids:
        s = stats[t]
        merged = {'witness-checked': s['status']['witness-checked'] + s['status']['print-checked'],
                  'single-source': s['status']['single-source'], 'doubtful': s['status']['doubtful']}
        segs = ''.join(f'<span class="ord ord-{i}" style="flex-grow:{merged[key]}" title="{E(label)}: {merged[key]:,}"></span>'
                       for i, (key, label) in enumerate(ORDER, 1) if merged[key])
        nums = ''.join(f'<td>{merged[key]:,}</td>' for key, _ in ORDER)
        rows.append(f'<tr><th scope="row">{texts.tag(t, E(lib.nodes["t:" + t]["label"]))}</th>'
                    f'<td class="bar-cell" aria-hidden="true"><span class="bar">{segs}</span></td>{nums}<td>{s["verses"]:,}</td></tr>')
    heads = ''.join(f'<th scope="col"><span class="ord-key ord-{i}" aria-hidden="true"></span>{E(label)}</th>' for i, (_, label) in enumerate(ORDER, 1))
    return (f'<div class="chart-scroll" tabindex="0" role="region" aria-label="How each text was checked"><table class="bars">'
            f'<caption>How each text was checked, in verses</caption><thead><tr><th scope="col">Text</th>'
            f'<th scope="col" aria-hidden="true"></th>{heads}<th scope="col">All</th></tr></thead><tbody>{"".join(rows)}</tbody></table></div>'
            f'<p class="chart-foot">{site.link(depth, "about/how-lines-are-checked/", "What each check means")}</p>')


def ladder(site, depth, chain_id, *, heading='h3'):
    """A cause-and-effect chain as steps on the thread, top to bottom: the words of the line, what they
    say, and where they are from."""
    lib = site.lib
    chain = lib.nodes[chain_id]
    name, _, span = chain['label'].partition(' (')
    steps = []
    for st in chain['steps']:
        v = lib.nodes[st['v']]
        steps.append(f'<li class="rung"><p class="rung-sa" lang="sa">{C.sanskrit_inline(st.get("quote") or v["sa"])}</p>'
                     f'<p class="rung-en">{E(st["gloss"][0].upper() + st["gloss"][1:])}.</p>'
                     f'<p class="rung-ref">{site.link(depth, urls.verse(v), E(C.reference(lib, v)))}</p></li>')
    return (f'<div class="ladder-box"><{heading} class="ladder-name">{E(name)}</{heading}>'
            + (f'<p class="ladder-span">{E(span.rstrip(")"))}</p>' if span else '') + f'<ol class="ladder">{"".join(steps)}</ol></div>')


def wheel_table(site, depth):
    """The topics wheel as a table: every topic, its area, its lines and the topics it shares most lines with."""
    lib = site.lib
    ties = collections.defaultdict(list)
    for (a, b), n in lib.topic_pairs.items():
        ties[a].append((n, b))
        ties[b].append((n, a))
    rows = []
    for area in lib.areas:
        for k in sorted(area['topics'], key=lambda k: (-lib.topic_lines[k], k)):
            node = lib.nodes[k]
            near = ', '.join(f'{E(lib.nodes[b]["label"])} ({n})' for n, b in sorted(ties[k], key=lambda t: (-t[0], t[1]))[:3])
            rows.append(f'<tr><th scope="row">{site.link(depth, urls.topic(lib, k), E(node["label"]))} <span class="hm-sa" lang="sa">{E(node["sa"])}</span></th>'
                        f'<td>{E(area["name"])}</td><td class="num">{lib.topic_lines[k]}</td><td>{near}</td></tr>')
    return ('<details class="twin"><summary>View the wheel as a table</summary><div class="chart-scroll" tabindex="0" role="region" aria-label="Topics as a table">'
            '<table class="plain"><caption>Every topic, its area of life, its lines, and the three topics it shares most lines with</caption>'
            '<thead><tr><th scope="col">Topic</th><th scope="col">Area</th><th scope="col" class="num">Lines</th><th scope="col">Shares most lines with</th></tr></thead>'
            f'<tbody>{"".join(rows)}</tbody></table></div></details>')
