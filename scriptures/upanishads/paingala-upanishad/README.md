# Paingala Upanishad: the whole text

The *Paingala Upanishad*: 74 passages in four adhyayas, prose and verse mixed, all stored in one file, [`paingala.md`](paingala.md).

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-23, on the instruction to add every Upanishad to the
reading section (Rajesh Namase, 2026-12-22, GitHub issue #114). The base is the 1921 Adyar print; that choice is ours,
made for this text on 2026-12-23 (see Edition and conventions), and is
confirmed (Rajesh Namase, 2027-01-02). Stage 3 (meanings) done
2026-12-23: every passage has our one-line English (see Meanings below). Stage 4 (indexes and caution lines) done 2026-12-29; no MAP row is added, and MAP candidates are
listed below. Stage 5 (a fresh-context review) done 2026-12-24. The introduction below is approved after cross review (see the Corrections log). The text is registered
in `docs/texts.json` with `released: false`.

**Name.** Both prints head the text पैङ्गलोपनिषत्, so the registry's Devanagari title is पैङ्गलोपनिषत्. The 1925 print
adds ॥ ६२ ॥, its number in that book, and closes the text इति पैङ्गलोपनिषत्समाप्ता. The Adyar print has no closing
line that names the text, which ends with इत्युपनिषत् inside 4.32; the closing line of the commentary counts it number
59.

**Layer.** Registered in the `reading` layer, so no passage is offered as guidance until a passage is chosen for the
Guide with a `Guide: yes` line.

## Introduction (approved after cross review; Rajesh Namase, 2026-12-29)

> The Paingala Upanishad is a dialogue in which Yajnavalkya teaches Paingala what the self is and how the knower lives (1.1, 4.1). Paingala comes to Yajnavalkya and, after twelve years of serving him, asks to be taught the aloneness that
> is the highest secret (1.1). The first adhyaya (chapter) begins with being alone, which is Brahman (1.2), and
> describes the unfolding of the world from root nature through the covering, projecting and gross powers and
> the five elements, until the Lord enters the individual body and, deluded by maya (the power that makes the world appear), becomes a living being
> (1.3 to 1.12).
>
> The second adhyaya explains the gross, subtle and causal bodies and the five sheaths (2.2 to 2.4), the city
> of eight (2.5), and Vishva, Taijasa and Prajna, who identify with waking, dream and deep sleep (2.6 to
> 2.10). Then come the five states: waking, dream, deep sleep, fainting and death (2.11 to 2.15), the living
> being taking another body (2.16), the wish for liberation arising at the end of many births (2.17), and
> inquiry as the way out of bondage (2.18).
>
> The third adhyaya takes up the great sayings and what the words That and You state (3.1 to 3.3), hearing,
> reflection, deep meditation and samadhi (deep stillness of thought) (3.4), and liberation while living (3.5). It then dissolves the
> elements and the bodies back into the highest self (3.6 to 3.8), meditates on the self the size of a thumb,
> like a lamp inside a jar (3.9, 3.10), and ends with liberation without the body and what alone remains
> (3.11, 3.12).
>
> The fourth adhyaya describes the knower: Paingala asks about the knower's work and way of abiding (4.1), the
> chariot is told (4.3 to 4.5), life goes on while begun karma (action and its fruit) lasts (4.6), and the knower's death needs no
> impurity, fire rite, rice ball or shraddha (the rite for the dead) (4.7 to 4.10). Serving the teacher (4.11), nothing to be done for
> the yogi satisfied with knowledge (4.13), and the oneness of the living self and the highest self, as water
> poured into water (4.15), follow. Meditation is set above thousands of years of discipline (4.21); the end of the scriptures is not reached even in a thousand years, so the truth is to be meditated on (4.22, 4.23); rites and journeys go on until one finds the real (4.24); the thought
> "Mine" binds and the thought "Not mine" frees (4.25, 4.26). The close gives the fruits of daily study (4.29)
> and two verses on Vishnu's highest place (4.30, 4.31). It says the knower goes to aloneness whether the body is given up at a sacred ford or in the house of a dog-cooker, an insulting caste name (4.7), and promises that daily study purifies a person by fire, air and sun, and of killing a Brahmin, drinking liquor, stealing gold and going to the teacher's bed (4.29); studying a text does not purify a person in that way or wipe away harm done, and that promise is not true. It says that a knower of Brahman carries a hundred and one generations of the family across (4.2); we do not promise that.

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
- **A third reading, letters only** (2027-01-02). A fresh reader copied all 74 passages again from the enlarged page
  images, told to write the misprints too, and a script compared every letter with the stored text. Every passage was
  read. No letter changed. In भुङ्क्ते, 2.13, ink fills the small gap in the top line of the भ, so that it looks like
  म; this reader wrote it so. The width of the letter and a notch in its upper edge show भ, as in 2.11 and 2.12.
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
  न्त्न, क्र and ह्य), nor does the single sign for द्व्य in 2.11 and 2.12, which looks like द्द्य; in 4.6 द्व्य is
  set in two pieces. Both readers give them by the value they have throughout the book, as in यन्त्र, चतुर्वक्त्रः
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

