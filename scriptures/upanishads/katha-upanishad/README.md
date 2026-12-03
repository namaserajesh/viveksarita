# Katha Upanishad: the whole text

The *Katha Upanishad* (काठकोपनिषत्, as the 1910 base print titles it), of the Katha school of the Black Yajurveda: two
adhyayas of three vallis each, 119 verses, all stored, one file per valli:

| Adhyaya, valli | File | Verses |
|---|---|---|
| 1.1, प्रथमा वल्ली | [`adhyaya-1-valli-1.md`](adhyaya-1-valli-1.md) | 29 |
| 1.2, द्वितीया वल्ली | [`adhyaya-1-valli-2.md`](adhyaya-1-valli-2.md) | 25 |
| 1.3, तृतीया वल्ली | [`adhyaya-1-valli-3.md`](adhyaya-1-valli-3.md) | 17 |
| 2.1, चतुर्थी वल्ली | [`adhyaya-2-valli-1.md`](adhyaya-2-valli-1.md) | 15 |
| 2.2, पञ्चमी वल्ली | [`adhyaya-2-valli-2.md`](adhyaya-2-valli-2.md) | 15 |
| 2.3, षष्ठी वल्ली | [`adhyaya-2-valli-3.md`](adhyaya-2-valli-3.md) | 18 |

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-03, run as one job as the build rules allow, on the
decisions recorded on GitHub issue #114 (Rajesh Namase, 2026-12-03: base, witnesses, numbering, check level). No
meanings, indexes, cautions or guide lines yet: those are stages 3 to 5. The text is registered in `docs/texts.json` with
`released: false`, so only a preview build shows it.

**Layer.** Registered in the `reading` layer, so no verse is offered as guidance until a verse is chosen for the Guide
with a `Guide: yes` line, a separate later step.

**Five verses are also in the Vedic selection.** Katha 1.1.20, 1.1.21, 1.1.27, 1.2.2 and 1.3.14 were stored in
`../../vedic/upanishads.md` before this text existed and are cited from there by MAP.md, its indexes and the guide (as
"Katha Upanishad 1.3.14"). Those blocks stay where they are, as the guide-layer copies, as with the Isha Upanishad; the
verses here are separate blocks with their own ids (`Katha 1.3.14`), so no citation changes. The words agree in all five.
The spelling differs twice: 1.1.20 is written there मनुष्येऽस्तीत्येके, as the 1911 Basu print sets it, where this print
breaks the line after मनुष्ये and sets no avagraha; 1.2.2 is written there सम्परीत्य, here संपरीत्य. The four selection
verses other than 1.2.2 rest on the 1911 Basu print; this whole text rests on the 1910 print, the base of 1.2.2 there.

## Numbering

