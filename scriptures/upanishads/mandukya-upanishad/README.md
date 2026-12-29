# Mandukya Upanishad: the whole text

The *Mandukya Upanishad* of the Atharvaveda: 12 mantras, all stored, in one file, [`mandukya.md`](mandukya.md).
Gaudapada's karikas, which the prints interleave with the mantras, are not part of this text (decision on GitHub issue
#114); they are stored separately as the [Mandukya Karika](../mandukya-karika/README.md).

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-14, run as one job as the build rules allow, on the
decisions recorded on GitHub issue #114 (Rajesh Namase, 2026-12-03: the 1910 Vani Vilas print of Shankara's text as
the base of the Katha, Mundaka, Prashna and Mandukya, with Roer's and Basu's prints as witnesses; Rajesh Namase,
2026-12-14: the overnight run). Stage 3 (meanings) done 2026-12-14: every mantra has our one-line English (see
Meanings below). Stage 4 (indexes) done 2026-12-15: Index A (4 mantras), Index B (4 rows, 5 mantras) and the
do-not-use list below, with two MAP.md rows where the fit is clear. Stage 5 (a fresh-context review) done 2026-12-22:
the 12 mantras were read again, twice independently, from a clearer scan of the same print, and the review's fixes to
the text, the meanings, the statuses and the caution lines were applied the same day by a separate worker (see the
corrections log). The introduction below was approved by Rajesh Namase on 2026-12-22. The text is registered in
`docs/texts.json` and released to the public site on 2026-12-29 (Rajesh Namase, 2026-12-29); it has no guide
lines and no painted cover.

**Name.** The print's title leaf names it माण्डूक्योपनिषत् (सगौडपादीयकारिका ॥ माण्डूक्योपनिषत् ॥
श्रीमच्छङ्करभगवत्पादविरचितेन भाष्येण सहिता), read from the page image, so the registry carries that Devanagari title.

**Layer.** Registered in the `reading` layer, so no mantra is offered as guidance until a mantra is chosen for the Guide
with a `Guide: yes` line; none is proposed in stage 4 (see Guide lines below).

## Introduction (approved by Rajesh Namase, 2026-12-22)

*Written 2026-12-15 for the text's Reading Room page. Live since 2026-12-29.*

> The Mandukya Upanishad is twelve mantras with no story and no named teacher or student. It opens with a claim about
> a sound: Om, this syllable, is all this, what has been, what is and what will be, and whatever else is beyond the
> three times (1). The next mantra makes the matching claim about the self: all this is Brahman, this self is
> Brahman, and this self has four quarters (2).
>
> Three of the quarters are states everyone knows. In waking, knowing is turned outward (3); in dream, it is turned
> inward (4); in deep sleep, the sleeper wants no desire and sees no dream, and the quarter is made of bliss (5).
> The fourth is described mostly by what it is not: not knowing turned inward, not knowing turned outward, not
> knowing turned both ways, not a mass of knowing, not knowing and not unknowing. It is not to be seen, ungraspable,
> unthinkable and unnameable, and it is peaceful, good and without a second. That is the self; that is to be known (7).
>
> The second half says the same thing in the sounds of Om. The quarters are the measures a, u and m (8): waking is
> a (9), dream is u (10), deep sleep is m (11), and the fourth is without measure. Om is the self itself, and who
> knows this enters the self by the self (12). Read the twelve in order, in one sitting and slowly; the second half
> is a second pass over the first. Gaudapada's karikas, which the prints set among the mantras, are not part of this
> text and are not stored here. The results promised in mantras 9 to 11 are translated as the text states them, not
> as a guarantee to any reader. The book rests on the Upanishads' own belief about Om and the self, so read it as
> the teaching of its tradition.

## Numbering

Mantra number only (`Mandukya 7`), 1 to 12, as the base print and both witnesses number them. Basu's print also divides
the mantras into four khandas (1 to 6, 7, 8 to 11, 12) and numbers Gaudapada's karika verses in with them, since
Madhva's tradition takes the karikas as part of the Upanishad (Basu's note, printed p. 292); that division is recorded
here and not adopted. Our text is the 12 mantras.

## Edition and conventions

- **Base:** the mantras of the Mandukya in the 1910 Vani Vilas print of Shankara's commentary (below), printed in large
  type among the commentary and the karika verses, printed pp. 89 to 118. Only the mantra text is taken.