## How to use a line

0. **Only where the audience shares the tradition** (Rajesh Namase, 2026-11-09). The Paingala teaches how the
   living being arises and how the knower lives, and it rests on the Upanishads' own belief about karma,
   rebirth and liberation; in a mixed-faith thread, use the references in `../../../sayings/` instead.
1. Pick a line from Index A for a group, or from Index B for your own decisions; open
   [`paingala.md`](paingala.md), copy the Sanskrit exactly, and give the reference and our meaning in the same
   message. Quote only the line the row gives, unless the row says otherwise.
2. Format: `Paingala 4.15: "यथा जले जलं क्षिप्तं क्षीरे क्षीरं घृते घृतम्" (as water poured into water, milk
   into milk, ghee into ghee).`
3. Hard lines apply: a line supports the point and never labels a person. Twelve years of serving the teacher
   (1.1) and long service (2.17, 4.11) are never a demand for obedience from someone mistreated or exploited
   by a teacher. The knower's death and the rites not needed (4.7 to 4.10) speak only of a renouncer who has
   become Brahman, never of a family's dead; 4.7 also carries an insulting caste name.
4. Never hand "Mine" binds and "Not mine" frees (4.25, 4.26) to someone grieving a person or a home, as if
   their attachment were the fault, and never hand the fruits of study (4.29) to someone guilty of or harmed
   by violence, theft, drink or sexual wrong, as if reciting a text wiped the harm away.

## Index A: for groups (each passage witness-checked or better; meanings are ours)

| Situation in a thread | Passage | Line to quote | Our meaning |
|---|---|---|---|
| Tired from roaming, the bird folds its wings toward its nest | **2.13** | भ्रमविश्रान्तशकुनिः पक्षौ संहृत्य नीडाभिमुखं यथा गच्छति | The state that has thought as its one instrument is deep sleep. As a bird, tired from roaming, folds its wings and goes toward its nest, so the living being too, tired from its dealings in the spread-out world of waking and dream, enters not knowing and enjoys its own bliss. Quote these words only; the passage defines deep sleep, in which the living being enters not knowing and enjoys its own bliss. An image for rest, never advice about sleep and never a word to someone who is ill or grieving. |
| Hearing, reflection, deep meditation and samadhi defined | **3.4** | ध्यातृध्याने विहाय निवातस्थितदीपवद्ध्येयैकगोचरं चित्तं समाधिर्भवति | Inquiry into the meaning of the sayings You are that and I am Brahman is hearing. Dwelling single-mindedly (by reasoning) on the meaning that was heard is reflection. Setting thought in one unbroken stream on the reality, the meaning that hearing and reflection have freed from doubt, is deep meditation. Thought that has left aside the meditator and the meditating, and has the object of meditation as its only field, like a lamp standing in a windless place, is samadhi. Quote the closing words only; the passage first defines hearing, reflection and deep meditation. Samadhi here is thought like a lamp in a windless place. |
| Know the self as the rider, the body as the chariot | **4.3** | आत्मानं रथिनं विद्धि शरीरं रथमेव तु | Know the self as the rider in the chariot and the body as the chariot; know the intellect as the charioteer and the mind as the reins. Quote the first line only; the second line knows the intellect as the charioteer and the mind as the reins. |
| Water into water, milk into milk, ghee into ghee | **4.15** | यथा जले जलं क्षिप्तं क्षीरे क्षीरं घृते घृतम् | As water poured into water, milk into milk, ghee into ghee is without difference, so it would be with the living self and the highest self. Quote the first line only; the second line says so it would be with the living self and the highest self. |

## Index B: personal counsel (for one's own decisions; not for quoting at a person)

