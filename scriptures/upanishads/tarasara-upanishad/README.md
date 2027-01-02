# Tarasara Upanishad: the whole text

The *Tarasara Upanishad*: 26 numbered passages in three khandas, prose with a few verses (2.2 to 2.5, 3.11 and 3.12),
in one file, [`tarasara.md`](tarasara.md):

| Khanda | Passages | Print-checked | Witness-checked |
|---|---|---|---|
| 1 | 6 | 2 | 4 |
| 2 | 7 | 6 | 1 |
| 3 | 13 | 10 | 3 |

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-29 from page images read on 2026-12-27, on the
instruction to add every Upanishad to the reading section (Rajesh Namase, 2026-12-22, GitHub issue #114). The base is
the 1923 Adyar print; that choice is ours, made for this text (see Edition and conventions), and is not yet confirmed.
Stage 3 (meanings) done 2026-12-27: every passage has our one-line English (see Meanings below). Stage 4 (indexes and
caution lines) done 2026-12-29; no MAP row is added, and MAP candidates are listed below. Stage 5 (a fresh-context
review) done 2026-12-29. The introduction below is approved after cross review (see the Corrections log). The text is
registered in `docs/texts.json` with `released: false`.

**Name.** Both prints head the text तारसारोपनिषत्, "the essence of the taraka", the mantra that carries across, and
that is the registry's Devanagari title, which the English title follows. The 1925 Nirnaya Sagar print adds ॥ ९४ ॥,
its number in that book, and closes the text इति तारसारोपनिषत्समाप्ता. The base print has no closing line that names
the text; its commentary counts it as the 91st of the 108.

**Layer.** Registered in the `reading` layer, so no passage is offered as guidance until a passage is chosen for the
Guide with a `Guide: yes` line.

## Introduction (approved after cross review; Rajesh Namase, 2026-12-29)

> This short Upanishad teaches the taraka, "that which carries across": a mantra, a sacred formula for reciting, by
> which, it says, a person becomes deathless (1.2, 1.5, 2.1). Brihaspati tells Yajnavalkya that Avimukta, "the place
> never left", is Kurukshetra, the gods' place of sacrifice and the seat of Brahman, the highest reality, for all
> beings (1.1). The text says that wherever one goes one should think of that very place as Kurukshetra, that there,
> when a creature's breaths are departing, Rudra, that is Shiva, explains the taraka, by which that creature becomes
> deathless and is liberated, and that one should therefore resort to Avimukta and not leave it (1.2). We do not
> promise that: it is the text's word about death, and no place makes a death better. Bharadvaja asks what the taraka
> is, and Yajnavalkya answers with the mantra of eight syllables, Om namo narayanaya, "Om, homage to Narayana"; he
> says what each syllable is, from Brahma to the highest self, and that whoever knows this becomes deathless (1.4,
> 1.5). That means release from birth and death, and we do not promise it; no mantra keeps anyone from dying. The text
> then calls Om by itself the highest Brahman and the subtle form of the same mantra, with eight parts of its own
> (2.1). In the verses that follow, the eight parts are Rama, the hero of the Ramayana, and his companions: Brahma,
> who bears the name Jambavan, Upendra (a name of Vishnu), the leader of the monkeys, Shiva, remembered as Hanuman,
> Shatrughna, Bharata, Lakshmana, Sita, and last, beyond them, Rama himself as the highest self (2.2 to 2.5). Asked by
> which mantras the highest self is pleased, Yajnavalkya gives eight, one for each part, all of them homage to
> Narayana; the last says: I am the highest self, Brahman alone; I am Rama (3.1 to 3.9). The text says that whoever
> studies this eightfold mantra becomes purified by fire, by air and by the sun and purifies ten before and ten after,
> and that whoever knows it reaches the place of Narayana (3.10). That is not true of purity: no study purifies a
> person, or anyone before or after them. We do not promise the place of Narayana. Two verses on the highest place of
> Vishnu, which the wise always see, stand near the end (3.11, 3.12).

## Numbering

By khanda and passage (`Tarasara 2.5`). The base print (Adyar, 1923) starts its numbers again in each of the three
khandas, which have 6, 7 and 13 passages, 26 in all, with no number missing. The 1925 Nirnaya Sagar print calls the
three parts quarters (पाद) and numbers only some passages: its 2.1 to 2.4 are our 2.2 to 2.5, and its 3.1 to 3.8 are
our 3.2 to 3.9.

## Edition and conventions

- **Base:** the text as printed in the 1923 Adyar print (below), the Upanishad's text set in larger type above the
  commentary, printed pp. 78 and 80 to 85. It is chosen as the base because it numbers every passage, 26 in all, and
  because it has the commentary. In 1.5 and 3.9 its words are easier to construe than those of the 1925 Nirnaya Sagar
  print. The editor says in a footnote that he moved one sentence, the second of 1.1, to agree with the commentary;
  the manuscripts and the 1925 print have it in 1.2, before अत्र हि.
- **The scan.** Read from archive.org `wg1248`, leaves n103 and n105 to n110 (leaf = printed page plus 25). Both
  readers opened the title page first.
- **Two reads.** Every passage was read from the page images twice, independently (2026-12-27), by two readers working
  separately, neither opening the other's transcription, the repository or an e-text. Compared by script, the two
  reads match on every letter of all 26 passages.
- **No mark is supplied and no letter corrected.** The stored text is the base print's throughout.
- **Spelling, sandhi and word division follow the print.** Differences of that kind in the witness are not listed; a
  Check line names every reading that differs in words.
- **Line breaks** follow the print. A hyphen at a line end is the print's.
- **Marks:** each passage ends ॥ N ॥ in Devanagari digits, as the library writes them; the print's dandas inside a
  passage are kept.
- **Not stored:** the peace chant, given by its first words only (पूर्णमदः), the closing lines of the khandas (इति
  प्रथमः खण्डः and so on), the editor's topic headings above the passages (the first is अविमुक्तोपासनोपदेशः), his
  footnotes of variant readings, and Upanishad Brahmayogin's commentary with its closing line (इति
  श्रीमदीशाद्यष्टोत्तरशतोपनिषच्छास्त्रविवरणे and so on); and, from the 1925 Nirnaya Sagar print, the verse between its
  heading and its chant (यन्नारायणतारार्थसत्यज्ञानसुखाकृति and so on), the chant before and after the text (ॐ पूर्णमद
  इति शान्तिः), the words हरिः ॐ before the text, हरिः ॐ तत्सत् at the end and its closing line (इति
  तारसारोपनिषत्समाप्ता).
