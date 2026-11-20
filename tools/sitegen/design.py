"""Design choices that are still open, and the panel that lets them be judged on the real pages.

A build made with `--design` writes, for each open choice, the version the site has now ("live")
and the new one ("upgraded") side by side in the page, and adds a floating panel that switches
between them. It is for looking, never for publishing: an ordinary build writes the upgraded
version alone and knows nothing of the panel. When a choice is settled its row leaves CHOICES, and
the version that lost leaves the code.

A piece of a page is marked with one attribute: `data-up="key"` on the upgraded piece, and
`data-was="key"` on the live piece it replaces. The panel's stylesheet hides one or the other.
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))

# key, the name on the panel, where the block is (a selector the panel scrolls to), a page that has it, what the upgrade is.
CHOICES = [
    ('cover', 'Cover verse', '.cover-verse, .cover-main', 'life/mind/fear-and-failure/',
     'A theme, a topic and an area of life each open with one of their own lines set on the cover.'),
    ('missing', 'Missing page', '.cover-missing, [data-was="missing"]', '404.html',
     'The not-found page says it in the library’s voice, quotes the Gita on what is and what is not, and has a search box.'),
    ('colophon', 'Chapter close', '.colophon, .pager', 'scriptures/gita/18/',
     'A chapter ends the way a manuscript does: iti, here it ends; a text’s last chapter closes the whole text with its count.'),
    ('picture', 'Line as a picture', '.leaf-pic, .leaf-actions', 'life/mind/fear-and-failure/',
     'Every verse can be made into a picture to share: the cover’s ink, the thread, the Sanskrit and its meaning.'),
    ('empty', 'Empty states', '.kept-start, .search-none, #kept-status', 'life/kept/',
     'Saved lines with nothing saved offers a first line to keep; a search with no result offers topics to open.'),
    ('top', 'Back to the top', '.to-top', 'scriptures/gita/2/',
     'On a long page a knot on a thread waits at the corner and takes the reader back to the top.'),
]
KEYS = [c[0] for c in CHOICES]


def pick(site, key, was, up):
    """The piece of a page for one open choice: the upgraded version, and in a design build the live
    one beside it. Either may be empty."""
    if key not in KEYS:
        raise ValueError(f'design: {key!r} is not an open choice')
    if not site.design:
        return up
    return tag(was, 'data-was', key) + tag(up, 'data-up', key)


def tag(html, attr, key):
    """The same markup with one attribute added to its first element."""
    if not html:
        return ''
    out, n = re.subn(r'^<([a-z][a-z0-9]*)', rf'<\1 {attr}="{key}"', html, count=1)
    if not n:
        raise ValueError(f'design: a piece for {key!r} does not start with an element: {html[:60]!r}')
    return out


def rules():
    """The lines of style that show one version of each open choice and hide the other."""
    out = []
    for key in KEYS:
        out.append(f'html[data-live~="{key}"] [data-up="{key}"], html:not([data-live~="{key}"]) [data-was="{key}"] {{ display: none !important; }}')
    return '\n'.join(out) + '\n'


def files(stamp):
    """What a design build adds to the site: the panel's script and stylesheet."""
    read = lambda name: open(os.path.join(HERE, 'design', name), encoding='utf-8').read()
    rows = ',\n'.join('  ' + json.dumps({'key': key, 'name': name, 'at': at, 'page': where, 'what': what}, ensure_ascii=False)
                      for key, name, at, where, what in CHOICES)
    js = read('panel.js').replace('/*CHOICES*/', rows).replace('/*STAMP*/', stamp)
    return {'assets/design/panel.js': js, 'assets/design/panel.css': rules() + read('panel.css')}


def head(up):
    """What a design build adds to every page's head. The small script runs before the first paint, so
    a page never flashes the version that was switched off."""
    boot = ("<script>try{var l=localStorage.getItem('design-live');if(l)document.documentElement.dataset.live=l}catch(e){}"
            "document.documentElement.dataset.design=''</script>")
    return f'<link rel="stylesheet" href="{up}assets/design/panel.css">{boot}'


def foot(up):
    """The panel itself, loaded after the page's own scripts."""
    return f'<script type="module" src="{up}assets/design/panel.js"></script>'
