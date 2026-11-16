# Arthashastra: a selection

The *Kautiliya Arthashastra*, the treatise on statecraft ascribed to Kautilya. Stored: 2 passages from book 9,
chapter 4, in one file, [`book-9-chapter-4.md`](book-9-chapter-4.md): 9.4.25 (prose) and 9.4.26 (verse), the close of
the chapter on losses, expenses and gains. Added 2026-11-16 for the astrology and prediction passages, alongside the
Vedanga Jyotisha (`../../vedic/vedanga-jyotisha.md`) and the Yoga Vasistha (`../../vedanta/yoga-vasistha/`).

**Build status.** Stages 1 and 2 (ingest and check) are done: the Sanskrit and its status words. The meaning (stage 3) is
written for 9.4.26 (checked against R. Shamasastry's English of 1915); 9.4.25's is still to write.
Indexes, the do-not-use list and MAP rows (stage 4) and the fresh-context review (stage 5) are not done yet, so nothing
here is ready to quote in a group.

## Numbering: Kangle

Cited by R. P. Kangle's critical edition (University of Bombay, first edition 1960, second 1969) as book.chapter.paragraph:
**9.4.25** = book 9, chapter 4, paragraph 25. Kangle numbers every prose sentence group and every verse in one run.
R. Shama Sastri's editions (1909, 1919) and the older translations number by chapter only (this is chapter 4 of book 9,
the 125th chapter counted from the start, prakarana 142), so give the Kangle number with the Sanskrit line.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | R. Shama Sastri, *Kauṭalīyam Arthaśāstram*, University of Mysore, 1919 edition, printed p. 351 (PDF p. 377 of the Commons scan कौटिलीयम् अर्थशास्त्रम्.pdf), page image read 2026-11-16 | Public domain; the letters are the print's own, read from the page image, not copied from an e-text |
| Earlier edition | R. Shama Sastri, 1909 edition, archive.org `kautaliyaarthasastravisnuguptashamasastrir.universityofmysore371909` (CC0 on archive.org), leaf n373, printed p. 349, page image | Public domain; read to compare |
| Critical edition (print) | R. P. Kangle, *The Kauṭilīya Arthaśāstra*, Part 1, University of Bombay, archive.org `kangle1960`, PDF pp. 245 to 246 (printed pp. 224 to 225), page images | In copyright; read to compare. Only single-word variants are recorded, never his text |
| Critical edition (e-text) | GRETIL `sa_kauTilya-arthazAstra` (Kangle's second edition, 1969; input by Muneo Tokunaga), and the Sanskrit Wikisource page अर्थशास्त्रम्/अधिकरणम् ९/अध्यायः ४ (revision 28985), which copies it | CC BY-NC-SA 4.0; read to compare, never stored, and not counted as a witness |

**Rights note.** The first build (2026-11-16) took its base from the Wikisource page above, which follows GRETIL's Kangle
e-text exactly (its numbering, its hyphens between compound members, its sign for the avagraha). GRETIL distributes
that e-text under CC BY-NC-SA 4.0, which this library's CC BY-SA license cannot take in, and 9.4.25 in that form carried
Kangle's own editorial choices (अत्यागित्वं, the emendation दौरात्म्यम्). Both passages were re-based the same day on
Shama Sastri's 1919 print, read from the page image. 9.4.26's letters did not change.

## Verification

| Status | Count |
|---|---|
| print-checked | 0 |
| witness-checked | 1 |
| single-source | 0 |
| doubtful | 1 |

No passage is print-checked: Kangle's print was read once. 9.4.25's Shama Sastri text was read from the page images
of both prints by two readers who agree on every letter but one conjunct, so it is `doubtful`; the word that holds it
(भयमन्नितिकार°) is not a Sanskrit word in either reading, and Kangle emends it to भयमप्रतीकारः. Kangle's readings of
9.4.25 are recorded on its Check line as variants.

`tools/check_meter.py` flags the prose 9.4.25 as a line of no known meter; it is listed as a known warning (prose) in
`tools/known.py`. 9.4.26 is a regular anustubh.

## Corrections log

- **Re-base, 9.4.25 and 9.4.26 (2026-11-16):** the base moved from the Wikisource page (a copy of GRETIL's Kangle
  e-text) to Shama Sastri's 1919 print; see the rights note. 9.4.25 now reads the print's words, including
  अत्याहितत्वं, °दारात्मिकमविश्वासे and भयमन्नितिकारश्शीतोष्ण°; 9.4.26 is written नक्षत्रमतिपृच्छन्तं as one word, as
  in both of Shama Sastri's prints.
- **9.4.25, the disputed conjunct:** reader 1 read न्न, reader 2 left it open, leaning to त्र; a third read, made knowing
  both, read न्न. Kept as न्न, status `doubtful`.
- **9.4.25, dash:** both prints set a dash after लाभविघ्नः; not stored.
- **9.4.26, व for ब:** both prints read वाल; written बाल. The 1919 print's मात for मति and its missing avagraha are
  corrected from the 1909 print.

## Not yet done

- The meaning of 9.4.25 (stage 3), checked against R. Shamasastry's English, 1915, and marked "[reading uncertain]" at the disputed word.
- Index A and B, the do-not-use list and MAP rows (stage 4).
- A fresh-context review (stage 5).