- **What only one print has:** the 1925 Nirnaya Sagar print adds पादः in 1.6 and 2.7, as both prints have it in 3.13,
  and वेद in 1.5. After 3.8 it sets a short key in prose that says how the first mantra's beginning and end serve for
  all, and gives the middle words of the mantras once more.
- **The same name spelled two ways, kept as printed:** हनुमान् in 2.3 and हनूमान् in 3.4.
- **A word missing from one mantra, in both prints:** the frame of the eight mantras has श्रीपरमात्मा in 3.2, 3.3 and
  3.5 to 3.9, and परमात्मा alone in 3.4.
- **The commentary to 1.1 to 1.3** is brought over from the same author's work on the Jabala Upanishad, which has a
  passage like this one. That Upanishad is not in this library.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *The Vaishnava-Upanishads* with the commentary of Sri Upanishad-Brahma-Yogin, ed. A. Mahadeva Sastri, Adyar Library, Madras, 1923 (edition `adyar-vaishnava-upanishads-1923`), this text on printed pp. 78 and 80 to 85, read from the page images of archive.org `wg1248` (leaves n103 and n105 to n110) | Public domain (published 1923); the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | *Ishadyashtottarashatopanishadah* (the 108 Upanishads in one volume), ed. Vasudev Laxman Shastri Panshikar, third edition, Nirnaya Sagar Press, Bombay, 1925, archive.org `Ishadi108Upanishads1925INirnaySagarPress`, this text on printed pp. 507 and 508 (leaves n519 and n520; leaf = printed page plus 12), page images read twice independently on 2026-12-27 | Public domain by the library's pre-1930 rule; compared, its readings recorded and never adopted |

