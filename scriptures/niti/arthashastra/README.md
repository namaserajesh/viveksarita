# Arthashastra: a selection

The *Kautiliya Arthashastra*, the treatise on statecraft ascribed to Kautilya. Stored: 2 passages from book 9,
chapter 4, in one file, [`book-9-chapter-4.md`](book-9-chapter-4.md): 9.4.25 (prose) and 9.4.26 (verse), the close of
the chapter on losses, expenses and gains. Added 2026-11-16 for the astrology and prediction passages, alongside the
Vedanga Jyotisha (`../../vedic/vedanga-jyotisha.md`) and the Yoga Vasistha (`../../vedanta/yoga-vasistha/`).

**Build status.** Stages 1 and 2 (ingest and check) are done: the Sanskrit and its status words. The meaning (stage 3) is
written for 9.4.26 (checked against R. Shamasastry's English of 1915); 9.4.25's waits until its Sanskrit is re-based.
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
| Base text | Sanskrit Wikisource, अर्थशास्त्रम्/अधिकरणम् ९/अध्यायः ४, revision 28985 (2012), fetched 2026-11-16 | CC BY-SA 4.0 (Wikimedia text license); stored with this attribution. See the rights note below |
| Critical edition (print) | R. P. Kangle, *The Kauṭilīya Arthaśāstra*, Part 1, University of Bombay, archive.org `kangle1960`, PDF pp. 245 to 246 (printed pp. 224 to 225), page images | In copyright; read once to compare, nothing copied beyond what the base already holds |
| Critical edition (e-text) | GRETIL `sa_kauTilya-arthazAstra` (Kangle's second edition, 1969; input by Muneo Tokunaga) | CC BY-NC-SA 4.0; read to compare, never stored. The base page is a copy of this e-text, so it is not an independent witness |
| Earlier edition | R. Shama Sastri, *Kauṭalīyam Arthaśāstram*, University of Mysore, 1909, archive.org `kautaliyaarthasastravisnuguptashamasastrir.universityofmysore371909` (CC0 on archive.org), scan text; 1919 edition, Wikisource proofread pages पृष्ठम्:कौटिलीयम् अर्थशास्त्रम्.pdf/३७६ (rev. 225000) and ३७७ (rev. 225004), proofread but not validated | Public domain; read once to compare |

**Rights note (flagged 2026-11-16 for a maintainer's decision).** The Wikisource base page follows the GRETIL Kangle
e-text exactly (its numbering, its hyphens between compound members, and its sign for the avagraha), and GRETIL
distributes that e-text under CC BY-NC-SA 4.0, which this library's CC BY-SA license cannot take in. The ancient text
itself is public domain and only two short passages are stored, but the wording of 9.4.25 includes Kangle's own
editorial choices (अत्यागित्वं, and the emendation दौरात्म्यम्). If the maintainer prefers no Kangle-derived wording, the
fallback is to re-base 9.4.25 on Shama Sastri's public-domain text after two independent reads of the 1909 or 1919
page; 9.4.26 reads the same in both editions.

## Verification

| Status | Count |
|---|---|
| print-checked | 0 |
| witness-checked | 2 |
| single-source | 0 |
| doubtful | 0 |

No passage is print-checked: each print page was read once. Kangle's print was read from page images for every word of
both passages; Shama Sastri's 1909 print was read in its scan text, which garbles letters but shows the words, and his
1919 print on its Wikisource proofread page. Variants of Shama Sastri's text in 9.4.25 are recorded on its Check line;
Kangle's critical text is kept.

`tools/check_meter.py` flags the prose 9.4.25 as a line of no known meter; it is listed as a known warning (prose) in
`tools/known.py`. 9.4.26 is a regular anustubh.

## Corrections log

- **Word division, 9.4.25 and 9.4.26:** the base page writes compound members apart with hyphens and leaves sandhi
  unjoined (पर-लोक-अपेक्षा, धार्मिकत्वं अत्यागित्वं, नक्षत्रं अति, बालं अर्थो-), the GRETIL convention. Written here
  in the sandhi of Kangle's print, read for every word (परलोकापेक्षा, धार्मिकत्वमत्यागित्वं, नक्षत्रमति, बालमर्थो-); no
  letter changed otherwise.
- **9.4.26, avagraha:** base अर्थोअतिवर्तते (the GRETIL avagraha sign lost in conversion) written अर्थोऽतिवर्तते, as in
  Kangle's print and Shama Sastri's 1909 print.
- **9.4.25, dash:** Kangle prints a dash after लाभविघ्नाः; the base has none, and none is added.

## Not yet done

- The meaning of 9.4.25 (stage 3), once its Sanskrit is re-based, checked against R. Shamasastry's English, 1915.
- Index A and B, the do-not-use list and MAP rows (stage 4).
- A fresh-context review (stage 5).
