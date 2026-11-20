"""Small pieces every page shares: the mark, a verse, the check record."""
import json
import re
from html import escape as E

STATUS = {
    'print-checked': 'Text checked in print',
    'witness-checked': 'Text checked',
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


def reference(lib, verse):
    """The citation as a reader would say it: the text's full name and the verse number."""
    if verse['text'] == 'Vedic':
        return verse['label']
    return f"{lib.nodes['t:' + verse['text']]['label']} {verse['ref']}"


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
    is fit for guidance and sets in a few short lines; failing that, the first that is fit at all."""
    fit = [v for v in candidates if v.get('guide_ok')]
    short = [v for v in fit if v['sa'].count('\n') < 4 and len(v['sa']) <= 130 and len(v['en']) <= 180]
    return (short or fit or [None])[0]


def cover_verse(site, depth, v):
    """One line set on a cover as its image: the Sanskrit in the cover's yellow, then where it is from
    and our meaning. Never called for a line unfit for guidance."""
    from . import urls
    if not v.get('guide_ok'):
        raise ValueError(f'{v["id"]} is not fit for guidance and cannot be set on a cover')
    return (f'<figure class="cover-verse">{verse_text(v)}<figcaption>'
            f'{site.link(depth, urls.verse(v), E(reference(site.lib, v)), cls="cover-verse-ref")} '
            f'<span class="cover-verse-en">{E(v["en"])}</span></figcaption></figure>')


def cover(site, depth, trail, title, lede='', *, display='', term='', extra='', pig='', verse=None, cls=''):
    """The band a hub opens on: where you are, the title in very large type, one or two lines of what
    is here. `display` is Sanskrit set as the cover's image (a text's own name); `term` is a Sanskrit word set
    under an English title as its second line (a topic); `verse` is one of the page's own lines, set beside
    the opening lines as the cover's image; `extra` is anything else the cover holds."""
    wear = f' data-pig="{pig}"' if pig else ''
    words = f'<p class="cover-lede">{lede}</p>' if lede else ''
    if verse:
        words = f'<div class="cover-main">{words}{cover_verse(site, depth, verse)}</div>'
    return (f'<section class="cover surface-cover{" " + cls if cls else ""}" id="top"{wear}><div class="wrap thread-in cover-in">{crumbs(site, depth, trail)}'
            f'<div class="cover-head">{display}<h1 class="cover-title knot{" cover-title-long" if len(re.sub("<[^>]+>", "", title)) > 22 else ""}">{title}</h1>{term}</div>'
            f'{words}{extra}</div></section>')


def band(title, body, *, ident, cls='', note=''):
    """One section of a page on paper, tied to the thread by a knot at its heading."""
    return (f'<section class="band surface-page {cls}" aria-labelledby="{ident}"><div class="wrap thread-in">'
            f'<h2 class="band-title knot" id="{ident}">{title}</h2>' + (f'<p class="band-note">{note}</p>' if note else '')
            + f'{body}</div></section>')


def where_next(site, depth, links):
    """Three ways on from this page, so no page is a dead end. `links` is (path, label, what it is)."""
    items = ''.join('<li>' + site.link(depth, p, f'<span class="next-name">{E(label)}</span><span class="next-what">{E(what)}</span>') + '</li>'
                    for p, label, what in links)
    return band('Where next', f'<ul class="next">{items}</ul>', ident='where-next', cls='band-next')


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
    return (f'<button class="{cls} copy-quote" type="button" data-quote="{E(quote_text(lib, v))}">Copy as a quote</button>'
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


def quote(site, depth, v, i=0):
    """A line quoted inside an answer, the same shape the Ask answer builds in the browser: who says it,
    its meaning in plain words, the Sanskrit beside it, and what can be done with it. `i` is its place
    among the quotes, which sets the words that lead it in. Never called for a line unfit for guidance."""
    from . import texts, urls
    lib = site.lib
    if not v.get('guide_ok'):
        raise ValueError(f'{v["id"]} is not fit for guidance and cannot be quoted in an answer')
    t = texts.BY_ID[v['text']]
    return (f'<figure class="quote"><figcaption class="quote-by">{"And " if i > 1 else ""}<span class="pig" data-pig="{t["pig"]}" aria-hidden="true"></span>'
            f'{site.link(depth, urls.verse(v), E(reference(lib, v)))}{SAYS[min(i, 2)]}</figcaption>'
            f'<blockquote class="quote-en">“{E(v["en"])}”</blockquote>{gloss(lib, v)}{verse_text(v)}'
            # the record sits in the row of actions, ahead of the place where "Copied" is announced
            + '<div class="leaf-actions">' + copy_button(lib, v, 'btn btn-text').replace(
                '<span class="copy-status">', site.link(depth, 'about/how-lines-are-checked/', E(STATUS[v['status']]), cls='quote-record') + '<span class="copy-status">')
            + '</div></figure>')


def step(node):
    """The one thing to do, set apart as the close of an answer."""
    return (f'<div class="answer-step"><p class="counsel-step"><span class="counsel-step-label">{STEP}</span> '
            f'{E(node["counsel_parts"][1])}</p></div>')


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


def leaf(site, depth, v, *, why='', small=False):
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
            f'{verse_text(v)}<p class="leaf-en">{E(v["en"])}</p>{gloss(lib, v)}'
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


def inline(text):
    """A source paragraph for the page: escaped, with the files' own `code` and **bold** marks turned
    into plain emphasis. Nothing else in the text is touched."""
    s = E(text)
    s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)
    s = re.sub(r'(?<!\*)\*([^*]+)\*(?!\*)', r'<i>\1</i>', s)
    return re.sub(r'`([^`]+)`', r'\1', s)
