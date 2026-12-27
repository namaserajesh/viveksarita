"""Topics A to Z: one index of every topic in everyday words, and a page for each."""
import collections
from html import escape as E

from . import charts, guides, pages_niti, stories, texts, urls
from . import components as C
from .layout import page

POPULAR = 12


def entries(lib):
    """Everything the index lists: the topics, and the themes and areas of Life under their own names."""
    out = [(t['label'], urls.topic(lib, t['id']), f'<span lang="sa">{E(t["sa"])}</span> {E(t["gloss"])}', lib.topic_lines[t['id']]) for t in lib.topics]
    for tid in lib.themes:
        area = lib.area_by_id[lib.theme_area[tid]]
        out.append((lib.theme_name[tid], urls.theme(lib, tid), f'A theme in {E(area["name"])}', None))
    for a in lib.areas:
        out.append((a['name'], urls.area(a), f'An area of life: {E(a["blurb"].lower())}', None))
    return sorted(out, key=lambda e: (e[0].lower().removeprefix('the ').removeprefix('a '), e[1]))


def letter(label):
    return label.lower().removeprefix('the ').removeprefix('a ')[0].upper()


def letter_item(lib, path):
    """The A to Z bar's item for the letter a topic's page is listed under, or None for any other page."""
    label = next((t['label'] for t in lib.topics if urls.topic(lib, t['id']) == path), None)
    return f'topics/#{letter(label).lower()}' if label else None


def letters(lib):
    return sorted({letter(e[0]) for e in entries(lib)})


def index(site):
    lib = site.lib
    path, depth = 'topics/', 1
    cover = C.cover(site, depth, [(path, 'Topics A to Z')], 'Topics A to Z',
                    f'{len(lib.topics)} topics in everyday words, each with its Sanskrit term and every line that teaches it. '
                    f'The {len(lib.themes)} themes and {texts.word(len(lib.areas))} areas of life are listed under their own names too.')
    top = sorted(lib.topics, key=lambda t: (-lib.topic_lines[t['id']], t['id']))[:POPULAR]
    tiles = ''.join(C.tile(site, depth, urls.topic(lib, t['id']), E(t['label']), E(t['gloss']), sa=t['sa'],
                           counts=[f'<b>{lib.topic_lines[t["id"]]}</b> lines']) for t in top)
    popular = C.band('Most lines', f'<ul class="tiles tiles-4">{tiles}</ul>', ident='popular-title', note=f'The {POPULAR} topics with the most lines.')
    popular = popular.replace('<section class="band', '<section id="popular" class="band', 1)
    groups = collections.defaultdict(list)
    for label, where, what, n in entries(lib):
        count = f' <span class="az-count">{n} lines</span>' if n is not None else ''
        groups[letter(label)].append(f'<li>{site.link(depth, where, E(label), cls="az-name")}{count}<p class="az-what">{what}</p></li>')
    body = ''.join(f'<section class="az-group" id="{L.lower()}" aria-labelledby="az-{L.lower()}"><h3 class="az-letter" id="az-{L.lower()}">{L}</h3><ul>{"".join(items)}</ul></section>'
                   for L, items in sorted(groups.items()))
    az = C.band('A to Z', f'<div class="az">{body}</div>', ident='az')
    nxt = C.where_next(site, depth, [
        ('wisdom-map/', 'How ideas connect', 'The same topics on one wheel, with the threads between them'),
        ('niti/topics/', 'Niti topics', 'What Chanakya, Vidura and Krishna each say'),
        ('', 'Ask', 'Say what weighs on you in your own words')])
    return page(site, path=path, title='Topics A to Z: find a verse by what it is about | Vivek Sarita',
                description=f'{len(lib.topics)} topics from anger to wealth, each in everyday words with its Sanskrit term and the verses that teach it, '
                            'plus the themes and areas of the life guide.',
                body=cover + popular + az + nxt, styles=('cover', 'topics'), section='topics/')


