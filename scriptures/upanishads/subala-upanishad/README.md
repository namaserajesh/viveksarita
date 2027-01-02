# Subala Upanishad: the whole text

The *Subala Upanishad*: 67 passages in sixteen khandas, prose with a few verses, all stored in one file, [`subala.md`](subala.md).

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-24, on the instruction to add every Upanishad to the
reading section (Rajesh Namase, 2026-12-22, GitHub issue #114). The base is the 1921 Adyar print; that choice is ours,
made for this text on 2026-12-24 (see Edition and conventions), and is
confirmed (Rajesh Namase, 2027-01-02). Stage 3 (meanings) done
2026-12-24: every passage has our one-line English (see Meanings below). Stage 4 (indexes and caution lines) done 2026-12-29; no MAP row is added, and MAP candidates are
listed below. Stage 5 (a fresh-context review) done 2026-12-24. The introduction below is approved after cross review (see the Corrections log). The text is registered
in `docs/texts.json` with `released: false`.

**Name.** Both prints head the text सुबालोपनिषत्, so the registry's Devanagari title is सुबालोपनिषत्. The 1925 print
adds ॥ ३२ ॥, its number in that book, and closes the text इति सुबालोपनिषत्समाप्ता. The Adyar print has no closing line
that names the text, only the closing line of the last khanda, इति षोडशः खण्डः; the closing line of the commentary
counts it number 30. In 16.1 the text calls itself सौबालबीजब्रह्मोपनिषत्, the "Upanishad of Brahman, which has
Subala's (question) as its seed".

**Layer.** Registered in the `reading` layer, so no passage is offered as guidance until a passage is chosen for the
Guide with a `Guide: yes` line.

## Introduction (approved after cross review; Rajesh Namase, 2026-12-29)

> The Subala Upanishad is a teaching in sixteen khandas (sections) that answers questions about what was there at first, the self in the body, and who may be taught (1.1, 16.1). What was there then? Neither being, nor non being, nor
> being and non being together (1.1). From that come darkness, the source of the elements, space, air, fire,
> water and earth, and an egg holding the heavenly person with a thousand heads (1.2, 1.3), who creates death, whom Brahma fears (1.4, 1.5); the classes come from mouth, arms, thighs and feet (1.6), and all beings follow (2.1 to 2.3); at the end all is burned
> and sinks back, darkness becoming one in the highest god (2.4).
>
> The self is then described by what it is not, and the wise who know it so do not grieve (3.1, 3.2), with the
> means of winning it: truth, giving, discipline with fasting, chastity, turning away and abstaining (3.3). Next come the
> heart with its ten openings, its channels, dream and deep sleep (4.1 to 4.4), and the one self that moves in
> sight, hearing, nose, tongue, skin, mind, intellect, ego, thinking mind, speech, hands, feet and the organs
> of excretion and generation (5.1 to 5.14), the knower and lord of all, the inner ruler (5.15). That one is
> Narayana, in every sense and what it grasps (6.1 to 6.7), the inner self of all beings, whose body is earth,
> waters, fire, air, space, mind, intellect, ego, thinking mind, the unmanifest, the imperishable and death
> (7.1), with a line of teachers after it (7.2), and pure within the body (8.1).
>
> Raikva asks in what all go to rest, and hears the chains through sense, object, god, channel and breath to
> the seedless, which the knower becomes (9.1 to 9.16); he asks in what the worlds are woven, warp and weft,
> and hears: in the self, in Brahman, like gems on a cord (10.1, 10.2). The last khandas (sections) speak of the way out
> at death, breaking through skull, earth, water, fire, air, space, mind and death itself (11.1), food cooked
> again and again and eaten unasked (12.1), a childlike, unshaken life, like a tree, a stone and space even
> when cut (13.1), the heart of all smells, tastes, forms, touches, sounds and living things (13.2), food and
> eater in a chain up to death (14.1), the burning of everything, right and wrong included (15.1), and who may
> be taught (16.1). Its picture of the heart with ten openings and channels of colored blood (4.1 to 4.4) is an old picture of the body and is not true of the real heart, and its rule for one who lives on unasked food says to eat even food kept overnight (12.1); food kept overnight can be unsafe, and the rule does not make it safe. It has the Brahmin come from the mouth and the Shudra from the feet (1.6), and derives the Nishadas, a real people, from the lower breath (2.1); no one is higher or lower by birth, and that ranking is not true.

## Numbering

By khanda and passage (`Subala 9.15`): the Adyar print starts its numbers again in each of the sixteen khandas. It
prints no title above a khanda; the names stand in the closing lines (इति प्रथमः खण्डः and so on) and in the running
heads. It sets no number after 5.6, only a double danda at the foot of the page; the next passage is ॥ ७ ॥, and 5.6 is
numbered by its place. The khandas are of very uneven length: the fifth has 15 passages and the ninth 16, while six
khandas have only one. The 1925 Nirnaya Sagar print marks the same sixteen khandas, each by its closing line, but sets
no numbers inside them, so it gives no number for a passage.

## Edition and conventions

- **Base:** the text as printed in the 1921 Adyar print (below), the Upanishad's text set in larger type above the
  commentary, printed pp. 460 to 471, 473 to 476, 478 to 493, 495, 496 and 498 to 501. It is chosen as the base
  because it numbers every passage of the sixteen khandas except 5.6, while the 1925 Nirnaya Sagar print marks only
  the khandas and has no numbers inside them.
- **The scan.** Read from archive.org `wg1243`, leaves n491 to n505, n507 to n522, n524, n525 and n527 to n530 (leaf =
  printed page plus 31 up to printed p. 471 and plus 29 from printed p. 474 on). Both readers opened the title page
  first. That scan lacks printed p. 473 of this text, read in a second scan of the same print, archive.org
  `dli.ernet.326036`, leaf n507, and each Check line that rests on it says so.
- **Two reads.** Every passage was read from the page images twice, independently (2026-12-24), by two readers working
  separately, neither opening the other's transcription, the repository or an e-text. Compared by script, the two
  reads match on every letter and mark of all 67 passages but one, looked at again on the enlarged page image: in 9.3
  one reader keyed बिज्ञान and the other विज्ञान, and विज्ञान is stored, where ink partly fills the bowl of the व.
- **A third reading, letters only** (2027-01-02). A fresh reader copied all 67 passages again from the enlarged page
  images, told to write the misprints too, and a script compared every letter with the stored text. Every passage was
  read, printed p. 473 (5.1 to 5.6) in the second scan named above. The reading agrees with the stored text on every
  letter, but for the words the print sets in square brackets, which are not stored, and for विज्ञान in 9.3, whose
  first letter is half filled with ink and is settled on its Check line.
- **No mark is supplied and no letter corrected from the witness.** The stored text is the base print's throughout.
- **Spelling, sandhi and word division follow the print.** Differences of that kind in the witness are not listed; a
  Check line names every reading that differs in words.
- **Line breaks** follow the print. A hyphen at a line end is the print's.
- **Marks:** each passage ends ॥ N ॥ in Devanagari digits, as the library writes them; the print's dandas inside a
  passage are kept.
- **Not stored:** the peace chant, given by its first words only (पूर्णमदः—इति शान्तिः), the closing lines of the
  sixteen khandas (इति प्रथमः खण्डः and so on), the editor's topic headings, among them the ten larger ones that group
  the khandas (प्रथमानुशासनम् to दशमानुशासनम्), the letters set in square brackets, the footnotes of variant readings,
  and Upanishad Brahmayogin's commentary with its closing lines.
- **Refrains cut short by the print:** in 5.3 to 5.13 the print sets three dots after यो नाड्यां and resumes at
  नन्तम्, and in 9.3 to 9.14 it closes with तद . . . होवाच. The dots are the print's own and are stored; the missing
  words are not supplied. The full wording stands in 5.1, 5.2 and 5.14 and in 9.1 and 9.2; 9.14 has the closing words
  down to निर्बीजमेवाप्येति and then the shortened form too. The 1925 print shortens the same passages with a small
  circle.
- **Readings that look odd, kept as printed:** सोऽयमात्या in 8.1, where the commentary and the 1925 print have
  सोऽयमात्मा; प्रपच्छ in 10.1, where 9.1, 11.1 and 15.1 have पप्रच्छ; इत्यतेन्निर्वाणानुशासनमिति in 16.1, where the
  commentary and the 1925 print begin with इत्येतन्; काशस्तस्मिन् after मध्ये in 11.1, where a footnote gives मध्ये
  आकाशः and the 1925 print has कोशस्तस्मिन्; and महतीं च लोकं in 15.1, where the 1925 print has महतां. Both readers
  saw the same letters in all five.
- **Square brackets:** the print sets वनं[मग्नं] in 4.4 and अपुनर्भवा[व]या in 11.1. The brackets are the print's own
  suggestions and are not stored; the stored text has वनं and अपुनर्भवाया, and the 1925 print has वनं and अपुनर्भवया.
- **Worn type in the scan:** the inner bar of ब and of ष is often faint, so that they look like व and प, घ is often
  filled in, and the vowel sign े has often lost its thin arm, so that only its head shows, like a dot. Both readers
  told these letters by the shape and place of what remains.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *The Samanya Vedanta Upanishads* with the commentary of Upanishad Brahmayogin, ed. A. Mahadeva Sastri, Adyar Library, Madras, 1921 (edition `adyar-samanya-vedanta-upanishads-1921`), this text on printed pp. 460 to 471, 473 to 476, 478 to 493, 495, 496 and 498 to 501, read from the page images of archive.org `wg1243` (leaves n491 to n505, n507 to n522, n524, n525 and n527 to n530 and, for printed p. 473, `dli.ernet.326036`, leaf n507) | Public domain (published 1921); the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | *Ishadyashtottarashatopanishadah* (the 108 Upanishads in one volume), ed. Vasudev Laxman Shastri Panshikar, third edition, Nirnaya Sagar Press, Bombay, 1925, archive.org `Ishadi108Upanishads1925INirnaySagarPress`, this text on printed pp. 205 to 212 (leaves n217 to n224; leaf = printed page plus 12), page images read twice independently on 2026-12-24 | Public domain by the library's pre-1930 rule; compared, its readings recorded and never adopted |

No e-text was used for the text, and none was opened by the readers.

## Verification

| Status | Count |
|---|---|
| print-checked | 33 (both reads match letter for letter, and the witness does not differ in words) |
| witness-checked | 34 (the two reads match, and the witness differs in words, with the base kept; the reading is on the Check line; 9.3 is counted here because the two reads of the base differed there in a letter, settled on the page) |
| single-source | 0 |
| doubtful | 0 |

A difference of spelling, sandhi, avagraha, word division, danda or question mark in the witness does not lower a
status; a different letter in a word does, a likely misprint in either print included (the stricter reading of the
rule, as in the Prashna), and so does a compound in one print against separate inflected words in the other. Both
readers of the witness transcribed it separately; where their two transcriptions differed, the place was looked at
again on the page image (none in this text). The page or pages named for the witness are those of its own passage that
holds the words, so two neighboring passages here can name the same page turn.

**Passages where the witness differs in words, the base kept:** 1.4, 1.5, 1.6, 2.2, 2.3, 2.4, 3.2, 4.1, 4.2, 4.3, 4.4,
5.2, 5.15, 6.1, 6.2, 6.3, 6.5, 6.6, 6.7, 8.1, 9.1, 9.2, 9.5, 9.6, 9.10, 9.12, 9.16, 10.1, 11.1, 12.1, 13.1, 15.1,
16.1. Each reading is on that passage's Check line.

## Meanings

Each passage carries one line of our own plain English (`EN (ours)`), written fresh from the Sanskrit on 2026-12-24.
No translation was opened while writing, and the lines have not yet been compared with a public-domain translation;
that comparison is listed under Not yet done.

Terms fixed for this text: तमस् is "darkness"; भूतादि is "the source of the elements"; सत्, असत्, सदसत् is "being, non
being, being and non being"; महत् is "the great"; अव्यक्त, अक्षर is "the unmanifest, the imperishable"; बुद्धि,
अहंकार, चित्त is "the intellect, the ego, the thinking mind"; विज्ञान, विज्ञानघन is "understanding, a solid mass of
understanding"; द्रष्टव्य, श्रोतव्य and the rest is "what is seen, what is heard and so on"; गन्तव्य is "the place
where one goes"; पायु, उपस्थ is "the organ of excretion, the organ of generation"; अध्यात्मम्, अधिभूतम्, अधिदैवतम् is
"with regard to the self, to beings, to the gods"; ली, प्रली, विली, समवली; लय is "sink, sink together; sinking";
अस्तम् इ, अस्तं गम् is "go to rest"; अपि इ (अप्येति) is "enter"; एकीभू is "become one in"; निर्बीज is "seedless"; नाडी
is "channel"; हृद्याकाश is "the space of the heart"; कोश is "sheath"; संप्रसाद is "the calm one"; पुण्डरीक, कुमुद is
"lotus, night lily"; दिव्य is "heavenly"; तेजस् is "fire among the elements; brightness in तेजस्काय and अतेजस्क";
ज्योतिस् is "light"; भुवन is "realm"; ओत, प्रोत is "woven, warp and weft"; प्रतिष्ठित, संप्रतिष्ठित is "settled"; दम,
दान्त is "self-restraint, self-restrained"; समाधिस्थ is "settled in absorption"; तिष्ठासेत् is "one should wish to
abide"; धाता, विधाता, कर्ता, विकर्ता is "the ordainer, the disposer, the maker, the one who makes otherwise"; कवि is
"the poet"; वैरम्भ, अन्तर्याम, प्रभञ्जन, कूर्मिर, कुमार, श्येन, कृष्ण, श्वेत, नाग is "Vairambha, Antaryama,
Prabhanjana, Kurmira, Kumara, Shyena, Krishna, Shveta, Naga"; निर्वाणानुशासन, वेदानुशासन is "the teaching of nirvana,
the teaching of the Veda". The library's shared choices hold for आत्मन् "self", ब्रह्म "Brahman", प्राण "breath",
पुरुष "person". Words in parentheses are supplied.

**Words shared with other stored texts.** 7.1 is Adhyatma 1.1 almost word for word (नित्यो यस्य here, नित्यमस्य
there), and the English is the same after the first sentence. 7.2 has the line of teachers of Adhyatma 2.71, with the
same English; only the closing words differ. The two verses on Vishnu's highest place in 6.7 are also Paingala 4.30
and 4.31, stand in Skanda 14 and 15 and in Muktika 2.2.77, and have the same English in all four texts. The line
before them in 6.7, पुरुष एवेदं सर्वं यद्भूतं यच्च भव्यम्, is the first half of Shvetashvatara 3.15 (printed एवेदँ
there), with the same English, and सहस्रशीर्षा पुरुषः सहस्राक्षः सहस्रपात् in 1.3 is the first half of Shvetashvatara
3.14, with nearly the same English. The refrain इत्येतन्निर्वाणानुशासनमिति वेदानुशासनमिति वेदानुशासनम्, which first
stands at the end of 2.4, is also in Skanda 15, with the same English. The verse in 16.1, beginning यस्य देवे परा
भक्तिर्यथा देवे, is Shvetashvatara 6.23, which repeats its last words; the English is the same. The end of 3.1,
आत्मानं मत्वा धीरो न शोचति, is also the end of Katha 1.2.22 and of Katha 2.1.4, and the names of the Vedas and of the
studies that go with them in 2.2, from the Rigveda to छन्दो, are those of Mundaka 1.1.5. The English is that of Katha
1.2.22 and of Mundaka 1.1.5; Katha 2.1.4 words its line a little differently. The words यत्र सुप्तो न कंचन कामं कामयते
न कंचन स्वप्नं पश्यति in 4.4 open Mandukya 5, and thirteen of the fourteen pairs in 6.2, such as चक्षुश्च द्रष्टव्यं
च, are also in Prashna 4.8; the English differs in places. The words न बिभेति कुतश्चनेति in 13.1 ("is afraid of
nothing from any side") are also in Taittiriya 2.9 ("fears nothing at all"), and कस्मिन् सर्वे संप्रतिष्ठिता भवन्तीति
in 10.1 ("in what are all settled?") is close to the last question of Prashna 4.1 ("in what does everything rest?").

Notes on single lines:

- **1.1:** Neither speaker is named here. From 9.1 on the one who asks is Raikva (रैक्व); the teacher is never named
  in the text. The commentary names the two speakers here as the seer Subala and Brahma, and from 9.1 on as Raikva and
  his teacher Ghora Angiras, who is in the line of teachers at 7.2. तत्, "that", in the question is given as "there
  then". असत् is "non being", as in Taittiriya 2.7.
- **1.2:** तमस् is the first darkness, out of which the world comes and into which it sinks again (2.4), and not only
  the quality of that name. भूतादि is "the source of the elements". From space to earth the order is that of
  Taittiriya 2.1.
- **1.3:** The words about the thousand heads, eyes and feet are those of the Purusha hymn, also at Shvetashvatara
  3.14; "a thousand arms" is added here. दिव्य is "heavenly", as in the Adhyatma.
- **1.4:** The Sanskrit has only "he" (सः); the heavenly person of 1.3 is supplied. खण्डपरशु, "with a broken ax", is a
  name of Shiva and can also mean "whose ax cuts to pieces". For त्र्यक्षम्, "three-eyed", most of the print's other
  sources read त्र्यक्षरम्, "of three syllables".
- **1.5:** "Him" is death, from 1.4. The second and third sentences have only "he" (सः): the one who enters is taken
  as death, and the one who creates as Brahma, whose name is supplied. The commentary has the same subjects. विराजः is
  taken as "Virajs", the seven whom the sons created; it could also mean "of Viraj". Most of the print's other sources
  read न तस्य, "Brahma is not afraid of him", the opposite sense.
- **1.6:** The first verse is from the Purusha hymn, Rigveda 10.90.12. "That person's" stands for अस्य, "his". राजन्य,
  "the ruler", is another word for the Kshatriya.
- **2.1:** The body meant is that of the person of 1.3. The Nishadas (निषाद) are a people whom the old books place
  outside the four classes. Yakshas, rakshasas and gandharvas are kinds of spirits.
- **2.2:** From the Rigveda to meter the words are those of Mundaka 1.1.5. ज्योतिषामयनम्, "the course of the lights",
  is the reckoning of time by the sky. न्याय and मीमांसा keep their names, with a gloss supplied.
- **2.3:** The opening words are loosely joined in the Sanskrit; यस्मिन्, "in which", is taken with both "this self"
  and "all the realms". विश्वंभरी and विश्वंभर, "she who bears all" and "he who bears all", can be names of the earth
  and of Vishnu; the text does not say. अनड्वान् is strictly an ox that draws a cart; beside the cow it is "bull".
  पुरुष is "man" here, set against a woman.
- **2.4:** Vaishvanara (वैश्वानर) is the fire common to all people. The three verbs प्रलीयते, लीयते and विलीयते are
  all "sinks", to go with लय, "sinking". महान्, "the great", is the principle that comes after the unmanifest. परे देव
  एकीभवति is "becomes one in the highest god", as in Prashna 4.2. The closing refrain (एतन्निर्वाणानुशासनमिति
  वेदानुशासनमिति वेदानुशासनम्) carries the library's line of Skanda 15.
- **3.1:** असद्वा इदमग्र आसीत् are the opening words of Taittiriya 2.7 and keep the library's English. The adjectives
  up to "undecaying" can belong to "this" or to "the self"; the line lets them run on to the self. The close, मत्वा
  धीरो न शोचति, is that of Katha 1.2.22; the Sanskrit is singular, "the wise one".
- **3.2:** The words continue the description of the self in 3.1. अलोहितम् is "not red"; it can also mean "without
  blood". न तदश्नाति किंचन is taken as "it eats nothing", with the self as the one who does not eat, against the next
  clause, where it is not eaten.
- **3.3:** अनाशक, "not eating", stands twice in the print, so that seven words are named and six limbs are meant. The
  commentary joins the first to तपस्, "discipline with fasting", and takes the second as keeping from the enjoyment of
  objects, which makes six; "(from enjoyment)" is supplied from there. निर्वेदन is taken as "turning away from the
  world" (compare निर्वेद). "Self-restraint, giving, compassion" is the triad of Brihadaranyaka 5.2.3, in the
  library's words. The breaths "go out" at death.
- **4.1:** कुमुद is a white water lily that opens at night. The "small lotus" is the one of Chandogya 8.1.1.
- **4.2:** The Sanskrit has only "it" (सः); "the self" is supplied from 4.3. Vairambha (वैरम्भ) is the name of a sixth
  breath, found again in 9.6 and 15.1. सच्चासच्च सर्वं पश्यति carries the words of Prashna 4.5; सत् and असत् are
  "being" and "non being" elsewhere in this text.
- **4.3:** दश दश is "ten times ten", a hundred in the commentary; it could also be "ten each". शब्दानां च करोति, "and
  makes of sounds", has no object in the Sanskrit; the commentary supplies दर्शनम्, "perception", and the line has
  "(awareness)" for it. The syllable सं before कोशे is taken with the verb "sleeps" and adds nothing the English can
  show; other sources read यद्वितीये or सद्वितीये. संप्रसाद is "the calm one", as in Chandogya 8.3.4. The number of
  the branch channels is that of Prashna 3.6.
- **4.4:** हिता, the name of the channels, can mean "kindly" or "placed". "Wants no desire and sees no dream" follows
  Mandukya 5. यज्ञा न यज्ञा वा, on the sacrifices, is unclear as it stands; the two "no" words are shared out in the
  line as well as they allow. वनम् usually means "forest" and is taken here as the old word for "water"; the print
  suggests मग्नं, "sunk", in brackets after it, which would give "water sunk in water". The commentary also has मग्नं.
  सम्राट्, "sovereign", is taken as the self, as in the commentary; it could also be a form of address, "Sovereign!",
  as to a king.
- **5.1:** The subject of the first sentence is not named; "(The self)" is supplied, as in the commentary and as the
  close shows. अध्यात्मम्, अधिभूतम् and अधिदैवतम् are "with regard to the self", "beings" and "the gods". द्रष्टव्यम्
  is strictly "what is to be seen"; it and the matching words up to 5.14 follow the library's Prashna 4.8. This
  refrain is given in full here, in 5.2 and in 5.14; the print abbreviates it in between.
- **5.2:** The print has श्रोतव्यम्, "what is heard", first and then श्रोतयितव्ये, "what is made to be heard".
- **5.3:** From the breath to the word "endless" the print abbreviates; the full refrain is in 5.1.
- **5.4:** From the breath to the word "endless" the print abbreviates; the full refrain is in 5.1. Varuna is the god
  of the waters.
- **5.5:** From the breath to the word "endless" the print abbreviates; the full refrain is in 5.1.
- **5.6:** From the breath to the word "endless" the print abbreviates; the full refrain is in 5.1. The print leaves
  out the number of this passage; it is numbered by its place.
- **5.7:** From the breath to the word "endless" the print abbreviates; the full refrain is in 5.1. ब्रह्मणि could
  also be "Brahman"; ब्रह्मा just before it settles the name as Brahma.
- **5.8:** From the breath to the word "endless" the print abbreviates; the full refrain is in 5.1. अहंकार is "the
  ego", as in Adhyatma 1.1.
- **5.9:** From the breath to the word "endless" the print abbreviates; the full refrain is in 5.1. चित्त is "the
  thinking mind", as in Adhyatma 1.1, to keep it apart from मनस्, "the mind". क्षेत्रज्ञ, "the knower of the field",
  is the word of Bhagavad Gita 13.
- **5.10:** From the breath to the word "endless" the print abbreviates; the full refrain is in 5.1.
- **5.11:** From the breath to the word "endless" the print abbreviates; the full refrain is in 5.1. The print has the
  two hands first (हस्तौ) and then the single hand (हस्ते).
- **5.12:** From the breath to the word "endless" the print abbreviates; the full refrain is in 5.1. The print has the
  two feet first (पादौ) and then the single foot (पादे).
- **5.13:** From the breath to the word "endless" the print abbreviates; the full refrain is in 5.1.
- **5.14:** The refrain is printed in full again here. आनन्दयितव्य, "what is enjoyed", comes from the same root as
  आनन्द, "bliss".
- **5.15:** उपास्, elsewhere "meditate on", is "wait upon" here, its plain sense, because happiness and the Vedas are
  the ones who do it. The opening titles and the negations follow Mandukya 6 and 7. भूतात्मन् is "the self of the
  elements", beside "made of food"; in Amritabindu 12 the same word is "the self of beings", and in the Maitrayani it
  is "the elemental self". लय is "sinking". सर्वनयनप्रशास्ता is taken as "the ruler who guides all". The closing
  refrain (एतन्निर्वाणानुशासनमिति वेदानुशासनमिति वेदानुशासनम्) carries the library's line of Skanda 15.
- **6.1:** अमूलम्, "without root", is singular and अनाधाराः, "without support", plural. The first is taken with what
  was there in the beginning and the second with the creatures, as in the commentary, which adds that they have no
  support other than the Lord; "(it was)" is supplied.
- **6.2:** The pairs are those of khanda 5, with घ्राण, "smell", in place of the nose. धाता, विधाता, कर्ता and विकर्ता
  are "the ordainer", "the disposer", "the maker" and "the one who makes otherwise", that is, who changes what is
  made. The last words are those that close Adhyatma 1.1.
- **6.3:** मन्त्राग्निराज्याहुति is printed as one run, without the ending one expects on its last member; it is taken
  with the commentary as four things, "the mantra, the fire, the ghee, the offering"; "the offering of ghee" is also
  possible. संभव is "the arising".
- **6.4:** निवास, शरण, सुहृद् and गति carry the words of Bhagavad Gita 9.18.
- **6.5:** The names are run together in the print, and some can be divided in two ways (Jita or Ajita, Mogha or
  Amogha). They are divided here by the separate forms in khanda 9, where each channel is named in its turn. All are
  feminine names: Asura is असुरा, not the word for a demon, and Surya is सूर्या. Khanda 9 has सौम्या for सोम्या. The
  commentary explains Amogha, "never in vain", and Shishura where khanda 9 has Mogha and Shishu.
- **6.6:** The four verbs have no subject in the Sanskrit; "it" is the one named at the end. कवि is "the poet", to
  keep it apart from ऋषि, "seer"; here, beside the moon, the commentary takes it as Shukra, the planet Venus, who has
  that name. Maghavan, "the bountiful", is Indra. कल्प is "world-age".
- **6.7:** Three stored lines stand together here and keep the library's English: the first half of Shvetashvatara
  3.15 (with its capital in Person), and Skanda 14 and 15. The refrain opens तदेतत्, "that is this".
- **7.1:** Except for its opening, where नित्यो यस्य, "eternal, whose", stands for नित्यमस्य, this is Adhyatma 1.1,
  and the line keeps the library's English for it. The Sanskrit runs on relative pronouns ("whose body is the earth,
  who moves within the earth, whom the earth does not know"), broken here into short sentences. The cave (गुहा) is a
  hidden place; the text does not say which.
- **7.2:** The same line of teachers closes the Adhyatma (2.71). The Sanskrit names no first giver, and "(He)" is
  supplied; Narayana, just named in 7.1, may be meant; the commentary has the first Brahma (आदिब्रह्मा), takes
  Apantaratama as Vishnu, and takes Rama as Parashurama. इत्येवम्, "such", opens the refrain here.
- **8.1:** The print has आत्या, which is no word that fits; the line reads आत्मा, "self", as the print's own
  commentary quotes it. A city of the gandharvas is a city seen in the clouds. सर्वस्य, "of everyone", is taken with
  the body, as in the commentary; it could also be "this self of all". अत्यन्तोपहित, "utterly beset", is said of the
  body; the words in parentheses after it are from the commentary, and the word could also be "utterly limited", its
  plainer sense; the 1925 print has अत्यन्तोपहते, "utterly struck", which gives the commentary's sense directly.
  निःसृतम्, "come out", is said of the self that stands clear of that body; "(it stays pure)" is supplied from the
  commentary. तेन लयेन, "by that sinking", points to no sinking named before it; the commentary explains it as the
  sinking of all that is other than the self. One source reads सर्वरूपम्, "of every form", for अरूपम्, "without form".
- **9.1:** अस्तं गम् and अस्तमि, "go to rest", are the words for the setting of the sun; अप्येति is "enters". The
  members form a chain, as the commentary reads them: each clause यश्चक्षुरेवास्तमेति, "whoever goes to rest in
  sight", opens the next step, and the last step enters the seedless, which answers the question. "(One)" is supplied
  for the first verb, which has no subject. The Sanskrit has एव, "itself" or "alone", with every noun; the line
  carries it once in each step and leaves it out before "what is seen" and the like. Viraja (विराजा) is the first of
  the channels named in 6.5, and each passage up to 9.14 has one of them. तुरीय is "the fourth", the state beyond
  waking, dream and deep sleep.
- **9.2:** Sudarshana (सुदर्शना) is a channel. दिशम्, "the direction", is singular here. The members on bliss and the
  fourth, which 9.1 has, are not in this passage.
- **9.3:** The print abbreviates the close after "that" (तद); it is given in full in 9.1 and 9.2. Jita (जिता) is a
  channel. "(Whoever goes to rest in understanding enters)" is supplied from 9.2, here and up to 9.13.
- **9.4:** The print abbreviates the close after "that" (तद); it is given in full in 9.1 and 9.2. Saumya (सौम्या) is a
  channel, printed सोम्या in 6.5.
- **9.5:** The print abbreviates the close after "that" (तद); it is given in full in 9.1 and 9.2. Mogha (मोघा) is a
  channel.
- **9.6:** The print abbreviates the close after "that" (तद); it is given in full in 9.1 and 9.2. Kumara (कुमारा,
  feminine) is a channel; Vairambha (वैरम्भ) is a breath, as in 4.2.
- **9.7:** The print abbreviates the close after "that" (तद); it is given in full in 9.1 and 9.2. Amrita (अमृता,
  "deathless") is a channel. मुख्य, "chief", stands alone; "(breath)" is supplied.
- **9.8:** The print abbreviates the close after "that" (तद); it is given in full in 9.1 and 9.2. Satya (सत्या,
  "true") is a channel. Antaryama (अन्तर्याम, "inner restraint") is the name of a breath.
- **9.9:** The print abbreviates the close after "that" (तद); it is given in full in 9.1 and 9.2. Madhyama (मध्यमा,
  "middle") is a channel. Prabhanjana (प्रभञ्जन, "the breaker") is the name of a breath.
- **9.10:** The print abbreviates the close after "that" (तद); it is given in full in 9.1 and 9.2. Nasira (नासीरा) is
  a channel. Kurmira (कूर्मिर) is the name of a breath; the list in 15.1 has Kumara (कुमार) in its place.
- **9.11:** The print abbreviates the close after "that" (तद); it is given in full in 9.1 and 9.2. Shishu (शिशु,
  "child") is a channel. Shyena (श्येन, "hawk") is the name of a breath.
- **9.12:** The print abbreviates the close after "that" (तद); it is given in full in 9.1 and 9.2. Surya (सूर्या,
  feminine) is a channel. Krishna (कृष्ण, "dark") is the name of a breath here, beside Shveta ("white") in 9.13, and
  not the god.
- **9.13:** The print abbreviates the close after "that" (तद); it is given in full in 9.1 and 9.2. Asura (असुरा,
  feminine) is a channel. Shveta (श्वेत, "white") is the name of a breath.
- **9.14:** Bhasvati (भास्वती, "shining") is a channel. Naga (नाग, "serpent") is the name of a breath. The print gives
  the close in full here and then sets its abbreviation (तद . . . होवाच) after it as well; the line keeps both.
- **9.15:** निर्बीज, "seedless", is what has no seed from which another birth could grow. सर्वदहन is "the burner of
  all"; khanda 15 tells what is burned.
- **9.16:** The opening recalls Katha 1.2.23; मेधा is "a keen mind" here because बुद्धि, "intellect", stands beside
  it. The Sanskrit sets no stop between the denials and "by teaching, by praise, by rising up"; these three are taken
  with what follows, as in the commentary, which explains praise (प्रशंसा) as service of one's teacher. व्युत्थान,
  "rising up", is taken as leaving worldly life, and the words in parentheses are supplied. सांख्यैः, "by the
  Sankhyas", are the teachings that count out the principles.
- **10.1:** Each question after the first is Raikva's too; the Sanskrit does not say so again. प्रपच्छ is a likely
  misprint for पप्रच्छ, "asked", as printed in 9.1. Rasatala (रसातल) is a world below the earth. Bhuh, bhuvah and
  suvah are earth, the space between and the sky; mahah, janah and tapah are the worlds above them, and सत्यलोक is
  "the worlds of truth". ओताश्च प्रोताश्च is "woven, warp and weft". ब्रह्मलोकेषु could also be "the worlds of
  Brahma". "(On a cord)" is supplied, as in Bhagavad Gita 7.7.
- **10.2:** The closing refrain (एतन्निर्वाणानुशासनमिति वेदानुशासनमिति वेदानुशासनम्) carries the library's line of
  Skanda 15.
- **11.1:** विज्ञानघन is "a solid mass of understanding", as in Skanda 1. The four channels are named for what they
  do: रमा, "delight" (a feminine word, not the Rama of 7.2), अरमा, "without delight", इच्छा, "wish", and अपुनर्भवा,
  "no birth again". The words on good and bad deeds follow Prashna 3.7. काशः is taken as आकाशः, "space", which one
  source reads and the commentary explains; as printed it could be "a shining". The print has अपुनर्भवाया, which the
  commentary explains as अपुनर्भवायाः, "of Apunarbhava", with its last sign dropped, and the line follows it; the
  print suggests अपुनर्भवया, "by Apunarbhava", in brackets. "It" is the mass of understanding throughout. The closing
  refrain (एतन्निर्वाणानुशासनमिति वेदानुशासनमिति वेदानुशासनम्) carries the library's line of Skanda 15.
- **12.1:** The passage has no verb before "one should eat", and the words can be divided in more than one way;
  "cooked again" is taken each time with the place named after it, as in the commentary, which counts four cookings:
  the first in the world of Brahman, where the print sets [पक्वं] beside अपक्वं, the last by the fire of the belly.
  महासंवर्तक is the great dissolution that ends a world. क्लिन्नं पर्युषितम्, "moist, kept overnight", describes the
  food that one should eat, as the words stand; the commentary understands a "not" there and says that such food is
  never to be eaten. क्रव्याद्, "flesh-eating", is a name of the fire that burns the dead. For जाठरेण, "by (the fire)
  of the belly", most of the print's other sources have a form that gives no clear sense, and for अपक्वम्, "uncooked",
  several read पक्वम्, "cooked".
- **13.1:** तिष्ठासेत्, "should wish to abide", is the same verb each time. निरवधिकारतया is taken as "by claiming no
  office" (अधिकार), with the commentary, which explains it as being without the duties of class and stage of life; it
  could also be "by setting no limits" (अवधि, "limit"). निगमनः is an unusual form, which the commentary explains as
  one who knows the truth at the end of the Vedas (निगम); it could also be "who sums up"; other sources join it to
  Prajapati's name. The words of Prajapati seem to end at इति after "from any side".
- **13.2:** The Sanskrit adds एव to "all" each time, which only strengthens it. सत्त्व is "living things" here, not
  the quality of that name. The closing refrain (एतन्निर्वाणानुशासनमिति वेदानुशासनमिति वेदानुशासनम्) carries the
  library's line of Skanda 15.
- **14.1:** ज्योतिस्, "light", stands where the other lists have fire (तेजस्). अन्नाद is "eater of food", as in the
  Chandogya. The closing refrain (एतन्निर्वाणानुशासनमिति वेदानुशासनमिति वेदानुशासनम्) carries the library's line of
  Skanda 15.
- **15.1:** The fourteen breaths are those of khanda 9, where the tenth is Kurmira (कूर्मिर) and not Kumara (कुमार).
  Krishna is the dark breath, not the god. महतीं च लोकम् joins a feminine "great" to a masculine "world"; it is taken
  as "(this) great world", since the commentary has "this world" (इमं च लोकम्) here. धर्माधर्म is "right and wrong",
  as in Katha 1.2.14. The closing refrain (एतन्निर्वाणानुशासनमिति वेदानुशासनमिति वेदानुशासनम्) carries the library's
  line of Skanda 15.
- **16.1:** सौबालबीजब्रह्मोपनिषद् is one long compound; the commentary takes it as the Upanishad of Brahman whose seed
  is what belongs to Subala, and "(question)" is supplied from its opening words. The restrictions are close to
  Shvetashvatara 6.22, and the verse is Shvetashvatara 6.23 without its closing repetition, in the library's words.
  The print has इत्यतेन्निर्वाण, a likely misprint for इत्येतन्निर्वाण; the refrain is given as elsewhere.

Places marked as uncertain:

- 1.5: विराजः is taken as the accusative plural "Virajs" with सप्त मानसान्; it could be "of Viraj". The subjects of
  the two sentences with सः are not named; death is taken as the one who enters Brahma, and Brahma as the maker of the
  seven sons. The variant न तस्य reverses the first sentence.
- 1.4: खण्डपरशु is "with a broken ax" or "whose ax cuts to pieces"; the first is chosen.
- 2.3: the opening clause (हिरण्यज्योतिर्यस्मिन्नयमात्माऽधिक्षियन्ति भुवनानि विश्वा) is loosely joined; यस्मिन् is
  taken with both the self and the realms, and "(It is)" is supplied.
- 3.3: अनाशकेन stands twice, giving seven words for "six limbs"; the first is joined to "discipline" and the second
  given as "abstaining (from enjoyment)", with the commentary; both could also be plain "fasting". निर्वेदन is taken
  as "turning away from the world".
- 4.3: शब्दानां च करोति has no object ("(awareness)" supplied from the commentary), and सं before कोशे cannot be
  construed with it; it is taken with the verb and leaves no trace in the line.
- 4.4: यज्ञा न यज्ञा वा cannot be construed cleanly. सलिल एवेदं सलिलं वनम्: सलिल is taken as the locative सलिले and
  वनम् as the old word for water, against the usual "forest". सम्राट् is taken as the self and not as a form of
  address.
- 5.1: the subject of the first sentence (स्थानानि स्थानिभ्यो यच्छति) is not named; "(The self)" is supplied, with the
  commentary.
- 5.15: सर्वनयनप्रशास्ता is taken as "the ruler who guides all", and अतः परम् as "beyond this", opening that sentence.
- 6.3: मन्त्राग्निराज्याहुति has no case ending on its last member; read as a list of four, with the commentary.
- 6.5: the names are divided by the forms of khanda 9; शिशुरासुरा is read as Shishu and Asura.
- 8.1: the printed आत्या cannot be construed; the line reads आत्मा, as the print's commentary quotes it. तेन लयेन
  refers to nothing named before it; "(of all else)" is supplied from the commentary. सर्वस्य is taken with the body
  and not with the self.
- 9.1 to 9.14: the members are read as a chain, with the commentary, each "whoever goes to rest in" clause opening the
  next step. Taken by itself, a member would be "enters sight itself, whoever goes to rest in sight".
- 9.16: "by teaching, by praise, by rising up" is taken with what follows, as in the commentary; taken with what goes
  before, it would be denied too.
- 11.1: काशः after मध्ये is taken as "space", with the commentary; as printed it could be "a shining". The printed
  अपुनर्भवाया is read with the commentary as a genitive, "the sheath of Apunarbhava"; the print's bracket suggests the
  instrumental.
- 12.1: the division of the clauses around पुनः पक्वम् is uncertain; "cooked again" is taken with the place after it,
  and जाठरेण with पक्वम्, as in the commentary. For क्लिन्नं पर्युषितम् the commentary understands a "not", which the
  words do not have.
- 13.1: निरवधिकारतया and निगमनः are both unusual; taken with the commentary as "by claiming no office" and "(knower)
  of the Vedas". What उपलभ्यते governs is also open; it is taken with "the aloneness that has been spoken of".
- 15.1: महतीं च लोकम् does not agree in gender; taken as "(this) great world", with the commentary.
- 16.1: the parts of सौबालबीजब्रह्मोपनिषद् can be joined in more than one way; taken with the commentary as "Upanishad
  of Brahman, which has Subala's (question) as its seed". "Subala's Upanishad of Brahman, the seed" is also possible.

## How to use a line

0. **Only where the audience shares the tradition** (Rajesh Namase, 2026-11-09). The Subala teaches the one
   self that moves in every sense and Narayana as the inner self of all beings, and it rests on the
   Upanishads' own belief about creation, dissolution and liberation; in a mixed-faith thread, use the
   references in `../../../sayings/` instead.
1. Pick a line from Index A for a group, or from Index B for your own decisions; open
   [`subala.md`](subala.md), copy the Sanskrit exactly, and give the reference and our meaning in the same
   message. Quote only the line the row gives, unless the row says otherwise.
2. Format: `Subala 6.4: "माता पिता भ्राता निवासः शरणं सुहृद्गतिर्नारायणः" (mother, father, brother, abode,
   refuge, friend, goal: Narayana).`
3. Hard lines apply: a line supports the point and never labels a person. The classes born from mouth, arms,
   thighs and feet (1.6) and the Nishadas derived from the lower breath beside spirits (2.1) are never quoted
   as a ranking of people by birth or about any community. The teaching shut to one who is not a son or pupil,
   or whose family and conduct are not known (16.1), is never a reason to shut anyone out.
4. Never hand the way out at death (11.1), the burning of everything (15.1) or the seedless who is not born
   and does not die (9.15) to someone who is dying, bereaved or thinking of ending their life, and never quote
   "even when cut, one should not be angered" (13.1) to anyone who is being abused, hurt or bullied.

## Index A: for groups (each passage witness-checked or better; meanings are ours)

| Situation in a thread | Passage | Line to quote | Our meaning |
|---|---|---|---|
| The knower of all, the lord of all, the inner ruler | **5.15** | एष सर्वज्ञ एष सर्वेश्वर एष सर्वाधिपतिरेषोऽन्तर्याम्येष योनिः सर्वस्य | This is the knower of all, this is the lord of all, this is the overlord of all, this is the inner ruler, this is the womb of all. All happiness waits upon it, and it does not wait upon any happiness; the Vedas and the scriptures wait upon it, and it does not wait upon the Vedas and the scriptures. All this is its food, and it does not become food. Beyond this, it is the ruler who guides all. Made of food, it is the self of the elements; made of breath, the self of the senses; made of mind, the self of intention; made of understanding, the self of time; made of bliss, the self of sinking. There is no oneness; from where, then, duality? There is nothing mortal; from where, then, the deathless? It is not knowing turned inward, not knowing turned outward, not knowing turned both ways, not a mass of knowing, not knowing, and not unknowing either, nor is it known; there is nothing to be known. This is the teaching of nirvana, this is the teaching of the Veda, this is the teaching of the Veda. Quote the opening words only; the long passage goes on to say all happiness and the Vedas wait upon it, and ends: there is nothing to be known. |
| Mother, father, brother, abode, refuge, friend, goal | **6.4** | माता पिता भ्राता निवासः शरणं सुहृद्गतिर्नारायणः | Mother, father, brother, abode, refuge, friend, goal: Narayana. Quote the whole line; it is the whole passage. Never to someone who feels abandoned or without family as if the words denied their loss. |
| All the worlds woven in the self, like gems on a cord | **10.1** | सर्वलोका आत्मनि ब्रह्मणि मणय इवौताश्च प्रोताश्चेति | Then Raikva asked him: Blessed one, in what are all settled? In the worlds of Rasatala, he said. In what are the worlds of Rasatala woven, warp and weft? In the worlds of bhuh, he said. In what are the worlds of bhuh woven, warp and weft? In the worlds of bhuvah, he said. In what are the worlds of bhuvah woven, warp and weft? In the worlds of suvah, he said. In what are the worlds of suvah woven, warp and weft? In the worlds of mahah, he said. In what are the worlds of mahah woven, warp and weft? In the worlds of janah, he said. In what are the worlds of janah woven, warp and weft? In the worlds of tapah, he said. In what are the worlds of tapah woven, warp and weft? In the worlds of truth, he said. In what are the worlds of truth woven, warp and weft? In the worlds of Prajapati, he said. In what are the worlds of Prajapati woven, warp and weft? In the worlds of Brahman, he said. In what are the worlds of Brahman woven, warp and weft? All the worlds are woven, warp and weft, in the self, in Brahman, like gems (on a cord), he said. Quote these words only; the long passage climbs from the worlds of Rasatala through bhuh, bhuvah, suvah, mahah, janah, tapah, truth, Prajapati and Brahman before this answer. |

## Index B: personal counsel (for one's own decisions; not for quoting at a person)

| Situation | Passage | Line | Our meaning |
|---|---|---|---|
| The Vedas and all beings breathed out by the great being | **2.2** | तस्यैतस्य महतो भूतस्य निश्वसितमेतद्यदृग्वेदो यजुर्वेदः | This is what has been breathed out by this great being: the Rigveda, the Yajurveda, the Samaveda, the Atharvaveda, phonetics, ritual, grammar, etymology, meter, the course of the lights (of the sky), Nyaya (logic), Mimamsa (inquiry into the Veda), the books of dharma, the explanations and the further explanations, and all beings. Quote these words only, for oneself; the passage goes on through the Samaveda, Atharvaveda, the limbs of learning, Nyaya, Mimamsa, the books of dharma and all beings. |
| All this is the Person alone, whatever has been and is to be | **6.7** | पुरुष एवेदं सर्वं यद्भूतं यच्च भव्यम् | All this is the Person alone, whatever has been and whatever is to be. The wise always see that highest place of Vishnu, like an eye stretched out in the sky. The inspired, singing praise, wide awake, kindle it: that which is the highest place of Vishnu. This is the teaching of nirvana, this is the teaching of the Veda, this is the teaching of the Veda. Quote the first line only, for oneself; the passage goes on to the highest place of Vishnu, seen by the wise like an eye stretched out in the sky. |

## Do not use in groups

These passages stay readable in the Reading Room. Each one below carries its "Do not use in groups" line in
its block, with its row in `docs/caution-labels.tsv`; the text's `reading` layer also keeps every passage out
of guidance until a passage is given a `Guide: yes` line. The whole text speaks from within one faith; rule 0
above covers that, so it is not listed as a reason here. The reasons are the caution leads that stood under
"Not yet done", each tested against its passage; no lead was dropped. The lead for 4.2 and 4.3 was narrowed to
each passage: 4.2 sees yakshas, rakshasas and gandharvas, and 4.3 has the channels of colored blood and the
knowing of all sounds. Cautions for 5.13, 5.14, 6.2 and 9.10 were added on review, and the one for 9.9 extended (2026-12-31).

| Passages | Why |
|---|---|
| 1.4 | Never quote to someone who is dying or bereaved: it pictures death as an armed figure, three-eyed and three-headed with a broken ax, made to come for all beings. Never guidance |
| 1.6 | Never quote to anyone as a ranking of people by birth, and never to someone who has been demeaned because of caste: the image of mouth and feet has been used to call some people lower than others. Never guidance |
| 2.1 | Never quote to or about anyone from a tribal or oppressed community: it derives a real people from the lower breath and lists them beside spirits, which demeans them. Never guidance |
| 2.4 | Never quote to people who have lived through a fire, a flood or another disaster, or who fear the end of the world: it tells of all beings being burned and sinking back. Never guidance |
| 3.1 | Never quote to someone in grief as if the wise ought not to grieve: knowing the self so, the wise do not grieve. Never guidance |
| 3.2 | Never quote "It eats nothing at all" to someone who struggles with eating: it is said of the self. Never guidance |
| 3.3 | Never quote the words on fasting to someone who is ill or who struggles with eating, and never quote the words on the breaths to someone who is dying, as if the manner of a death showed what a person knew. Never guidance |
| 4.1 | Never quote as an account of the real heart: the ten openings are an old picture of the body. That picture is not true of the real heart. Never guidance |
| 4.2 | Never quote to someone who hears or sees things others do not, or who is frightened of spirits: the self is said to see yakshas, rakshasas and gandharvas. Never guidance |
| 4.3 | Never quote to someone who hears or sees things others do not, or who is frightened of spirits: the self is said to know all sounds. Never quote it as an account of the real heart or blood vessels: the channels of green, blue and yellow blood are an old picture of the body. That picture is not true of real blood vessels. Never guidance |
| 4.4 | Never quote "no mother, no father" to someone who has lost a parent or a child: it speaks of deep sleep, in which no one is known. Never quote "no thief, no killer of a Brahmin" to excuse a wrong: it speaks of deep sleep, in which nobody is anything. Never guidance |
| 5.13 | Never quote to a child or in mixed company without need: it names the organ of excretion. Never guidance |
| 5.14 | Never quote to a child or in mixed company without need: it names the organ of generation. Never guidance |
| 6.1 | Never quote to someone who feels abandoned or without family: "without root" and "without support" describe how the world begins, and no one's life. Never guidance |
| 6.2 | Never quote to a child or in mixed company without need: it names the organs of excretion and generation. Never guidance |
| 7.1 | Never quote the member on death to someone who is dying or newly bereaved, as if it explained their loss: it speaks of the self within all things. Never guidance |
| 8.1 | Never quote to someone who is ill, disabled, or ashamed of their body or weight: it describes the body as fat and flesh without worth, to turn the mind to the self. Never guidance |
| 9.1 | Never quote to someone who is dying or bereaved as an account of where a person who has died has gone: it tells the chains in which all go to rest in the seedless. Never guidance |
| 9.9 | Never quote the member on death to someone who is dying or bereaved, or to someone who speaks of wanting to die: "goes to rest in death" could be heard as an invitation. Never quote to a child or in mixed company without need: it names the organ of excretion. Never guidance |
| 9.10 | Never quote to a child or in mixed company without need: it names the organ of generation. Never guidance |
| 9.15 | Never quote to someone who is dying, bereaved or gravely ill, or to anyone who may take it as a promise that fire or a blade cannot harm them: the seedless is not born, does not die, is not burned, is not cut. Never guidance |
| 9.16 | Never quote to anyone as proof that only Brahmins can find the self, and never to a student whose study or practice is being belittled: it says the self is not won by teachings, learning, Vedas, sacrifices or disciplines. Never guidance |
| 11.1 | Never quote to someone who is dying, bereaved or thinking of ending their life, and never as a verdict on a person who has died: it speaks of good and bad worlds and of the breaking of the skull. Its red lump of flesh, lotus and ocean are an old picture, and that picture is not true of the real heart. Never guidance |
| 12.1 | Never quote to someone who is hungry, poor or in need of help, as if asking for food were wrong, nor to someone who struggles with eating; and never as advice that food kept overnight is safe. Food kept overnight is not made pure or safe by this rule; that claim is not true. Never guidance |
| 13.1 | Never quote "even when cut, one should not be angered" to anyone who is being abused, hurt or bullied, and never quote the life under a tree to someone who is homeless or poor. It is no advice about wild animals. Never guidance |
| 13.2 | Never quote "death is the heart of all living things" to someone who is dying, bereaved or low in spirits. Never guidance |
| 14.1 | Never quote to someone who is dying or bereaved: it calls death an eater, at the end of the chain of food and eater. Never guidance |
| 15.1 | Never quote to someone who is dying, bereaved or present at a cremation, nor to a survivor of a fire; and never quote "it burns right and wrong" as an excuse for doing wrong. Never guidance |
| 16.1 | Never quote to anyone as a reason to shut them out for their family, caste, sex or lack of a teacher: it is an old rule about handing on a secret teaching. Never guidance |

No caution lead was dropped: each lead under "Not yet done" was tested against its passage and held. The rest
of the text carries no caution.

**MAP candidates.** No MAP row is added at stage 4. Candidates for a later row, each from Index A above: 5.15,
the knower and lord of all, the inner ruler; 6.4, mother, father, brother, refuge and goal; 10.1, all the
worlds woven in the self like gems on a cord.

**Guide lines.** None is added or proposed; choosing them is for Rajesh Namase.

## Corrections log

- **2027-01-02, letters read a third time.** All 67 passages were copied again from the page images by a fresh reader
  and compared by script (see Edition and conventions). No letter, English line or status changed.
- **2026-12-24, ingest.** Two readers transcribed the 67 passages from the page images of the 1921 Adyar print, each
  without seeing the other's work. The script comparison found one difference, a single letter in 9.3, which was
  looked at again on the enlarged page image (see Edition and conventions).
- **2026-12-24, witness.** The 1925 Nirnaya Sagar print was read twice independently from its page images and compared
  by script: 33 passages differ in words (listed under Verification) and the rest only in spelling, sandhi, word
  division and dandas. The two transcriptions of the witness agree on every letter of this text.
- **2026-12-24, meanings and registration.** English lines written; the text registered as unreleased in the `reading`
  layer.
- **2026-12-24, fresh review.** A reviewer who had not seen the drafting read every passage and this file against the
  Sanskrit. English lines changed: 5.1 to 5.14 ("the gods" for "the deities", as in the Chandogya) and 8.1. Notes
  changed: 5.1, 5.15. Caution leads added: 3.2, 4.1, 4.2, 4.3; widened: 4.4. Status changed: 4.4 is now
  witness-checked, since a reading of the witness that had been listed under 4.3 stands in its first words; the counts
  are now 33 and 34. Check lines corrected: 1.6, 3.2, 4.3, 4.4, 5.2 (both prints give the refrain there in full) and
  6.3. The sentences on words shared with other stored texts were brought up to date. No Sanskrit was changed.
- **2026-12-27, outside reading.** An outside reader wrote out a meaning of every passage from the Sanskrit and
  compared it with ours. A fresh reader checked each point against the Sanskrit and the commentary printed with the
  base text. The commentary had not been read for the meanings before. The sense changed in 3.3, 4.3, 6.1, 8.1, 9.1 to
  9.14, 11.1, 12.1, 13.1 and 16.1. In 9.1 to 9.14 each clause goes with the next verb, so that the lines are a chain
  from the sense to the seedless; before, each line said the same thing of itself. In 12.1 the commentary understands
  a "not" before "moist, kept overnight"; the line keeps to the words and the note says so. English changed as well in
  5.1, 6.3, 6.6, 9.16 and 15.1. No Sanskrit letter and no status changed.

- **2026-12-29, stage 4.** Added: How to use a line, Index A (3 passages), Index B (2), the do-not-use list,
  MAP candidates in this README with no MAP row added, and a caution line in the block of 25 passages, with
  their rows in `docs/caution-labels.tsv`. No caution lead was dropped after testing against the passage; the
  lead for 4.2 and 4.3 was narrowed to each passage. The draft introduction was reviewed sentence by sentence
  and rewritten; it is still a draft waiting for approval. In `docs/texts.json` the unit is set to `parts`,
  since the text is held in one file. No Sanskrit or status was changed; the Meanings notes carried in are
  fresh main f34d8be, verified 2026-12-29.
- **2026-12-31, later review of stage 4.** Caution lines added for 5.13, 5.14, 6.2 and 9.10, and the one for 9.9
  extended (they name organs) and completed for 11.1 (its picture of the heart), in the verse file, the do-not-use
  list and `docs/caution-labels.tsv`. The quoted line of Index A 5.15 now ends with सर्वस्य, "of all", and the draft
  introduction names the fasting of 3.3. 29 passages carry a caution line. No Sanskrit, English line or status was
  changed.
- **2027-01-02, introduction approved.** Readers who did not write it checked the introduction against the passages
  (2026-12-30 and 2026-12-31) and their corrections are in, so it stands approved (Rajesh Namase, 2026-12-29: an
  introduction is reviewed by a second reader and then approved). No text changed.
- **2027-01-02, base print.** Rajesh Namase, 2027-01-02, confirmed the base print.

## Not yet done

- **Meanings against a public-domain translation**, as was done for the Prashna.
- **Release and cover:** `released` stays false in `docs/texts.json`; no cover painted (`cover: null`).
