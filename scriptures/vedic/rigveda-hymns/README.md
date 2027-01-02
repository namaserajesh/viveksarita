# Rigveda hymns: 10.117 and 10.191 (trial)

Two whole hymns, 13 verses: [10.117](hymn-10-117.md) (9 verses, on giving) and
[10.191](hymn-10-191.md) (4 verses, on concord). This is the trial for the Rigveda line of
issue #234 (batch C2 in part): stages 1 and 2 only, Sanskrit checked against a witness, no
English meanings yet. Stage 3 waits for review of this trial, and no second Rigveda Sanskrit
pull request opens until this one is accepted.

**Where these verses stand is a question for review.** The library already holds six of these
verses in the Vedic selection (`../rigveda.md`: 10.117.1, 10.117.5, 10.117.6, 10.191.2,
10.191.3, 10.191.4), with meanings and indexes. That file is not changed here. These hymns are
stored for now in this folder of their own, registered in `docs/texts.json` with
`released: false` in the `reading` layer, so nothing here is offered as guidance and no verse
carries a `Guide:` line. Whether the whole hymns should stand here, replace or sit beside the
selection verses, or move elsewhere is for the reviewer to say.

## Numbering

Mandala.hymn.verse: 10.117.1 is book 10, hymn 117, verse 1. The base print and the witness
number the verses the same way, with no verse missing or doubled in either hymn.

## Edition and conventions

- **Base:** F. Max Mueller, *The Hymns of the Rig-Veda in the Samhita and Pada Texts*,
  second edition, vol. II, London, Truebner and Co., 1877. The year, volume and edition are
  read on the title page (scan leaf n6 of archive.org `hymnsrigvedains02mlgoog`). Hymn 10.117
  is on Samhita printed pp. 378 to 379 (leaves n763 and n765) with the Pada on printed
  pp. 378* to 379* (leaves n764 and n766). Hymn 10.191 is on Samhita printed p. 414
  (leaf n835) with the Pada on printed p. 414* (leaf n836). Anusvara and visarga dots are
  clear on these leaves. The Samhita text is stored; the Pada pages were used for word
  division only.
- **Witness:** F. Max Mueller, *Rig-Veda-Samhita, the Sacred Hymns of the Brahmans, together
  with the Commentary of Sayanakarya*, second edition, volume IV, Mandala X, London, Henry
  Frowde, 1892. The year, volume and edition are read on the title page (scan leaf n1 of
  archive.org `in.ernet.dli.2015.523062`). Hymn 10.117 is on printed pp. 389 to 391
  (leaves n621 to n623); hymn 10.191 on printed pp. 514 to 515 (leaves n746 to n747). Read
  once and compared verse by verse. It agrees in words with the base in all 13 verses.
- **Two reads, one agent.** The base leaves were read twice separately on 2027-01-02, in two
  separate transcription files, by the same agent, the second read from enlarged page images
  letter by letter. They are not independent readers, so no verse is `print-checked`; the
  highest status here is `witness-checked`. The script comparison of the two reads found one
  difference, in 10.117.2, named in the corrections log.
- **No word is changed on judgment.** The stored text is the base Samhita print's, its
  anusvara spellings included (विंदते, गच्छंति, मंत्रः, जानतां), except one slip of type,
  named on its Check line: 10.117.2 मंडितारं, where the base Pada and the witness both read
  मर्डितारं. In 10.117.7 the base and witness print अभि ष्यात् and the Pada reads अभि स्यात्;
  the Samhita form is stored and the Pada form is named on the Check line.
- **Accents removed.** Both prints are accented; the accent marks are left out, as in the
  present Vedic selection. Other spelling stays as printed, including ळ in इळस्पदे (10.191.1).
- **Line breaks.** Each verse is stored in two lines, the half verse ending with a single
  danda and the verse with its number, as in the Vedic selection.
- **No meanings, no indexes.** Stage 3 (English) and stage 4 (indexes and cautions) wait for
  review of stages 1 and 2. The caution already recorded for 10.117.6 in the Vedic selection
  stands there; nothing here is quoted in a group until those stages are done.

## Differences from the verses already stored

The six verses already in `../rigveda.md` were not changed. Against the base print read here,
they differ in spelling only, in five of the six:

| Verse | Stored in `../rigveda.md` | Base print here |
|---|---|---|
| 10.117.1 | गच्छन्ति, विन्दते | गच्छंति, विंदते |
| 10.117.5 | पन्थाम्, वर्तन्ते, तिष्ठन्त | पंथां, वर्तंते, तिष्ठंत |
| 10.117.6 | विन्दते | विंदते |
| 10.191.2 | जानताम् | जानतां |
| 10.191.3 | मन्त्रः, मन्त्रमभि मन्त्रये | मंत्रः, मंत्रमभि मंत्रये |
| 10.191.4 | (no difference) | (no difference) |

No word differs. Which spelling the library keeps is part of the placement question above.

## Status counts

| Status | Verses |
|---|---|
| witness-checked | 13 |
| print-checked | 0 |
| single-source | 0 |
| doubtful | 0 |

## Not yet done

- Stage 3: our own English for the 13 verses, after review of this trial.
- Stage 4: indexes, cautions and any MAP candidates.
- The placement of the whole hymns beside the Vedic selection (see the question above).
- The other hymns of batch C2 (10.71, 10.34, 1.89) wait until this trial is accepted.

## Corrections log

- **10.117.2, a slip of type (2027-01-02):** the base Samhita prints मंडितारं. The first
  read wrote मर्डितारं from the word's other occurrence (10.117.1); the second, enlarged
  read showed the anusvara dot, and the script comparison of the two reads found this one
  difference in 13 verses. The base Pada (leaf n766) and the witness (printed p. 389) both
  read मर्डितारं, which is stored. Counts: two reads of 13 verses, one difference, one slip
  corrected from the Pada and the witness, no verse left doubtful.
