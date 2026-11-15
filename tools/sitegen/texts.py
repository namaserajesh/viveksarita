"""The texts of the library, in one fixed order. A text keeps its place and its pigment everywhere:
on covers, tags and charts. Adding a text is one row here plus its files.

`sa` is the text's own title in Devanagari, copied from where the repo attests it (never typed from
memory); a text without an attested title shows its English name alone.
"""
import collections
import os

TEXTS = [
    {'id': 'Gita', 'pig': 'gita', 'short': 'Gita', 'sa': None, 'attested': None,
     'blurb': 'Krishna and Arjuna on the battlefield: action, duty and a steady mind.'},
    {'id': 'Uddhava', 'pig': 'uddhava', 'short': 'Uddhava Gita', 'sa': 'उद्धवगीता', 'attested': 'scriptures/gita/uddhava-gita/README.md',
     'blurb': 'Krishna’s last teaching, to his friend Uddhava.'},
    {'id': 'Ramayana', 'pig': 'ramayana', 'short': 'Ramayana', 'sa': None, 'attested': None,
     'blurb': 'Four episodes of counsel from Valmiki’s Ramayana.'},
    {'id': 'Vedic', 'pig': 'vedic', 'short': 'Vedic', 'sa': None, 'attested': None,
     'blurb': 'Lines from the Vedas, the Brahmanas and the Upanishads.'},
    {'id': 'Chanakya', 'pig': 'chanakya', 'short': 'Chanakya', 'sa': 'चाणक्यनीतिदर्पणः', 'attested': 'scriptures/niti/chanakya-niti/README.md',
     'blurb': 'Hard-nosed maxims on conduct, learning, money and rule.', 'unit': 'chapters'},
    {'id': 'Vidura', 'pig': 'vidura', 'short': 'Vidura', 'sa': 'विदुरनीतिः', 'attested': 'scriptures/niti/vidura-niti/README.md',
     'blurb': 'Vidura’s night-long counsel to the blind King Dhritarashtra on the eve of the war: Mahabharata 5.33 to 5.40.',
     'unit': 'chapters'},
    {'id': 'Krishna Niti', 'pig': 'krishna', 'short': 'Krishna', 'sa': None, 'attested': None,
     'blurb': 'Krishna’s practical counsel outside the Gita, across five books of the Mahabharata.', 'unit': 'episodes'},
]
BY_ID = {t['id']: t for t in TEXTS}
NITI = ['Chanakya', 'Vidura', 'Krishna Niti']


def check(lib):
    """Stops the build if a Devanagari title is not in the file that is said to attest it."""
    from .model import BuildError
    for t in TEXTS:
        if t['sa'] and t['sa'] not in open(os.path.join(lib.root, t['attested']), encoding='utf-8').read():
            raise BuildError(f"texts.py: {t['sa']} is not in {t['attested']}")
        if f"t:{t['id']}" not in lib.nodes:
            raise BuildError(f"texts.py: unknown text {t['id']}")


def stats(lib):
    """Per text: verses, files, verses fit for guidance, and verses by check status."""
    out = {t['id']: {'verses': 0, 'files': set(), 'guide': 0, 'status': collections.Counter()} for t in TEXTS}
    for v in lib.of_type('verse'):
        s = out[v['text']]
        s['verses'] += 1
        s['files'].add(v['file'])
        s['guide'] += bool(v['guide_ok'])
        s['status'][v['status']] += 1
    return out


def tag(text_id, label=None):
    """A text's name with its pigment beside it. The name is always written; the color only repeats it."""
    t = BY_ID[text_id]
    return f'<span class="text-tag"><span class="pig" data-pig="{t["pig"]}" aria-hidden="true"></span>{label or t["short"]}</span>'
