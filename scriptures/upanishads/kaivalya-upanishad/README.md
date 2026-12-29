# Kaivalya Upanishad: the whole text

The *Kaivalya Upanishad*: 24 numbered passages, verse with a prose opening and close, all stored in one file, [`kaivalya.md`](kaivalya.md).

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-23, on the instruction to add every Upanishad to the
reading section (Rajesh Namase, 2026-12-22, GitHub issue #114). The base is the 1925 Nirnaya Sagar print; that choice
was made for this text on 2026-12-23 (see Edition and conventions) and confirmed by Rajesh Namase, 2026-12-27. Stage 3
(meanings) done 2026-12-23: every passage has our one-line English (see Meanings below). Stage 5 (a fresh-context
review of the text, the statuses and every English line) done 2026-12-23, its fixes applied the same day (see the
Corrections log). Stage 4 (indexes and caution lines) done 2026-12-27. The introduction below is approved (Rajesh
Namase, 2026-12-27). The text is registered in `docs/texts.json` and released to the
public site on 2026-12-27 (Rajesh Namase, 2026-12-27).

**Name.** The base print heads the text कैवल्योपनिषत् ॥ १३ ॥ (the thirteenth Upanishad in its book) and closes it
इत्यथर्ववेदीया कैवल्योपनिषत्समाप्ता ॥ १३ ॥, so the registry's Devanagari title is कैवल्योपनिषत्. The Adyar print heads
it the same.

**Layer.** Registered in the `reading` layer, so no passage is offered as guidance until a passage is chosen for the
Guide with a `Guide: yes` line.

## Introduction (approved by Rajesh Namase, 2026-12-27)

> Ashvalayana asks Parameshthin, the Grandfather, for the knowledge of Brahman (1). The answer names the way: faith,
> devotion and meditation (2), and giving up in place of action, offspring or wealth (3, 4). The sage sits in a lonely
> place and meditates in the heart on the highest Lord, the companion of Uma, three-eyed and blue-throated (5 to 7).
> That Lord is Brahma, Shiva, Indra, Vishnu, breath, time, fire and the moon (8), and knowing him is the only path to
> release (9). One sees the self in all beings and all beings in the self (10), with Om as the upper fire stick (11).
> The text then follows the living being through waking, dream and deep sleep (12 to 14), and says that the supreme
> Brahman is "you indeed" (16). From there the voice is "I": the witness, without a second, without birth or
> destruction (17 to 23). It closes by praising the study of the Shatarudriya, and with the place of aloneness (24).

## Numbering

By passage number (`Kaivalya 16`): the 24 numbers of the base print. The Adyar print counts 26, because it divides the
same text differently in places (its 24 to 26 are the end of the base's 23 and its 24), so a Check line gives the
Adyar page and not the Adyar number. The base print sets two section labels, प्रथमः खण्डः after 19 and द्वितीयः खण्डः
after 24; they are not stored. Passages 5 to 7 are one sentence, and 23 runs on into 24.

## Edition and conventions

- **Base:** the text as printed in the 1925 Nirnaya Sagar print (below), a plain text with no commentary, printed pp.
  128 and 129. It is chosen as the base because it prints the text plainly and numbers every passage, and its scan is
  the clearer of the two.
- **The scan.** Read from archive.org `Ishadi108Upanishads1925INirnaySagarPress`, leaves n140 and n141 (leaf = printed
  page plus 12). Both readers opened the title page first.
- **Two reads.** Every passage was read from the page images twice, independently (2026-12-23), by two readers working
  separately, neither opening the other's transcription, the repository or an e-text. Compared by script, the two
  reads match on every letter and mark of all 24 passages.
- **No mark is supplied and no letter corrected from the witness.** The stored text is the base print's throughout.
- **Spelling, sandhi and word division follow the print.** Differences of that kind in the witness are not listed; a
  Check line names every reading that differs in words.
- **Line breaks:** the print runs the text on from margin to margin, verse and prose alike. It is stored one
  half-verse to a line, cut at the print's own dandas; the print's line breaks and line-end hyphens are not kept.
- **Marks:** each passage ends ॥ N ॥ in Devanagari digits, as the library writes them; the print's dandas inside a
  passage are kept.
- **Not stored:** the editor's opening verse (कैवल्योपनिषद्वेद्यं ...), the peace chant, which the print gives by its
  first words only (ॐ सह नाववत्विति शान्तिः) before and after the text, the two section labels and the colophon.
- **Handwriting in the scan:** a reader has overwritten the first letter after ॐ in passage 1 and retouched the े of
  हृत्पुण्डरीके in 6; both readers read अ (अथाश्वलायनो) and के under the ink, and both left out handwritten additions
  in the margin beside 14 and 24.
- **Unusual forms kept as printed:** स्त्रियन्नपानादि (12), यस्मिँल्लयं with its candrabindu (14), भवत्वित्याश्रमी
  (24).

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *Ishadyashtottarashatopanishadah* (the 108 Upanishads in one volume), ed. Vasudev Laxman Shastri Panshikar, third edition, Nirnaya Sagar Press, Bombay, 1925 (edition `nirnaya-sagar-108-upanishads-1925`), this text on printed pp. 128 and 129, read from the page images of archive.org `Ishadi108Upanishads1925INirnaySagarPress` (leaves n140 and n141) | Public domain (published 1925); the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | *The Saiva Upanishads* with the commentary of Upanishad Brahmayogin, ed. A. Mahadeva Sastri, Adyar Library, Madras, 1925, archive.org `wg1244`, this text on printed pp. 46, 47, 49, 50, 51, 52, 53, 54, 55, 56 and 57 (leaves n64, n65, n67, n68, n69, n70, n71, n72, n73, n74 and n75; leaf = printed page plus 18), page images read once on 2026-12-23 | Public domain by the library's pre-1930 rule; compared, its readings recorded and never adopted |

No e-text was used for the text, and none was opened by the readers.

## Verification

| Status | Count |
|---|---|
| print-checked | 10 (both reads match letter for letter, and the witness does not differ in words) |
| witness-checked | 14 (the two reads match, and the witness differs in words, with the base kept; the reading is on the Check line) |
| single-source | 0 |
| doubtful | 0 |

A difference of spelling, sandhi, avagraha, word division or danda in the witness does not lower a status; a likely
misprint in either print is counted as a difference in words, the stricter reading of the rule, as in the Prashna. The
two prints give this text in recensions that differ, so most differences are readings of another recension and not
slips.

**Passages where the witness differs in words, the base kept:** 1, 2, 4, 5, 6, 7, 13, 14, 15, 16, 18, 20, 23, 24. Each
reading is on that passage's Check line.

## Meanings

Each passage carries one line of our own plain English (`EN (ours)`), written fresh from the Sanskrit on 2026-12-23.
No translation was opened while writing, and the lines have not yet been compared with a public-domain translation;
that comparison is listed under Not yet done.

Conventions, shared with the library's other Upanishads: आत्मन् is "self" and the self is "it"; ब्रह्म is "Brahman";
प्राण is "breath"; पुरुष is "person"; अमृत is "deathless". Terms fixed for this text: जीव is "living being"; चित् is
"consciousness"; आनन्द is "bliss"; बोध is "awareness"; सुख, दुःख is "happiness, pain"; विज्ञान is "understanding";
वेदान्त is "the Vedanta"; परम; पर is "highest; supreme"; मुक्ति, विमुक्ति, मुच् is "release"; कैवल्य is "aloneness";
माया is "maya"; कर्मन् is "action"; पाप; पुण्य is "evil; merit"; भोग्य, भोक्तृ, भोग is "the enjoyed, the enjoyer, the
enjoyment"; साक्षिन् is "witness"; विश्व is "the universe"; सर्व and सकल are "all" or "everything"; लय, विली is
"dissolution, dissolve"; रूप is "form"; धामन् is "abode"; पद is "place"; प्रपञ्च is "display"; योग; भक्ति is "yoga;
devotion"; यति; मुनि; विद्वान्; पण्डित is "ascetic; sage; one who knows; wise person"; संसार is "samsara". Words in
parentheses are supplied.

Notes on single lines:

- **1:** परमेष्ठिन् (the one who stands in the highest place) is kept as a name; passage 2 calls the same teacher
  पितामह, the Grandfather. यथा is "so that"; the witness has यया, "by which". In परात्परम् the word पर is "higher" and
  "high"; elsewhere it is "supreme" (16), "beyond" (3) and "final" (4).
- **2:** योग is kept as "yoga". "(it)" is the knowledge of Brahman asked for in passage 1; the Sanskrit names no
  object for अवैहि. अवैहि has one more prefix than the witness's अवेहि; the sense is the same. The commentary in the
  Adyar print takes the compound as four means side by side: faith, devotion, meditation and yoga.
- **3:** त्याग is "giving up", kept apart from संन्यास "renunciation" in passage 4. नाक is "heaven", the vault of the
  sky. The text does not say which cave गुहा is; passage 6 speaks of the lotus of the heart.
- **4:** सत्त्व is "being", the inner nature. ब्रह्मलोकेषु is plural, so "the worlds of Brahman". परान्तकाल, "the time
  of the final end", is not explained in the text: it can be the end of a life or the end of an age.
- **5:** Passages 5 to 7 are one Sanskrit sentence. Its subject, मुनिः "the sage", stands only in passage 7 and is
  supplied here; निरुध्य and प्रणम्य ("having held back", "having bowed") are given as plain verbs so that the line
  can stand alone. अन्त्याश्रम is the last of the stages of life, that of the renouncer; "(the renouncer's)" is
  supplied, so that the line is not heard as speaking of old age.
- **6:** "(the sage)" is supplied from passage 7, and विचिन्त्य ("having thought of") is given as a plain verb. शिवम्
  is "Shiva", though the neuter form can also be the plain word "kindly, auspicious". ब्रह्मयोनिम् can be the source
  of Brahma or the source that is Brahman. The commentary in the Adyar print takes the second sense in both places,
  "auspicious" and "Brahman, the source"; the line keeps "Shiva" because 7 describes him.
- **7:** उमासहाय is the one who has Uma as companion. चित् is "consciousness" and आनन्द "bliss". This passage closes
  the sentence begun in passage 5.
- **8:** स is "he": it points to the Lord described in passage 7. कालोऽग्निः sets time and fire side by side without a
  joining word; "(and)" is supplied. अक्षर is "the imperishable". The commentary in the Adyar print takes "he" as the
  sage who has become Brahman; the English can carry either.
- **10:** हेतु, "cause", is "means" here.
- **11:** अरणि is one of the two sticks churned together to make fire; "(lower)" is supplied because the second is
  called उत्तरारणि, the upper one. प्रणव is "the syllable Om".
- **12:** माया is kept as "maya". The print has स्त्रियन्नपानादि where स्त्र्यन्नपानादि would be the regular joining;
  the sense is the same. स एव is the phrase of passages 8 and 9 ("he himself"); here it is the one deluded by maya, so
  "that very one" and "it".
- **13:** जीव is "living being". भोक्ता is "enjoyer" as in passage 18, though of pain it means the one who undergoes
  it.
- **14:** स्वपति प्रबुद्धः sets "sleeps" and "awake" side by side with no joining word; "(and dreams, or is)" is
  supplied from the commentary in the Adyar print: from deep sleep the living being goes to dream, or, awake, to
  waking. योग is "tie" here, the joining to past actions. The text does not say what the three cities (पुरत्रय) are;
  passages 12, 13 and 17 suggest waking, dream and deep sleep. That commentary takes them as the three bodies, bounded
  by those three states, and takes "from that" (ततः) as from the highest self.
- **15:** ख is "space". ज्योतिः is "light", standing here in the place of fire among the five elements. विश्व is "the
  universe".
- **16:** पर is "supreme" and परम "highest" in these lines.
- **17:** प्रपञ्च is "display", the world spread out. प्रकाशते is properly "shines"; with प्रपञ्चम् as its object it
  is taken as "lights up". बन्ध is in the plural here: "bonds". The commentary in the Adyar print explains यत्प्रकाशते
  the same way, as तत्प्रकाशकम्, "what lights it up".
- **18:** The three abodes (धामन्) are not named here; passage 17 has just named waking, dream and deep sleep. सदाशिव
  is "always Shiva"; it is also a name of Shiva, Sadashiva.
- **19:** अद्वय here and अद्वितीय in passage 23 are both "without a second".
- **20:** शिवरूपम् can also be "of kindly form". The commentary in the Adyar print takes it so, as "auspicious".
- **21:** अचक्षुः is "without eyes", since the line is about parts of the body (hands, feet, ears). "That same one"
  carries स. विविक्त is "set apart" here and "lonely", of a place, in passage 5.
- **22:** पुण्य is "merit" and पाप "evil". The last "(no)" is carried over from न जन्म. देहेन्द्रियबुद्धिः can also be
  "the notion of body and senses".
- **23:** The sentence runs on into passage 24, so the line ends with a comma. विदित्वा ("having known") is given as a
  plain verb. अम्बर is "space", as the fifth of the elements.
- **24:** The first sentence completes passage 23. The Shatarudriya is the Vedic hymn to Rudra. अविमुक्त, "never
  forsaken", is kept as a name; the text does not say here whether it is Shiva or his holy place. The commentary in
  the Adyar print allows two senses, the holy place at Kashi or the linga of light between the brows. The print's
  भवत्वित्याश्रमी is followed: "(with the thought)" and "(this one)" are supplied, since भवतु, "let ... be", has no
  named subject. "(faults in)" is supplied before "what should and should not be done", and "(it)" is the
  Shatarudriya. संसार, the round of birth and death, is kept as "samsara". पद is "place". कैवल्य, "aloneness", is the
  state of the self standing by itself, released; it does not mean loneliness. इति, which closes the text, is carried
  by the full stop.

Places the translator marked as uncertain, looked at again in the stage 5 review:

- 4: परान्तकाले, "the time of the final end", may be the end of a life or of an age; left open. परामृताः is taken as
  "supremely deathless".
- 6: ब्रह्मयोनिम् may be the source of Brahma or the source that is Brahman; "the source of Brahma" chosen. शिवम् may
  be the plain adjective; "Shiva" chosen, since 7 describes him.
- 14: स्वपति प्रबुद्धः puts "sleeps" beside "awake" with no joining word; read with the commentary in the Adyar print
  as two outcomes after deep sleep, "sleeps (and dreams, or is) awake". It could also be "wakened, sleeps". The last
  sentence (आधारम् ... यस्मिन्) has no main verb; "(It is)" is supplied, though the words could also be accusatives
  left without a verb.
- 17: प्रकाशते is "shines", but प्रपञ्चम् stands as if it were its object; taken as "lights up". It could also be read
  as "the display that shines".
- 22: देहेन्द्रियबुद्धिः is read as body, senses and intellect; "the notion of body and senses" is also possible.
- 24: भवत्वित्याश्रमी as printed has no named subject for भवतु ("let ... be"); read as the thought of the one who
  recites. अविमुक्त is kept as a name. कृत्याकृत्यात् is "what should and should not be done", that is, faults in
  duty; "what was done and not done" is also possible.

## How to use a line

0. **Only where the audience shares the tradition** (Rajesh Namase, 2026-11-09). The Kaivalya is a teaching on
   Brahman, the self and release, which describes the Lord as Shiva, and it rests on the Upanishads' own belief; in a
   mixed-faith thread, use the references in `../../../sayings/` instead.
1. Pick a line from Index A for a group, or from Index B for your own decisions; open [`kaivalya.md`](kaivalya.md),
   copy the Sanskrit exactly, and give the reference and our meaning in the same message. Quote only the line the row
   gives, unless the row says otherwise.
2. Format: `Kaivalya 2: "श्रद्धाभक्तिध्यानयोगादवैहि" (know it through the yoga of faith, devotion and meditation).`
3. Hard lines apply: a line supports the point and never labels a person. Two passages say there is no other way (9,
   and the second half of 10); never point either at someone who follows another path.
4. **From 17 to 23 the voice is "I", and it means the one self.** Never hand 16 ("that is you indeed") or any of 17 to
   23 to someone in mania or psychosis or who believes they are God, and never use them to deny a loss or excuse a
   wrong. Never hand any passage on death, rebirth, dream or release to someone who is grieving, ill or in crisis as
   if their pain did not matter. The passages that read worst that way are in the do-not-use list below.

## Index A: for groups (each passage witness-checked or better; meanings are ours)

| Situation in a thread | Passage | Line to quote | Our meaning |
|---|---|---|---|
| A talk on the way to the knowledge of Brahman: faith, devotion and meditation taken together | **2** | श्रद्धाभक्तिध्यानयोगादवैहि | And the Grandfather said to him: Know (it) through the yoga of faith, devotion and meditation. Quote these words only; the Grandfather says them to Ashvalayana, who has asked for the knowledge of Brahman |
| One Lord under many names (a group that shares the tradition, where members pray to different gods) | **8** | स ब्रह्मा स शिवः सेन्द्रः सोऽक्षरः परमः स्वराट् । स एव विष्णुः स प्राणः स कालोऽग्निः स चन्द्रमाः | He is Brahma, he is Shiva, he is Indra, he is the imperishable, the highest, the self-ruler. He himself is Vishnu, he is breath, he is time (and) fire, he is the moon. The whole passage. "He" is the Lord of passage 7, the companion of Uma, so never quote it to rank Shiva over Vishnu; Skanda 8 calls each of the two the heart of the other |
| Seeing oneself in others, and others in oneself | **10** | सर्वभूतस्थमात्मानं सर्वभूतानि चात्मनि | Seeing clearly the self that stands in all beings, and all beings in the self, one goes to the highest Brahman, by no other means. Quote the first half only; the second half says "by no other means", which can sound like a verdict on another path |

## Index B: personal counsel (for one's own decisions; not for quoting at a person)

| Situation | Passage | Line | Our meaning |
|---|---|---|---|
| Making a place and a posture for meditation | **5** | विविक्तदेशे च सुखासनस्थः शुचिः समग्रीवशिरःशरीरः | And in a lonely place, seated at ease, clean, with neck, head and body in line, in the last stage of life (the renouncer's), (the sage) holds back all the senses and bows with devotion to the sage's own teacher. Quote the first half only; the second half speaks of the renouncer's stage of life and of holding back all the senses. It is a description of a sage's seat, not health advice |
| Keeping up a practice that seems to give nothing yet | **11** | ज्ञाननिर्मथनाभ्यासात्पापं दहति पण्डितः | Making the self the (lower) fire stick and the syllable Om the upper fire stick, the wise person burns up evil by practice of the churning of knowledge. Quote the second half; the first half names the two fire sticks, which are churned together to make fire. अभ्यास is practice, done again and again; the text does not say how long it takes. It speaks of knowledge of the self, and never means that a practice clears a wrong done to someone |
| Caught up in what I enjoy, and asking what in me only watches | **18** | तेभ्यो विलक्षणः साक्षी | Whatever in the three abodes is the enjoyed, the enjoyer and the enjoyment, I am different from these: the witness, consciousness alone, always Shiva. Quote these words only: "different from these, the witness". "I" (अहम्) stands in the words that follow, "consciousness alone, always Shiva", which are said of the one self |

## Do not use in groups

These passages stay readable in the Reading Room. Each one below carries its "Do not use in groups" line in its block,
with its row in `docs/caution-labels.tsv`; the text's `reading` layer also keeps every passage out of guidance until a
passage is given a `Guide: yes` line. The whole text speaks from within one faith; rule 0 above covers that, so it is
not listed as a reason here.

| Passages | Why |
|---|---|
| 3 | Not by action, offspring or wealth, but by giving up: said to someone who is childless, has lost a child or is short of money, it makes light of what they lack or have lost. Never a reason to leave a family. Never guidance |
| 4 | Release "at the time of the final end", promised to ascetics: said to someone dying or bereaved it reads as a promise about what follows death, and one that leaves out everyone who is no ascetic. Never guidance |
| 5 | "The last stage of life" and "a lonely place" describe a renouncer's seat for meditation; aimed at someone old, ill or cut off from others they can sound like words about their own state. In Index B for its first half, as private counsel only |
| 9 | "One passes beyond death; there is no other path to release": to someone dying or bereaved a promise of escape from death, and to someone on another path a word that puts their faith down. Never guidance |
| 12 | Women listed beside food and drink as things to be enjoyed: speaks of women in the terms of its age. Never guidance |
| 13 | Pain in a world the dreamer has made up, and happiness when all dissolves in deep sleep: said to someone in pain or grief it can sound as if they made up their suffering, and to someone who longs not to wake it can sound like an invitation. Never guidance |
| 14 | A person's state tied to "the actions of another birth": said to someone ill, disabled or bereaved it can be heard as blame. Never guidance |
| 16 | "That is you indeed", said of the one self in all: to someone in mania or psychosis, or who believes they are God, it can sound like proof. Never guidance |
| 17, 19, 20 | "I am that Brahman", "in me alone everything was born", "I am the person, the Lord", said of the one self: to someone in mania or psychosis, or who believes they are God, they can feed the delusion. Never guidance |
| 18 | "I am different from these ... always Shiva": the same risk as 17, 19 and 20. In Index B for three words, as private counsel only |
| 21 | No hands or feet, seeing without eyes, hearing without ears, said of the one self: to someone who is blind or deaf or has lost a limb it can make light of the loss, and it carries the same risk as 17, 19 and 20. Never guidance |
| 22 | "No merit or evil", "no destruction, no birth", "I alone am to be known", said of the one self: never an excuse for a wrong done to someone, never to a person facing death or grief, and the same risk as 17, 19 and 20. Never guidance |
| 24 | Study of the Shatarudriya said to purify one of drinking, of killing a Brahmin and of stealing gold: to someone who struggles with drink, or who did or suffered such a wrong, it can sound as if a recitation wipes the act away. Singling out the killing of a Brahmin ranks lives by caste, and "the place of aloneness", which means release, wounds someone lonely. Never guidance |

The rest of the text (1, 2, 6, 7, 8, 10, 11, 15, 23) carries no caution. 1 is the student's request, 6 and 7 the
meditation on the Lord, 15 the birth of the elements, and 23 runs on into 24, so these five are in no index.

**Guide lines.** Two passages carry a `Guide: yes` line: 2 and 10 (chosen by Rajesh Namase, 2026-12-29), each linked
from `MAP.md` under the situations it answers.

## Corrections log

- **2026-12-23, ingest.** Two readers transcribed the 24 passages from the page images of the 1925 Nirnaya Sagar
  print, each without seeing the other's work. The script comparison found no difference in any passage.
- **2026-12-23, witness.** The 1925 Adyar print was read once from its page images and compared by script: 14 passages
  differ in words (listed under Verification) and the rest only in spelling, sandhi, word division and dandas.
- **2026-12-23, meanings and registration.** English lines written; the text registered as unreleased in the `reading`
  layer.
- **2026-12-23, stage 5.** A fresh-context reviewer read the README, the statuses and every English line against the
  stored Sanskrit. English lines changed: 1, 5, 7, 14, 15, 24. Status changed: 12, from witness-checked to
  print-checked, since स्त्र्यन्न- for स्त्रियन्न- is the same two words joined differently; the counts went from 9
  and 15 to 10 and 14. Check lines corrected: 8 (the passage stands on printed pp. 128 and 129), 12, 14 (a difference
  of sandhi only taken out) and 23 (the place of मम now shown). Looked at again on the page images: the base for 8,
  and the witness for 11, which prints पापं as the base does, and for 23. Notes added or corrected: 1, 2, 5, 12, 14,
  17, 21, 24, and in the terms कैवल्य, सर्व and सकल. Caution leads added: 5, 16 to 22, 24. No Sanskrit was changed.
- **2026-12-27, stage 4.** Added: How to use a line, Index A (3 passages), Index B (3), the do-not-use list, and a
  caution line in the block of 15 passages (3, 4, 5, 9, 12, 13, 14, 16, 17, 18, 19, 20, 21, 22, 24), with their rows
  in `docs/caution-labels.tsv`. No caution lead was dropped. No Sanskrit, English line or status was changed.
- **2026-12-27, outside reading.** An outside reader wrote out a meaning of every passage from the Sanskrit and
  compared it with ours. A fresh reader checked each point against the Sanskrit and the commentary printed with the
  witness. English changed in 11 ("steady" had nothing behind it) and 14 (the living being dreams or is awake). Notes
  changed at 2, 6, 8, 14, 17, 20 and 24. No Sanskrit letter and no status changed.
- **2026-12-27, fresh review of stage 4.** A reviewer who had no part in the work construed every passage again and
  read the indexes, the caution lines and the approved introduction against it. No English line changed. Reworded:
  rules 0 and 4 under How to use a line, and the index rows for 2, 8, 11 and 18.
- **2026-12-27, released.** Rajesh Namase, 2026-12-27: "Whatever is ready, push and deploy".

## Not yet done

Stage 5, the fresh-context review, was done on 2026-12-23 (see the Corrections log). Still open:

- **Meanings against a public-domain translation**, as was done for the Prashna.
- **Cover:** painted (2026-12-29): the sage in a lonely place, and the companion of Uma (5 to 7).