def topic(site, k):
    lib = site.lib
    node = lib.nodes[k]
    area = lib.area_by_id[lib.topic_area[k]]
    path, depth = urls.topic(lib, k), 2
    lines = [lib.nodes[v] for v in lib.into(k, 'teaches') if lib.nodes[v].get('guide_ok')]
    total = len(lines)
    shelf = {t['id']: i for i, t in enumerate(texts.TEXTS)}   # the library's own order of texts
    cover = C.cover(site, depth, [('topics/', 'Topics A to Z'), (path, node['label'])], E(node['label']),
                    f'{E(node["gloss"])}. {C.count(total, "line")} {"teaches" if total == 1 else "teach"} it. It belongs to {site.link(depth, urls.area(area), E(area["name"]))}.',
                    term=f'<p class="cover-term" lang="sa">{E(node["sa"])}</p>',
                    # the cover's line: a line the map uses as an answer comes first, as on the page below
                    verse=C.emblem(sorted(lines, key=lambda v: (v['id'] not in lib.curated, shelf[v['text']], v['file'], v['line']))))
    # The topic's advice in the one shape advice has everywhere: the reading, the longer answer whole (a topic
    # page holds one answer), then what to do next as the close.
    more = guides.links_line(site, depth, k, 'sit-guide')   # a released guide on this topic, if any
    more += stories.links_line(site, depth, k, 'sit-guide')   # and a released story, if any
    plain = (C.band('In plain words', f'<div class="advice topic-advice"><p class="answer-lead">{E(node["counsel_parts"][0])}</p>'
                    f'{C.explain(node, "h3")}{C.step(node, "h3")}</div>{more}', ident='plain') if node['counsel'] else '')
    if more and not node['counsel']:
        plain = C.band('Read further', more, ident='plain')
    # What the topic means across the books (docs/topic-intros.tsv), in our words, with the lines it rests on. A draft
    # reaches only a preview build, marked as a draft there; the public page has the band once the wording is approved.
    intro = lib.topic_intro.get(k)
    across = ''
    if intro:
        from .pages_life import rests_on
        across = C.band('What the books say together', f'<p class="answer-explain">{E(intro["text"])}</p>'
                        f'<p class="advice-from">{rests_on(site, depth, intro["verses"], "Drawn from")}</p>', ident='across',
                        note='Draft wording, waiting for approval: shown only in the preview build.' if intro['status'] == 'draft'
                        else 'What this topic means in the books, in our own words.')
    homes = C.band('Where it lives', charts.topic_homes(site, depth, k), ident='homes',
                   note='Which texts teach this topic, and in which chapters.')
    sections = []
    for t in texts.TEXTS:
        mine = sorted((v for v in lines if v['text'] == t['id']), key=lambda v: (v['id'] not in lib.curated, v['file'], v['line']))
        if not mine:
            continue
        name = lib.nodes['t:' + t['id']]['label']
        sections.append(f'<section class="band surface-page topic-text" data-pig="{t["pig"]}" aria-labelledby="in-{t["pig"]}"><div class="wrap thread-in">'
                        f'<h2 class="band-title knot" id="in-{t["pig"]}">{E(name)} <span class="says-count">{len(mine)} {"line" if len(mine) == 1 else "lines"}</span></h2>'
                        f'<div class="leaves leaves-small">{"".join(C.leaf(site, depth, v, small=True) for v in mine)}</div></div></section>')
    ties = sorted(((n, b if a == k else a) for (a, b), n in lib.topic_pairs.items() if k in (a, b)), key=lambda x: (-x[0], x[1]))[:6]
    near = ''.join(f'<li>{site.link(depth, urls.topic(lib, b), E(lib.nodes[b]["label"]), cls="az-name")} <span class="az-count">{C.count(n, "shared line")}</span></li>' for n, b in ties)
    goes = C.band('Goes with', f'<ul class="near">{near}</ul>', ident='near', cls='band-raised', note='Topics that share the most lines with this one.') if near else ''
    order = sorted(lib.topics, key=lambda t: t['label'].lower())
    after = order[(next(i for i, t in enumerate(order) if t['id'] == k) + 1) % len(order)]
    links = [(urls.topic(lib, after['id']), after['label'], 'The next topic, A to Z')]
    if k in pages_niti.niti_topics(lib):
        links.append((pages_niti.topic_path(lib, k), f'{node["label"]} in the Niti texts', 'Chanakya, Vidura and Krishna side by side'))
    else:
        links.append((urls.area(area), area['name'], 'The area of life this topic belongs to'))
    links.append(('wisdom-map/', 'How ideas connect', 'See what this topic is tied to'))
    gloss = node['gloss'][0].lower() + node['gloss'][1:]
    titles = [f'{node["label"]}: {total} verses in plain English', f'{node["label"]}: {total} verses']
    if not gloss.startswith('marks of'):   # "The fool: 28 verses on marks of the fool" says the name twice
        titles.insert(0, f'{node["label"]}: {total} verses on {gloss}')
    return page(site, path=path, title=titles,
                description=[f'{node["label"]} ({gloss}): {total} verses from the Gita, the Niti texts and more, each in Sanskrit with a plain English meaning, grouped by text.',
                             f'{node["label"]} ({gloss}): {total} verses, each in Sanskrit with a plain English meaning.',
                             f'{node["label"]}: {total} verses from the Gita, the Niti texts and more, each in Sanskrit with a plain English meaning.'],
                body=cover + plain + across + ''.join(sections) + homes + goes + C.where_next(site, depth, links), styles=('cover', 'verse', 'topics', 'charts'), section='topics/')
