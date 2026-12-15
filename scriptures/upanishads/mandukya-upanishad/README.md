# Mandukya Upanishad: the whole text

The *Mandukya Upanishad* of the Atharvaveda: 12 mantras, all stored, in one file, [`mandukya.md`](mandukya.md).
Gaudapada's karikas, which the prints interleave with the mantras, are not part of this text and are not stored
(decision on GitHub issue #114).

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-14, run as one job as the build rules allow, on the
decisions recorded on GitHub issue #114 (Rajesh Namase, 2026-12-03: the 1910 Vani Vilas print of Shankara's text as the
base of the Katha, Mundaka, Prashna and Mandukya, with Roer's and Basu's prints as witnesses; Rajesh Namase, 2026-12-14:
the overnight run). Stage 3 (meanings) done 2026-12-14: every mantra has our one-line English (see Meanings below).
The text is registered in `docs/texts.json` with
`released: false`: no indexes, guide lines, introduction or cover yet.

**Name.** The print's title leaf names it माण्डूक्योपनिषत् (सगौडपादीयकारिका ॥ माण्डूक्योपनिषत् ॥
श्रीमच्छङ्करभगवत्पादविरचितेन भाष्येण सहिता), read from the page image, so the registry carries that Devanagari title.

**Layer.** Registered in the `reading` layer, so no mantra is offered as guidance until a mantra is chosen for the Guide
with a `Guide: yes` line.

## Numbering

Mantra number only (`Mandukya 7`), 1 to 12, as the base print and both witnesses number them. Basu's print also divides
the mantras into four khandas (1 to 6, 7, 8 to 11, 12) and numbers Gaudapada's karika verses in with them, since
Madhva's tradition takes the karikas as part of the Upanishad (Basu's note, printed p. 292); that division is recorded
here and not adopted. Our text is the 12 mantras.

## Edition and conventions

- **Base:** the mantras of the Mandukya in the 1910 Vani Vilas print of Shankara's commentary (below), printed in large
  type among the commentary and the karika verses, printed pp. 89 to 118. Only the mantra text is taken.
- **Two reads.** Every mantra was read from the page images twice, independently (2026-12-14): reader A and reader B,
  separate agents in fresh context, each given only the page images and the page map, and neither seeing the other's
  transcription. The two reads match on 2 mantras (2 and 6); on 7 more they agree on every letter and differ only at a
  mark the scan does not show or shows half; they differ at a letter on 3 (8, 9 and 12, see the corrections log), each
  settled by a third, enlarged look at the page and by the witnesses.
- **Marks the scan does not show.** As in the Mundaka in the same volume, the base print often prints no anusvara or
  visarga where the grammar and the witnesses have one, and often only one dot of a visarga. Both readers transcribed
  only what the page shows and listed each expected mark. A visarga of which one dot is printed is written ः. The
  missing marks are supplied in the stored text where the witnesses have them: 27 marks in 9 mantras, each named on its
  mantra's Check line. A mantra with a supplied mark is at most `witness-checked`, since the stored text then differs
  from what the page shows.
- **Spelling and word division follow the print**, including its ओकार for ओङ्कार in mantras 8 and 12 and its
  सर्वमोंकार in mantra 1, where both witnesses write the ङ. The witnesses differ in spelling throughout: Roer doubles
  consonants after a reph and writes class nasals for anusvara; Basu writes the Vedic nasal sign ꣳ in three places.
  Such differences are not listed one by one; a Check line names only readings that differ in words.
- **Line breaks** follow the print. A hyphen at a line end is the print's.
- **Marks:** each mantra ends ॥ N ॥ in Devanagari digits, as the library writes them; the print's dandas inside a
  mantra are kept.
