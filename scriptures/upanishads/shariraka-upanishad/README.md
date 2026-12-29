# Shariraka Upanishad: the whole text

The *Shariraka Upanishad*: 20 numbered passages: prose, with verses at 8 to 11 and 16 to 19 and a half verse at 20, all stored in one file, [`shariraka.md`](shariraka.md).

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-23, on the instruction to add every Upanishad to the
reading section (Rajesh Namase, 2026-12-22, GitHub issue #114). The base is the 1921 Adyar print; that choice is ours,
made for this text on 2026-12-23 (see Edition and conventions), and is
confirmed (Rajesh Namase, 2026-12-29). Stage 3 (meanings) done
2026-12-23: every passage has our one-line English (see Meanings below). Stage 4 (indexes and caution lines) done 2026-12-29: Index A (3 passages), Index B (2), the do-not-use list and 9 caution lines, with MAP candidates listed below and no MAP rows yet. Stage 5 (a fresh-context review) done 2026-12-24. The introduction below is approved after cross review (see the
Corrections log). The text is registered
in `docs/texts.json` and released to the
public site on 2026-12-29.

**Name.** Both prints head the text शारीरकोपनिषत् (the 1925 print adds ॥ ६५ ॥, its number in that book, and closes it
इति शारीरकोपनिषत्समाप्ता), so the registry's Devanagari title is शारीरकोपनिषत्. The opening verse that the 1925 print
sets before the text calls it शरीरोपनिषद्. The 1921 print closes with इत्युपनिषत् inside passage 20; the name stands
again in the commentary's closing line, शारीरकोपनिषद्विवरणं, which counts the text as the 62nd.

**Layer.** Registered in the `reading` layer, so no passage is offered as guidance until a passage is chosen for the
Guide with a `Guide: yes` line.

## Introduction (approved after cross review; Rajesh Namase, 2026-12-29)

> The Shariraka Upanishad sets out what a person is made of, as a set of lists (1, 17 to 20). The body is a coming
> together of earth, water, fire, air and space (1). The five organs of knowledge and the five organs of action have
> their objects in these elements (2 to 3), and the inner instrument is fourfold: mind, intellect, ego and thought
> (4). Parts and states of the body are shared out among the elements (5), and each element has its own qualities,
> from five in earth to one in space (6). Next come three qualities of another kind, sattva (clarity), rajas (drive)
> and tamas (dullness), with the marks of each (7 to 13). Four states follow, waking, dream, deep sleep and the
> fourth, told apart by the instruments at work in them (14). The living self is named the knower of the field, which
> is the body (15), and the subtle body is made of seventeen parts (16). The text ends with a count: eight natures,
> ten organs and five objects make twenty-three principles (17 to 19), the unmanifest is the twenty-fourth, and the
> person is beyond (20).

## Numbering

By passage number (`Shariraka 14`): the 20 numbers of the base print (Adyar, 1921), which numbers every passage. One
count runs through 17 to 20: the eight natures (17), the list of ten organs (18), the five objects and the total of
twenty-three (19), and the twenty-fourth (20). The 1925 Nirnaya Sagar print has only nine numbers: its 1 holds 1 to 8
here, its 2, 3 and 4 are 9, 10 and 11, its 5 holds 12 to 16, and its 6 to 9 are 17 to 20.

## Edition and conventions

- **Base:** the text as printed in the 1921 Adyar print (below), the Upanishad's text set in larger type above the
  commentary, printed pp. 423 to 428. It is chosen as the base because it numbers 20 passages, while the 1925 Nirnaya
  Sagar print has only nine numbers for the same text.
- **The scan.** Read from archive.org `wg1243`, leaves n454 to n459 (leaf = printed page plus 31). Both readers opened
  the title page first.
- **Two reads.** Every passage was read from the page images twice, independently (2026-12-23), by two readers working
  separately, neither opening the other's transcription, the repository or an e-text. Compared by script, the two
  reads match on every letter and mark of all 20 passages.
- **No mark is supplied and no letter corrected from the witness.** The stored text is the base print's throughout.
- **Spelling, sandhi and word division follow the print.** Differences of that kind in the witness are not listed; a
  Check line names every reading that differs in words.
- **Line breaks** follow the print. A hyphen at a line end is the print's.
- **Marks:** each passage ends ॥ N ॥ in Devanagari digits, as the library writes them; the print's dandas inside a
  passage are kept.
- **Not stored:** the peace chant, given by its first words only (सह नाववतु—इति शान्तिः), the correction the print
  suggests in square brackets in 19, the editor's topic headings above the passages, his one footnote of a variant
  reading (in 5), and Upanishad Brahmayogin's commentary with its closing line.
- **Square brackets:** in 19 the print has प्र[प्रा]कृतानि: the brackets are its own and suggest प्राकृतानि for
  प्रकृतानि. The suggestion is not stored. The 1925 print has प्रकृतानि.
- **Kept as printed:** सात्विक with one त् in 9 and 13, against सात्त्विक in 7 and 12; सप्तदशभिःसूक्ष्मं in 16, with
  no space after the visarga.
- **The scan:** the thin stroke of the vowel sign े is lost in several words, as in चैते (2 to 4), and only its
  slanted head is left; in त्वक्चक्षुषी and वाक्चैव (18) the joined letter is small and crowded and could be taken for
  क्क. Both readers read े and क्च. Braces drawn by hand in the margins are left out.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *The Samanya Vedanta Upanishads* with the commentary of Upanishad Brahmayogin, ed. A. Mahadeva Sastri, Adyar Library, Madras, 1921 (edition `adyar-samanya-vedanta-upanishads-1921`), this text on printed pp. 423 to 428, read from the page images of archive.org `wg1243` (leaves n454 to n459) | Public domain (published 1921); the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | *Ishadyashtottarashatopanishadah* (the 108 Upanishads in one volume), ed. Vasudev Laxman Shastri Panshikar, third edition, Nirnaya Sagar Press, Bombay, 1925, archive.org `Ishadi108Upanishads1925INirnaySagarPress`, this text on printed pp. 392 and 393 (leaves n404 and n405; leaf = printed page plus 12), page images read twice independently on 2026-12-23 | Public domain by the library's pre-1930 rule; compared, its readings recorded and never adopted |

No e-text was used for the text, and none was opened by the readers.

## Verification

| Status | Count |
|---|---|
| print-checked | 14 (both reads match letter for letter, and the witness does not differ in words) |
| witness-checked | 6 (the two reads match, and the witness differs in words, with the base kept; the reading is on the Check line) |
| single-source | 0 |
| doubtful | 0 |

A difference of spelling, sandhi, avagraha, word division, danda or question mark in the witness does not lower a
status; a different letter in a word does, a likely misprint in either print included (the stricter reading of the
rule, as in the Prashna), and so does a compound in one print against separate inflected words in the other. Both
readers of the witness transcribed it separately; where their two transcriptions differed, the place was looked at
again on the page image (none in this text). The page or pages named for the witness are those of its own passage that
holds the words, so two neighboring passages here can name the same page turn.

**Passages where the witness differs in words, the base kept:** 2, 5, 9, 13, 14, 16. Each reading is on that passage's
Check line.

## Meanings

Each passage carries one line of our own plain English (`EN (ours)`), written fresh from the Sanskrit on 2026-12-23.
No translation was opened while writing, and the lines have not yet been compared with a public-domain translation;
that comparison is listed under Not yet done.

Terms fixed for this text: महाभूत is "great element"; तेजस्, अग्नि is "fire"; आपः is "water"; वायु, अनिल is "air";
ज्ञानेन्द्रिय, बुद्धीन्द्रिय is "organ of knowledge"; कर्मेन्द्रिय is "organ of action"; विषय is "object"; श्रोत्र is
"the ear"; चक्षुस् is "the eye"; घ्राण is "the nose"; त्वच् is "the skin"; बुद्धि, धी is "intellect"; अहंकार is "ego";
चित्त is "thought"; अन्तःकरण is "inner instrument"; संकल्प is "intention"; अभिमान is "self-regard"; मैथुन is "sexual
union"; मोह is "delusion"; आस्तिकत्व is "belief"; धर्म is "dharma"; तुरीय is "the fourth"; जीवात्मन् is "the living
self"; लिङ्ग is "linga"; प्रकृति is "nature"; विकार is "modification"; तत्त्व is "principle"; अव्यक्त is "the
unmanifest"; प्रधान is "the primal ground". The library's shared choices hold for आत्मन् "self", ब्रह्म "Brahman",
प्राण "breath", पुरुष "person". Words in parentheses are supplied. "The commentary" in the notes is that of Upanishad
Brahmayogin, printed below the text in the base print.

**Words shared with other stored texts.** The second sentence of 1, from यत् कठिनं सा पृथिवी on, stands almost word
for word in the Garbha Upanishad, 2, and is translated the same way. The list of the organs of action in 3
(वाक्पाणिपादपायूपस्थ) is also in the Surya Upanishad, 5, in the same English; in the list of their works the Surya has
आगमन, "coming", for गमन, "going", and आनन्द is "joy" here and "bliss" there.

Notes on single lines:

- **1:** The second sentence is almost word for word the same as in the Garbha Upanishad, 2, and is translated the
  same way. तेजस् is "fire" here, as अग्नि is in passage 2; both name the same element.
- **2:** The first list runs from space to earth, while the last phrase names the elements from earth onward; the line
  keeps both as they stand. घ्राण is "the nose", to keep it apart from गन्ध, "smell". All five are named as organs of
  the body: the ear, the skin, the eye, the tongue and the nose.
- **3:** विसर्ग is "discharge" and आनन्द "joy", the work of the last two organs.
- **4:** अहंकार is "ego" and चित्त "thought". संकल्प and विकल्प, "intention and wavering", go together as the work of
  the mind, so that four activities match the four parts. अवधारणा is "retention", holding a thing firmly; it can also
  mean ascertaining. गलान्त is "the end of the throat" and could be "inside the throat". वदन is the face or the mouth.
- **5:** नाडी is "channel", any vessel of the body. स्थूलाक्षि is taken as "the gross eyes", the physical ones; स्थूल
  could also stand alone in the list as "bulk". विलेखन is scratching or scraping. मोह, "delusion", is listed twice,
  under fire and under space, as in the Sanskrit. A variant adds "parts" to the last sentence.
- **6:** गुण is "quality" here for what the senses find in each element, and again from passage 7 for sattva, rajas
  and tamas; the Sanskrit uses the one word for both.
- **7:** सत्त्व is clarity and goodness, रजस् drive and passion, तमस् darkness and dullness. The Sanskrit has the
  adjectives (सात्त्विक, राजस, तामस), which are "sattvic", "rajasic" and "tamasic" here and in the passages that
  follow.
- **8:** The sentence runs on into passage 9, from which the words in parentheses come. ब्रह्मचर्य is "chastity", the
  student's life of chastity. अपरिग्रह is "not hoarding", taking no possessions.
- **9:** "All these" takes in the list of passage 8. आस्तिकत्व is "belief", the conviction that there is something
  beyond what is seen; "faith" is kept for श्रद्धा. अहिंसता is "doing no harm", nearly the same as अहिंसा,
  "harmlessness", in 8; the Sanskrit lists both. The commentary explains the first as not harming living beings and
  the second as not harming the self, which is harmed when the body is taken for the self; "(to the self)" comes from
  there.
- **10:** भोक्ता is "enjoyer", the one who experiences pleasure and pain alike. अभिमानवान्, "full of self-regard", has
  the same word as "self-regard" in passage 4.
- **11:** राग is "passion", attachment and longing.
- **12:** The adjectives are masculine, so "(one)" is supplied. The text does not say above or below what. The
  commentary takes it of the worlds to which the three qualities lead, and quotes Bhagavad Gita 14.18, where those in
  sattva go upward.
- **13:** धर्म is kept as "dharma": right conduct, duty and rite. तिमिरान्धम् is neuter and may be knowledge blinded
  by darkness, or blind darkness itself; the line leaves it open.
- **14:** तुरीय is "the fourth". The fourteen are the five organs of knowledge, the five of action and the four inner
  ones. करण is "instrument", as in अन्तःकरण, "inner instrument"; चित्त is "thought", as in passage 4. केवल is "bare"
  and एव "alone".
- **15:** The first compound is hard. उन्मीलित and निमीलित, "opened" and "closed", are words for the eyes; "(sight)"
  comes from the commentary, which explains the opened sight as ignorance, looking at what is other than the self, and
  the closed sight as knowledge. The living being and the supreme self both stand between the two, and of those two
  (मध्ये) the living self is the knower of the field, since it takes the body as itself and as its own. जीव is "living
  being" and जीवात्मन् "the living self". क्षेत्र, "the field", is the body.
- **16:** बुद्धीन्द्रिय is "organs of knowledge", the same five as ज्ञानेन्द्रिय in passage 2. धी is "intellect", as
  बुद्धि is elsewhere, and makes the count seventeen. लिङ्ग is literally "mark" or "sign", here a name for the subtle
  body.
- **17:** प्रकृति is "nature", here in the plural for the eight from which other things come; विकार is "modification",
  what comes from them. The verse says sixteen; passages 18 and 19 go on to name fifteen, ten organs and five objects.
- **18:** The list runs on into passage 19. चक्षुषी, a dual, is "the two eyes", counted as one organ, as the hands and
  the feet are.
- **19:** The sentence began in passage 18, and the twenty-three also take in the eight of passage 17. तत्त्व is
  "principle". प्रकृतानि as printed is "spoken of", the ones under discussion; the print's own bracket suggests
  प्राकृतानि, "born of nature".
- **20:** चतुर्विंशतिः is in form "twenty-four", used here for the twenty-fourth. अव्यक्त is "the unmanifest" and
  प्रधान "the primal ground", literally the chief thing: two names for nature before it takes shape. परः is "beyond"
  and also "highest".

Places marked as uncertain:

- 4: अवधारणा is taken as retention and could be ascertaining; गलान्तम् is taken as the end of the throat and could be
  inside the throat.
- 5: स्थूलाक्ष्युन्मेषनिमेष is taken as the opening and closing of the gross eyes; स्थूल could be a separate item in
  the list.
- 13: तिमिरान्धम् has no noun; taken as what is blinded by darkness.
- 15: the compound उन्मीलितनिमीलितमध्यस्थजीवपरमात्मनोः is obscure; taken with the commentary, so that both the living
  being and the supreme self stand in the middle. The living being and the living self are then the same.
- 17: the verse says sixteen modifications, while 18 and 19 name fifteen; translated as it stands.
- 19: प्रकृतानि outside the bracket is translated (spoken of); the print's bracket suggests प्राकृतानि (born of
  nature).
