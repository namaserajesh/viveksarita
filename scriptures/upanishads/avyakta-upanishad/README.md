# Avyakta Upanishad: the whole text

The *Avyakta Upanishad*: 21 numbered passages in seven khandas, in prose, in one file, [`avyakta.md`](avyakta.md):

| Khanda | Passages | Print-checked | Witness-checked |
|---|---|---|---|
| 1 | 3 | 0 | 3 |
| 2 | 3 | 2 | 1 |
| 3 | 3 | 0 | 3 |
| 4 | 2 | 1 | 1 |
| 5 | 5 | 4 | 1 |
| 6 | 3 | 1 | 2 |
| 7 | 2 | 1 | 1 |

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-29 from page images read on 2026-12-27, on the
instruction to add every Upanishad to the reading section (Rajesh Namase, 2026-12-22, GitHub issue #114). The base is
the 1923 Adyar print; that choice is ours, made for this text (see Edition and conventions), and is not yet confirmed.
Stage 3 (meanings) done 2026-12-27: every passage has our one-line English (see Meanings below). Stage 4 (indexes, MAP
rows, caution lines) is not done. Stage 5 (a fresh-context review) done 2026-12-29. The introduction below is a draft.
The text is registered in `docs/texts.json` with `released: false`.

**Name.** Both prints head the text अव्यक्तोपनिषत्, "the Upanishad of the unmanifest", and that is the registry's
Devanagari title, which the English title follows. The 1925 Nirnaya Sagar print adds ॥ ७१ ॥, its number in that book,
and closes the text इत्यव्यक्तोपनिषत्समाप्ता. The base print has no closing line that names the text; its commentary
counts it as the 68th of the 108 and calls it अव्यक्तनृसिंहोपनिषद्, with the name of Nrisimha, the man-lion, in it.

**Layer.** Registered in the `reading` layer, so no passage is offered as guidance until a passage is chosen for the
Guide with a `Guide: yes` line.

## Introduction (DRAFT, not yet approved)

> Before creation there was only light (1.1). Prajapati, born from a golden egg, asks what his task is, and a voice
> points him to the unmanifest (1.2 to 1.3). He sees the Anushtubh verse, sings it, sees Nrisimha and praises him (2.1
> to 2.3). Nrisimha teaches the sacrifice of meditation, one's own self as the offering (3.1 to 4.2). From the verse
> Prajapati makes worlds, gods, classes, day and night, Vedas and meters (5.1 to 5.5), then female and male (6.1).
> Indra gains overlordship by it (6.2). The text closes with taking a stand on the self, the fruits of study and who
> may be taught (6.3 to 7.2).

## Numbering

By khanda and passage (`Avyakta 2.3`). The base print (Adyar, 1923) starts its numbers again in each of the seven
khandas, which have 3, 3, 3, 2, 5, 3 and 2 passages, 21 in all, with no number missing. The 1925 Nirnaya Sagar print
numbers only the khandas, 1 to 6, and leaves the seventh without a number.

## Edition and conventions

- **Base:** the text as printed in the 1923 Adyar print (below), the Upanishad's text set in larger type above the
  commentary, printed pp. 1 to 15. It is chosen as the base because it numbers the passages inside the khandas, 21 in
  all, while the 1925 Nirnaya Sagar print numbers only the khandas, and because it has the commentary, whose glosses
  settle doubtful words. In 6.2 its पृथिवीमिमां कथं जयेयम् construes, and पृथिवीमपि कथमपां जयेयम् of the other print
  does not. In four other places the words of both prints are doubtful, and the editor of the base print suggests a
  correction in square brackets (2.1, 5.2, 6.1, 7.2).
- **The scan.** Read from archive.org `wg1248`, leaves n26 to n40 (leaf = printed page plus 25). Both readers opened
  the title page first.
- **Two reads.** Every passage was read from the page images twice, independently (2026-12-27), by two readers working
  separately, neither opening the other's transcription, the repository or an e-text. Compared by script, the two
  reads match on every letter of 20 of the 21 passages. The other: 1.2, the two reads differing in one conjunct,
  settled on the enlarged page image as तदन्यऽत्तद्द्वेधा.
- **Slips of type corrected,** each named, with its ground, on its Check line: 1.2 तदन्यत्तद्द्वेधा, printed
  तदन्यऽत्तद्द्वेधा. A letter is corrected only where the print's letters cannot be read as they stand. Everything
  else is the base print's, odd forms included.
- **Spelling, sandhi and word division follow the print.** Differences of that kind in the witness are not listed; a
  Check line names every reading that differs in words.
- **Line breaks** follow the print. A hyphen at a line end is the print's.
- **Marks:** each passage ends ॥ N ॥ in Devanagari digits, as the library writes them; the print's dandas inside a
  passage are kept.
- **Not stored:** the peace chant, given by its first words only (आप्यायन्तु), the closing lines of the khandas, the
  editor's topic headings above the passages (the first is सृष्टेः पुरा निर्विशेषब्रह्मस्थितिः), his footnotes of
  variant readings, and Upanishad Brahmayogin's commentary with its closing line (इति
  श्रीमदीशाद्यष्टोत्तरशतोपनिषच्छास्त्रविवरणे and so on); and, from the 1925 Nirnaya Sagar print, the verse between its
  heading and its chant (स्वाज्ञानासुरराड्ग्रासस्वज्ञाननरकेसरी and so on), the chant before and after the text (ॐ
  आप्यायन्त्विति शान्तिः), the words हरिः ॐ before the text, हरिः ॐ तत्सत् at the end and its closing line
  (इत्यव्यक्तोपनिषत्समाप्ता).
