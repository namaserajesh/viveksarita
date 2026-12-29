# Krishna Upanishad: the whole text

The *Krishna Upanishad*: 27 passages: a prose opening that ends in a verse (1), verses (2 to 26) and a closing section
in prose (27), in one file, [`krishna.md`](krishna.md).

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-29 from page images read on 2026-12-27, on the
instruction to add every Upanishad to the reading section (Rajesh Namase, 2026-12-22, GitHub issue #114). The base is
the 1923 Adyar print; that choice is ours, made for this text (see Edition and conventions), and is not yet confirmed.
Stage 3 (meanings) done 2026-12-27: every passage has our one-line English (see Meanings below). Stage 4 (indexes, MAP
rows, caution lines) is not done. Stage 5 (a fresh-context review) done 2026-12-29. The introduction below is a draft.
The text is registered in `docs/texts.json` with `released: false`.

**Name.** Both prints head the text कृष्णोपनिषत्, and that is the registry's Devanagari title, which the English title
follows. The 1925 Nirnaya Sagar print adds ॥ १०० ॥, its number in that book, and closes the text इति
कृष्णोपनिषत्समाप्ता. The base print has no closing line that names the text; its commentary counts it as the 96th of
the 108.

**Layer.** Registered in the `reading` layer, so no passage is offered as guidance until a passage is chosen for the
Guide with a `Guide: yes` line.

## Introduction (DRAFT, not yet approved)

> Forest sages wish to embrace Rama, and he promises it for his descent as Krishna (1 to 2). The text then says what
> each person and thing around Krishna is: his parents and maya (3 to 6), the cowherd women and cows as Rig verses,
> Gokula as Vaikuntha (7 to 9), his maya (10 to 12), his wives as Rig verses and Upanishads (13), his enemies as
> hatred, envy and pride, and those dear to him as compassion, calm and truth (14 to 16), his play and the things he
> carries (17 to 24). All this is neither different from him nor not different (25), and Vaikuntha has come to earth
> (26). A second section, almost only in the base print, describes Shesha and his descents (27).

## Numbering

By passage number (`Krishna 9`). The base print (Adyar, 1923) numbers its passages in one row from 1 to 26, with no
number missing; in 26 the number stands before the closing इत्युपनिषत् and is written after it. The prose that follows
on pp. 29 to 31, closed by the line इति द्वितीयः खण्डः, has no number; it is 27 here, by its place. The 1925 Nirnaya
Sagar print agrees with these numbers to 24, and its 25 holds our 25 and 26.

## Edition and conventions

- **Base:** the text as printed in the 1923 Adyar print (below), the Upanishad's text set in larger type above the
  commentary, printed pp. 21 to 25 and 29 to 31. It is chosen as the base because it is the only one of the two that
  has the whole of 27, and because it has the commentary to 1 to 26, without which much of the rough Sanskrit could
  not be construed. The 1925 Nirnaya Sagar print has the plainer form in places, such as मुक्तिगेहिनी (3) and अजेया
  (5), which the commentary uses to explain the words of the base print.
- **The scan.** Read from archive.org `wg1248`, leaves n46 to n50 and n54 to n56 (leaf = printed page plus 25). Both
  readers opened the title page first.
- **Two reads.** Every passage was read from the page images twice, independently (2026-12-27), by two readers working
  separately, neither opening the other's transcription, the repository or an e-text. Compared by script, the two
  reads match on every letter of all 27 passages.
- **No mark is supplied and no letter corrected.** The stored text is the base print's throughout.
- **Spelling, sandhi and word division follow the print.** Differences of that kind in the witness are not listed; a
  Check line names every reading that differs in words.
- **Line breaks** follow the print. A hyphen at a line end is the print's.
- **Marks:** each passage ends ॥ N ॥ in Devanagari digits, as the library writes them; the print's dandas inside a
  passage are kept.
- **Not stored:** the peace chant, given by its first words only (भद्रं कर्णेभिः), the closing line of the second
  section (इति द्वितीयः खण्डः), the editor's topic headings above the passages (the first is रामचन्द्रस्य
  कृष्णावतारप्रतिज्ञा), his footnotes of variant readings, and Upanishad Brahmayogin's commentary with its closing
  line (इति श्रीमदीशाद्यष्टोत्तरशतोपनिषच्छास्त्रविवरणे and so on); and, from the 1925 Nirnaya Sagar print, the verse
  between its heading and its chant (यो रामः कृष्णतामेत्य and so on), the chant before and after the text (ॐ भद्रं
  कर्णेभिरिति शान्तिः), the words हरिः ॐ before the text, हरिः ॐ तत्सत् at the end and its closing line (इति
  कृष्णोपनिषत्समाप्ता).
