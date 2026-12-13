"""Small pieces every page shares: the mark, a verse, the check record."""
import json
import re
from html import escape as E

STATUS = {
    'print-checked': 'Checked against a printed edition',
    'witness-checked': 'Checked against a second source',
    'single-source': 'One source only',
    'doubtful': 'Reading in doubt',
}

# The mark: one node on a thread. It is the string hole of a manuscript leaf and a node on a graph edge.
MARK = ('<svg class="mark" viewBox="0 0 36 24" width="36" height="24" aria-hidden="true">'
        '<path class="mark-thread" d="M1 12h34"/><circle class="mark-node" cx="18" cy="12" r="6"/></svg>')

CHEVRON = '<svg viewBox="0 0 12 12" width="12" height="12" aria-hidden="true"><path d="M2.5 4.5 6 8l3.5-3.5" fill="none" stroke="currentColor" stroke-width="1.6"/></svg>'
SEARCH = ('<svg viewBox="0 0 20 20" width="20" height="20" aria-hidden="true"><circle cx="8.5" cy="8.5" r="5.5" fill="none" stroke="currentColor" '
          'stroke-width="1.6"/><path d="m13 13 4.5 4.5" fill="none" stroke="currentColor" stroke-width="1.6"/></svg>')
MENU = '<svg viewBox="0 0 20 20" width="20" height="20" aria-hidden="true"><path d="M2 6h16M2 14h16" fill="none" stroke="currentColor" stroke-width="1.6"/></svg>'
# The theme button's two signs: the sun shows while the page is light, the moon while it is dark (chrome.css).
SUN = ('<svg class="ic-sun" viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round">'
       '<circle cx="12" cy="12" r="4"/><path d="M12 2.5v2M12 19.5v2M4.6 4.6l1.4 1.4M18 18l1.4 1.4M2.5 12h2M19.5 12h2M4.6 19.4 6 18M18 6l1.4-1.4"/></g></svg>')
MOON = ('<svg class="ic-moon" viewBox="0 0 24 24" width="20" height="20" aria-hidden="true">'
        '<path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5Z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/></svg>')
CLOSE = '<svg viewBox="0 0 20 20" width="20" height="20" aria-hidden="true"><path d="m4 4 12 12M16 4 4 16" fill="none" stroke="currentColor" stroke-width="1.6"/></svg>'


def count(n, word):
    """'1 line', '26 lines', '1,040 verses'."""
    return f'{n:,} {word}' + ('' if n == 1 else 's')


def sanskrit(text, cls='sa', lang='sa'):
    """A verse as stored, one line per stored line. The dandas are wrapped so they can be set in
    red, as a scribe rubricates them; no character is added, dropped or changed. `lang` is the verse's
    language tag ('mr' for the Marathi Dasbodh); the class stays `sa`, which styles any verse text."""
    lines = []
    for line in text.split('\n'):
        marked = re.sub(r'( ?(?:॥|।))', r'<span class="danda">\1</span>', E(line))   # the space before a danda goes with it, so it never starts a line
        lines.append(f'<span class="sa-line">{marked}</span>')
    return f'<p class="{cls}" lang="{lang}">{"".join(lines)}</p>'


def verse_text(v, cls='sa'):
    """A verse node's own text, marked with its text's language."""
    from . import texts
    return sanskrit(v['sa'], cls, texts.lang(v['text']))


def sanskrit_inline(text):
    """Sanskrit inside a line of its own: the stored words with the dandas rubricated."""
    return re.sub(r'( ?(?:॥|।))', r'<span class="danda">\1</span>', E(' '.join(text.split('\n'))))


def cite_name(lib, text_id):
    """A text's name in a citation: its title without "selection" ("Yoga Vasistha", not "Yoga Vasistha selection").
    The one place this is decided: reference(), the pictures' paintings (covers.picture_map) and the Wisdom Map
    (pages_graph, graph.js) all cite through it, so a picture's painting still finds its line."""
    return lib.nodes['t:' + text_id]['label'].removesuffix(' selection')


def reference(lib, verse):
    """The citation as a reader would say it: the text's name and the verse number. A text the library holds only in
    part keeps "selection" in its title (its own page, "At a glance"), never in a citation: "Yoga Vasistha 2.6.4", as a
    reader would cite it (design review 2026-12-12, fixed on Rajesh Namase's word the same day: "fix both")."""
    from . import texts
    if verse['text'] in texts.HEADED:   # a line keyed by its full heading already names its text
        return verse['label']
    return f"{cite_name(lib, verse['text'])} {verse['ref']}"