- **Suggestions of the editor, not stored:** four words stand in the print with a correction in square brackets, and
  the stored text has the word without it: विश्वेदेवाः in 2.1 (वेदाः, with a question mark), पादैः in 5.2 (पदैः,
  "words"), आदिष्टः in 6.1 (आविष्टः, "entered") and नानूचानाय in 7.2 (नाननूचानाय). The English follows the bracket in
  the last three, and the notes say so.
- **A place where the prints say opposite things:** in 1.2 the base print has तदन्यत्, "what was other than that",
  which the commentary quotes, and the 1925 print तदनन्यत्, "not other than that", which three manuscripts in the
  footnote have too.
- **Forms kept as printed, though another is probably meant:** भीषो in 2.3 (भीषा in the 1925 print) and अजानत् in 4.1
  (अजानात् there). The English is the same either way.
- **What only one print has:** the 1925 print adds ज्ञानरूपम् in 1.1 and प्रजापतेः in 6.1.
- **The verse the text turns on:** the Anushtubh verse of Nrisimha is never quoted in full. Its words are taken up one
  by one in 2.3, and the note to 2.1 gives it whole.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *The Vaishnava-Upanishads* with the commentary of Sri Upanishad-Brahma-Yogin, ed. A. Mahadeva Sastri, Adyar Library, Madras, 1923 (edition `adyar-vaishnava-upanishads-1923`), this text on printed pp. 1 to 15, read from the page images of archive.org `wg1248` (leaves n26 to n40) | Public domain (published 1923); the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | *Ishadyashtottarashatopanishadah* (the 108 Upanishads in one volume), ed. Vasudev Laxman Shastri Panshikar, third edition, Nirnaya Sagar Press, Bombay, 1925, archive.org `Ishadi108Upanishads1925INirnaySagarPress`, this text on printed pp. 423 to 426 (leaves n435 to n438; leaf = printed page plus 12), page images read twice independently on 2026-12-27 | Public domain by the library's pre-1930 rule; compared, its readings recorded and never adopted but for the slips of type named above |

No e-text was used for the text, and none was opened by the readers. The places in the Taittiriya Samhita that the
notes name were looked up in texts on Sanskrit Wikisource, for the reference only.

## Verification

| Status | Count |
|---|---|
| print-checked | 9 (both reads match letter for letter, and the witness does not differ in words) |
| witness-checked | 12 (the witness differs in words, with the base kept and the reading on the Check line) |
| single-source | 0 |
| doubtful | 0 |

A difference of spelling, sandhi, avagraha, word division, danda or question mark in the witness does not lower a
status; a different letter in a word does, a likely misprint in either print included (the stricter reading of the
rule, as in the Prashna), and so does a compound in one print against separate inflected words in the other. Both
readers of the witness transcribed it separately. Their two transcriptions agree on every letter of this text but for
ब and व, which that print does not keep apart in every place. The page or pages named for the witness are those of its
own passage that holds the words, so two neighboring passages here can name the same page turn.

**Passages where the witness differs in words, the base kept:** 1.1, 1.2, 1.3, 2.3, 3.1, 3.2, 3.3, 4.1, 5.4, 6.1, 6.2,
7.1. Each reading is on that passage's Check line.

## Meanings

Each passage carries one line of our own plain English (`EN (ours)`), written fresh from the Sanskrit on 2026-12-27.
No translation was opened while writing, and the lines have not yet been compared with a public-domain translation;
that comparison is listed under Not yet done.

