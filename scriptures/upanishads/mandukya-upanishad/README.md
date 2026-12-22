# Mandukya Upanishad: the whole text

The *Mandukya Upanishad* of the Atharvaveda: 12 mantras, all stored, in one file, [`mandukya.md`](mandukya.md).
Gaudapada's karikas, which the prints interleave with the mantras, are not part of this text and are not stored
(decision on GitHub issue #114).

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-14, run as one job as the build rules allow, on the
decisions recorded on GitHub issue #114 (Rajesh Namase, 2026-12-03: the 1910 Vani Vilas print of Shankara's text as the
base of the Katha, Mundaka, Prashna and Mandukya, with Roer's and Basu's prints as witnesses; Rajesh Namase, 2026-12-14:
the overnight run). Stage 3 (meanings) done 2026-12-14: every mantra has our one-line English (see Meanings below).
Stage 4 (indexes) done 2026-12-15: Index A (4 mantras), Index B (4 rows, 5 mantras) and the do-not-use list below,
with two MAP.md rows where the fit is clear. The introduction below was approved by Rajesh Namase on 2026-12-22. The text
is registered in `docs/texts.json` with `released: false`: no guide lines or cover yet.

**Name.** The print's title leaf names it माण्डूक्योपनिषत् (सगौडपादीयकारिका ॥ माण्डूक्योपनिषत् ॥
श्रीमच्छङ्करभगवत्पादविरचितेन भाष्येण सहिता), read from the page image, so the registry carries that Devanagari title.

**Layer.** Registered in the `reading` layer, so no mantra is offered as guidance until a mantra is chosen for the Guide
with a `Guide: yes` line; none is proposed in stage 4 (see Guide lines below).

## Introduction (approved by Rajesh Namase, 2026-12-22)

*Written 2026-12-15 for the text's Reading Room page. It goes live when the text is released.*

> The Mandukya Upanishad is twelve mantras with no story and no named teacher or student. It opens with a claim about
> a sound: Om, this syllable, is all this, what has been, what is and what will be, and whatever else is beyond the
> three times (1). The next mantra makes the matching claim about the self: all this is Brahman, this self is
> Brahman, and this self has four quarters (2).
>
> Three of the quarters are states everyone knows. In waking, knowing is turned outward (3); in dream, it is turned
> inward (4); in deep sleep, the sleeper wants no desire and sees no dream, and the quarter is made of bliss (5).
> The fourth is described mostly by what it is not: not knowing turned inward, not knowing turned outward, not
> knowing turned both ways, not a mass of knowing, not knowing and not unknowing. It is unseen, ungraspable,
> unthinkable and unnamed, and it is peaceful, good and without a second. That is the self; that is to be known (7).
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
- **Two reads.** Every mantra was read from the page images twice, independently (2026-12-14): reader A and reader B,
  separate agents in fresh context, each given only the page images and the page map, and neither seeing the other's
  transcription. The two reads match on 2 mantras (2 and 6); on 7 more they agree on every letter and differ only at a
  mark the scan does not show or shows half; they differ at a letter on 3 (8, 9 and 12, see the corrections log), each
  settled by a third, enlarged look at the page and by the witnesses.
- **Marks the scan does not show.** As in the Mundaka in the same volume, the base print often prints no anusvara or
  visarga where the grammar and the witnesses have one, and often only one dot of a visarga. Both readers transcribed
  only what the page shows and listed each expected mark. A visarga of which one dot is printed is written ः. The
  missing marks are supplied in the stored text where the witnesses have them: 27 marks in 9 mantras, each named on its
  mantra's Check line. A mantra with a supplied mark is at most `witness-checked`, since the stored text then differs
  from what the page shows.
- **Spelling and word division follow the print**, including its ओकार for ओङ्कार in mantras 8 and 12 and its
  सर्वमोंकार in mantra 1, where both witnesses write the ङ. The witnesses differ in spelling throughout: Roer doubles
  consonants after a reph and writes class nasals for anusvara; Basu writes the Vedic nasal sign ꣳ in three places.
  Such differences are not listed one by one; a Check line names only readings that differ in words.
