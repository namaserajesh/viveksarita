"""Known warnings: reported as known, never silently dropped.

Adopted from the VedAnvaya write-up (2026-11-15; Rajesh Namase, 2026-11-15: "go ahead"):
a failing check stays visible with its reason instead of being deleted. Each entry
must still occur; a stale entry is itself reported, so this list cannot hide a fix
or a new problem. Add an entry only with a reason a reader can verify.
"""

# check_index.py: "<label> <kind>" -> reason. Kinds: sandhi, ambiguous, flagged.
INDEX = {
    'Chanakya 5.12 sandhi': 'Index A and MAP quote the popular split form वह्निः; the verse reads '
                            'वह्निर्नास्ति (sandhi). Kept so the line reads as people know it.',
    'Vidura 5.33.17 ambiguous': 'Its second line recurs in 5.33.15+6, a passage outside the critical '
                                'text (never for Index A); cite 5.33.17.',
    'Brihadaranyaka Upanishad 4.4.5 flagged': 'its flag covers the part from पापकारी पापो भवति on; Index A quotes '
                                              'only the first two sentences, to साधुर्भवति.',
    'Katha Upanishad 1.2.2 flagged': 'its flag covers only the last quarter (मन्दः, "the fool"); Index A quotes '
                                     'only the first half, श्रेयो हि धीरोऽभि प्रेयसो वृणीते.',
    'Krishna Niti 5.29.25 flagged': 'its flag covers only the first half (नियोजयन्सर्ववर्णान्स्वधर्मे, class duties); '
                                    'Index A quotes only the second half, from अकामात्मा.',
    'Ramayana 3.37.2 ambiguous': 'Vibhishana repeats Maricha\'s verse word for word at 6.16.21; Index A cites '
                                 'it as 3.37.2, where it first occurs.',
    'Vidura 5.35.45 ambiguous': '5.33.80+1 is the vulgate repeat of 5.35.45; its Check line says to '
                                'quote it as 5.35.45.',
}

# check_meter.py: (heading, syllables) -> reason. A changed count re-raises the warning.
_PROSE = 'prose, no meter'
_ARYA = 'arya meter, counted by morae (Niti Shataka; both reads of the 1874 print agree)'
_REFRAIN = 'the refrain चरैवेति added to an 8-syllable line pair (16 + 4)'
METER = {
    ('Aitareya Brahmana 7.15, verse 3', 20): _REFRAIN,
    ('Aitareya Brahmana 7.15, verse 4', 20): _REFRAIN,
    ('Aitareya Brahmana 7.15, verse 5', 20): _REFRAIN,
    ('Atharvaveda 12.1.12', 32): 'a three-line verse stored on two lines; the text agrees with both witnesses',
    ('Rigveda 10.117.5', 20): 'sandhi contractions in line 2; both witnesses agree',
    ('Rigveda 10.129.7', 20): 'the second quarter (यदि वा दधे यदि वा न) is a short, irregular quarter in every witness (GRETIL Aufrecht and the Sayana text agree)',
    ('Mundaka Upanishad 3.1.6', 10): 'the first quarter is irregular in every witness',
    ('Taittiriya Upanishad 1.11.1', 50): _PROSE,
    ('Taittiriya Upanishad 1.11.1', 47): _PROSE,
    ('Taittiriya Upanishad 1.11.2', 60): _PROSE,
    ('Taittiriya Upanishad 2 (peace chant)', 36): _PROSE,
    ('Brihadaranyaka Upanishad 5.2.3 (excerpt)', 48): _PROSE,
    ('Chandogya Upanishad 1.1.10 (excerpt)', 37): _PROSE,
    ('Mundaka Upanishad 1.1.4', 32): _PROSE,
    ('Mundaka Upanishad 1.1.5', 52): _PROSE,
    ('Brihadaranyaka Upanishad 4.4.5 (excerpt)', 103): _PROSE,
    ('Chandogya Upanishad 7.1.2', 90): _PROSE,
    ('Chandogya Upanishad 7.1.3', 75): _PROSE,
    ('Chandogya Upanishad 7.1.4', 90): _PROSE,
    ('9.4.25', 90): _PROSE,  # Arthashastra 9.4.25 (meter keys use the bare heading)
    ('8', 27): 'Isha Upanishad 8: the second half runs three syllables past a jagati half-verse in both prints (the 1911 print sets समाभ्यः on a line of its own)',
    # Kena Upanishad (meter keys use the bare heading; khandas 3 and 4 are prose)
    ('1.3-4', 25): 'Kena 1.3-4: the 1911 print sets 1.3 and 1.4 as one verse, and this line ends with इति, the first word of the closing phrase',
    ('3.1', 46): _PROSE,
    ('3.2', 27): _PROSE,
    ('3.3', 25): _PROSE,
    ('3.4', 32): _PROSE,
    ('3.6', 54): _PROSE,
    ('3.7', 25): _PROSE,
    ('3.8', 33): _PROSE,
    ('3.9', 25): _PROSE,
    ('3.10', 55): _PROSE,
    ('3.11', 36): _PROSE,
    ('3.12', 36): _PROSE,
    ('4.2', 46): _PROSE,
    ('4.3', 36): _PROSE,
    ('4.6', 37): _PROSE,
    ('4.7', 29): _PROSE,
    ('4.9', 33): _PROSE,
    ('1.17', 18): 'Sarvadarshanasangraha 1.17: a half-verse of 16 syllables with the इति that closes Madhava\'s quotation, '
                  'kept as the 1858 and 1889 prints set it',
    # Niti Shataka (bare verse numbers): arya verses, measured by morae, not syllables; both reads of the 1874 print agree.
    ('3', 18): _ARYA, ('43', 18): _ARYA, ('87', 18): _ARYA,
}
