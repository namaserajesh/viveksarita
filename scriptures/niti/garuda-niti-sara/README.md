# Garuda Purana Niti-sara: chapter 108 only

The *Garuda Purana Niti-sara* (नीतिसारः, the name as the chapter's own colophon gives it in
बृहस्पतिप्रोक्तनीतिसारनिरूपणम्): chapter 108 only, 29 verses, in one file,
[`chapter-108.md`](chapter-108.md). Chapters 109 to 115 are not stored yet. This chapter is the trial
chapter for the Puranas conduct chapters (GitHub issue #234, batch C1); the other seven chapters wait
for review of this one.

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-29 from page images. Stage 3
(meanings), stage 4 (indexes and cautions) and stage 5 (review) are not done, and no English line is
stored. The text is registered in `docs/texts.json` with `released: false`, in the `reading` layer,
so no verse is offered as guidance and none carries a `Guide:` line.

**What the chapter is.** Suta speaks (सूत उवाच before verse 1, in both prints; the speaker line is
not stored as a verse). Verse 1 promises the Niti-sara; verse 10 says Brihaspati spoke it to
Surendra (Indra). The colophon names the chapter बृहस्पतिप्रोक्तनीतिसारनिरूपणम्, "the setting out
of the Niti-sara spoken by Brihaspati", chapter 108 of the Achara kanda of the first part of the
Purva khanda. The verses judge company, time, friends and servants, and then wives, good and bad,
in the terms of their time (108.18 to 108.24 and 108.27). Those verses will need caution lines at
stage 4; none is written yet, and the text is unreleased.

## Numbering

By chapter and verse (`Garuda Niti-sara 108.1`): the base print's chapter number and its verse
numbers 1 to 29, with no number missing or doubled. The witness numbers the same chapter 108 but
has 28 verses, because it does not have the base print's verse 28; its verse 28 is the base print's
29. Quote the Sanskrit with the number.

## Edition and conventions

- **Base:** the Garuda Mahapurana printed at Mumbai by Kshemaraja, son of Shrikrishnadasa, at the
  Shri Venkateshwar Steam Press. The title page carries no year; the closing colophon (leaf n544)
  gives Samvat 1963 and Shaka 1828, which fall in 1906 to 1907 CE. Chapter 108 is on folio 69,
  leaves 157 and 158 of the scan (archive.org `garudamahapurana1906`; leaf here is the scan leaf
  as numbered in the batch A1 and B1 reports). Anusvara and visarga dots are clear on both leaves.
- **Witness:** the Garudapuranam edited and published by Jivananda Vidyasagara Bhattacharya,
  Calcutta, Sarasvati Press, 1890 (archive.org
  `kakp_garuda-purana-jibananda-vidyasagara-1890-jivananda-vidyasagar-calcutta`), chapter 108 on
  printed pp. 266 to 268, leaves n285 to n287, read once and compared verse by verse. Its
  colophon reads इति गारुडे महापुराणे नीतिसारे अष्टाधिकशततमोऽध्यायः.
- **Two reads, one agent.** The base leaves were read twice separately on 2026-12-29, in two
  separate transcription files, by the same agent. They are not independent readers, so no verse
  is `print-checked`; the highest status here is `witness-checked`. The two reads differed at two
  places only, 108.19 (मङ्गलैर्युताः against मङ्गलैर्युक्ता) and 108.27 (सेन्या against सेव्या); a
  third look at the enlarged page settled both as मङ्गलैर्युक्ता and सेव्या, as the witness also has
  them. A third look also settled 108.22 as उत्तरोत्तरवादास्या, 108.3 as संप्रतिं, 108.19 as
  अल्पभाषी and 108.20 as त्वृतुकामिनी, all as printed.
- **No word is changed on judgment.** The stored text is the base print's throughout, odd forms
  included. Every reading where the witness differs in words is on that verse's Check line, with
  the base kept. A difference of spelling, sandhi, word division or danda alone is not listed.
- **Marks and line breaks.** The base print runs the verses on and sets a double danda at each
  half verse; the verses are stored one half verse to a line, the half verse ending with a single
  danda and the verse with ॥ N ॥ in Devanagari digits, as the library writes them. Verses 27 and
  28 are in a long meter and are stored in four and three lines. The first line of 108.27 counts
  20 syllables against 21 in its other three lines, as the base print sets it; that count is
  recorded in `tools/known.py`, not corrected. The parentheses and the question
  mark the base print sets in 108.28 are kept as printed.
- **Not stored:** the speaker line सूत उवाच, the chapter colophon, the margin headings, and the
  base print's footnotes. Two footnotes bear on this chapter and are named on the Check line of
  108.19: हितास्नाता and भाषिणी as other readings. The other footnotes on folio 69 belong to
  chapter 107.
- **Chanakya parallels not checked.** Many Niti-sara verses also stand in the Chanakya Niti, but
  no pre-1930 Chanakya print was opened in this build, so no parallel is named. Each Check line
  says so.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | Garuda Mahapurana, Shri Venkateshwar Steam Press, Mumbai, Kshemaraja son of Shrikrishnadasa; colophon Samvat 1963, Shaka 1828 (1906 to 1907 CE), leaf n544; chapter 108 on folio 69, leaves 157 and 158; archive.org `garudamahapurana1906` (edition `khemraj-garuda-purana-1906`) | Public domain by the library's pre-1930 rule; the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | Garudapuranam, ed. Jivananda Vidyasagara Bhattacharya, Sarasvati Press, Calcutta, 1890; chapter 108 on printed pp. 266 to 268, leaves n285 to n287; archive.org `kakp_garuda-purana-jibananda-vidyasagara-1890-jivananda-vidyasagar-calcutta` | Public domain by the library's pre-1930 rule; compared verse by verse, its readings recorded on the Check lines and never adopted |

No e-text was used for the text. The witness scan's text layer is empty; the chapter was found
from the contents and the chapter headings on the page images.

## Verification

| Status | Count |
|---|---|
| print-checked | 0 (the two base reads are by one agent, not independent readers) |
| witness-checked | 28 |
| single-source | 0 |
| doubtful | 1 (108.28: the witness does not have the verse, and the base print sets a parenthetical passage and a question mark in it, so its wording is unsettled) |

**Verses where the witness differs in words, the base kept:** 108.1, 108.3, 108.8, 108.9, 108.10,
108.13, 108.19, 108.20, 108.21, 108.23, 108.27 and 108.29, and 108.28, which the witness does not
have. Each reading is on that verse's Check line. At 108.3 the witness reading दुष्टस्य चैव is the
one the sense expects, against the base print's अदुष्टस्य तु; the base is kept pending review, and
a change there needs the reviewer's word, with the witness as its ground.

## Corrections log

- **2026-12-29, ingest.** The 29 verses were transcribed from the page images of folio 69 (leaves
  157 and 158) twice, in two separate files, by the same agent, and the two transcriptions were
  compared by script: they differ at 108.19 and 108.27 only, settled by a third look as above.
  Because one agent made both reads, they do not count as independent reads.
- **2026-12-29, witness.** The Jivananda print of 1890, printed pp. 266 to 268, was read once and
  compared verse by verse: 12 verses differ in words, one verse (108.28) is absent there, and the
  rest agree in words. No Sanskrit letter was changed from the witness.
- **2026-12-29, correction of the batch B1 report.** The B1 row for this chapter gave folio 70 and
  a sample verse नीतिसारं प्रवक्ष्यामि बृहस्पतिमुखोद्गतम् । शृणु शक्र महाबाहो धर्मार्थकाममोक्षदम् ॥ १ ॥.
  The page (folio 69, leaf 157) reads सूत उवाच ॥ नीतिसारं प्रवक्ष्यामि अर्थशास्त्रादिसंश्रितम् ।
  राजादिभ्यो हितं पुण्यमायुःस्वर्गादिदायकम् ॥ १ ॥, and that is what is stored. The B1 sample
  verse and folio were wrong.
- **2026-12-29, registration.** The text was registered as unreleased in the `reading` layer, with
  the Khemraj print as its base edition. No meanings, indexes or caution lines were written.

## Not yet done

- **Stage 3:** our own one-line English for each verse, written from the Sanskrit, then compared
  with a pre-1930 translation.
- **Stage 4:** Index A, Index B, the do-not-use list, MAP rows and caution lines. Caution leads
  for whoever writes that list: 108.5 judges people by caste and calling; 108.18 to 108.24 and
  108.27 judge wives, and 108.27 and 108.28 speak of women in harsh terms; 108.11 promises that
  a rite destroys great sin. No verse of this text should be quoted in a group before stage 4.
- **Chapters 109 to 115** of the Niti-sara, after review of this chapter.
- **Chanakya parallels**, from a pre-1930 print opened for the purpose.
- **An independent second read** of folio 69, which alone could raise verses to `print-checked`,
  and a decision on 108.3 and 108.28.
