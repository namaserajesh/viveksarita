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


def counted(lib, text_ids):
    """The texts with at least one guidance line on a topic: a text with none has nothing to compare, and its row in a
    chart of shares would be empty."""
    have = {t for (_, t), n in topic_counts(lib).items() if n}
    return [t for t in text_ids if t in have]


def leaders(lib, text_ids, topics):
    """For the list above a heatmap: each text's strongest topic by count, and any topic tied with it. A text with no
    line on any of the topics is left out: at a count of nought every topic would tie."""
    counts = topic_counts(lib)
    out = []
    for t in text_ids:
        top = max(counts[(k, t)] for k in topics)
        if top:
            out.append((t, sorted((k for k in topics if counts[(k, t)] == top), key=lambda k: lib.nodes[k]['label']), top))
    return out


def leader_names(lib, tied):
    return texts.joined(lib.nodes[k]['label'].lower() for k in tied)


def leaders_list(lib, lead):
    """Each text's strongest topic as a list, one text a row: its name, the topic (or the tied topics) and the count.
    A sentence chaining every text ran past a dozen lines (Rajesh Namase, 2026-12-03: "For such longer texts throughout
    the site, do proper formatting")."""
    rows = ''.join(f'<li><b>{E(texts.BY_ID[t]["short"])}</b><span>{E(leader_names(lib, tied))}</span>'
                   f'<span class="cl-n">{C.count(n, "line")}{" each" if len(tied) > 1 else ""}</span></li>' for t, tied, n in lead)
    return f'<ul class="chart-leaders">{rows}</ul>'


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