- **Two scans of one print.** The text was first read on 2026-12-14 from archive.org `wg1060`. That scan has lost many
  small marks, above all anusvara and visarga dots, and gaps in the scan had been recorded here as if they were the
  print. The text now follows a second, clearer scan of the same 1910 print, archive.org
  `WUlT_upanishad-bhashya-munda-mandukya-aitareya-of-shankaracharya-part-2-the-works-of-`,
  leaves n114 to n143, which shows the dots.
- **Two reads.** Every mantra was read from the page images of the second scan twice, independently (2026-12-22): reader A
  and reader B, separate agents in fresh context, neither opening the stored text, an e-text or the other's
  transcription. The two reads match letter for letter on all 12 mantras. One letter stays open on the page: the ब of
  बहिःप्रज्ञः in mantra 3, which both read ब and both marked unsure, since its ink is damaged. One reader alone noted a
  worn letter in mantras 2, 6 and 9; each is named on its Check line.
- **No mark is supplied from the witnesses.** The 27 marks this README once counted as supplied (its Check lines named
  32) are all printed in the second scan, except the visarga of प्रज्ञानघनः in mantra 5, which none of the three prints
  has and which is removed.
- **Vedic nasal sign:** the print writes ꣳ three times (इदꣳ in mantras 1 and 11, सर्वꣳ in mantra 2); it is written ं,
  the library's rule outside the Isha Upanishad (`../../vedic/README.md`, Numbering and editions).
- **Spelling and word division follow the print**, including its anusvara where other prints write a class nasal
  (सर्वमोंकार in mantra 1, कंचन in 5, ओंकार in 8 and 12, संततिं in 10), its joined नबहिःप्रज्ञं, नप्रज्ञानघनं and नप्रज्ञं in
  mantra 7, and its मात्राप्तेरादिमत्त्वाद्वाप्नोति without avagraha in mantra 9. The witnesses differ in spelling throughout:
  Roer doubles consonants after a reph and writes class nasals for anusvara; Basu writes the Vedic nasal sign ꣳ in the
  same three places as the base. Such differences are not listed one by one.
- **Line breaks** follow the print. A hyphen at a line end is the print's.
- **Marks:** each mantra ends ॥ N ॥ in Devanagari digits, as the library writes them; the print's dandas inside a
  mantra are kept.