- 20: चतुर्विंशतिः is a cardinal, twenty-four; taken as the twenty-fourth.

## How to use a line

0. **Only where the audience shares the tradition** (Rajesh Namase, 2026-11-09). The Shariraka is an old set of lists of the body, the organs, the three qualities and the principles, inside the Upanishads' own account of a person; it is not medical knowledge, and in a mixed-faith thread the references in `../../../sayings/` are the ones to use instead.
1. Pick a line from Index A for a group, or from Index B for your own decisions; open [`shariraka.md`](shariraka.md),
   copy the Sanskrit exactly, and give the reference and our meaning in the same message. Quote only the line the row
   gives, unless the row says otherwise.
2. Format: `Shariraka 1: "यत् कठिनं सा पृथिवी" (What is hard is earth).`
3. Hard lines apply: a line supports the point and never labels a person. The three qualities (7 to 13) are never quoted to call anyone sattvic, rajasic or tamasic, and nothing here is quoted as medical fact or as a diagnosis.
4. **Never hand the lists of marks (8, 9, 11) to someone ill, exhausted, depressed or grieving, or about their sexual life, possessions or belief, as a verdict on them,** and never quote 12 or 13 to rank people, families or castes. The passages that read worst that way are in the do-not-use list below.

## Index A: for groups (each passage witness-checked or better; meanings are ours)

