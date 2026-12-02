# Yoga Sutras of Patanjali: the whole text

The *Yoga Sutras* (पातञ्जलयोगसूत्राणि, as the 1904 print titles them) of Patanjali: 195 sutras in four padas, all
stored, one file per pada:

| Pada | File | Sutras |
|---|---|---|
| 1, समाधिपादः | [`samadhi-pada.md`](samadhi-pada.md) | 51 |
| 2, साधनपादः | [`sadhana-pada.md`](sadhana-pada.md) | 55 |
| 3, विभूतिपादः | [`vibhuti-pada.md`](vibhuti-pada.md) | 55 |
| 4, कैवल्यपादः | [`kaivalya-pada.md`](kaivalya-pada.md) | 34 |

Added 2026-12-02 (Rajesh Namase, 2026-12-02: "Patanjali Yog Sutras we must add"). The book is the root text of the
Yoga school, one of the darshanas, so it sits in `darshana/` beside the Sarvadarshanasangraha, whose last chapters
survey the same school.

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-02, run as one job as the build rules allow. The
Sanskrit is stored and checked; there are **no English meanings yet** (stage 3), no indexes, MAP rows, cautions or guide
lines (stage 4), and no fresh-context review (stage 5). The text is registered with `released: false`, so only a
preview build shows it.

**Layer.** Registered in the `reading` layer of `docs/texts.json` for now, so no sutra is offered as guidance before it
has a meaning and a review. Whether the text moves to the `guide` layer, or promotes chosen sutras with `Guide: yes`,
is a decision for the curation stage.

## Numbering

Pada and sutra (`Yoga Sutras 2.46`), as the 1904 print numbers its sutra list: 51, 55, 55 and 34 sutras, 195 in all,
the count of the text read with Vyasa's commentary. Mitra's print of the text read with Bhoja's commentary has the same
order but numbers the fourth pada one lower in the sutras compared here (its 4.16 is 4.17 here, its 4.31 is 4.32);
where a Check line cites it, Mitra's number is given.

## Edition and conventions

- **Base:** the sutra list (सूत्रपाठ) printed at the end of the 1904 Anandashrama edition (below), printed pp. 1 to 5
  (scan leaves 283 to 287). It gives the sutras of the text with Vyasa's commentary, as the same volume prints them in
  full with Vyasa and Vachaspati.
- **Two reads.** Every sutra was read from the page images twice, independently (2026-12-02): reader A, the ingesting
  worker, from crops of the 3301-pixel page images; then reader B, a fresh agent given only the page images and the
  conventions, without seeing reader A's transcription. Compared letter by letter, the two reads match on 194 sutras
  and differ on one (1.50; see the corrections log).
- **Spelling and word division follow the print:** anusvara where it sets one (संप्रज्ञातः, संयमः), its joined words
  and its spaces (तत्स्थतदञ्जनता समापत्तिः, तथा रूढोऽभिनिवेशः), its double avagraha (दृश्यस्याऽऽत्मा, चाऽऽशिषो).
  The old ligature forms of the type (प्र, त्पि) are written in standard Unicode.
- **Marks:** each sutra ends with its number, written ॥ १ ॥ as the print sets it. The ॐ and danda that open the list
  before 1.1, the pada headings and closing lines, and the closing line of the list (समाप्तोऽयं
  श्रीमत्पतञ्जलिप्रणीतो योगसूत्रपाठः) are not stored.
