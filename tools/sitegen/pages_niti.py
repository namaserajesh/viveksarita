"""Niti: the section's home. Three teachers, their shelf, what each teaches most, how each was checked."""
from html import escape as E

from . import charts, texts, urls
from . import components as C
from .layout import page

LINE = 'v:Vidura 5.35.49'   # the Niti line shown here until the daily rotation is built
MIN_LINES, MIN_TEXTS = 3, 2  # a topic gets a Niti page when this many texts have this many guidance lines on it


def niti_topics(lib):
    counts = charts.topic_counts(lib)
    keep = [t['id'] for t in lib.topics if sum(counts[(t['id'], x)] >= MIN_LINES for x in texts.NITI) >= MIN_TEXTS]
    return sorted(keep, key=lambda k: (-sum(counts[(k, x)] for x in texts.NITI), k))


def first_chapter(lib, text_id):
    first = min((v for v in lib.of_type('verse') if v['text'] == text_id), key=lambda v: (v['file'], v['line']))
    return urls.chapter(first)


def shelf(site, depth, text_ids):
    """A row of covers made of type, one per text, each in its own pigment."""
    lib = site.lib
    stats = texts.stats(lib)
    books = []
    for tid in text_ids:
        t, s = texts.BY_ID[tid], stats[tid]
        name = lib.nodes['t:' + tid]['label']
        title = (f'<span class="book-sa" lang="sa">{E(t["sa"])}</span>' if t['sa'] else '') + f'<span class="book-name">{E(name)}</span>'
        home = urls.TEXT_HOME[tid] + '/'
        books.append(
            f'<li class="book" data-pig="{t["pig"]}"><h3>{site.link(depth, home, title)}</h3><p class="book-blurb">{E(t["blurb"])}</p>'
            f'<p class="book-count">{s["verses"]:,} verses in {len(s["files"])} {t.get("unit", "parts")}</p>'
            f'<p class="book-start">{site.link(depth, first_chapter(lib, tid), "Start reading")}</p></li>')
    return f'<ul class="shelf">{"".join(books)}</ul>'


def home(site):
    lib = site.lib
    path, depth = 'niti/', 1
    stats = texts.stats(lib)
    total = sum(stats[t]['verses'] for t in texts.NITI)
    cover = C.cover(site, depth, [(path, 'Niti')], 'Niti',
                    f'Niti is the craft of living well among other people: how to speak, whom to trust, when to act and how to lead. '
                    f'Three teachers, {total:,} verses, every one with its Sanskrit and a plain English meaning.',
                    display='<p class="cover-sa" lang="sa" aria-hidden="true">नीति</p>')
    books = C.band('The three teachers', shelf(site, depth, texts.NITI), ident='teachers')

    v = lib.nodes[LINE]
    line = C.band('A Niti line', f'<div class="leaves">{C.leaf(site, depth, v)}</div>', ident='line')

    topics = niti_topics(lib)
    lead = charts.leaders(lib, texts.NITI, topics)
    says = '; '.join(f'{E(texts.BY_ID[t]["short"])} says most about {E(lib.nodes[k]["label"].lower())} ({n} lines)' for t, k, n in lead)
    heat = charts.heatmap(site, depth, texts.NITI, [('', topics)], topic_path=lambda k: f'niti/topics/{lib.topic_slug(k)}/',
                          caption='Lines on each topic, by teacher. A deeper cell is a larger share of that teacher’s lines.')
    chart = C.band('What each teacher says most about', f'<p class="chart-take">{says}.</p>{heat}', ident='topics',
                   note=f'{len(topics)} topics on which at least {MIN_TEXTS} of the three have {MIN_LINES} or more lines. Open a topic to read them side by side.')

    checked = C.band('How these texts were checked', charts.status_bars(site, depth, texts.NITI), ident='checked',
                     note='Every verse was compared with a second source where one exists. A line with one source, or with a reading in doubt, says so wherever it appears.')
    nxt = C.where_next(site, depth, [
        (first_chapter(lib, 'Vidura'), 'Vidura Niti, chapter 1', 'The night the counsel begins: Mahabharata 5.33'),
        ('niti/shared-lines/', 'Shared lines', 'Where two teachers give the same line'),
        ('life/leadership/', 'Leadership', 'The area of life the Niti texts speak to most')])
    return page(site, path=path, title='Niti: Chanakya, Vidura and Krishna on living among people | Wisdom Library',
                description=f'The Niti section of the Wisdom Library: Chanakya Niti, Vidura Niti and Krishna’s counsel in the Mahabharata, {total:,} verses '
                            'with Sanskrit, plain English meanings, topics side by side and how each line was checked.',
                body=cover + books + line + chart + checked + nxt, styles=('cover', 'verse', 'niti', 'charts'), section='niti/')
