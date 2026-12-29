# Paingala Upanishad: the whole text

The *Paingala Upanishad*: 74 passages in four adhyayas, prose and verse mixed, all stored in one file, [`paingala.md`](paingala.md).

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-23, on the instruction to add every Upanishad to the
reading section (Rajesh Namase, 2026-12-22, GitHub issue #114). The base is the 1921 Adyar print; that choice is ours,
made for this text on 2026-12-23 (see Edition and conventions), and is not yet confirmed. Stage 3 (meanings) done
2026-12-23: every passage has our one-line English (see Meanings below). Stage 4 (indexes, MAP rows, caution lines) is
not done. Stage 5 (a fresh-context review) done 2026-12-24. The introduction below is a draft. The text is registered
in `docs/texts.json` with `released: false`.

**Name.** Both prints head the text पैङ्गलोपनिषत्, so the registry's Devanagari title is पैङ्गलोपनिषत्. The 1925 print
adds ॥ ६२ ॥, its number in that book, and closes the text इति पैङ्गलोपनिषत्समाप्ता. The Adyar print has no closing
line that names the text, which ends with इत्युपनिषत् inside 4.32; the closing line of the commentary counts it number
59.

**Layer.** Registered in the `reading` layer, so no passage is offered as guidance until a passage is chosen for the
Guide with a `Guide: yes` line.

## Introduction (DRAFT, not yet approved)

> Paingala serves Yajnavalkya for twelve years and then asks about aloneness (1.1). The first chapter begins with
> being, one only, which is Brahman (1.2), and describes the unfolding of the world from root nature through the
> elements, until the Lord enters the bodies and becomes a living being (1.3 to 1.12). The second explains the three
> bodies and five sheaths (2.2 to 2.4), then waking, dream, deep sleep, fainting and death (2.11 to 2.15), and ends
> with inquiry as the way out of bondage (2.18). The third takes up the great sayings (3.2, 3.3), hearing, reflection,
> deep meditation and samadhi (3.4), and liberation while living and without the body (3.5, 3.11). The fourth
> describes the knower: the chariot (4.3, 4.4), life while begun karma lasts (4.6), the knower's death and the rites
> that are not needed (4.7 to 4.10), and the oneness of the living self and the highest self (4.15). It sets
> meditation above long discipline and study (4.21 to 4.23), says that the thought "Mine" binds and the thought "Not
> mine" frees (4.26), and closes with the fruits of study and two verses on Vishnu's highest place (4.29 to 4.31).

## Numbering

By adhyaya and passage (`Paingala 4.15`): the Adyar print starts its numbers again in each of the four adhyayas, 1 to
12, 1 to 18, 1 to 12 and 1 to 32. It sets no number after 4.18, only a double danda; the verse stands between ॥ १७ ॥
and ॥ १९ ॥ and is numbered by its place. At 3.12 it sets the number before the closing इति, and here the number is
written after it. The 1925 Nirnaya Sagar print leaves the first two adhyayas unnumbered. In the third it numbers 1 to
4 (its 1 holds 3.6 to 3.9 here), and in the fourth 1 to 22 (its 1 holds 4.1 to 4.3), with the rest of the text
unnumbered, so its numbers cannot be used. The sense runs on from 3.9 through 3.10 into 3.11.

## Edition and conventions

- **Base:** the text as printed in the 1921 Adyar print (below), the Upanishad's text set in larger type above the
  commentary, printed pp. 192 to 216. It is chosen as the base because it numbers every passage except 4.18, while the
  1925 Nirnaya Sagar print leaves the first two adhyayas unnumbered and numbers only part of the other two, divided
  differently.
- **The scan.** Read from archive.org `wg1243`, leaves n225 to n249 (leaf = printed page plus 33). Both readers opened
  the title page first.
- **Two reads.** Every passage was read from the page images twice, independently (2026-12-23), by two readers working
  separately, neither opening the other's transcription, the repository or an e-text. Compared by script, the two
  reads match on every letter and mark of all 74 passages.
- **No mark is supplied and no letter corrected from the witness.** The stored text is the base print's throughout.
- **Spelling, sandhi and word division follow the print.** Differences of that kind in the witness are not listed; a
  Check line names every reading that differs in words.
- **Line breaks** follow the print. A hyphen at a line end is the print's.
- **Marks:** each passage ends ॥ N ॥ in Devanagari digits, as the library writes them; the print's dandas inside a
  passage are kept.
- **Not stored:** the peace chant, given by its first words only (पूर्णमदः—इति शान्तिः), the headings and closing
  lines of the four adhyayas (प्रथमोऽध्यायः, इति प्रथमोऽध्यायः and so on), the editor's topic headings above the
  passages, his footnotes of variant readings, and Upanishad Brahmayogin's commentary with its closing lines.
- **Readings that look odd, kept as printed:** गोचारान् in 4.4, with a clear long vowel, where the 1925 print has
  गोचरान्; परोक्ष्यशबलः in 3.3, where it has पारोक्ष्यशबलः; स्वेस्वेतर in 1.7, where it has स्वस्वेतर; and रजोद्रिक्ता
  in 1.5 and तमोद्रिक्ता in 1.6, where regular sandhi would give रजउद्रिक्ता and तमउद्रिक्ता. Both readers saw the
  same letters in all five.
- **Uneven spelling in the print, kept:** 2.3 has भूतसत्वतुरीय with a single त् a few lines after भूतसत्त्वांश, and
  रजोंश without the avagraha that 1.8 has in रजोंऽशां.
- **Letter forms:** the print's sorts for न्त्र, क्त्र and प्त्य do not look like the modern forms (they come close to
  न्त्न, क्र and ह्य). Both readers give them by the value they have throughout the book, as in यन्त्र, चतुर्वक्त्रः
  (2.3) and सुषुप्त्यवस्था.