def quote_text(lib, verse):
    """The library's citing format: the reference, the Sanskrit as given, our meaning in brackets."""
    sa = ' '.join(verse['sa'].split('\n'))
    return f'{reference(lib, verse)}: "{sa}" ({verse["en"]})'


# ------------------------------------------------------------------ page furniture

def crumbs(site, depth, trail):
    """Where this page sits. `trail` is (path, label) pairs from the section down; the page itself is last."""
    items = ['<li>' + site.link(depth, '', 'Home') + '</li>']
    for path, label in trail[:-1]:
        items.append('<li>' + site.link(depth, path, E(label)) + '</li>')
    items.append(f'<li aria-current="page">{E(trail[-1][1])}</li>')
    data = ''
    if site.base and site.built(trail[-1][0]):
        # The same trail as data, for a search engine to show in place of the bare address.
        steps = [('', 'Home')] + [(p, label) for p, label in trail]
        ld = {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': i, 'name': label, 'item': site.url(p)} for i, (p, label) in enumerate(steps, 1)]}
        data = '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + '</script>'
    return f'<nav class="crumbs" aria-label="You are here"><ol>{"".join(items)}</ol></nav>{data}'


def emblem(candidates):
    """The line a cover carries, from the lines its page already gives, in their order: the first that
    is fit for guidance and sets in a few short lines; failing that, the first that is fit at all. A line under a
    caution label is never a cover, even where its caution keeps it fit for guidance (a devotional or private
    line): the cover sets a line apart from its context, which a caution asks the reader to keep."""
    fit = [v for v in candidates if v.get('guide_ok') and not v.get('flag')]
    short = [v for v in fit if v['sa'].count('\n') < 4 and len(v['sa']) <= 130 and len(v['en']) <= 180]
    return (short or fit or [None])[0]


def cover_verse(site, depth, v):
    """One line set in a hub's opening band as a card on the deep pigment of its own text, in the manner of
    today's card on the home page, smaller: the reference as a chip, our meaning as the headline, the Sanskrit
    in the cover's yellow. Never called for a line unfit for guidance."""
    from . import texts, urls
    if not v.get('guide_ok'):
        raise ValueError(f'{v["id"]} is not fit for guidance and cannot be set on a cover')
    return (f'<figure class="cover-card surface-pig" data-pig="{texts.BY_ID[v["text"]]["pig"]}">'
            f'<p class="verse-ref">{site.link(depth, urls.verse(v), E(reference(site.lib, v)))}</p>'
            f'<blockquote class="cover-card-en">{E(v["en"])}</blockquote>{verse_text(v)}</figure>')


def cover(site, depth, trail, title, lede='', *, display='', term='', extra='', pig='', verse=None, cls='', art=''):
    """The band a page opens on: where you are, the title in very large type, one or two lines of what is
    here. A hub's band is paper, like the home page's hero (Rajesh Namase, 2026-11-20). A text's own pages
    (`pig` given) open on the deep pigment of that text instead, the one binding left on an inner page:
    `art` is the text's drawn figure (covers.py), set beside the words. `display` is Sanskrit or a mark set
    above the title (a text's or a chapter's own name, an area's mark); `term` is a Sanskrit word set under an
    English title as its second line; `verse` is one of the page's own lines, set as a card beside the opening
    lines; `extra` is anything else the band holds."""
    words = f'<p class="cover-lede">{lede}</p>' if lede else ''
    long = ' cover-title-long' if len(re.sub('<[^>]+>', '', title)) > 22 else ''
    head = f'<div class="cover-head">{display}<h1 class="cover-title knot{long}">{title}</h1>{term}</div>'
    if pig:
        surface, wear = 'cover-book surface-pig', f' data-pig="{pig}"'
        # A painting is a picture with words of its own (its alt); a drawing made of counts is decoration.
        painted = art.startswith('<img')
        art = (f'<div class="cover-art{" cover-plate" if painted else ""}"{"" if painted else " aria-hidden=" + chr(34) + "true" + chr(34)}>{art}</div>') if art else ''
        main = f'<div class="cover-book-main{" has-art" if art else ""}"><div class="cover-words">{head}{words}{extra}</div>{art}</div>'
    else:
        surface, wear = 'surface-page', ''
        if verse:
            main = f'{head}<div class="cover-main"><div class="cover-words">{words}{extra}</div>{cover_verse(site, depth, verse)}</div>'
        else:
            main = f'{head}{words}{extra}'
    return (f'<section class="cover {surface}{" " + cls if cls else ""}" id="top"{wear}><div class="wrap thread-in cover-in">'
            f'{crumbs(site, depth, trail)}{main}</div></section>')


def band(title, body, *, ident, cls='', note='', surface='page'):
    """One section of a page, tied to the thread by a knot at its heading: on paper, or (`surface` 'cover')
    on the night band that holds a shelf of texts, as on the home page."""
    return (f'<section class="band surface-{surface} {cls}" aria-labelledby="{ident}"><div class="wrap thread-in">'
            f'<h2 class="band-title knot" id="{ident}">{title}</h2>' + (f'<p class="band-note">{note}</p>' if note else '')
            + f'{body}</div></section>')


def where_next(site, depth, links):
    """Three ways on from this page, so no page is a dead end, as three tiles. `links` is (path, label, what it is)."""
    items = ''.join('<li>' + site.link(depth, p, f'<span class="next-name">{E(label)}{ARROW}</span><span class="next-what">{E(what)}</span>',
                                       cls='next-tile') + '</li>'
                    for p, label, what in links)
    return band('Where next', f'<ul class="next">{items}</ul>', ident='where-next', cls='band-next')


def ui(path, cls='ui-ic'):
    """A small interface sign on a 24 grid, in the line weight of the marks. Each sits beside words or inside
    a control that has its own name, so each is hidden from a screen reader."""
    return f'<svg class="{cls}" viewBox="0 0 24 24" width="24" height="24" aria-hidden="true" focusable="false">{path}</svg>'


ARROW = ui('<path d="M5 12h14M13 6l6 6-6 6"/>')


def ticks(n, most):
    """One tick per situation, on one scale for every tile of a row, so the strips compare at a glance. The
    count is written beside the strip in words; the strip only repeats it."""
    step = 270 / most
    out = ''.join(f'<line class="{"on" if i < n else "off"}" x1="{i * step + 1:.1f}" x2="{i * step + 1:.1f}" '
                  f'y1="{3 if i < n else 6}" y2="{15 if i < n else 12}"/>' for i in range(most))
    return f'<svg class="ticks" viewBox="0 0 272 18" width="272" height="18" preserveAspectRatio="none" aria-hidden="true" focusable="false">{out}</svg>'


def tile(site, depth, path, name, blurb='', *, mark='', strip='', counts=(), sa='', heading='h3'):
    """A tile, as the home page sets the areas of life: a mark, the name (the whole tile is its link), what it
    holds, a strip that repeats a count, and the counts in words. `counts` is a list of HTML snippets."""
    term = f'<span class="tile-sa" lang="sa">{E(sa)}</span>' if sa else ''
    foot = (f'<p class="tile-counts">{"".join(f"<span>{c}</span>" for c in counts)}</p>') if counts else ''
    return (f'<li class="tile">{mark}<{heading}>{site.link(depth, path, name + ARROW)}</{heading}>{term}'
            + (f'<p class="tile-blurb">{blurb}</p>' if blurb else '') + f'{strip}{foot}</li>')


# ------------------------------------------------------------------ a verse on a leaf

def record(site, depth, v):
    """How the line was checked, in words, linked to the page that explains each status."""
    out = site.link(depth, 'about/how-lines-are-checked/', E(STATUS[v['status']]))
    if v.get('group_ok'):
        out += ' <span class="sep" aria-hidden="true">·</span> ' + site.link(depth, 'life/quoting-a-line/', 'Fine to forward')
    return out


def copy_button(lib, v, cls='btn btn-quiet'):
    from . import urls
    # "Save" lists the line on the reader's own device (the Saved lines page); the site script fills in its state.
    # data-forward marks a line fine to forward to a group: only such a line is offered to send on WhatsApp.
    forward = ' data-forward' if v.get('group_ok') else ''
    return (f'<button class="{cls} copy-quote" type="button" data-quote="{E(quote_text(lib, v))}"{forward}>Copy as a quote</button>'
            f'<button class="{cls} keep-line" type="button" data-u="{E(urls.verse(v))}" aria-pressed="false">Save</button>'
            '<span class="copy-status"></span>')


def gloss(lib, v, limit=3):
    """A quiet line under a meaning for the names and Sanskrit words it keeps: a reader new to the texts
    cannot know that Partha is Arjuna. A card shows a few; the reader lists a chapter's in one place."""
    items = [lib.glossary[i] for i in v['gloss'][:limit]]
    if not items:
        return ''
    return '<p class="gloss">' + '; '.join(f'<b>{E(g["word"])}</b>: {E(g["gloss"])}' for g in items) + '</p>'


STEP = 'A step to take'


def counsel(node, cls=''):
    """Advice in its two parts, the same wherever it appears: the reading of the situation, then the one
    step to take, set apart under its own label."""
    lead, step = node['counsel_parts']
    return (f'<div class="counsel{" " + cls if cls else ""}"><p class="counsel-lead">{E(lead)}</p>'
            f'<p class="counsel-step"><span class="counsel-step-label">{STEP}</span> {E(step)}</p></div>')


SAYS = (' puts it this way:', ' adds:', ':')


def tail(text):
    """A meaning closed by its quote mark, the last word and the mark joined by a word joiner (U+2060), so the mark
    never wraps alone onto a line of its own, while a long last word can still break at 200% text on a phone
    (a nowrap span ran it off the screen: design review 2026-12-12)."""
    return E(text) + '\u2060”'


def quote(site, depth, v, i=0, quiet=False):
    """A line quoted inside an answer, the same shape the Ask answer builds in the browser: who says it,
    its meaning in plain words, the Sanskrit beside it, and what can be done with it. `i` is its place
    among the quotes, which sets the words that lead it in. Never called for a line unfit for guidance."""
    from . import texts, urls, voices
    lib = site.lib
    if not v.get('guide_ok'):
        raise ValueError(f'{v["id"]} is not fit for guidance and cannot be quoted in an answer')
    t = texts.BY_ID[v['text']]
    said = voices.who(lib, v)   # who says it, and to whom (docs/voices.tsv); '' for a text with no speakers
    said = f'<span class="quote-who">{E(said)}</span>' if said else ''
    return (f'<figure class="quote"><figcaption class="quote-by">{"And " if i > 1 else ""}<span class="pig" data-pig="{t["pig"]}" aria-hidden="true"></span>'
            f'{site.link(depth, urls.verse(v), E(reference(lib, v)))}{SAYS[min(i, 2)]}{said}</figcaption>'
            f'<blockquote class="quote-en">“{tail(v["en"])}</blockquote>{gloss(lib, v)}{verse_text(v)}'
            # the record sits in the row of actions, ahead of the place where "Copied" is announced
            + actions(site, depth, v, quiet) + '</figure>')


def actions(site, depth, v, quiet=False):
    """A quoted line's record and its two actions. `quiet` (a reading band that quotes many lines) folds the
    actions behind one small control, so they do not break the prose at every quote (design review Q3)."""
    record = site.link(depth, 'about/how-lines-are-checked/', E(STATUS[v['status']]), cls='quote-record')
    if quiet:
        # The record is how the line was checked, not something to do with it: it stands in the open under the
        # quote, and the fold holds only the actions (design review 2026-12-12). Without the script the fold has
        # nothing to offer, so base.css hides it.
        return (f'<p class="quote-rec">{record}</p><details class="quote-more"><summary>Copy, save or share</summary>'
                f'<div class="leaf-actions">{copy_button(site.lib, v, "btn btn-text")}</div></details>')
    return ('<div class="leaf-actions">' + copy_button(site.lib, v, 'btn btn-text').replace(
        '<span class="copy-status">', record + '<span class="copy-status">') + '</div>')


# The course of action an answer closes on (Rajesh Namase, 2026-11-20): the step the advice ends on, then the
# two from docs/next.tsv. web/js/answer.js writes the same words and the same markup.
COURSE = 'What to do next'
WHEN = ('Today', 'This week', 'If it keeps coming back')
LONGER = 'The longer answer'


def step(node, heading='h3'):
    """The close of an answer, on the night card. An item with next steps gets its course of three under one
    heading, as an ordered list tied down the card by the thread's rings; one without keeps its one step.
    The list says role="list" because base.css takes its markers off, and Safari then stops announcing a list."""
    if not node['next']:
        return (f'<div class="answer-step"><p class="counsel-step"><span class="counsel-step-label">{STEP}</span> '
                f'{E(node["counsel_parts"][1])}</p></div>')
    steps = ''.join(f'<li><span class="course-when">{when}</span> <span class="course-do">{E(text)}</span></li>'
                    for when, text in zip(WHEN, (node['counsel_parts'][1], *node['next'])))
    return (f'<div class="answer-step answer-course"><{heading} class="course-title">{COURSE}</{heading}>'
            f'<ol class="course" role="list">{steps}</ol></div>')


def explain(node, heading='h3'):
    """The longer answer, whole, under its plain heading (a topic page, which has one)."""
    if not node['explain']:
        return ''
    return (f'<div class="answer-longer"><{heading} class="longer-title">{LONGER}</{heading}>'
            + ''.join(f'<p class="answer-explain">{E(p)}</p>' for p in node['explain']) + '</div>')


def explain_fold(node):
    """The longer answer where a page holds many answers (a theme page): its first paragraph in place, so the
    reason behind the advice is read without a click (issue #156 item A, Rajesh Namase, 2026-12-11), and the rest
    behind a disclosure, closed by default, so the page stays one that can be scanned. A real details element:
    it opens without script."""
    if not node['explain']:
        return ''
    first, *rest = node['explain']
    more = ('<details class="longer-fold"><summary>Read the rest of the answer</summary>'
            + ''.join(f'<p class="answer-explain">{E(p)}</p>' for p in rest) + '</details>') if rest else ''
    return f'<div class="answer-longer"><p class="answer-explain">{E(first)}</p>{more}</div>'


def example(node):
    """The situation's imagined scene (docs/examples.tsv, issue #156 item F), labeled as imagined so no reader takes
    it for a real person or a report."""
    if not node.get('example'):
        return ''
    return ('<div class="for-example" role="note" aria-label="For example, an imagined scene"><p class="for-example-h">For example</p>'
            f'<p class="answer-explain">{E(node["example"])}</p>'
            '<p class="for-example-note">An imagined scene, to show the idea; the people in it are not real.</p></div>')


def source(site, depth, v, first=True):
    """A verse as the source of the advice above it: where it is from, our meaning, then the Sanskrit in a
    quieter size, the record, and what can be done with it. Never called for a line unfit for guidance."""
    from . import texts, urls
    lib = site.lib
    if not v.get('guide_ok'):
        raise ValueError(f'{v["id"]} is not fit for guidance and cannot stand behind advice')
    t = texts.BY_ID[v['text']]
    return (f'<div class="advice-source"><p class="advice-from">{"This comes from" if first else "And from"} '
            f'<span class="pig" data-pig="{t["pig"]}" aria-hidden="true"></span>{site.link(depth, urls.verse(v), E(reference(lib, v)))}:</p>'
            f'<p class="advice-en">“{E(v["en"])}”</p>{gloss(lib, v)}{verse_text(v)}'
            f'<p class="leaf-record">{record(site, depth, v)}</p>'
            f'<div class="leaf-actions">{copy_button(lib, v, "btn btn-text")}</div></div>')


def leaf(site, depth, v, *, why='', small=False, meaning_first=False):
    """A verse as a guidance surface shows it: reference, Sanskrit, our meaning, why it is here, the
    record, and the two things to do with it. Never called for a line unfit for guidance."""
    from . import texts, urls
    lib = site.lib
    if not v.get('guide_ok'):
        raise ValueError(f'{v["id"]} is not fit for guidance and cannot be shown on a leaf')
    t = texts.BY_ID[v['text']]
    return (f'<article class="leaf{" leaf-small" if small else ""}">'
            f'<p class="leaf-ref"><span class="pig" data-pig="{t["pig"]}" aria-hidden="true"></span>'
            f'{site.link(depth, urls.verse(v), E(reference(lib, v)))}</p>'
            # `meaning_first` (an area hub, read by newcomers): our meaning leads and the original follows in the
            # quiet box, as an answer quotes a line (design review Q2); elsewhere the original leads, as on a leaf.
            + (f'<p class="leaf-en">{deva_lang(E(v["en"]), texts.lang(v["text"]))}</p>{gloss(lib, v)}{verse_text(v, "sa sa-quiet")}' if meaning_first
               else f'{verse_text(v)}<p class="leaf-en">{deva_lang(E(v["en"]), texts.lang(v["text"]))}</p>{gloss(lib, v)}')
            + (f'<p class="leaf-why">{why}</p>' if why else '') +
            f'<p class="leaf-record">{record(site, depth, v)}</p>'
            f'<div class="leaf-actions">'
            + ('' if small else site.link(depth, urls.verse(v), 'Read it in its chapter', cls='btn btn-quiet'))   # the reference is already that link
            + f'{copy_button(lib, v, "btn btn-text" if small else "btn btn-quiet")}</div></article>')


def source_note(site, depth, text):
    """A source paragraph from a text's own file, for a reader who has never seen the repository: its
    pointers to README.md become a link to the page that explains the checking, and the archive known
    only by its initials is named once."""
    how = site.link(depth, 'about/how-lines-are-checked/', 'How lines are checked')
    s = inline(text)
    s = re.sub(r'revisions?(?: listed)? in README\.md', 'revision numbers kept in the library’s records', s)
    s = s.replace('as described in README.md', f'as described under {how}').replace('(see README.md)', f'(see {how})').replace(' named in README.md', '')
    if 'README' in s:
        raise ValueError(f'a source note points at README.md in a form the site does not know how to say: {text!r}')
    return s.replace('GRETIL', 'GRETIL (the Göttingen archive of Sanskrit e-texts)', 1)


# A verse's check note names its sources one after another: the base print, a second print, the witnesses, where
# the meaning was compared. Run together they made a block of up to 2,000 characters; each source now starts its own
# item (Rajesh Namase, 2026-12-03: "For such longer texts throughout the site, do proper formatting").
NOTE_LABEL = re.compile(r"(?:[A-Z]|\d{4}\b)[^:;()]{0,48}?: ")   # "Second print: ", "1905 print: "; never a page number
NOTE_SOURCE = re.compile(r"(?:[A-Z]|\d{4}\b)")
NOTE_ABBREV = re.compile(r"(?:\b(?:p|pp|vol|vols|ed|eds|no|nos|cf|ca|c|vs|rev|ser|fol|ff)|\b[A-Z])$")   # "p. 269", "B. D. Basu"
NOTE_LONG = 380   # characters past which a '; ' before a capital or a year also starts a new source


def note_parts(text):
    """A check note cut into its sources, never inside brackets: at '; ' or '. ' where the next part opens with a short
    label and a colon, and, in a long note, also at '; ' where it opens with a capital or a year (the readings a
    source lists are joined by '; ' too, but open with a small letter or Devanagari)."""
    parts, depth, start, i = [], 0, 0, 0
    while i < len(text):
        ch = text[i]
        if ch in '([':
            depth += 1
        elif ch in ')]':
            depth = max(0, depth - 1)
        elif depth == 0 and text.startswith(('; ', '. '), i):
            label = NOTE_LABEL.match(text, i + 2) and not (ch == '.' and NOTE_ABBREV.search(text[start:i]))
            if label or (ch == ';' and len(text) > NOTE_LONG and NOTE_SOURCE.match(text, i + 2)):
                parts.append(text[start:i + (1 if ch == '.' else 0)].strip())
                start = i = i + 2
                continue
        i += 1
    parts.append(text[start:].strip())
    return [x for x in parts if x]


def note_html(text, lang='sa'):
    """A check note for the page: one paragraph, two paragraphs, or a list when it names three sources or more.
    `lang` is the language of the text the note is about, so its Devanagari words are marked as that language."""
    parts = [deva_lang(inline(x[0].upper() + x[1:]), lang) for x in note_parts(text)]   # a note is English; its Devanagari is marked
    if len(parts) >= 3:
        return '<ul class="note-list">' + ''.join(f'<li>{x}</li>' for x in parts) + '</ul>'
    return ''.join(f'<p>{x}</p>' for x in parts)


def inline(text):
    """A source paragraph for the page: escaped, with the files' own `code` and **bold** marks turned
    into plain emphasis. Nothing else in the text is touched."""
    s = E(text)
    s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)
    s = re.sub(r'(?<!\*)\*([^*]+)\*(?!\*)', r'<i>\1</i>', s)
    return re.sub(r'`([^`]+)`', r'\1', s)


DEVA_RUN = re.compile('[\u0900-\u097F\u1CD0-\u1CFF\uA8E0-\uA8FF]+(?:[ \u200C\u200D]+[\u0900-\u097F\u1CD0-\u1CFF\uA8E0-\uA8FF]+)*')


def deva_lang(html, lang='sa'):
    """Devanagari words inside English text, each run wrapped in a span that names its language, so a screen reader
    reads them with a voice for that script and not the English one (WCAG 3.1.2). Only text between tags is touched."""
    return ''.join(part if part.startswith('<') else DEVA_RUN.sub(lambda m: f'<span lang="{lang}">{m.group(0)}</span>', part)
                   for part in re.split(r'(<[^>]+>)', html))