- **What only one print has:** 27 is in the base print almost alone. Its footnote says that the section was found in
  two manuscripts only (अ, अ १), and the commentary ends before it. The 1925 Nirnaya Sagar print has only its last
  words, from सर्वतीर्थफलं लभते to इत्युपनिषत्, straight after the verse that is our 26. The passage is therefore
  single-source.
- **Rough Sanskrit, kept as printed:** the prose of 1, with नोऽवद्यम्, गण्यन्ते, गृह्णामः and अवतराः; the round
  brackets of (नो) in 1 are the print's. ध्रीयमाणः and आवार्यमाणः in 27 are passive in form and read as active.
- **One name for two persons:** Sudama is calm in 16 and the sage Narada in 24, and Rama is Ramachandra in 1 and
  Balarama in 6 and 12; the notes say which.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *The Vaishnava-Upanishads* with the commentary of Sri Upanishad-Brahma-Yogin, ed. A. Mahadeva Sastri, Adyar Library, Madras, 1923 (edition `adyar-vaishnava-upanishads-1923`), this text on printed pp. 21 to 25 and 29 to 31, read from the page images of archive.org `wg1248` (leaves n46 to n50 and n54 to n56) | Public domain (published 1923); the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | *Ishadyashtottarashatopanishadah* (the 108 Upanishads in one volume), ed. Vasudev Laxman Shastri Panshikar, third edition, Nirnaya Sagar Press, Bombay, 1925, archive.org `Ishadi108Upanishads1925INirnaySagarPress`, this text on printed pp. 521 to 523 (leaves n533 to n535; leaf = printed page plus 12), page images read twice independently on 2026-12-27 | Public domain by the library's pre-1930 rule; compared, its readings recorded and never adopted |

No e-text was used for the text, and none was opened by the readers.

## Verification

| Status | Count |
|---|---|
| print-checked | 16 (both reads match letter for letter, and the witness does not differ in words) |
| witness-checked | 10 (the witness differs in words, with the base kept and the reading on the Check line) |
| single-source | 1 (27: the witness has only its last words) |
| doubtful | 0 |

A difference of spelling, sandhi, avagraha, word division, danda or question mark in the witness does not lower a
status; a different letter in a word does, a likely misprint in either print included (the stricter reading of the
rule, as in the Prashna), and so does a compound in one print against separate inflected words in the other. Both
readers of the witness transcribed it separately. Their two transcriptions agree on every letter of this text but for
ब and व, which that print does not keep apart in every place. The page or pages named for the witness are those of its
own passage that holds the words, so two neighboring passages here can name the same page turn.

**Passages where the witness differs in words, the base kept:** 1, 3, 5, 7, 8, 12, 13, 17, 19, 26. Each reading is on
that passage's Check line.

## Meanings

Each passage carries one line of our own plain English (`EN (ours)`), written fresh from the Sanskrit on 2026-12-27.
No translation was opened while writing, and the lines have not yet been compared with a public-domain translation;
that comparison is listed under Not yet done.

