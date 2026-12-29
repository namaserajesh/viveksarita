# Ekakshara Upanishad: the whole text

The *Ekakshara Upanishad*: 13 numbered verses, all stored in one file, [`ekakshara.md`](ekakshara.md).

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-23, on the instruction to add every Upanishad to the
reading section (Rajesh Namase, 2026-12-22, GitHub issue #114). The base is the 1921 Adyar print; that choice is ours,
made for this text on 2026-12-23 (see Edition and conventions), and is
confirmed (Rajesh Namase, 2026-12-29). Stage 3 (meanings) done
2026-12-23: every passage has our one-line English (see Meanings below). Stage 4 (indexes and caution lines) done 2026-12-29: Index A (1 passage), Index B (2), the do-not-use list and 12 caution lines, with MAP candidates listed below and no MAP rows yet. Stage 5 (a fresh-context review) done 2026-12-24. The introduction below is approved after cross review (see the
Corrections log). The text is registered
in `docs/texts.json` and released to the
public site on 2026-12-29.

**Name.** Both prints head the text एकाक्षरोपनिषत् (the 1925 print adds ॥ ७२ ॥, its number in that book, and closes it
इत्येकाक्षरोपनिषत्समाप्ता), so the registry's Devanagari title is एकाक्षरोपनिषत्. The 1921 print closes with
इत्युपनिषत् inside verse 13; the name stands again in the commentary's closing line, एकाक्षरोपनिषद्विवरणं, which
counts the text as the 69th.

**Layer.** Registered in the `reading` layer, so no passage is offered as guidance until a passage is chosen for the
Guide with a `Guide: yes` line.

## Introduction (approved after cross review; Rajesh Namase, 2026-12-29)

> The Ekakshara Upanishad is a hymn of thirteen verses spoken to one god as "you" (1 to 7, 9 to 12). It opens by naming that god as the
> one syllable, the origin of all and the one guardian of the world (1). The god is then the sacrifice, the womb of
> the world, the youth with a fine bow, and the shining one in the sky (2 to 4). Desire, the calls made at offerings,
> time, what has been and what will be are all this god, and the verses of the Vedas come from this god's mouth (5 to
> 7). Verse 8 and the first half of 9 turn from "you" to "he", and picture the same god on a wheel in the sky, the
> knower of all. The praise then returns to "you": strung through and woven in (9), the one praised in the rites (10),
> woman and man, youth and maiden, the year and everything (11), and many gods under one address (12). The last verse
> says that whoever always knows the ancient lord lying in the cave stands beyond intellect (13).

## Numbering

By verse number (`Ekakshara 11`): the 13 numbers of the base print (Adyar, 1921). The print sets no figure after
verses 3, 4, 8 and 9, only a double danda; they are numbered by their place, which the figures of the commentary
confirm. Verse 12 has three lines. The 1925 Nirnaya Sagar print has the same numbers as far as 12, but its 12 stops
before the last line (त्वं भूर्भुवः स्वस्त्वं हि), which opens its 13; the second line of 13 here stands there as a
closing half verse without a number.

## Edition and conventions

- **Base:** the text as printed in the 1921 Adyar print (below), the Upanishad's text set in larger type above the
  commentary, printed pp. 106, 107 and 110. It is chosen as the base because the figures of its commentary confirm the
  division into 13 verses where the verse itself carries no figure, while the 1925 Nirnaya Sagar print parts 12 and 13
  at another place.
- **The scan.** Read from archive.org `wg1243`, leaves n139, n140 and n143 (leaf = printed page plus 33). Both readers
  opened the title page first.
- **Two reads.** Every passage was read from the page images twice, independently (2026-12-23), by two readers working
  separately, neither opening the other's transcription, the repository or an e-text. Compared by script, the two
  reads match on every letter and mark of all 13 passages.