- **Not stored:** Shankara's commentary, Gaudapada's karikas, and the closing colophon (इति माण्डूक्योपनिषत्समाप्ता).

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *Works of Sri Sankaracharya* vol. 5 (Mundaka, Mandukya and Aitareya with Shankara's commentary), Vani Vilas Press, Srirangam, 1910, archive.org `wg1060` (edition `vani-vilas-sankara-works-5-1910`), the Mandukya mantras on printed pp. 89 to 118 (leaves 109 to 138), read from the page images | Public domain (published 1910); the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | *The Isa, Kena, Katha, Prasna, Munda, Mandukya Upanishads* with Shankara's commentary, ed. E. Roer, Bibliotheca Indica vol. 8, Calcutta, 1850, archive.org `in.ernet.dli.2015.345131`, the Mandukya mantras on PDF pp. 335 to 401, page images read once | Public domain; compared, nothing copied beyond what the base holds |
| Witness | *Isa, Kena, Katha, Prasna, Mundaka and Mandukya Upanisads*, ed. B. D. Basu, with Madhva's commentary, Panini Office, Allahabad, 1911, archive.org `isakenakathapran00basu`, the Mandukya mantras on PDF pp. 301 to 333, page images read once | Public domain; Madhva's recension, whose variants are recorded and never adopted |

No e-text was used. Reference-only e-texts (GRETIL, TITUS, BORI) were not consulted for the text.

## Verification

| Status | Count |
|---|---|
| print-checked | 2 (both reads match letter for letter, no mark supplied, no correction: 2, 6) |
| witness-checked | 10 (a supplied or half-printed mark, a letter settled from the witnesses, or a recorded variant with the base kept) |
| single-source | 0 |
| doubtful | 0 |

**Recorded readings of the witnesses, the base kept.** Mantra 1: both witnesses सर्वमोङ्कार (Basu also तदप्योङ्कार) for
the base's सर्वमोंकार and तदप्योंकार. Mantra 5: Roer तत्सुषुप्तं and प्रज्ञाघन for the base's तत्सुषुप्तम् and
प्रज्ञानघनः. Mantra 7: both witnesses एकात्म्यप्रत्ययसारं for the base's एकात्मप्रत्ययसारं, Roer also नाप्रज्ञं for
नाप्रज्ञम्. Mantras 8 and 12: both witnesses ओङ्कार for the base's ओकार; mantra 12 also संविशत्यात्मनाऽऽत्मानं and
य एवं वेद twice, where the base has आत्मनात्मानं and the words once. Word division differs in mantras 2, 4, 5, 7 and
11, as their Check lines say.

## Meanings

Each mantra carries one line of our own plain English (`EN (ours)`), written fresh from the Sanskrit on 2026-12-14 and
then checked against the public-domain translation of E. Roer, *The Taittiriya, Aitareya, Svetasvatara, Kena, Isa,
Katha, Prasna, Mundaka and Mandukya Upanishads*, Bibliotheca Indica 15 (Calcutta, 1853), the Mandukya on printed
pp. 167 to 170 (archive.org `10248668bsb`), read whole from its text layer. No wording is taken from it, and no
translation still in copyright was consulted. Max Müller's Sacred Books of the East 15 has no Mandukya, so Roer is the
only one of the two usual checks; his notes follow Shankara's commentary.

Conventions: आत्मन् is "self" and the self is "it"; ब्रह्म is "Brahman"; प्रज्ञा in बहिःप्रज्ञ and अन्तःप्रज्ञ is "knowing
turned outward" and "turned inward", as Shankara reads it; पाद is "quarter"; मात्रा is "measure". Where the Sanskrit's
pronoun is masculine but refers to anyone (mantras 9 to 12), the line says "who knows this".

**Where the mantra is ambiguous or the line rests on Shankara's commentary:**

- **1:** तस्योपव्याख्यानम्, "its explanation", as Roer and Shankara take it; the line keeps the Sanskrit's words.
- **3 and 4:** the seven limbs and nineteen mouths are not listed in the mantra; Shankara lists them (the seven are
  heaven, sun, wind, space, water, earth and fire; the nineteen are the senses, the organs of action, the five breaths
  and the inner organs). The line keeps the numbers without the lists.
- **5:** प्रज्ञानघन, "a mass of knowing", and चेतोमुख, "its mouth knowing", as Shankara reads them; Roer has "whose
  knowledge is uniform alone" and "whose mouth is knowledge".
- **7:** एकात्मप्रत्ययसार, "its essence the certainty of the one self", the stored reading; both witnesses read
  एकात्म्यप्रत्ययसार, which Roer renders "whose only proof is the belief in the soul". प्रपञ्चोपशम, "the stilling of
  the spread-out world", as Shankara reads it.
- **9 to 11:** the word plays आप्ति and आदि, उत्कर्ष and उभयत्व, मिति and अपीति are kept as "from pervading or from
  being first" and so on, as Roer gives both senses.
- **12:** आत्मनात्मानम्, "the self by the self", the stored reading; both witnesses read आत्मनाऽऽत्मानम्, which means
  the same.

## Index A, Index B and lines not to use in groups

None yet. Choosing lines for the Guide, with their indexes and cautions, is stage 4.

## Corrections log

- **Ingest, two reads (2026-12-14):** reader A and reader B, fresh-context agents, read every mantra from the page
  images of the base, each without seeing the other's work, after a page map (mantra to leaf) was drawn from the scan.
  2 mantras match letter for letter, 7 differ only at a mark the scan does not show or shows half, and 3 differ at a
  letter:
  - **8 and 12:** reader A read ओकार, reader B ओङ्कार doubtfully. A third, enlarged look shows no ङ in the base
    print: ओकार stored as printed, the witnesses' ओङ्कार recorded on the Check lines.
  - **9:** reader A read मात्रासेरादिमत्त्वाद्वाप्नोति, reader B मात्राऽऽप्तेरादिमत्त्वाद्वाऽऽप्नोति doubtfully. A third,
    enlarged look shows the base prints मात्रासेरा...द्वाप्नोति, a misprint (से for ऽऽप्ते, no avagrahas).
    मात्राऽऽप्तेरादिमत्त्वाद्वाऽऽप्नोति stored, as Roer's and Basu's prints read.
- **Conventions applied to the print** (listed under Edition and conventions): 27 anusvara and visarga marks supplied
  from the witnesses; half-printed visargas written ः.

## Not yet done

- **Indexes and cautions (stage 4), and the fresh-context review (stage 5).**
- **Introduction and release:** a hand-written introduction before release; release is then a change of `released` to
  true in `docs/texts.json`.
- **Cover:** none painted; the shelf shows the cover drawn from the text's own numbers (`cover: null`).

Gaudapada's verses on this text are stored separately as the [Mandukya Karika](../mandukya-karika/README.md), a reading text only.