No e-text was used for the text, and none was opened by the readers. The places in the Rigveda that the notes name
were looked up in texts on Sanskrit Wikisource, for the reference only.

## Verification

| Status | Count |
|---|---|
| print-checked | 18 (both reads match letter for letter, and the witness does not differ in words) |
| witness-checked | 8 (the witness differs in words, with the base kept and the reading on the Check line) |
| single-source | 0 |
| doubtful | 0 |

A difference of spelling, sandhi, avagraha, word division, danda or question mark in the witness does not lower a
status; a different letter in a word does, a likely misprint in either print included (the stricter reading of the
rule, as in the Prashna), and so does a compound in one print against separate inflected words in the other. Both
readers of the witness transcribed it separately. Their two transcriptions agree on every letter of this text but for
ब and व, which that print does not keep apart in every place. The page or pages named for the witness are those of its
own passage that holds the words, so two neighboring passages here can name the same page turn.

**Passages where the witness differs in words, the base kept:** 1.1, 1.2, 1.5, 1.6, 2.7, 3.1, 3.8, 3.9. Each reading
is on that passage's Check line.

## Meanings

Each passage carries one line of our own plain English (`EN (ours)`), written fresh from the Sanskrit on 2026-12-27.
No translation was opened while writing, and the lines have not yet been compared with a public-domain translation;
that comparison is listed under Not yet done.

Terms fixed for this text: तारकं ब्रह्म is "the taraka Brahman"; देवयजन is "place of sacrifice to the gods"; ब्रह्मसदन
is "the seat of Brahman"; उपासितव्यम् is "should be meditated on"; स्वरूप is "own nature"; प्रकृति is "nature
(prakriti)"; वाच्य is "stated by"; कला is "part"; कलातीत, तत्पर is "what is beyond the part, what is beyond that";
अण्डविराज् is "the Viraj of the egg"; भगवती is "the blessed lady"; श्री, श्रीमत् before a name is "the revered";
हरिनायक is "the leader of the monkeys"; तत्त्व is "principle"; स्थाणु is "Sthanu". The library's shared choices hold
for आत्मन् "self", प्राण "breath", पुरुष "person". Words in parentheses are supplied.

**Words shared with other stored texts.** The first words of 2.6 are those of Mandukya 1, ओमित्येतदक्षरमिदं सर्वम् to
भूतं, with the same English; the rest of the sentence is different. The run of fruits in 3.10 is close to Paingala
4.29, Atharvashiras 68 and Maha 6.83, with the same English where the words are the same. The frame of the eight
mantras, 3.2 to 3.9, is like that of Atharvashiras 6. 3.11 is also Gopala Tapini 1.27, Skanda 14, Paingala 4.30 and
Brihajjabala 8.9, and 3.12 is Paingala 4.31 and opens Skanda 15 and Brihajjabala 8.10; both verses stand together in
Subala 6.7 and Muktika 2.2.77. The English is the same in all these places.

Notes on single lines:

- **1.1:** The commentary reads the first sentence as a question of Brihaspati and the second as Yajnavalkya's answer;
  the text has no question word and names no second speaker, and 1.3 makes Yajnavalkya the one who agrees, so the line
  gives both sentences to Brihaspati. "(so well known)" is the commentary's gloss on यदनु. The commentary takes this
  field inwardly: the "gods" are the senses, Kurukshetra is the body, and Avimukta is Brahman, whose nature is freed
  from ignorance, desire and works, and the place between the eyebrows where it is found. ब्रह्मसदन is glossed as the
  place where Brahman is reached. A footnote says the sentence beginning अविमुक्तम् was set here to follow the
  commentary; the manuscripts have it in 1.2, before अत्र हि. The commentary printed for 1.1 to 1.3 is brought over
  from the same author's work on the Jabala Upanishad.
- **1.2:** तारक is "that which carries across" (from the root तॄ, to cross); it is kept as a name, "the taraka".
  "Leave" (विमुञ्चेत्) plays on Avimukta, "the not left". The commentary takes the one not to be left as the inward
  self or the Lord, to be held to until knowledge of Brahman alone arises.
- **1.3:** The plain grammar of इति वै याज्ञवल्क्यः makes Yajnavalkya the speaker, agreeing, and the line follows it.
  The commentary, brought over from the Jabala Upanishad, gives the words to Brihaspati, who accepts what Yajnavalkya
  has said.