Terms fixed for this text: सुर is "god"; असुर is "demon"; निगम is "the sacred word"; यष्टिका, वंश, शृङ्ग is "staff,
flute, horn"; तापस is "ascetic"; कुहक is "trick"; द्वेष, मत्सर, दर्प, गर्व is "hatred, envy, arrogance, pride"; दया,
कृपा is "compassion"; शम, दम, सत्य is "calm, self-control, truth"; चक्र is "discus; wheel in 19"; वसुदेव is "Vasudeva
(the father)"; राम is "Rama, in 6 and 12 Balarama"; देवरूप is "divine form"; अहंकार is "the sense of I; pride (of the
wind) in 27"; चातुर्वर्ण्यधर्म is "the duties of the four classes"; शास्त्र is "treatise"; पाषण्ड is "heretic";
अन्तर्यामिन् is "inner controller"; संकीर्तयन् is "chanting". The library's shared choices hold for आत्मन् "self",
ब्रह्म "Brahman". Words in parentheses are supplied.

**Words shared with other stored texts.** The wish प्रजाः सृजेयेति in 27, said of Sankarshana, stands in Narayana 1,
said of Narayana, with the same English. The two sentences on study by day and by night in 27 are those of Narayana 5,
Ganapati 16, Akshamalika 16 and Rudrakshajabala 49 on evening and morning, with other words for the time of study.

Notes on single lines:

- **1:** The Sanskrit is rough, and the line follows the commentary. नोऽवद्यम् is न with अवद्यम्, "without fault",
  said of Rama's form. For गण्यन्ते the commentary says that the sages, and Brahma and others too, hold the descents
  to be the Lord's way of bringing the ignorant to himself; the words in parentheses are from there, and गण्यन्ते,
  "are counted", is explained as चिन्त्यन्ते, "are thought of". The speakers, in parentheses, are from the commentary.
  आलिङ्गथ is present in form and is spoken of a coming birth. अवतराः is explained as अवतारान्, "descents", and
  गृह्णामः as गृह्णीमः; both are old or irregular forms. अन्योन्यविग्रहम् is "bodies suited to one another". The
  commentary adds that Rama had vowed himself to one wife, and so put the embrace off to another birth. The bracketed
  (नो) of the print only repeats "us".
- **2:** "The others" are, by the commentary, the Vasus, the Adityas and other gods, and the sages. अङ्गसङ्ग is the
  touch or closeness of limbs asked for in 1.
- **3:** "(and said)" is supplied. From here the text names what each person and thing around Krishna is. Nanda and
  Yashoda are his foster parents. मौक्तिगेहिनी is explained by the commentary as मुक्तिगेहिनी, and Yashoda as the
  knowledge of Brahman, the house where liberation lives.
- **4:** 4 and the first half of 5 are one sentence. Sattva is the quality of clarity, rajas of stir, tamas of
  darkness.
- **5:** The Daityas are the demons born of Diti. अजया is "not to be conquered" (commentary: अजेया). जप्येन च is taken
  with the commentary as "not even by murmuring" mantras; knowledge of Brahman alone conquers her. सुता is "daughter"
  or "brought forth"; the commentary has "like his own daughter", and "(like)" is from there.
- **6:** ब्रह्मपुत्रा is "daughter of Brahman"; the commentary takes Devaki as the knowledge of the pranava, which
  came from Brahma's throat, so "daughter of Brahma" is also possible. निगम, "the sacred word", is by the commentary
  the four Vedas. This Vasudeva is वसुदेव, the father of Krishna. "(the oneness)" is from the commentary (एकीभावः).
  Rama here is Balarama, the brother of Krishna.
- **7:** "They" are, by the commentary, the Vedas, the gods and the sages. The print has बृन्दावन.
- **8:** The horn is one that cowherds blow. स्वघः is taken as सु with अघ, "very evil", which is also the name of the
  demon Agha of 15: the commentary has "the demon, from thinness of devotion to the Lord, becomes agha (evil, or
  Agha), and perishes when the Lord's name is remembered". The manuscripts differ here (सखा, सघा, सघो).
- **9:** Vaikuntha is the heaven of Vishnu. तापस is "ascetic", as in Brihadaranyaka 4.3.22. The commentary: by the
  sight of the Lord, or by remembering his name, the Kali age is put to shame.
