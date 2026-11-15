"""Small pieces every page shares: the mark, a verse, the check record."""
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
CLOSE = '<svg viewBox="0 0 20 20" width="20" height="20" aria-hidden="true"><path d="m4 4 12 12M16 4 4 16" fill="none" stroke="currentColor" stroke-width="1.6"/></svg>'


def sanskrit(text, cls='sa'):
    """A verse as stored, one line per stored line. The dandas are wrapped so they can be set in
    red, as a scribe rubricates them; no character is added, dropped or changed."""
    lines = []
    for line in text.split('\n'):
        marked = re.sub(r'(॥|।)', r'<span class="danda">\1</span>', E(line))
        lines.append(f'<span class="sa-line">{marked}</span>')
    return f'<p class="{cls}" lang="sa">{"".join(lines)}</p>'


def reference(lib, verse):
    """The citation as a reader would say it: the text's full name and the verse number."""
    if verse['text'] == 'Vedic':
        return verse['label']
    return f"{lib.nodes['t:' + verse['text']]['label']} {verse['ref']}"


def quote_text(lib, verse):
    """The library's citing format: the reference, the Sanskrit as given, our meaning in brackets."""
    sa = ' '.join(verse['sa'].split('\n'))
    return f'{reference(lib, verse)}: "{sa}" ({verse["en"]})'