- **1.4:** तारक and तारयति "carries across" are the same root. किं तारयति could also be "what does it carry across?"
- **1.5:** The mantra means "Om, homage to Narayana"; its syllables are counted: om, na, mo, na, ra, ya, na, ya. The
  seventh is the hard ण. The commentary reads प्रकृति here as the higher nature of Bhagavad Gita 7.5, the living
  being. अण्डविराज् is "the Viraj of the egg", the world-egg as a body. भवति, literally "becomes", is "is" where a
  syllable is explained.
- **1.6:** "(quarter)" is from 3.13, where the word पादः stands. The commentary says the section is so called because
  it holds the essence of the head of the Rigveda.
- **2.1:** The mantra of 1.5 is the gross eight-syllabled one, says the commentary, and Om is the subtle one. बिन्दु
  "dot", नाद "resonance" and कला "part" are the finer stages of the sound of Om after its three letters. तत्पर is
  "what is beyond that", as the commentary to 3.9 explains it (तस्मात् परः).
- **2.2:** In these verses the eight parts of Om are the companions of Rama and Rama himself. हरिनायक is "the leader
  of the monkeys" (हरि, a monkey), that is Sugriva; the identification is ours, since the commentary names no one, and
  हरि is also a name of Vishnu, whose own name Upendra stands beside it. The commentary says Jambavan is Brahma as a
  portion of him, a portion and its whole being one, and so for the rest.
- **2.3:** चक्रराज् "the king of discuses" is Vishnu's discus Sudarshana in bodily form.
- **2.4:** The conch is Vishnu's. धरणीधर "the bearer of the earth" is the serpent Shesha, whom Lakshmana embodies.
  कलायाः is read as "from the part", like अकारात् in 2.2; "(came)" is supplied from there.
- **2.5:** भगवती is "the blessed lady". पुरुषोत्तम is kept as a name: the highest person. The commentary explains श्री
  in श्रीराम as the glory of aloneness.
- **2.6:** The opening is Mandukya 1, and carries its English. भव्यम् stands where the Mandukya has भवत्; with
  भविष्यत् beside it and "the three times" in the commentary it is "what is", as in Mudgala 2.3. The sentence य एवं
  वेद has no end in the Sanskrit; the words in parentheses are the commentary's. "Creation", it says, stands for all
  five acts of the Lord.
- **2.7:** As in 1.6; "(quarter)" is from 3.13.
- **3.2:** One frame serves all eight mantras, 3.2 to 3.9. श्री before परमात्मा is "the revered"; 3.4 does not have
  it. वाच्य is "stated by", what a word means. भूर्भुवः सुवः are the three utterances: earth, the space between,
  heaven. The commentary: the highest self, which remains alone, takes the form of Jambavan and the others.
- **3.3:** For हरिनायक see 2.2.
- **3.4:** The print has परमात्मा without श्री here, and spells हनूमान्.
- **3.9:** The commentary takes "I am" with all of परमात्मा ब्रह्मैवाहं रामोऽस्मि. "What is beyond that" is beyond the
  letters and all they state, it says. "Ever pure, awakened, free" is as in Akshi 2.45.
- **3.10:** The run of sentences follows Paingala 4.29. स्थाणु, "the unmoving one", is a name of Shiva. "Ten before
  and ten after" are generations of the family. The commentary separates two fruits: all but the last sentence is the
  fruit of reciting; the place of Narayana is the fruit of knowing the meaning.
- **3.11:** The same verse as Skanda 14 and Paingala 4.30, with the same English. It is Rigveda 1.22.20.
- **3.12:** The same verse as in Skanda 15 and Paingala 4.31, with the same English. It is Rigveda 1.22.21.
- **3.13:** The commentary: the third section is so called because it holds the essence of the head of the Samaveda.

Places marked as uncertain:

- 1.1: the two sentences are the same but for यदनु and अविमुक्तं वै; both are given to Brihaspati, since no question
  word and no second speaker stand in the text. The commentary reads them as question and answer.
