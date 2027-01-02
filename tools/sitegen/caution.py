"""The words a hard verse is shown under. The source files give each flagged verse a reason in free
text, written for someone about to quote it; the reader needs something shorter and steadier, so each
stored reason is pinned to labels from a short fixed list in docs/caution-labels.tsv. That table is
the source of truth and is reviewed by hand: a reason that is not in it stops the build.

`propose()` only drafts a row for a new reason (python3 -I -B tools/build_site.py --propose-labels);
its keyword patterns are a starting point, never the final word. The labels are editorial and are
confirmed by the owner before they ship.
"""
import os
import re

from .model import BuildError

FILE = os.path.join('docs', 'caution-labels.tsv')
OWN_ONLY = '(for your own reading)'      # in the table: no label, the verse gets the quieter note
FALLBACK = 'A hard verse'
# (label, what in a stored reason suggests it). Used only to draft rows.
LABELS = [
    ('Ranks people by caste or birth', r'caste|varna|by birth|brahmin|shudra|by class|class dut|duties or roles by class|outcaste|low-born|of low birth'),
    ('Speaks of women in the terms of its age', r'misogyn|women|woman|wife|wives|widow'),
    ('Sexual content', r'sexual'),
    ('Violence or a threat', r'kill|violen|threat|menace|destruct|human sacrifice|coerc|carried off|abduct|slay|curse|retaliat|revenge|'
                             r'by force|boast of force|military|incite|duty to fight|call to fight|death in battle|punish|finishing off|'
                             r'war talk|war preparation|dragging of|destroyer|call to die|dare to fight|noose of death|challenge before a fight'),
    ('An insult or an accusation', r'insult|personal attack|personal jibe|accus|demonic|labels? (people|for)|ignoble|villain|contempt|mock|slur|abuse|'
                                   r'compares people|calls (the other side|one side|a person)|brands a|blames a|gambler|deceitful and never|'
                                   r'suspicion that|labels a (person|party)'),
    ('Sets people against each other', r'kinsmen as enemies|against one another|against another|divisive|communal|sacrifice that|ranking communities|'
                                       r'neighbors as enemies|divide and rule|starts a new fight'),
    ('Belittles another faith or way of worship', r'sectarian|other gods|worshipers of|belittle|heretic|atheis|non-believ|unbeliev|remarks? on (the )?deit|dismisses followers'),
    ('Permits deceit', r'permission(s)? to lie|\blie\b|\blies\b|lying|deceit for deceit|advises deceit|untruth|spies|advice to deceive'),
    ('Cynical about money or people', r'money-worship|cynic'),
    ('Slavery or servitude', r'slave'),
    ('Describes a suicide', r'suicide'),
    # The two below speak to the reader, who sees only the label and never the stored reason (Rajesh Namase, 2027-01-02).
    ('Not for a time when you think of dying or of hurting yourself', r'suicid|(end|ending|ends) (their|a) (own )?life|(harm|hurt)(s|ing)? (themsel|their own body)|self-harm|'
                                                                       r'want(s|ing)? to die|think(s|ing)? of dying|wishes to be gone'),
    ('A breath or body practice: not safe to try from a book', r'from a book|method to try from this page|(hold|stop)(ing)? (awareness or )?(back )?(or stop )?the breath|'
                                                            r'breathing (advice|exercise|instruction)|a posture to take|gazing at the sun'),
]
OWN = [
    ('Speaks from within one faith', r'religion-specific|devotional|same-faith|ritual|vedic'),
    ('Private counsel, not for quoting at someone', r'private counsel'),
    ('Its meaning is not yet settled', r'meaning is unsettled'),   # Dasbodh 11.5.23: two readers disagree (2026-11-20)
]
KNOWN = {label for label, _ in LABELS} | {FALLBACK}
TABLE = {}


def propose(why):
    """A draft of the labels for a stored reason, from its keywords. Empty when the reason is only
    about who should hear the line (one faith, private counsel)."""
    found = [label for label, pattern in LABELS if re.search(pattern, why, re.I)]
    if not found and any(re.search(pattern, why, re.I) for _, pattern in OWN):
        return []
    return found or [FALLBACK]


def reasons(lib):
    """Every distinct stored reason on a verse that is not offered as guidance."""
    return sorted({v['why'] for v in lib.verses if not v['guide_ok'] and v.get('why')})


def table_text(lib, known=None):
    """The table as text: every reason with its labels, kept rows first, drafts for the rest."""
    known = known or {}
    rows = ['# Each stored reason on a verse that is not offered as guidance, and the label or labels the reader shows for it.',
            '# Edit the first column by hand; labels are separated by "; " and must come from the list in tools/sitegen/caution.py.',
            f'# "{OWN_ONLY}" means no caution label: the verse gets the quieter "for your own reading" line.',
            'labels\treason']
    for why in reasons(lib):
        got = known.get(why)
        if got is None:
            got = propose(why)
        rows.append(('; '.join(got) if got else OWN_ONLY) + '\t' + why)
    return '\n'.join(rows) + '\n'


def read(root):
    out = {}
    path = os.path.join(root, FILE)
    if not os.path.exists(path):
        return out
    for n, line in enumerate(open(path, encoding='utf-8'), 1):
        if line.startswith('#') or not line.strip() or line.startswith('labels\t'):
            continue
        cell, _, why = line.rstrip('\n').partition('\t')
        got = [] if cell.strip() == OWN_ONLY else [x.strip() for x in cell.split(';') if x.strip()]
        unknown = [x for x in got if x not in KNOWN]
        if unknown:
            raise BuildError(f'{FILE}:{n}: unknown label {unknown}')
        out[why] = got
    return out


def load(lib):
    """Reads the table. Every reason in the library must have a row."""
    TABLE.clear()
    TABLE.update(read(lib.root))
    missing = [w for w in reasons(lib) if w not in TABLE]
    if missing:
        raise BuildError(f'{FILE}: {len(missing)} stored reason(s) have no row, for example {missing[0][:70]!r}; '
                         'run python3 -I -B tools/build_site.py --propose-labels, review the new rows, and build again')


def labels(why):
    """The labels a verse flagged for what it says is shown under. Empty for one kept back only because of who should hear it."""
    return TABLE[why]


def own(why):
    """The note for a verse that is fine as counsel but not for a mixed audience."""
    found = [label for label, pattern in OWN if re.search(pattern, why, re.I)]
    return found or ['For your own reading']


def mark(v):
    """How a verse is marked wherever it is shown outside guidance: (kind, sentence), or None.
    'hard' is a caution label; 'own' and 'record' are quiet lines. One rule for the reader, the
    shared-line pairs and the steps of a ladder."""
    why = v.get('why') or ''
    if not v['guide_ok'] and why and labels(why):
        return 'hard', f'Read with care. {"; ".join(labels(why))}. Kept as the text has it; never offered as guidance.'
    if why and (v['flag'] or not v['guide_ok']):
        return 'own', f'For your own reading: {"; ".join(own(why)).lower()}.' + ('' if v['guide_ok'] else ' Not offered as guidance.')
    if not v['guide_ok']:
        return 'record', 'Kept for the record and not offered as guidance: see its check note.'
    return None


def census(lib):
    """How many verses wear each label, for the owner's review of the list."""
    import collections
    hard, mine = collections.Counter(), collections.Counter()
    for v in lib.verses:
        if not v['guide_ok'] and v.get('why'):
            hard.update(labels(v['why']) or ['(own reading only)'])
        elif v['flag'] and v['guide_ok'] and v.get('why'):
            mine.update(own(v['why']))
    return hard, mine