| Situation in a thread | Passage | Line to quote | Our meaning |
|---|---|---|---|
| The body as a coming together of the five elements, as this text lists them | **1** | अथातः पृथिव्यादिमहाभूतानां समवायं शरीरम् | Now, then: the body is a coming together of the great elements, earth and the rest. What is hard is earth, what is liquid is water, what is hot is fire, what moves about is air, what is hollow is space. Quote the first sentence only; the rest says what is hard is earth, what is liquid is water, and so on. An old list, never a statement about anyone's body or health |
| Five qualities in earth down to one in space, in a talk on the elements | **6** | शब्दस्पर्शरूपरसगन्धाः पृथिवीगुणाः । शब्दस्पर्शरूपरसाश्चापां गुणाः । शब्दस्पर्शरूपाण्यग्निगुणाः । शब्दस्पर्शाविति वायुगुणौ । शब्द एक आकाशस्य | Sound, touch, form, taste and smell are the qualities of earth. Sound, touch, form and taste are the qualities of water. Sound, touch and form are the qualities of fire. Sound and touch are the two qualities of air. Sound alone is (the quality) of space. The whole passage. Sound, touch, form, taste and smell are shared out among the elements in a pattern; never quote the pattern as physics or as a remark on anyone's senses |
| Four states named: waking, dream, deep sleep and the fourth | **14** | जाग्रत्स्वप्नसुषुप्तितुरीयमिति चतुर्विधा अवस्थाः | Waking, dream, deep sleep and the fourth: the states are of four kinds. Waking is joined with fourteen instruments: the organs of knowledge, the organs of action and the fourfold inner instrument. Dream is joined with the fourfold inner instrument alone. Deep sleep has thought as its one instrument. The fourth is joined with the bare living being alone. Quote the first sentence only; the rest tells the states apart by the instruments at work in them. Never use the list to diagnose anyone's sleep or state of mind |