- **Question marks:** the two in 4.13 are the print's own and are stored.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *The Samanya Vedanta Upanishads* with the commentary of Upanishad Brahmayogin, ed. A. Mahadeva Sastri, Adyar Library, Madras, 1921 (edition `adyar-samanya-vedanta-upanishads-1921`), this text on printed pp. 192 to 216, read from the page images of archive.org `wg1243` (leaves n225 to n249) | Public domain (published 1921); the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | *Ishadyashtottarashatopanishadah* (the 108 Upanishads in one volume), ed. Vasudev Laxman Shastri Panshikar, third edition, Nirnaya Sagar Press, Bombay, 1925, archive.org `Ishadi108Upanishads1925INirnaySagarPress`, this text on printed pp. 362 to 368 (leaves n374 to n380; leaf = printed page plus 12), page images read twice independently on 2026-12-23 | Public domain by the library's pre-1930 rule; compared, its readings recorded and never adopted |

No e-text was used for the text, and none was opened by the readers.

## Verification

| Status | Count |
|---|---|
| print-checked | 53 (both reads match letter for letter, and the witness does not differ in words) |
| witness-checked | 21 (the two reads match, and the witness differs in words, with the base kept; the reading is on the Check line) |
| single-source | 0 |
| doubtful | 0 |

A difference of spelling, sandhi, avagraha, word division, danda or question mark in the witness does not lower a
status; a different letter in a word does, a likely misprint in either print included (the stricter reading of the
rule, as in the Prashna), and so does a compound in one print against separate inflected words in the other. Both
readers of the witness transcribed it separately; where their two transcriptions differed, the place was looked at
again on the page image (two places in this text; see the Corrections log). The page or pages named for the witness
are those of its own passage that holds the words, so two neighboring passages here can name the same page turn.

**Passages where the witness differs in words, the base kept:** 1.2, 1.3, 1.7, 1.9, 1.10, 1.11, 1.12, 2.2, 2.3, 2.11,
2.12, 2.17, 3.1, 3.3, 3.4, 3.5, 4.1, 4.3, 4.4, 4.21, 4.25. Each reading is on that passage's Check line.

## Meanings

Each passage carries one line of our own plain English (`EN (ours)`), written fresh from the Sanskrit on 2026-12-23.
No translation was opened while writing, and the lines have not yet been compared with a public-domain translation;
that comparison is listed under Not yet done.

