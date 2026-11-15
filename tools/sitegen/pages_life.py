"""Life: an area of life and a theme inside it."""
from html import escape as E
from urllib.parse import quote

from . import charts, urls
from . import components as C
from .layout import page

# A cause-and-effect ladder is shown on the area it belongs to.
AREA_LADDERS = {'mind': ['c:the-anger-ladder', 'c:the-way-back-down']}


def ask_path(feeling):
    """A starting point is a link to the home page with the question in the # part, which never leaves
    the browser; the home page asks it at once, the same way typed words are asked."""
    label = feeling['label']
    return '#q=' + quote('I am ' + label[0].lower() + label[1:], safe='')


def area_feelings(lib, area):
    themes = set(area['themes'])
    return [f for f in sorted(lib.of_type('feeling'), key=lambda f: f['order'])
            if any(lib.nodes[s]['theme'] in themes for s in lib.out(f['id'], 'opens'))]


def guidance_lines(lib, situation_id, kind):
    return [lib.nodes[v] for v in lib.out(situation_id, kind) if lib.nodes[v].get('guide_ok')]


def area(site, area_id):
    lib = site.lib
    a = lib.area_by_id[area_id]
    path, depth = urls.area(a), 2
    situations = sum(len(lib.out(t, 'has')) for t in a['themes'])
    topics = sorted(a['topics'], key=lambda k: (-lib.topic_lines[k], k))
    words = ''.join('<li>' + site.link(depth, urls.topic(lib, k), f'<span class="word-sa" lang="sa">{E(lib.nodes[k]["sa"])}</span>'
                                                                   f'<span class="word-en">{E(lib.nodes[k]["label"])}</span>') + '</li>' for k in topics)
    starts = ''.join('<li>' + site.link(depth, ask_path(f), E(f['label']), cls='start') + '</li>' for f in area_feelings(lib, a))
    extra = (f'<nav class="cover-words" aria-labelledby="words-title"><h2 id="words-title">The topics of this area</h2><ul>{words}</ul></nav>'
             f'<nav class="cover-starts" aria-labelledby="starts-title"><h2 id="starts-title">Start from where you are</h2><ul>{starts}</ul></nav>')
    cover = C.cover(site, depth, [('life/', 'Life'), (path, a['name'])], E(a['name']),
                    f'{E(a["blurb"])}. {len(a["themes"])} themes, {situations} situations and {len(topics)} topics, each answered from the texts.',
                    extra=extra)

    rows = []
    for t in a['themes']:
        sits = [lib.nodes[s]['label'] for s in lib.out(t, 'has')]
        rows.append(f'<li>{site.link(depth, urls.theme(lib, t), E(lib.theme_name[t]), cls="theme-name")}'
                    f'<p class="theme-sits">{E("; ".join(sits[:3]))}{"; and " + str(len(sits) - 3) + " more" if len(sits) > 3 else ""}.</p></li>')
    themes = C.band('Themes', f'<ol class="themes">{"".join(rows)}</ol>', ident='themes',
                    note='Each theme lists the situations people bring to it, with the line that answers each one best.')

    ladders = ''
    if area_id in AREA_LADDERS:
        first, *rest = AREA_LADDERS[area_id]
        body = charts.ladder(site, depth, first) + ''.join(charts.ladder(site, depth, c) for c in rest)
        ladders = C.band('How one thing leads to the next', f'<div class="ladders">{body}</div>', ident='ladders', cls='band-raised',
                         note='Two short passages of the Gita, read one step at a time: how anger is built, and the way back down.')

    shown = {st['v'] for c in AREA_LADDERS.get(area_id, []) for st in lib.nodes[c]['steps']}   # already on the page, in a ladder
    picks = []
    for t in a['themes']:
        for s in lib.out(t, 'has'):
            best = [v for v in guidance_lines(lib, s, 'best') if v['status'] in ('witness-checked', 'print-checked') and v['id'] not in shown]
            if best:
                sit = lib.nodes[s]
                why = f'Answers “{E(sit["label"])}” in {site.link(depth, urls.theme(lib, t), E(lib.theme_name[t]))}.'
                picks.append(C.leaf(site, depth, best[0], why=why))
                break
        if len(picks) == 3:
            break
    lines = C.band(f'Three lines for the {E(a["name"].lower())}', f'<div class="leaves">{"".join(picks)}</div>', ident='lines')

    nxt = C.where_next(site, depth, [
        (urls.theme(lib, a['themes'][1]), lib.theme_name[a['themes'][1]], 'A theme in this area, situation by situation'),
        ('wisdom-map/', 'Wisdom Map', 'See how the topics of this area tie to the rest'),
        ('', 'Ask', 'Say what weighs on you in your own words')])
    return page(site, path=path, title=f'{a["name"]}: {a["blurb"].lower()} | Wisdom Library',
                description=f'{a["name"]} in the Wisdom Library: {a["blurb"].lower()}. {len(a["themes"])} themes and {situations} situations, '
                            'each answered with a verse, its Sanskrit and a plain English meaning.',
                body=cover + themes + ladders + lines + nxt, styles=('cover', 'verse', 'life', 'charts'), section='life/')