- **Not stored here:** Shankara's commentary, Gaudapada's karikas (stored separately, see above), and the closing colophon
  (इति माण्डूक्योपनिषत्समाप्ता).

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *Works of Sri Sankaracharya* vol. 5 (Mundaka, Mandukya and Aitareya with Shankara's commentary), Vani Vilas Press, Srirangam, 1910 (edition `vani-vilas-sankara-works-5-1910`), the Mandukya mantras on printed pp. 89 to 118, read from the page images of the second scan, archive.org `WUlT_upanishad-bhashya-munda-mandukya-aitareya-of-shankaracharya-part-2-the-works-of-` (leaves n114 to n143); the scan first used is archive.org `wg1060` (leaves 109 to 138) | Public domain (published 1910); the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | *The Isa, Kena, Katha, Prasna, Munda, Mandukya Upanishads* with Shankara's commentary, ed. E. Roer, Bibliotheca Indica vol. 8, Calcutta, 1850, archive.org `in.ernet.dli.2015.345131`, the Mandukya mantras on PDF pp. 335 to 401, page images read once | Public domain; compared, nothing copied beyond what the base holds |
| Witness | *Isa, Kena, Katha, Prasna, Mundaka and Mandukya Upanisads*, ed. B. D. Basu, with Madhva's commentary, Panini Office, Allahabad, 1911, archive.org `isakenakathapran00basu`, the Mandukya mantras on PDF pp. 301 to 333, page images read once | Public domain; Madhva's recension, whose variants are recorded and never adopted |

No e-text was used for the text. The stage 5 reviewer compared the stored text with three e-texts (Sanskrit Wikisource,
sanskritdocuments.org and GRETIL) to find places to check; every reading stored rests on the print.

## Verification

| Status | Count |
|---|---|
| print-checked | 8 (both reads of the second scan match letter for letter: 1, 2, 4, 6, 8, 9, 10, 11) |
| witness-checked | 4 (3: a damaged letter both readers left open; 5, 7 and 12: a recorded variant in the words, with the base kept) |
| single-source | 0 |
| doubtful | 0 |

**Recorded readings of the witnesses, the base kept.** In words: mantra 5, Roer प्रज्ञाघन for the base's प्रज्ञानघन; mantra
7, both witnesses अदृष्टम् ("unseen") for the base's अदृश्यम्, which Shankara's commentary on the page repeats, and
एकात्म्यप्रत्ययसारं for the base's एकात्मप्रत्ययसारं; mantra 12, both witnesses य एवं वेद twice, where the base has the
words once. In spelling: mantra 1, both witnesses सर्वमोङ्कार (Basu also तदप्योङ्कार) for सर्वमोंकार and तदप्योंकार;
mantra 5, Roer तत्सुषुप्तं for तत्सुषुप्तम्; mantra 7, Roer नाप्रज्ञं for नाप्रज्ञम्; mantras 8 and 12, both ओङ्कार for
ओंकार; mantra 9, both मात्राऽऽप्तेरादिमत्त्वाद्वाऽऽप्नोति for मात्राप्तेरादिमत्त्वाद्वाप्नोति; mantra 12, both
संविशत्यात्मनाऽऽत्मानं for संविशत्यात्मनात्मानं. Word division differs in mantras 2, 4, 5, 7 and 11, as their Check
lines say. The witnesses were read once, on 2026-12-14; the stage 5 review looked again only at the places in mantras 5, 7
and 12 that their Check lines name.

## Meanings

Each mantra carries one line of our own plain English (`EN (ours)`), written fresh from the Sanskrit on 2026-12-14 and
then checked against the public-domain translation of E. Roer, *The Taittiriya, Aitareya, Svetasvatara, Kena, Isa,
Katha, Prasna, Mundaka and Mandukya Upanishads*, Bibliotheca Indica 15 (Calcutta, 1853), the Mandukya on printed
pp. 167 to 170 (archive.org `10248668bsb`), read whole from its text layer. No wording is taken from it, and no
translation still in copyright was consulted. Six lines were revised on 2026-12-22 after the stage 5 review (5, 7, 8, 10,
11 and 12; see the corrections log). Max Müller's Sacred Books of the East 15 has no Mandukya, so Roer is the
only one of the two usual checks; his notes follow Shankara's commentary.

Conventions: आत्मन् is "self" and the self is "it"; ब्रह्म is "Brahman"; प्रज्ञा in बहिःप्रज्ञ and अन्तःप्रज्ञ is "knowing
turned outward" and "turned inward", as Shankara reads it; पाद is "quarter"; मात्रा is "measure". Where the Sanskrit's
pronoun is masculine but refers to anyone (mantras 9 to 12), the line says "who knows this".

**Where the mantra is ambiguous or the line rests on Shankara's commentary:**

- **1:** तस्योपव्याख्यानम्, "its explanation" of what follows, as Shankara takes it; Roer's text joins "this all" to the
  explanation and gives Shankara's reading in a note. The line keeps the Sanskrit's words.
- **3 and 4:** the seven limbs and nineteen mouths are not listed in the mantra; Shankara lists them (the seven are
  heaven, sun, wind, space, water, earth and fire; the nineteen are the senses, the organs of action, the five breaths
  and the inner organs). The line keeps the numbers without the lists.
- **4:** प्रविविक्त, word for word "set apart", is "subtle": in dream only impressions are enjoyed, without the gross
  things of mantra 3 (Shankara, base print p. 94).
- **5:** प्रज्ञानघन एव, "only a mass of knowing", and चेतोमुख, "its mouth knowing", as Shankara reads them; Roer has
  "whose knowledge is uniform alone" and "whose mouth is knowledge".
- **7:** अदृश्यम्, "not to be seen", the stored reading; both witnesses read अदृष्टम्, "unseen". एकात्मप्रत्ययसार,
  "its essence the certainty of the one self", the stored reading; both witnesses read एकात्म्यप्रत्ययसार, which Roer
  renders "whose only proof is the belief in the soul". अव्यवहार्य, "beyond all dealings" here and in 12, is what
  cannot be handled or used in ordinary life; Shankara gives the reason, that it cannot be seen (base print p. 107).
  प्रपञ्चोपशम, "the stilling of the spread-out world", as Shankara reads it.
- **9 to 11:** the word plays आप्ति and आदि, उत्कर्ष and उभयत्व, मिति and अपीति are kept as "from pervading or from
  being first" and so on, as Roer gives both senses.
- **10:** समानः is only "equal"; the line adds "(to all)", since Shankara's commentary explains it by friend and foe
  (printed p. 115).
- **11:** अपीतिश्च भवति, word for word "and becomes the merging": the knower becomes that into which all this merges, as
  Shankara's commentary takes it (the self that is the cause of the world).
- **12:** आत्मनात्मानम्, "the self by the self", the stored reading; both witnesses read आत्मनाऽऽत्मानम्, which means
  the same.

## How to use a line

0. **Only where the audience shares the tradition** (Rajesh Namase, 2026-11-09). Every mantra here is about Om,
   Brahman or the self, and it rests on the Upanishads' own belief; in a mixed-faith thread, use the references in
   `../../../sayings/` instead.
1. Pick a line from Index A for a group, or from Index B for your own decisions; open [`mandukya.md`](mandukya.md),
   copy the Sanskrit exactly, and give the reference and our meaning in the same message. Quote only the line the row
   gives, unless the row says otherwise.
2. Format: `Mandukya 2: "सर्वं ह्येतद्ब्रह्मायमात्मा ब्रह्म" (all this is Brahman; this self is Brahman).` The number is
   the mantra number only, 1 to 12. Gaudapada's karikas are stored separately as the Mandukya Karika, and Basu's division
   into four khandas is not adopted (see Numbering), so the Sanskrit travels with the number.
3. Hard lines apply: a line supports the point and never labels a person. The results promised in mantras 9 to 11
   are never quoted as a promise to anyone, and mantra 10 is never used to shame a family.
4. **This book is teaching, not advice.** Never hand a mantra about deep sleep to someone who cannot sleep, is ill or
   is grieving as if it were health advice or comfort, and never quote mantra 12 as an instruction for a practice.
   The mantras that read worst that way are in the do-not-use list below.

## Index A: for groups (each mantra witness-checked or better; meanings are ours)

| Situation in a thread | Mantra | Line to quote | Our meaning |
|---|---|---|---|
| A study group opening the Mandukya: what Om is said to cover | **1** | ओमित्येतदक्षरमिदं सर्वं | Om, this syllable, is all this. Its explanation: what has been, what is and what will be, all is Om alone; and whatever else is beyond the three times, that too is Om alone. Quote the opening words only, and read the whole mantra with the group |
| Opening a study of the four quarters of the self | **2** | सर्वं ह्येतद्ब्रह्मायमात्मा ब्रह्म | All this is Brahman. This self is Brahman. This self has four quarters. Quote the first two sentences; the third sentence sets up mantras 3 to 7 |
| A study group reaching the fourth, described by what it is not | **7** | शान्तं शिवमद्वैतं चतुर्थं मन्यन्ते | They hold the fourth to be not knowing turned inward, not knowing turned outward, not knowing turned both ways, not a mass of knowing, not knowing, not unknowing: not to be seen, beyond all dealings, ungraspable, without mark, unthinkable, unnameable, its essence the certainty of the one self, the stilling of the spread-out world, peaceful, good, without a second. That is the self; that is to be known. Quote the closing description only, with the whole mantra read first; the long list of negations does not stand alone |
| How the quarters map onto the sounds a, u and m (a class on Om) | **8** | पादा मात्रा मात्राश्च पादा अकार उकारो मकार इति | This self, as to the syllable, is Om; as to the measures, the quarters are the measures and the measures are the quarters: the sounds a, u and m. Quote from "the quarters" on; it is the map that mantras 9 to 12 then walk through |

## Index B: personal counsel (for one's own decisions; not for quoting at a person)

| Situation | Mantra | Line | Our meaning |
|---|---|---|---|
| Noticing where my knowing is turned, outward in waking and inward in dream | **3**, **4** | बहिःप्रज्ञः सप्ताङ्ग एकोनविंशतिमुखः स्थूलभुग्वैश्वानरः | Vaishvanara is the first quarter: its place is waking, its knowing turned outward, seven-limbed, nineteen-mouthed, enjoying gross things; 4: Taijasa is the second quarter: its place is dream, its knowing turned inward, seven-limbed, nineteen-mouthed, enjoying subtle things. The line quoted is from 3. The seven limbs and nineteen mouths are not listed in the mantras; Shankara lists them (see Meanings) |
| Rest, and what deep sleep is like from inside | **5** | यत्र सुप्तो न कंचन कामं कामयते न कंचन स्वप्नं पश्यति तत्सुषुप्तम् | Where the sleeper wants no desire and sees no dream, that is deep sleep. Prajna is the third quarter, whose place is deep sleep: become one, only a mass of knowing, made of bliss, enjoying bliss, its mouth knowing. For one's own reading only; it is not sleep or health advice |
| Feeling alone, and asking what holds everything | **6** | एष सर्वेश्वर एष सर्वज्ञ | This is the lord of all, the knower of all, the inner ruler, the womb of all; from it beings arise and into it they return. A statement of the tradition's belief, for one's own reading; never a verdict in a debate about belief |
| What lies beyond measure, when the spread-out world is stilled | **12** | अमात्रश्चतुर्थोऽव्यवहार्यः प्रपञ्चोपशमः शिवोऽद्वैत | Without measure is the fourth: beyond all dealings, the stilling of the spread-out world, good, without a second. Thus Om is the self itself. Who knows this enters the self by the self. Quote the opening words only; the closing words are never practice advice |

## Do not use in groups

These mantras stay readable in the Reading Room. Since 2026-12-22 mantras 5, 6, 9, 10, 11 and 12 each carry a "Do not use
in groups" line in [`mandukya.md`](mandukya.md), written by a separate worker after the stage 5 review, with its row in
`docs/caution-labels.tsv`. All 12 were read again on 2026-12-29 and no other mantra needs a line; the rows below marked
"No caution line needed" have none. The text's `reading` layer also keeps every mantra out of guidance until a mantra is
given a `Guide: yes` line.

| Mantras | Why |
|---|---|
| 9, 10, 11 | Promised results for who knows this: reaching all desires and becoming first (9), raising the stream of knowing and becoming equal (to all) (10), measuring all this and becoming that into which it merges (11). Read as a guarantee, each misleads. Never guidance |
| 10, second half | "No one in that person's family is ignorant of Brahman": said about anyone's family it shames them. Never guidance |
| 5, as advice | Deep sleep made of bliss and enjoying bliss: handed to someone who cannot sleep, is ill or is grieving, it reads as health advice or as comfort that dismisses their state. Index B only, for one's own reading |
| 6 | The lord of all, the knower of all, the inner ruler and the womb of all: a statement of belief. Quoted at an unbeliever, or as settling a debate about belief, it misleads and starts a fight. Index B only |
| 12, closing words | "Who knows this enters the self by the self": quoted as an instruction it becomes practice advice the mantra does not give. Index B quotes the opening words only. Never guidance |
| 3, 4 | The seven limbs and nineteen mouths are not listed in the mantras; the lists rest on Shankara's commentary (see Meanings). Kept out of Index A, and quoted, if at all, with that said. Index B only. No caution line needed for this |
| 7, as a verdict | The list of negations quoted alone can be made to say that the self is nothing, or that God does not exist, neither of which the mantra says; it ends "that is the self; that is to be known". Quote it only as Index A gives it, with the whole mantra read. No caution line needed for this |
| 1, 2, 8, outside the tradition | Om is all this, all this is Brahman, and the quarters are the measures of Om: religion-specific teaching. In a mixed-faith thread they read as a claim pressed on others; rule 0 above covers this. No caution line needed for this |

Every mantra is accounted for: Index A holds 1, 2, 7 and 8; Index B holds 3, 4, 5, 6 and 12; mantras 9, 10 and 11
are in no index, for the promised results above.

**Guide lines.** The text is in the `reading` layer, so a mantra is offered as guidance only with a `Guide: yes` line,
and none is proposed in stage 4. Choosing lines for Index A and Index B is not that choice; it stays for Rajesh
Namase to approve, in a separate change that edits the verse file.

## Corrections log

- **Second scan, two new reads (2026-12-22).** The stage 5 review, by a fresh-context reviewer, found that the `wg1060` scan
  had lost dots which this README had blamed on the print. Reader A and reader B, two more fresh-context agents, then read
  all 12 mantras from the second scan of the same print (named under Edition and conventions), each without seeing the
  stored text or the other's work. They match letter for letter on all 12. Compared with the stored text by script, the
  print differs in six mantras apart from the sign ꣳ, and each is corrected to the print:
  - **5:** कञ्चन to कंचन, twice (leaf n119).
  - **5:** प्रज्ञानघनः एव to प्रज्ञानघन एव (leaf n119). The visarga had been supplied as if from the witnesses; neither has it.
  - **7:** अदृष्टम- to अदृश्यम- (leaf n128). Both scans show it and the commentary repeats it (leaf n132); अदृष्टम् is the
    witnesses' reading, now recorded as theirs.
  - **8:** ओकारो to ओंकारो (leaf n138).
  - **9:** मात्राऽऽप्तेरादिमत्त्वाद्वाऽऽप्नोति to मात्राप्तेरादिमत्त्वाद्वाप्नोति (leaf n139). The print has no misprint here: the
    earlier claim that it reads मात्रासेरा was a misreading of the first scan. The avagrahas are the witnesses' spelling.
  - **9:** सर्वांन्कामान् to सर्वान्कामान् (leaf n139), which had carried both an anusvara and न्.
  - **10:** ज्ञानसन्ततिं to ज्ञानसंततिं (leaf n139).
  - **12:** ओकार to ओंकार (leaf n143).
  The sign ꣳ of mantras 1, 2 and 11 is now named on their Check lines and stays written ं.
- **Statuses reset from the new reads (2026-12-22):** 1, 4, 8, 9, 10 and 11 raised from `witness-checked` to `print-checked`;
  2 and 6 stay `print-checked`; 3, 5, 7 and 12 stay `witness-checked`, for the reasons given under Verification.
- **Meanings revised (2026-12-22),** from the same review: 5 ("only", for एव), 7 ("not to be seen" for the restored अदृश्यम्;
  "unnameable" for अव्यपदेश्यम्), 8 (its two statements kept apart), 10 ("(to all)" marked as supplied; "that person's
  family", for अस्य), 11 (the knower becomes the merging, and does not merge into the world) and 12 ("Thus", for एवम्).
- **Superseded by the entries above, kept for the record. Ingest, two reads (2026-12-14):** reader A and reader B,
  fresh-context agents, read every mantra from the page images of the base, each without seeing the other's work,
  after a page map (mantra to leaf) was drawn from the scan. 2 mantras match letter for letter, 7 differ only at a
  mark the scan does not show or shows half, and 3 differ at a letter:
  - **8 and 12:** reader A read ओकार, reader B ओङ्कार doubtfully. A third, enlarged look shows no ङ in the base
    print: ओकार stored as printed, the witnesses' ओङ्कार recorded on the Check lines.
  - **9:** reader A read मात्रासेरादिमत्त्वाद्वाप्नोति, reader B मात्राऽऽप्तेरादिमत्त्वाद्वाऽऽप्नोति doubtfully. A third,
    enlarged look shows the base prints मात्रासेरा...द्वाप्नोति, a misprint (से for ऽऽप्ते, no avagrahas).
    मात्राऽऽप्तेरादिमत्त्वाद्वाऽऽप्नोति stored, as Roer's and Basu's prints read.
- **Conventions applied to the print** (listed under Edition and conventions): ꣳ written ं; verse numbers written ॥ N ॥.
  The 27 anusvara and visarga marks supplied from the witnesses on 2026-12-14, and the visargas then called half printed,
  are no longer needed: the second scan shows the marks.
- **2026-12-27, outside reading.** An outside reader wrote out a meaning of every passage from the Sanskrit and
  compared it with ours. A fresh reader checked each point against the Sanskrit and the commentary printed with the
  base text. English changed in 1 ("Om alone", twice), 7 and 12 ("beyond all dealings"). Notes were added at 4, 7 and
  12. No Sanskrit letter and no status changed.
- **2026-12-29, released.** Rajesh Namase, 2026-12-29: "Go", on the question to put the Mundaka, Mandukya and Prashna on
  the live site.

## Not yet done

- **Witnesses:** Roer's and Basu's prints were read once, on 2026-12-14, and looked at again only at a few places in mantras
  5, 7 and 12.
- **Guide lines:** none in the verse file; Rajesh Namase approves them first.
- **Cover:** none painted; the shelf shows the cover drawn from the text's own numbers (`cover: null`).

Gaudapada's verses on this text are stored separately as the [Mandukya Karika](../mandukya-karika/README.md), a reading text only.