Terms fixed for this text: साक्षिन् is "witness"; चैतन्य, चित् is "consciousness"; मूलप्रकृति is "root nature";
अव्यक्त is "the unmanifest"; महत् is "the great"; अहंकार is "the sense of I"; आवरणशक्ति, विक्षेपशक्ति, स्थूलशक्ति is
"covering power, projecting power, gross power"; अभिमानिन्, अभिमान is "identifies himself with; taking as oneself";
अधिष्ठा is "preside over"; ब्रह्माण्ड is "Brahma-egg"; भुवन is "realm"; समष्टि, व्यष्टि is "collective (or: taken
together), individual"; अन्तःकरण is "the inner instrument"; करण is "instrument"; इन्द्रिय is "organ; sense in 4.4 and
4.5"; बुद्धि is "intellect"; चित्त, चेतस् is "thought"; वृत्ति is "function; movement (of thought) in 3.5"; अज्ञान is
"not knowing"; विज्ञान is "understanding"; कर्मन् is "karma; action in कर्मेन्द्रिय, work in 1.11 and 4.1, rites in
4.24"; अवस्था is "state"; विश्व, तैजस, प्राज्ञ is "Vishva, Taijasa, Prajna"; सूत्रात्मन् is "the thread-self";
व्यावहारिक, प्रातिभासिक, पारमार्थिक is "of everyday dealings, of mere appearance, of highest reality"; परमात्मन्,
प्रत्यगात्मन्, अन्तरात्मन् is "the highest self, the inward self, the inner self"; विचार is "inquiry"; अनुसंधान is
"dwelling on"; अध्यारोप, अपवाद is "false attribution, its removal"; महावाक्य is "great saying"; वाच्य, लक्ष्य is "what
a word states, what it points to"; परोक्ष, अपरोक्ष is "indirect, direct"; कूटस्थ is "immovable"; अव्यय is
"undecaying"; पद is "place in परमं पदम्; state in 3.11 and 4.12; word in 3.3 and 4.25"; ज्ञानिन् is "the knower";
तत्त्व is "the real; principle in महत्तत्त्व (1.5)"; तीर्थ is "sacred ford"; पर, परम is "supreme, highest"; उन्मनीभाव
is "the state beyond mind"; घटीयन्त्र is "a wheel of water pots". The library's shared choices hold for आत्मन् "self",
प्राण "breath", पुरुष "person". Words in parentheses are supplied. "The commentary" in the notes is that of Upanishad
Brahmayogin, printed below the text in the base print.

**Words shared with other stored texts.** The first sentence of the teaching in 1.2 is the opening of Chandogya 6.2.1,
and the sentences on the elements in 1.6 are those of Taittiriya 2.1. 3.3 to 3.5 run closely with Adhyatma 2.30 to
2.40, which says much the same in verse; "the womb of the world", "the word That", "the word You" and "amalaka" are
the same in both, and some other terms differ. The first three quarters of 3.12 are those of Katha 1.3.15; 4.3 is
Katha 1.3.3, and the first halves of 4.4 and 4.5 are the two halves of Katha 1.3.4, but for one word in each. The end
of 4.20 is also the end of Mandukya Karika 3.35, and the second half of 4.26 is that of Karika 3.31 but for one word
(उन्मनीभावे here, अमनीभावे there). The first half of 4.27 is the second half of Amritabindu 4 but for one ending. The
first three sentences of 4.29 are also in Mudgala 4.10. 4.30 is the same verse as Skanda 14, and 4.31 is the verse in
Skanda 15, which adds closing words of its own.

Notes on single lines:

- **1.1:** परमरहस्यकैवल्यम् is taken as one thing, the aloneness that is the highest secret; it could also be "the
  highest secret, aloneness". शुश्रूषा is "serving".
- **1.2:** The first sentence is the opening of Chandogya 6.2.1 and carries the English it has there ("my dear" for
  सोम्य). सत् is "being", सत्य "truth", सनातन "everlasting".
- **1.3:** The examples pair off in order: water in a desert, silver in mother-of-pearl, a person in a post, streaks
  in a crystal. The three colors stand for the three qualities: rajas (stir), sattva (clarity) and tamas (darkness).
  मूलप्रकृति is "root nature", चैतन्य "consciousness", साक्षिन् "witness". गुणसाम्या describes root nature, "in whom
  the qualities are in balance"; the two words गुणसाम्या and अनिर्वाच्या are run together in the print. As one
  compound they could be "beyond description because the qualities are in balance".
- **1.4:** "It" at the start is root nature (सा, feminine). सत्त्व is the quality of clarity. "(spreads it out)" is
  supplied from the simile, since एष has no finite verb of its own before पुनस्तिरोभावयति. जगत् is "world" and विश्वम्
  "universe". लय is "dissolution".
- **1.5:** महत् is "the great", the first product of root nature. रजस् is the quality of stir. विक्षेपशक्ति is
  "projecting power". अभिमानिन् is one who takes a thing to be himself: "identifies himself with".
- **1.6:** तमस् is the quality of darkness. अहंकार is "the sense of I". प्रधानपुरुष is "the foremost person"; प्रधान
  is also a name for primal matter, so "the person of primal matter" is possible. The sentences on the elements repeat
  Taittiriya 2.1 and carry the English they have there.
- **1.7:** जगद्योनि, "the womb of the world", is the Lord. "(divided one half of each)" is supplied: each element
  keeps one half and takes an eighth from each of the other four, which is the making fivefold (पञ्चीकरण). ब्रह्माण्ड
  is "Brahma-egg", a whole universe; भुवन is "realm". गोलक means a globe, and in Vedanta also the bodily seat of a
  sense, so गोलकस्थूलशरीराणि could be "gross bodies with the seats of the senses". स्वेस्वेतर is printed so and is
  taken as स्वस्वेतर.
