# Sharabha Upanishad: the whole text

The *Sharabha Upanishad*: 39 numbered passages, verse between a prose opening and a prose close, in one file,
[`sharabha.md`](sharabha.md).

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-27 from page images read on 2026-12-24, on the
instruction to add every Upanishad to the reading section (Rajesh Namase, 2026-12-22, GitHub issue #114). The base is
the 1925 Adyar print; that choice is ours, made for this text (see Edition and conventions), and is not yet confirmed.
Stage 3 (meanings) done 2026-12-27: every passage has our one-line English (see Meanings below). Stage 4 (indexes, MAP
rows, caution lines) is not done. Stage 5 (a fresh-context review) done 2026-12-27. The introduction below is a draft.
The text is registered in `docs/texts.json` with `released: false`.

**Name.** Both prints head the text शरभोपनिषत्, so that is the registry's Devanagari title, and the library's English
title follows it. The 1925 Nirnaya Sagar print adds ॥ ५२ ॥, its number in that book, and closes the text इति
शरभोपनिषत्समाप्ता. The 1925 Adyar print has no closing line that names the text, which ends with इत्युपनिषत् inside
39; the closing line of its commentary has the same name and counts the text number 50 of the 108. The text calls
itself the great scripture of Paippalada (पैप्पलादं महाशास्त्रं) in 35 and 39. Sharabha (शरभ) is the form in which
Shiva kills Nrisimha in 6, and 30 explains the name.

**Layer.** Registered in the `reading` layer, so no passage is offered as guidance until a passage is chosen for the
Guide with a `Guide: yes` line.

## Introduction (DRAFT, not yet approved)

> Paippalada asks which of Brahma, Vishnu and Rudra should be meditated on (1). Brahma names the highest Lord, the
> father of the gods (3 to 5), who as Sharabha killed Nrisimha and tore Vishnu with his claws (6 to 8). The gods
> praise Rudra's deeds, with a refrain of homage (9 to 15), and ask forgiveness; Shiva grants their prayer and gives
> Vishnu his grace (16 to 19). Verses on the self (21), maya (24) and Vishnu (25 to 28) follow. The name Sharabha is
> explained (30). Shiva alone is eternal and alone to be meditated on, and the other gods are to be given up (33, 34).
> The text says who may receive it (35 to 38) and what its study brings (39).

## Numbering

By passage number (`Sharabha 12`), 1 to 39, as the 1925 Adyar print numbers them. The print sets no number after 23;
its place between 22 and 24 gives the number, and so does the commentary below it. It sets commentary and a topic
heading between the two lines of 9, which is stored whole. The 1925 Nirnaya Sagar print numbers 35 passages and leaves
the prose close, our 39, without a number. Its 1 holds our 1 to 3, its 2 is our 4, its 3 is the first line of our 5,
and its 4 the second line of our 5 with our 6. Its 5 to 13 are our 7 to 15, its 14 holds our 16 and 17, and its 15 is
our 18. Its 16 is the first two lines of our 19, and its 17 the third line with our 20. Its 18 to 35 are our 21 to 38.
After 1 no number stands for the same passage in both prints. The lists and sentences of 4, 33, 35 and 36 run on into
the next number.

## Edition and conventions

- **Base:** the text as printed in the 1925 Adyar print (below), the Upanishad's text set in larger type above the
  commentary, printed pp. 166 to 174. It is chosen as the base because it numbers the question, the answer and the
  prose close as well as the verses, and it has words that the 1925 Nirnaya Sagar print lacks, the line on Apasmriti
  in 11 (दक्षाङ्घ्रिनापस्मृतिमुग्रवीर्यं) and the granting of the prayer in 18 (एवमङ्गीकरोच्छिवः प्रार्थनं
  सर्वदेवानाम्), which the other gives only in a footnote. The other print is the better one in places: भस्मीचकार in
  15, which gives the verse its verb, and यत्नेनैव in 38.
- **The scan.** Read from archive.org `dli.ernet.496565`, leaves n181 to n189 (leaf = printed page plus 15). Both
  readers opened the title page first.
- **Two reads.** Every passage was read from the page images twice, independently (2026-12-24), by two readers working
  separately, neither opening the other's transcription, the repository or an e-text. Compared by script, the two
  reads match on every letter of all 39 passages.
- **Slips of type corrected,** each named, with its ground, on its Check line: 3 कृतानि, printed कृताति. A letter is
  corrected only where the print's letters cannot be read as they stand. Everything else is the base print's, odd
  forms included.
- **Spelling, sandhi and word division follow the print.** Differences of that kind in the witness are not listed; a
  Check line names every reading that differs in words.
- **Line breaks** follow the print. A hyphen at a line end is the print's.
- **Marks:** each passage ends ॥ N ॥ in Devanagari digits, as the library writes them; the print's dandas inside a
  passage are kept.
- **Not stored:** the peace chant, given by its first words only (भद्रं कर्णेभिः), the editor's topic headings
  (ब्रह्मविष्णुरुद्राणां मध्ये कोऽधिकतमः and so on), his footnotes of variant readings, and Upanishad Brahmayogin's
  commentary with its closing line (शरभोपनिषद्विवरणं सम्पूर्णम्); and, from the 1925 Nirnaya Sagar print, the verse
  between the heading and the chant (सर्वं संत्यज्य मुनयो and so on), the chant before and after the text (ॐ
  भद्रंकर्णेभिरिति शान्तिः) and the closing line (इति शरभोपनिषत्समाप्ता).
- **What only one print has:** the Adyar print has in 11 the line on Apasmriti, दक्षाङ्घ्रिनापस्मृतिमुग्रवीर्यं. The
  1925 Nirnaya Sagar print has सर्वशास्ता स एव in 5, ॐ before तस्मै महाग्रासाय in 26, and in 39 the sentences यो
  जानीते सोऽमृतत्वं च गच्छति and ब्रह्मैव भवति.
- **18 in the two prints:** the Adyar print says that Shiva granted the prayer of all the gods. The other has एवं
  मन्त्रैः प्रार्थ्यमान आत्मा वै सर्वदेहिनाम्, "entreated in this way with mantras, the self of all who have bodies",
  and gives the words of the Adyar print in a footnote.
- **Where the two prints differ in sense:** in 9 the Adyar print has पञ्चमवक्त्रहन्ता, "the slayer of the fifth face",
  and the other पञ्चवक्रहन्ता; in 15 the Adyar print has भस्मीकृत्य, "having turned to ash", with no main verb, and
  the other भस्मीचकार, "turned to ash"; in 19 the Adyar print has विष्णुनाऽधुना, "by Vishnu even now", and the other
  विष्णुना सह, "together with Vishnu"; in 23 the Adyar print has कल्पितमानभूयः and the other कल्पितमानभूमिः; in 38 the
  Adyar print has यतो नैव, which leaves a second "never" without a verb, and the other यत्नेनैव, "with care indeed".
- **Odd forms, kept as printed:** दक्षाङ्घ्रिनापस्मृति in 11, with no avagraha; विविक्लबं in 15 (there विविक्लवं);
  प्रतुष्ट्वा in 16, केनाप्यशक्यते in 31, and श्रावयेद्द्विजः and ब्रह्महत्यात् in 39, all in both prints; and
  वैयासिकि in 22 (there वैयासकि).
- **Footnote readings of note:** two copies of the Adyar print have विरिञ्च for विरिञ्चि in 22 and केनापि श at
  केनाप्यशक्यते in 31, and four have सुस्तरा for सुतरा in 24. The 1925 Nirnaya Sagar print gives महानिशि for महानसि in
  7, कामकालं at विष्णुं in 14, which would take Vishnu out of that verse, and the regular ब्रह्महत्यायाः in 39.
- **Broken type:** in शूलिने (26), अनेकशः (27) and दुरात्मने (35) the stroke of one vowel sign is broken, so that it
  looks like a dot. Both readers read the same letters, and the other print has them too.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *The Saiva Upanishads* with the commentary of Sri Upanishad Brahmayogin, ed. A. Mahadeva Sastri, Adyar Library, Madras, 1925 (edition `adyar-saiva-upanishads-1925`), this text on printed pp. 166 to 174, read from the page images of archive.org `dli.ernet.496565` (leaves n181 to n189) | Public domain (published 1925); the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | *Ishadyashtottarashatopanishadah* (the 108 Upanishads in one volume), ed. Vasudev Laxman Shastri Panshikar, third edition, Nirnaya Sagar Press, Bombay, 1925, archive.org `Ishadi108Upanishads1925INirnaySagarPress`, this text on printed pp. 305 to 307 (leaves n317 to n319; leaf = printed page plus 12), page images read twice independently on 2026-12-24 | Public domain by the library's pre-1930 rule; compared, its readings recorded and never adopted but for the slips of type named above |

No e-text was used for the text, and none was opened by the readers.

## Verification

| Status | Count |
|---|---|
| print-checked | 25 (both reads match letter for letter, and the witness does not differ in words) |
| witness-checked | 14 (the witness differs in words, with the base kept and the reading on the Check line; or, in 3, the print has a slip of type) |
| single-source | 0 |
| doubtful | 0 |

A difference of spelling, sandhi, avagraha, word division, danda or question mark in the witness does not lower a
status; a different letter in a word does, a likely misprint in either print included (the stricter reading of the
rule, as in the Prashna), and so does a compound in one print against separate inflected words in the other. Both
readers of the witness transcribed it separately. Their two transcriptions agree on every letter of this text but for
ब and व, which that print does not keep apart in every place. The page or pages named for the witness are those of its
own passage that holds the words, so two neighboring passages here can name the same page turn.

**Passages where the witness differs in words, the base kept:** 5, 9, 11, 15, 18, 19, 22, 23, 26, 32, 37, 38, 39. Each
reading is on that passage's Check line.

## Meanings

Each passage carries one line of our own plain English (`EN (ours)`), written fresh from the Sanskrit on 2026-12-27.
No translation was opened while writing, and the lines have not yet been compared with a public-domain translation;
that comparison is listed under Not yet done.

Terms fixed for this text: तस्मै रुद्राय नमो अस्तु is "to that Rudra let there be homage"; ततोऽन्यत् सकलं मृषा is
"everything other than that is false"; महाग्रास is "the great swallower"; ध्येय is "to be meditated on"; परमेश्वर is
"the highest Lord"; महेश, महेशान is "Mahesha, Maheshana"; शरभ, नृसिंह, वीरभद्र, अपस्मृति, मृड is "Sharabha, Nrisimha,
Virabhadra, Apasmriti, Mrida"; नीलकण्ठ, गिरीश, शूलिन् is "blue-throated, the lord of the mountain, the bearer of the
trident"; संहृ is "draw in"; जनक is "begetter"; प्रभु, विभु is "master, all-pervading"; पितामह is "the Grandfather";
सुव्रत is "you of good vows; of good vows"; द्विज, द्विजोत्तम is "twice-born, best of the twice-born"; तापत्रय is "the
three burnings"; ममता is "the sense of mine"; मोह, मोहित is "delusion, deluded"; शास्त्र is "scripture"; शठ is "one
who deceives". The library's shared choices hold for आत्मन् "self", ब्रह्म "Brahman", पुरुष "person". Words in
parentheses are supplied.

**Words shared with other stored texts.** 20 is the verse of Taittiriya 2.4, letter for letter, with the same English;
Taittiriya 2.9 has it with कुतश्चनेति for कदाचनेति. 21 has the first half of Katha 1.2.20 and the second half of
Shvetashvatara 3.20, letter for letter. The same words, in a slightly different order in the first half, are the whole
of Shvetashvatara 3.20, with the same English. 29 is Bhagavad Gita 4.24, with the same English but for "in action",
where the Gita has "in his action". The opening words of 2, तस्मै स होवाच पितामहश्च, open Kaivalya 2, with the same
English, and तस्मादविमुक्तमाश्रितो भवति in 39 is close to Kaivalya 24, which has भवतु there. In 4 the words यो
ब्रह्माणं विदधाति also open Shvetashvatara 6.18, and the thought of the giving of the Vedas is the same there. The
words ततोऽन्यत् सकलं मृषा in 26 and 33 also close Maha 4.63, with the same English, "everything other than that is
false". The words न देयं यस्य कस्य चित् । नास्तिकाय कृतघ्नाय in 35 also stand in Muktika 1.1.47, with the same
English. In 39 the sentences सुरापानात् पूतो भवति and स्वर्णस्तेयात् पूतो भवति also stand in Mudgala 4.10, with the
same English. Inside the text the refrain तस्मै रुद्राय नमो अस्तु closes 9 to 15 and 26, each time with the same
English. The refrain of 9 to 15 and 26 is also in Atharvashiras 69. In 39 the clauses on the Vedas studied and the
gods meditated on are in Jabali 22, स शिवसायुज्यमेति and न स पुनरावर्तते, said twice, in Kalagnirudra 9, and
गर्भवासाद्विमुक्तो in Atharvashikha 3.5; the English is the same.

Notes on single lines:

- **1:** ध्येय is "to be meditated on", here and in 9, 33 and 34. तत्त्व is "truth".
- **2:** The opening words are those of Kaivalya 2 and carry their English. The Grandfather is Brahma.
- **3:** The print has कृताति, a slip of type for कृतानि, which the other print has. अङ्गज, "born from the body", is a
  word for a son. हरि is Vishnu. सुरेन्द्र, "the lord of the gods", is Indra again, as the commentary says.
- **4:** The middle of the verse says what Shvetashvatara 6.18 says and carries its English where the words are the
  same. The whole verse is a string of objects without a verb and runs on into 5.
- **5:** "(one should know)" is supplied, since the objects of 4 and 5 have no verb. संहृ is "draw in"; it can also be
  "destroy". The time of the end is the dissolution of the world.
- **6:** शरभ is a fabled beast stronger than a lion; 30 explains the name another way. नृसिंह, the man-lion, is a
  descent of Vishnu.
- **7:** पादाभ्याम् is "by the feet"; it can also be "with his two feet". विक्रमस्व is "stride forth", or "show your
  might"; the same verb is used of Vishnu's strides (15).
- **8:** "The blessed one" is Shiva as Sharabha. The commentary takes the compassion as felt for the gods, who had
  begged him.
- **9:** The closing words recur in 10 to 15 and 26 and are given the same way each time. In the story Shiva struck
  off the fifth head of Brahma, who tells all this. The praise that begins with the second line of 9 and runs to 15 is
  the gods', as 16 shows and the commentary says.
- **10:** स्वतन्त्रम् is "depending on no one, his own master". The verse changes from the present to the past and
  back.
- **11:** काल is Time and Death. हालाहल is the poison that came up when the ocean was churned. घोरम्, "terrible", can
  go with either of them. अपस्मृति, "loss of memory", is the demon more often called Apasmara. "(killed)" is repeated
  from the first part.
- **12:** In the story Vishnu offered his own eye when one lotus was missing from his worship, and was given the
  discus.
- **13:** पाश is "bond"; here it is a noose made of snakes.
- **14:** विष्णुं कविम् stands as an object with no word to join it. "(with ... as his arrow)" is supplied from the
  story of the three cities, in which Vishnu is the arrow; by the bare grammar he "burned the three cities (and)
  Vishnu, the wise". पशुता is the state of a पशु, a bound creature (literally an animal), and पशुपति is the lord of
  such creatures. A footnote of the other print has कामकालं, "the time of desire", in the place of विष्णुं.
- **15:** The fish, tortoise, boar, man-lion and dwarf are descents of Vishnu. The print has भस्मीकृत्य, "having
  turned to ash", and no main verb; the line takes it as the verb of the whole, as the other print does with
  भस्मीचकार. मन्मथ is the god of love and यम the god of death.
- **16:** "They" are the gods of 7. नीलकण्ठ is "blue-throated", as in Kaivalya 7.
- **17:** The three burnings (तापत्रय) are the troubles that come from oneself, from other beings and from the gods,
  as in Mudgala 4.2.
- **18:** अङ्गीकरोत् is an odd form for अङ्ग्यकरोत्, "granted".
- **19:** स्तुत्वा, "having praised", names no doer, and it cannot be Shiva, the subject of the main verb; the line
  turns it round for that reason. The commentary has first Indra and the other gods praise him, and then Vishnu too.
  महेशान, "the great Lord", is kept as a name. विभु is "all-pervading".
- **20:** The verse of Taittiriya 2.4, with its English. इति marks it as quoted.
- **21:** The same words, in a slightly different order, are Shvetashvatara 3.20, with the same English. The first
  half has the word order of Katha 1.2.20. "Heart" is supplied. अक्रतुम्, "free of desire", belongs to the self that
  is seen, as the grammar and the commentary have it; Katha 1.2.20 has अक्रतुः, of the one who sees.
- **22:** The son of Vyasa (वैयासिकि) is Shuka. Vamadeva is here the seer of that name. विरिञ्चि is Brahma. भाव्यमान
  is "dwelt on", held in the mind.
- **23:** कल्पितमानभूयः is hard: it is taken as "whose measure is imagined" with भूयः "again and again". The other
  print has कल्पितमानभूमिः, "the ground of the measures imagined". निर्विकल्प is "free of imagining", as in Maha.
  गिरीश is "the lord of the mountain". The commentary takes मान as "proof" and भूयः as "in plenty": that he is lord
  and witness of all is itself imagined through one's own ignorance, and there is ample proof of it.
- **24:** मम विष्णोश्च is taken as "for me and for Vishnu", in line with 3 and 31, where the gods themselves are
  deluded; the commentary takes it so too. "(His)" is supplied from तस्य in the second half.
- **25:** "Me" is Brahma, the speaker; the words fit Shiva better, and the text does not say that the speaker has
  changed. On 3 to 5 the commentary says that Brahma and the rest are born of a part of Shiva.
- **26:** The verb has no subject. "(the world)" is supplied from the last words of 25; the commentary too speaks of
  the world that is born of his part. It could also be Vishnu, but 27 calls him undecaying. "Other than that" is other
  than Shiva, as 33 shows. ततोऽन्यत् सकलं मृषा has the English of Maha 4.63, where the words are the same; it recurs
  in 33. महाग्रास is "one whose mouthful is great", who swallows the world at its end. मृड, "the one who shows mercy",
  is a name of Shiva.
- **27:** The verse is also among the closing verses of the thousand names of Vishnu in the Mahabharata. भूत is
  "being" in all three places. The first half has no verb.
- **28:** The numbers count the syllables of the calls used at a Vedic offering, as the commentary explains: आश्रावय
  (four), अस्तु श्रौषट् (four), यज (two), ये यजामहे (five) and the vashat call (two), seventeen in all (Taittiriya
  Samhita 1.6.11); and it quotes the saying that the sacrifice is Vishnu, from which "(in him, the sacrifice)" is
  supplied. हूयते is "an offering is made" or "he is offered to".
- **29:** The verse of Bhagavad Gita 4.24, with its English, except that "his action" there is "action" here. ब्रह्मैव
  is "Brahman alone".
- **30:** The line explains the name शरभ: शर, the living beings, and भ from भाति, "shines". शर ordinarily means a reed
  or an arrow. साक्षात् is "directly". तदङ्गेषु is taken as "in their limbs"; the commentary takes it as "in his
  limbs", those of Vishnu or Shiva.
- **31:** ममता is "the sense of mine", as in Niralamba 19. अशक्यते is an odd form for न शक्यते, "cannot be".
- **32:** The verse builds a ladder on the phrase परात् पर, and its steps are not fully clear. ईश is here the word,
  "the Lord", and means Shiva. तस्मात् is taken as "to him, than him"; it can also be "therefore". The commentary sees
  no ranking here: Brahman, which is above the Lord of the perishable world, is Hari, and that same Hari is Shiva.
- **33:** The words from "everything" to "false" are those of 26. The sentence is finished in 34.
- **34:** The first half finishes 33. This is the answer to the question of 1.
- **35:** "May not be given to just anyone: to one who denies, to one who is ungrateful" is the English of Muktika
  1.1.47, where the words are the same. दुर्वृत्त is "of bad conduct". The list runs on into 36.
- **36:** The first half ends the list of 35, and the second half begins the list of those to whom it is to be given
  (37).
- **37:** ब्रह्मकर्मोक्तधीमते is an odd compound. ब्रह्मकर्मन् is "the work of Brahman", as in 29; it can also be the
  duties of a Brahmin or the rites of the Veda.
- **38:** स्वभक्त is "devoted to oneself", that is, to the teacher who gives it. यतो नैव leaves a second "never"
  without a verb; the other print has यत्नेनैव, "with care indeed": it is always to be guarded with care.
- **39:** श्रावयेत् is "has it heard", recites it to others. Going to the teacher's bed is lying with the teacher's
  wife. ब्रह्महत्यात् is an odd form for ब्रह्महत्यायाः. अविमुक्त, "never forsaken", is a name of Kashi and of the
  place within where Shiva is always present, as in Kaivalya 24. "Purified of" and the lines on the Vedas and the gods
  follow the wording used through the library.

Places marked as uncertain:

- 4 to 5: the objects have no verb. "(one should know)" is supplied.
- 14: विष्णुं कविम् has nothing to join it; the arrow is supplied from the story, where the bare grammar makes Vishnu
  a second thing burned.
- 15: भस्मीकृत्य leaves the verse without a main verb; it is read as the verb of the whole.
- 23: कल्पितमानभूयः is hard; it is taken as "whose measure is imagined, again and again".
- 25: "a part of me" in Brahma's mouth is strange; it is translated as it stands.
- 26: the subject of "goes to destruction" is not named; "(the world)" is supplied from 25.
- 30: तदङ्गेषु can be "in their limbs" or "in his limbs"; the first was chosen, since the name is explained by one who
  shines in the sharas.
- 32: the steps of the ladder on परात् पर are uncertain.
- 37: ब्रह्मकर्मोक्तधीमते is an odd compound; the line gives its parts.
- 38: यतो नैव as printed leaves a second negative hanging; the other print's यत्नेनैव is smoother.

## Corrections log

- **2026-12-24, ingest.** Two readers transcribed the 39 passages from the page images of the 1925 Adyar print, each
  without seeing the other's work. The script comparison found no difference in any passage.
- **2026-12-27, witness.** The 1925 Nirnaya Sagar print was read twice independently from its page images on
  2026-12-24 and compared by script: 13 passages differ in words (listed under Verification) and the rest only in
  spelling, sandhi, word division and dandas.
- **2026-12-27, meanings and registration.** English lines written; the text registered as unreleased in the `reading`
  layer.
- **2026-12-27, fresh review.** A reviewer who had not worked on the text read every passage, the statuses and the
  commentary printed with the base text. English changed in 14, 21 and 26: in 21 "free of desire" belongs to the self
  that is seen, and in 26 it is the world that goes to destruction. 26 became witness-checked, since the witness adds
  a word there; and the hymn of 9 to 15 is the gods', as the introduction now says.
- **2026-12-27, outside reading.** An outside reader wrote out a meaning of every passage from the Sanskrit and
  compared it with ours. A fresh reader checked each point against the Sanskrit and the commentary printed with the
  base text. English changed in 3 ("lord", singular), 21 (its opening words, together with Shvetashvatara 3.20) and 28
  (the offering is made in Vishnu, the sacrifice). Notes changed at 3, 19, 28 and 30. No Sanskrit letter and no status
  changed.

## Not yet done

- **Stage 4:** Index A, Index B, the do-not-use list, MAP rows and caution lines. Caution leads from the translator,
  for whoever writes that list:
  - **3:** Never quote to someone who feels cut off from God or is in despair over their life: it says only those with
    many good deeds can reach him.
  - **6:** Never quote to a devotee of Vishnu, or to set one faith's god below another's: it says that Shiva killed
    Vishnu's man-lion form.
  - **7:** Never quote to a devotee of Vishnu, or to set one faith's god below another's: it shows Vishnu carried off
    and pleaded for.
  - **8:** Never quote to a devotee of Vishnu, or to set one faith's god below another's: it says that Vishnu was torn
    out of compassion (for the gods, says the commentary). Never quote it to someone who has been hurt, as if harm
    were kindness.
  - **11:** Never quote to someone who has epilepsy or failing memory, or to their family: Apasmriti, loss of memory,
    is also linked with the old name for epilepsy, and here it is a demon to be killed.
  - **12:** Never quote to anyone who might harm their own body as an act of devotion: it praises the offering of an
    eye.
  - **13:** Never quote to a devotee of Vishnu, or to set one faith's god below another's: it says that Shiva bound
    Vishnu.
  - **14:** Never quote to a devotee of Vishnu, or to set one faith's god below another's: by the bare grammar it can
    be read as saying that Vishnu was burned, and it calls all the gods bound creatures.
  - **15:** Never quote to a devotee of Vishnu, or to set one faith's god below another's: it says that Shiva burned
    Vishnu's descents to ash.
  - **17:** Never quote to someone who is ill, dying or bereaved as a promise that their suffering will be taken away.
  - **19:** Never quote to a devotee of Vishnu, or to set one faith's god below another's: Vishnu seeks Shiva's feet.
  - **24:** Never quote to a devotee of Vishnu, or to set one faith's god below another's: Vishnu is deluded by
    Shiva's maya.
  - **25:** Never quote to a devotee of Vishnu, or to set one faith's god below another's: Vishnu is born from a part
    of the speaker.
  - **26:** Never quote to someone bereaved or seriously ill, or to someone who feels that nothing is real: it says
    that everything passes and is false.
  - **31:** Never quote to a devotee of Vishnu, or to set one faith's god below another's: the gods are said to be
    deluded.
  - **32:** Never quote to a devotee of Vishnu, or to set one faith's god below another's: it ranks Hari under Shiva.
  - **33:** Never quote to a devotee of Vishnu, or to set one faith's god below another's: it tells the hearer to give
    up all other gods. Never quote it to press someone to leave their own worship.
  - **34:** Never quote to press someone to leave their own worship: it says Shiva alone is to be meditated on.
  - **35:** Never quote at someone who doubts or has no religious faith: it sets one who denies beside the ungrateful
    and the evil.
  - **39:** Never quote as leave to do wrong, or to tell someone who was harmed that the wrong is wiped away: it
    promises release from killing, theft and sexual wrong for study. Never quote it to someone who is pregnant or has
    lost a child, since it counts the womb as a place to be freed from, or in any talk of caste.
- **Meanings against a public-domain translation**, as was done for the Prashna.
- **Confirm the base print** (Rajesh Namase to decide): the choice of the 1925 Adyar print as the base for this text
  is ours.