## Index B: personal counsel (for one's own decisions; not for quoting at a person)

| Situation | Passage | Line | Our meaning |
|---|---|---|---|
| Naming the inner instrument: mind, intellect, ego and thought | **4** | मनोबुद्धिरहंकारश्चित्तमित्यन्तःकरणचतुष्टयम् | Mind, intellect, ego and thought: this is the fourfold inner instrument. Of these, in order, these objects have the nature of intention and wavering, determination, self-regard, and retention. The place of the mind is the end of the throat, of the intellect the face, of the ego the heart, of thought the navel. Quote the first sentence only; the rest gives their objects and their places in the body. A list for noticing one's own mind at work, never a diagnosis and never a label for another person |
| Noticing self-regard in oneself: "I am the doer, I am the enjoyer" | **10** | अहं कर्ताऽस्म्यहं भोक्ताऽस्म्यहं वक्ताऽभिमानवान् | I am the doer, I am the enjoyer, I (am) the speaker, full of self-regard: these are declared by the best knowers of Brahman to be the qualities of the rajasic (one). Quote the first half only; the second half declares these the qualities of the rajasic one. For one's own decisions only: never call oneself or anyone else rajasic, or any fixed kind of person, from this list |

## Do not use in groups

These passages stay readable in the Reading Room. Each one below carries its "Do not use in groups" line in its block,
with its row in `docs/caution-labels.tsv`; the text's `reading` layer also keeps every passage out of guidance until a
passage is given a `Guide: yes` line. The whole text speaks from within one faith; rule 0 above covers that, so it is
not listed as a reason here.