- **1.8:** अंश is "part" and भाग "share". The five functions (वृत्ति) are named in 2.3.
- **1.9:** अन्तःकरण is "the inner instrument". समष्टि is "taken together", and "collective" where it is set against
  the individual (व्यष्टि).
- **1.10:** The protectors are the deities of the organs, named in 2.3.
- **1.11:** ब्रह्मरन्ध्र, "opening of Brahman", is the opening at the crown of the head. The three accusatives
  ब्रह्माण्डं ब्रह्मरन्ध्राणि व्यष्टिमस्तकान् stand side by side as objects of विदार्य. "(creation)" is supplied for
  तत्. अनुप्राविशत् echoes Taittiriya 2.6.
- **1.12:** घटीयन्त्र is the wheel of pots that draws water from a well, always rising and sinking. भोक्तृ, "enjoyer",
  is the one who undergoes both pleasure and pain. इति closes Yajnavalkya's answer.
- **2.1:** विभु is "all-pervading"; it can also be "mighty".
- **2.2:** उत्तारण is "lifting"; it can also be "carrying across". अभिमानास्पदम् is "the place where (they) are taken
  as oneself".
- **2.3:** आसन, "the seat", is the anus, the place of the down-breath. The two lists of five for the inner instrument
  do not run in the same order in the print, and the line keeps the print's order. अनुसंधान is "dwelling on", as in
  3.2 and 3.4. प्रचेतस् is Varuna, उपेन्द्र is Vishnu (who is named again later in the list), मृत्यु is Death, क (Ka)
  is Prajapati, चतुर्वक्त्र "the four-faced one" is Brahma, and शंभु is Shiva. The five secondary breaths are left as
  names. मृत्युकाः is taken as मृत्यु and क, which gives fourteen lords for the ten organs and the four of the inner
  instrument; -क could also be a suffix without meaning, leaving thirteen. The organs of action and the organs of
  knowledge are each named in the singular, as a group. The print puts the inner instrument itself first among its own
  functions, and the line keeps it there.
- **2.4:** लिङ्गशरीर, "the linga body" (the body that is a sign or mark), is the subtle body. "These three" are the
  sheaths of breath, mind and understanding. अज्ञान is "not knowing", kept apart from अविद्या "ignorance". विज्ञान is
  "understanding".
- **2.5:** The four of the inner instrument are mind, intellect, thought and the sense of I. तमस् here is the eighth
  member, the darkness of ignorance, and is translated; elsewhere tamas, as a quality, keeps its name.
- **2.6:** विश्व, the self in waking, is left as a name ("all"). The print has विराजः, which is taken as the subject,
  as सूत्रात्मा is in 2.7. विज्ञानात्मन् is "the self of understanding", चिदाभास "the semblance of consciousness",
  व्यावहारिक "the one of everyday dealings". कर्मभूः could also be "born of karma".
- **2.7:** सूत्रात्मन्, "the thread-self", is Hiranyagarbha, on whom everything is strung. तैजस, the self in dream, is
  left as a name ("made of light"). प्रातिभासिक is "the one of mere appearance".
- **2.8:** प्राज्ञ, the self in deep sleep, is left as a name ("the knowing one"). The print reads अविच्छिन्नः,
  "unbroken"; two of the editor's sources read अवच्छिन्नः, "bounded", and one reads विच्छिन्नः, "cut off", which
  change the sense. पारमार्थिक is "the one of highest reality".
- **2.9:** The three are Prajna, Vishva and Taijasa of 2.6 to 2.8. अव्यक्तलेशाज्ञान is taken as the not knowing that
  is a trace of the unmanifest.
- **2.10:** The simile and "as if born and dead" repeat 1.12.
- **2.11:** सार्वभौम is an emperor, ruler of the whole earth. The "inner house" (अन्तर्भवन) leads to the dream state
  of 2.12. जीव is "it" throughout.
- **2.12:** "The grasped and the grasper" are object and subject. The print reads संस्कारार्धप्रबोध, "half awakening";
  two of the editor's sources read संस्कारार्थप्रबोध, "awakening to the objects of the impressions". संस्कार is
  "impression", वासना "latent impression", नाडी "channel".
- **2.13:** चित्त is "thought". प्रपञ्च is "the spread-out world". विश्रान्त is read as "tired", matching श्रान्त in
  the second half; it can also mean "rested".
- **2.14:** The Sanskrit joins a masculine कम्पन् ("trembling") to the feminine मूर्च्छा ("fainting"); "(the living
  being)" is supplied from 2.13 to carry it.