- **No mark is supplied and no letter corrected from the witness.** The stored text is the base print's throughout.
- **Spelling, sandhi and word division follow the print.** Differences of that kind in the witness are not listed; a
  Check line names every reading that differs in words.
- **Line breaks** follow the print. A hyphen at a line end is the print's.
- **Marks:** each passage ends ॥ N ॥ in Devanagari digits, as the library writes them; the print's dandas inside a
  passage are kept.
- **Not stored:** the peace chant, given by its first words only (सह नाववतु—इति शान्तिः), the editor's two topic
  headings (above 1 and 13), his footnotes of variant readings, and Upanishad Brahmayogin's commentary with its
  closing line.
- **Where the text stands:** on pp. 106, 107 and 110; pp. 108 and 109 hold only commentary.
- **Kept as printed:** त्वक्षरेतोऽसि in 1, with no avagraha between रे and तो, and दृढी न as two words there;
  विश्वभूत्योनिपरासु in 3; निरुग्नः in 5; अन्येऽभ्यतिष्ठेत and निरुन्ध्यः in 8. Both readers saw the same letters in
  each place.
- **Footnote variants of note:** in 1 त्रास्ति for तोऽसि and स for न; in 3 विश्वभूर्यो, परोसि or परांसु, and स्वग; in
  5 निमग्नः for निरुग्नः; in 11 वत्सरोग्निर्यम; in 12 दैत्यांस्त्वया, and न विदुर्भवगर्भम् for जगदुद्भवगर्भः. In 13
  three copies lack the second हिरण्मयं. Several of these are close to what the 1925 print has.
- **The scan:** in वक्त्रात् (7) the joined letter is worn and could be taken for क्र; both readers read क्त्र, which
  the 1925 print also has.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *The Samanya Vedanta Upanishads* with the commentary of Upanishad Brahmayogin, ed. A. Mahadeva Sastri, Adyar Library, Madras, 1921 (edition `adyar-samanya-vedanta-upanishads-1921`), this text on printed pp. 106, 107 and 110, read from the page images of archive.org `wg1243` (leaves n139, n140 and n143) | Public domain (published 1921); the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | *Ishadyashtottarashatopanishadah* (the 108 Upanishads in one volume), ed. Vasudev Laxman Shastri Panshikar, third edition, Nirnaya Sagar Press, Bombay, 1925, archive.org `Ishadi108Upanishads1925INirnaySagarPress`, this text on printed pp. 426 and 427 (leaves n438 and n439; leaf = printed page plus 12), page images read twice independently on 2026-12-23 | Public domain by the library's pre-1930 rule; compared, its readings recorded and never adopted |

No e-text was used for the text, and none was opened by the readers.

## Verification

| Status | Count |
|---|---|
| print-checked | 5 (both reads match letter for letter, and the witness does not differ in words) |
| witness-checked | 8 (the two reads match, and the witness differs in words, with the base kept; the reading is on the Check line) |
| single-source | 0 |
| doubtful | 0 |

A difference of spelling, sandhi, avagraha, word division, danda or question mark in the witness does not lower a
status; a different letter in a word does, a likely misprint in either print included (the stricter reading of the
rule, as in the Prashna), and so does a compound in one print against separate inflected words in the other. Both
readers of the witness transcribed it separately; where their two transcriptions differed, the place was looked at
again on the page image (none in this text). The page or pages named for the witness are those of its own passage that
holds the words, so two neighboring passages here can name the same page turn.

**Passages where the witness differs in words, the base kept:** 1, 2, 3, 5, 8, 9, 11, 12. Each reading is on that
passage's Check line.

## Meanings

Each passage carries one line of our own plain English (`EN (ours)`), written fresh from the Sanskrit on 2026-12-23.
No translation was opened while writing, and the lines have not yet been compared with a public-domain translation;
that comparison is listed under Not yet done.

