# Prashna Upanishad: the whole text

The *Prashna Upanishad* of the Atharvaveda: six prashnas (questions), 67 passages, all stored, one file per prashna:

| Prashna | File | Passages |
|---|---|---|
| 1 | [`prashna-1.md`](prashna-1.md) | 16 |
| 2 | [`prashna-2.md`](prashna-2.md) | 13 |
| 3 | [`prashna-3.md`](prashna-3.md) | 12 |
| 4 | [`prashna-4.md`](prashna-4.md) | 11 |
| 5 | [`prashna-5.md`](prashna-5.md) | 7 |
| 6 | [`prashna-6.md`](prashna-6.md) | 8 |

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-14, run as one job as the build rules allow, on the
decisions recorded on GitHub issue #114 (Rajesh Namase, 2026-12-03: the 1910 Vani Vilas print of Shankara's text as the
base of the Katha, Mundaka, Prashna and Mandukya, with Roer's and Basu's prints as witnesses; Rajesh Namase, 2026-12-14:
the overnight run). Stage 3 (meanings) done 2026-12-14: every passage has our one-line English (see Meanings below). The text is registered in `docs/texts.json` with
`released: false`: no indexes, guide lines, introduction or cover yet.

**Name.** The print titles only the commentary (प्रश्नोपनिषद्भाष्यम्) and never the Upanishad on its own, so the
registry carries no Devanagari title for it (`sa: null`) until a print that names it is read.

**Layer.** Registered in the `reading` layer, so no passage is offered as guidance until a passage is chosen for the
Guide with a `Guide: yes` line.

## Numbering

Prashna and passage (`Prashna 3.6`), in the numbering of Shankara's text: 16, 13, 12, 11, 7 and 8 passages, 67 in all,
the count of Roer's and Basu's prints too. The base print sets no number at 3.9, 3.12, 4.9, 5.7 and 6.8; they are
numbered by their place, as the witnesses number them, and each Check line says so. Passage 4.10 includes its quoted
verse unnumbered, and तदक्षरम् is 4.11, as in both witnesses.

## Edition and conventions

- **Base:** the mantras of the Prashna in the 1910 Vani Vilas print of Shankara's commentary (below), printed in large
  type among the commentary, printed pp. 238 to 305. Only the mantra text is taken; the commentary is not stored.
- **Two reads.** Every passage was read from the page images twice, independently (2026-12-14): reader A and reader B,
  separate agents in fresh context, each given only the page images and the page map, and neither seeing the other's
  transcription. The two reads match on 21 passages; on 29 more they agree on every letter and differ only at a mark the
  scan does not show or shows half; they differ at a letter on 17, each settled by the witnesses and noted on the
  passage's Check line.
- **Marks the scan does not show.** As in the Katha in the same volume, the base print often prints no anusvara or
  visarga where the grammar and the witnesses have one, and often only one dot of a visarga. Both readers transcribed
  only what the page shows and listed each expected mark. A visarga of which one dot is printed is written ः. The
  missing marks are supplied in the stored text where the witnesses have them, each named on its passage's Check line.
  A passage with a supplied mark is at most `witness-checked`, since the stored text then differs from what the page
  shows.
- **Spelling and word division follow the print**, including its ओकार for ओङ्कार in 5.1, 5.2 and 5.7, where both
  witnesses write the ङ. The witnesses differ in spelling throughout: Roer doubles consonants after a reph, writes
  class nasals for anusvara and व for ब; Basu writes the Vedic nasal sign in places. Such differences are not listed
  one by one; a Check line names only readings that differ in words.
- **Line breaks** follow the print. A hyphen at a line end is the print's; the print also breaks a word across a line
  without one.
- **Marks:** each passage ends ॥ N ॥ in Devanagari digits, as the library writes them, also where the print's number
  is missing; the print's dandas inside a passage are kept.
- **Not stored:** Shankara's commentary and the colophons of each prashna.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *Works of Sri Sankaracharya* vol. 4 (Isha, Kena, Katha and Prashna with Shankara's commentary), Vani Vilas Press, Srirangam, 1910, archive.org `wg1059` (edition `vani-vilas-sankara-works-4-1910`), the Prashna mantras on printed pp. 238 to 305 (leaves 257 to 324), read from the page images | Public domain (published 1910); the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | *The Isa, Kena, Katha, Prasna, Munda, Mandukya Upanishads* with Shankara's commentary, ed. E. Roer, Bibliotheca Indica vol. 8, Calcutta, 1850, archive.org `in.ernet.dli.2015.345131`, the Prashna mantras on PDF pp. 166 to 261, page images read once | Public domain; compared, nothing copied beyond what the base holds |
| Witness | *Isa, Kena, Katha, Prasna, Mundaka and Mandukya Upanisads*, ed. B. D. Basu, with Madhva's commentary, Panini Office, Allahabad, 1911, archive.org `isakenakathapran00basu`, the Prashna mantras on PDF pp. 161 to 211, page images read once | Public domain; Madhva's recension, whose variants are recorded and never adopted |

No e-text was used. Reference-only e-texts (GRETIL, TITUS, BORI) were not consulted for the text.

## Verification

| Status | Count |
|---|---|
| print-checked | 3 (both reads match letter for letter, no mark supplied, no correction: 1.3, 1.5, 3.9) |
| witness-checked | 64 (a supplied or half-printed mark, a letter settled or corrected from the witnesses, or a recorded variant with the base kept) |
| single-source | 0 |
| doubtful | 0 |