- **Not stored:** the commentaries of Vyasa, Vachaspati and Bhoja that the same volume prints.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *Patanjalayogasutrani* (with Vyasa's commentary and Vachaspati's gloss, and with Bhoja's Rajamartanda), ed. Kashinath Shastri Agashe, Anandashrama Sanskrit Series 47, Anandashrama Press, Poona, 1904 (title page: शालिवाहनशकाब्दाः १८२६, ख्रिस्ताब्दाः १९०४), archive.org `pys-agase-1904` (edition `agashe-yogasutras-1904`), the sutra list at the end, printed pp. 1 to 5 (leaves 283 to 287) | Public domain (published 1904); the Sanskrit is copied from the page images, never from an e-text |
| Witness, every sutra | Sanskrit Wikisource योगसूत्रम्/पादः १ to पादः ४ (revisions 75719, 31155, 31156, 31157), compared by script | Compared, never stored: see the provenance finding below |
| Witness, where those two differ | *The Yoga Aphorisms of Patanjali, with the commentary of Bhoja Raja*, ed. and tr. Rajendralala Mitra, Bibliotheca Indica, Baptist Mission Press, Calcutta (issued 1881 to 1883; the scan's catalog record dates it 1881), archive.org `yogaaphorismspa00malwgoog`, Sanskrit part, page images read once | Public domain; compared, nothing copied beyond what the base holds |
| Meanings | None yet (stage 3) | |

**Why the base is a print, not Wikisource (provenance finding, 2026-12-02).** The four Wikisource pages
योगसूत्रम्/पादः १ to ४ were each created in one edit, a whole pada at a time, minutes apart on 2012-03-06 (first
revisions 29082, 29084, 29086, 29087), with no source named, and they carry the marks of a converted ITRANS e-text:
भुउमिक for भूमिक (1.30), र्तंभरा for ऋतंभरा (1.48), the stray full stops of चित्तविक्षेपास्. (1.30) and संकरः.तत्
(3.17), and final म् written apart before vowels throughout. The likeliest source is an e-text such as the
sanskritdocuments.org Yoga Sutra file, whose terms forbid reposting; that site refused our script (HTTP 403), so the
match was not confirmed and was not pursued. The page योगसूत्राणि (भाष्यसहितम्) names Agashe's edition as its basis but
was pasted whole in one edit (revision 43178, 2015). As with the Upanishads (`../../vedic/README.md`, Sources and
rights), no such page is stored: the text rests on the 1904 print, and the 2012 pages serve only as an independent
witness, compared and never copied. A later edition of the same series, the third (archive.org
`in.ernet.dli.2015.311724`, dated Shaka 1854, that is 1932), was found first and set aside: it is not yet in the public
domain everywhere, and its scan is of low resolution.

## Verification

| Status | Count |
|---|---|
| print-checked | 191 |
| witness-checked | 4 (1.44 and 1.45: a last letter cut by the edge of the scan; 1.50 and 3.24: a misprint of the print corrected from both witnesses) |
| single-source | 0 |
| doubtful | 0 |

Every sutra was compared with the Wikisource e-text: 151 agree after spelling and word division are set aside, and
the other 44 differ by word division, punctuation or spelling only, except for four slips of the e-text (1.9, 1.30,
1.48, 3.18), the two misprints of the print (1.50, 3.24) and seven sutras where the e-text words differently (1.33,
2.54, 3.35, 4.17, 4.24, 4.25, 4.32). Those nine sutras, and 3.30, 4.18 and 4.34, were read in Mitra's print. Mitra
agrees with the base at 1.33, 4.17, 4.24, 4.25 and 4.32, where the e-text differs. At 2.54, 3.35 and 4.18 Mitra gives
the wording of the text read with Bhoja's commentary; the base keeps the wording of the text read with Vyasa's, and
each Check line records the variant.

## Index A, Index B and lines not to use in groups

None yet. Choosing lines, with their indexes and cautions, is stage 4, after the meanings.

## Corrections log

- **Ingest, two reads (2026-12-02):** reader A transcribed all 195 sutras from crops of the page images of leaves 283 to
  287; reader B, a fresh agent given only the page images and the conventions, transcribed them without seeing reader
  A's work. The two transcriptions match letter for letter on 194 sutras. They differ once:
  - **1.50, प्रतिबन्धी:** reader A read प्रतिबन्धी, reader B प्रतिवन्धी. A third look at full resolution shows व,
    without the inner stroke that this type gives ब elsewhere on the page: the print has the misprint प्रतिवन्धी, and
    reader A had read the word as expected. प्रतिबन्धी is stored, as the Wikisource e-text and Mitra's print (printed
    p. 29, leaf n375) read; the sutra is witness-checked.
- **3.24, बलेषु:** both reads have वलेषु, with व where the same sutra sets ब in हस्तिबलादीनि. बलेषु is stored, as the
  e-text and Mitra's print (printed p. 73, leaf n419) read, Mitra's gloss repeating बलेषु; witness-checked.
- **1.44 and 1.45:** the scan cuts the last letter of the first two lines of leaf 284 (एतयैव, सूक्ष्मविषयत्वं, its
  anusvara partly visible). Both reads agree, and the e-text has both words; witness-checked, because part of a letter
  is not on the page image.
- Hesitations noted by the readers and settled on enlargement, with the reads agreeing: क्षुत्पिपासा (3.30), set as
  the old ligature that looks like क्षुतिपपासा at a glance; बहिरकल्पिता (3.43), which looks like बाहिर at strip size;
  वितर्का (2.34), with a broken त; ल at a line break that looks like ळ (3.20, 4.11); पूर्वक without a visarga before
  इतरेषाम् (1.20), as printed.
- **Conventions applied to the print** (listed under Edition and conventions): the opening ॐ and danda left out;
  headings and closing lines not stored. No word of the print is changed apart from the two misprints above.

## Not yet done

- **Meanings** (stage 3): our one-line English for each sutra, checked against public-domain translations.
- **Indexes, MAP rows, cautions and guide lines** (stage 4), and the fresh-context **review** (stage 5).
- **Introduction**, hand-written, before release; release is then a change of `released` to true in
  `docs/texts.json`.
- **Cover:** none painted; the shelf shows the cover drawn from the text's own numbers (`cover: null`).