Adhyaya, valli and verse (`Katha 1.2.2`), in the numbering of Shankara's text as the base print sets it: 29, 25 and 17
verses in the first adhyaya, 15, 15 and 18 in the second, 119 in all, the count expected (issue #114). Some books count
the six vallis straight through (1.2.2 = 2.2, 2.3.14 = 6.14); the 1911 Basu print numbers the second adhyaya as vallis
IV to VI, with the same verse numbers in every valli. The base print numbers the closing peace chant (सह नाववतु) of the
last valli as its verse 19; it is not part of the text and is not stored, so 2.3 has 18 verses here. The print sets no
verse number at eleven verses (1.1.17, 1.1.23, 1.2.1, 1.2.10, 1.2.15, 1.2.23, 2.1.8, 2.1.9, 2.1.12, 2.1.13, 2.2.13); they
are numbered by their place, as the witnesses number them, and each Check line says so.

## Edition and conventions

- **Base:** the mantras of the Katha in the 1910 Vani Vilas print of Shankara's commentary (below), printed in large type
  among the commentary, printed pp. 131 to 230. Only the mantra text is taken; the commentary is not stored.
- **Two reads.** Every verse was read from the page images twice, independently (2026-12-03): reader A and reader B,
  separate agents in fresh context, each given only the page images, the page map and the conventions, and neither seeing
  the other's transcription. Compared letter by letter (ignoring spaces), the two reads match on 95 verses; on 18 more they
  agree on every letter and differ only at a damaged visarga or anusvara; they differ at a letter on 6 (see the corrections
  log), each settled by a third, enlarged look at the page and by the witnesses.
- **Marks the scan does not show.** The base print often prints no anusvara where the grammar and every witness have one
  (सर्ववेदस for सर्ववेदसं), and often only one dot of a visarga or none. Both readers transcribed only what the page
  shows and listed each expected mark. The missing marks are supplied in the stored text: anusvara or visarga where the
  witnesses have them (an anusvara where a witness writes ꣳ or a class nasal), 240 marks in 97 verses, each named on its
  verse's Check line. GRETIL's e-text was used, by script, only to find the places; every supplied mark rests on Roer's
  print, which shows each one (at 2.2.14 the nasal of कथं is unclear there; Basu has it), and on Basu's, which agrees.
  Basu prints no visarga at two places where the base shows a damaged one (1.3.2 यः, 2.1.11 मृत्योः); the base is kept. A verse with a
  supplied mark is at most `witness-checked`, since the stored text then differs from what the page shows.
- **Vedic nasal sign:** the print writes ꣳ in places (तꣳ ह, अग्निꣳ); it is written ं, the library's rule outside the Isha
  Upanishad (`../../vedic/README.md`, Numbering and editions).
- **Spelling, word division and avagraha follow the print** (तंह, उशन्ह, निरिन्द्रियाः, गूढोऽत्मा in 1.3.12), and so do its
  pausa forms where words stand apart (सूर्यः अस्तं in 2.1.9, मनुष्ये / अस्तीत्येके in 1.1.20). The witnesses differ in
  spelling throughout: Roer writes class nasals for anusvara, doubles consonants after a reph (कर्म्म, सूर्य्य), writes व
  for ब and adds avagraha; Basu writes ꣳ before sibilants and joins words by sandhi. Such differences are not listed one by
  one; a Check line names only readings that differ in words.
- **Line breaks** follow the print: most verses in four lines, some prose verses and the longer ones in two, three, five or
  six. A hyphen at a line end is the print's.
- **Marks:** each verse ends ॥ N ॥ in Devanagari digits, as the library writes them, also where the print's number is
  missing or set close (॥ २॥); the print's dandas inside a verse are kept. 1.3.17 keeps the print's repeated closing words
  (तदानन्त्याय कल्पत इति), which mark the end of the first adhyaya.
- **Not stored:** Shankara's commentary, the colophons of each valli and adhyaya, and the peace chant numbered 2.3.19.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *Works of Sri Sankaracharya* vol. 4 (Isha, Kena, Katha and Prasna with Shankara's commentary), Vani Vilas Press, Srirangam, 1910, archive.org `wg1059` (edition `vani-vilas-sankara-works-4-1910`), the Katha mantras on printed pp. 131 to 230 (PDF pp. 150 to 249), read from the grayscale page images (JP2, about 600 dpi) | Public domain (published 1910); the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | *The Isa, Kena, Katha, Prasna, Munda, Mandukya Upanishads* with Shankara's commentary, ed. E. Roer, Bibliotheca Indica vol. 8, Calcutta, 1850, archive.org `in.ernet.dli.2015.345131`, the Katha mantras on PDF pp. 79 to 164, page images read once | Public domain; compared, nothing copied beyond what the base holds |
| Witness | *Isa, Kena, Katha, Prasna, Mundaka and Mandukya Upanisads*, ed. B. D. Basu, with Madhva's commentary, Panini Office, Allahabad, 1911, archive.org `isakenakathapran00basu`, the Katha on PDF pp. 72 to 151, page images read once | Public domain; Madhva's recension, whose variants are recorded and never adopted |
| Comparison e-text | GRETIL, *Kathopanisad* (`sa_kathopaniSad`), CC BY-NC-SA | Compared by script, never stored (CONTRIBUTING rule 4) |

Sanskrit Wikisource's Katha pages copy a restricted e-text (`../../vedic/README.md`, Sources and rights) and were not used.

## Verification

| Status | Count |
|---|---|
| print-checked | 16 (both reads match letter for letter, no mark supplied, no correction) |
| witness-checked | 102 (a supplied mark, a damaged mark the reads took differently, or a letter settled from the witnesses) |
| single-source | 0 |
| doubtful | 1 (2.2.13: नित्यो नित्यानां in the base against नित्योऽनित्यानां in both witnesses and GRETIL; see its Check line) |

By valli: 1.1, 3 print-checked and 26 witness-checked; 1.2, 6 and 19; 1.3, 3 and 14; 2.1, 1 and 14; 2.2, 2 and 12 with 1
doubtful; 2.3, 1 and 17.

