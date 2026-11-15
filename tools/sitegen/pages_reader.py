"""The reader: one chapter of one text, Sanskrit and meaning side by side, every verse with its
record and its ties. Hard verses are shown, as the text has them, under a caution label."""
import collections
import json
import os
import re
from html import escape as E

from . import texts, urls
from . import components as C
from .layout import page
from .model import BuildError

DEVA = re.compile(r'[ऀ-ॿ]')


def chapters(lib):
    path = os.path.join(lib.root, 'docs', 'chapters.json')
    if not hasattr(lib, '_chapters'):
        lib._chapters = json.load(open(path, encoding='utf-8'))
    return lib._chapters


def split_title(title):
    """'Vidura Niti, chapter 1 (Mahabharata 5.33): प्रथमोऽध्यायः' -> name, its place, its own Sanskrit name."""
    head, sep, tail = title.rpartition(': ')
    sa = ''
    if sep and DEVA.search(tail):
        sa = re.match(r'[ऀ-ॿ\s]+', tail).group(0).strip() if DEVA.match(tail) else ''
    else:
        head = title
    name, _, place = head.partition(' (')
    return name.strip(), place.rstrip(')').strip(), sa


def ties(lib):
    """Verse id -> the same or nearly the same line elsewhere, and the ladders a verse is a step of."""
    if not hasattr(lib, '_ties'):
        same, steps = collections.defaultdict(list), collections.defaultdict(list)
        for e in lib.edges:
            if e['type'] in ('same_line', 'near_line'):
                same[e['s']].append(e['t'])
                same[e['t']].append(e['s'])
        for n in lib.of_type('chain'):
            for st in n['steps']:
                if n['id'] not in steps[st['v']]:
                    steps[st['v']].append(n['id'])
        lib._ties = (same, steps)
    return lib._ties


def hard(v):
    """Flagged for what it says (caste, misogyny, threats and the like): shown under a caution label."""
    return not v['guide_ok'] and bool(v.get('why'))


def caution(v, extra):
    """Hard verses stay in the text and are never offered as guidance. A verse kept out of guidance
    for a reason of the record (its check note says which) gets a quiet line instead. The wording
    here is a first draft: the short fixed list of labels is confirmed before the full reader ships."""
    if hard(v):
        why = v['why'].rstrip('.')
        return (f'<p class="rv-caution"><span class="sign" aria-hidden="true">!</span><span><b>Read with care.</b> {E(why[0].upper() + why[1:])}. '
                'Kept as the text has it; never offered as guidance.</span></p>')
    if not v['guide_ok']:
        return '<p class="rv-own">Kept for the record and not offered as guidance: see the check note below.</p>'
    if v['flag'] and v.get('why'):
        return f'<p class="rv-own">For your own reading: {E(v["why"].rstrip("."))}.</p>'
    if extra.get('part'):
        return f'<p class="rv-own">{E(extra["part"])}</p>'
    return ''


def verse_block(site, depth, v, extra):
    lib = site.lib
    same, steps = ties(lib)
    anchor = urls.anchor(v)
    rows = []
    topics = lib.verse_topics(v['id'])
    if topics:
        rows.append(('Topic', ', '.join(site.link(depth, urls.topic(lib, k), E(lib.nodes[k]['label'])) for k in topics)))
    answers = [lib.nodes[s] for s in lib.verse_situations(v['id'])] if v['guide_ok'] else []
    if answers:
        rows.append(('Answers', '; '.join(site.link(depth, urls.situation(lib, s), E(s['label'])) for s in answers)))
    if same[v['id']]:
        rows.append(('Also in', ', '.join(site.link(depth, urls.verse(lib.nodes[o]), E(C.reference(lib, lib.nodes[o]))) for o in sorted(same[v['id']]))))
    if steps[v['id']]:
        rows.append(('A step in', ', '.join(site.link(depth, f'wisdom-map/{c[2:]}/', E(lib.nodes[c]['label'].partition(' (')[0])) for c in steps[v['id']])))
    links = ('<dl class="rv-ties">' + ''.join(f'<div><dt>{k}</dt><dd>{val}</dd></div>' for k, val in rows) + '</dl>') if rows else ''
    status = E(C.STATUS[v['status']])
    if extra.get('check'):
        open_ = ' open' if not v['guide_ok'] and not v.get('why') else ''
        check = f'<details class="rv-check"{open_}><summary>{status}</summary><p>{C.inline(extra["check"][0].upper() + extra["check"][1:])}</p></details>'
    else:
        check = f'<p class="rv-check">{status}</p>'
    speaker = f'<p class="rv-speaker" lang="sa">{E(extra["speaker"])}</p>' if extra.get('speaker') else ''
    actions = (f'<div class="rv-actions">{C.copy_button(lib, v, 'btn btn-text')}</div>') if v['guide_ok'] else ''
    cls = 'rv' + (' rv-care' if hard(v) else '')
    return (f'<article class="{cls}" id="{E(anchor)}"><h3 class="rv-num"><a href="#{E(anchor)}">{E(v["ref"])}</a></h3>'
            f'<div class="rv-sa">{speaker}{C.sanskrit(v["sa"])}</div>'
            f'<div class="rv-en"><p class="rv-meaning">{E(v["en"])}</p>{caution(v, extra)}{links}{check}{actions}</div></article>')