| Passages | Why |
|---|---|
| 3 | The anus and generative organ named, with discharge and joy: never to a child or as a remark on a body. Never guidance |
| 5 | Bodily fluids, sexual union, hunger, fear and anger listed as plain matter: never to a child, and no verdict on fear, anger, appetite or fatigue. Never guidance |
| 8 | Chastity and not hoarding among the marks of goodness: no verdict on anyone's sexual life or possessions. Never guidance |
| 9 | Belief among the marks of goodness: no judgment on someone who does not believe. Never guidance |
| 10 | "I am the doer, I am the enjoyer", the marks of the rajasic: no verdict on anyone's character. In Index B for its first half, as private counsel only |
| 11 | Sleep, tiredness and sexual union beside theft as marks of darkness: no verdict on someone ill, exhausted, depressed or grieving, or on a sexual life. Never guidance |
| 12 | Above, middle and below for the three kinds: never to rank people, families or castes. Never guidance |
| 13 | Blindness as a figure for the lowest state, and dharma knowledge ranked below right knowledge: wounds someone blind or losing sight, and is never leave to drop a duty. Never guidance |
| 18 | The anus and generative organ named again, in the count of the organs: never to a child or as a remark on a body. Never guidance |

The rest of the text (1, 2, 4, 6, 7, 14, 15, 16, 17, 19, 20) carries no caution line. Of these, 2, 7, 15, 16, 17, 19 and 20 are in no index: 7 is the heading for the three qualities, and 17, 19 and 20 belong to the closing count of the principles.