**Recorded readings of the witnesses, the base kept.** Roer (Shankara's text): 1.1.19 स्वर्ग्योऽयम्; 1.1.22 सुविज्ञेयम्;
1.2.4 बहवो लोलुपन्तः; 1.2.8 अनुप्रमाणात्; 1.2.16 एतदेवाक्षरं (second line); 1.2.20 धातुः प्रसादात्; 1.2.23 वृणुते; 1.2.25
ओदनं; 1.3.10 मनसश्च; 1.3.12 गूढोत्मा (unclear); 2.2.13 नित्योऽनित्यानां; 2.3.8 यज्ज्ञात्वा; 2.3.10 विचेष्टते; 2.3.15
मर्त्यो मृतो and एतावदनुशासनं. Basu (Madhva's text): 1.1.4 तात; 1.1.22 सुविज्ञेयम्; 1.1.27 जीविस्यामो (a misprint);
1.2.2 योगक्षेमान्; 1.2.4 बहवो लोलुपन्तः; 1.2.11 क्रतोरानन्त्यम्; 1.2.16 एतदेवाक्षरं; 1.2.20 धातुः प्रसादात्; 1.3.2 शकेमसि;
1.3.3 रथमेव च; 1.3.12 गूढाऽत्मा; 2.1.1 प्रत्यागात्मानम् (a misprint); 2.2.13 नित्योऽनित्यानां; 2.3.4 स्वर्गेषु; 2.3.8
यज्ज्ञात्वा; 2.3.12 तदुपलभ्यये (a misprint); 2.3.15 एतावदनुशानम्, without हि; 2.3.18 विदध्यात्मेव. Where Roer differs in
words, the base agrees with GRETIL, and in 1.1.22, 1.2.4, 1.2.16 and 2.3.15 with Shankara's own commentary on the page,
except at 2.2.13, which stays `doubtful`.

## Index A, Index B and lines not to use in groups

None yet. Choosing lines for the Guide, with their indexes and cautions, is stage 4.

## Corrections log

- **Ingest, two reads (2026-12-03):** reader A and reader B, fresh-context agents, read every mantra from crops of the
  grayscale page images, each without seeing the other's work, after a page map (verse to page) was drawn from contact
  sheets of the scan. Compared by script, ignoring spaces: 95 verses match letter for letter, 18 differ only at a damaged
  visarga or anusvara (reader A wrote a visarga where one dot shows, reader B none), and 6 differ at a letter:
  - **1.1.23:** reader A read भूमेर्महदायतनन, reader B भूमेर्महदायनन. A third, enlarged look shows two न after य: the
    print's misprint for आयतनं. Corrected from Roer and Basu.
  - **1.1.25:** reader A read दुर्लभा, reader B दुलर्भा. A third look shows the reph set over भा, a displaced reph.
    दुर्लभा stored, as both witnesses read.
  - **1.2.7:** reader A read विदुः, reader B विद्यु. A third, enlarged look could not settle the conjunct. Roer, Basu and
    GRETIL read विद्युः, which is stored; Shankara's commentary on the page glosses न विदुः.
  - **1.3.13:** reader A read वाङ्मनसी, reader B वाङ्मनमी. A third look shows म, a misprint; मनसी stored from both witnesses.
  - **2.2.2:** reader A read सद्धोता, reader B सद्होता. A third look reads the ligature as द्ध, the sandhi form both
    witnesses print.
  - **2.3.16:** reader A read विष्वङ्ङन्या, reader B विष्वड्डन्या. The dots of ङ do not show in the scan; ङ्ङ stored, as
    both witnesses read.
- **Misprints both readers saw, corrected (2026-12-03),** each from Roer's and Basu's prints:
  - **1.1.13:** श्रद्धानाय, a syllable short, corrected to श्रद्दधानाय.
  - **1.1.17:** निचाय्य माꣳ, corrected to निचाय्येमां (Shankara's commentary on the page: निचाय्य ... इमां).
  - **2.1.8:** अरण्योर्निर्हितो, with a reph over हि, corrected to निहितो (Basu's gloss: निहितः).
  - **2.1.12:** ईशान, with no o-sign, corrected to ईशानो.
  Each verse is `witness-checked`, since the base differs at that letter.
- **Kept as printed, though they look odd:** 1.1.13 भजन्त (both witnesses agree); 1.3.12 गूढोऽत्मा, with the avagraha the
  print sets; 2.3.10 विचेष्टति (Basu and GRETIL agree; Roer reads विचेष्टते).
- **Page map:** 1.1.23 lies wholly on PDF p. 165, as both readers noted.
- **Conventions applied to the print** (listed under Edition and conventions): 240 anusvara and visarga marks supplied from
  the witnesses; ꣳ written ं; verse numbers written ॥ N ॥, eleven of them missing in the print.

## Not yet done

- **Meanings (stage 3), indexes and cautions (stage 4), and the fresh-context review (stage 5).**
- **2.2.13:** whether Shankara's text read नित्यो नित्यानां (the base and its commentary) or नित्योऽनित्यानां (Roer,
  Basu, GRETIL) is open; another print of Shankara's commentary (the Anandashrama edition, for one) would settle it.
- **Introduction and release:** a hand-written introduction before release; release is then a change of `released` to true
  in `docs/texts.json`, together with a sentence on this copy in the `changes` of `vani-vilas-sankara-works-4-1910` in
  `docs/editions.json`, kept out until then because the public Sources page prints that field.
- **Cover:** none painted; the shelf shows the cover drawn from the text's own numbers (`cover: null`).