def ladder(site, depth, chain_id, *, heading='h3', link=False, guidance=False):
    """A cause-and-effect chain, or a dialogue, as steps on the thread, top to bottom: the words of the
    line, what they say, and where they are from. `guidance` is set where the ladder stands among
    answers (an area page): there a hard verse is refused. Elsewhere it is shown under its label."""
    from . import caution
    from .pages_reader import hard, step_path
    lib = site.lib
    chain = lib.nodes[chain_id]
    name, _, span = chain['label'].partition(' (')
    steps = []
    for st in chain['steps']:
        v = lib.nodes[st['v']]
        if guidance and not v['guide_ok']:
            raise ValueError(f'{chain_id}: {v["id"]} is not fit for guidance and cannot stand on a guidance page')
        mark = caution.mark(v)
        care = f'<p class="rung-care">{E(mark[1])}</p>' if mark else ''
        steps.append(f'<li class="rung{" rung-hard" if hard(v) else ""}"><p class="rung-sa" lang="{texts.lang(v["text"])}">{C.sanskrit_inline(st.get("quote") or v["sa"])}</p>'
                     f'<p class="rung-en">{E(st["gloss"][0].upper() + st["gloss"][1:])}.</p>{care}'
                     f'<p class="rung-ref">{site.link(depth, urls.verse(v), E(C.reference(lib, v)))}</p></li>')
    title = site.link(depth, step_path(lib, chain_id), E(name)) if link and (chain['type'] == 'arc' or len(chain['steps']) > 1) else E(name)
    return (f'<div class="ladder-box" id="{E(chain_id[2:])}"><{heading} class="ladder-name">{title}</{heading}>'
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


# ------------------------------------------------------------------ more charts

def strip(lib, verses, widest):
    """A chapter in one line: its length against the longest chapter, with a tick where a verse is a
    line people use (curated in the map). The count is written beside it by the caller."""
    n = len(verses)
    marks = ''.join(f'<rect x="{i}" y="0" width="1" height="10"/>' for i, v in enumerate(verses) if v['id'] in lib.curated)
    return (f'<svg class="strip" viewBox="0 0 {widest} 10" preserveAspectRatio="none" aria-hidden="true">'
            f'<rect class="strip-base" x="0" y="8" width="{n}" height="2"/>{marks}</svg>')


def parallels(lib):
    """Pairs of verses that give the same line (identical or near), each once, in the graph's order."""
    return [(lib.nodes[e['s']], lib.nodes[e['t']], e['type'] == 'same_line') for e in lib.edges if e['type'] in ('same_line', 'near_line')]


def shared_grid(lib, text_ids, pairs):
    """Text by text: how many lines each pair of texts shares. The diagonal is repeats inside one text."""
    n = collections.Counter()
    for a, b, _ in pairs:
        key = tuple(sorted((a['text'], b['text']), key=text_ids.index))
        n[key] += 1
    top = max(n.values(), default=1)
    head = ''.join(f'<th scope="col">{texts.tag(t)}</th>' for t in text_ids)
    rows = []
    for i, a in enumerate(text_ids):
        cells = []
        for j, b in enumerate(text_ids):
            if j < i:
                cells.append('<td class="hm hm-none"></td>')
                continue
            k = n[(a, b)]
            step = 0 if not k else min(5, 1 + int(4 * k / top))
            cells.append(f'<td class="hm hm-{step}">{k}</td>')
        rows.append(f'<tr><th scope="row">{texts.tag(a)}</th>{"".join(cells)}</tr>')
    return ('<div class="chart-scroll" tabindex="0" role="region" aria-label="Lines shared between texts"><table class="heat heat-square">'
            '<caption>Pairs of verses that give the same line. Along the diagonal: a line repeated inside one text.</caption>'
            f'<thead><tr><th scope="col">Text</th>{head}</tr></thead><tbody>{"".join(rows)}</tbody></table></div>')


def pair_list(site, depth, pairs):
    """Two verses that give the same line, side by side: the reference, the Sanskrit and our meaning of each."""
    from . import caution
    from .pages_reader import hard
    lib = site.lib
    out = []
    for a, b, same in pairs:
        sides = ''
        for v in (a, b):
            mark = caution.mark(v)
            care = f'<p class="pair-care">{E(mark[1])}</p>' if mark else ''
            sides += (f'<div class="pair-side{" pair-hard" if hard(v) else ""}"><p class="pair-ref"><span class="pig" data-pig="{texts.BY_ID[v["text"]]["pig"]}" aria-hidden="true"></span>'
                      f'{site.link(depth, urls.verse(v), E(C.reference(lib, v)))}</p>{C.verse_text(v)}<p class="pair-en">{E(v["en"])}</p>{care}</div>')
        out.append(f'<li class="pair"><p class="pair-kind">{"The same line" if same else "Nearly the same line"}</p><div class="pair-sides">{sides}</div></li>')
    return f'<ol class="pairs">{"".join(out)}</ol>'


def area_lines(lib):
    """Curated guidance lines per (area, text): a line counts once in each area it answers a situation in."""
    n = collections.Counter()
    for vid, sits in lib.curated.items():
        for area in {lib.theme_area[lib.nodes[s]['theme']] for s in sits}:
            n[(area, lib.nodes[vid]['text'])] += 1
    return n


def area_bars(site, depth, area_ids):
    """Where to read for each part of life: one bar per area, split by text in the library's fixed
    order, each text in its own pigment and every count written in the row."""
    lib = site.lib
    n = area_lines(lib)
    order = [t['id'] for t in texts.TEXTS]
    top = max(sum(n[(a, t)] for t in order) for a in (x['id'] for x in lib.areas))
    rows = []
    for aid in area_ids:
        area = lib.area_by_id[aid]
        total = sum(n[(aid, t)] for t in order)
        segs = ''.join(f'<span class="seg" data-pig="{texts.BY_ID[t]["pig"]}" style="flex-grow:{n[(aid, t)]}" title="{E(texts.BY_ID[t]["short"])}: {n[(aid, t)]}"></span>'
                       for t in order if n[(aid, t)])
        nums = ''.join(f'<td>{n[(aid, t)]}</td>' for t in order)
        rows.append(f'<tr><th scope="row">{site.link(depth, urls.area(area), E(area["name"]))}</th>'
                    f'<td class="bar-cell" aria-hidden="true"><span class="bar" style="width:{100 * total / top:.1f}%">{segs}</span></td>{nums}<td>{total}</td></tr>')
    heads = ''.join(f'<th scope="col">{texts.tag(t)}</th>' for t in order)
    return ('<div class="chart-scroll" tabindex="0" role="region" aria-label="Lines for each area of life, by text"><table class="bars bars-wide">'
            '<caption>Lines the map gives for each area of life, by the text they come from</caption>'
            f'<thead><tr><th scope="col">Area</th><th scope="col" aria-hidden="true"></th>{heads}<th scope="col">All</th></tr></thead>'
            f'<tbody>{"".join(rows)}</tbody></table></div>')


# How a text is named inside a sentence, where its label alone reads oddly.
PROSE_NAME = {'Gita': 'the Bhagavad Gita', 'Uddhava': 'the Uddhava Gita', 'Ramayana': 'the Ramayana', 'Vedic': 'the Vedas and Upanishads'}


def prose_name(lib, text_id):
    return PROSE_NAME.get(text_id) or lib.nodes['t:' + text_id]['label'].removesuffix(' selection')


def and_list(names):
    return ' and '.join(names) if len(names) < 3 else ', '.join(names[:-1]) + ' and ' + names[-1]


def area_texts(site, depth, area_id):
    """Where to read for one area of life (its hub): the texts its lines come from, most first, each named and
    linked, with a thin bar in the text's pigment on one scale and the count written beside it. A text with no
    line here is left out. One sentence leads with where to start."""
    lib = site.lib
    n = area_lines(lib)
    order = sorted((t for t in texts.TEXTS if n[(area_id, t['id'])]), key=lambda t: (-n[(area_id, t['id'])], texts.TEXTS.index(t)))
    if not order:
        return ''
    top = n[(area_id, order[0]['id'])]
    name = lambda t: prose_name(lib, t['id']).removeprefix('the ')   # a row's name; the sentence keeps "the"
    rows = ''.join(f'<li><span class="rank-name">{site.link(depth, texts.HOME[t["id"]] + "/", E(name(t)))}</span>'
                   f'<span class="rank-bar" aria-hidden="true"><span data-pig="{t["pig"]}" style="width:{100 * n[(area_id, t["id"])] / top:.1f}%"></span></span>'
                   f'<span class="rank-n">{C.count(n[(area_id, t["id"])], "line")}</span></li>' for t in order)
    count = [n[(area_id, t['id'])] for t in order]
    # The lead names the top three and any text tied with the third; "most" only when they hold more than half.
    k = min(3, len(order))
    while k < len(order) and count[k] == count[k - 1]:
        k += 1
    lead = [prose_name(lib, t['id']) for t in order[:k]]
    if len(order) == 1:
        sentence = f'All the lines for this area come from {lead[0]}.'
    else:
        share = 'Most' if 2 * sum(count[:k]) > sum(count) else 'Many'
        start = f'Start with {lead[0]} or {lead[1]}, which have the most.' if count[0] == count[1] else f'Start with {lead[0]}.'
        sentence = f'{share} of the lines for this area come from {and_list(lead)}. {start}'
    return f'<p class="rank-lead">{E(sentence)}</p><ol class="rank" role="list">{rows}</ol>'


def topic_homes(site, depth, topic_id):
    """Where a topic lives: for each text that teaches it, one small column per chapter, as tall as
    the chapter's lines on the topic. The counts are in the row and in each column's label."""
    from . import chapters
    lib = site.lib
    per = collections.Counter(lib.nodes[v]['file'] for v in lib.into(topic_id, 'teaches') if lib.nodes[v].get('guide_ok'))
    if not per:
        return ''
    top = max(per.values())
    rows = []
    for t in texts.TEXTS:
        files = chapters.files(lib, t['id'])
        total = sum(per[f] for f in files)
        if not total:
            continue
        best = max(files, key=lambda f: (per[f], -files.index(f)))
        cols = ''.join(f'<span class="col" style="height:{max(6, 100 * per[f] / top):.0f}%" title="{E(chapters.title(lib, f)["short"])}: {per[f]}"></span>' if per[f]
                       else '<span class="col col-none"></span>' for f in files)
        rows.append(f'<tr><th scope="row">{texts.tag(t["id"], E(lib.nodes["t:" + t["id"]]["label"]))}</th><td>{total}</td>'
                    f'<td class="cols-cell" aria-hidden="true"><span class="cols" data-pig="{t["pig"]}">{cols}</span></td>'
                    f'<td>{site.link(depth, chapters.path(lib, best), E(chapters.title(lib, best)["short"]))} ({per[best]})</td></tr>')
    return ('<div class="chart-scroll" tabindex="0" role="region" aria-label="Where this topic lives"><table class="bars bars-homes">'
            '<caption>Lines on this topic in each text, chapter by chapter</caption><thead><tr><th scope="col">Text</th><th scope="col">Lines</th>'
            f'<th scope="col" aria-hidden="true">By chapter</th><th scope="col">Most in</th></tr></thead><tbody>{"".join(rows)}</tbody></table></div>')
