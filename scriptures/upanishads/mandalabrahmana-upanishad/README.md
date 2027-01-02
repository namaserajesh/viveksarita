# Mandalabrahmana Upanishad: the whole text

The *Mandalabrahmana Upanishad*: 89 passages, prose, in one file, [`mandalabrahmana.md`](mandalabrahmana.md).

**Build status.** Stages 1 and 2 (ingest and check) done 2027-01-02 from page images read that day, on the instruction
to add every Upanishad to the reading section (Rajesh Namase, 2026-12-22, GitHub issue #114) and the work list of
2027-01-02 (Rajesh Namase; GitHub issue #235, part E2). The base is the 1920 Adyar print, as that list names it. Stage
3 (meanings) done 2027-01-02: every passage has our one-line English (see Meanings below). Stage 4 (indexes and
caution lines) done 2027-01-02; no MAP row is added and none is proposed (see below). Stage 5 (a fresh-context review)
done 2027-01-02. The introduction below is approved after cross review (see the Corrections log). The text is
registered in `docs/texts.json` with `released: false`.

**Name.** The base print heads the text मण्डलब्राह्मणोपनिषत्, and that is the registry's Devanagari title. The 1925
Nirnaya Sagar print heads it मण्डलब्राह्मणोपनिषत् too, adds ॥ ५० ॥, its number in that book (50), and closes the text
इति मण्डलब्राह्मणोपनिषत्समाप्ता.

**Layer.** Registered in the `reading` layer, so no passage is offered as guidance until a passage is chosen for the
Guide with a `Guide: yes` line.

## Introduction (approved after cross review; Rajesh Namase, 2026-12-29)

> The sage Yajnavalkya asks the sun god Aditya for the truth of the self, what a person truly is (1.1.1). Narayana,
> a name of the god Vishnu, answers (1.1.2). Three more times Yajnavalkya asks "the person in the disk" of the sun
> (2.1.1, 3.1.1, 4.1). The answers lead from rules of life, through lights seen within, to a state "without mind"
> (1.3.1).
> 
> First come eight limbs of yoga, a path of practice: mastery over food and sleep, devotion to a guru, a teacher, a
> long seat, breath held to a count, and samadhi, deep absorption (1.1.2 to 1.1.11). Even breathing, fear and sleep
> are called faults of the body (1.2.1). They are not. A wife is called mud (1.2.3). That is contempt for women, and
> we do not share it.
> 
> Then the sight is set on a light between the brows (1.2.3, 1.2.4), on Kundalini, a power like lightning within
> the body, on colors at the nose and something like sun and flames (1.2.6 to 1.2.11). The eyes do not blink, and
> this is "to be kept secret" (1.3.5). With the breath held, the sacred sound Om is heard (2.2.2).
> 
> None of this is safe to try from a book. Holding the breath or staring can harm, and looking at the sun can blind.
> Such things are learned, if at all, from a qualified teacher, and with a doctor's word where there is illness,
> pregnancy or a past of fits, fainting or psychosis. Lights or sounds that others do not notice need a doctor. No
> one owes silence about harm.
> 
> Then "the mind perishes" (3.1.5). One is "like a dry tree" (3.1.4) and goes about "like a child, a madman or a
> pishacha", a kind of demon (5.7). We praise none of this: someone who becomes confused, goes still or stops eating
> or speaking needs a doctor at once. The world is called false (2.3.5), but pain and loss are real. "Enough of
> birth", one thinks (2.4.3). That is no reason to die. Anyone who thinks of ending their life should talk at once
> to someone they trust or to a crisis line in their country.
> 
> One thinks "I am Brahman", the highest reality (2.4.6, 3.2.1). That sets no person above others. A teacher says
> "You alone are I" and embraces the pupil (3.2.2). No teacher may cross a pupil's bounds.
> 
> A sight is said to end all sins (1.2.6), give powers (1.3.4) or make the world pure (5.9). That is not true.
> Deathlessness (1.2.10), freedom while living (1.4.3), "the highest place of Vishnu" (5.5), and freedom for those
> who serve a renouncer, one who has left home, and for the family (5.9) are promised. We do not promise this.

## Numbering

By passage number (`Mandalabrahmana 1.1.2`). The base print has five parts (ब्राह्मणम्). The first three are divided
into sections (खण्डः), four, five and two of them, and the numbers begin again in each section; the fourth and fifth
have no sections. So 2.4.1 is part 2, section 4, passage 1, and 4.1 is part 4, passage 1. The 1925 Nirnaya Sagar print
numbers only the sections of the first three parts, so quote the Sanskrit with the number.

## Edition and conventions

- **Base:** the text as printed in the 1920 Adyar print (below), the Upanishad's text set in larger type above the
  commentary, printed pp. 273 to 300. It is the base because it numbers its passages, has the commentary and names
  manuscript readings in its footnotes.
- **The scan.** Read from archive.org `wg1249`, leaves n310 to n337 (leaf = printed page plus 37). The year 1920
  stands on the first leaf only (n0).
- **Two reads.** Every passage was read from the page images twice, independently (2027-01-02), by two readers working
  separately, neither opening the other's transcription, the repository or an e-text, both told to copy misprints too.
  Compared by script, the two reads match on every letter of 89 passages but for one blotted sign in 1.2.13; the Check
  line there tells what the ink shows and why the dot is stored.
- **No mark is supplied and no letter corrected from the witness.** The stored text is the base print's throughout.
- **Spelling, sandhi and word division follow the print.** Differences of that kind in the witness are not listed; a
  Check line names every reading that differs in words.
- **Line breaks** follow the print. A hyphen at a line end is the print's.
- **Marks:** each passage ends ॥ N ॥ in Devanagari digits, as the library writes them; the print's dandas inside a
  passage are kept.
- **Not stored:** the peace chant, given by its first words only (पूर्णमदः), the editor's topic headings above the
  passages, his footnotes of variant readings, and Upanishad Brahmayogin's commentary; and, from the 1925 Nirnaya
  Sagar print, the verse between its heading and its chant, the chant before and after the text, and its closing line.

**What only one print has, and other things worth telling.**

- The 1925 print has ॐ before the first word and the chant ॐ पूर्णमद इति शान्तिः before and after the text; the 1920
  print has the chant at the head, without ॐ. The verse बाह्यान्तस्तारकाकारं, which the 1925 print sets before the
  text, opens the commentary in the 1920 print.
- The 1925 print sets 1.1.8 after 1.1.9.
- 1.2.6: the 1925 print lacks "in the middle of it ... equal to ten million lightnings", so that its Kundalini is
  only fine as a lotus fiber.
- 2.1.9: "steadiness of the breath" in the 1925 print, "of the intellect" in the 1920 print, whose footnote gives
  the other reading from four sources.
- 2.1.10: "above that, the disk of the full moon" and "a disk of the splendor of the nine gems" in the 1925 print.
- 2.4.3: the footnote of the 1925 print reads जन्मसंसार, which would join birth and the round of births.
- 2.5.2: "given to moving about in all lands" in the 1925 print.
- 4.3: for "without and within" the 1925 print has, in the second sentence, "within the outer".
- 4.4: "by the sight of each of these marks one comes to have the form of each" in the 1925 print.
- 5.2: "the whole world is the field of thought" in the 1925 print.
- The 1925 print marks no fifth part: after the end of the fourth it goes on without a number. The 1920 print gives
  the fifth part its heading.
- Likely misprints of the 1925 print: याज्ञवल्यो in 1.1.1, शान्तो भवी in 2.1.8, सवर्ण in 2.2.1, कैवल्यद्योतिः in
  2.3.1, जाग्रन्निन्दान्तः in 2.3.2, पापफलनरकादिमांस्तु in 2.4.2.
- निश्वास and निःश्वास (1.2.1, 3.1.4) and तटित् and तडित् (2.1.2) are two spellings of one word and are not counted
  as differences.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *The Yoga Upanishads* with the commentary of Sri Upanishad-Brahma-Yogin, ed. A. Mahadeva Sastri, Adyar Library, Madras, 1920 (edition `adyar-yoga-upanishads-1920`), this text on printed pp. 273 to 300, read from the page images of archive.org `wg1249` (leaves n310 to n337) | Public domain (published 1920); the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | *Ishadyashtottarashatopanishadah* (the 108 Upanishads in one volume), ed. Vasudev Laxman Shastri Panshikar, third edition, Nirnaya Sagar Press, Bombay, 1925, archive.org `Ishadi108Upanishads1925INirnaySagarPress`, this text on printed pp. 298 to 303 (leaves n310 to n315; leaf = printed page plus 12), page images read twice independently on 2027-01-02 | Public domain by the library's pre-1930 rule; compared, its readings recorded and never adopted |

No e-text was used for the text, and none was opened by the readers.

## Verification

| Status | Count |
|---|---|
| print-checked | 0 (not given in this round: the highest status used is witness-checked) |
| witness-checked | 89 (the witness differs in words in 33, with the base kept and the reading on the Check line; in 56 the two prints agree in words) |
| single-source | 0 |
| doubtful | 0 |

A difference of spelling, sandhi, avagraha, word division, danda or question mark in the witness is not counted; a
different letter in a word is, a likely misprint in either print included (the stricter reading of the rule, as in the
Prashna), and so is a compound in one print against separate inflected words in the other. Both readers of the witness
transcribed it separately. The page or pages named for the witness are those of its own passage that holds the words,
so two neighboring passages here can name the same page turn.

**Passages where the witness differs in words, the base kept:** 1.1.1, 1.1.2, 1.1.5, 1.2.5, 1.2.6, 1.2.9, 1.2.13,
1.3.1, 1.3.4, 1.3.5, 1.4.3, 2.1.4, 2.1.6, 2.1.8, 2.1.9, 2.1.10, 2.2.1, 2.2.2, 2.2.5, 2.3.1, 2.3.2, 2.3.7, 2.4.2,
2.4.3, 2.4.4, 2.4.6, 2.5.2, 3.1.3, 3.2.1, 4.3, 4.4, 5.2, 5.8. Each reading is on that passage's Check line.

## Meanings

Each passage carries one line of our own plain English (`EN (ours)`), written fresh from the Sanskrit on 2027-01-02
with the printed commentary open beside it; the commentary is named in the notes and not stored. No translation was
opened while writing, and the lines have not yet been compared with a public-domain translation; that comparison is
listed under Not yet done.

Terms fixed for this text: मण्डल is "disk", of sun, moon and fire and also in मण्डलपुरुष, "the person in the disk",
and अखण्डमण्डल, "unbroken disk"; आदित्य is "Aditya" as the one spoken to, and "sun" in चिदादित्य, "the sun of
consciousness"; यम is "restraint", नियम "observance"; प्राणायाम is "breath control"; पूरक, कुम्भक, रेचक are "the
breathing in, the holding, the breathing out"; प्रत्याहार is "withdrawal"; धारण is "concentration"; समाधि is
"samadhi"; विषय is "object"; चेतस्, चित्त is "thought", मनस् "mind"; संकल्प is "intention"; तारक is "the taraka", that
which carries across, as in the Advayataraka; लक्ष्य is "mark"; लक्षण is "description", in 2.1.5 "sign"; दृष्टि is
"sight"; मूलाधार is "the root support"; ब्रह्मरन्ध्र is "the opening of Brahman"; व्योमन् is "sky", आकाश "space";
पराकाश is "the higher space" and परमाकाश "the highest space", since 4.2 counts the two as different (outside such
lists पर alone is "highest", as in परं ब्रह्म; the 1925 print has the two words the other way round in 3.1.3 and
3.2.1); कालानल is "the fire of the end of time"; अमनस्क is "without mind", and as a noun "that which is without mind";
उन्मनी is "the state beyond mind (unmani)"; मनोन्मनी is "the mind's state beyond mind (manonmani)"; लय, विलय is
"dissolution"; मनोनाश is "the mind perishes"; शाम्भवी is "the Shambhavi", खेचरी "the Khechari"; प्रणव is "Om"; ध्वनि
is "noise"; नाद, बिन्दु, कला is "sound, point, part"; भावना is "dwelling on"; वृत्ति is "movement (of thought)";
प्रपञ्च is "the spread-out world"; साक्षिचैतन्य is "the witness consciousness"; कैवल्य is "aloneness"; भावाभाव is
"existence and nonexistence"; अखण्ड is "unbroken"; परिपूर्ण is "completely full", सर्वपरिपूर्ण "full of all"; तुरीय is
"the fourth"; तुरीयातीत is "beyond the fourth"; प्रवृत्ति, निवृत्ति is "activity, turning back"; वासना is "latent
impression"; अहंकार is "ego"; अमृत is "nectar" where it is drunk or bathed in, and अमृतत्व "deathlessness"; कृतार्थ is
"one who reaches the goal"; कृतकृत्य is "one who has done what was to be done"; सहज is "inborn"; योगनिद्रा is "the
sleep of yoga"; अवधूत is kept. The library's shared choices hold for ब्रह्म "Brahman", आत्मन् "self", पुरुष "person",
जीव "living being", संसार "round of birth and death", जीवन्मुक्त "liberated while living" and सच्चिदानन्द "being,
consciousness and bliss". Words in parentheses are supplied, or give the Sanskrit name beside its English. "The
commentary" is that of Upanishad Brahmayogin in the 1920 Adyar print.

**How the numbers match.** The Adyar print numbers every short passage. The witness numbers only the sections of the
first three parts, sets the fourth part as one passage and gives the fifth no number and no heading. Each passage
here is compared with the stretch of the witness that holds the same words.

**Words shared with other stored texts.** Found by searching the stored Sanskrit. The nearest text by far is the
Advayataraka: our 1.2.4 is near its 2; 1.2.6 and 1.2.7 are near its 5; 1.2.8 to 1.2.10 its 6; 1.2.11 to 1.2.13 its
7; the verse of 1.3.1 is that of its 8, and the rest of 1.3.1 is near its 10; 1.3.2 is the last sentence of its 10;
1.3.3 and 1.3.4 are near its 11; 1.3.5 its 12; 1.3.6 and 1.4.1 its 13. The English is the same where the words are
the same. Advayataraka 7 has the five spaces as 1.2.13 has them, and calls the second परमाकाश.
Other passages: the opening of 1.1.1 is nearly that of Akshi 1.1, with Samkriti there and Yajnavalkya here. 1.1.9 is
a changed form of Yoga Sutra 3.2. 1.4.1 has words of Kaivalya 7 (the companion of Uma, blue-throated, at peace) and
of Katha 2.1.12, 2.3.17 and Shvetashvatara 3.13 (the person the size of a thumb). The twenty-fifth and twenty-sixth
of 1.4.3 are named in Mandukya Karika 2.26 and, for the second, Mantrika 14. The lamp in a windless place in 2.3.1
and 3.1.3 is also in Paingala 3.4 and Gita 6.19. The list of 2.4.1 is in Gopala Tapini 2.64, and its first four
members are in Sarvasara 1, Shariraka 14 and elsewhere. "All this is what this self is" in 2.4.6 is Brihadaranyaka
2.4.6 and 4.5.7. "I am Brahman" with "has done what was to be done" in 3.2.1 is near Annapurna 4.28 and Paramahamsa
4. 5.1 has the thought of Amritabindu 2. The end of 5.5 is the end of Nadabindu 47, first half, and of Katha 1.3.9,
and its last words open Rigveda 1.22.20 (stored in Muktika 2.2.77 and elsewhere). The child, the madman and the
pishacha of 5.7 are in Turiyatita 1 and Dattatreya 2.1. "Carries a hundred and one (generations of the) family
across" in 5.9 is Paingala 4.2.
Near in sense, in other words: 2.1.10 and 2.2.1 are near Shvetashvatara 2.11, which the commentary quotes on 2.1.10;
2.2.5 is near Paramahamsa 4, where there is no calling and no sending away; 2.3.3 is near Mandukya Karika 3.35, on the
mind in deep sleep and the restrained mind; "once for all" in 2.3.5 is also in Mandukya Karika 3.36 and 4.81,
Chandogya 8.4.2, Annapurna 5.56 and Muktika 2.2.73; the perishing of the mind in 3.1.5 is treated in Annapurna 4.14 to
4.18 and Muktika 2.2.32 to 2.2.35; 3.1.4 is near Nadabindu 52 to 54 (like one dead, like a piece of wood). The
Mahavakya, the Pashupatabrahma and the Maha have no passage of this text.

Notes on single lines:

- **1.1.1:** भगवन्नादित्यात्मतत्त्वम् is divided भगवन् आदित्य आत्मतत्त्वम्, "Blessed Aditya ... the truth of the
  self". It could also be "the truth of the self of Aditya". "(and said)" is supplied. Narayana in 1.1.2 is the same
  one: the commentary has him dwell in the disk of Aditya.
- **1.1.2:** "(now)" is supplied. The commentary says that the knowledge meant is, all is Brahman alone.
- **1.1.3:** विषयेन्द्रियनिग्रह is literally "restraint of objects and senses"; the commentary counts four
  restraints.
- **1.1.4:** वस्तु, "the thing", is for the commentary the reality, Brahman, which comes as happiness by the grace
  of scripture and teacher. In plain words it can also be whatever comes of itself. The commentary counts nine
  observances. Its "coming to rest of the mind" is the firm view that there is no mind apart from the self.
- **1.1.5:** वृत्ति is, in the commentary, the movement of thought that arises with ease on such a seat; the line
  has the plain sense, keeping to it. The 1925 print has "and a garment of rags" for "staying long".
- **1.1.6:** The text gives numbers and no unit. The commentary says measures (मात्रा).
- **1.1.8:** In the 1925 print this passage stands after meditation, 1.1.9, so that the order is withdrawal,
  meditation, concentration, samadhi.
- **1.1.9:** "One" stands for एक in एकतानता. The commentary compares the one space in many pots and bowls.
- **1.1.10:** विस्मृति is forgetting. The commentary: the group of three, the one who meditates, the meditating and
  what is meditated on, is swallowed up.
- **1.2.1, 1.2.2:** The five remedies answer the five faults in order. For breathing the commentary thinks of breath
  control, of which light food is a sign, and sleep is for it the sleep of ignorance. So the text calls plain
  breathing and sleep faults of the body.
- **1.2.3:** दारपङ्क is "whose mud is a wife"; so the line seems to have men in mind. Our line leaves the words as
  they stand. "The crawling things" are the snakes and the like of the sea.
- **1.2.5:** उपायं is neuter here; the commentary supplies "know".
- **1.2.6:** The second तत् is read as Kundalini, with Advayataraka 5; the commentary says that it is the space in
  the middle of her that is seen. आ and पर्यन्तम् both mark the end point.
- **1.2.7:** उन्मीलित is literally "opened"; the commentary says outright that the ears are closed by the two
  forefingers. The words in parentheses are those of Advayataraka 5.
- **1.2.8:** व्योमत्व is "the state of sky", where Advayataraka 6 has "sky". The commentary takes blue and yellow as
  the two main colors and the others as lesser ones, which explains the word "pair".
- **1.2.9:** The commentary explains that the sight is then fixed on the rays.
- **1.2.10:** "(When)" answers the word "then". The commentary supplies the same.
- **1.2.11:** The commentary has the yogi look at the open space a little way in front. "(it)" is the mark.
- **1.2.13:** As in Advayataraka 7 the verb has no subject; "it" is the mark or the sight of it.
- **1.3.1:** The commentary takes the taraka with form as what lies from the root support to the ajna wheel, and the
  one without form as what lies from there to the thousand-spoked.
- **1.3.4:** अणिमादि: becoming minute is the first of the wonder-working powers.
- **1.3.5:** लक्ष्येऽन्तर्बाह्यायां दृष्टौ is taken as "when the sight, within and without, is on the mark". The
  commentary quotes a verse: the mark within, the sight without, and no closing and opening. तत्पूजनं is "the
  worship of it"; the commentary says "the worship of that yogi", and Advayataraka 12 says that too.
- **1.3.6, 1.4.1:** जलज्योतिः is "the light of water"; a manuscript in the footnote has ज्वल, "blazing light", the
  reading of Advayataraka 13. The commentary gives the views to yogis, to Vaishnavas ("others"), to Shaivas ("some")
  and to those who meditate on the small space in the heart ("certain people").
- **1.4.2:** वा, "or", hangs loose; it is taken as opening the second sentence. The commentary passes over it.
- **1.4.3:** The twenty-four are, in the commentary, the five senses, the five organs of action, the five breaths,
  the five elements and the four inner instruments.
- **1.4.4:** The commentary says that the person gives up even the notion of being liberated while living and then
  is Brahman.
- **2.1.1:** The commentary says that Yajnavalkya knew, and asked for the sake of slower minds.
- **2.1.2:** "(It is)" is supplied. The four seats are, in the commentary, waking, dream, deep sleep and the fourth,
  or the gross and the other three parts of ignorance. तद्वत् is "in like manner".
- **2.1.5:** "(there is)" is supplied; the commentary has the disks seen by one who practices the shanmukhi of 2.2.2.
- **2.1.6:** The new moon, the first day after it and the full moon name how far the eyes are open. दृष्टि is
  feminine, and त्रयो is masculine; the 1925 print has "three forms", feminine.
- **2.1.8:** शाम्भवी is "of Shambhu", खेचरी "she who moves in the sky". The commentary says that in the end the two
  have one mark. The 1925 print has शान्तो भवी, a likely misprint.
- **2.1.10:** तारकवत् is, in the commentary, like a star; the diamond mirror is there "like a polished diamond and
  like a mirror".
- **2.2.1:** पश्चिमाभिमुख is "facing to the west", and can also be "facing backward". The commentary takes it as the
  inward light (प्रत्यक्). It reads the point as the mind, the sound as the intellect and the part as the great
  principle.
- **2.2.2:** षण्मुखीकरण is literally "making six-faced". The commentary calls it the way of hatha yoga. We do not
  explain it. "The noise of Om and others" keeps आदि.
- **2.2.3:** कर्म is both "action" and "rite": morning and evening are the times of the daily rites. The commentary
  takes it so.
- **2.2.4:** The commentary takes sound and time as names and what is named, and day and night as the three states.
- **2.2.5:** The steps are those of worship before an image, each turned inward. तस्य, "that", is what is without
  mind, which for the commentary is Brahman. "(of the god)" and "(it)" are supplied.
- **2.3.1:** The group of three is, in the commentary, the one who meditates and the two others.
- **2.3.2:** जाग्रन्निद्राऽन्तपरिज्ञान is a hard compound: "full knowledge of the end of waking and sleep". अन्त can
  also be "inside". The commentary says only that one who knows Brahman not wholly is meant here, a knower and not
  yet Brahman itself.
- **2.3.3:** "(in deep sleep the mind)" is supplied; the two reasons fit deep sleep alone.
- **2.3.4:** The compound before साक्षिचैतन्ये is long. Its sense: the witness consciousness is at one with an
  unbroken movement of thought that has the form of Brahman.
- **2.3.5:** "(the mind)" and "(the world)" are supplied with the commentary. तत्, "that", is Brahman.
- **2.3.6:** "In that person's hand" keeps the image of करे स्थिता.
- **2.4.3:** The line has अलम् twice, "enough of". The commentary speaks of someone who by God's grace is weary of
  the round of births.
- **2.4.4:** A very long sentence, in which the speaker turns to "I". सुषुप्त्यवस्थायामुक्त is divided
  सुषुप्त्यवस्थायाम् उक्त, "told of in the state of deep sleep"; the 1925 print sets सुषुप्त्यवस्थाया मुक्त, "freed
  from the state of deep sleep", with the same letters. परं तु is taken as "but"; the commentary takes परं as the
  highest Brahman, which is left over. जातिविवेक is, there, the discernment that for me there is no birth. The 1925
  print has जातविवेकः, "one in whom discernment has arisen". Taijasa and Prajna are the names of the self in dream and
  in deep sleep; "both" are waking and dream. "(I thought,)", "(This is)" and "(Knowing,)" are supplied. The four
  means are those of Muktika 1.2.6.
- **2.5.1, 2.5.2:** To cast the point into the sky of the highest self is, in the commentary, to dissolve the mind
  in the space of consciousness; the sleep of yoga is samadhi without distinctions.
- **3.1.3:** One sentence. तत्प्रत्ययलक्ष्याणि is taken as "the marks that give certainty of it". गुहाविहरण is
  construed with the commentary as "the one who moves about in the cave" of the intellect, and not as the act.
  "(with it)" is supplied.
- **3.1.4:** The commentary explains: as in a faint and in sleep there is no breathing and no wish at work. The text
  does not teach holding the breath here; it describes a state.
- **3.1.5:** मनोनाश is made neuter in the text.
- **3.1.6:** The commentary says that this is for the case that the mind comes out again.
- **3.2.2:** A verse. The speaker who embraces the pupil is, in the commentary, the person in the disk, and the
  pupil is Yajnavalkya.
- **4.3:** The commentary joins the five with five kinds of being: the inert, delusion, play, the eternal and the
  threefold one.
- **4.5:** A verse. The commentary: six wheels from the root support on, and three more at the palate, the space
  above it and the brows. It does not list the six supports.
- **5.3:** "Me" is the person in the disk, as the highest self.
- **5.4, 5.5:** Two verses. अनाहत, "unstruck", is the sound that no blow makes, heard within. "(where)" is supplied;
  the commentary has it. व्यसन, "fall", is taken with the commentary as destruction.
- **5.7:** जडवृत्त्या is "in a dull manner". The commentary gives the reason that such a person has no wish to make
  their own greatness known. Pishacha is a kind of demon or ghoul.
- **5.8:** अजाड्यनिद्रा is "sleep without dullness", in the commentary samadhi without distinctions; it could also be
  "no dullness and no sleep". अज्ञात, "not known", is what speech and mind cannot reach, in the commentary. The 1925
  print has ज्ञात, "known".
- **5.9:** तद्दर्शनेन is "by the sight of that person": it may be seeing that person or being seen by them, and the
  commentary has the second. "(generations of the)" is supplied, as in Paingala 4.2.

Places marked as uncertain:

- 1.1.1: whose self, the self or Aditya's.
- 1.2.7: उन्मीलित of the ears.
- 1.2.11, 1.2.13: what the "it" is.
- 1.4.2: the loose वा.
- 2.2.1: west, or backward.
- 2.3.2: अन्त in the compound.
- 2.4.4: उक्त or मुक्त; परं तु; जातिविवेक.
- 3.1.3: तत्प्रत्ययलक्ष्याणि and गुहाविहरणम्.
- 5.8: अजाड्यनिद्रा; "not known" or "known".
- 5.9: seeing or being seen.

## How to use a line

0. **Only where the audience shares the tradition** (Rajesh Namase, 2026-11-09). The Mandalabrahmana Upanishad
   teaches a yoga of inner light, given by the person in the disk of the sun, with the self as Brahman, and it rests
   on the Upanishads' own belief; in a mixed-faith thread, use the references in `../../../sayings/` instead.
1. Pick a line from Index A for a group, or the one from Index B for your own decisions; open
   [`mandalabrahmana.md`](mandalabrahmana.md), copy the Sanskrit exactly (a hyphen at a line end is the print's;
   leave it out and join the word), and give the reference and our meaning in the same message. Quote only the words
   the row gives. The meaning beside them is the part of our own line that goes with those words.
2. Format: `Mandalabrahmana 2.1.1: "मया तन्न ज्ञातम् । तद्ब्रूहि मह्यम्" (I have not understood that. Tell it to
   me).` Always give all the numbers: 1.2.1, 2.1.1 and 2.2.1 are three different places, and parts 4 and 5 have two
   numbers only.
3. Hard lines apply: a line supports the point and never labels a person. Never say of anyone that they are "a yogi in
   name only" (4.5), and never call a person a madman or a pishacha (5.7), also as a joke. Leave out "a wife the mud"
   (1.2.3). In 1.1.4 leave out all but the words of Index B.
4. **No one is ever told to try a practice from these lines.** That holds for the long seat, the count of the breath,
   the gaze at the brows, the nose or the sky, the eyes held open, the fingers at the ears and the wish to be
   "without mind". If someone asks how it is done, do not explain it from this text: say that it is not safe to try
   from a book, and point to a qualified teacher and a doctor. No line here is leave to look at the sun.
5. **Lights, sounds and voices are not explained from this text.** If a person sees lights, colors or figures, or
   hears sounds or voices, that others do not, never answer with 1.2.6 to 1.2.13, 1.4.1, 2.1.10, 2.2.1 or 5.4. Help
   them to a doctor, and soon if it came suddenly.
6. **A person who goes still, no longer speaks, eats or sleeps, or becomes confused is not in a holy state to be left
   alone.** Never explain it from 2.2.5, 3.1.4, 5.7 or 5.8. The people close to them should call a doctor at once. If
   the person does not respond or does not breathe, call the local emergency number.
7. **Never bring this text to someone who thinks of dying, is dying or is bereaved.** Its talk of a mind dissolved, a
   world that is false and "Enough of birth" (2.4.3) is not for them. Stay with the person if you can, and help them
   reach someone they trust or a crisis line in their country, at once. If they are in danger now, call the local
   emergency number.
8. **The promises are the text's, not ours, and no teacher stands above question.** Never repeat 1.2.6 as if a sight
   cleared a wrong, or 5.9 as if serving a person set anyone free or made up for a family that was left. Never use
   1.1.4, 1.3.5, 2.5.1, 3.1.2, 3.2.2 or 5.9 to ask for obedience, secrecy, money or the body.

## Index A: for groups (each passage witness-checked or better; meanings are ours)

| Situation in a thread | Passage | Line to quote | Our meaning |
|---|---|---|---|
| In a study group someone is ashamed to say that they did not follow what was explained | **2.1.1** | मया तन्न ज्ञातम् । तद्ब्रूहि मह्यम् | I have not understood that. Tell it to me. Quote these words only. A great sage says them: one may ask again. Do not go on to the answer in 2.1.2 and after it |
| In a study group someone has forgotten what was read last time and hesitates to ask | **3.1.1** | विस्मृतं पुनस्तल्लक्षणं ब्रूहीति | is forgotten. Tell me its description again. Quote these words only. What is asked for is left out on purpose; do not go on to 3.1.2. Not to or about someone who is losing their memory |
| A group that shares the tradition meets the words "the fourth" in another text and asks what is being counted | **2.4.1** | पञ्चावस्थाः जाग्रत्स्वप्नसुषुप्तितुरीयतुरीयातीताः | There are five states: waking, dream, deep sleep, the fourth and what is beyond the fourth. The whole passage. It is a list of names and asks nothing of anyone. Do not go on to 2.4.2, and never use it to place a person in a state |

## Index B: personal counsel (for one's own decisions; not for quoting at a person)

| Situation | Passage | Line | Our meaning |
|---|---|---|---|
| I am telling how something happened, and am tempted to leave out my own mistake | **1.1.4** | सत्यमार्गानुरक्तिः | love for the path of truth. Take these words only. The text counts it among the observances. It is a measure for what I say about myself. It does not ask me to tell a truth that would put me or another person in danger |

## Do not use in groups

These passages stay readable in the Reading Room. Each one below carries its "Do not use in groups" line in its
block, with its row in `docs/caution-labels.tsv`; the text's `reading` layer also keeps every passage out of
guidance until a passage is given a `Guide: yes` line. The whole text speaks from within one faith; rule 0 above
covers that, so it is not listed as a reason here.

| Passages | Why |
|---|---|
| 1.1.3, 1.2.1, 1.2.2 | Mastery over food, sleep, cold and heat, and breathing, fear and sleep called "faults" of the body: not safe to try from a book. Never to someone with an eating disorder, who hardly sleeps, who hates or hurts their own body or who thinks of dying. Breathing and sleep are good. Never guidance |
| 1.1.4 | "Devotion to the guru", "dwelling in solitude" and "dispassion": they can bind a person to a teacher or cut them off from others. In Index B for the words "love for the path of truth", as private counsel only |
| 1.1.5, 1.1.6 | A long seat, and a count with a long holding of the breath: not safe to try from a book, least of all with an illness of the heart, lungs or eyes, with high blood pressure, in pregnancy, or after fits, fainting or psychosis. 1.1.6 is also never for someone who thinks of dying or of hurting themselves. Never guidance |
| 1.1.7 to 1.1.10 | The mind turned away from the senses, one consciousness in all bodies, and the meditation forgotten: never to someone who feels numb or unreal, is in psychosis or mania, or is losing their memory. Never guidance |
| 1.1.11 | "A share in liberation" for knowing the limbs: a promise we do not make, least of all to someone dying, bereaved, in despair or thinking of dying. Never guidance |
| 1.2.3 | "A wife the mud": contempt for women, and a ground for leaving a family. It ends in a practice of the gaze that is not safe to try from a book. Never guidance |
| 1.2.4, 1.2.5, 1.3.2, 1.3.3 | The sight set on a light between the brows and on the marks: not safe to try from a book, and harmful with fits, migraine, an eye disease or psychosis. Never guidance |
| 1.2.6, 1.2.7 | Kundalini seen within, fingers at the ears, a sound and a blue light: not safe to try from a book, and harmful to someone who hears voices or sees lights. That "all sins come to an end" is not true. Never guidance |
| 1.2.8, 1.2.9, 1.2.11 | Colors at the nose, rays in the sky, and something like the morning sun: staring harms, and looking at the sun can blind. Lights and flashes can be a sign of illness and make no one a yogi. Never guidance |
| 1.2.10 | A light above the head, and "deathlessness" for seeing it: never to someone ill, dying, bereaved, in mania or thinking of dying. Not safe to try from a book. Never guidance |
| 1.2.12, 1.4.4, 4.4 | One takes on the form of the light or the space that was seen: it can feed mania or psychosis. Never guidance |
| 1.2.13, 1.2.14, 2.1.9 | Practice of the gaze praised for what it brings, from "the fire of the end of time" to a steady mind: not safe to try from a book, and no cure for an ill mind. Never guidance |
| 1.3.1 | The later yoga "without mind": to someone numb, depressed or losing their memory it praises the illness. Never guidance |
| 1.3.4, 1.3.5 | A light above the palate that gives powers, and a sight without blinking, kept secret and worshiped: not safe to try from a book. The powers are not true, and secrecy can shield harm. Never guidance |
| 1.3.6, 2.1.2, 3.1.2 | Known only to great seers, "deeply hidden", "a great secret": it can quiet a question, hide a harm or feed the belief of being chosen. Never guidance |
| 1.4.1, 2.1.5, 2.1.10, 2.2.1, 4.3 | Figures within the head, disks of fire and sun, stars, smoke, sparks and darkness: never to someone who sees such things, for they can need a doctor. No leave to look at the sun. Never guidance |
| 1.4.2, 1.4.3, 3.1.6 | All is the self, "I am the twenty-sixth, the highest self", "You alone are I": it can feed the belief of someone in mania or psychosis that they are God, or be used to claim a person. Never guidance |
| 2.1.4, 2.1.8, 2.3.1, 2.3.3 to 2.3.7 | The world or the mind dissolved, "the light of aloneness", the world false, intentions destroyed, existence given up: never to someone who thinks of dying, feels unreal, or is depressed, grieving or in psychosis. Pain and loss are real. Never guidance |
| 2.1.6, 2.1.7 | The eyes held open by a rule, and the sight on the tip of the nose until darkness comes: not safe to try from a book. Never guidance |
| 2.2.2 | The breath held, the gaze fixed and the fingers used until the mind dissolves: not safe to try from a book. Never to someone who thinks of dying or of hurting themselves. Do not explain the steps. Never guidance |
| 2.2.3 | "No stain of action is on that person": never to excuse a wrong, and never to praise someone who in an illness has stopped caring for themselves. Never guidance |
| 2.2.4, 2.2.5 | Beyond day and night, without thoughts, all action cast off, unmoving, silent: praise of what can be a grave illness. A person who stops speaking, moving or eating needs a doctor at once. Never to someone who thinks of dying. Never guidance |
| 2.3.2 | "The end of waking and sleep": never a reason to stay awake, and never to someone in mania. Never guidance |
| 2.4.2 | "Hell and the rest, the fruit of sin", and heaven: it can frighten a child, someone full of guilt, the dying or the bereaved. Never guidance |
| 2.4.3 | "Enough of birth", and a turning away from the world. Never to someone who thinks of dying; it is no reason to die, and help is there. Never to lead anyone away from their family. Never guidance |
| 2.4.4, 2.5.1, 2.5.2 | Turning to a guru, "there is nothing other than me", and a yogi praised by all as Brahman: it can bind a person to a teacher and feed mania or psychosis. Never guidance |
| 2.4.5, 5.1 to 5.3 | The mind as the cause of bondage, and its dissolution practiced: never to someone with an illness of the mind, or who is mistreated, as if their own mind were to blame, and never to someone who thinks of dying. Never guidance |
| 2.4.6, 3.2.1 | "I am Brahman", the world and the senses laid aside, and "what was to be done" done: never to someone in mania or psychosis, or who thinks of dying. Never guidance |
| 2.5.3 | "Sunk in that sea of bliss": never to someone who thinks of dying. Never guidance |
| 2.5.4 | "Indra and the others have very little bliss": it belittles gods whom people worship. Never guidance |
| 3.1.3 to 3.1.5 | Senses that waste away, a body "like a dry tree" and a mind that perishes: never to someone who thinks of dying or of hurting themselves, or who is losing their senses or memory. A person who does not respond needs emergency help at once. Never guidance |
| 3.2.2 | A teacher who says "You alone are I" and embraces the pupil: never to take away the bounds between teacher and pupil, and never to someone harmed by a teacher. Never guidance |
| 4.5 | "A yogi in name only": a slight to a beginner. Never guidance |
| 5.4 | A sound that no blow makes, and a light within it: never to someone who hears voices or has ringing in the ears. Never guidance |
| 5.5, 5.6 | The dissolution of the mind as "the highest place of Vishnu" and "the highest truth": never to someone who thinks of dying, is dying or is bereaved. We do not promise such a place. Never guidance |
| 5.7 | To go about "like a child, a madman or a pishacha": never to call an illness holy, to mock the ill, to keep anyone from care or to excuse a teacher. Never guidance |
| 5.8 | Little urine and stool, little eating, no moving of sight and breath, praised as gains: these can be signs of a grave illness. Never to someone with an eating disorder, or who hurts their own body or thinks of dying. Never guidance |
| 5.9 | A world made pure by a sight, freedom for serving a person, and a whole family freed: it can bind and take, and it gives those left behind and the bereaved a promise that we do not make. Never to someone who thinks of dying. Never guidance |

The rest of the text (1.1.1, 1.1.2, 2.1.1, 2.1.3, 2.4.1, 3.1.1, 4.1, 4.2) carries no caution: questions, an opening, a
boat as a picture, and two lists of names.

**Leads tested.** Every lead of the notes was tested against its passage. Two were not taken over: the lead on 2.1.3,
because the world dissolved stands in 2.1.4 alone and 2.1.3 only says by whom the mark is to be known; and the lead on
4.2, which only names the five spaces, while their darkness and fire stand in 4.3. Two cautions were added on reading
every passage: 1.1.9, whose one consciousness in all bodies can feed the feeling that thoughts pass between people,
and 2.1.2, with its lightning and its "deeply hidden". Many were widened to a person who thinks of dying where the
line could hurt such a reader: 1.1.3, 1.1.4, 1.1.11, 2.1.4, 2.1.8, 2.2.4, 2.2.5, 2.3.1, 2.3.4, 2.3.5, 2.4.2, 2.4.6,
3.1.3, 3.2.1, 5.1, 5.2, 5.3 and 5.9. 3.1.4 and 5.8 describe a state and teach no practice, so they carry the label
about dying and not the one about breath or body practice. 1.1.3 and 1.2.2 carry both, since they give rules for food
and sleep.

**MAP candidates.** No row is added to `MAP.md` yet. None is proposed: 2.1.1 and 3.1.1 are fit for a study group only,
and 2.4.1 is a list of names.

**Guide lines.** None is added or proposed; choosing them is for Rajesh Namase.

## Corrections log

- **2027-01-02, ingest.** Two readers transcribed the 89 passages from the page images of the 1920 Adyar print, each
  without seeing the other's work, and the two reads were compared by script (they differ in one sign in 1.2.13).
- **2027-01-02, witness.** The 1925 Nirnaya Sagar print was read twice independently from its page images and compared
  by script: 33 passages differ in words (listed under Verification) and the rest only in spelling, sandhi, word
  division and dandas.
- **2027-01-02, meanings.** English lines written from the Sanskrit, with the printed commentary open.
- **2027-01-02, stage 4.** Added by another writer: the introduction, How to use a line, the indexes, the do-not-use
  list and a caution line in the block of 81 passages, with the rows for `docs/caution-labels.tsv`.
- **2027-01-02, registration.** The text registered as unreleased in the `reading` layer.
- **2027-01-02, review.** A fresh reviewer who had written none of the text compared every passage with the page,
  every English line with the Sanskrit, and the introduction, the indexes, the cautions and this file with the
  passages. It found 8 points that had to change and 16 that could be better, and no wrong letter; all are answered.
  With that the introduction is approved after cross review, by the rule of 2026-12-29 (Rajesh Namase).

## Not yet done

- **MAP rows:** none, and none is proposed; the reason is given above, under Do not use in groups.
- **Meanings against a public-domain translation**, as was done for the Prashna.