- 1.3: who speaks. The grammar (Yajnavalkya, who agrees with 1.1 and 1.2) is followed against the commentary
  (Brihaspati), which was written for the Jabala wording.
- 1.5: प्रकृति is "nature" by the word and the living being by the commentary; the line keeps the word.
- 2.2: हरिनायक as the leader of the monkeys, Sugriva, is our reading from the other names; the commentary is silent.
- 2.6: भव्यम् and भविष्यत् both look to the future; taken as "what is" and "what will be".

## How to use a line

0. **Only where the audience shares the tradition** (Rajesh Namase, 2026-11-09). The Tarasara Upanishad teaches the
   mantra of Narayana and worships Rama and his companions as the parts of Om, and it rests on the Upanishads' own
   belief; in a mixed-faith thread, use the references in `../../../sayings/` instead.
1. Pick a line from Index A for a group, or from Index B for your own decisions; open [`tarasara.md`](tarasara.md),
   copy the Sanskrit exactly (a hyphen at a line end is the print's; leave it out), and give the reference and our
   meaning in the same message. Quote only the words the row gives. The meaning beside them is the part of our own
   line that goes with those words.
2. Format: `Tarasara 2.5: "तत्परः परमात्मा च श्रीरामः पुरुषोत्तमः" (and what is beyond that is the highest self, the revered Rama, Purushottama).`
3. Hard lines apply: a line supports the point and never labels a person. विप्र in 3.12 is "the inspired"; the word
   later means a Brahmin, so never bring 3.12 into a talk of caste.
4. **The text speaks of the moment of death (1.2) and says "I am Rama" (3.9).** Never hand the first to someone dying
   or bereaved, nor the second to someone in mania or psychosis or who believes they are God. In 3.9 the words stand
   inside a homage to Narayana as the highest self.

## Index A: for groups (each passage witness-checked or better; meanings are ours)

| Situation in a thread | Passage | Line to quote | Our meaning |
|---|---|---|---|
| Devotees of Shiva and devotees of Rama in one group, or a talk on Hanuman | **2.3** | मकाराक्षरसंभूतः शिवस्तु हनुमान् स्मृतः | And Shiva, arisen from the letter m, is remembered as Hanuman. Quote these words only. The letter m is the third letter of Om (2.1); 3.4 says the same, "Hanuman, whose own nature is Shiva" |
| Rama honored as the highest self, among his devotees | **2.5** | तत्परः परमात्मा च श्रीरामः पुरुषोत्तमः | And what is beyond that is the highest self, the revered Rama, Purushottama. Quote the second half. "That" is the seventh part of Om, which the first half names as Sita. Purushottama means the highest person |
| Sita honored as the highest self, among devotees of Sita and Rama | **3.8** | यो ह वै श्रीपरमात्मा नारायणः स भगवान् कलाऽतीता भगवती सीता चित्स्वरूपा | He who is the revered highest self Narayana is the blessed one, what is beyond the part, the blessed lady Sita, whose own nature is consciousness. Quote these words only. They stand in one of the eight mantras of homage. "The part" is the sixth part of Om (2.1), and Sita is the seventh |
| Closing a reading or a prayer among devotees of Vishnu | **3.11** | तद्विष्णोः परमं पदं सदा पश्यन्ति सूरयः | The wise always see that highest place of Vishnu. Quote these words; the verse ends "like an eye stretched out in the sky". The text itself sets it near its end, with one more verse after it. It is a verse of the Rigveda (1.22.20) |

## Index B: personal counsel (for one's own decisions; not for quoting at a person)

| Situation | Passage | Line | Our meaning |
|---|---|---|---|
| I pray with Om alone and wonder whether I need the longer mantra | **2.1** | एतदेव सूक्ष्माष्टाक्षरं भवति | This itself is the subtle eight-syllabled (mantra). Quote these words only. "This" is Om, which the passage says should be meditated on; the longer mantra is Om namo narayanaya (1.5) |

## Do not use in groups

These passages stay readable in the Reading Room. Each one below carries its "Do not use in groups" line in its block,
with its row in `docs/caution-labels.tsv`; the text's `reading` layer also keeps every passage out of guidance until a
passage is given a `Guide: yes` line. The whole text speaks from within one faith; rule 0 above covers that, so it is
not listed as a reason here.

| Passages | Why |
|---|---|
| 1.2 | Rudra gives the liberating teaching in one place, as the breaths depart: to someone dying or bereaved it ties release to a place and a moment that they may not have. Never guidance |
| 1.5 | "Becomes deathless", said of one who knows the mantra: to someone dying or to their family it can sound like a promise of not dying. Never guidance |
| 3.9 | "I am Rama", within a homage to Narayana: to someone in mania or psychosis, or who believes they are God, it can feed the delusion. Never guidance |
| 3.10 | Study said to purify the one who studies, and ten generations before and after: to someone burdened by guilt or mourning their dead it can sound as if a recitation wipes the deed out, or as if the dead depend on it. Never guidance |

The rest of the text (1.1, 1.3, 1.4, 1.6, 2.1 to 2.7, 3.1 to 3.8, 3.11 to 3.13) carries no caution. 1.1, 1.3, 1.4 and
3.1 are the frame of the talk, 1.6, 2.7 and 3.13 name its three parts, 2.2, 2.4 and 3.2 to 3.7 name the companions of
Rama, 2.6 says that all that has been, is and will be is Om, and 3.12 goes with 3.11; they are in no index.

**Leads tested.** No caution lead was dropped.

**MAP candidates.** No row is added to `MAP.md` yet. For a later change:

- Different names for the one worshiped, for a group that shares the tradition: Tarasara 2.3 (Index A); no row in the
  map fits yet.

**Guide lines.** None is added or proposed; choosing them is for Rajesh Namase.

## Corrections log

- **2026-12-27, ingest.** Two readers transcribed the 26 passages from the page images of the 1923 Adyar print, each
  without seeing the other's work. The script comparison found no difference in any passage.
- **2026-12-27, witness.** The 1925 Nirnaya Sagar print was read twice independently from its page images on
  2026-12-27 and compared by script: 8 passages differ in words (listed under Verification) and the rest only in
  spelling, sandhi, word division and dandas.
- **2026-12-27, meanings.** English lines written.
- **2026-12-29, registration.** The files were built and read through once, and the text registered as unreleased in
  the `reading` layer.
- **2026-12-29, fresh review.** Reviewers who had not worked on the text read every passage, the statuses and the
  commentary printed with the base text. English changed in 1.1, 2.4, 3.2 to 3.9 and 3.10. In 1.1 both sentences are
  given to Brihaspati, with whom Yajnavalkya agrees in 1.3; in 3.2 to 3.9 "the blessed one" is joined with Jambavan
  and the others, as in Atharvashiras 6. Caution leads were added for 1.5 and 3.9.
- **2026-12-29, stage 4.** Added: How to use a line, Index A (4 lines), Index B (1 line), the do-not-use list, MAP
  candidates (no MAP row), and a caution line in the block of 4 passages (1.2, 1.5, 3.9, 3.10), with the rows for
  `docs/caution-labels.tsv`. No caution lead was dropped. No Sanskrit, English line or status was changed.
- **2026-12-29, introduction.** The draft was read one sentence at a time against the passages and rewritten: the
  draft did not explain Avimukta, Kurukshetra or the taraka; it said that the eight parts are the eight names from
  Jambavan to Rama without saying that these are Rama and his companions; it left out what study is said to do (3.10).
- **2027-01-02, second reading of stage 4.** A reader who had not written it tested the introduction, the indexes, the
  MAP candidates and the caution lines against every passage. The introduction now says that the deathlessness of 1.5
  is not promised by us, gives the opening of 1.2 and says that the eight parts of Om are Rama and his companions.
  Index A 3.8 has a new heading and quotes a whole clause, and the note on 3.11 is corrected. No caution changed. No
  Sanskrit, English line or status was changed. The introduction is approved after this cross review (Rajesh Namase,
  2026-12-29: introductions are reviewed by a second reader and then approved).

## Not yet done

- **MAP rows:** none yet; the candidates are listed above, under Do not use in groups.
- **Meanings against a public-domain translation**, as was done for the Prashna.
- **Confirm the base print** (Rajesh Namase to decide): the choice of the 1923 Adyar print as the base for this text
  is ours.