- **10:** कुहक is "trick, conjuring". The commentary explains it as his resolve (अध्यवसाय); the line keeps the plain
  word.
- **11:** द्विज, "twice-born", is by the commentary the moon, king of the twice-born, and boldness is steadiness of
  heart. The second half has no verb: "(or)" and "(cover him)" are from the commentary, which says that maya and the
  world cannot veil the Lord.
- **12:** The commentary: maya took away the strength and knowledge of those gods who were without the Lord. Rama here
  is Balarama.
- **13:** The number is 16,108, as the commentary counts it: the wives of Krishna. ऋचोपनिषदः is ऋचः with उपनिषदः,
  joined irregularly (commentary).
- **14:** Enemies whom Krishna and his brother killed: Chanura and Mushtika were wrestlers, Kuvalayapida an elephant
  (commentary), Baka a demon in the form of a crane. जयः, "victory" or "victor", is not explained by the commentary;
  it is taken with Mushtika.
- **15:** Rohini is the mother of Balarama, Satyabhama a wife of Krishna, Kamsa the king of Mathura who tried to kill
  him. कलि is the Kali age, or strife itself; the text makes the king its person.
- **16:** सत्या is explained by the commentary as सत्यम्, "truth". Akrura and Uddhava are kinsmen and devotees of
  Krishna. The conch has the form of Lakshmi because it was born from the ocean of milk, as she was (commentary).
- **17:** The first half is the conch, called Panchajanya (commentary). In the second half "him" is Krishna as a
  child: from the broken pots of milk and curds in the cowherd women's houses there flowed another ocean of milk.
  दधिग्रहे is "at the taking of the curds"; the commentary speaks of the house (गृहे) of the cowherd women.
- **18:** The great ocean is the ocean of milk, where Vishnu plays (commentary). The commentary compares Bhagavad Gita
  4.8.
- **19:** The accusatives of the first half have no verb; the commentary supplies "one should know the revered
  Krishna". आत्मज is "born of himself", and could also be "his own son". चक्र is "wheel" here and not "discus",
  because the commentary has the wheel of the world (जगच्चक्रम्); the discus of Vishnu is heard in the word too, among
  the other things he carries.
- **20:** Jayanti is by the commentary the time when the Lord appeared. The commentary takes the second half as two
  statements, fire and the sword, and "(a part)" is from there. The words could also be one: "his is Maheshvara,
  blazing like fire, in the form of a sword".
- **21:** The child Krishna was tied with a rope to a mortar by his mother. Kashyapa and Aditi are the father and
  mother of the gods. The second half has accusatives and no verb; the words in parentheses are from the commentary,
  which takes "the dot" (बिन्दु) as the direct sight of the fourth, won at the crown of the head.
- **22:** The commentary: the wise bow because they know that the one Lord is the self of all.
- **23:** Kalika is the goddess Kali. The commentary takes the second half as "whose bow is Sharnga, and whose food is
  maya and the time of autumn and the other seasons": he swallows maya and its works. The words could also be read
  "the bow Sharnga is his own maya".
- **24:** The commentary takes the lotus stalk as the egg of ignorance, the seed of countless worlds. The Bhandira is
  a great banyan tree at Vrindavana. In 16 Sudama is calm, here Narada; the commentary says that this one is Kuchela,
  the poor friend.
- **25:** Vrinda is the goddess of Vrindavana, whom the commentary calls Lakshmi. तस्मात् can be "therefore" or "from
  him"; the commentary has "from him", with "all this" as the subject. The commentary explains सर्वजन्तुप्रकाशिनी as
  showing that no creature exists apart from the Lord; the line keeps the plain sense.
- **26:** "(the place)" is supplied for the genitive. The commentary: with the coming of the Lord, Vaikuntha itself
  appears on earth. The first section and the commentary end here.