Terms fixed for this text: व्यक्त, यद्व्यज्यते is "the manifest, that it is made manifest"; कृत्य is "task"; ऋच् is
"Rig verse; verse"; पुंस् is "the male"; तपस् is "discipline"; ब्रह्मचर्य is "the student's life of chastity"; वसीयस्
is "more excellent"; प्रतिष्ठित is "established"; ध्यानयज्ञ, मनोयज्ञ is "the sacrifice of meditation, the sacrifice of
the mind"; अधिपति, आधिपत्य is "overlord, overlordship"; स्वराज् is "self-ruler"; आनुजावर is "last born"; अधिक is "the
greater among"; भ्रातृव्य is "rival"; कल्प is "world-age"; यथा यजुरेवैतत् is "this is just as the Yajus formula
(says)"; प्रेत is "ghost"; भद्रासन is "throne". The library's shared choices hold for आत्मन् "self", पुरुष "person".
Words in parentheses are supplied.

**Words shared with other stored texts.** The sentence on fear in 2.3 is close to the opening of Taittiriya 2.8, where
wind, sun, fire, Indra and death run from fear of Brahman, and to Bhasmajabala 2.10, which quotes it; the words are
partly different. नानूचानाय in 7.2 is printed the same way in Mudgala 4.11, with the same English.

Notes on single lines:

- **1.1:** किल is "it is told". "(world)" is the commentary's जगत्. The commentary takes the one described from
  केवलज्योतीरूपम् on as Brahman alone. अरूपं रूपवत् stands as an open contradiction in the Sanskrit; "(and yet)" is
  ours. The opening is close to Aitareya 1.1.1 in thought, but shares no phrase with it.