- **2.15:** स्तम्ब is a tuft of grass, the lowest of living things.
- **2.16:** "Never" carries नैव. आवर्त is a whirlpool.
- **2.17:** Here the print has पृच्छति, "asks"; other sources read प्रयाति or गच्छति, "goes", and one has
  बन्धान्मोक्षम्, "liberation from bondage": by long service someone goes to liberation, which changes the sense.
- **2.18:** अध्यारोपापवाद is "false attribution and its removal"; अध्यारोप is a close neighbor of अध्यास,
  "superimposition", and is kept apart from it. बाध is "setting aside", by knowledge. प्रत्यञ्च् is "inward".
- **3.1:** महावाक्य stands inside a compound without number; the plural follows the four sayings given in 3.2.
- **3.2:** तत्त्वमसि and त्वं तदसि have the same sense with the words in another order; the second is varied in
  English only to show this. Two of the editor's sources leave out त्वं ब्रह्मासि, "You are Brahman".
- **3.3:** पद + वाच्य is what a word states, and लक्ष्य what it points to. परोक्ष्य (so printed, for पारोक्ष्य) is
  "indirectness": the Lord is known only at second hand. बोध is "awareness" here and not "awakening", since it is the
  ordinary consciousness of a person.
- **3.4:** एकान्तेन is "exclusively, with a single end"; "(by reasoning)" is supplied from the commentary (युक्तिभिः),
  and Adhyatma 2.33 defines reflection the same way. "In solitude" would rather be एकान्ते. वस्तु is "the reality".
  गोचर is "field", the range of a sense or a thought.
- **3.5:** वृत्ति is "movement (of thought)" here and "function" in chapters 1 and 2. संसार, the round of births,
  keeps its name. An amalaka fruit in the palm is the usual image for something seen plainly and whole. साक्षात्कार is
  "realization". ततः before योगवित्तमाः is "therefore"; it can also be "then".
- **3.6:** The list from earth to the unmanifest stands in the accusative beside the intransitive विलीयते, so the
  sentence does not close grammatically; "(all)" is supplied. The order reverses the creation in 1.4 to 1.6.
- **3.7:** कूटस्थ is "immovable", standing like a peak. प्रत्यगात्मन् is "the inward self".
- **3.8:** "Make the oneness" (ऐक्यं कुर्यात्) is to hold the two words as one in the mind. समाहित, "gathered in
  mind", is from the same root as समाधि.
- **3.9:** The sentence runs on into 3.10.
- **3.10:** The first half completes 3.9 and the second runs on into 3.11. प्रकाशयन्तम् is causative, "giving light".
  अव्यय is "undecaying", as in 3.12.
- **3.11:** The first words complete 3.10. कालसात्कृत, "given over to time", means dead. अदेहमुक्तत्व is taken as the
  same as विदेहमुक्ति, "liberation without the body". पद is "state" here and in 4.12, and "place" in परमं पदम्.
- **3.12:** The first three quarters are those of Katha 1.3.15 and carry the English they have there; the last quarter
  is this text's own. महत् is "the great" of 1.5. इति closes the chapter.
- **4.1:** ज्ञानिन् is "the knower". स्थिति is "way of abiding" here and "continuance" beside creation and
  dissolution.
- **4.2:** कुल is "family"; "generations" is supplied. "Freedom from pride and the rest" (अमानित्वादि) points to the
  list in Bhagavad Gita 13.7 to 13.11.
- **4.3:** The same verse as Katha 1.3.3, with the English it has there.
- **4.4:** The first half is the first half of Katha 1.3.4, with गोचारान् (so printed) for गोचरान्, and carries the
  words it has there: "senses", "objects of sense", "the ground they range over". Elsewhere in this text इन्द्रिय is
  "organ" (but "sense" in 4.5 too) and गोचर is "field". मनीषिणः is taken as the subject of आहुः; it could also be a
  genitive: "the hearts of a thoughtful person are moving sky-chariots".
- **4.5:** The first half is the second half of Katha 1.3.4, with महर्षयः for मनीषिणः. आत्मन् in this compound is the
  body, and इन्द्रिय is "sense", as in the Katha verse. साक्षात् is carried by "himself": in person, directly.
- **4.6:** प्रारब्धकर्म is "the karma that has begun to bear fruit". "(the knower)" is supplied from 4.1. The simile
  is of a slough that still keeps the snake's shape though the snake no longer takes it as itself.
- **4.7:** तीर्थ is "sacred ford", a place of pilgrimage. श्वपच, "dog-cooker", is a name for a person treated as
  outcaste; the line says that the place of death makes no difference. "(the knower)" is supplied from 4.1.