- **27:** A second section in prose, on Shesha and his descents. The print's footnote says it was found in two
  manuscripts only; it has no commentary. The 1925 print has only its last words, from सर्वतीर्थफलं लभते on. The son
  of Kadru is Shesha as the serpent, called the maker of grammar and the other sciences; the son of Sumitra is
  Lakshmana, the brother of Rama; the son of Rohini is Balarama, called वासुदेव as the son of वसुदेव. The one born in
  the fourth (Kali) age in a family of Brahmins is not named; a footnote gives another reading, "born of a Brahmin
  woman as a paramahamsa". अहंकार is "the sense of I" as a name and "pride" of the wind. ध्रीयमाणः and आवार्यमाणः are
  passive in form and are taken as active, "holding" and "covering", since they have objects. विप्रीयमाणः, also with
  an object, is "delighting (the Blessed one)" the first time and "delighting in (the treatises)" the second. तेनैव is
  taken with रूपेण, "in that very form"; "together with him" (the Blessed one, Vishnu) is also possible. धर्म is
  "duty" here, and "dharma" in धर्मशास्त्र. निचखान is "dug in, buried". The sentences on study by day and by night are
  worded like Akshamalika and Ganapati.

Places marked as uncertain:

- 1: broken Sanskrit; the speakers, "without fault" and the sense of गण्यन्ते follow the commentary.
- 5: सुता and जप्येन च are taken as the commentary takes them.
- 8: स्वघोऽसुरः is uncertain and the manuscripts differ; taken as "sheer evil", with the name of the demon Agha in
  parentheses.
- 11: the second half has no verb; completed from the commentary.
- 14: जयः is not explained; taken as "the victor" with Mushtika.
- 19, 21: accusatives without a verb; completed from the commentary.
- 20, 23: the commentary's division of the second half was followed; the other division stands in the note.
- 27: no commentary; the passive forms ध्रीयमाणः and आवार्यमाणः are taken as active, and तेनैव as "in that very form".

## Corrections log

- **2026-12-27, ingest.** Two readers transcribed the 27 passages from the page images of the 1923 Adyar print, each
  without seeing the other's work. The script comparison found no difference in any passage.
- **2026-12-27, witness.** The 1925 Nirnaya Sagar print was read twice independently from its page images on
  2026-12-27 and compared by script: 10 passages differ in words (listed under Verification) and the rest only in
  spelling, sandhi, word division and dandas. Of 27 it has only the last words.
- **2026-12-27, meanings.** English lines written.
- **2026-12-29, registration.** The files were built and read through once, and the text registered as unreleased in
  the `reading` layer.
- **2026-12-29, fresh review.** Reviewers who had not worked on the text read every passage, the statuses and the
  commentary printed with the base text. English changed in 1, 2, 8, 17, 21 and 27, for the most part after the
  commentary printed with the text; the notes on these passages and on 24 were completed.

## Not yet done

- **Stage 4:** Index A, Index B, the do-not-use list, MAP rows and caution lines. Caution leads from the translator
  and the fresh review, for whoever writes that list:
  - **1:** Never quote to a child or a young person, to anyone who has been touched against their will, or to anyone
    who is asking about their own body or gender: it speaks of embracing God and of being made women, as a picture of
    devotion.
  - **2:** Never quote to a child, or to anyone who has been touched against their will: it goes on with the talk of
    touch in 1.
  - **13:** Never quote as approval of having many wives or partners, nor to someone hurt by a partner's
    unfaithfulness: the text says that these women are the verses of the Veda.
  - **15:** Never quote to someone who is seriously ill or who cares for a sick person: it calls a demon "the great
    disease", and illness is no demon and no guilt.
  - **27:** Never quote to people of another faith or of none (it says that all heretics were buried), to anyone hurt
    by caste (it speaks of the duties of the four classes), to someone who carries guilt for harm done as if a name
    wiped it out, or to someone who thinks of ending their life ("freed from the bond of the body").
- **Meanings against a public-domain translation**, as was done for the Prashna.
- **Confirm the base print** (Rajesh Namase to decide): the choice of the 1923 Adyar print as the base for this text
  is ours.