- **Line breaks** follow the print. A hyphen at a line end is the print's.
- **Marks:** each mantra ends ॥ N ॥ in Devanagari digits, as the library writes them; the print's dandas inside a
  mantra are kept.
- **Not stored:** Shankara's commentary, Gaudapada's karikas, and the closing colophon (इति माण्डूक्योपनिषत्समाप्ता).

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *Works of Sri Sankaracharya* vol. 5 (Mundaka, Mandukya and Aitareya with Shankara's commentary), Vani Vilas Press, Srirangam, 1910, archive.org `wg1060` (edition `vani-vilas-sankara-works-5-1910`), the Mandukya mantras on printed pp. 89 to 118 (leaves 109 to 138), read from the page images | Public domain (published 1910); the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | *The Isa, Kena, Katha, Prasna, Munda, Mandukya Upanishads* with Shankara's commentary, ed. E. Roer, Bibliotheca Indica vol. 8, Calcutta, 1850, archive.org `in.ernet.dli.2015.345131`, the Mandukya mantras on PDF pp. 335 to 401, page images read once | Public domain; compared, nothing copied beyond what the base holds |
| Witness | *Isa, Kena, Katha, Prasna, Mundaka and Mandukya Upanisads*, ed. B. D. Basu, with Madhva's commentary, Panini Office, Allahabad, 1911, archive.org `isakenakathapran00basu`, the Mandukya mantras on PDF pp. 301 to 333, page images read once | Public domain; Madhva's recension, whose variants are recorded and never adopted |

No e-text was used. Reference-only e-texts (GRETIL, TITUS, BORI) were not consulted for the text.

## Verification

| Status | Count |
|---|---|
| print-checked | 2 (both reads match letter for letter, no mark supplied, no correction: 2, 6) |
| witness-checked | 10 (a supplied or half-printed mark, a letter settled from the witnesses, or a recorded variant with the base kept) |
| single-source | 0 |
| doubtful | 0 |

**Recorded readings of the witnesses, the base kept.** Mantra 1: both witnesses सर्वमोङ्कार (Basu also तदप्योङ्कार) for
the base's सर्वमोंकार and तदप्योंकार. Mantra 5: Roer तत्सुषुप्तं and प्रज्ञाघन for the base's तत्सुषुप्तम् and
प्रज्ञानघनः. Mantra 7: both witnesses एकात्म्यप्रत्ययसारं for the base's एकात्मप्रत्ययसारं, Roer also नाप्रज्ञं for
नाप्रज्ञम्. Mantras 8 and 12: both witnesses ओङ्कार for the base's ओकार; mantra 12 also संविशत्यात्मनाऽऽत्मानं and
य एवं वेद twice, where the base has आत्मनात्मानं and the words once. Word division differs in mantras 2, 4, 5, 7 and
11, as their Check lines say.

## Meanings

Each mantra carries one line of our own plain English (`EN (ours)`), written fresh from the Sanskrit on 2026-12-14 and
then checked against the public-domain translation of E. Roer, *The Taittiriya, Aitareya, Svetasvatara, Kena, Isa,
Katha, Prasna, Mundaka and Mandukya Upanishads*, Bibliotheca Indica 15 (Calcutta, 1853), the Mandukya on printed
pp. 167 to 170 (archive.org `10248668bsb`), read whole from its text layer. No wording is taken from it, and no
translation still in copyright was consulted. Max Müller's Sacred Books of the East 15 has no Mandukya, so Roer is the
only one of the two usual checks; his notes follow Shankara's commentary.

Conventions: आत्मन् is "self" and the self is "it"; ब्रह्म is "Brahman"; प्रज्ञा in बहिःप्रज्ञ and अन्तःप्रज्ञ is "knowing
turned outward" and "turned inward", as Shankara reads it; पाद is "quarter"; मात्रा is "measure". Where the Sanskrit's
pronoun is masculine but refers to anyone (mantras 9 to 12), the line says "who knows this".

**Where the mantra is ambiguous or the line rests on Shankara's commentary:**

- **1:** तस्योपव्याख्यानम्, "its explanation", as Roer and Shankara take it; the line keeps the Sanskrit's words.
- **3 and 4:** the seven limbs and nineteen mouths are not listed in the mantra; Shankara lists them (the seven are
  heaven, sun, wind, space, water, earth and fire; the nineteen are the senses, the organs of action, the five breaths
  and the inner organs). The line keeps the numbers without the lists.
- **5:** प्रज्ञानघन, "a mass of knowing", and चेतोमुख, "its mouth knowing", as Shankara reads them; Roer has "whose
  knowledge is uniform alone" and "whose mouth is knowledge".
- **7:** एकात्मप्रत्ययसार, "its essence the certainty of the one self", the stored reading; both witnesses read
  एकात्म्यप्रत्ययसार, which Roer renders "whose only proof is the belief in the soul". प्रपञ्चोपशम, "the stilling of
  the spread-out world", as Shankara reads it.
- **9 to 11:** the word plays आप्ति and आदि, उत्कर्ष and उभयत्व, मिति and अपीति are kept as "from pervading or from
  being first" and so on, as Roer gives both senses.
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
   the mantra number only, 1 to 12. Gaudapada's karikas are not stored, and Basu's division into four khandas is not
   adopted (see Numbering), so the Sanskrit travels with the number.
3. Hard lines apply: a line supports the point and never labels a person. The results promised in mantras 9 to 11
   are never quoted as a promise to anyone, and mantra 10 is never used to shame a family.
4. **This book is teaching, not advice.** Never hand a mantra about deep sleep to someone who cannot sleep, is ill or
   is grieving as if it were health advice or comfort, and never quote mantra 12 as an instruction for a practice.
   The mantras that read worst that way are in the do-not-use list below.

## Index A: for groups (each mantra witness-checked or better; meanings are ours)

| Situation in a thread | Mantra | Line to quote | Our meaning |
|---|---|---|---|
| A study group opening the Mandukya: what Om is said to cover | **1** | ओमित्येतदक्षरमिदं सर्वं | Om, this syllable, is all this. Its explanation: what has been, what is and what will be, all is Om; and whatever else is beyond the three times, that too is Om. Quote the opening words only, and read the whole mantra with the group |
| Opening a study of the four quarters of the self | **2** | सर्वं ह्येतद्ब्रह्मायमात्मा ब्रह्म | All this is Brahman. This self is Brahman. This self has four quarters. Quote the first two sentences; the third sentence sets up mantras 3 to 7 |
| A study group reaching the fourth, described by what it is not | **7** | शान्तं शिवमद्वैतं चतुर्थं मन्यन्ते | They hold the fourth to be not knowing turned inward, not knowing turned outward, not knowing turned both ways, not a mass of knowing, not knowing, not unknowing: unseen, beyond dealing, ungraspable, without mark, unthinkable, unnamed, its essence the certainty of the one self, the stilling of the spread-out world, peaceful, good, without a second. That is the self; that is to be known. Quote the closing description only, with the whole mantra read first; the long list of negations does not stand alone |
| How the quarters map onto the sounds a, u and m (a class on Om) | **8** | पादा मात्रा मात्राश्च पादा अकार उकारो मकार इति | This self, as to the syllable, is Om as to its measures. The quarters are the measures and the measures are the quarters: the sounds a, u and m. Quote the second sentence; it is the map that mantras 9 to 12 then walk through |

## Index B: personal counsel (for one's own decisions; not for quoting at a person)

| Situation | Mantra | Line | Our meaning |
|---|---|---|---|
| Noticing where my knowing is turned, outward in waking and inward in dream | **3**, **4** | बहिःप्रज्ञः सप्ताङ्ग एकोनविंशतिमुखः स्थूलभुग्वैश्वानरः | Vaishvanara is the first quarter: its place is waking, its knowing turned outward, seven-limbed, nineteen-mouthed, enjoying gross things; 4: Taijasa is the second quarter: its place is dream, its knowing turned inward, seven-limbed, nineteen-mouthed, enjoying subtle things. The seven limbs and nineteen mouths are not listed in the mantras; Shankara lists them (see Meanings) |
| Rest, and what deep sleep is like from inside | **5** | यत्र सुप्तो न कञ्चन कामं कामयते न कञ्चन स्वप्नं पश्यति तत्सुषुप्तम् | Where the sleeper wants no desire and sees no dream, that is deep sleep. Prajna is the third quarter, whose place is deep sleep: become one, a mass of knowing, made of bliss, enjoying bliss, its mouth knowing. For one's own reading only; it is not sleep or health advice |
| Feeling alone, and asking what holds everything | **6** | एष सर्वेश्वर एष सर्वज्ञ | This is the lord of all, the knower of all, the inner ruler, the womb of all; from it beings arise and into it they return. A statement of the tradition's belief, for one's own reading; never a verdict in a debate about belief |
| What lies beyond measure, when the spread-out world is stilled | **12** | अमात्रश्चतुर्थोऽव्यवहार्यः प्रपञ्चोपशमः शिवोऽद्वैत | Without measure is the fourth: beyond dealing, the stilling of the spread-out world, good, without a second. Om is the self itself. Who knows this enters the self by the self. Quote the opening words only; the closing words are never practice advice |

## Do not use in groups

These mantras stay readable in the Reading Room. Stage 4 does not edit the verse file, so no mantra carries a
"Do not use in groups" line in [`mandukya.md`](mandukya.md) yet; adding caution lines, with their rows in
`docs/caution-labels.tsv`, is a separate change. The text's `reading` layer also keeps every mantra out of guidance
until a mantra is given a `Guide: yes` line.

| Mantras | Why |
|---|---|
| 9, 10, 11 | Promised results for who knows this: reaching all desires and becoming first (9), raising the stream of knowing and becoming equal to all (10), measuring all this and merging into it (11). Read as a guarantee, each misleads. Never guidance |
| 10, second half | "No one in the family is ignorant of Brahman": said about anyone's family it shames them. Never guidance |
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

- **Ingest, two reads (2026-12-14):** reader A and reader B, fresh-context agents, read every mantra from the page
  images of the base, each without seeing the other's work, after a page map (mantra to leaf) was drawn from the scan.
  2 mantras match letter for letter, 7 differ only at a mark the scan does not show or shows half, and 3 differ at a
  letter:
  - **8 and 12:** reader A read ओकार, reader B ओङ्कार doubtfully. A third, enlarged look shows no ङ in the base
    print: ओकार stored as printed, the witnesses' ओङ्कार recorded on the Check lines.
  - **9:** reader A read मात्रासेरादिमत्त्वाद्वाप्नोति, reader B मात्राऽऽप्तेरादिमत्त्वाद्वाऽऽप्नोति doubtfully. A third,
    enlarged look shows the base prints मात्रासेरा...द्वाप्नोति, a misprint (से for ऽऽप्ते, no avagrahas).
    मात्राऽऽप्तेरादिमत्त्वाद्वाऽऽप्नोति stored, as Roer's and Basu's prints read.
- **Conventions applied to the print** (listed under Edition and conventions): 27 anusvara and visarga marks supplied
  from the witnesses; half-printed visargas written ः.

## Not yet done

- **The fresh-context review (stage 5).**
- **Caution lines and guide lines:** none in the verse file yet (see Do not use in groups above); each is a separate
  change, and guide lines need Rajesh Namase to approve them first.
- **Release:** the introduction above is approved (Rajesh Namase, 2026-12-22); release, after the
  stage 5 review, is then a change of `released` to true in `docs/texts.json`.
- **Cover:** none painted; the shelf shows the cover drawn from the text's own numbers (`cover: null`).

Gaudapada's verses on this text are stored separately as the [Mandukya Karika](../mandukya-karika/README.md), a reading text only.