- **4.8:** तम् is masculine and is taken as the dead knower's body, left to the birds and animals of the directions
  (दिग्बलि). प्रव्रजन, "going forth", is leaving home as a renouncer. The second half follows the commentary: burial
  and the rest are to be done only for that person (पुंसः) for whom going forth has been declared, and never for
  another. "(This is) for" is supplied. Taken alone, the words could also be "Going forth is declared for a man, never
  for another."
- **4.9:** अशौच is the period of impurity after a death; पिण्ड is the rice ball offered to the dead; पार्वण is the
  rite for the dead on the days of the moon's change.
- **4.10:** श्राद्ध, the offering for the dead, keeps its name.
- **4.11:** यावच्चोपाधिपर्यन्तम् is "as long as the limiting adjunct lasts", that is, as long as one still takes
  oneself to be the body and mind.
- **4.12:** सोऽहमस्मि is "I am that one". The nominatives before it describe the "I" of the saying, which इति closes
  after the second सोऽहमस्मि. The subject of the last clause is not stated. विज्ञाने, ज्ञेये and परमात्मनि are taken
  together; विज्ञाने could also stand alone: "when understanding (has come) through knowledge". The commentary takes
  radiance, mind and intellect to stand for the three states of waking, dream and deep sleep, with all that ignorance
  makes, which then come to nothing.
- **4.13:** अमृत is "the deathless", here a drink set against milk. तत्त्व is "the real". पिण्ड is "the body" here and
  "rice ball" in 4.9.
- **4.14:** The last words परं सुखम् could also be the object of पश्येत्: "one should see the supreme happiness". अपि
  is "also".
- **4.15:** जीवात्मन् is "the living self". The verb भवेत् is carried once, for both halves.
- **4.16:** अखण्ड is "undivided". विद्वान् is "the one who knows".
- **4.17:** The first half is in the accusative with no verb; "(one reaches)" is supplied. पवित्र can also be
  "purifying".
- **4.18:** The print gives this verse no number; it stands between 17 and 19. बाह्यम् is taken as the object of
  पश्यति, and अभ्यन्तरनिश्चलात्मा as one compound. अन्तरात्मन् is "the inner self".
- **4.19:** The comparison is brief in the Sanskrit: space is already in every place, so no place of death is nearer
  or farther. Two sources read गतम् for गतः, which joins "dissolved" to space.
- **4.20:** घटाकाश, "the space in a jar", is one with all space once the jar is broken. निरालम्ब is "without support",
  resting on nothing else; it could also describe the one who goes. ज्ञानालोकं समन्ततः is also the end of Mandukya
  Karika 3.35.
- **4.21:** नरः is "a person". The verb अर्हन्ति is plural and has no stated subject; "(such practices)" is supplied.
- **4.22:** शास्त्र is "scripture", any body of teaching.
- **4.23:** अक्षरतन्मात्रः is "the imperishable alone" (तन्मात्र in its plain sense, "only that", and not the subtle
  element of chapter 1). अक्षर can also be "syllable". उपास्यताम् is "let it be meditated on".
- **4.24:** "(go on)" is supplied; the Sanskrit has only the list and the limit यावत्. जप is "murmured prayer".
- **4.25:** The words stand crosswise, as in the Sanskrit: 4.26 says that "Mine" binds and "Not mine" frees. नियतम् is
  "steadily"; it can also be "certainly". The saying lacks अस्मि here, and "am" is needed in English.
- **4.26:** उन्मनीभाव is "the state beyond mind". जन्तु is "creature". "At all" carries नैव. "(the thought)" is
  supplied for इति, which marks the words as quoted. The second half is close to Mandukya Karika 3.31, which has
  अमनीभावे, "no-mind".
- **4.27:** पद is "place", as in 4.30 and 4.31; it can also be "state" or "step". याति with उन्मनीभावः as subject is
  taken as "comes". परम is "highest" and पर "supreme". The first half is the second half of Amritabindu 4, which has
  उन्मनीभावम्: there the mind goes to that state.
- **4.28:** "In every such place" carries the doubled तत्रतत्र. The two images are of useless labor: blows at empty
  space, and pounding husks that hold no grain. समवस्थितम् is taken as "abiding alike"; it could also be only "firmly
  abiding".
- **4.29:** The first three sentences are also in Mudgala 4.10, with the same English. ब्रह्मपूत is "purified by
  Brahma", since it stands in a list of gods; "by Brahman" is also possible. प्रणव is the syllable Om. "Ten before and
  ten after" are generations of the family. पङ्क्तिपावन is one whose presence makes a row of diners pure. गुरुतल्प,
  "the teacher's bed", is adultery with the teacher's wife.