Terms fixed for this text: अक्षर is "syllable"; भुवन; जगत्; विश्व; सर्व is "world; moving world; all, everything; all,
everything"; भूत; प्रजा; जन is "beings; creatures; people"; पति; नाथ; प्रभु is "lord"; गोप्तृ is "guardian"; विभु is
"all-pervading"; पुराण is "ancient"; धातृ, विधातृ is "the maker, the ordainer"; कुमार, कुमारी is "youth, maiden";
गर्भ; विगर्भ; योनि is "embryo; without a womb; womb"; सुपर्ण is "the fair-winged bird"; व्योमन्, अम्बर; अन्तरिक्ष is
"sky; the space between"; क्रम is "sequence"; सवितृ, त्वष्टृ is "Savitar, Tvashtar"; प्रोत, ओत is "strung through,
woven in"; यज्ञ; अध्वर; क्रतु is "sacrifice; ceremony; rite"; छन्दस् is "meter"; भूः, भुवः, स्वः is "bhuh, bhuvah,
svah"; परम; पर is "highest; supreme"; बुद्धि is "intellect"; इत्युपनिषत् is "This is the Upanishad". The library's
shared choices hold for ब्रह्म "Brahman", प्राण "breath". Words in parentheses are supplied.

**Words shared with other stored texts.** The first half of 11 recalls Shvetashvatara 4.3 (त्वं स्त्री त्वं पुमानसि
त्वं कुमार उत वा कुमारी); the wording differs, with "youth" and "maiden" here for its "boy" and "girl", because कुमार
is "youth" in 3 and 4 too. विश्वतोमुखः in 12, "your face is on every side", stands also in Shvetashvatara 3.3 ("faces
everywhere") and 4.3 ("you face every way"); each line words it to fit its own sentence.

Notes on single lines:

- **1:** त्वक्षरेतोऽसि is read as तु अक्षरे अतः असि, "indeed in the syllable, and so", the print setting no avagraha;
  one manuscript has अत्रास्ति, "is here". न एकः is read as नः एकः, "our one", because "not one" would have joined
  into नैकः; "(lord)" is supplied. One manuscript has स एकः, "that one". सुषुम्ना is the central channel of the yogic
  body, and पर्जन्य the god of rain; both are kept as names. अक्षर means both "syllable" and "imperishable". The
  commentary takes Soma as the highest Lord together with Uma, and "here" as the thousand-petaled lotus to which the
  Sushumna leads.
- **2:** पदवीः is taken in its Vedic sense, one who leads along the track: "guide". जातवेदस्, a name of the fire god,
  is a direct address here. अजातम् is neuter and has no verb; it is read as a further name of the one addressed.
- **3:** "(You are)" and "(are)" are supplied. योनिपरासु is obscure and is read as "in the highest wombs"; two
  manuscripts read these words differently. गर्भे is "in the embryo", though it can also be "in the womb". विशिख is
  "with an arrow (in hand)", as the commentary explains it (करधृतविशिखः), which suits the bow here and the arrow in 4;
  the word can also mean "without a topknot". The commentary takes the obscure words before it as one compound:
  Vishnu, who holds in his womb the origin and the womb of all, and in whom the one youth is born.
- **4:** हिरण्यगर्भ, "golden embryo", is kept as a name. तार्क्ष्य is a sky bird or horse of the Veda, later a name of
  Garuda; अरिष्टनेमि, "whose wheel rim is unharmed", is a name found beside it. "(your)" is supplied.
- **5:** स्वाहा, स्वधा and वषट् are the calls made with offerings to gods and ancestors. The bearer of the thunderbolt
  is Indra. गुहया निरुग्नः is read with the commentary as "unbroken in the cave" (गुहायां ... निरुद्विग्नः,
  "untroubled"): the god dwells within creatures and is not troubled by what they do; three manuscripts have निमग्नः,
  "sunk", which would give "sunk in the cave", that is, hidden there.
- **6:** रहस् is "the secret place"; it can also mean solitude. क्रम, "sequence" here and in 9, is the order in which
  things follow each other. परमाक्षरम् can also be "the highest imperishable".
- **7:** "(your)" and "(you are)" are supplied. वसु is singular both times and is repeated in the Sanskrit; the Vasus
  are a group of gods. दैत्य, a class of foes of the gods, is kept as a name, because "demon" stands for असुर in this
  library.
- **8:** The grammar is loose. अन्ये is taken with the commentary as a loose locative, "elsewhere", as विश्वे is "in
  all" in 2; as a plural, "others", it would not fit the singular verb. Two manuscripts have अन्यः, "another".
  निरुन्ध्यः is read as "holding back". रश्मिमिमम्, "this ray", is an object with no verb, so "(he holds)" is
  supplied. सुनाभि is "of the fair navel"; नाभि is also the hub of a wheel, which fits the car.
- **9:** प्रोता and ओता are the two directions of weaving, lengthwise and across; they are feminine, agreeing with
  विचितिः, "the sorting out". गर्भ is "embryo" in 3 and 12, but it can also name the womb, and विगर्भ is "without a
  womb" in that sense: one who was not born from a womb.
- **10:** The first half is loosely joined. सामैश्चिदन्तः is read with the commentary as सामैः चित् अन्तः, with चित्
  as the particle "even"; "(cannot be known)" is supplied from it. चित् could also be "consciousness". बाहुम्, "arm",
  stands beside यम्, "whom", as the object of praise. अध्वर is "ceremony" and क्रतु "rite", kept apart from यज्ञ
  "sacrifice".
- **11:** धाता is "the maker", as in 6. अर्यम is read as the god Aryaman; four manuscripts have वत्सरोऽग्निर्यम एव,
  "the year, Agni, Yama indeed".
- **12:** सविता, the sun as the one who impels, is "Savitar", so as to stay apart from the feminine सावित्री, and
  त्वष्टा is "Tvashtar" in the same form. भूः, भुवः and स्वः, the three calls that name earth, the space between and
  heaven, are kept as sounds. उद्भवगर्भः is "the embryo from which it arises". One manuscript has न विदुर्भवगर्भम्,
  "they do not know the embryo of becoming".
- **13:** बुद्धिमत्, "having intellect", is the ordinary word for a wise person; the literal wording keeps the play
  with बुद्धिमतीत्य, "going beyond intellect". "Golden" is said twice in the text; three manuscripts drop the second.
  सर्वभूतम् is "who has become all", as विश्वभूत् is in 3. The cave is not explained here.

Places marked as uncertain:

- 1: त्वक्षरेतोऽसि is uncertain; read as तु अक्षरे अतः असि, "indeed in the syllable, and so". दृढी न एकः is read with
  नः, "our one"; दृढी is taken as "firm".
- 2: अजातमग्रे is neuter among masculine words and has no verb; read as "the unborn in the beginning", another name of
  the one addressed. पदवीः is read as "guide".
- 3: विश्वभूत्योनिपरासु गर्भे cannot be construed with confidence; "who have become all, in the highest wombs, in the
  embryo" chosen. विशिखः is read with the commentary as "with an arrow (in hand)"; "without a topknot" is possible.
- 5: गुहया is an instrumental, taken with the commentary as "in the cave", and निरुग्नः as "not broken"; the variant
  निमग्नः would give "sunk in the cave".
- 8: अन्ये is read with the commentary as a loose locative, "elsewhere", निरुन्ध्यः is irregular, and रश्मिमिमम् has
  no verb. The line supplies "(and)" and "(he holds)".
- 9: विचितिः क्रमाणाम् is read as "the sorting out of the sequences"; विगर्भः as "without a womb".
- 10: सामैश्चिदन्तः is read with the commentary, चित् as the particle "even"; "whose end is consciousness" is
  possible. The accusatives बाहुं हिरण्मयम् are taken with यम्.
- 12: उद्भवगर्भः is masculine and is taken with "you", since जगत् is neuter.

## How to use a line

0. **Only where the audience shares the tradition** (Rajesh Namase, 2026-11-09). The Ekakshara is a hymn of praise to one god, and it rests on the Upanishads' own belief; in a mixed-faith thread, use the references in `../../../sayings/` instead.
1. Pick a line from Index A for a group, or from Index B for your own decisions; open [`ekakshara.md`](ekakshara.md),
   copy the Sanskrit exactly, and give the reference and our meaning in the same message. Quote only the line the row
   gives, unless the row says otherwise.
2. Format: `Ekakshara 8: "स एष देवोऽम्बरयानचक्रे" (This is that god: he would take his stand on the wheel of the car that goes through the sky).`
3. Hard lines apply: a line supports the point and never labels a person. In most verses the hymn speaks to the god as "you"; that "you" is never the person in the thread, and no verse is quoted to tell anyone what they are.
4. **Never hand a "you" verse to someone in mania or psychosis or who believes they are God,** and never quote 3 or 9 about a child, a womb or a pregnancy to someone who is pregnant, has lost a pregnancy or cannot have a child. The passages that read worst that way are in the do-not-use list below.

## Index A: for groups (each passage witness-checked or better; meanings are ours)

| Situation in a thread | Passage | Line to quote | Our meaning |
|---|---|---|---|
| A picture of the one god, crossing the sky and holding back the darkness (a group that shares the tradition) | **8** | स एष देवोऽम्बरयानचक्रे अन्येऽभ्यतिष्ठेत तमो निरुन्ध्यः | This is that god: he would take his stand on the wheel of the car that goes through the sky, (and) elsewhere, holding back the darkness. In the midst of the sky all that is his shines golden; (he holds) this ray, he of the fair navel. Quote the first half only; the second half speaks of all that is his shining golden and of the ray he holds. This is the one verse of the hymn that speaks of the god as "he" throughout |

## Index B: personal counsel (for one's own decisions; not for quoting at a person)

| Situation | Passage | Line | Our meaning |
|---|---|---|---|
| Praise for one's own reading: the origin of all, the one guardian of the world | **1** | त्वं विश्वभूर्भूतपतिः पुराणः पर्जन्य एको भुवनस्य गोप्ता | You are indeed the one syllable, in the syllable and so in Soma; and here, through the Sushumna, firm, (you are) our one (lord). You are the origin of all, the lord of beings, ancient, Parjanya, the one guardian of the world. Quote the second half only; the first half names the one syllable, Soma and the Sushumna. The "you" is the god the hymn praises, never the reader |
| Praise in a rite, for one's own reading | **10** | यमध्वरे ब्रह्मविदः स्तुवन्ति सामैर्यजुर्भिः क्रतुभिस्त्वमेव | The one whose end (cannot be known) even by the Samans, and who is free of dust, the golden arm, the best of the knowers of the Veda, whom the knowers of Brahman praise in the ceremony with Samans, with Yajus formulas, with rites: that one is you alone. Quote the second half only; the first half speaks of the golden arm and the best of the knowers of the Veda. The "you" is the god the hymn praises, never the reader |

## Do not use in groups

These passages stay readable in the Reading Room. Each one below carries its "Do not use in groups" line in its block,
with its row in `docs/caution-labels.tsv`; the text's `reading` layer also keeps every passage out of guidance until a
passage is given a `Guide: yes` line. The whole text speaks from within one faith; rule 0 above covers that, so it is
not listed as a reason here.

| Passages | Why |
|---|---|
| 1 | The "you" is the god, the origin and guardian of the world. In Index B for its second half, as private counsel only |
| 2, 4 to 7, 12 | The "you" is the god praised, as lord, sacrifice, time and many gods: quoted to a person as if the "you" were that person it can feed a delusion of being God. Never guidance |
| 3 | The womb of the world and the god in the embryo: wounds someone pregnant, who has lost a pregnancy or who cannot have a child, and carries the same "you" risk. Never guidance |
| 9 | "Without a womb", said of a god not born from one: wounds someone who has lost a womb or a pregnancy or cannot have a child, and carries the same "you" risk. Never guidance |
| 10 | The "you" is the god praised in the rite. In Index B for its second half, as private counsel only |
| 11 | "You are woman, and you are man", said to a god present in all: never to tell anyone what they are, and the same "you" risk. Never guidance |
| 13 | "Those who have intellect" and standing beyond intellect: ranks people by intellect, said to someone shamed for learning or with an intellectual disability. Never guidance |

The rest of the text is verse 8 alone, which carries no caution line and is the one Index A row: it speaks of the god as "he" throughout.

**Guide lines.** None is added or proposed; choosing them is for Rajesh Namase.

**MAP candidates.** No rows are added to `MAP.md` yet. Candidates for a later change, from the indexes above:

- Praise and the one god, for a group that shares the tradition: Ekakshara 8 (Index A).
- Praise for one's own reading: Ekakshara 1 and Ekakshara 10 (Index B).

## Corrections log

- **2026-12-23, ingest.** Two readers transcribed the 13 passages from the page images of the 1921 Adyar print, each
  without seeing the other's work. The script comparison found no difference in any passage.
- **2026-12-23, witness.** The 1925 Nirnaya Sagar print was read twice independently from its page images and compared
  by script: 8 passages differ in words (listed under Verification) and the rest only in spelling, sandhi, word
  division and dandas. The two transcriptions of the witness agree on every letter of this text.
- **2026-12-23, meanings and registration.** English lines written; the text registered as unreleased in the `reading`
  layer.
- **2026-12-24, fresh review.** A reviewer who had not seen the drafting read every passage and this file against the
  Sanskrit. English lines changed: 4, 6, 12, 13, and the introduction. Notes changed: 6, 8, 9, 12, 13. Caution leads
  added: 1, 2, 4, 5, 6, 7, 9, 10, 11, 12, 13. Statuses changed: none; the counts stay 5 and 8. The terms list and the
  sentences on words shared with other stored texts were brought up to date. No Sanskrit was changed.
- **2026-12-27, outside reading.** An outside reader wrote out a meaning of every passage from the Sanskrit and
  compared it with ours. A fresh reader checked each point against the Sanskrit and the commentary printed with the
  base text. English changed in 3 (with an arrow in hand), 5 (unbroken in the cave), 8 and 10 (whose end cannot be
  known even by the Samans). Notes changed at 1, 3, 5, 8 and 10. No Sanskrit letter and no status changed.

- **2026-12-29, stage 4.** Added: How to use a line, Index A (1 passage), Index B (2), the do-not-use list, MAP candidates (no MAP rows), and a caution line in the block of 12 passages, with their rows in `docs/caution-labels.tsv`. Every caution lead under Not yet done was tested against its passage; no lead was dropped. The introduction stays a draft, waiting for approval. In `docs/texts.json` the unit is now `parts`, since the text is held in one file. No Sanskrit, English line or status was changed, and no `Guide: yes` line, release or cover was added.
- **2026-12-29, review of stage 4.** A second reader read every passage against the introduction, the indexes and the
  caution lines; its corrections are applied. No Sanskrit, English line or status changed. The introduction is approved
  after this cross review (Rajesh Namase, 2026-12-29: introductions are reviewed by a second reader and then approved).
- **2026-12-29, base print and release.** Rajesh Namase, 2026-12-29, confirmed the base print. Released to
  the public site with twelve other Upanishads.

## Not yet done

- **MAP rows:** none yet; the candidates are listed above, under MAP candidates.

- **Meanings against a public-domain translation**, as was done for the Prashna.
- **Cover**: none painted; the shelf shows the drawn cover (`cover: null`).
