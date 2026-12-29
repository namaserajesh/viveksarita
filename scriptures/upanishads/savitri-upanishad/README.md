# Savitri Upanishad: the whole text

The *Savitri Upanishad*: 15 numbered passages of prose, with one verse inside 14, all stored in one file, [`savitri.md`](savitri.md).

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-23, on the instruction to add every Upanishad to the
reading section (Rajesh Namase, 2026-12-22, GitHub issue #114). The base is the 1921 Adyar print; that choice is ours,
made for this text on 2026-12-23 (see Edition and conventions), and is
confirmed (Rajesh Namase, 2026-12-29). Stage 3 (meanings) done
2026-12-23: every passage has our one-line English (see Meanings below). Stage 4 (indexes and caution lines) done 2026-12-29: Index A (3 passages), Index B (2), the do-not-use list and 5 caution lines, with MAP candidates listed below and no MAP rows yet. Stage 5 (a fresh-context review) done 2026-12-24. The introduction below is approved after cross review (see the
Corrections log). The text is registered
in `docs/texts.json` and released to the
public site on 2026-12-29.

**Name.** Both prints head the text सावित्र्युपनिषत् (the 1925 print adds ॥ ७८ ॥, its number in that book, and closes
it इति सावित्र्युपनिषत्समाप्ता), so the registry's Devanagari title is सावित्र्युपनिषत्. The 1921 print closes with
इत्युपनिषत् inside passage 15; the commentary's closing line calls the text सावित्र्याख्योपनिषद्, "the Upanishad named
Savitri", and counts it as the 75th.

**Layer.** Registered in the `reading` layer, so no passage is offered as guidance until a passage is chosen for the
Guide with a `Guide: yes` line.

## Introduction (approved after cross review; Rajesh Namase, 2026-12-29)

> The Savitri Upanishad begins with one question asked nine times: who is Savitar, the god who impels, and who is
> Savitri, the verse addressed to him and the goddess of that verse (1 to 9)? Each answer names two things found
> together: fire and earth, Varuna and the waters, air and space, sacrifice and the meters, thunder and lightning, the
> sun and the sky, the moon and the stars, mind and speech, man and woman (1 to 9). Each time the two are called one
> pair, and together the womb, that is, the source (1 to 9). The text then goes through the three feet of the Savitri
> verse, each with its opening call: what is worthy of choice is fire, the waters and the moon (10); the splendor is
> fire, the sun and the moon (11); with the third foot it says that woman and man bring forth offspring (12). One who
> knows Savitri in this way conquers repeated death (13). A mantra of two goddesses follows, Bala ("strength") and
> Atibala ("beyond strength"), whose stated use is to drive away hunger and the like (14). The close says that one who
> knows has done what was to be done and wins the same world as Savitri (15).

## Numbering

By passage number (`Savitri 9`): the 15 numbers of the base print (Adyar, 1921), which numbers every passage. The
print sets 1 to 9 as one running paragraph and 10 to 12 as another, each passage beginning on the line where the last
one ends. The 1925 Nirnaya Sagar print has the same numbers for 1 to 9 and none after that: what is 10 to 15 here runs
on there without figures, with a new line after 13 and a double danda after the verse in 14.

## Edition and conventions

- **Base:** the text as printed in the 1921 Adyar print (below), the Upanishad's text set in larger type above the
  commentary, printed pp. 455 to 459. It is chosen as the base because it numbers all 15 passages, while the 1925
  Nirnaya Sagar print sets no number after 9.
- **The scan.** Read from archive.org `wg1243`, leaves n486 to n490 (leaf = printed page plus 31). Both readers opened
  the title page first.
- **Two reads.** Every passage was read from the page images twice, independently (2026-12-23), by two readers working
  separately, neither opening the other's transcription, the repository or an e-text. Compared by script, the two
  reads match on every letter and mark of all 15 passages.
- **No mark is supplied and no letter corrected from the witness.** The stored text is the base print's throughout.
- **Spelling, sandhi and word division follow the print.** Differences of that kind in the witness are not listed; a
  Check line names every reading that differs in words.
- **Line breaks** follow the print. A hyphen at a line end is the print's.
- **Marks:** each passage ends ॥ N ॥ in Devanagari digits, as the library writes them; the print's dandas inside a
  passage are kept.
- **Not stored:** the peace chant, given by its first words only (आप्यायन्तु—इति शान्तिः), the corrections the print
  suggests in square brackets in 10 and 11, the editor's topic headings, his footnotes of variant readings, and
  Upanishad Brahmayogin's commentary with its closing line.
- **Square brackets:** in 10 and 11 the print has एव[ष], followed by प्रथमः and द्वितीयः with no space: the brackets
  are its own and suggest एष for एव, the word that 12 has. The suggestion is not stored, and in 10 a word space is
  stored where the bracket stood. The 1925 print has एव in both places and एष in the third.
- **A gap in 5:** the print has विद्युत्त त्स्तनयित्नुस्ते, with a space before the footnote figure, and the gap is
  kept. The footnote gives त्र स्त from four copies, and the 1925 print has विद्युत्तत्र स्तनयित्नुस्ते.
- **Kept as printed:** द्वे योनिस्तदेकं in 1 to 9, where the footnote gives the dual योनी for all nine (the 1925 print
  has it in 1 only); वा after स यत्र in 8, which the other eight do not have; and in the mantra of 14
  सर्वक्षुच्छ्रमोपनाशिनी, नर्जाते and प्रचुर्या या. The question marks in 1 to 9 are the print's.
- **Footnote variants of note in 14:** तलार्द्रौ for तलाग्रौ, द्भ्रमो for च्छ्रमो, नाशिनि for नाशिनी and प्रचुर्यः for
  प्रचुर्या. The 1925 print has each of these.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *The Samanya Vedanta Upanishads* with the commentary of Upanishad Brahmayogin, ed. A. Mahadeva Sastri, Adyar Library, Madras, 1921 (edition `adyar-samanya-vedanta-upanishads-1921`), this text on printed pp. 455 to 459, read from the page images of archive.org `wg1243` (leaves n486 to n490) | Public domain (published 1921); the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | *Ishadyashtottarashatopanishadah* (the 108 Upanishads in one volume), ed. Vasudev Laxman Shastri Panshikar, third edition, Nirnaya Sagar Press, Bombay, 1925, archive.org `Ishadi108Upanishads1925INirnaySagarPress`, this text on printed pp. 450 and 451 (leaves n462 and n463; leaf = printed page plus 12), page images read twice independently on 2026-12-23 | Public domain by the library's pre-1930 rule; compared, its readings recorded and never adopted |

No e-text was used for the text, and none was opened by the readers.

## Verification

| Status | Count |
|---|---|
| print-checked | 8 (both reads match letter for letter, and the witness does not differ in words) |
| witness-checked | 7 (the two reads match, and the witness differs in words, with the base kept; the reading is on the Check line) |
| single-source | 0 |
| doubtful | 0 |

A difference of spelling, sandhi, avagraha, word division, danda or question mark in the witness does not lower a
status; a different letter in a word does, a likely misprint in either print included (the stricter reading of the
rule, as in the Prashna), and so does a compound in one print against separate inflected words in the other. Both
readers of the witness transcribed it separately; where their two transcriptions differed, the place was looked at
again on the page image (none in this text). The page or pages named for the witness are those of its own passage that
holds the words, so two neighboring passages here can name the same page turn.

**Passages where the witness differs in words, the base kept:** 1, 4, 5, 8, 9, 11, 14. Each reading is on that
passage's Check line.

## Meanings

Each passage carries one line of our own plain English (`EN (ours)`), written fresh from the Sanskrit on 2026-12-23.
No translation was opened while writing, and the lines have not yet been compared with a public-domain translation;
that comparison is listed under Not yet done.

Terms fixed for this text: सवितृ; सावित्री is "Savitar; Savitri"; योनि is "womb"; मिथुन is "pair"; एव (in 1 to 9) is
"itself, himself"; वायु is "air"; छन्दस् is "meter"; आदित्य is "the sun"; दिव् is "sky"; पाद is "foot"; वरेण्य;
भर्गस्; धीमहि; प्रचोदयात् is "worthy of choice; splendor; let us meditate; may urge forward"; ऋषि; बीज; विनियोग; षडङ्ग
is "seer; seed; use; six limbs"; चतुर्विधपुरुषार्थ is "the fourfold aims of a person"; प्रणव is "Om"; अघ is "evil";
इत्युपनिषत् is "This is the Upanishad". The library's shared choices hold for आत्मन् "self". Words in parentheses are
supplied. "The commentary" in the notes is that of Upanishad Brahmayogin, printed below the text in the base print.

**Words shared with other stored texts.** The three feet of the Savitri verse in 10 to 12, and its words inside the
mantra of 14, are those of the Gayatri verse in the Surya Upanishad, 2; the English words are the same in both texts.
The words तत्सवितुर्वरेण्यम् of 10 are also in the Shvetashvatara Upanishad, 4.18, read there as "the choiceworthy
(light) of Savitar".

Notes on single lines:

- **1:** सविता, masculine, is the sun as the one who impels: "Savitar". सावित्री, feminine, is the verse addressed to
  him and the goddess of that verse: "Savitri". योनिः is singular beside "these two": together they are one womb, or
  source. Two manuscripts have the dual, "two wombs". मिथुन is a pair of male and female. The same frame returns in 1
  to 9. The commentary explains the frame as each of the two being the cause and the effect of the other.
- **4:** छन्दांसि, "the meters", are the verse forms of the Veda; the word can also stand for the Vedic verses
  themselves.
- **6:** आदित्य is "the sun" here and in 11; in the Surya Upanishad, where it is a god's name beside Surya, it is kept
  as "Aditya".
- **7:** नक्षत्र is "star"; the word also names the star groups through which the moon passes.
- **8:** Here alone वा, "or", stands in both halves; English says it once.
- **9:** पुरुष is "man" here because he is set against स्त्री, "woman".
- **10:** "Her" is Savitri, the verse of three feet (पाद) that 10 to 12 take one by one. भूः is the first of the three
  calls and is kept as a sound. The bracket [ष] after एव suggests एष, as in 12: "This is her first foot". The quoted
  foot breaks off before its noun, भर्गः, "splendor", which comes in 11.
- **11:** भुवः, the second call, is kept as a sound. The bracket [ष] again suggests एष: "This is her second foot".
  धीमहि is "let us meditate", as in the Surya Upanishad.
- **12:** स्वः, the third call, is kept as a sound. "Who" is Savitar. The second sentence follows without a link in
  the Sanskrit. प्रजनयतः is "bring forth offspring". The commentary joins it to the verse: Savitar and Savitri, as man
  and woman, bring forth the world.
- **13:** पुनर्मृत्यु is "repeated death", dying again after this life.
- **14:** Bala ("strength") and Atibala ("beyond strength") are two mantras, addressed as goddesses. Words of the
  Savitri verse are set inside the mantra, so it does not run as plain sentences: नर्जाते (read as नः जाते) and
  प्रचुर्या या are translated piece by piece. प्रणव, "Om", is the name of that syllable. The seed syllables klam,
  hrim, klim, hum, phat and svaha are written as sounds. The "six limbs" are the parts of the body touched while the
  mantra is said. अमृत is "the deathless", here the drink of deathlessness on their palms.
- **15:** सलोकता is a share in the same world. एव is carried by "herself".

Places marked as uncertain:

- 1: योनिः is singular beside ते द्वे, "these two", in 1 to 9; rendered "These two are the womb". The variant has the
  dual.
- 10 and 11: एव is translated as it stands ("indeed"); the bracket [ष] would give "This is her first foot" and "This
  is her second foot", as in 12.
- 14: वेदसारे मयूखे is locative singular as read, "in the ray that is the essence of the Veda"; it could also be a
  loose dual said of the two goddesses. बलातिबलान्तौ is read as "ending in Bala and Atibala".
- 14: in the mantra नर्जाते and प्रचुर्या या cannot be construed with confidence; read as "for us, O born one" and "in
  abundance, she who". Several forms that would be vocatives are irregular (सर्वक्षुच्छ्रमोपनाशिनी).
- 14: महाबले is read as an epithet, "you of great strength"; it could also be a name, Mahabala.

## How to use a line

0. **Only where the audience shares the tradition** (Rajesh Namase, 2026-11-09). The Savitri answers who Savitar and Savitri are in nine pairs and in the three feet of the Savitri verse, inside the Upanishads' own belief; in a mixed-faith thread, use the references in `../../../sayings/` instead.
1. Pick a line from Index A for a group, or from Index B for your own decisions; open [`savitri.md`](savitri.md),
   copy the Sanskrit exactly, and give the reference and our meaning in the same message. Quote only the line the row
   gives, unless the row says otherwise.
2. Format: `Savitri 8: "मन एव सविता वाक् सावित्री" (Mind itself is Savitar, speech is Savitri).`
3. Hard lines apply: a line supports the point and never labels a person. The nine pairs are the text's image for Savitar and Savitri together; no pair, and above all not man and woman (9, 12), is quoted as a rule for people, marriage or children.
4. **Never hand 13 or 15, on conquering repeated death and winning Savitri's world, to someone dying or bereaved as a promise,** and never quote 14, where the mantra drives away hunger and weariness, to someone hungry, poor, fasting, ill or struggling with eating. The passages that read worst that way are in the do-not-use list below.

## Index A: for groups (each passage witness-checked or better; meanings are ours)

| Situation in a thread | Passage | Line to quote | Our meaning |
|---|---|---|---|
| Two things found together: fire and earth | **1** | अग्निरेव सविता पृथिवी सावित्री स यत्राग्निस्तत् पृथिवी | Who is Savitar, who is Savitri? Fire itself is Savitar, the earth is Savitri. Where that fire is, there is the earth; or where the earth is, there is fire. These two are the womb; that is one pair. Quote these words only, down to "there is the earth"; the rest says the same the other way round and calls the two the womb and one pair. The pair is the text's image, never a rule for people |
| The sun and the sky, one of the nine pairs | **6** | आदित्य एव सविता द्यौः सावित्री | Who is Savitar, who is Savitri? The sun itself is Savitar, the sky is Savitri. Where that sun is, there is the sky; or where the sky is, there is the sun. These two are the womb; that is one pair. Quote these words only; the rest of the passage says where the sun is, there is the sky, and calls the two the womb and one pair |
| Mind and speech together, in a talk on speaking | **8** | मन एव सविता वाक् सावित्री स यत्र वा मनस्तद्वाक् | Who is Savitar, who is Savitri? Mind itself is Savitar, speech is Savitri. Where that mind is, there is speech; or where speech is, there is mind. These two are the womb; that is one pair. Quote these words only, down to "there is speech"; the rest says the same the other way round and calls the two the womb and one pair. Never quote it to judge anyone's speech or silence |

## Index B: personal counsel (for one's own decisions; not for quoting at a person)

| Situation | Passage | Line | Our meaning |
|---|---|---|---|
| Air and space, one of the nine pairs, for one's own reading | **3** | वायुरेव सविताऽऽकाशः सावित्री | Who is Savitar, who is Savitri? Air itself is Savitar, space is Savitri. Where that air is, there is space; or where space is, there is air. These two are the womb; that is one pair. Quote these words only; the rest of the passage says where air is, there is space, and calls the two the womb and one pair |
| The splendor named in fire, the sun and the moon | **11** | आदित्यो वै भर्गश्चन्द्रमा वै भर्गः | Of her, indeed, the second foot, made of splendor: bhuvah, on the splendor of the god let us meditate. Fire indeed is the splendor; the sun indeed is the splendor; the moon indeed is the splendor. Quote these words only; the passage first gives the second foot of the Savitri verse, "on the splendor of the god let us meditate", and names fire as the splendor just before these words. An image for meditation, never a promise about light, sight or health |

## Do not use in groups

These passages stay readable in the Reading Room. Each one below carries its "Do not use in groups" line in its block,
with its row in `docs/caution-labels.tsv`; the text's `reading` layer also keeps every passage out of guidance until a
passage is given a `Guide: yes` line. The whole text speaks from within one faith; rule 0 above covers that, so it is
not listed as a reason here.

| Passages | Why |
|---|---|
| 9 | Man and woman as one of nine pairs: never to press anyone toward marriage, against whom they love, or on being single, divorced or widowed. Never guidance |
| 12 | Woman and man bringing forth offspring: wounds and presses someone with no child, a lost child or pregnancy, or who does not want children. Never guidance |
| 13 | Knowing Savitri conquers repeated death: a promise about death to someone dying, ill or bereaved. Never guidance |
| 14 | The mantra used to drive away hunger and weariness: never a way to do without food or rest for someone hungry, poor, fasting, ill or struggling with eating. Never guidance |
| 15 | Winning the same world as Savitri: a promise about the world after death to someone dying or bereaved. Never guidance |

The rest of the text (1 to 8, 10, 11) carries no caution line. Of these, 2, 4, 5, 7 and 10 are in no index: they are the other pairs, Varuna and the waters, sacrifice and the meters, thunder and lightning, the moon and the stars, and the first foot of the verse, and the indexed pairs carry the pattern.

**Guide lines.** None is added or proposed; choosing them is for Rajesh Namase.

**MAP candidates.** No rows are added to `MAP.md` yet. Candidates for a later change, from the indexes above:

- Pairs found together, fire and earth, sun and sky, mind and speech: Savitri 1, Savitri 6 and Savitri 8 (Index A).
- Air and space, and the splendor in fire, sun and moon, for one's own reading: Savitri 3 and Savitri 11 (Index B).
- No candidate from man and woman (9, 12), repeated death (13), hunger (14) or Savitri's world (15).

## Corrections log

- **2026-12-23, ingest.** Two readers transcribed the 15 passages from the page images of the 1921 Adyar print, each
  without seeing the other's work. The script comparison found no difference in any passage.
- **2026-12-23, witness.** The 1925 Nirnaya Sagar print was read twice independently from its page images and compared
  by script: 7 passages differ in words (listed under Verification) and the rest only in spelling, sandhi, word
  division and dandas. The two transcriptions of the witness agree on every letter of this text.
- **2026-12-23, meanings and registration.** English lines written; the text registered as unreleased in the `reading`
  layer.
- **2026-12-24, fresh review.** A reviewer who had not seen the drafting read every passage and this file against the
  Sanskrit. English lines changed: 13, 15. Notes changed: 15. Caution leads added: none. Statuses changed: none; the
  counts stay 8 and 7. The terms list and the sentences on words shared with other stored texts were brought up to
  date. No Sanskrit was changed.
- **2026-12-27, outside reading.** An outside reader wrote out a meaning of every passage from the Sanskrit and
  compared it with ours. A fresh reader checked each point against the Sanskrit and the commentary printed with the
  base text. English changed in 8 ("or" stands once). Notes were added. No Sanskrit letter and no status changed.

- **2026-12-29, stage 4.** Added: How to use a line, Index A (3 passages), Index B (2), the do-not-use list, MAP candidates (no MAP rows), and a caution line in the block of 5 passages, with their rows in `docs/caution-labels.tsv`. Every caution lead under Not yet done was tested against its passage; no lead was dropped. The introduction stays a draft, waiting for approval. In `docs/texts.json` the unit is now `parts`, since the text is held in one file. No Sanskrit, English line or status was changed, and no `Guide: yes` line, release or cover was added.
- **2026-12-29, review of stage 4.** A second reader read every passage against the introduction, the indexes and the
  caution lines; its corrections are applied. No Sanskrit, English line or status changed. The introduction is approved
  after this cross review (Rajesh Namase, 2026-12-29: introductions are reviewed by a second reader and then approved).
- **2026-12-29, base print and release.** Rajesh Namase, 2026-12-29, confirmed the base print. Released to
  the public site with twelve other Upanishads.

## Not yet done

- **MAP rows:** none yet; the candidates are listed above, under MAP candidates.

- **Meanings against a public-domain translation**, as was done for the Prashna.
- **Cover:** painted (2026-12-29): sun and sky, moon and stars, man and woman.