| Situation | Passage | Line | Our meaning |
|---|---|---|---|
| Bondage from lack of inquiry, liberation from inquiry | **2.18** | अविचारकृतो बन्धो विचारान्मोक्षो भवति | Bondage is made by lack of inquiry; from inquiry comes liberation. Therefore one should always inquire. Through false attribution and its removal, one's own nature can be made certain. Therefore one should always inquire into the world, the living being and the highest self. When the state of being a living being and the state of being a world are set aside, Brahman alone remains, not different from the inward (self). Quote these words only, for oneself; the passage goes on to say one should always inquire into the world, the living being and the highest self. Never to call another person bound for not inquiring. |
| I alone am the supreme, the all | **4.14** | अहमेव परं सर्वमिति पश्येत् परं सुखम् | Having made the heart stainless, and having also thought on what is free from ill, one should see: I alone am the supreme, the all. (That is) the supreme happiness. Quote the second line only, for oneself; the first line makes the heart stainless and thinks on what is free from ill. Never to someone in mania or who believes they are God. |
| Even a thousand years does not reach the end of the scriptures | **4.22** | अपि वर्षसहस्रायुः शास्त्रान्तं नाधिगच्छति | This is knowledge, this is to be known: one wishes to know all of that. Even one with a life of a thousand years does not reach the end of the scriptures. Quote the second line only, for oneself; the first line wishes to know all of what is knowledge and what is to be known. Never to belittle study or to leave it. |

## Do not use in groups

These passages stay readable in the Reading Room. Each one below carries its "Do not use in groups" line in
its block, with its row in `docs/caution-labels.tsv`; the text's `reading` layer also keeps every passage out
of guidance until a passage is given a `Guide: yes` line. The whole text speaks from within one faith; rule 0
above covers that, so it is not listed as a reason here. The reasons are the caution leads that stood under
"Not yet done", each tested against its passage; no lead was dropped. Cautions for 3.2, 4.12 and 4.14
were added on review (2026-12-29), and for 2.3 on 2026-12-31.

| Passages | Why |
|---|---|
| 1.1 | Never quote to someone mistreated or exploited by a teacher: "after twelve years of serving him" would be used to demand service. Never guidance |
| 1.12 | Never quote to someone in distress over a birth, an illness or a death: "as if born and dead" belongs to a teaching on the self and would sound like a denial of their loss. Never guidance |
| 2.2 | Never quote to someone ashamed of their body or ill in body: it calls the body "the home of many faults" as part of an analysis, not as a judgment on anyone. Never guidance |
| 2.3 | Never quote to a child or in mixed company without need: it names the anus and the genitals. Never guidance |
| 2.10 | Never quote to someone in distress over a birth, an illness or a death: "as if born and dead" belongs to a teaching on the self and would sound like a denial of their loss. Never guidance |
| 2.11 | Never quote to someone bereaved, ill or suffering: "it alone enjoys the fruit earned by karma" would sound as if they, or the person they lost, were to blame. Never guidance |
| 2.14 | Never quote to someone who faints or has seizures, or to those caring for them: fainting "like death" would frighten and is not medical knowledge. Never guidance |
| 2.15 | Never quote to someone who is dying, bereaved or thinking of ending their life: it speaks of the fear of death and of casting off the body. Never guidance |
| 2.16 | Never quote to someone who is dying, bereaved or thinking of ending their life: it ties the dead person's onward path to their past karma and says there is no rest. Never guidance |
| 2.17 | Never quote to someone mistreated or exploited by a teacher: "by long service" would be used to demand obedience. Never guidance |
| 3.2 | Never quote to someone in mania or psychosis, or who believes they are God: it is said of the self in everyone. Never guidance |
| 3.8 | Never quote to tell anyone that this practice is closed to them by birth: the line names the Brahmin, and it has been used to shut others out. Never guidance |
| 3.11 | Never quote to someone who is dying, bereaved or thinking of ending their life: it speaks of leaving the body as entry into liberation, and only for one already liberated while living. Never guidance |
| 4.2 | Never quote to a grieving family as a promise about their dead, or to press anyone toward religious life for their family's sake: it speaks of carrying generations of the family across. We do not promise that. Never guidance |
| 4.6 | Never quote to someone who has lost their home: "has no home" is said in praise of the liberated knower and would hurt them. Never guidance |
| 4.7 | Never quote to someone who is dying, bereaved or thinking of ending their life: it speaks of giving up the body as the way to aloneness. Never quote it to or about anyone by caste: श्वपच is an insulting caste name. Never guidance |
| 4.8 | Never quote to the bereaved or as advice on how to treat a body. Never quote it to a woman to say that renunciation is closed to her: the verse speaks of whose body is treated so, and says nothing on who may go forth. Never guidance |
| 4.9 | Never quote to a grieving family who are performing, or were unable to perform, the rites for their dead: it speaks only of a renouncer who has become Brahman. Never guidance |
| 4.10 | Never quote to a grieving family or near a cremation: it speaks only of the knower, and its image of burning would hurt. Never guidance |
| 4.11 | Never quote to someone mistreated or exploited by a teacher or a teacher's family: serving the teacher, and the teacher's wife and sons as the teacher, would be used to demand obedience. Never guidance |
| 4.12 | Never quote to someone in mania or psychosis, or who believes they are God: it is said of the self in everyone. Never guidance |
| 4.13 | Never quote to someone neglecting duties, treatment or people who depend on them, or to belittle another's study of the Vedas: "nothing at all to be done" is said only of the satisfied knower. Never guidance |
| 4.14 | Never quote to someone in mania or psychosis, or who believes they are God: it is said of the self in everyone. Private counsel only. Never guidance |
| 4.19 | Never quote to someone who is dying, bereaved or thinking of ending their life: "by whatever death" is said of the knower only and must never sound like leave to die. Never guidance |
| 4.23 | Never quote to someone facing a serious illness or a recent death: "life, too, is unsteady" is a spur to a seeker and would hurt them. Never quote it to belittle someone's study: "leaving the nets of the scriptures" is said to a seeker who is to meditate on the truth. Never guidance |
| 4.24 | Never quote to mock someone's rites or pilgrimage: endless rites, purity, murmured prayer, sacrifice and journeys to the sacred fords go on as long as one does not find the real. Never guidance |
| 4.25 | Never quote to someone grieving a person, or who has lost a home or property: it makes "Mine" the word of bondage and would sound as if their attachment were the fault. Never quote to someone in mania or psychosis, or who believes they are God: it is said of the self in everyone. Never guidance |
| 4.26 | Never quote to someone grieving a person, or who has lost a home or property: "With (the thought) Mine a creature is bound" would sound as if their attachment were the fault. Never guidance |
| 4.28 | Never quote to someone who is hungry or poor, or to tell a person of another path that they cannot be liberated: it speaks of striking space with fists and pounding husks, tormented by hunger. Never quote to someone in mania or psychosis, or who believes they are God: it is said of the self in everyone. Never guidance |
| 4.29 | Never quote to someone guilty of or harmed by violence, theft, drink or sexual wrong: it would sound as if reciting a text wipes the harm away. Never quote it to the anxious or grieving as a promise of reward. Studying a text does not purify a person by fire, air or sun and does not wipe away harm done; that promise is not true. Never guidance |