**Recorded readings of the witnesses, the base kept,** are named on each passage's Check line. The largest: 4.9, where
Basu prints स परेऽक्षरे आत्मनि संप्रतिष्ठते in square brackets, its gloss saying the words are not in Madhva's text;
5.1, 5.2 and 5.7, where both witnesses write ओङ्कार for the base's ओकार; and the places where Roer or Basu reads a
different verb form (for example 1.2 पृच्छथ for पृच्छत).

## Meanings

Each passage carries one line of our own plain English (`EN (ours)`), written fresh from the Sanskrit on 2026-12-14 and
then checked against two public-domain translations: F. Max Müller, *The Upanishads* part 2, Sacred Books of the East
15 (Oxford, 1884), the Prashna on printed pp. 271 to 286 (archive.org `p2upanishads00mluoft`), cited below as MM; and
E. Roer, *The Taittiriya, Aitareya, Svetasvatara, Kena, Isa, Katha, Prasna, Mundaka and Mandukya Upanishads*,
Bibliotheca Indica 15 (Calcutta, 1853), the Prashna on printed pp. 123 to 141 (archive.org `10248668bsb`), which
follows Shankara's commentary and is cited as Roer. Both were read whole from their text layers. No wording is taken
from either, and no translation still in copyright was consulted. Both number the passages as stored here (67).

Conventions: आत्मन् is "self" and the self is "it"; ब्रह्म is "Brahman" and ब्रह्मलोक "the world of Brahma"; प्राण is
"breath" throughout, even in prashna 1 where it stands against रयि, "matter"; मात्रा is "measure". Where the Sanskrit's
pronoun is masculine but refers to anyone, the line says "that person" or "they".

**Where the passage is ambiguous or the line rests on Shankara's commentary** (our line gives the plainest sense the
words defend, and the stored text is Shankara's):

- **1.8:** हरिणम्, "golden", following MM; Shankara reads "rayed" or "carrying away". परायणम्, "highest to rise to",
  is loose, as MM's rendering is.
- **1.10:** निरोधः, "the end"; the word can mean stopping, and Shankara reads the final resting place of no return.
- **1.11:** the five feet, twelve shapes, seven wheels and six spokes are not explained in the verse; Shankara and MM
  supply seasons, months and divisions of time. The line keeps the numbers. MM notes the Rigveda verse (1.164.12)
  reads उपरे विचक्षणम् where the stored text has परे विचक्षणम्.
- **1.13:** the day and night rule is the text's own, kept plainly without softening.
- **2.2 and 2.3:** बाणम्, "this body", following Shankara; MM objects that the word means arrow or harp and
  Shankara's sense has no authority, though he translates "body" in the end.
- **2.11:** व्रात्य and एकर्षि kept by name; Shankara's explanation of व्रात्य is, in MM's word, doubtful. मातरिश्व is
  the stored irregular vocative; MM notes the variant मातरिश्वनः would change the sense.
- **3.3:** मनोकृतेन, "by the mind's doing", the deeds that bring breath into the body, as Shankara and MM take it.
- **3.5:** सप्तार्चिषः, "the seven flames", the eyes, ears, nostrils and mouth in Shankara and MM; the line keeps the
  number. समान is "the even breath", from its carrying food evenly.
- **3.6:** the channel counts are kept as stated; the arithmetic does not settle the total, as MM notes.
- **4.2:** परे देवे मनसि, "in the highest god, the mind", as Shankara reads it.
- **4.3 and 4.4:** the three fires are kept by name; in 4.4 Brahman is, in Roer's note, heaven.
- **4.8:** मात्रा, "measure", the subtle element answering to each gross one, as Roer gives it.
- **4.9:** the second sentence is the part Basu's print brackets as not in Madhva's text; the meaning follows the
  stored text.
- **5.3 to 5.5:** "one measure", "two measures", "three measures" kept without naming the sounds a, u and m, which
  Shankara supplies.
- **6.4:** कर्मलोका read as "works, and worlds", as Roer gives it, so the sixteen parts count holds.

## Index A, Index B and lines not to use in groups

None yet. Choosing lines for the Guide, with their indexes and cautions, is stage 4.

## Corrections log

- **Ingest, two reads (2026-12-14):** reader A and reader B, fresh-context agents, read every passage from the page
  images of the base, each without seeing the other's work, after a page map (prashna to leaves) was drawn from the
  scan. 21 passages match letter for letter, 29 differ only at a mark the scan does not show or shows half, and 17
  differ at a letter, each settled by the witnesses and noted on the passage's Check line.
- **Misprints corrected from the witnesses (2026-12-14):** 1.9 and 1.12 एत for एते; 3.4 विनियुङ्क्त for विनियुङ्क्ते;
  4.7 सप्रतिष्ठन्त and सप्रतिष्ठते for सम्प्रतिष्ठन्ते and सम्प्रतिष्ठते; 4.9 परेऽक्षर and सप्रतिष्ठते for परेऽक्षरे and
  सम्प्रतिष्ठते; 4.11 सप्रतिष्ठन्ति for सम्प्रतिष्ठन्ति; 6.1 अब्रव and कासौ for अब्रुवं and क्वासौ. Each such passage is
  at most `witness-checked`, since the base differs at that letter.
- **Conventions applied to the print** (listed under Edition and conventions): anusvara and visarga marks supplied
  from the witnesses, each named on its Check line; half-printed visargas written ः; passage numbers written ॥ N ॥,
  five of them missing in the print.

## Not yet done

- **Indexes and cautions (stage 4), and the fresh-context review (stage 5).**
- **Introduction and release:** a hand-written introduction before release; release is then a change of `released` to
  true in `docs/texts.json`.
- **Cover:** none painted; the shelf shows the cover drawn from the text's own numbers (`cover: null`).
