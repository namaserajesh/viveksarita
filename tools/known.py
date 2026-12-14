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
                                     'only the third quarter, श्रेयो हि धीरोऽभि प्रेयसो वृणीते.',
    'Katha 1.2.2 flagged': 'the whole Katha copy carries the Vedic selection\'s partial caution: its flag covers only the '
                           'last quarter (मन्दः, "the fool"); Index A quotes only the third quarter, श्रेयो हि धीरोऽभि प्रेयसो वृणीते.',
    'Krishna Niti 5.29.25 flagged': 'its flag covers only the first half (नियोजयन्सर्ववर्णान्स्वधर्मे, class duties); '
                                    'Index A quotes only the second half, from अकामात्मा.',
    'Ramayana 3.37.2 ambiguous': 'Vibhishana repeats Maricha\'s verse word for word at 6.16.21; Index A cites '
                                 'it as 3.37.2, where it first occurs.',
    'Vidura 5.35.45 ambiguous': '5.33.80+1 is the vulgate repeat of 5.35.45; its Check line says to '
                                'quote it as 5.35.45.',
}

# check_meter.py: (text, heading, syllables) -> reason. The text is its registry id in docs/texts.json, so a key
# excuses that text's line only, never a line with the same heading in another text. A changed count re-raises
# the warning.
_PROSE = 'prose, no meter'
_ARYA = 'arya meter, counted by morae (Niti Shataka; both reads of the 1874 print agree)'
_REFRAIN = 'the refrain चरैवेति added to an 8-syllable line pair (16 + 4)'
METER = {
    ('Vedic', 'Aitareya Brahmana 7.15, verse 3', 20): _REFRAIN,
    ('Vedic', 'Aitareya Brahmana 7.15, verse 4', 20): _REFRAIN,
    ('Vedic', 'Aitareya Brahmana 7.15, verse 5', 20): _REFRAIN,
    ('Vedic', 'Atharvaveda 12.1.12', 32): 'a three-line verse stored on two lines; the text agrees with both witnesses',
    ('Vedic', 'Rigveda 10.117.5', 20): 'sandhi contractions in line 2; both witnesses agree',
    ('Vedic', 'Rigveda 10.129.7', 20): 'the second quarter (यदि वा दधे यदि वा न) is a short, irregular quarter in every witness (GRETIL Aufrecht and the Sayana text agree)',
    ('Vedic', 'Mundaka Upanishad 3.1.6', 10): 'the first quarter is irregular in every witness',
    ('Vedic', 'Taittiriya Upanishad 1.11.1', 50): _PROSE,
    ('Vedic', 'Taittiriya Upanishad 1.11.1', 47): _PROSE,
    ('Vedic', 'Taittiriya Upanishad 1.11.2', 60): _PROSE,
    ('Vedic', 'Taittiriya Upanishad 2 (peace chant)', 37): _PROSE,
    ('Vedic', 'Brihadaranyaka Upanishad 5.2.3 (excerpt)', 48): _PROSE,
    ('Vedic', 'Chandogya Upanishad 1.1.10 (excerpt)', 37): _PROSE,
    ('Vedic', 'Mundaka Upanishad 1.1.4', 32): _PROSE,
    ('Vedic', 'Mundaka Upanishad 1.1.5', 52): _PROSE,
    ('Vedic', 'Brihadaranyaka Upanishad 4.4.5 (excerpt)', 103): _PROSE,
    ('Vedic', 'Chandogya Upanishad 7.1.2', 90): _PROSE,
    ('Vedic', 'Chandogya Upanishad 7.1.3', 75): _PROSE,
    ('Vedic', 'Chandogya Upanishad 7.1.4', 90): _PROSE,
    ('Arthashastra', '9.4.25', 90): _PROSE,
    ('Isha', '8', 27): 'Isha Upanishad 8: the second half runs three syllables past a jagati half-verse in both prints (the 1911 print sets समाभ्यः on a line of its own)',
    # Kena Upanishad: khandas 3 and 4 are prose
    ('Kena', '1.3-4', 25): 'Kena 1.3-4: the 1911 print sets 1.3 and 1.4 as one verse, and this line ends with इति, the first word of the closing phrase',
    ('Kena', '3.1', 46): _PROSE,
    ('Kena', '3.2', 27): _PROSE,
    ('Kena', '3.3', 25): _PROSE,
    ('Kena', '3.4', 32): _PROSE,
    ('Kena', '3.6', 54): _PROSE,
    ('Kena', '3.7', 25): _PROSE,
    ('Kena', '3.8', 33): _PROSE,
    ('Kena', '3.9', 25): _PROSE,
    ('Kena', '3.10', 55): _PROSE,
    ('Kena', '3.11', 36): _PROSE,
    ('Kena', '3.12', 36): _PROSE,
    ('Kena', '4.2', 46): _PROSE,
    ('Kena', '4.3', 36): _PROSE,
    ('Kena', '4.6', 37): _PROSE,
    ('Kena', '4.7', 29): _PROSE,
    ('Kena', '4.9', 33): _PROSE,
    # Katha Upanishad (whole text, 2026-12-03): Vedic meter and the print's line breaks
    ('Katha', '1.1.1', 2): _PROSE,
    ('Katha', '1.1.6', 9): 'an irregular Vedic pada of 9 syllables, the same count in the comparison e-text; the Katha\'s meter is not strictly regular',
    ('Katha', '1.1.9', 10): 'an irregular Vedic pada of 10 syllables, the same count in the comparison e-text; the Katha\'s meter is not strictly regular',
    ('Katha', '1.1.19', 10): 'an irregular Vedic pada of 10 syllables, the same count in the comparison e-text; the Katha\'s meter is not strictly regular',
    ('Katha', '1.1.20', 10): 'an irregular Vedic pada of 10 syllables, the same count in the comparison e-text; the Katha\'s meter is not strictly regular',
    ('Katha', '1.1.25', 10): 'an irregular Vedic pada of 10 syllables, the same count in the comparison e-text; the Katha\'s meter is not strictly regular',
    ('Katha', '1.1.28', 10): 'an irregular Vedic pada of 10 syllables, the same count in the comparison e-text; the Katha\'s meter is not strictly regular',
    ('Katha', '1.2.1', 10): 'the print breaks the line inside a pada or a word; the syllables are those of the comparison e-text',
    ('Katha', '1.2.4', 10): 'an irregular Vedic pada of 10 syllables, the same count in the comparison e-text; the Katha\'s meter is not strictly regular',
    ('Katha', '1.2.11', 10): 'an irregular Vedic pada of 10 syllables, the same count in the comparison e-text; the Katha\'s meter is not strictly regular',
    ('Katha', '1.2.14', 9): 'an irregular Vedic pada of 9 syllables, the same count in the comparison e-text; the Katha\'s meter is not strictly regular',
    ('Katha', '1.2.14', 10): 'the print breaks the line inside a pada or a word; the syllables are those of the comparison e-text',
    ('Katha', '1.3.2', 7): 'the print breaks the line inside a pada or a word; the syllables are those of the comparison e-text',
    ('Katha', '1.3.2', 9): 'an irregular Vedic pada of 9 syllables, the same count in the comparison e-text; the Katha\'s meter is not strictly regular',
    ('Katha', '1.3.5', 9): 'an irregular Vedic pada of 9 syllables, the same count in the comparison e-text; the Katha\'s meter is not strictly regular',
    ('Katha', '1.3.6', 9): 'an irregular Vedic pada of 9 syllables, the same count in the comparison e-text; the Katha\'s meter is not strictly regular',
    ('Katha', '1.3.8', 9): 'an irregular Vedic pada of 9 syllables, the same count in the comparison e-text; the Katha\'s meter is not strictly regular',
    ('Katha', '1.3.14', 7): 'the print breaks the line inside a pada or a word; the syllables are those of the comparison e-text',
    ('Katha', '1.3.17', 10): 'an irregular Vedic pada of 10 syllables, the same count in the comparison e-text; the Katha\'s meter is not strictly regular',
    ('Katha', '2.1.8', 10): 'an irregular Vedic pada of 10 syllables, the same count in the comparison e-text; the Katha\'s meter is not strictly regular',
    ('Katha', '2.1.9', 7): 'the print breaks the line inside a pada or a word; the syllables are those of the comparison e-text',
    ('Katha', '2.1.10', 9): 'an irregular Vedic pada of 9 syllables, the same count in the comparison e-text; the Katha\'s meter is not strictly regular',
    ('Katha', '2.1.11', 9): 'an irregular Vedic pada of 9 syllables, the same count in the comparison e-text; the Katha\'s meter is not strictly regular',
    ('Katha', '2.1.13', 7): 'the print breaks the line inside a pada or a word; the syllables are those of the comparison e-text',
    ('Katha', '2.1.15', 10): 'an irregular Vedic pada of 10 syllables, the same count in the comparison e-text; the Katha\'s meter is not strictly regular',
    ('Katha', '2.2.2', 4): 'the print breaks the line inside a pada or a word; the syllables are those of the comparison e-text',
    ('Katha', '2.2.2', 10): 'an irregular Vedic pada of 10 syllables, the same count in the comparison e-text; the Katha\'s meter is not strictly regular',
    ('Katha', '2.2.6', 9): 'an irregular Vedic pada of 9 syllables, the same count in the comparison e-text; the Katha\'s meter is not strictly regular',
    ('Katha', '2.2.8', 9): 'an irregular Vedic pada of 9 syllables, the same count in the comparison e-text; the Katha\'s meter is not strictly regular',
    ('Katha', '2.3.1', 7): 'the print breaks the line inside a pada or a word; the syllables are those of the comparison e-text',
    ('Katha', '2.3.2', 9): 'an irregular Vedic pada of 9 syllables, the same count in the comparison e-text; the Katha\'s meter is not strictly regular',
    ('Katha', '2.3.3', 7): 'the print breaks the line inside a pada or a word; the syllables are those of the comparison e-text',
    ('Katha', '2.3.5', 4): 'the print breaks the line inside a pada or a word; the syllables are those of the comparison e-text',
    ('Katha', '2.3.5', 9): 'an irregular Vedic pada of 9 syllables, the same count in the comparison e-text; the Katha\'s meter is not strictly regular',
    ('Katha', '2.3.5', 10): 'an irregular Vedic pada of 10 syllables, the same count in the comparison e-text; the Katha\'s meter is not strictly regular',
    ('Katha', '2.3.8', 9): 'an irregular Vedic pada of 9 syllables, the same count in the comparison e-text; the Katha\'s meter is not strictly regular',
    ('Katha', '2.3.11', 9): 'an irregular Vedic pada of 9 syllables, the same count in the comparison e-text; the Katha\'s meter is not strictly regular',
    ('Katha', '2.3.17', 9): 'an irregular Vedic pada of 9 syllables, the same count in the comparison e-text; the Katha\'s meter is not strictly regular',
    ('Katha', '2.3.17', 10): 'an irregular Vedic pada of 10 syllables, the same count in the comparison e-text; the Katha\'s meter is not strictly regular',
    # Mandukya Upanishad (whole text, 2026-12-14): prose mantras, the print's line breaks
    ('Mandukya', '1', 4): _PROSE,
    ('Mandukya', '2', 5): _PROSE,
    ('Mandukya', '3', 3): _PROSE,
    ('Mandukya', '4', 3): _PROSE,
    ('Mandukya', '5', 2): _PROSE,
    ('Mandukya', '6', 3): _PROSE,
    ('Mandukya', '7', 18): _PROSE,
    ('Mandukya', '7', 4): _PROSE,
    ('Mandukya', '8', 6): _PROSE,
    ('Mandukya', '10', 10): _PROSE,
    # Mundaka Upanishad (whole text, 2026-12-14): Vedic meter and the print's line breaks
    ('Mundaka', '1.1.4', 4): _PROSE,
    ('Mundaka', '1.1.5', 9): _PROSE,
    ('Mundaka', '1.1.9', 7): 'the print breaks the line inside a pada or a word; the words are those of Roer\'s print',
    ('Mundaka', '1.2.1', 18): 'the print breaks the line inside a pada or a word; the words are those of Roer\'s print',
    ('Mundaka', '2.1.3', 7): 'an irregular Vedic pada of 7 syllables, the same count in Roer\'s print; the Mundaka\'s meter is not strictly regular',
    ('Mundaka', '2.1.3', 9): 'an irregular Vedic pada of 9 syllables, the same count in Roer\'s print; the Mundaka\'s meter is not strictly regular',
    ('Mundaka', '2.1.8', 10): 'the print breaks the line inside a pada or a word; the words are those of Roer\'s print',
    ('Mundaka', '2.1.10', 10): 'an irregular Vedic pada of 10 syllables, the same count in Roer\'s print; the Mundaka\'s meter is not strictly regular',
    ('Mundaka', '2.2.1', 20): 'the print breaks the line inside a pada or a word; the words are those of Roer\'s print',
    ('Mundaka', '2.2.2', 10): 'an irregular Vedic pada of 10 syllables, the same count in Roer\'s print; the Mundaka\'s meter is not strictly regular',
    ('Mundaka', '2.2.2', 9): 'an irregular Vedic pada of 9 syllables, the same count in Roer\'s print; the Mundaka\'s meter is not strictly regular',
    ('Mundaka', '2.2.4', 9): 'an irregular Vedic pada of 9 syllables, the same count in Roer\'s print; the Mundaka\'s meter is not strictly regular',
    ('Mundaka', '2.2.5', 10): 'the print breaks the line inside a pada or a word; the words are those of Roer\'s print',
    ('Mundaka', '2.2.6', 10): 'an irregular Vedic pada of 10 syllables, the same count in Roer\'s print; the Mundaka\'s meter is not strictly regular',
    ('Mundaka', '2.2.7', 7): 'two lines: one the print breaks inside a word (सर्ववि-), and व्योम्न्यात्मा प्रतिष्ठितः, an irregular Vedic pada of 7 syllables, the same count in Roer\'s print',
    ('Mundaka', '2.2.11', 10): 'the print breaks the line inside a pada or a word; the words are those of Roer\'s print',
    ('Mundaka', '3.1.1', 10): 'irregular Vedic padas of 10 syllables, the same count in Roer\'s print, the print breaking the last line after स्वाद्वत्ति, where Roer joins it by sandhi',
    ('Mundaka', '3.1.2', 10): 'the print breaks the line inside a pada or a word; the words are those of Roer\'s print',
    ('Mundaka', '3.1.4', 9): 'an irregular Vedic pada of 9 syllables, the same count in Roer\'s print; the Mundaka\'s meter is not strictly regular',
    ('Mundaka', '3.1.6', 10): 'an irregular Vedic pada of 10 syllables, the same count in Roer\'s print; the Mundaka\'s meter is not strictly regular',
    ('Mundaka', '3.2.10', 7): 'a prose lead-in (this is said in a verse) set on its own line, as the print sets it',
    ('Sarvadarshanasangraha', '1.17', 18): 'Sarvadarshanasangraha 1.17: a half-verse of 16 syllables with the इति that closes Madhava\'s quotation, '
                  'kept as the 1858 and 1889 prints set it',
    # Niti Shataka: arya verses, measured by morae, not syllables; both reads of the 1874 print agree.
    ('Niti Shataka', '3', 18): _ARYA, ('Niti Shataka', '43', 18): _ARYA, ('Niti Shataka', '87', 18): _ARYA,
}