def chapter(site, file):
    lib = site.lib
    ch = chapters(lib).get(file)
    if not ch:
        raise BuildError(f'no chapter data for {file}; run tools/build_graph.py')
    verses = sorted((v for v in lib.of_type('verse') if v['file'] == file), key=lambda v: v['line'])
    text_id = verses[0]['text']
    t = texts.BY_ID[text_id]
    path = urls.chapter(verses[0])
    depth = path.count('/')
    anchors = [urls.anchor(v) for v in verses]
    if len(set(anchors)) != len(anchors):
        raise BuildError(f'{file}: two verses share an anchor')
    name, place, sa = split_title(ch['title'])
    text_name = lib.nodes['t:' + text_id]['label']
    short = name.replace(text_name + ', ', '') if name.startswith(text_name) else name
    short = short[0].upper() + short[1:]
    section = urls.TEXT_HOME[text_id].split('/')[0] + '/'
    section_name = 'Niti' if section == 'niti/' else 'Scriptures'
    care = sum(hard(v) for v in verses)
    record = sum(not v['guide_ok'] for v in verses) - care
    sources = ''.join(f'<p>{C.inline(p)}</p>' for p in ch['intro'])
    extra = (f'<details class="cover-sources"><summary>Sources and numbering of this chapter</summary>{sources}</details>' if sources else '')
    lede = f'{E(place)}. ' if place else ''
    lede += f'{len(verses)} verses.'
    if care:
        lede += f' {care} are hard verses, shown as the text has them under a caution label.'
    if record:
        lede += f' {record} more are kept for the record only, and marked.'
    cover = C.cover(site, depth, [(section, section_name),
                                  (urls.TEXT_HOME[text_id] + '/', text_name), (path, short)],
                    E(name), lede, display=f'<p class="cover-sa" lang="sa">{E(sa)}</p>' if sa else '', extra=extra, pig=t['pig'])

    # The other chapters of this text, in file order, for the pager.
    files = sorted({v['file'] for v in lib.of_type('verse') if v['text'] == text_id})
    here = files.index(file)
    first_of = lambda f: min((v for v in lib.of_type('verse') if v['file'] == f), key=lambda v: v['line'])
    pager = []
    for step, word in ((-1, 'Previous'), (1, 'Next')):
        i = here + step
        if 0 <= i < len(files):
            other = split_title(chapters(lib)[files[i]]['title'])[0]
            pager.append(site.link(depth, urls.chapter(first_of(files[i])), f'<span class="pager-word">{word}</span><span class="pager-name">{E(other)}</span>',
                                   cls=f'pager-{word.lower()}'))
    options = ''.join(f'<option value="{E(a)}">{E(v["ref"])}</option>' for a, v in zip(anchors, verses))
    tools = ('<div class="reader-tools">'
             '<fieldset class="show"><legend>Show</legend>'
             '<label><input type="radio" name="show" value="both" checked> Both</label>'
             '<label><input type="radio" name="show" value="sa"> Sanskrit</label>'
             '<label><input type="radio" name="show" value="en"> English</label></fieldset>'
             f'<p class="jump"><label for="jump">Go to verse</label> <select id="jump">{options}</select>'
             '<button class="btn btn-quiet" type="button" id="jump-go">Go</button></p></div>')
    blocks = ''.join(verse_block(site, depth, v, ch['verses'].get(str(v['line']), {})) for v in verses)
    tied = lambda v: bool(lib.out(v['id'], 'teaches') or (v['guide_ok'] and lib.verse_situations(v['id'])))
    rail = ''.join(f'<a tabindex="-1" href="#{E(a)}" class="tick{" is-tied" if tied(v) else ""}" data-ref="{E(v["ref"])}"></a>'
                   for a, v in zip(anchors, verses))
    reader = (f'<section class="reader surface-page" data-show="both" data-pig="{t["pig"]}" aria-labelledby="text-title">'
              f'<div class="rail" aria-hidden="true">{rail}</div><div class="wrap thread-in">'
              f'<h2 class="vh" id="text-title">The text</h2>{tools}<div class="rvs">{blocks}</div>'
              f'<nav class="pager" aria-label="Chapters">{"".join(pager)}</nav></div></section>')
    nxt = C.where_next(site, depth, [
        (urls.TEXT_HOME[text_id] + '/', text_name, 'All chapters, and how to read its numbering'),
        (section, section_name, 'The other texts on this shelf'),
        ('', 'Ask', 'Say what weighs on you in your own words')])
    return page(site, path=path, title=f'{name}: Sanskrit and plain English | Wisdom Library',
                description=f'{name}{" (" + place + ")" if place else ""}: {len(verses)} verses in Sanskrit with a plain English meaning, '
                            'the topics each teaches and how each line was checked.',
                body=cover + reader + nxt, styles=('cover', 'verse', 'reader'), scripts=('reader',), section=section)
