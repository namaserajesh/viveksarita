"""Niti: the section's home, a topic as the Niti teachers put it, and the lines they share."""
from html import escape as E

from . import chapters, charts, pages_text, texts, urls
from . import components as C
from .layout import page

LINE = 'v:Vidura 5.35.49'   # the Niti line shown here until the daily rotation is built
MIN_LINES, MIN_TEXTS = 3, 2  # a topic gets a Niti page when this many texts have this many guidance lines on it


def says(tid):
    """A teacher's column heading: 'Chanakya says'."""
    return f"{texts.BY_ID[tid]['short']} says"


def who():
    """The Niti teachers this build shows, for a sentence: 'Chanakya, Vidura and Krishna'."""
    return texts.joined(texts.BY_ID[t]['short'] for t in texts.NITI)


def how_many():
    """How many Niti texts this build shows, in words: 'three'."""
    return texts.word(len(texts.NITI))


def niti_topics(lib):
    counts = charts.topic_counts(lib)
    keep = [t['id'] for t in lib.topics if sum(counts[(t['id'], x)] >= MIN_LINES for x in texts.NITI) >= MIN_TEXTS]
    return sorted(keep, key=lambda k: (-sum(counts[(k, x)] for x in texts.NITI), k))


def topic_path(lib, k):
    return f'niti/topics/{lib.topic_slug(k)}/'


def topics_chart(site, depth):
    lib = site.lib
    topics = niti_topics(lib)
    lead = charts.leaders(lib, texts.NITI, topics)
    says = '; '.join(f'{E(texts.BY_ID[t]["short"])} says most about {E(charts.leader_names(lib, tied))} ({C.count(n, "line")}{" each" if len(tied) > 1 else ""})' for t, tied, n in lead)
    heat = charts.heatmap(site, depth, texts.NITI, [('', topics)], topic_path=lambda k: topic_path(lib, k),
                          caption='Lines on each topic, by teacher. A deeper cell is a larger share of that teacher’s lines.')
    return topics, f'<p class="chart-take">{says}.</p>{heat}'


def home(site):
    lib = site.lib
    path, depth = 'niti/', 1
    stats = texts.stats(lib)
    total = sum(stats[t]['verses'] for t in texts.NITI)
    cover = C.cover(site, depth, [(path, 'Niti')], 'Niti',
                    f'Niti is the craft of living well among other people: how to speak, whom to trust, when to act and how to lead. '
                    f'{how_many().capitalize()} teachers, {total:,} verses, every one with its Sanskrit and a plain English meaning.',
                    term=f'<p class="cover-term" lang="sa" aria-hidden="true">{texts.NITI_WORD[0]}</p>')
    books = C.band(f'The {how_many()} teachers', pages_text.shelf(site, depth, texts.NITI), ident='teachers', surface='cover')
    line = C.band('A Niti line', f'<div class="leaves">{C.leaf(site, depth, lib.nodes[LINE])}</div>', ident='line')
    topics, chart_body = topics_chart(site, depth)
    chart = C.band('What each teacher says most about', chart_body, ident='topics', cls='band-raised',
                   note=f'{len(topics)} topics on which at least {MIN_TEXTS} of the {how_many()} have {MIN_LINES} or more lines. Open a topic to read them side by side.')
    checked = C.band('How these texts were checked', charts.status_bars(site, depth, texts.NITI), ident='checked',
                     note='Every verse was compared with a second source where one exists. A line with one source, or with a reading in doubt, says so wherever it appears.')
    first = ([(chapters.path(lib, chapters.files(lib, 'Vidura')[0]), 'Vidura Niti, chapter 1', 'The night the counsel begins: Mahabharata 5.33')]
             if 'Vidura' in texts.NITI else [])
    nxt = C.where_next(site, depth, first + [
        ('niti/shared-lines/', 'Shared lines', 'Where two teachers give the same line'),
        ('life/leadership/', 'Leadership', 'The area of life the Niti texts speak to most')])
    return page(site, path=path, title=f'Niti: {who()} on living among people | Wisdom Library',
                description=f'{texts.joined(texts.IN_SENTENCE[t] for t in texts.NITI)}: {total:,} verses in Sanskrit and plain English, '
                            'with topics side by side.',
                body=cover + books + line + chart + checked + nxt, styles=('cover', 'verse', 'shelf', 'charts'), section='niti/')


def topics(site):
    lib = site.lib
    path, depth = 'niti/topics/', 2
    found, chart_body = topics_chart(site, depth)
    cover = C.cover(site, depth, [('niti/', 'Niti'), (path, 'Topics')], 'Niti topics',
                    f'{len(found)} topics on which at least {MIN_TEXTS} of the {how_many()} teachers have {MIN_LINES} or more lines. '
                    f'Each opens as "{", ".join(says(t) for t in texts.NITI)}", side by side.')
    counts = charts.topic_counts(lib)
    tiles = ''.join(C.tile(site, depth, topic_path(lib, k), E(lib.nodes[k]['label']), E(lib.nodes[k]['gloss']), sa=lib.nodes[k]['sa'],
                           counts=[f'<span class="pig" data-pig="{texts.BY_ID[t]["pig"]}" aria-hidden="true"></span>{E(texts.BY_ID[t]["short"])} <b>{counts[(k, t)]}</b>'
                                   for t in texts.NITI]) for k in found)
    body = (C.band('The topics', f'<ul class="tiles tiles-4">{tiles}</ul>', ident='list', note=f'Each opens as the {how_many()} teachers put it, side by side. The count beside a name is its lines on the topic.')
            + C.band('Topic by teacher', chart_body, ident='topics', cls='band-raised'))
    nxt = C.where_next(site, depth, [
        (topic_path(lib, found[0]), lib.nodes[found[0]]['label'], f'The topic the {how_many()} say most about'),
        ('topics/', 'Topics A to Z', f'Every topic, across all {texts.count_word()} texts'),
        ('niti/shared-lines/', 'Shared lines', 'Where two teachers give the same line')])
    return page(site, path=path, title=f'Niti topics: {who()} side by side | Wisdom Library',
                description=f'{len(found)} topics of practical conduct, each with what {who()} say about it, in Sanskrit and plain English.',
                body=cover + body + nxt, styles=('cover', 'charts'), section='niti/')