- **4.30:** Rigveda 1.22.20; the same verse as Skanda 14, with the English it has there. पद is "place", as in 4.27; it
  is also Vishnu's "step". सूरयः is "the wise".
- **4.31:** Rigveda 1.22.21; also in Skanda 15, with the English it has there. विप्र is "inspired" here, in its older
  sense, and not "Brahmin". समिन्धते is "kindle".
- **4.32:** ॐ सत्यम् has no verb; it could also be read "Om is the truth".

Places marked as uncertain:

- 1.7: गोलकस्थूलशरीराणि may be globe-shaped gross bodies or gross bodies with the seats of the senses; the first, more
  literal, was chosen. सूक्ष्मतन्मात्राणि भूतानि was taken as elements that are still subtle elements, and स्वेस्वेतर
  as स्वस्वेतर.
- 2.3: the functions of the inner instrument and their objects are both five but do not match in order; the print's
  order was kept. मृत्युकाः was taken as Death and Ka, fourteen lords in all; with -क as an empty suffix there would
  be thirteen.
- 2.6: विराजः is irregular as a subject; it was taken as the nominative, parallel to सूत्रात्मा in 2.7. कर्मभूः may be
  the ground of karma or born of karma.
- 2.8: अविच्छिन्नः (print, unbroken) against the variants अवच्छिन्नः (bounded) and विच्छिन्नः (cut off); the print was
  translated.
- 2.14: the masculine कम्पन् has no noun; the living being was supplied.
- 3.6: the accusatives from भूमिम् to अव्यक्तम् have no closing verb beside the intransitive विलीयते; (all) was
  supplied.
- 4.4: मनीषिणः may be the subject (the thoughtful call) or a genitive (the hearts of a thoughtful person); the subject
  was chosen.
- 4.5: आत्मेन्द्रियमनोयुक्तम् has no noun of its own; it was taken as what is yoked to body, senses and mind.
- 4.8: पुंसः प्रव्रजनं प्रोक्तं नेतराय कदाचन is terse; it is read with the commentary as a rule on whose body is
  treated so, and not as a rule on who may go forth.
- 4.12: the run of locatives and the unstated subject of भवति; विज्ञाने was taken with परमात्मनि, and (one) supplied.
- 4.17: the first half has no verb; (one reaches) was supplied.
- 4.18: the print gives no verse number; स बाह्यमभ्यन्तरनिश्चलात्मा was taken as the outer (object) and motionless
  within (the self).
- 4.19: the comparison with space is incomplete in the Sanskrit; it was left brief.
- 4.23: अक्षरतन्मात्रः was taken as the imperishable alone; the imperishable could also be the syllable (Om).

## Corrections log

- **2026-12-23, ingest.** Two readers transcribed the 74 passages from the page images of the 1921 Adyar print, each
  without seeing the other's work. The script comparison found no difference in any passage.
- **2026-12-23, witness.** The 1925 Nirnaya Sagar print was read twice independently from its page images and compared
  by script: 21 passages differ in words (listed under Verification) and the rest only in spelling, sandhi, word
  division and dandas. The two transcriptions of the witness differed at two letters, both looked at again on the
  enlarged page image: in 2.3 the witness reads चतुर्वक्त्रः (the conjunct has three strokes left of the stem), and in
  4.9 it reads पिण्डं (a ड with an ink-filled bowl, not ढ). Both agree with the base.
- **2026-12-23, meanings and registration.** English lines written; the text registered as unreleased in the `reading`
  layer.
- **2026-12-24, fresh review.** A reviewer who had not seen the drafting read every passage and this file against the
  Sanskrit. English lines changed: 1.4, 1.6, 1.8, 2.3, 2.7, 3.3, 3.8, 3.10, 4.4, 4.5, 4.6, 4.12, 4.25, 4.26, 4.28,
  4.29, 4.30, 4.31, and the introduction. Notes changed: 1.6, 2.3, 3.10, 4.4, 4.5, 4.12, 4.20, 4.25, 4.26, 4.27, 4.28,
  4.29, 4.30, 4.31. Caution leads added: 1.1, 2.11, 2.17, 4.6, 4.25, 4.26. Statuses changed: none; the counts stay 53
  and 21. The terms list and the sentences on words shared with other stored texts were brought up to date. No
  Sanskrit was changed.
- **2026-12-27, English of one line.** "Hundreds of thousands of times" in 4.29, since शतसहस्राणि is plural. Changed
  together with Atharvashiras 68 and Maha 6.83, which have the same words.