No caution lead was dropped: each lead under "Not yet done" was tested against its passage and held. The rest
of the text carries no caution.

**MAP candidates.** No MAP row is added at stage 4. Candidates for a later row, each from Index A above: 2.13,
the bird folding its wings, for rest after roaming; 3.4, samadhi like a lamp in a windless place; 4.3, the
self as rider and the body as chariot; 4.15, water into water, for the oneness of the living and highest self.

**Guide lines.** None is added or proposed; choosing them is for Rajesh Namase.

## Corrections log

- **2027-01-02, letters read a third time.** All 74 passages were copied again from the page images by a fresh reader
  and compared by script (see Edition and conventions). No letter, English line or status changed.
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

- **2026-12-29, stage 4.** Added: How to use a line, Index A (4 passages), Index B (3), the do-not-use list,
  MAP candidates in this README with no MAP row added, and a caution line in the block of 26 passages, with
  their rows in `docs/caution-labels.tsv`. No caution lead was dropped after testing against the passage. The
  draft introduction was reviewed sentence by sentence and rewritten; it is still a draft waiting for
  approval. In `docs/texts.json` the unit is set to `parts`, since the text is held in one file. No Sanskrit
  or status was changed; the one English punctuation change in 3.4 is fresh main f34d8be, verified 2026-12-29
  and carried in.
- **2026-12-31, later review of stage 4.** Caution line added for 2.3 (it names organs) and completed for 4.25
  and 4.28 ("I am Brahman"), in the verse file, the do-not-use list and `docs/caution-labels.tsv`. The draft
  introduction now names the wrongs that 4.29 says study purifies. 30 passages carry a caution line: the 26 of the
  entry above, 3.2, 4.12 and 4.14 added on its review, and 2.3. No Sanskrit, English line or status was changed.
- **2027-01-02, introduction approved.** Readers who did not write it checked the introduction against the passages
  (2026-12-30 and 2026-12-31) and their corrections are in, so it stands approved (Rajesh Namase, 2026-12-29: an
  introduction is reviewed by a second reader and then approved). No text changed.
- **2027-01-02, base print.** Rajesh Namase, 2027-01-02, confirmed the base print.

## Not yet done

- **Meanings against a public-domain translation**, as was done for the Prashna.
- **Release and cover:** `released` stays false in `docs/texts.json`; no cover painted (`cover: null`).
