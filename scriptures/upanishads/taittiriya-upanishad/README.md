# Taittiriya Upanishad: the whole text

The *Taittiriya Upanishad*: three vallis, 31 anuvakas, all stored, one file per valli:

| Valli | File | Anuvakas |
|---|---|---|
| 1 Shiksha | [`taittiriya-1.md`](taittiriya-1.md) | 12 |
| 2 Brahmananda | [`taittiriya-2.md`](taittiriya-2.md) | 9 |
| 3 Bhrigu | [`taittiriya-3.md`](taittiriya-3.md) | 10 |

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-14, on the decisions recorded on GitHub issue #114
(the overnight run). No meanings yet (stage 3 is a separate change). Registered in `docs/texts.json` with
`released: false`, in the `reading` layer: no indexes, guide lines, introduction or cover yet. Passages already in
the Vedic selection (1.11.1, 1.11.2 and the peace chant) stay there; stage 3 reuses their approved English word for
word where the verse is the same.

**Name.** The base print's title leaf was not read for this change, so the registry carries no Devanagari title
(`sa: null`) until a print that names it is read.

## Numbering

Valli and anuvaka (`Taittiriya 2.1`), in the division of Shankara's prints: the अन्नाद्धै verse opens Brahmananda
anuvaka 2 and विज्ञानं यज्ञं opens anuvaka 5, which differs from many modern translations. Quote the Sanskrit with
the number.

## Edition and conventions

- **Base:** Anandashrama Sanskrit Series 12, Poona, 1889, ed. Vaman Shastri Islampurkar (edition
  `anandashram-taittiriya-1889`, already registered), mantra text on printed pp. 1 to 98 among Shankara's commentary.
  Only the mantra text is taken.
- **Two reads.** Every anuvaka was read from the page images twice, independently (2026-12-14), and compared with the
  witness below, read once.
- **No Vedic accent marks are printed** in the base; the candrabindu hook is kept where both reads show it. Spelling
  and word division follow the print, including शीक्षा for शिक्षा and प्रमा भाहि in 1.4, where the witness reads
  differently and the base is kept and recorded.
- Internal segment numbers are as printed; the anuvaka number is appended at the end.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | Anandashrama Sanskrit Series 12, Poona, 1889, archive.org `Anandashram_Samskrita_Granthavali_Anandashram_Sanskrit_Series` (ASS_012), printed pp. 1 to 98, page images read twice | Public domain (published 1889; already registered in `docs/editions.json`); copied from page images, never OCR |
| Witness | *Ishadi Ashtottara Shata Upanishad*, ed. Panshikar, Nirnaya Sagar Press, 1925, Taittiriya on printed pp. 19 to 28, page images read once. The scan has no title page; editor, year and press are from the archive.org record | Public domain by the library's pre-1930 rule; compared, variants recorded, never adopted over the base |

No e-text was used.

## Verification

| Status | Count |
|---|---|
| print-checked | 4 |
| witness-checked | 27 |
| single-source | 0 |
| doubtful | 0 |

Witness variants are named on each anuvaka's Check line, the base kept: for example 1.1, where the witness prefixes
ॐ and prints the peace chant twice, and 1.4 प्र मा पाहि प्र मा पद्यस्व for the base's प्रमा भाहि प्रमा पद्यस्व.

## Meanings

None yet. Stage 3 writes our own English, checked against Max Müller's Sacred Books of the East 15 (1884), the
Taittiriyaka on printed pp. 45 to 72, and Roer's 1853 translation, pp. 9 to 25, watching the anuvaka division above.

## Corrections log

- **Ingest, two reads (2026-12-14):** reader A and reader B read every anuvaka from the page images of the base, each
  without seeing the other's work, and each anuvaka was then compared with the witness, read once. The two reads match
  letter for letter on 12 anuvakas, differ only at a mark or in spacing on 15, and differ at a letter on 4; each
  difference, and how it was settled, is on that anuvaka's Check line (counts taken from the Check lines in the review
  of 2026-12-15).
- **No reading was changed from the witness.** Every witness difference is recorded on its Check line with the base
  kept. Review of 2026-12-15 (Rajesh Namase): 1.4 प्रमा भाहि stays as printed, since भाहि is a sound form (imperative
  of भा, "shine": "shine forth to me"); the witness's प्र मा पाहि is a variant, not a correction.

- **Endings restored (2026-12-15):** the review found the last printed line of most anuvakas missing. Two fresh
  independent reads of every anuvaka ending from the base scan agreed in substance on all 31: 9 anuvakas had lost
  real mantra words (2.5, 2.6, 2.7, 3.2, 3.3, 3.4, 3.5, 3.8, 3.9) and 22 had lost only the colophon; 13 small
  disagreements between the reads (6 of letter or mark, 7 of danda spacing) were settled by a third look at the page
  image. The valli 2 and 3 colophons, printed in the large type, are now stored; the valli 1 bracketed pratika
  colophons are recorded on each Check line, not stored, as in the Katha and Kena. Also fixed: 1.10 stored
  `॥ १९ ॥` for the print's `॥ १० ॥`, 1.11 एवमुचैतदुपास्यम् joined as printed, and 2.5 तद्- with its halant.

## Not yet done

- **Meanings (stage 3), indexes and cautions (stage 4), and the fresh-context review (stage 5).**
- **Introduction, cover and release.**