def saying(lib, sid):
    y = lib.nodes[sid]
    source, _, words = y['label'].partition(': ')
    if not words:
        source, words = y['tradition'], y['label']
    return (f'<figure class="saying"><blockquote>{E(words.strip())}</blockquote>'
            f'<figcaption>{E(source)}. {E(y["meaning"])}.</figcaption></figure>')


def theme(site, theme_id):
    lib = site.lib
    a = lib.area_by_id[lib.theme_area[theme_id]]
    name = lib.theme_name[theme_id]
    path, depth = urls.theme(lib, theme_id), 3
    sits = [lib.nodes[s] for s in lib.out(theme_id, 'has')]
    jump = ''.join(f'<li><a href="#{E(urls.situation(lib, s).split("#")[1])}">{E(s["label"])}</a></li>' for s in sits)
    cover = C.cover(site, depth, [('life/', 'Life'), (urls.area(a), a['name']), (path, name)], E(name),
                    f'{len(sits)} situations. Each has the line that answers it best, more lines beside it, and a saying from another tradition where one fits.',
                    extra=f'<nav class="cover-jump" aria-labelledby="jump-title"><h2 id="jump-title">On this page</h2><ol>{jump}</ol></nav>')
    sections = []
    for s in sits:
        ident = urls.situation(lib, s).split('#')[1]
        best, also = guidance_lines(lib, s['id'], 'best'), guidance_lines(lib, s['id'], 'also')
        body = ''.join(C.leaf(site, depth, v) for v in best)
        if also:
            body += f'<h3 class="sit-sub">More lines</h3><div class="leaves leaves-small">{"".join(C.leaf(site, depth, v, small=True) for v in also)}</div>'
        said = [y for y in lib.out(s['id'], 'mixed') if lib.nodes[y].get('verified')]
        if said:
            body += f'<h3 class="sit-sub">From another tradition</h3>{"".join(saying(lib, y) for y in said)}'
        sections.append(f'<section class="band surface-page sit" id="{E(ident)}" aria-labelledby="{E(ident)}-t"><div class="wrap thread-in">'
                        f'<h2 class="band-title knot" id="{E(ident)}-t">{E(s["label"])}</h2>{body}</div></section>')
    others = [t for t in a['themes'] if t != theme_id]
    nxt = C.where_next(site, depth, [
        (urls.theme(lib, others[0]), lib.theme_name[others[0]], f'The next theme in {a["name"]}'),
        (urls.area(a), a['name'], 'All themes, topics and starting points of this area'),
        ('', 'Ask', 'Say what weighs on you in your own words')])
    return page(site, path=path, title=f'{name}: verses for {len(sits)} situations | Wisdom Library',
                description=f'{name}: {", ".join(x["label"][0].lower() + x["label"][1:] for x in sits[:3])} and more, each answered with a verse from the Gita, '
                            'the Niti texts or the Upanishads, with its Sanskrit and a plain English meaning.',
                body=cover + ''.join(sections) + nxt, styles=('cover', 'verse', 'life'), section='life/')