- **1.2:** The print has तदन्यऽत्, with a stray sign, corrected here to तदन्यत्, which the commentary quotes ("other
  than Brahman", it says, as those see it who do not know their own self). The other print and three manuscripts in
  the footnote have the opposite, तदनन्यत्, "not other than that". हरित is "green"; it can also be yellow or tawny.
  पुंस् is "the male", kept apart from पुरुष "person". समागच्छतः is a present tense in the print. एवम् is "in this
  way". For the golden egg compare Chandogya 3.19.1 and Subala 1.3.
- **1.3:** वाच् "voice" is feminine, so the voice is "she". भो भो is a call to get someone's attention, given as "O".
  सौम्य is taken as the usual सोम्य "my dear", which the commentary prints. तपस् is "discipline"; the commentary
  quotes a verse that calls the one-pointedness of mind and senses the highest discipline. The doubled verb
  अध्युवासाध्युवास, says the commentary, points to a chastity kept for many years; "(on and on)" carries that.
- **2.1:** The verse is the king of mantras (मन्त्रराज), as the commentary to 2.2 calls it: उग्रं वीरं महाविष्णुं
  ज्वलन्तं सर्वतोमुखम् । नृसिंहं भीषणं भद्रं मृत्युमृत्युं नमाम्यहम् ॥. Its words are taken up one by one in 2.3. The
  page has विश्वेदेवाः [वेदाः ?] प्रतिष्ठिताः: the bracket is a guess of the editor that would give "all the Vedas";
  the line keeps the word of the text. अनुष्टुभ् is the meter of thirty-two syllables.
- **2.2:** "The red one" (रक्त) is the highest person, says the commentary, the cause of Prajapati's own coming to be
  (see 1.2). एवमनूचानाम् agrees with the verse and is taken as "recited in this way"; the commentary does not quote
  the word and has in its place "that had appeared through discipline". सुपर्ण "the fair-winged bird" is Garuda. The
  "beast" (मृग) is the lion: this is Nrisimha, the man-lion. हव्यवाहन "carrier of offerings" is fire. The object of
  अपश्यत् is left unnamed in the Sanskrit.
- **2.3:** The words of the verse (see 2.1) are explained in order, each after इत्याह "he says". भीषो is kept as
  printed and read as "from fear"; भीषा, the reading of the other print and of the like line in Taittiriya 2.8
  (भीषोदेति सूर्यः), is probably meant and gives the same English. The commentary does not quote the word. "(moves)"
  is ours. रोदसी is "heaven and earth", as the commentary explains. यथा यजुरेवैतत् is the set phrase of the Brahmana
  books for a word that needs no explanation; "(says)" is ours. वीर्य is "might" here and "seed" in 1.2. मृगरूप: the
  commentary speaks of the king of beasts.
- **3.1:** अश्रावि and अज्ञायि are passives, "it was heard", "it was known". The speaker of the last two sentences is
  named by the commentary. The end plays on one root: यद्व्यज्यते "that it is made manifest", व्यक्त "manifest".
- **3.2:** The sentence मय्यग्नौ ... ध्यात्वा has no finite verb; the commentary reads it as stating the means, and
  "(It is done by)" carries that. The other print has ध्यायेत् "one should meditate". "The person" (पुरुष) is
  Nrisimha, who has just appeared.
- **3.3:** देवानां गुह्यम् can be "the secret of the gods"; the commentary says secret even to the gods, and "(even)"
  is from it. एतस्य ... अर्थः, "the gain of this", is explained there as what is gained by this sacrifice of
  meditation. इमाम् is feminine and is the Upanishad, as the commentary says.
- **4.1:** वसीयांसम् "more excellent" is taken with यज्ञाय "for the sacrifice", as the commentary takes it: he puts
  aside the fear of his own destruction and holds himself fit to be offered. The fire is the highest Brahman, says the
  commentary. जुहुयात् is an optative form used here in telling the story, so the line has the past tense, as the
  commentary does. अजानत् stands for the usual अजानात्, which the other print has.
- **5.1:** "(made)" is supplied from निर्ममे in the later sentence, as the commentary directs. The verse has
  thirty-two syllables: thirty make the three worlds, and the two left over hold them. द्वे द्वे is doubled in the
  print, and could mean "two at a time"; the commentary speaks of one pair of syllables. "(them)" is the three worlds.
- **5.2:** पादैः would be "quarters", but a verse has four quarters and this one has eleven words; the page has
  पा[प]दैः, the editor's bracket giving पदैः "words", and the commentary to 4.1 speaks of the verse's eleven words.
  The text keeps पादैः, as both prints have it, and the line follows the bracket. Eight times four syllables make the
  thirty-two.
- **5.3:** Twelve, ten and ten make the thirty-two syllables. "In silence" (तूष्णीम्): no syllable was used. The
  commentary adds nothing on the classes. तन्मुख्यः is read as तत् मुख्यः, "so foremost"; "foremost among them" is
  possible. This is the text's own story of the classes; Vajrasuchika 2 to 9 in this library argues against birth as
  the ground of class.
- **5.4:** अव्यावृत्तम् is "undivided", day and night not yet told apart; the commentary says that before creation no
  imagining of day and night was there. "(world)" is ours.
- **5.5:** व्यैच्छत् is "he willed", as the commentary explains; the next words speak of dawn (व्युच्छति "it dawns"),
  and व्यौच्छत् "it dawned" may lie behind the word, as in the like passage of the Taittiriya Samhita, 5.3.4 (ततो वा
  इदं व्यौच्छत्), which also has the words of 5.4. For उच्छति the commentary has "it breaks", said of the covering
  that hides creation; the line keeps the plain sense "dawns". अपहते is "he drives off", with the darkness as object;
  the commentary takes it as "perishes". पद is "quarter" with eight syllables and with four, and "word" with eleven
  (see 5.2).
- **6.1:** The verse "The fierce" is उग्रम्, the mantra of 2.3. न जायन्ते: the commentary says the creatures were
  inactive, so creation did not go on. It places the dark half, the female, behind, and the red half, the male, in
  front. आशा is "longing"; "(of each for the other)" is from the commentary. The page has सर्वमादि[वि]ष्टः. The text
  keeps आदिष्टः, "directed", as both prints have it; the line follows the editor's bracket and the commentary, which
  have आविष्टः "entered". The commentary ends य एवं वेद with its own fruit, "that person too has offspring in this
  way", and then makes the god himself, three-eyed and bearing the Pinaka, the one who sings and delights; the plain
  grammar of य एवं वेद सोऽपि points to the one who knows, and the line follows it. त्र्यम्बक is "three-eyed" here,
  since it describes and does not name the mantra.
- **6.2:** आनुजावर is "last born", and so lowest in rank; the gods' taunt needs this sense. The commentary glosses the
  first one as "overlord", which goes against the story, so the line follows the word. Sudarshana is Vishnu's discus
  and Panchajanya his conch. The commentary explains फलक as a golden seat; since it is hung on the neck, the line has
  "plate". भद्रासन is "throne". Its supports (आधार) are, in the commentary, which says "adorned with", Indra and the
  other guardians of the eight directions, the eight elephants of the directions (नाग) and the eight lords of
  serpents. सुदुर्निरीक्ष, "very hard to look at": from his brightness.
- **6.3:** The commentary explains the "rivals" (भ्रातृव्य) as the outer and inner instruments of a person when they
  turn hostile, and "slack" as the self taken for a living being through "I" and "mine" in the body. "(in its own
  greatness)" is from it. परमात्मानं is "the highest self" with the commentary; divided as परम् आत्मानम् it would be
  one's own self, thought very unestablished. एतमासीनम् "this one, seated" is the highest self. The doubled ending
  marks the close of the teaching.
