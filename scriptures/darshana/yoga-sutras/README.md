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

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-02, run as one job as the build rules allow. Stage 3
(meanings) done 2026-12-03: every sutra has our one-line English (see Meanings below). There are no indexes, MAP rows,
cautions or guide lines yet (stage 4), and no fresh-context review (stage 5). The text is registered with `released: false`, so only a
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
| Meanings | Our own one-line English (`EN (ours)`), 2026-12-03, checked against the public-domain translations below | CC BY-SA 4.0, as the repository's meanings |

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

## Meanings

Each sutra carries one line of our own plain English (`EN (ours)`), written fresh from the Sanskrit on 2026-12-03 and
then checked against three public-domain translations: J. H. Woods, *The Yoga-System of Patanjali*, Harvard Oriental
Series 17 (1914), whose translation of the sutras without the commentary is on printed pp. xxx to xli (archive.org
`yogasystemofpata00wooduoft`); Swami Vivekananda, *Raja Yoga* (1896), its translation of the aphorisms (archive.org
`RajaYogaAndPatanjalisYogaAphorisms`); and Rajendralala Mitra's translation with Bhoja's commentary (the print named
under Sources, archive.org `yogaaphorismspa00malwgoog`). No wording is taken from any of them, and no translation still
in copyright was consulted. A technical word (citta, samadhi, klesha, ishvara, kaivalya and the like) keeps its Sanskrit
name with a short gloss in parentheses the first time it appears in each pada. The sutras are terse and lean on the
commentaries for their sense; where a few words must be supplied to make an English sentence, they are the fewest the
Sanskrit needs. The claims of powers in pada 3 (3.16 to 3.49) and the results promised in 2.35 to 2.45 are translated
as the text states them; whether any line may be offered as guidance, and which need a caution, is for stage 4.

Vivekananda's 1896 text numbers the third pada one higher from 3.22 on (his 3.22 is a sutra on the disappearance of
sound and the like, which the 1904 print's sutra list does not have) and the fourth pada differently in places; his
numbers below are his own.

**Where the sutra is ambiguous or the translators differ** (14 places; our line gives the most literal sense that can
be defended):

- **1.11, असंप्रमोषः:** literally "not stealing away". Woods (p. xxx) reads "not-adding-surreptitiously" to the object;
  Vivekananda (1.11) and Mitra (1.11, "the not letting go") read the object as not slipping away. Ours keeps the
  literal image: the object is "not stolen away".
- **1.19, भवप्रत्ययः:** Woods (p. xxxi, "caused by worldly [means]") and Mitra (1.19, "the world is the cause") take
  भव as worldly existence; Vivekananda (1.19) takes it as the cause of rebirth. Ours says "becoming (bhava), their very
  mode of existence".
- **2.30, अपरिग्रहः:** Woods (p. xxxv) has "abstinence from acceptance of gifts", Vivekananda (2.30) "non-receiving";
  the word means not grasping or not taking. Ours: "not grasping at possessions".
- **2.36, क्रियाफलाश्रयत्वम्:** Woods (p. xxxvi) has "actions and consequences depend upon him"; Vivekananda (2.36)
  reads a power to gain the fruits of work without the work. Ours stays with the words: actions and their fruits
  "come to rest on that person".
- **2.39, जन्मकथंतासंबोधः:** Woods (p. xxxvi) has "illumination upon the conditions of birth"; Vivekananda (2.39) has
  "the memory of past life". Ours: understanding of "the how and why of one's births".
- **2.47, अनन्त:** Woods (p. xxxvi) keeps "Ananta" as a name (the serpent of the commentaries); Vivekananda (2.47) has
  "the unlimited". Ours: "the endless (ananta)", which allows both.
- **2.51, बाह्याभ्यन्तरविषयाक्षेपी:** Woods (p. xxxvi) has the fourth breath control "transcends" the outward and
  inward; Vivekananda (2.51) has it restrain the breath "by reflecting on" an outward or inward object. Ours: it
  "leaves behind" the outward and inward range, as आक्षेपी (throwing aside) suggests.
- **3.19, प्रत्ययस्य:** the sutra says only "of the idea". Woods (p. xxxviii) has samyama on "a presented-idea";
  Vivekananda (3.19) has "the signs in another's body". Ours: "another's idea".
- **3.31, स्थैर्यम्:** steadiness of what? Woods (p. xxxviii) supplies the mind ("motionlessness of the mind-stuff");
  Vivekananda (3.32 in his numbering) supplies the body. Ours says only "steadiness", as the sutra does.
- **3.39, उत्क्रान्तिः:** Woods (p. xxxix) supplies "[at death] the upward flight"; Vivekananda (3.40) reads a power
  over the moment of death. Ours: "passes upward (utkranti) at death".
- **3.43, बहिरकल्पिता वृत्तिः:** Woods (p. xxxix) has "an outwardly unadjusted fluctuation"; Vivekananda (3.44) has
  "real modifications of the mind, outside of the body". Ours: a movement of mind "outside the body and not merely
  imagined".
- **3.54, सर्वथाविषयम्:** Woods (p. xl) has "has all times for its object"; the word reads "having every manner as
  its object". Ours: "in every way".
- **4.29, धर्ममेघः:** the name of this samadhi is opaque; Woods (p. xli) has "Rain-cloud of [knowable] things",
  taking धर्म as the knowable things. Ours keeps the name with a literal gloss, "cloud of dharma", and does not choose
  between the readings.
- **4.33, क्रमः:** a dense definition of sequence; Woods (p. xli) has "the positive correlate to the moment ...
  is a sequence". Ours is a literal rendering and may read hard; the commentaries are needed for its full sense.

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

- **Indexes, MAP rows, cautions and guide lines** (stage 4), and the fresh-context **review** (stage 5).
- **Introduction**, hand-written, before release; release is then a change of `released` to true in
  `docs/texts.json`.
- **Cover:** none painted; the shelf shows the cover drawn from the text's own numbers (`cover: null`).
