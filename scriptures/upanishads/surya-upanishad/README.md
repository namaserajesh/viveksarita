# Surya Upanishad: the whole text

The *Surya Upanishad*: 8 numbered passages, mostly prose, with the Gayatri at 2 and prayers in verse in 6, all stored in one file, [`surya.md`](surya.md).

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-23, on the instruction to add every Upanishad to the
reading section (Rajesh Namase, 2026-12-22, GitHub issue #114). The base is the 1921 Adyar print; that choice is ours,
made for this text on 2026-12-23 (see Edition and conventions), and is
confirmed (Rajesh Namase, 2026-12-29). Stage 3 (meanings) done
2026-12-23: every passage has our one-line English (see Meanings below). Stage 4 (indexes and caution lines) done 2026-12-29: Index A (2 passages), Index B (2), the do-not-use list and 4 caution lines, with MAP candidates listed below and no MAP rows yet. Stage 5 (a fresh-context review) done 2026-12-24. The introduction below is approved after cross review (see the
Corrections log). The text is registered
in `docs/texts.json` and released to the
public site on 2026-12-29.

**Name.** Both prints head the text सूर्योपनिषत् (the 1925 print adds ॥ ७४ ॥, its number in that book, and closes it
इति सूर्योपनिषत्समाप्ता), so the registry's Devanagari title is सूर्योपनिषत्. The 1921 print closes with इत्युपनिषत्
inside passage 8; the name stands again in the commentary's closing line, सूर्योपनिषद्विवरणं, which counts the text as
the 71st.

**Layer.** Registered in the `reading` layer, so no passage is offered as guidance until a passage is chosen for the
Guide with a `Guide: yes` line.

## Introduction (approved after cross review; Rajesh Namase, 2026-12-29)

> The Surya Upanishad gives a mantra of the sun (1, 7) and the praise that goes with it (4, 6). It first names the
> parts of the mantra, its seer, meter, deity, seed and use, and pictures Surya Narayana in a red lotus with a chariot
> of seven horses (1). The Gayatri verse follows, a prayer to the god Savitar to urge our thoughts forward (2). Surya
> is called the self of all that moves and stands still, the one from whom beings are born (3). A hymn greets Aditya,
> the sun, as visibly Brahma, Vishnu, Rudra and the Vedas (4). Then the elements, the gods and the Vedas are said to
> be born from Aditya, who is also Brahman, the mind, the breaths, the senses and their objects (5). Prayers ask for
> protection from death, for sight and for long life, and one line says: the one who is Surya, that very one am I (6).
> The mantra of eight syllables is then counted out (7). The last passage lists the rewards the text promises to one
> who repeats it: becoming a Brahmin, freedom from the fear of disease, purification from sins, good fortune and
> crossing over the great death (8).

## Numbering

By passage number (`Surya 4`): the 8 numbers of the base print (Adyar, 1921), which numbers every passage. The 1925
Nirnaya Sagar print runs the whole text on as one piece with no numbers and no paragraph breaks, so it has nothing to
cite by.

## Edition and conventions

- **Base:** the text as printed in the 1921 Adyar print (below), the Upanishad's text set in larger type above the
  commentary, printed pp. 502 to 507. It is chosen as the base because it numbers its eight passages, while the 1925
  Nirnaya Sagar print runs the whole text on as one piece without numbers.
- **The scan.** Read from archive.org `wg1243`, leaves n531 to n536 (leaf = printed page plus 29). Both readers opened
  the title page first.
- **Two reads.** Every passage was read from the page images twice, independently (2026-12-23), by two readers working
  separately, neither opening the other's transcription, the repository or an e-text. Compared by script, the two
  reads match on every letter and mark of all 8 passages.
- **No mark is supplied and no letter corrected from the witness.** The stored text is the base print's throughout.
- **Spelling, sandhi and word division follow the print.** Differences of that kind in the witness are not listed; a
  Check line names every reading that differs in words.
- **Line breaks** follow the print. A hyphen at a line end is the print's.
- **Marks:** each passage ends ॥ N ॥ in Devanagari digits, as the library writes them; the print's dandas inside a
  passage are kept.
- **Not stored:** the peace chant, given by its first words only (भद्रं कर्णेभिः—इति शान्तिः), the correction the
  print suggests in square brackets in 8, the editor's topic headings above the passages, his footnotes of variant
  readings, and Upanishad Brahmayogin's commentary with its closing line.
- **Square brackets:** in 8 the print has विद्यां[द्या]न किंचिदपि, with no space before न: the brackets are its own
  and suggest विद्या for विद्यां. The suggestion is not stored, and a word space is stored where the bracket stood.
  The 1925 print has सैषां सावित्रीं विद्यां न.
- **Kept as printed:** in 5 विज्ञानमयो विज्ञानमय, the same word twice (the footnote gives ज्ञा for the first विज्ञा
  from four copies, and the 1925 print has ज्ञानमयो विज्ञानमय), and वचनादानागमन with a long आ, as in the 1925 print
  too; in 8 सद्योत्पन्न.
- **The scan:** the thin stroke of the vowel sign े is lost in several words of 8, such as जायते and लभते; the
  cross-stroke of ष is worn in षट्स्वर and षडङ्गम् (1); the joined letter in आदित्याद्व्योम (5) is crowded. The two
  transcriptions agree in each place.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *The Samanya Vedanta Upanishads* with the commentary of Upanishad Brahmayogin, ed. A. Mahadeva Sastri, Adyar Library, Madras, 1921 (edition `adyar-samanya-vedanta-upanishads-1921`), this text on printed pp. 502 to 507, read from the page images of archive.org `wg1243` (leaves n531 to n536) | Public domain (published 1921); the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | *Ishadyashtottarashatopanishadah* (the 108 Upanishads in one volume), ed. Vasudev Laxman Shastri Panshikar, third edition, Nirnaya Sagar Press, Bombay, 1925, archive.org `Ishadi108Upanishads1925INirnaySagarPress`, this text on printed pp. 441 and 442 (leaves n453 and n454; leaf = printed page plus 12), page images read twice independently on 2026-12-23 | Public domain by the library's pre-1930 rule; compared, its readings recorded and never adopted |

No e-text was used for the text, and none was opened by the readers.

## Verification

| Status | Count |
|---|---|
| print-checked | 4 (both reads match letter for letter, and the witness does not differ in words) |
| witness-checked | 4 (the two reads match, and the witness differs in words, with the base kept; the reading is on the Check line) |
| single-source | 0 |
| doubtful | 0 |

A difference of spelling, sandhi, avagraha, word division, danda or question mark in the witness does not lower a
status; a different letter in a word does, a likely misprint in either print included (the stricter reading of the
rule, as in the Prashna), and so does a compound in one print against separate inflected words in the other. Both
readers of the witness transcribed it separately; where their two transcriptions differed, the place was looked at
again on the page image (two places in this text; see the Corrections log). The page or pages named for the witness
are those of its own passage that holds the words, so two neighboring passages here can name the same page turn.

**Passages where the witness differs in words, the base kept:** 1, 5, 6, 8. Each reading is on that passage's Check
line.

## Meanings

Each passage carries one line of our own plain English (`EN (ours)`), written fresh from the Sanskrit on 2026-12-23.
No translation was opened while writing, and the lines have not yet been compared with a public-domain translation;
that comparison is listed under Not yet done.

Terms fixed for this text: सूर्य; आदित्य is "Surya; Aditya"; सवितृ; सावित्री is "Savitar; Savitri"; वरेण्य; भर्गस्;
धीमहि; प्रचोदयात् is "worthy of choice; splendor; let us meditate; may urge forward"; ऋषि; छन्दस्; बीज; शक्ति; कीलक;
विनियोग; षडङ्ग is "seer; meter; seed; power; pin; use; six limbs"; चतुर्विधपुरुषार्थ is "the fourfold aims of a
person"; जप्; पठ् is "repeat, repetition; recite"; प्रत्यक्षम् is "visibly"; त्वमेव is "you alone"; वियत्, व्योमन् is
"sky"; वायु; ज्योतिस् is "air; light"; अन्तःकरण; बुद्धि; चित्त; अहंकार is "inner instrument; intellect; thought; ego";
आनन्द; विज्ञान is "bliss; understanding"; लय is "dissolution"; मनु is "mantra"; क्रतु is "rite"; इत्युपनिषत् is "This
is the Upanishad". The library's shared choices hold for आत्मन् "self", ब्रह्म "Brahman", प्राण "breath". Words in
parentheses are supplied. "The commentary" in the notes is that of Upanishad Brahmayogin, printed below the text in
the base print.

**Words shared with other stored texts.** The Gayatri verse of 2 is taken apart foot by foot in the Savitri Upanishad,
10 to 12, and its words stand again inside the mantra of 14 there; the English words are the same in both texts. The
opening words of that verse, तत्सवितुर्वरेण्यं, are also in the Shvetashvatara Upanishad, 4.18, read there as "the
choiceworthy (light) of Savitar". त्वमेव प्रत्यक्षं ब्रह्मासि in 4 is said to Vayu in the Taittiriya Upanishad, 1.1 and
1.12, and is read there as "You yourself are Brahman seen face to face"; the note on 4 gives the reason for "Brahma" here. The
list of the organs of action in 5 (वाक्पाणिपादपायूपस्थ) is also in the Shariraka Upanishad, 3, in the same English; in
the list of their works the Shariraka has गमन, "going", for आगमन, "coming", and आनन्द is "bliss" here and "joy" there.

Notes on single lines:

- **1:** हंसः सोऽहम् is kept as sounds; as words it is "the swan (Hamsa), I am that". Seed (बीज), power (शक्ति) and
  pin (कीलक) are the fixed parts of a mantra; the heart-line (हृल्लेखा) is a name for the syllable hrim. अथर्वाङ्गिरस
  is the lore of the Atharvaveda; "(teaching)" is supplied. The long description is the object of "knows" and has been
  made a sentence of its own. "(showing)" stands for the two hand signs. वियत् is "the sky", first of the elements.
- **2:** This is the Gayatri or Savitri verse with its three opening calls, which name earth, the space between and
  heaven and are kept as sounds. "Who" is Savitar. सविता is "Savitar", so as to stay apart from सावित्री, the name of
  the verse in 8.
- **3:** सूर्य is the sun as a god, and is kept as the name throughout this text. पर्जन्य is "rain" here, between
  sacrifice and food; as a god's name in the Ekakshara it is "Parjanya". "(come)" and "(and)" are supplied. वै and
  खलु, two words of emphasis, are given as one "indeed". The commentary explains the self here as the living beings,
  who eat the food.
- **4:** प्रत्यक्षम्, "before the eyes", is "visibly". ब्रह्माऽसि is read as ब्रह्मा, "Brahma", beside Vishnu and
  Rudra; the print sets its avagraha after a long vowel in कर्ताऽसि and अथर्वाऽसि, and leaves it out in सामासि. The
  words could also be ब्रह्म, "Brahman". Rig, Yajus, Saman and Atharvan are the four Vedas. The same sentence is said
  to Vayu in the Taittiriya, 1.1 and 1.12, where it is read as ब्रह्म, "Brahman", and प्रत्यक्षम् is "seen face to
  face". Here Vishnu and Rudra follow, so "Brahma" is chosen; the commentary too takes the three as the threefold
  form.
- **5:** The six lists are the inner instrument with its parts, the breaths, the powers of sense, the powers of
  action, the objects of sense, and the works of the powers of action. The five breaths are व्यान, समान, उदान, अपान
  and प्राण, in that order. The powers of sense are named by their organs, ear, skin, eye, tongue and nose; रसन, the
  power of tasting, is "tongue", to keep it apart from रस, "taste". विज्ञानमय, "made of understanding", is printed
  twice; four manuscripts have ज्ञानमय, "made of knowledge", for the first. The commentary takes the first two words
  as standing for the five sheaths, and the last as the living being. आगमन is "coming", the work of the feet. आनन्द is
  "bliss" in the last list, where the Shariraka, 3, has "joy", because आनन्दमय, "made of bliss", follows.
- **6:** "(is)" is supplied twice; the first two clauses can also be prayers that borrow "may ... give" from the
  third. तन्नः is read as "us ... to that". पुरस्तात् and the other three words are taken as the quarters, as in the
  commentary; they can also be "in front, behind, above, below". पर्वत is "mountain"; the commentary explains it as
  time, "the one with joints", and "sight" as the eye of knowledge. सर्वताति is "wholeness", having everything; the
  commentary has "being all-pervading". धाता is "the maker", as in the Ekakshara.
- **7:** The count 1, 2, 2 and 3 makes eight, with सूर्य as two syllables and आदित्य as three. घृणि, "glowing heat",
  is part of the mantra and is kept as a sound. मनु is "mantra" here.
- **8:** "Going to one who must not be gone to" (अगम्यागमन) is forbidden sexual union. The "fallen" (पतित) are those
  put out of their community for a great sin. विद्यां न is translated as it stands; the bracket [द्या] suggests विद्या
  न, "This is that knowledge, Savitri; one should not praise it, not anything (of it), to anyone." असत् is "the bad";
  it can also be the untrue. The three times are dawn, midday and dusk. हस्त is one of the moon's star groups.

Places marked as uncertain:

- 1: the long description of Surya Narayana is the object of "knows"; it was made a sentence of its own so that the
  line can be read. हंसः सोऽहम् is kept as sounds.
- 4: ब्रह्माऽसि may be ब्रह्मा or ब्रह्म; "Brahma" chosen from the print's use of the avagraha and from the neighbors
  Vishnu and Rudra.
- 5: एतन्मण्डलं तपति is "heats this disk" as it stands; the variant एतस्मिन्मण्डले gives "shines in this disk".
- 6: चक्षुर्नो देवः सविता has no verb; "(is)" supplied. The four direction words are read as the quarters, with the
  commentary; they could also be in front, behind, above and below.
- 8: सैषा सावित्री विद्यां न किंचिदपि न कस्मैचित् प्रशंसयेत् does not construe smoothly as printed; translated as it
  stands, with the bracket's reading in the note.
- 8: हस्तादित्ये is read as "when Aditya is in Hasta"; it may also mean a Sunday that falls under the star Hasta.

## How to use a line

0. **Only where the audience shares the tradition** (Rajesh Namase, 2026-11-09). The Surya is praise and a mantra of the sun as Aditya and Surya Narayana, and it rests on the Upanishads' own belief; in a mixed-faith thread, use the references in `../../../sayings/` instead.
1. Pick a line from Index A for a group, or from Index B for your own decisions; open [`surya.md`](surya.md),
   copy the Sanskrit exactly, and give the reference and our meaning in the same message. Quote only the line the row
   gives, unless the row says otherwise.
2. Format: `Surya 3: "सूर्य आत्मा जगतस्तस्थुषश्च" (Surya is the self of what moves and what stands still).`
3. Hard lines apply: a line supports the point and never labels a person. Passage 4 names Brahma, Vishnu and Rudra in one homage; never quote it to rank one god over another, and never quote the rewards of passage 8 as a promise.
4. **Never hand 6, which prays for protection from death, sight and long life, or 8, which promises freedom from fear of disease and from death, to someone dying, gravely ill, blind or bereaved,** and never quote 1 or 8 to rank people by caste. The passages that read worst that way are in the do-not-use list below.

## Index A: for groups (each passage witness-checked or better; meanings are ours)

| Situation in a thread | Passage | Line to quote | Our meaning |
|---|---|---|---|
| Surya as the self of what moves and what stands still (a group that shares the tradition) | **3** | सूर्य आत्मा जगतस्तस्थुषश्च । सूर्याद्वै खल्विमानि भूतानि जायन्ते । सूर्याद्यज्ञः पर्जन्योऽन्नमात्मा | Surya is the self of what moves and what stands still. From Surya indeed these beings are born. From Surya (come) sacrifice, rain, food (and) the self. The whole passage. Beings, sacrifice, rain, food and the self are said to come from Surya inside this text's own belief; never quote it as a claim about the natural world to settle a debate |
| One homage, many names: Brahma, Vishnu and Rudra | **4** | नमस्त आदित्य । त्वमेव प्रत्यक्षं कर्मकर्ताऽसि । त्वमेव प्रत्यक्षं ब्रह्माऽसि । त्वमेव प्रत्यक्षं विष्णुरसि । त्वमेव प्रत्यक्षं रुद्रोऽसि | Homage to you, Aditya. You alone are visibly the doer of action. You alone are visibly Brahma. You alone are visibly Vishnu. You alone are visibly Rudra. You alone are visibly the Rig. You alone are visibly the Yajus. You alone are visibly the Saman. You alone are visibly the Atharvan. You alone are all meter. Quote the words given, from "Homage to you, Aditya" to Rudra, and never without the opening homage: the "you" is Aditya, never a person. The rest of the passage calls Aditya the Rig, Yajus, Saman, Atharvan and all meter. Never quote it to rank Brahma, Vishnu or Rudra over one another |

## Index B: personal counsel (for one's own decisions; not for quoting at a person)

| Situation | Passage | Line | Our meaning |
|---|---|---|---|
| The Gayatri, for one's own meditation | **2** | ॐ भूर्भुवः सुवः । तत्सवितुर्वरेण्यं भर्गो देवस्य धीमहि । धियो यो नः प्रचोदयात् | Om, bhuh, bhuvah, suvah. On that splendor of the god Savitar, worthy of choice, let us meditate, who may urge our thoughts forward. The whole passage. "Let us meditate" on the splendor of Savitar, who may urge our thoughts forward; the verse promises nothing and is never pressed on anyone |
| Om as one syllable, for one's own meditation | **7** | ॐ इत्येकाक्षरं ब्रह्म | Om: this one syllable is Brahman. Ghrini: these are two syllables. Surya: this is a pair of syllables. Aditya: these are three syllables. Of this very Surya (this is) the mantra of eight syllables. Quote the first sentence only; the rest counts Ghrini, Surya and Aditya to make the mantra of eight syllables. The rewards promised for repeating it stand in passage 8, which is in the do-not-use list and is never a promise to anyone |

## Do not use in groups

These passages stay readable in the Reading Room. Each one below carries its "Do not use in groups" line in its block,
with its row in `docs/caution-labels.tsv`; the text's `reading` layer also keeps every passage out of guidance until a
passage is given a `Guide: yes` line. The whole text speaks from within one faith; rule 0 above covers that, so it is
not listed as a reason here.

| Passages | Why |
|---|---|
| 1 | "One who knows him thus is indeed a Brahmin": never to rank by caste or question who is a Brahmin. Never guidance |
| 5 | Anus and generative organ, discharge and bliss, in the list of what Aditya is: never to a child or as a remark on a body. Never guidance |
| 6 | Prayers for protection from death, sight and long life, and "that very one am I": a promise to someone dying, ill, blind or bereaved, and the "I" can feed a delusion. Never guidance |
| 8 | Rewards for repeating the mantra: becoming a Brahmin, freedom from fear of disease and from great sins, purification of forbidden food, a forbidden union and company with the fallen, and crossing the great death. A false promise to the ill, an excuse to an offender, a ranking by caste, food and company, and blame laid on the poor. Never guidance |

The rest of the text (2, 3, 4, 7) carries no caution line, and all four passages are in the indexes above. No passage that promises a reward for repeating the mantra is in either index.

**Guide lines.** One passage carries a `Guide: yes` line: 2 (chosen by Rajesh Namase, 2026-12-29), each linked
from `MAP.md` under the situations it answers.

**MAP candidates.** No rows are added to `MAP.md` yet. Candidates for a later change, from the indexes above:

- The sun as self of all, and one homage under many names, for a group that shares the tradition: Surya 3 and Surya 4 (Index A).
- The Gayatri and the counting of the mantra, for one's own reading: Surya 2 and Surya 7 (Index B).
- No candidate from the prayers for protection and long life (6) or the promised rewards (8).

## Corrections log

- **2026-12-23, ingest.** Two readers transcribed the 8 passages from the page images of the 1921 Adyar print, each
  without seeing the other's work. The script comparison found no difference in any passage.
- **2026-12-23, witness.** The 1925 Nirnaya Sagar print was read twice independently from its page images and compared
  by script: 4 passages differ in words (listed under Verification) and the rest only in spelling, sandhi, word
  division and dandas. The two transcriptions of the witness differed at two letters in 1 and 5, each looked at again
  on the page image: the print has षट्स्वर and मण्डलं, as the base has.
- **2026-12-23, meanings and registration.** English lines written; the text registered as unreleased in the `reading`
  layer.
- **2026-12-24, fresh review.** A reviewer who had not seen the drafting read every passage and this file against the
  Sanskrit. English lines changed: 5, 6, 8, and the introduction. Notes changed: 4, 5. Caution leads added: 5. Status
  changed: 7 is now print-checked, because its one recorded difference (मित्येकाक्षरं for इत्येकाक्षरं after ॐ) is
  sandhi; the counts are 4 and 4. Check lines corrected: 6 (one change of order), 8 (इत्युपनिषत् does stand in the
  1925 print; a sandhi difference taken out). The terms list and the sentences on words shared with other stored texts
  were brought up to date. No Sanskrit was changed.
- **2026-12-27, outside reading.** An outside reader wrote out a meaning of every passage from the Sanskrit and
  compared it with ours. A fresh reader checked each point against the Sanskrit and the commentary printed with the
  base text. The sense changed in 6 (Savitar in the east, west, north and south). English changed as well in 3 and 5.
  No Sanskrit letter and no status changed.

- **2026-12-29, stage 4.** Added: How to use a line, Index A (2 passages), Index B (2), the do-not-use list, MAP candidates (no MAP rows), and a caution line in the block of 4 passages, with their rows in `docs/caution-labels.tsv`. Every caution lead under Not yet done was tested against its passage; no lead was dropped. The introduction stays a draft, waiting for approval. In `docs/texts.json` the unit is now `parts`, since the text is held in one file. No Sanskrit, English line or status was changed, and no `Guide: yes` line, release or cover was added.
- **2026-12-29, review of stage 4.** A second reader read every passage against the introduction, the indexes and the
  caution lines; its corrections are applied. No Sanskrit, English line or status changed. The introduction is approved
  after this cross review (Rajesh Namase, 2026-12-29: introductions are reviewed by a second reader and then approved).
- **2026-12-29, base print and release.** Rajesh Namase, 2026-12-29, confirmed the base print. Released to
  the public site with twelve other Upanishads.

## Not yet done

- **MAP rows:** passage 2 since 2026-12-29; the other candidates are listed above, under MAP candidates.

- **Meanings against a public-domain translation**, as was done for the Prashna.
- **Cover:** painted (2026-12-29): the offering to the rising sun.
