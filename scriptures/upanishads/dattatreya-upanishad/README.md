# Dattatreya Upanishad: the whole text

The *Dattatreya Upanishad*: 9 passages in three khandas, prose with one verse, in 1.7, in one file,
[`dattatreya.md`](dattatreya.md):

| Khanda | Passages | Print-checked | Witness-checked |
|---|---|---|---|
| 1 | 7 | 4 | 3 |
| 2 | 1 | 0 | 1 |
| 3 | 1 | 0 | 1 |

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-29 from page images read on 2026-12-27, on the
instruction to add every Upanishad to the reading section (Rajesh Namase, 2026-12-22, GitHub issue #114). The base is
the 1923 Adyar print; that choice is ours, made for this text (see Edition and conventions), and is not yet confirmed.
Stage 3 (meanings) done 2026-12-27: every passage has our one-line English (see Meanings below). Stage 4 (indexes and
caution lines) done 2026-12-29; no MAP row is added, and MAP candidates are listed below. Stage 5 (a fresh-context
review) done 2026-12-29. The introduction below is approved after cross review (see the Corrections log). The text is
registered in `docs/texts.json` with `released: false`.

**Name.** Both prints head the text दत्तात्रेयोपनिषत्, and that is the registry's Devanagari title, which the English
title follows. The 1925 Nirnaya Sagar print adds ॥ १०५ ॥, its number in that book, and closes the text इति
दत्तात्रेयोपनिषत्समाप्ता. The base print has no closing line that names the text; its commentary counts it as the
101st of the 108.

**Layer.** Registered in the `reading` layer, so no passage is offered as guidance until a passage is chosen for the
Guide with a `Guide: yes` line.

## Introduction (approved after cross review; Rajesh Namase, 2026-12-29)

> This short Upanishad gives the mantras, the sacred formulas for reciting, of Dattatreya, the son of the sage Atri;
> it worships Dattatreya as Vishnu (1.1 to 2.1). Brahma asks Narayana for the taraka, that which carries across, and
> is told to meditate on Narayana's abode, made of truth, bliss and consciousness; the text says that those who always
> say "I am Datta", that is, Dattatreya, do not wander in the round of birth and death (1.1). We do not promise that.
> Brahma meditates on Dattatreya as Vishnu and Narayana (1.1). The mantras of Dattatreya follow. The text gives his
> mantra of one syllable and says that the whole world stands in the seed of Datta, like what stands in the seed of a
> banyan (1.2), and then gives mantras of six, eight, twelve and sixteen syllables (1.3 to 1.6). It says that the
> six-syllabled mantra makes all prosperity grow (1.3). That is not true: no mantra makes anyone prosper. It says that
> whoever knows the twelve-syllabled mantra becomes one with him (1.5) and that whoever studies the sixteen-syllabled
> one daily becomes liberated, and one who murmurs it comes to have the form of Vishnu (1.6); we do not promise that.
> The sixteen-syllabled mantra is to be told only to a devoted student of good qualities, intent on great service;
> breath, honor, the eye and the ear may be given, the text says, and one may cut off sixteen heads, but this mantra
> is not to be given (1.6). That is its way of saying how closely the mantra is guarded; no one may act on those
> words. A mantra in verse calls on him as Hari, Krishna, mad one, sky-clad one, child, pishacha, a flesh-eating
> spirit, and ocean of knowledge, and the text says that by it "the faults of a birth without Brahman" are wiped out
> (1.7). That can be read as calling a birth outside the Brahmin caste, the priests, a fault. No birth is a fault. A
> long mantra then does homage to the son of Atri, who is content with being remembered and no more; it has calls to
> bring others under control, to make them hostile, to drive them away and to kill, and it asks him to turn away
> diseases and to drive off sorrow and poverty (2.1). No one may use those calls against another person, and none of
> it is true: a mantra gives no power over anyone, cures no disease and ends no poverty. An illness needs a doctor.
> The text says that whoever studies this daily purifies a hundred before and a hundred after, is freed from the
> killing of a Brahmin, the killing of a cow and all sins, that such a person alone is a Brahmin, and that such a
> person becomes liberated while living (3.1). That is not true of sin or of purity: daily study undoes no killing and
> no other wrong deed, purifies no one's family, and makes no one worth more than another. To single out the killing
> of a Brahmin ranks lives by caste; every life counts the same. We do not promise liberation.

## Numbering

By khanda and passage (`Dattatreya 1.4`). The base print (Adyar, 1923) numbers the seven passages of the first khanda
1 to 7. The second and the third khanda are one passage each and have no number; they are 2.1 and 3.1 here. The 1925
Nirnaya Sagar print closes two khandas with a label and leaves the third without one, and numbers nothing inside them
but the end of the verse in 1.7.

## Edition and conventions

- **Base:** the text as printed in the 1923 Adyar print (below), the Upanishad's text set in larger type above the
  commentary, printed pp. 159 to 166. It is chosen as the base because it numbers the passages of the first khanda, so
  that each mantra can be cited, and because it has the commentary. In 1.3 it names all six syllables, where the 1925
  Nirnaya Sagar print leaves out the words on the second.
- **The scan.** Read from archive.org `wg1248`, leaves n184 to n191 (leaf = printed page plus 25). Both readers opened
  the title page first.
- **Two reads.** Every passage was read from the page images twice, independently (2026-12-27), by two readers working
  separately, neither opening the other's transcription, the repository or an e-text. Compared by script, the two
  reads match on every letter of all 9 passages.
- **No mark is supplied and no letter corrected.** The stored text is the base print's throughout.
- **Spelling, sandhi and word division follow the print.** Differences of that kind in the witness are not listed; a
  Check line names every reading that differs in words.
- **Line breaks** follow the print. A hyphen at a line end is the print's.
- **Marks:** each passage ends ॥ N ॥ in Devanagari digits, as the library writes them; the print's dandas inside a
  passage are kept.
- **Not stored:** the peace chant, given by its first words only (भद्रं कर्णेभिः), the headings and closing lines of
  the three khandas (the one after the first is printed इति पूर्वः [प्रथमः] खण्डः), the editor's topic headings above
  the passages (the first is दत्तात्रेयध्यानम्), his footnotes of variant readings, and Upanishad Brahmayogin's
  commentary with its closing line (इति श्रीमदीशाद्यष्टोत्तरशतोपनिषच्छास्त्रविवरणे and so on); and, from the 1925
  Nirnaya Sagar print, the verse between its heading and its chant (दत्तात्रेयीब्रह्मविद्यासंवेद्यानन्दविग्रहम् and so
  on), the chant before and after the text (ॐ भद्रं कर्णेभिरिति शान्तिः), the word हरिः before the first ॐ, हरिः ॐ
  तत्सत् at the end and its closing line (इति दत्तात्रेयोपनिषत्समाप्ता).
- **A suggestion of the editor, not stored:** in 1.3 the print has षट्क[ष्ठ]म्. The stored text has षट्कम्, as both
  prints have it, and the English follows the bracket, षष्ठम्, "sixth".
- **What only one print has:** in 1.3 the 1925 print lacks प्रथमम् । श्रीमिति and the sentence सर्वसंपद्वृद्धिकरी
  भवति.
- **Two forms of the syllable:** 1.2 has दम् and दाम् in both prints, and द्रम् and द्राम् stand from 1.3 on. In our
  plain letters the short and the long vowel look alike, so the English says which is meant.
- **A slip in the 1925 print:** in 2.1 it has श्रीभिति for श्रीमिति.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *The Vaishnava-Upanishads* with the commentary of Sri Upanishad-Brahma-Yogin, ed. A. Mahadeva Sastri, Adyar Library, Madras, 1923 (edition `adyar-vaishnava-upanishads-1923`), this text on printed pp. 159 to 166, read from the page images of archive.org `wg1248` (leaves n184 to n191) | Public domain (published 1923); the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | *Ishadyashtottarashatopanishadah* (the 108 Upanishads in one volume), ed. Vasudev Laxman Shastri Panshikar, third edition, Nirnaya Sagar Press, Bombay, 1925, archive.org `Ishadi108Upanishads1925INirnaySagarPress`, this text on printed pp. 541 to 543 (leaves n553 to n555; leaf = printed page plus 12), page images read twice independently on 2026-12-27 | Public domain by the library's pre-1930 rule; compared, its readings recorded and never adopted |

No e-text was used for the text, and none was opened by the readers.

## Verification

| Status | Count |
|---|---|
| print-checked | 4 (both reads match letter for letter, and the witness does not differ in words) |
| witness-checked | 5 (the witness differs in words, with the base kept and the reading on the Check line) |
| single-source | 0 |
| doubtful | 0 |

A difference of spelling, sandhi, avagraha, word division, danda or question mark in the witness does not lower a
status; a different letter in a word does, a likely misprint in either print included (the stricter reading of the
rule, as in the Prashna), and so does a compound in one print against separate inflected words in the other. Both
readers of the witness transcribed it separately. The two transcriptions of the witness differed at one letter, in
2.1, looked at again on the enlarged page image: श्रीभिति, with भ for म, a slip of that print, recorded on the Check
line. The page or pages named for the witness are those of its own passage that holds the words, so two neighboring
passages here can name the same page turn.

**Passages where the witness differs in words, the base kept:** 1.3, 1.4, 1.6, 2.1, 3.1. Each reading is on that
passage's Check line.

## Meanings

Each passage carries one line of our own plain English (`EN (ours)`), written fresh from the Sanskrit on 2026-12-27.
No translation was opened while writing, and the lines have not yet been compared with a public-domain translation;
that comparison is listed under Not yet done.

Terms fixed for this text: धामन् is "abode"; महासाम्राज्य is "the great empire"; उपास् is "meditate on"; बीज is "seed
syllable; seed"; कीलक is "pin"; शिखा, कवच, अस्त्र is "topknot, armor, weapon"; संबुद्धि; चतुर्थ्यन्त is "word of
address; the word in the fourth case"; उन्मत्त is "mad one, madman"; पिशाच is "pishacha"; दिगम्बर is "sky-clad one";
अवधूत is "avadhuta"; ग्रह is "seizing spirit"; तन्त्र; पल्लव is "tantra; closing word"; पङ्क्तिपावन is "one who
purifies the row (of those who eat together)"; जीवन्मुक्त is "liberated while living"; मोक्षिन् is "liberated"; कोटि
is "ten million". The library's shared choices hold for आत्मन् "self", ब्रह्म "Brahman", प्राण "breath", पुरुष
"person". Words in parentheses are supplied.

**Words shared with other stored texts.** The words स पङ्क्तिपावनो भवति in 3.1 stand in Paingala 4.29, with the same
English. The run of fruits there and here is alike in kind and different in its numbers. The sentence on the killing
of a Brahmin and other sins is the same in Hayagriva 12 and Dattatreya 3.1, with the same English. The Gayatri
murmured a hundred thousand times stands in Atharvashiras 68 and Tarasara 3.10 with जप्तं.

Notes on single lines:

- **1.1:** Satyakshetra, "the field of truth", lies between the Ganga and the Yamuna (commentary). महासाम्राज्यम्
  stands beside नारायणम् and is taken with it, as in the commentary. The taraka is the mantra that carries across,
  here across womb, birth, old age and death (commentary). Datta, "the given one", is Dattatreya; the commentary
  explains the name: he by whom the awakening to Brahman was given to his devotees. प्रति is read as "day by day"
  (commentary: प्रत्यहम्). विवक्षित, "meant to be told", is "taught". सद्वदति: the commentary has Brahma say that
  Brahman alone is the real (सत्).
- **1.2:** Two syllables that look alike in plain letters are marked in parentheses: दम् with a short vowel and दाम्
  with a long one. The commentary: the swan is the inward self, the long one is the highest Brahman, the long syllable
  says their oneness, and what stands in the seed is Brahman. A manuscript of the footnote has ह्रस्वम्, "the short
  one", for हंसः. बीज is "seed syllable" and also "seed", and the text plays on both. The mantras of this Upanishad
  have द्रम् and द्राम् from 1.3 on; here both prints have no r.
- **1.3:** The page has षट्क[ष्ठ]म्. The text keeps षट्कम्, "a group of six", as both prints have it; the line follows
  the editor's bracket, षष्ठम्, "sixth". Dram here has the long vowel (द्राम्).
- **1.4:** The mantra means: homage to Dattatreya. The syllables are counted, so नमः stays "namah". द्रम् has a short
  vowel and द्राम् a long one. The commentary allows the words of explanation to be read as a mantra of twenty-three
  syllables as well. कीलक, "pin", is what fastens a mantra, the library's word since Shukarahasya 20.
- **1.5:** Am has the long vowel (आम्). एहि means "come", and the whole calls on him: come, Dattatreya. The commentary
  gives the mantra in one line, om am hrim krom ehi dattatreya svaha. तदेव ("just that") is carried by "then". From
  "on the heart" on, the parts are placed on the body; the armor and the weapon are gestures of protection. तन्मयः is
  "one with him", literally "made of him".
- **1.6:** श्रीवैष्णव, "Shri Vaishnava", is kept as a name. "To an unfit person" is from the commentary, which reads
  the gifts as what one may do for such a person out of compassion, and the sixteen heads as the heads of others, or
  of that person's enemies, cut off to help him: anything sooner than give away the mantra. प्राणं देयम् is literally
  "breath is to be given". The word in the fourth case (the dative) is dattatreyaya. दत्तात्रेयाय fills syllables ten
  to fourteen and स्वाहा fifteen and sixteen.
- **1.7:** उन्मत्तानन्ददायक is divided as "mad one, giver of bliss" and so keeps the parts that are placed on the
  body. The mad one, the child and the pishacha (a kind of demon) are the guises in which Dattatreya goes about (2.1);
  the sky-clad one wears no clothes. बाल, "child", is left out of the placing in both prints. अब्रह्मजन्मदोषाः is
  given word for word: it can mean the faults of a birth that is not a Brahmin's, or of a birth without the knowledge
  of Brahman; the commentary says only "turned away from all sins".
- **2.1:** This is the garland mantra of Dattatreya (commentary: मालामनु), a long string of epithets and calls; the
  commentary adds nothing more on it. Anasuya and Atri are his mother and father. An avadhuta is one who has shaken
  off all ties. The calls name the acts of ritual magic (bringing under control, drawing others near, making hostile,
  driving away, making others still, killing), and the text turns to nourishing and healing after them. साध्य is "what
  is to be won", also the person a rite is aimed at. ग्रह is "seizing spirit" and also "planet". पल्लव, "sprout", is
  the word that closes a mantra, such as svaha. विभूति is "splendor".
- **3.1:** The first words, य एवं वेद, have no main clause; "so it is for" is supplied. Dram has the long vowel. The
  list of fruits uses the library's fixed wording. The gift of a person's weight (तुलापुरुष) is the gift of gold or
  goods equal to the giver on a scale. प्रपापानतः is read as "by the drinking at water booths", the free water stalls
  set up for travelers; the commentary does not explain it. "As" is supplied: study purifies as these gifts would.
  अभक्ष्यभक्ष्य is taken as "eating what is not to be eaten"; the other print has भक्ष्याभक्ष्य, "what is to be eaten
  and what is not". The commentary explains the Brahmin as one who stands firm in Brahman, says that the student is to
  be taught this Upanishad, and calls the endless fruit liberation.

Places marked as uncertain:

- 1.1: महासाम्राज्यम् taken with Narayana, as the commentary does; it could also belong to the question.
- 1.1: सद्वदति, says: (It is) the real, with the commentary; it could be read as speaks the truth.
- 1.2: हंसः kept against the variant ह्रस्वम् (short), which would pair better with दीर्घम्.
- 1.6: प्राणं देयम् and what follows read as what may sooner be given, with the commentary; the bare words say is to
  be given.
- 1.7: अब्रह्मजन्मदोषाः can mean the faults of a birth that is not a Brahmin's or of a birth without Brahman; given
  word for word.
- 2.1: मारय मारय has no spell word of its own; the homage and svaha after it are taken as its close.
- 3.1: प्रपापानतः read as प्रपा-पानतः, by the drinking at water booths; no witness explains it.
- 3.1: अभक्ष्यभक्ष्य read as eating what is not to be eaten.

## How to use a line

0. **Only where the audience shares the tradition** (Rajesh Namase, 2026-11-09). The Dattatreya Upanishad gives the
   mantras of Dattatreya, worshiped as Vishnu, and it rests on the Upanishads' own belief; in a mixed-faith thread,
   use the references in `../../../sayings/` instead.
1. Pick a line from Index A for a group, or from Index B for your own decisions; open
   [`dattatreya.md`](dattatreya.md), copy the Sanskrit exactly (a hyphen at a line end is the print's; leave it out),
   and give the reference and our meaning in the same message. Quote only the words the row gives. The meaning beside
   them is the part of our own line that goes with those words.
2. Format: `Dattatreya 1.2: "वटबीजस्थमिव दत्तबीजस्थं सर्वं जगत्" (like what stands in the seed of a banyan, the whole world stands in the seed of Datta).`
3. Hard lines apply: a line supports the point and never labels a person. In 1.7 and 2.1 "mad one" and "pishacha" (a
   kind of demon) are names for the guises of Dattatreya; never use them of anyone.
4. **Never act on the calls in 2.1, or on the strong words in 1.6.** The first are formulas of ritual magic aimed at
   other people; the second are an extreme way to say that a mantra is to be guarded. Never hand "I am Datta" (1.1) to
   someone in mania or psychosis or who believes they are God. In 1.2 the mantra carries one "across the womb", which
   means across being born again; never quote those words to someone who is pregnant or has lost a pregnancy.

## Index A: for groups (each passage witness-checked or better; meanings are ours)

| Situation in a thread | Passage | Line to quote | Our meaning |
|---|---|---|---|
| The Lord as the source of the whole world, among devotees of Dattatreya | **1.2** | वटबीजस्थमिव दत्तबीजस्थं सर्वं जगत् | Like what stands in the seed of a banyan, the whole world stands in the seed of Datta. Quote these words only. "Seed" is also the word for the seed syllable of his mantra, and the text plays on both |

## Index B: personal counsel (for one's own decisions; not for quoting at a person)

| Situation | Passage | Line | Our meaning |
|---|---|---|---|
| I say "homage to Dattatreya" and want to mean the words | **1.4** | दत्तात्रेयायेति सत्यानन्दचिदात्मकम् । नम इति पूर्णानन्दैकविग्रहम् | Dattatreyaya is what is made of truth, bliss and consciousness. Namah is what has full bliss as its one body. Quote these words only. Dattatreyaya namah means "homage to Dattatreya"; the line says what to hold in mind with each word |

## Do not use in groups

These passages stay readable in the Reading Room. Each one below carries its "Do not use in groups" line in its block,
with its row in `docs/caution-labels.tsv`; the text's `reading` layer also keeps every passage out of guidance until a
passage is given a `Guide: yes` line. The whole text speaks from within one faith; rule 0 above covers that, so it is
not listed as a reason here.

| Passages | Why |
|---|---|
| 1.1 | "I am Datta", to be said always: to someone in mania or psychosis, or who believes they are God, it can feed the delusion. Never guidance |
| 1.3 | A mantra that "makes all prosperity grow": a false hope for someone in debt or money trouble, or for a gambler. Never guidance |
| 1.6 | Breath, eyes and sixteen heads named as things to give up sooner than a mantra: to anyone suicidal, violent or under the hold of a teacher or a group it can sound like a command. Never guidance |
| 1.7 | "The faults of a birth without Brahman" can be read as a verdict on birth outside the Brahmin class, and "mad one" is said of the deity: it wounds someone hurt by talk of caste, or living with a mental illness. Never guidance |
| 2.1 | Calls to control, make hostile, drive away and kill others, beside calls to end disease and poverty: they can feed harm against a person, and they are no cure. The words on Dattatreya as content with being remembered stand in the same passage, so they are in no index either. Never guidance |
| 3.1 | Daily study said to free one from killing and from every sin: it replaces neither justice nor making amends, and singling out the killing of a Brahmin ranks lives by caste. Never guidance |

The rest of the text (1.2, 1.4, 1.5) carries no caution. 1.5 gives the mantra of twelve syllables and its placing on
the body, so it is in no index.

**Leads tested.** One caution lead was dropped: 1.2, "it carries across the womb and the rest". The womb there is that
of one's own next birth, listed by the commentary with birth, old age and death, and nothing is said of a mother or a
child; the index quotes only the words on the banyan, and rule 4 keeps the others from someone who is pregnant or has
lost a pregnancy.

**MAP candidates.** No row is added to `MAP.md` yet. For a later change:

- The Lord as the source of the world, for a group that shares the tradition: Dattatreya 1.2 (Index A); no row in the
  map fits yet.

**Guide lines.** None is added or proposed; choosing them is for Rajesh Namase.

## Corrections log

- **2026-12-27, ingest.** Two readers transcribed the 9 passages from the page images of the 1923 Adyar print, each
  without seeing the other's work. The script comparison found no difference in any passage.
- **2026-12-27, witness.** The 1925 Nirnaya Sagar print was read twice independently from its page images on
  2026-12-27 and compared by script: 5 passages differ in words (listed under Verification) and the rest only in
  spelling, sandhi, word division and dandas.
- **2026-12-27, meanings.** English lines written.
- **2026-12-27, doubtful words.** Every word that looked like a slip of type was looked at again on the page images of
  both prints: one form kept as printed.
- **2026-12-29, registration.** The files were built and read through once, and the text registered as unreleased in
  the `reading` layer.
- **2026-12-29, fresh review.** Reviewers who had not worked on the text read every passage, the statuses and the
  commentary printed with the base text. English changed in 1.2, 2.1 and 3.1: the calls in 2.1 to draw near and make
  still are said of others; in 3.1 "the syllable Om" is worded as in Tarasara 3.10.
- **2026-12-29, stage 4.** Added: How to use a line, Index A (1 line), Index B (1 line), the do-not-use list, MAP
  candidates (no MAP row), and a caution line in the block of 6 passages (1.1, 1.3, 1.6 to 3.1), with the rows for
  `docs/caution-labels.tsv`. One caution lead was dropped: 1.2, "it carries across the womb and the rest". The womb
  there is that of one's own next birth, listed by the commentary with birth, old age and death, and nothing is said
  of a mother or a child; the index quotes only the words on the banyan, and rule 4 keeps the others from someone who
  is pregnant or has lost a pregnancy. No Sanskrit, English line or status was changed.
- **2026-12-29, introduction.** The draft was read one sentence at a time against the passages and rewritten: the
  draft called 2.1 "a long garland of epithets and calls" and did not say that some of the calls are to harm others;
  it now says so, and it gives what 1.1, 1.2 and 1.6 say in plain words.
- **2027-01-02, second reading of stage 4.** A reader who had not written it tested the introduction, the indexes, the
  MAP candidates and the caution lines against every passage. Only the introduction changed: it says who Dattatreya
  is, words 1.2 as the text does, gives the second promise of 1.6, names caste in 1.7 and 3.1 and says that study
  purifies no family. No Sanskrit, English line or status was changed. The introduction is approved after this cross
  review (Rajesh Namase, 2026-12-29: introductions are reviewed by a second reader and then approved).

## Not yet done

- **MAP rows:** none yet; the candidates are listed above, under Do not use in groups.
- **Meanings against a public-domain translation**, as was done for the Prashna.
- **Confirm the base print** (Rajesh Namase to decide): the choice of the 1923 Adyar print as the base for this text
  is ours.