**Guide lines.** None is added or proposed; choosing them is for Rajesh Namase.

**MAP candidates.** No rows are added to `MAP.md` yet. Candidates for a later change, from the indexes above:

- The elements and their qualities, as old lists for discussion: Shariraka 1 and Shariraka 6 (Index A).
- Waking, dream, deep sleep and the fourth, named: Shariraka 14 (Index A).
- The inner instrument, and noticing self-regard in oneself: Shariraka 4 and Shariraka 10 (Index B).

## Corrections log

- **2026-12-23, ingest.** Two readers transcribed the 20 passages from the page images of the 1921 Adyar print, each
  without seeing the other's work. The script comparison found no difference in any passage.
- **2026-12-23, witness.** The 1925 Nirnaya Sagar print was read twice independently from its page images and compared
  by script: 6 passages differ in words (listed under Verification) and the rest only in spelling, sandhi, word
  division and dandas. The two transcriptions of the witness agree on every letter of this text.
- **2026-12-23, meanings and registration.** English lines written; the text registered as unreleased in the `reading`
  layer.
- **2026-12-24, fresh review.** A reviewer who had not seen the drafting read every passage and this file against the
  Sanskrit. English lines changed: 4, 16, 17, 20, and the introduction. Notes changed: 4. Caution leads added: 8.
  Status changed: 20 is now print-checked, because the word the Check line called missing (इत्युपनिषत्) does stand in
  the 1925 print, beside its closing chant; the counts are 14 and 6. The terms list and the sentences on words shared
  with other stored texts were brought up to date. No Sanskrit was changed.
- **2026-12-27, outside reading.** An outside reader wrote out a meaning of every passage from the Sanskrit and
  compared it with ours. A fresh reader checked each point against the Sanskrit and the commentary printed with the
  base text. The sense changed in 9 (doing no harm to the self) and 15 (the living being and the supreme self both
  stand in the middle). English changed as well in 2, 7 and 18. No Sanskrit letter and no status changed.

- **2026-12-29, stage 4.** Added: How to use a line, Index A (3 passages), Index B (2), the do-not-use list, MAP candidates (no MAP rows), and a caution line in the block of 9 passages, with their rows in `docs/caution-labels.tsv`. Every caution lead under Not yet done was tested against its passage; no lead was dropped. The introduction stays a draft, waiting for approval. In `docs/texts.json` the unit is now `parts`, since the text is held in one file. No Sanskrit, English line or status was changed, and no `Guide: yes` line, release or cover was added.
- **2026-12-29, review of stage 4.** A second reader read every passage against the introduction, the indexes and the
  caution lines; its corrections are applied. No Sanskrit, English line or status changed. The introduction is approved
  after this cross review (Rajesh Namase, 2026-12-29: introductions are reviewed by a second reader and then approved).
- **2026-12-29, base print and release.** Rajesh Namase, 2026-12-29, confirmed the base print. Released to
  the public site with twelve other Upanishads.

## Not yet done

- **MAP rows:** none yet; the candidates are listed above, under MAP candidates.

- **Meanings against a public-domain translation**, as was done for the Prashna.
- **Cover:** painted (2026-12-29): earth, water, fire, wind and space around one person.
