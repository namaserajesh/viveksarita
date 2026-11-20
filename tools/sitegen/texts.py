"""The texts of the library, in one fixed order. A text keeps its place and its pigment everywhere:
on covers, tags and charts. Adding a text is one row here plus its files.

`sa` is the text's own title in Devanagari, copied from where the repo attests it (never typed from
memory); a text without an attested title shows its English name alone.

`lang` is the language its verses and title are written in, as an HTML language tag: 'sa' (Sanskrit) unless the
row says otherwise. The Dasbodh is Marathi ('mr'), added 2026-11-20; the site marks its text lang="mr".
"""
import collections
import os

TEXTS = [
    {'numbering': 'Verse numbers follow the Gita Press, Gorakhpur count: 2.47 is chapter 2, verse 47.',
     'id': 'Gita', 'pig': 'gita', 'short': 'Gita', 'sa': None, 'attested': None,
     'blurb': 'Krishna and Arjuna on the battlefield: action, duty and a steady mind.', 'unit': 'chapters'},
    {'numbering': 'Cited as the Bhagavata Purana: 11.23.42 is book 11, chapter 23, verse 42. Numbers follow the Sanskrit Wikisource chapter pages.',
     'id': 'Uddhava', 'pig': 'uddhava', 'short': 'Uddhava Gita', 'sa': 'उद्धवगीता', 'attested': 'scriptures/gita/uddhava-gita/README.md',
     'blurb': 'Krishna’s last teaching, to his friend Uddhava: Bhagavata Purana, book 11, chapters 6 to 29.', 'unit': 'chapters'},
    {'numbering': 'Numbers are the vulgate’s book, canto and verse, as on Sanskrit Wikisource; the Baroda critical edition’s numbers are given beside them.',
     'id': 'Ramayana', 'pig': 'ramayana', 'short': 'Ramayana', 'sa': None, 'attested': None,
     'blurb': 'Episodes of counsel from Valmiki’s Ramayana.', 'unit': 'episodes'},
    {'numbering': 'Each line is cited by its own text and its standard number.',
     'id': 'Vedic', 'pig': 'vedic', 'short': 'Vedic', 'sa': None, 'attested': None,
     'blurb': 'Lines from the Vedas, a Brahmana and the Upanishads.', 'unit': 'collections'},
    {'numbering': 'Verse numbers follow the Sanskrit Wikisource page of the Chanakya Niti Darpana. Printed editions differ in their count, so quote the Sanskrit line with its number.',
     'id': 'Chanakya', 'pig': 'chanakya', 'short': 'Chanakya', 'sa': 'चाणक्यनीतिदर्पणः', 'attested': 'scriptures/niti/chanakya-niti/README.md',
     'blurb': 'Hard-nosed maxims on conduct, learning, money and rule.', 'unit': 'chapters'},
    {'numbering': 'Cited by the Pune critical edition of the Mahabharata: 5.33.1 is book 5, chapter 33, verse 1. A number such as 5.33.15+2 is the second extra verse the vulgate text has after 5.33.15.',
     'id': 'Vidura', 'pig': 'vidura', 'short': 'Vidura', 'sa': 'विदुरनीतिः', 'attested': 'scriptures/niti/vidura-niti/README.md',
     'blurb': 'Vidura’s night-long counsel to the blind King Dhritarashtra on the eve of the war: Mahabharata 5.33 to 5.40.',
     'unit': 'chapters'},
    {'numbering': 'Cited by the Pune critical edition of the Mahabharata: book, chapter and verse. The Sanskrit is the vulgate text from Sanskrit Wikisource.',
     'id': 'Krishna Niti', 'pig': 'krishna', 'short': 'Krishna', 'sa': None, 'attested': None,
     'blurb': 'Krishna’s practical counsel outside the Gita, across five books of the Mahabharata.', 'unit': 'episodes'},
    {'numbering': 'Cited by R. P. Kangle’s critical edition as book, chapter and paragraph: 9.4.25 is book 9, chapter 4, paragraph 25.',
     'id': 'Arthashastra', 'pig': 'arthashastra', 'short': 'Arthashastra', 'sa': None, 'attested': None,
     'blurb': 'Kautilya’s treatise on statecraft: a short selection.', 'unit': 'passages'},
    {'numbering': 'Cited by the vulgate text as book, sarga and verse: 2.8.18 is book 2, sarga 8, verse 18.',
     'id': 'Yoga Vasistha', 'pig': 'vasistha', 'short': 'Yoga Vasistha', 'sa': None, 'attested': None,
     'blurb': 'Vasistha’s teaching to Rama on effort and destiny: a short selection.', 'unit': 'passages'},
    {'numbering': 'Cited by dashaka, samasa and ovi, as on the Marathi Wikibooks pages: 12.10.39 is dashaka 12, samasa 10, ovi 39.',
     'id': 'Dasbodh', 'pig': 'dasbodh', 'short': 'Dasbodh', 'sa': 'दासबोध', 'attested': 'scriptures/marathi-saints/dasbodh/README.md', 'lang': 'mr',
     'blurb': 'Samarth Ramdas’s Marathi teaching on effort, conduct and leading people: a selection of three samasas.', 'unit': 'samasas'},
]
BY_ID = {t['id']: t for t in TEXTS}
NITI = ['Chanakya', 'Vidura', 'Krishna Niti']
SCRIPTURES = ['Gita', 'Uddhava', 'Ramayana', 'Vedic']
# Short selections: a few passages each. They sit on the shelf after the others and share one quiet
# pigment (slate) until one grows into a text of its own.
SHORT = ['Arthashastra', 'Yoga Vasistha', 'Dasbodh']
_WORDS = ['no', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve']


def word(n):
    """A small count in words, as the site's copy writes it."""
    return _WORDS[n] if n < len(_WORDS) else str(n)


def parts(text_id, n):
    """'18 chapters', '1 passage': a count of a text's parts in its own unit."""
    unit = BY_ID[text_id]['unit']
    return f'{n:,} {unit[:-1] if n == 1 else unit}'


LANGUAGES = {'sa': 'Sanskrit', 'mr': 'Marathi'}


def lang(text_id):
    """The HTML language tag of a text's verses and title: 'sa' unless its row names another."""
    return BY_ID[text_id].get('lang', 'sa')


def language(text_id):
    """The name of a text's language, as the site's copy writes it: 'Sanskrit', 'Marathi'."""
    return LANGUAGES[lang(text_id)]


def languages():
    """The library's languages in shelf order, joined for a sentence: 'Sanskrit and Marathi'."""
    names = list(dict.fromkeys(language(t['id']) for t in TEXTS))
    return names[0] if len(names) == 1 else ', '.join(names[:-1]) + ' and ' + names[-1]


def in_sanskrit():
    """The texts written in Sanskrit, in shelf order."""
    return [t['id'] for t in TEXTS if lang(t['id']) == 'sa']


def compared():
    """The texts large enough to compare in a chart of shares: every text but the short selections."""
    return [t['id'] for t in TEXTS if t['id'] not in SHORT]


def count_word():
    """How many texts the library holds, in words."""
    return word(len(TEXTS))
NITI_WORD = ('नीति', 'scriptures/niti/vidura-niti/README.md')   # the section's name in Devanagari, and where the repo attests it


# Devanagari written in the builder's own source, and a file of the repo that attests each word.
ATTESTED = [('इति', 'scriptures/niti/krishna-niti/karna-8-49-truth-and-falsehood.md'), ('क्रोध', 'docs/concepts/vocabulary.tsv'), NITI_WORD]


def check(lib):
    """Stops the build if a Devanagari title is not in the file that is said to attest it."""
    from .model import BuildError
    for word, where in ATTESTED:
        if word not in open(os.path.join(lib.root, where), encoding='utf-8').read():
            raise BuildError(f'texts.py: {word} is not in {where}')
    if sorted(SCRIPTURES + NITI + SHORT) != sorted(BY_ID):
        raise BuildError('texts.py: every text belongs to exactly one of SCRIPTURES, NITI and SHORT')
    for t in TEXTS:
        if t.get('lang', 'sa') not in LANGUAGES:
            raise BuildError(f"texts.py: {t['id']} has a language the site cannot name: {t['lang']}")
        if t['sa'] and t['sa'] not in open(os.path.join(lib.root, t['attested']), encoding='utf-8').read():
            raise BuildError(f"texts.py: {t['sa']} is not in {t['attested']}")
        if f"t:{t['id']}" not in lib.nodes:
            raise BuildError(f"texts.py: unknown text {t['id']}")


def section(text_id):
    return 'niti/' if text_id in NITI else 'scriptures/'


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
