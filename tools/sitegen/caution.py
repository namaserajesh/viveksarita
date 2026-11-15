"""The words a hard verse is shown under. The source files give each flagged verse a reason in free
text, written for someone about to quote it; the reader needs something shorter and steadier, so the
reasons are sorted into a short fixed list of labels. A verse may wear more than one.

The labels are editorial and are confirmed by the owner before they ship.
"""
import re

# (label, what in the stored reason puts a verse under it), tried in this order.
LABELS = [
    ('Ranks people by caste or birth', r'caste|varna|by birth|brahmin|shudra|by class|class dut|outcaste|low-born|birth'),
    ('Speaks of women in the terms of its age', r'misogyn|women|woman|wife|wives|widow|abduction'),
    ('Sexual content', r'sexual'),
    ('Violence or a threat', r'kill|violence|threat|death|battle|fight|ruin|curse|war\b|punish|retaliat|revenge|destroy|slay'),
    ('An insult or an accusation', r'insult|attack|accus|demonic|label|ignoble|enem|villain|contempt|mock|fool|slur|abuse'),
    ('Belittles another faith or way of worship', r'sectarian|other gods|worshipers|ritual|heretic|divisive|deit|faith|atheis|non-believ'),
    ('Permits deceit', r'\blie\b|\blies\b|lying|deceit|deceiv|falsehood|untruth'),
    ('Cynical about money or people', r'money-worship|cynic'),
    ('Slavery or servitude', r'slave'),
    ('Describes a suicide', r'suicide'),
]
FALLBACK = 'A hard verse'
OWN = [
    ('Speaks from within one faith', r'religion-specific|devotional'),
    ('Private counsel, not for quoting at someone', r'private counsel'),
]


def labels(why):
    """The labels for a verse flagged for what it says. Empty when the stored reason is only about who
    should hear the line (one faith, private counsel): such a verse gets the quieter note from `own`."""
    found = [label for label, pattern in LABELS if re.search(pattern, why, re.I)]
    if not found and any(re.search(pattern, why, re.I) for _, pattern in OWN):
        return []
    return found or [FALLBACK]


def own(why):
    """The note for a verse that is fine as counsel but not for a mixed audience."""
    found = [label for label, pattern in OWN if re.search(pattern, why, re.I)]
    return found or ['For your own reading']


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
