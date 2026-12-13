"""The reader: one chapter of one text, Sanskrit and meaning side by side, every verse with its
record and its ties. Hard verses are shown, as the text has them, under a caution label."""
import collections
from html import escape as E

from . import caution, chapters, paintings, texts, urls
from . import components as C
from .layout import page
from .model import BuildError


def ties(lib):
    """Verse id -> the same or nearly the same line elsewhere, and the ladders and dialogues a verse is a step of."""
    if not hasattr(lib, '_ties'):
        same, steps = collections.defaultdict(list), collections.defaultdict(list)
        for e in lib.edges:
            if e['type'] in ('same_line', 'near_line'):
                same[e['s']].append(e['t'])
                same[e['t']].append(e['s'])
        for n in lib.of_type('chain') + lib.of_type('arc'):
            for st in n['steps']:
                if n['id'] not in steps[st['v']]:
                    steps[st['v']].append(n['id'])
        lib._ties = (same, steps)
    return lib._ties


def hard(v):
    """Flagged for what it says (caste, misogyny, threats and the like): shown under a caution label."""
    mark = caution.mark(v)
    return bool(mark) and mark[0] == 'hard'


def caution_note(v, extra):
    """Hard verses stay in the text and are never offered as guidance, under a label that says why.
    A verse kept back for a reason of the record, or because it speaks to one audience, gets a quiet line."""
    mark = caution.mark(v)
    if mark and mark[0] == 'hard':
        head, _, rest = mark[1].partition('. ')
        return f'<p class="rv-caution"><span class="sign" aria-hidden="true">!</span><span><b>{E(head)}.</b> {E(rest)}</span></p>'
    if mark:
        return f'<p class="rv-own">{E(mark[1])}</p>'
    if extra.get('part'):
        return f'<p class="rv-own">{E(extra["part"])}</p>'
    return ''


def step_path(lib, node_id):
    """Where a ladder or a dialogue is shown: its own page when it has several steps, else the list of all."""
    node = lib.nodes[node_id]
    if node['type'] == 'arc':
        return f'wisdom-map/{node_id[2:]}/'
    return f'wisdom-map/{node_id[2:]}/' if len(node['steps']) > 1 else f'wisdom-map/cause-and-effect/#{node_id[2:]}'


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
        rows.append(('Helps with', '; '.join(site.link(depth, urls.situation(lib, s), E(s['label'])) for s in answers)))
    if same[v['id']]:
        rows.append(('Also in', ', '.join(site.link(depth, urls.verse(lib.nodes[o]), E(C.reference(lib, lib.nodes[o]))) for o in sorted(same[v['id']]))))
    if steps[v['id']]:
        rows.append(('A step in', ', '.join(site.link(depth, step_path(lib, c), E(lib.nodes[c]['label'].partition(' (')[0])) for c in steps[v['id']])))
    if rows and v['guide_ok']:
        rows.append(('Map', site.link(depth, 'wisdom-map/connections/#id=' + urls.anchor_id(v), 'See its connections')))
    links = ('<dl class="rv-ties">' + ''.join(f'<div><dt>{k}</dt><dd>{val}</dd></div>' for k, val in rows) + '</dl>') if rows else ''
    status = E(C.STATUS[v['status']])
    if extra.get('check'):
        open_ = ' open' if not v['guide_ok'] and not v.get('why') else ''
        check = f'<details class="rv-check"{open_}><summary>{status}</summary>{C.note_html(extra["check"], texts.lang(v['text']))}</details>'
    else:
        check = f'<p class="rv-check">{site.link(depth, "about/how-lines-are-checked/#means", status)}</p>'   # what the status means, one tap away
    # The print the Check line names, opened at the leaf it was read from: a plain link, nothing fetched from the
    # archive (the address is worked out by tools/sitegen/prints.py from the Check line, only when it is certain).
    if extra.get('print_url'):
        name = f'See the printed page of {C.reference(lib, v)} on the Internet Archive'
        check += f'<p class="rv-print"><a href="{E(extra["print_url"])}" rel="noopener noreferrer" aria-label="{E(name)}">See the printed page</a> (Internet Archive)</p>'
    speaker = f'<p class="rv-speaker" lang="{texts.lang(v["text"])}">{E(extra["speaker"])}</p>' if extra.get('speaker') else ''
    actions = (f'<div class="rv-actions">{C.copy_button(lib, v, "btn btn-text")}</div>') if v['guide_ok'] else ''
    cls = 'rv' + (' rv-care' if hard(v) else '') + (' rv-headed' if v.get('headline') else '')
    # The verse's one-line topic (docs/headlines.tsv) is part of its heading, so a screen reader's list of headings
    # reads as a list of what each verse is about, and the outline gains no headings.
    head = f' <span class="rv-head">{E(v["headline"])}</span>' if v.get('headline') else ''
    # The number is a permanent link for a pointer and the landing place of "Go to verse". It is not a tab
    # stop: in a chapter of 130 verses that is 130 fewer stops between a keyboard reader and the next action.
    return (f'<article class="{cls}" id="{E(anchor)}"><h3 class="rv-num"><a href="#{E(anchor)}" tabindex="-1">{E(v["ref"])}</a>{head}</h3>'
            f'<div class="rv-sa">{speaker}{C.verse_text(v)}</div>'
            f'<div class="rv-en"><p class="rv-meaning">{E(v["en"])}</p>{paintings.figure(depth, paintings.key(v["id"]), "rv-paint")}{caution_note(v, extra)}{links}{check}{actions}</div></article>')