- **7.1:** महापातक and उपपातक are "great sin" and "lesser sin". ब्रह्मवर्चस "radiance of sacred learning" is as in
  Chandogya 3.18. अधिदेयुः is an unusual form (the other print has आदिधेयुः); the sense "take hold of" is clear from
  the sentence. "Step down from this" (उपावरोहेत्): the commentary says, take no refuge in anything other than this.
  Nrisimha as Viraj is the man-lion as the whole shining universe.
- **7.2:** The page has ना[न]नूचानाय. The text keeps नानूचानाय, as both prints have it, which by itself would be "nor
  to one who has recited"; the editor's bracket makes it नाननूचानाय, "nor to one who has not recited", which the list
  requires and the line follows. The same short spelling stands in Mudgala 4.11, whose English is used here.
  नाधर्मशीलाय is न अधर्मशीलाय. इत्येषोपनिषत् has एषा, so it is "Such is this Upanishad", beside the usual इत्युपनिषत्
  "This is the Upanishad."

Places marked as uncertain:

- 2.2: एवमनूचानाम् is feminine and belongs to the verse, though the word normally means one who has recited; the
  commentary does not quote it. Taken as "recited in this way".
- 2.3: भीषो is kept as printed and read as "from fear"; भीषा, the word of the 1925 print and of Taittiriya 2.8, is
  probably meant and gives the same English.
- 5.1: द्वे द्वे अक्षरे ताभ्याम्: one pair (so the commentary) or two at a time; taken as the one pair left over from
  thirty-two.
- 5.5: व्यैच्छत् (both prints and the commentary: he willed) against व्यौच्छत् "it dawned", which the next sentence
  suggests. The print and commentary are followed, and the next sentence keeps "dawns", where the commentary has
  "breaks".
- 6.1: who sings and delights at the end, the god (commentary) or the one who knows (plain grammar); the grammar is
  followed.
- 6.2: आनुजावर "last born" against the commentary's "overlord"; the word and the story are followed.
- 6.3: एतमासीनम् may once have meant a seat; taken with the commentary as the highest self, seated in its own
  greatness.
- 7.1: अधिदेयुः is no regular form; the sense "take hold of" is from the sentence.

## Corrections log

- **2026-12-27, ingest.** Two readers transcribed the 21 passages from the page images of the 1923 Adyar print, each
  without seeing the other's work. The script comparison found a difference in 1.2; each place was looked at again on
  the enlarged page image on 2026-12-27 (see Edition and conventions).
- **2026-12-27, witness.** The 1925 Nirnaya Sagar print was read twice independently from its page images on
  2026-12-27 and compared by script: 12 passages differ in words (listed under Verification) and the rest only in
  spelling, sandhi, word division and dandas.
- **2026-12-27, meanings.** English lines written.
- **2026-12-27, doubtful words.** Every word that looked like a slip of type was looked at again on the page images of
  both prints: one slip corrected and six forms kept as printed.
- **2026-12-29, registration.** The files were built and read through once, and the text registered as unreleased in
  the `reading` layer.
- **2026-12-29, fresh review.** Reviewers who had not worked on the text read every passage, the statuses and the
  commentary printed with the base text. English changed in 2.3 and 5.5: in 5.5 it is he who drives off the darkness.
  Notes 2.2, 5.5 and 6.1 to 6.3 now give the commentary more exactly, and a caution lead was added for 3.2 and 4.1.

## Not yet done

- **Stage 4:** Index A, Index B, the do-not-use list, MAP rows and caution lines. Caution leads from the translator
  and the fresh review, for whoever writes that list:
  - **3.2, 4.1:** Never quote to someone who speaks of ending or giving up their life: the self is offered in fire
    here, in meditation only.
  - **5.3:** Never quote to anyone as a judgment on their birth, caste or learning, least of all to a person from a
    community called Shudra: it ranks people by birth and says some are without knowledge.
  - **6.1:** Never quote to a couple without a child or to anyone grieving over childlessness: it speaks of creatures
    not being born until male and female were divided and longed for each other.
  - **7.1:** Never quote to a person with epilepsy or any illness, or to their family, or to anyone burdened by guilt
    or grieving the dead: it promises safety from disease, release from sin and rescue of a whole family line through
    study.
  - **7.2:** Never quote to someone who asks to learn, or who fears being unworthy, because of their faith, birth or
    way of life: it is a list of people to be refused.
- **Meanings against a public-domain translation**, as was done for the Prashna.
- **Confirm the base print** (Rajesh Namase to decide): the choice of the 1923 Adyar print as the base for this text
  is ours.