- **2026-12-27, outside reading.** An outside reader wrote out a meaning of every passage from the Sanskrit and
  compared it with ours. A fresh reader checked each point against the Sanskrit and the commentary printed with the
  base text. The sense changed in 3.4 (single-mindedly, by reasoning) and 4.8 (for the person for whom going forth is
  declared). English changed as well in 1.3 and 2.3. The caution lead for 4.8 follows its new line. No Sanskrit letter
  and no status changed.

## Not yet done

- **Stage 4:** Index A, Index B, the do-not-use list, MAP rows and caution lines. Caution leads from the translator,
  for whoever writes that list:
  - **1.1:** Never quote to someone mistreated or exploited by a teacher: "after twelve years of serving him" would be
    used to demand service.
  - **1.12:** Never quote to someone in distress over a birth, an illness or a death: "as if born and dead" belongs to
    a teaching on the self and would sound like a denial of their loss.
  - **2.2:** Never quote to someone ashamed of their body or ill in body: it calls the body "the home of many faults"
    as part of an analysis, not as a judgment on anyone.
  - **2.10:** Never quote to someone in distress over a birth, an illness or a death: "as if born and dead" belongs to
    a teaching on the self and would sound like a denial of their loss.
  - **2.11:** Never quote to someone bereaved, ill or suffering: "it alone enjoys the fruit earned by karma" would
    sound as if they, or the person they lost, were to blame.
  - **2.14:** Never quote to someone who faints or has seizures, or to those caring for them: "like death" would
    frighten and is not medical knowledge.
  - **2.15:** Never quote to someone who is dying, bereaved or thinking of ending their life: it speaks of the fear of
    death and of casting off the body.
  - **2.16:** Never quote to someone who is dying, bereaved or thinking of ending their life: it ties the dead
    person's onward path to their past karma and says there is no rest.
  - **2.17:** Never quote to someone mistreated or exploited by a teacher: "by long service" would be used to demand
    obedience.
  - **3.8:** Never quote to tell anyone that this practice is closed to them by birth: the line names the Brahmin, and
    it has been used to shut others out.
  - **3.11:** Never quote to someone who is dying, bereaved or thinking of ending their life: it speaks of leaving the
    body as entry into liberation, and only for one already liberated while living.
  - **4.2:** Never quote to a grieving family as a promise about their dead, or to press anyone toward religious life
    for their family's sake.
  - **4.6:** Never quote to someone who has lost their home: "has no home" is said in praise of the liberated knower
    and would hurt them.
  - **4.7:** Never quote to someone who is dying, bereaved or thinking of ending their life: it speaks of giving up
    the body as the way to aloneness. Never quote it to or about anyone by caste: श्वपच is an insulting caste name.
  - **4.8:** Never quote to the bereaved or as advice on how to treat a body. Never quote it to a woman to say that
    renunciation is closed to her: the verse speaks of whose body is treated so, and says nothing on who may go forth.
  - **4.9:** Never quote to a grieving family who are performing, or were unable to perform, the rites for their dead:
    it speaks only of a renouncer who has become Brahman.
  - **4.10:** Never quote to a grieving family or near a cremation: it speaks only of the knower, and its image of
    burning would hurt.
  - **4.11:** Never quote to someone mistreated or exploited by a teacher or a teacher's family: it would be used to
    demand obedience.
  - **4.13:** Never quote to someone neglecting duties, treatment or people who depend on them, or to belittle
    another's study of the Vedas: "nothing to be done" is said only of the satisfied knower.
  - **4.19:** Never quote to someone who is dying, bereaved or thinking of ending their life: "by whatever death" is
    said of the knower only and must never sound like leave to die.
  - **4.23:** Never quote to someone facing a serious illness or a recent death: "life is unsteady" is a spur to a
    seeker and would hurt them. Never quote it to belittle someone's study: "leaving the nets of the scriptures" is
    said to a seeker who is to meditate on the truth.
  - **4.24:** Never quote to mock someone's rites or pilgrimage.
  - **4.25:** Never quote to someone grieving a person, or who has lost a home or property: it makes "Mine" the word
    of bondage and would sound as if their attachment were the fault.
  - **4.26:** Never quote to someone grieving a person, or who has lost a home or property: "With (the thought) Mine a
    creature is bound" would sound as if their attachment were the fault.
  - **4.28:** Never quote to someone who is hungry or poor, or to tell a person of another path that they cannot be
    liberated.
  - **4.29:** Never quote to someone guilty of or harmed by violence, theft, drink or sexual wrong: it would sound as
    if reciting a text wipes the harm away. Never quote it to the anxious or grieving as a promise of reward.
- **Meanings against a public-domain translation**, as was done for the Prashna.
- **Confirm the base print** (Rajesh Namase to decide): the choice of the 1921 Adyar print as the base for this text
  is ours.