def topic(site, k):
    lib = site.lib
    node = lib.nodes[k]
    path, depth = topic_path(lib, k), 3
    columns, total = [], 0
    for tid in texts.NITI:
        lines = [lib.nodes[v] for v in lib.into(k, 'teaches') if lib.nodes[v]['text'] == tid and lib.nodes[v].get('guide_ok')]
        # Lines the map uses first, then the rest in reading order.
        lines.sort(key=lambda v: (v['id'] not in lib.curated, v['file'], v['line']))
        total += len(lines)
        t = texts.BY_ID[tid]
        body = ''.join(C.leaf(site, depth, v, small=True) for v in lines) or '<p class="says-none">No line on this topic.</p>'
        columns.append(f'<section class="says" data-pig="{t["pig"]}" aria-labelledby="says-{t["pig"]}"><h2 class="says-title" id="says-{t["pig"]}">'
                       f'<span class="pig" aria-hidden="true"></span>{says(tid)} <span class="says-count">{C.count(len(lines), "line")}</span></h2>{body}</section>')
    cover = C.cover(site, depth, [('niti/', 'Niti'), ('niti/topics/', 'Topics'), (path, node['label'])], E(node['label']),
                    f'{E(node["gloss"])}. {C.count(total, "line")} from the {how_many()} Niti teachers, side by side.',
                    term=f'<p class="cover-term" lang="sa">{E(node["sa"])}</p>')
    body = f'<div class="band surface-page"><div class="wrap thread-in"><div class="says-grid">{"".join(columns)}</div></div></div>'
    found = niti_topics(lib)
    after = found[(found.index(k) + 1) % len(found)]
    nxt = C.where_next(site, depth, [
        (topic_path(lib, after), lib.nodes[after]['label'], 'The next Niti topic'),
        (urls.topic(lib, k), f'{node["label"]} in all {texts.count_word()} texts', 'The same topic across the whole library'),
        ('niti/topics/', 'All Niti topics', 'Topic by teacher, at a glance')])
    return page(site, path=path, title=[f'{node["label"]}: what {who()} say', f'{node["label"]} in the Niti texts'],
                description=[f'{node["label"]} ({node["gloss"].lower()}) in the Niti texts: {total} lines from {who()}, '
                             'each in Sanskrit with a plain English meaning.',
                             f'{node["label"]} in the Niti texts: {total} lines from {who()}, each in Sanskrit with a plain English meaning.'],
                body=cover + body + nxt, styles=('cover', 'verse', 'niti'), section='niti/')


def shared(site):
    lib = site.lib
    path, depth = 'niti/shared-lines/', 2
    pairs = [(a, b, same) for a, b, same in charts.parallels(lib) if a['text'] in texts.NITI and b['text'] in texts.NITI]
    cross = [p for p in pairs if p[0]['text'] != p[1]['text']]
    inside = [p for p in pairs if p[0]['text'] == p[1]['text']]
    cover = C.cover(site, depth, [('niti/', 'Niti'), (path, 'Shared lines')], 'Shared lines',
                    f'{len(pairs)} pairs of verses in the Niti texts give the same line: {len(cross)} between two teachers, {len(inside)} repeated inside one text. '
                    f'Found by comparing the Sanskrit of every verse with every other: {sum(1 for p in pairs if p[2])} are the same line and {sum(1 for p in pairs if not p[2])} nearly the same. Every pair is shown.')
    grid = C.band('Who shares with whom', charts.shared_grid(lib, texts.NITI, pairs), ident='grid')
    between = C.band('Between two teachers', charts.pair_list(site, depth, cross), ident='between') if cross else ''
    within = C.band('Inside one text', charts.pair_list(site, depth, inside), ident='within', cls='band-raised') if inside else ''
    nxt = C.where_next(site, depth, [
        ('niti/topics/', 'Niti topics', 'What each teacher says on the same subject'),
        ('wisdom-map/', 'How ideas connect', f'Shared lines across all {texts.count_word()} texts'),
        ('niti/', 'Niti', f'Back to the {how_many()} teachers')])
    return page(site, path=path, title='Shared lines in the Niti texts | Wisdom Library',
                description=f'{len(pairs)} pairs of Niti verses that give the same line, side by side in Sanskrit and plain English: {len(cross)} between two teachers, the rest inside one text.',
                body=cover + grid + between + within + nxt, styles=('cover', 'verse', 'charts'), section='niti/')