def chapter(site, file):
    lib = site.lib
    ch = chapters.data(lib)[file]
    verses = lib.by_file[file]
    text_id = verses[0]['text']
    t = texts.BY_ID[text_id]
    lang, language = texts.lang(text_id), texts.language(text_id)   # the verses' own language: Sanskrit, or Marathi for the Dasbodh
    path = chapters.path(lib, file)
    depth = path.count('/')
    anchors = [urls.anchor(v) for v in verses]
    if len(set(anchors)) != len(anchors):
        raise BuildError(f'{file}: two verses share an anchor')
    ti = chapters.title(lib, file)
    text_name = lib.nodes['t:' + text_id]['label']
    section = texts.section(text_id)
    section_name = 'Niti' if section == 'niti/' else 'Scriptures'
    care = sum(hard(v) for v in verses)
    record = sum(not v['guide_ok'] for v in verses) - care
    sources = ''.join(f'<p>{C.source_note(site, depth, p)}</p>' for p in ch['intro'])
    extra = (f'<details class="cover-sources"><summary>Sources and numbering of this chapter</summary>{sources}</details>' if sources else '')
    lede = f'{E(ti["place"][0].upper() + ti["place"][1:])}. ' if ti['place'] else ''
    lede += f'{C.count(len(verses), "verse")}.'
    if care:
        lede += f' {care} {"is a hard verse" if care == 1 else "are hard verses"}, shown as the text has {"it" if care == 1 else "them"} under a caution label.'
    if record:
        lede += f' {record} more {"is" if record == 1 else "are"} kept for the record or for private reading, and marked.'
    # Leaf by leaf: the chapter one verse at a time (web/js/byleaf.js). The script shows the two ways in when it is ready.
    by_leaf = ('<p class="cover-actions" data-byleaf-row hidden><button class="btn" type="button" data-byleaf>Read leaf by leaf</button>'
               '<span class="cover-actions-note">One verse at a time, like the leaves of a manuscript.</span></p>')
    by_leaf_tool = '<p class="tools-byleaf" data-byleaf-row hidden><button class="btn btn-quiet" type="button" data-byleaf>Leaf by leaf</button></p>'
    # Listen to the chapter (web/js/listen.js): its verses read one after another; the script shows it once a verse on the
    # page can be listened to. Its words change to "Stop listening" while it plays, with aria-pressed.
    listen_tool = ('<p class="tools-byleaf tools-listen" data-listen-row hidden><button class="btn btn-quiet" type="button" '
                   'data-listen-chapter aria-pressed="false">Listen to the chapter</button></p>')
    extra = by_leaf + extra
    cover = C.cover(site, depth, [(section, section_name), (urls.TEXT_HOME[text_id] + '/', text_name), (path, ti['short'])],
                    E(ti['name']), lede, display=(f'<p class="cover-sa" lang="{lang}" style="--sa:{max(len(w) for w in ti["sa"].split())}">{E(ti["sa"])}</p>'
                             if ti['sa'] else ''), extra=extra, pig=t['pig'],
                    art=paintings.plate(depth, paintings.chapter_key(t['pig'], file)))   # the chapter's painting, beside its title

    order = chapters.files(lib, text_id)
    here = order.index(file)
    pager = []
    for step, word in ((-1, 'Previous'), (1, 'Next')):
        i = here + step
        if 0 <= i < len(order):
            other = chapters.title(lib, order[i])['name']
            pager.append(site.link(depth, chapters.path(lib, order[i]), f'<span class="pager-word">{word}</span><span class="pager-name">{E(other)}</span>',
                                   cls=f'pager-{word.lower()}'))
    # A chapter closes the way a manuscript does: iti, "here it ends", and the count of what was read. The
    # last chapter closes the whole text.
    last = here == len(order) - 1
    ended = f'Here ends {E(ti["name"])}.'
    if last and len(order) > 1:
        whole = sum(len(lib.by_file[f]) for f in order)
        ended += f' With it ends the {E(text_name)}: {C.count(whole, "verse")} in {len(order)} {t.get("unit", "parts")}.'
    colophon = (f'<p class="colophon"><span class="colophon-iti" lang="sa">इति</span> '
                f'<span class="colophon-words">{ended}</span></p>')
    options = ''.join(f'<option value="{E(a)}">{E(v["ref"])}{": " + E(v["headline"]) if v.get("headline") else ""}</option>'
                      for a, v in zip(anchors, verses))
    tools = ('<div class="reader-tools" id="reader-tools">'
             '<fieldset class="seg"><legend>Show</legend><div class="seg-in">'
             '<label><input type="radio" name="show" value="both" checked><span>Both</span></label>'
             f'<label><input type="radio" name="show" value="sa"><span>{language}</span></label>'
             '<label><input type="radio" name="show" value="en"><span>English</span></label></div></fieldset>'
             '<fieldset class="seg"><legend>Text size</legend><div class="seg-in">'
             '<label><input type="radio" name="size" value="1" checked><span>Regular</span></label>'
             '<label><input type="radio" name="size" value="2"><span>Large</span></label>'
             '<label><input type="radio" name="size" value="3"><span>Largest</span></label></div></fieldset>'
             # The script the verses are shown in (web/js/script.js): the stored Devanagari, or the same words in IAST,
             # Telugu or Tamil letters, written in the browser from the stored text. The labels match SCRIPTS there.
             '<p class="jump script-pick"><label for="script">Script</label> <select id="script">'
             '<option value="deva">Devanagari</option><option value="latn">IAST (Latin letters)</option>'
             '<option value="telu">Telugu</option><option value="taml">Tamil</option></select></p>'
             f'<p class="jump"><label for="jump">Go to verse</label> <select id="jump">{options}</select>'
             '<button class="btn btn-quiet" type="button" id="jump-go">Go</button></p>'
             + by_leaf_tool + listen_tool
             # the way on without scrolling a long chapter to its end
             + (f'<p class="tools-next">{site.link(depth, chapters.path(lib, order[here + 1]), "Next: " + E(chapters.title(lib, order[here + 1])["short"]))}</p>'
                if here + 1 < len(order) else '') + '</div>')
    # A number with a plus sign needs a word where it is met, not only on the Sources page.
    extra_ref = next((v['ref'] for v in verses if '+' in v['ref']), None)
    plus = ''
    if extra_ref:
        if text_id not in texts.PLUS_NUMBERS:   # docs/texts.json, plus_numbers
            raise BuildError(f'{file}: a verse number with a plus sign in a text whose numbering note does not explain it')
        after, _, nth = extra_ref.partition('+')
        plus = (f'<p class="reader-note">A number such as {E(extra_ref)} marks an extra verse: number {E(nth)} of the verses the vulgate text has '
                f'after {E(after)}, which the Pune critical edition leaves out of its count.</p>')
    # The names and Sanskrit words this chapter's meanings keep, in one fold above the first verse.
    used = sorted({i for v in verses for i in v['gloss']})
    kinds = {lib.glossary[i]['kind'] for i in used}
    words = ''
    if used:
        what = 'Names and Sanskrit words' if len(kinds) == 2 else 'Names' if kinds == {'name'} else 'Sanskrit words'
        words = (f'<details class="glossary"><summary>{what} in this chapter</summary><dl>'
                 + ''.join(f'<div><dt>{E(lib.glossary[i]["word"])}</dt><dd>{E(lib.glossary[i]["gloss"])}</dd></div>' for i in used)
                 + '</dl></details>')
    # A file may be divided by its own section headings (the Ramayana episodes are): each goes before its first verse.
    sections = sorted(ch['sections'], key=lambda s: s['line'])
    blocks = []
    for v in verses:
        while sections and sections[0]['line'] < v['line']:
            blocks.append(f'<h3 class="rv-section">{E(sections.pop(0)["title"])}</h3>')
        blocks.append(verse_block(site, depth, v, ch['verses'].get(str(v['line']), {})))
    tied = lambda v: bool(lib.out(v['id'], 'teaches') or v['id'] in lib.curated)
    rail = ''.join(f'<a tabindex="-1" href="#{E(a)}" class="tick{" is-tied" if tied(v) else ""}" data-ref="{E(v["ref"])}"></a>'
                   for a, v in zip(anchors, verses))
    wide = ' reader-wide-num' if max(len(v['ref']) for v in verses) > 12 else ''
    place = ti['name'] if ti['name'].startswith(text_name.replace(' selection', '')) else f'{text_name}: {ti["short"]}'
    reader = (f'<section class="reader surface-page{wide}" data-show="both" data-size="1" data-pig="{t["pig"]}" '
              f'data-path="{E(path)}" data-name="{E(place)}" aria-labelledby="text-title">'
              f'<div class="rail" aria-hidden="true"><span class="rail-label">Verses</span>{rail}</div><div class="wrap thread-in">'
              f'<h2 class="vh" id="text-title">The text</h2>{tools}{plus}{words}'
              f'<div class="rvs">{"".join(blocks)}</div>'
              f'{colophon}<nav class="pager" aria-label="Chapters">{"".join(pager)}</nav></div>'
              # On a phone the tools scroll away with the top of the chapter; this brings them back in one tap.
              '<a class="to-tools" href="#reader-tools" hidden>Verse list and text size</a></section>')
    nxt = C.where_next(site, depth, [
        (urls.TEXT_HOME[text_id] + '/', text_name, f'All its {t.get("unit", "parts")}, and how to read its numbering'),
        (section, section_name, 'The other texts on this shelf'),
        ('', 'Ask', 'Say what weighs on you in your own words')])
    # A place that carries brackets of its own follows a comma: brackets inside brackets read badly.
    where = '' if not ti['place'] else f', {ti["place"]}' if '(' in ti['place'] else f' ({ti["place"]})'
    title = ti['name'] if ti['name'].startswith(text_name.replace(' selection', '')) else f'{ti["name"]}, {text_name}'
    told = f'{C.count(len(verses), "verse")} in {language} with a plain English meaning'
    return page(site, path=path, title=[f'{title}: {language} and plain English', title, ti['name'], f'{ti["short"]}, {text_name}'],
                description=[f'{ti["name"]}{where}: {told}, the topics each teaches and how each line was checked.',
                             f'{ti["name"]}: {told}, the topics each teaches and how each line was checked.',
                             f'{ti["name"]}: {told}.', f'{ti["short"]}, {text_name}: {told}.'],
                body=cover + reader + nxt, styles=('cover', 'verse', 'reader', 'byleaf'), scripts=('reader', 'byleaf'), section=section)
