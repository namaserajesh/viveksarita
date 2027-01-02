# Yogachudamani Upanishad: the whole text

The *Yogachudamani Upanishad*: 121 passages, verse, with some prose, in one file,
[`yogachudamani.md`](yogachudamani.md).

**Build status.** Stages 1 and 2 (ingest and check) done 2027-01-02 from page images read that day, on the instruction
to add every Upanishad to the reading section (Rajesh Namase, 2026-12-22, GitHub issue #114) and the work list of
2027-01-02 (Rajesh Namase; GitHub issue #235, part E2). The base is the 1920 Adyar print, as that list names it. Stage
3 (meanings) done 2027-01-02: every passage has our one-line English (see Meanings below). Stage 4 (indexes and
caution lines) done 2027-01-02; no MAP row is added and none is proposed (see below). Stage 5 (a fresh-context review)
done 2027-01-02. The introduction below is approved after cross review (see the Corrections log). The text is
registered in `docs/texts.json` with `released: false`.

**Name.** The base print heads the text योगचूडामण्युपनिषत्, and that is the registry's Devanagari title. The 1925
Nirnaya Sagar print heads it योगचूडामण्युपनिषत् too, adds ॥ ४८ ॥, its number in that book (48), and closes the text
इति योगचूडामण्युपनिषत्समाप्ता.

**Layer.** Registered in the `reading` layer, so no passage is offered as guidance until a passage is chosen for the
Guide with a `Guide: yes` line.

## Introduction (approved after cross review; Rajesh Namase, 2026-12-29)

> This Upanishad, the "crest jewel of yoga", teaches a discipline of body, breath and mind (1). It calls itself
> hidden (1). No secret binds a person who is being harmed. Its yoga has six limbs: posture, holding back the
> breath, withdrawing the senses, concentration, meditation and samadhi, in which, it says, is a highest light (2,
> 113).
> 
> It pictures the body with wheels (chakras), at anus and penis too (4 to 12), and with channels and airs (15 to
> 26). This is not anatomy. The living being, it says, always repeats "hamsa", swan, in the breath, and merely
> intending this frees from all sins (32 to 34). That is not true: a wrong remains to be put right.
> 
> With a sleeping power, Kundalini, it says, the yogi should "break open" the door of liberation, freedom from
> birth and death (38, 39). We do not promise this. Its practices drive the breath upward (40), ask for a chaste
> life and a narrow diet (41 to 43), tighten anus, belly and throat with locks (46 to 51), turn back the tongue
> (52), press the body in the "great seal" (66) and hold the breath by counts, to sweat and trembling (95, 103 to
> 105). None of this is safe to try from a book: holding the breath, staring or forcing the body can harm. A
> person learns such things, if at all, from a qualified teacher, and with a doctor's word in illness or pregnancy
> or after fits, fainting or psychosis.
> 
> The old become young, it says (47); there is no illness, death, sleep or hunger (53); no food harms (68);
> illness comes to those without breath control (116). None of this is true. Wrong breathing, it warns, brings
> illness (117). Semen kept in, it says, takes away the fear of death (58), and its joining with the female fluid
> gives "a divine body" (60 to 63). That is not true. Losing semen harms no one, and neither fluid is shameful.
> 
> Om, the sacred syllable, it says, is the highest reality, Brahman (72); gods arise from it and dissolve in its
> letters (76 to 78). Whoever always repeats it, it says, is not stained by sin (88), and breath control burns
> grave sins (108). That is not true. The creature, it says, becomes the highest Lord (83), and yoga gives
> "aloneness", final freedom (1). We do not promise this.
> 
> A gaze between the brows, it says, takes away the fear of time (91). That is not true: every person dies. "No
> going and coming" (113) is no call to die: anyone who thinks of ending their life should talk at once to someone
> they trust or a crisis line in their country.

## Numbering

By passage number (`Yogachudamani 2`). The base print numbers its passages 1 to 121. The 1925 Nirnaya Sagar print
numbers the same verses 1 to 120 and sets the last verse without a number, so quote the Sanskrit with the number.

## Edition and conventions

- **Base:** the text as printed in the 1920 Adyar print (below), the Upanishad's text set in larger type above the
  commentary, printed pp. 337 to 361. It is the base because it numbers its passages, has the commentary and names
  manuscript readings in its footnotes.
- **The scan.** Read from archive.org `wg1249`, leaves n374 to n398 (leaf = printed page plus 37). The year 1920
  stands on the first leaf only (n0).
- **Two reads.** Every passage was read from the page images twice, independently (2027-01-02), by two readers working
  separately, neither opening the other's transcription, the repository or an e-text, both told to copy misprints too.
  Compared by script, the two reads match on every letter of all 121 passages.
- **Slips of type corrected with the help of the witness or of the words around them,** two in all, each named on its
  Check line: 72 प्राणादिपञ्चवायु, printed प्रणादिपञ्चवायु; 83 ध्रुवम्, printed ध्रवम्. A letter is corrected only
  where the print's letters cannot be read as they stand. Everything else is the base print's, odd forms included.
- **Spelling, sandhi and word division follow the print.** Differences of that kind in the witness are not listed; a
  Check line names every reading that differs in words.
- **Line breaks** follow the print. A hyphen at a line end is the print's.
- **Marks:** each passage ends ॥ N ॥ in Devanagari digits, as the library writes them; the print's dandas inside a
  passage are kept.
- **Not stored:** the peace chant, given by its first words only (आप्यायन्तु), the editor's topic headings above the
  passages, his footnotes of variant readings, and Upanishad Brahmayogin's commentary; and, from the 1925 Nirnaya
  Sagar print, the verse between its heading and its chant, the chant before and after the text, and its closing line.

**What only one print has, and other things worth telling.**

- Forty of our 121 passages differ in words. The greater differences of the witness: "in the heart is one of
  twelve spokes" for "the heart has twelve spokes" (5); "without a fourth part" for "with a fourth part left
  over" (43); "the flood of troubles and pains" for "the flood of pains of the throat" (50); "whose mark is the
  drawing together of the throat", as in Dhyanabindu 78, for a repeat of the line before (51); "the moon" for
  "Indra" (72); "bowed down" for "Om" (73); "in not knowing" for "for those who do not know" (78); "as long as
  the air stays" for "as long as the air is bound" (91); "O Brahman" for "Brahma" (92); "going" for "staying"
  (100); "the net of faults" for "the net of the night" (102); "the lords among yogis" for "the lord among
  yogis" (114).
- In 114 the witness has स्थिरं, "steady", for स्थितं, "standing", and द्वाराद्यङ्गुलिभिः, "the doors and the
  rest with the fingers".
- Likely misprints of the witness: लिख्यते, "is written", for लिप्यते (54); प्रणतः for प्रणवः (73), since Om is
  the subject; तावत्कालं भयं (91); नमस्कृस्य (106); समाधिरभियते (112); बह्वयान and तन्मनः (114);
  हरेदीत्युपनिषत्, with a long i (121). शिरास्तत्र (56) may be a spelling of सिराः, "vessels", or mean "heads".
  पिवेत् for पिबेत् (98) is an old spelling or a slip.
- The base's page with 90 to 92 (printed p. 356) is clotted with ink, and a few letters there, as in
  निष्क्रान्ति (90) and अल्पकालभयाद् (92), are read with the help of the commentary and the witness.
- The witness sets a question mark of its own after भवेत् in 92: its editor doubted the line.
- Slips of the base, where the witness has the plain form: प्रणादि for प्राणादि (72) and ध्रवम् for ध्रुवम्
  (83), both put right in our text and named there. Also of the base: कन्तुक for कन्दुक (27), अज्ञानीनाम् (78),
  द्वादशा for द्वादश (104).
- Many of the witness's readings are in the base's footnotes as those of manuscripts: तदाश्रयः (11), कन्दे यो
  (14), सहस्राणां (15), यथा च (27), बद्ध्वा तु (40), विवर्जितः (43), विधीयते (46), संकोचलक्षणे (51), बाध्यते
  (54), स्तत्र (56), सूर्येण संगतं (64), ह्युकारे (77), यत्समाधौ परं ज्योतिः (113). ने स्यादधो (78) is given
  there as that of a printed book.
- The base's footnotes have some readings that neither print takes up: "goes" for "runs" in 28; "should hold
  back life (ayus)" for "the air" in 90; "having drunk, or should repeat" in 98; "the movement of the two upper
  ones in the sky" in 100. In 107 both prints note लब्ध्वा, "having gained a firm concentration", beside "having
  bound".
- The witness notes two other spellings of the uddiyana at 45, 48 and 49, वोड्याणं and उडयाणं, and निरोधयेत् at
  90.
- The base has headings of its own above the passages, which name the matter: the six limbs, the knowledge of
  the body, the wheels, the place of the yoni and the sight of the highest light, the channels and their places,
  the airs, the unspoken Gayatri, the breaking of the door of liberation by Kundalini, the three locks, the
  khechari seal, the marks of yogis of the vajroli, the great seal, the repeating of Om, Brahman as the meaning
  of Om, the parts of Om, the swan, breath control and its measures, the cleansing of the channels, the fruit of
  each limb, the seal of six mouths, and the drawing back of the senses. Some stand between the halves of a
  verse (3, 4, 6, 11, 14, 18, 21, 31, 36, 78).
- The witness opens with Om, with the peace chant, and with a verse in praise, which in the base belongs to the
  commentary; it has the chant again at the end, and a closing line. The base names the chant only before the
  text.
- The witness gives the text the number 48 in the 108; the commentary counts it as the forty-sixth, and places
  it with the Samaveda, as Muktika 1.2.4 does.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *The Yoga Upanishads* with the commentary of Sri Upanishad-Brahma-Yogin, ed. A. Mahadeva Sastri, Adyar Library, Madras, 1920 (edition `adyar-yoga-upanishads-1920`), this text on printed pp. 337 to 361, read from the page images of archive.org `wg1249` (leaves n374 to n398) | Public domain (published 1920); the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | *Ishadyashtottarashatopanishadah* (the 108 Upanishads in one volume), ed. Vasudev Laxman Shastri Panshikar, third edition, Nirnaya Sagar Press, Bombay, 1925, archive.org `Ishadi108Upanishads1925INirnaySagarPress`, this text on printed pp. 291 to 297 (leaves n303 to n309; leaf = printed page plus 12), page images read twice independently on 2027-01-02 | Public domain by the library's pre-1930 rule; compared, its readings recorded and never adopted |

No e-text was used for the text, and none was opened by the readers.

## Verification

| Status | Count |
|---|---|
| print-checked | 0 (not given in this round: the highest status used is witness-checked) |
| witness-checked | 121 (the witness differs in words in 40, with the base kept and the reading on the Check line; in 81 the two prints agree in words) |
| single-source | 0 |
| doubtful | 0 |

A difference of spelling, sandhi, avagraha, word division, danda or question mark in the witness is not counted; a
different letter in a word is, a likely misprint in either print included (the stricter reading of the rule, as in the
Prashna), and so is a compound in one print against separate inflected words in the other. Both readers of the witness
transcribed it separately. The page or pages named for the witness are those of its own passage that holds the words,
so two neighboring passages here can name the same page turn.

**Passages where the witness differs in words, the base kept:** 1, 5, 11, 14, 15, 19, 21, 27, 30, 35, 39, 40, 43, 46,
50, 51, 54, 56, 64, 66, 72, 73, 74, 77, 78, 86, 91, 92, 93, 97, 98, 100, 102, 104, 106, 112, 113, 114, 120, 121. Each
reading is on that passage's Check line.

## Meanings

Each passage carries one line of our own plain English (`EN (ours)`), written fresh from the Sanskrit on 2027-01-02
with the printed commentary open beside it; the commentary is named in the notes and not stored. No translation was
opened while writing, and the lines have not yet been compared with a public-domain translation; that comparison is
listed under Not yet done.

Terms fixed for this text: चूडामणि is "crest jewel"; कैवल्य is "aloneness", केवल "alone"; सिद्धि is
"perfection"; सिद्ध is "siddha" in 8 and 55, and "perfected" in 42; सिद्धासन is "the perfected posture
(siddhasana)", कमलासन and पद्मासन "the lotus posture"; आसन is "posture"; प्राणसंरोध is "holding back the
breath"; प्राणायाम is "breath control"; प्रत्याहार is "withdrawal"; धारणा is "concentration"; चक्र is "wheel
(chakra)"; आधार is "support" in 3 and "the base (adhara)" in 4 and 6; लक्ष्य is "mark"; व्योमन् is "sky", and so
is गगन in 100 and 115; ब्रह्मरन्ध्र is "the opening of Brahman"; मेढ्र and लिङ्ग (20) are "penis", महालिङ्ग (8)
"the great linga"; गुद is "anus"; योनि stays "yoni"; कन्द is "the bulb (kanda)"; नाडी is "channel"; सिरा is
"vessel"; प्राण, अपान, समान, उदान, व्यान are "the breath, the down-breath, the even breath, the up-breath, the
through-breath"; वायु, मरुत्, अनिल, पवन, समीरण are "air", वात in 89 "wind"; हंस is "the swan (hamsa)"; बन्ध is
"lock"; मुद्रा is "seal"; शक्ति is "power (shakti)", and "Shakti" in 62; कुण्डली is "the coiled power
(kundali)"; बिन्दु is "the drop (bindu, semen)", and "disk (bindu)" in 98; शुक्ल is "semen" in 60 to 64; रजस् is
"the rajas (the female fluid)" in 60 to 64; राजस, सात्त्विक, तामस are "of rajas (passion), of sattva (goodness),
of tamas (darkness)"; गुण is "quality"; प्रणव is "Om", ओंकार "the syllable Om"; नाद and ध्वनि are "sound"; अनाहत
is "unstruck"; मात्रा is "measure"; पूरक, कुम्भक, रेचक are "the filling, the holding, the breathing out";
निर्विकल्प is "free of imagining"; निरञ्जन is "stainless"; निराख्यात is "beyond telling"; तुरीय is "the fourth
(turiya)"; बुद्धि is "intellect" in 72 and "understanding" in 81; योगवित् is "knows yoga", वेदवित् "knows the
Vedas". The channels, the wheels and the lesser airs keep their names. Brahma is the god, Brahman the highest
reality. Words in parentheses are supplied, or give the Sanskrit name beside its English, or the sense of a
name. "The commentary" is that of Upanishad Brahmayogin in the 1920 Adyar print.

**How the numbers match.** Both prints count alike from 1 to 120. Our 121 stands in the witness after its 120,
without a number of its own. The base sets its number 121 before the closing words.

**Words shared with other stored texts.** Found by searching the stored Sanskrit. Twenty-four of the verses
stand whole, in the same or nearly the same words, in Dhyanabindu 41 to 93 (new this week), and about as many
again by half or in other words. The English is the same there and here where the words are, but for two
places: in 38 "that door" is the door named in 37, where Dhyanabindu 66 has "the door of that (path)", since
65 there names a path; and in 40 the air that was filled in is the down-breath, as the commentary here has it,
where Dhyanabindu 69 joins it with the breath let go.

- Dhyanabindu, whole verses with the same or nearly the same words: 2 (its 41), 8 and 9 (45, 46), 14 to 17 (50
  to 53), 27 (59, 60), 28 (58, 59), 32 and 33 (62, 63), 38 (66), 39 (67, 68), 40 (69), 42 (72), 47 (73, 74), 50
  and 51 (77 to 79), 52 and 53 (79 to 81), 58 (84, 85), 60 (86, 87), 64 (90, 91), 66 (93).
- Dhyanabindu, half a verse, or the same matter with other words: 6 (43), 7 (44), 10 and 11 (47), 12 and 13 (48,
  49), 18 and 22 (54 to 56), 23 (57), 30 (58, 60), 31 (61), 34 and 35 (64, 65), 37 (65, 66), 41 (71), 44 (63),
  46 (74, 75), 48 and 49 (75 to 77), 54 (81, 82), 55 (82, 83), 57 (83, 84), 59 (85, 86), 61 and 62 (87 to 89),
  63 (89, 90), 65 (91, 92), 75 (13), 80 (18 and 37).
- The differences that change the sense: 9 puts the gem at the navel, where Dhyanabindu 46 has the linga split
  at its head like a gem; 10 has a city of fire with three corners below the penis, where 47 there has a base
  with four; the great wheel of 13 is free of merit and sin, where in 49 there the living being is held in check
  by them; 29 has a hawk on a string, where 61 there has a bird; 39 has the body, where 67 there has the thread;
  62 has Brahma and "the highest place", where 88 and 89 there have Shiva and "the highest body"; 66 destroys
  illness, 93 there grave sins.
- 3: near Mandalabrahmana 4.5 (new this week), with nine wheels and six supports, and the same blame for one who
  does not know them.
- 10 and 113 share a half verse; अनन्तं विश्वतोमुखम् is in Gita 11.11. 14: यावत्तत्त्वं न विन्दति is in Paingala
  4.24.
- 17 and 23: near Trishikhibrahmana 2.71 and 2.77; the five lesser airs are also in Brahmavidya 67 and Paingala
  2.3. 25 and 26: the same tasks of these airs, in other words, are in Trishikhibrahmana 2.86 and 2.87.
- 24: its first half is nearly that of Amritanada 34. 30: the breath and the down-breath given up into each
  other are in Gita 4.29. 32: near Brahmavidya 16. 34: सर्वपापैः प्रमुच्यते is in Gita 10.3 and elsewhere.
- 72: its opening words are near Narayana 2 and keep its English. The birth of the elements is from Taittiriya
  2.1, and is in Paingala 1.6. ब्रह्मा देवानां प्रथमः संबभूव is from Mundaka 1.1.1. Its verse begins with
  Mandukya Karika 1.3.
- 79 and 81: यस्तं वेद स वेदवित् is in Gita 15.1 and Kshurika 17. 88: its second half is that of Gita 5.10,
  nearly.
- 103 and 120: the closing words are as in Amritanada 10 and 5.
- 104 and 105: near Trishikhibrahmana 2.104 and 2.105, where the body rises up in the highest of the three.

Notes on single lines:

- **1:** कैवल्यसिद्धिद is "which gives the perfection that is aloneness"; the commentary says that its fruit is
  aloneness.
- **2:** The commentary says that this is for those who already have the restraints and the observances.
- **3, 4:** One sentence runs over the verse end. "(these)" is supplied. The commentary counts the sixteen
  supports from the triangle at the base upward, the three marks as outer, middle and inner, and the five skies
  from space to the highest space.
- **5:** The base has हृदयं, "the heart (is)"; the witness has "in the heart".
- **7, 8:** कामाख्य is "named Desire (Kama)"; the commentary says: desired by those who want perfection in yoga.
  The yoni is, there, the power Kundalini, as the source of the world. पश्चिम is "west" and "the back"; the line
  gives both.
- **9, 10:** One sentence runs over the verse end. "(it)" and "(there is)" are supplied. "Below the penis" is as
  the commentary has it: the circle of fire there.
- **11:** महायोगे is taken with the commentary as "at the time of the great yoga"; it could also be "when that
  great yoga is seen". Going and coming are, there, those of the breath by Ida and the other channels. स्वशब्देन
  is taken as "by the word sva", as in Dhyanabindu 47; it could also be "by its own sound".
- **12, 13:** अस्मात् is hard to join. The commentary says that the penis is rightly the seat of the
  svadhishthana, since it is a channel of the breath. One sentence runs over the verse end.
- **13, 14:** The sentence goes on into 14. The wheel of twelve spokes is, in the commentary, the one at the
  heart; it is free of merit and sin for one whose sight is turned inward.
- **14:** कन्दयोनि is "the yoni of the bulb", the source of the channels; it could also be "the source that is
  the bulb". The witness has "in the bulb is the yoni".
- **15 to 17, 22 to 24:** The sentences run over the verse ends.
- **21:** The doors are the openings of the body just named. Ida, Pingala and Sushumna are the last words of a
  new sentence, which goes on in 22.
- **25:** क्षुत्कर is taken as "the one that makes sneezing"; it can also be "the one that makes hunger".
- **26:** जीवजन्तवः is "living creatures"; the commentary says: having the form of the living being, since they
  bear it.
- **29:** गुण is "string" and "quality", and the verse plays on both. कर्षति, "pulls", is active in both prints,
  but the likeness asks for "is drawn", and so the line has it.
- **30:** The base has अपानेन, "by the down-breath"; कर्षति is taken as in 29. The witness has the plainer
  sense: each of the two pulls the other.
- **31:** "It" is the living being, going out and in with the breath.
- **32:** The number is that of the breaths of one day and night. "Hamsa" is the sound of the breath and the
  word for swan. The commentary turns it round into "I am that" (soham).
- **34, 35:** One sentence runs over the verse end, and its "not" comes only in 35. विद्या and ज्ञान are both
  knowledge; the line has "knowledge" and "knowing".
- **36, 37:** "(It is)" is supplied. अष्टधा कुण्डलाकृति is "in the form of eight coils". The door of Brahman is,
  in the commentary, that of the Sushumna.
- **38, 39:** The goddess is Kundalini. The commentary says that she sleeps in those who are no yogis, and
  likens the door to that of a temple.
- **40:** ध्यानं च तच्चेष्टितम् is hard. The line joins it with what was set up before. The commentary takes it
  apart: one lets go what Kundalini sets moving, the working of the breath, and meditates "I am Brahman".
- **41:** The water is sweat, as the commentary says. "Of the effort" is of the practice.
- **43:** भुञ्जते is a plural form beside a singular; the line takes it as "eats". The fourth part left over is
  a part of the belly or of the meal; the text does not say which.
- **44:** "(is there)" is supplied. The commentary says: below the bulb she binds, above it she frees.
- **45:** The uddiyana is ओड्याण here, and ओड्याण or ओड्डियाण in 48 and 49; the line uses one name.
- **46:** घात is "blow"; here it means the heel set hard against the place. योनि is the place between anus and
  genitals.
- **47:** "(There comes)" is supplied, as in Dhyanabindu 73. The second sentence could also take the wearing
  away of urine and stool with the first.
- **48, 49:** The name is explained by flying up. The great bird is the breath. अविश्रान्तम् is taken as
  "without resting". ताण is "drawing", as in Dhyanabindu 76.
- **50, 51:** नभोजल is "the water of the sky", thought to drip from the head; जाल, "net", or जल, "water", is
  heard in the name jalandhara.
- **54:** केनापि is "by anything", and can also be "by anyone".
- **55:** खे is "in space"; the hollow of the skull is meant as well.
- **56:** सिरा यत्र stands for सिराः यत्र. The line takes the vessels as what brings the bodies into being. The
  commentary reads quite otherwise: the vessels stand for the worlds, the drop is the Lord, and yogis who have
  mastered the seal think their own body to be the body of the universe.
- **57:** The commentary on 58 says that the sky seal is the khechari.
- **59:** यथा is taken as "when", as in Dhyanabindu 89; the commentary takes it as "as", with a likeness of a
  drop that melts iron. The fire is, there, the womb of a woman. The commentary names two practices, vajroli
  and amaroli, which the text does not name; we do not describe them.
- **60, 61:** रजस् is menstrual blood, or the female fluid of generation. The places of sun and moon are, in the
  commentary, to the left and right above the brows.
- **62:** ब्रह्मा is the god; Brahman would be ब्रह्म.
- **63:** सदैकत्वं is read as सदा एकत्वं, with the commentary. It takes the sentence as: the rajas goes to
  oneness with the drop. "(with it)" is supplied.
- **65:** The fluids are, in the commentary, spoiled wind, bile and the rest.
- **66:** एतत्, neuter, stands beside मुद्रा, feminine; the commentary supplies "what is this, that is".
- **67:** The side of the moon is the left, that of the sun the right.
- **68:** "(then)" is supplied. नीरस is "without taste": all foods are the same to such a person.
- **69:** क्षय is a wasting disease, as of the lungs; कुष्ठ is leprosy, or a disease of the skin; गुदावर्त a
  blockage of the lower bowel; गुल्म a swelling in the belly.
- **72:** "(this is)" is supplied. परिवर्तमान is "what turns about", said of time past, present and to come.
  धाता is Brahma as creator. The "it" of the gross and the subtle is the living being, as the commentary says.
  लिङ्ग is the subtle body, kept as "linga". कारण is the causal body. सर्वसाक्षी, the witness of all, is the
  fourth.
- **73:** भोगतः is hard. The commentary says: living beings take themselves for those who enjoy, and Om, the
  fourth, stays in them as the inner one. It takes अभिराम as "shining all round", and the face turned down as
  turned away, without concern.
- **74:** वर्ण is "letter" and also "color". त्रयोऽक्षराणि has a masculine number with a neuter word; the
  commentary says so.
- **75:** अव्याकृत is "the undeveloped", the world before name and form are taken apart.
- **77:** "What is beyond" is परः; the commentary has: from Rudra, then, Om.
- **78:** अज्ञानीनाम् has a long vowel for अज्ञानिनाम्, as the verse needs. The commentary says: for one who
  knows, Om shines as Brahman above all; for others, as the letters.
- **80, 81:** The tip is what is left when the sound has faded. बुद्धिसूक्ष्मतः could also be joined with "not
  to be spoken": because it is too subtle for the intellect.
- **82, 83:** The words "you" and "that" are those of "that you are". जाग्रन्नेत्रद्वयोः could also be "of the
  two, waking and the eye"; the commentary takes it so. सकारो ध्यायते जन्तुः is taken with the commentary: the
  creature for which sa stands.
- **84:** ममत्व is "the sense of mine".
- **86:** Brahmi, Raudri and Vaishnavi are the powers of Brahma, Rudra and Vishnu.
- **88:** "(wetted)" is carried over from the Gita. The commentary says that the rule of being pure does not
  hold here.
- **89:** "The drop" is semen here too, as in the commentary, which says that drop and breath rest on each
  other. स्थाणु, "post", is also a name of Shiva.
- **91:** काल is "time" and "death", and both are meant.
- **92:** The line follows the base, with Brahma as the one who practices. The witness calls to someone: "O
  Brahman".
- **93:** "(For this)" is supplied. The commentary says: to blunt that going out.
- **94:** The commentary takes the power to hold the breath as that of the bare holding (kevala kumbhaka).
- **95:** वा, "or", here hardly offers a choice; the commentary is silent. The moon is the left channel, the sun
  the right.
- **98:** अन्यथा, "the other way", is by the other channel. बिन्दु is the disk of the moon and that of the sun,
  as in 96 and 97.
- **100:** The second half is dark. "(its)" is supplied. The commentary says that the measure is the time of
  one natural breath. It takes the first half as the measure of the root lock.
- **102:** दोषा is "night". The commentary takes it as night and day together: they go without rest. The witness
  has दोष, "fault". A measure is, in this verse, the twelfth part of a day and night, as the commentary says.
- **103:** "(is with it)" is supplied. The commentary takes "ten" with Om: ten measures.
- **105:** स्थान is "the place"; the text does not say which. In Trishikhibrahmana 2.105 the body rises.
- **106:** गुरुं शिवम् can be "the guru, who is Shiva".
- **107:** The verse is hard. द्वाराणां नव is "nine of the doors". कालम् is taken as "for a time"; the
  commentary takes it as the self that is the fourth, set in the head. It says at the end: one who has seen that
  needs no company of the great, and until then it is praised.
- **109:** रुज् is "illness" and "pain".
- **110:** "(there is)" and "(and)" are supplied; the commentary supplies meditation for the second part.
- **111, 112:** The commentary takes the twelves as degrees: each limb is twelve times the one before.
- **113:** क्रियाकर्म is taken as two words, "rite or action".
- **114:** वा is taken as "or". The commentary describes the posture and calls this the seal of six mouths.
  विशेषतत्त्व is "the special real"; the commentary says: what is left over, the state beyond the fourth. It
  takes the air as filled in through the mouth.
- **115:** The sky is, in the commentary, the space in the heart.
- **116:** युक्तेन is "rightly done", as in 119. The commentary says so.
- **118:** "(is to be)" is supplied. हन्ति is "kills" and the text means it as a warning.
- **119:** युक्तंयुक्तं is "in right measure each time".
- **121:** The third time is, in the commentary, the evening. The third limb is withdrawal, by the count of 2;
  the commentary gives other threes: the third age of life, the causal body, goodness. हरेत् is "should take
  away".

Places marked as uncertain:

- 11: whether "that" or "the great yoga" is what is seen. 12: अस्मात्, and the whole first half.
- 30: the instrumental अपानेन. 40: तच्चेष्टितम्. 43: what the fourth part is of.
- 56: the whole verse. 59: यथा. 63: what becomes one with what.
- 73: भोगतः and अभिराम. 81: बुद्धिसूक्ष्मतः. 83: सकारो ध्यायते जन्तुः.
- 95: वा. 100: the second half. 102: दोषाजाल. 103: how Om is joined. 105: स्थान. 107: कालम्, and the close.
- 114: वा, and विशेषतत्त्व.

## How to use a line

0. **Only where the audience shares the tradition** (Rajesh Namase, 2026-11-09). The Yogachudamani Upanishad teaches a
   yoga of the breath and the repeating of Om, with Brahma, Vishnu and Rudra among its gods, and it rests on the
   Upanishads' own belief; in a mixed-faith thread, use the references in `../../../sayings/` instead.
1. Pick the line from Index A for a group; Index B is empty, and the reason stands there. Open
   [`yogachudamani.md`](yogachudamani.md), copy the Sanskrit exactly (a hyphen at a line end is the print's; leave it
   out), and give the reference and our meaning in the same message. Quote only the words the row gives.
2. Format:
   `Yogachudamani 85: "भूर्भुवः स्वरिमे लोकाः सोमसूर्याग्निदेवताः । यस्य मात्रासु तिष्ठन्ति तत्परं ज्योतिरोमिति"
   (That in whose measures stand these worlds, bhuh, bhuvah and svah, and the deities moon, sun and fire: that highest
   light is Om).`
3. Hard lines apply: a line supports the point and never labels a person. Never call anyone "deluded" (44), "impure"
   (88) or one of "those who do not know" (78), and never use 75 or 76 about the color of anyone's skin. In 74 leave
   out the second half, on the eye, the throat and the heart.
4. **No one is ever told to try a practice from these lines.** That holds for drawing in and holding the breath, every
   count and number, the postures, the locks, pressing the body, the tongue turned back, the fixed gaze, the great
   seal and the food rules of 41 to 43. If a person says that they have tried it and feel faint, in pain or in fear,
   tell them to stop and to see a doctor. If they cannot get their breath or have pain in the chest, it is an
   emergency.
5. **The words on semen, monthly blood and sex (7 to 14, 20, 46, 57 to 64, 89, 114) are not for groups and not for
   children.** Never use them to shame anyone, and never let a teacher use them to touch a pupil or draw them into
   sex. A person to whom this was done may always tell, whatever they were asked to keep secret (1, 70).
6. **The promises are the text's, not ours.** Never repeat 34, 88, 108 or 109 as if they cleared a wrong, 53, 54, 66,
   69, 99 or 116 as if anyone could do without food, water, sleep, a medicine or a doctor, or 68 as if anything
   harmful were safe to take. Never tell someone ill that they breathed or practiced wrongly (116, 117).
7. If a person says that they hear ringing, sounds or voices, or see lights, do not explain it from 9, 10, 79 to 81,
   99, 113 or 115; tell them to see a doctor. Never tell someone in mania or psychosis that they are the swan or the
   highest Lord (82, 83).
8. **Never bring this text to someone who thinks of dying.** Leave it aside, stay with them if you can, and help them
   reach a person they trust or a crisis line in their country, at once. If they are in danger now, call the local
   emergency number.

## Index A: for groups (each passage witness-checked or better; meanings are ours)

| Situation in a thread | Passage | Line to quote | Our meaning |
|---|---|---|---|
| A group that shares the tradition is reading about Om and asks what its three letters stand for | **74** | अकार उकारो मकारश्चेति त्रयो वर्णास्त्रयो वेदास्त्रयो लोकास्त्रयो गुणास्त्रयोऽक्षराणि एवं प्रणवः प्रकाशते | The letter a, the letter u and the letter m: three letters, three Vedas, three worlds, three qualities, three syllables. In this way Om shines forth. Quote these words only. They describe a syllable and teach no practice; do not go on to 75 and 76, where the letters have colors |
| The same group asks how this text praises Om | **85** | भूर्भुवः स्वरिमे लोकाः सोमसूर्याग्निदेवताः । यस्य मात्रासु तिष्ठन्ति तत्परं ज्योतिरोमिति | That in whose measures stand these worlds, bhuh, bhuvah and svah, and the deities moon, sun and fire: that highest light is Om. The whole passage; bhuh, bhuvah and svah are the earth, the air between and heaven. It is praise and teaches no practice; do not go on to 87 and 88, and do not use it to tell anyone how to pray |

## Index B: personal counsel (for one's own decisions; not for quoting at a person)

None. What could help a person decide something, "in right measure" in 119 or "little by little" in 118, is said of
steering the breath, and a person who opens the text for it in a bad hour would meet that practice.

## Do not use in groups

These passages stay readable in the Reading Room. Each one below carries its "Do not use in groups" line in its
block, with its row in `docs/caution-labels.tsv`; the text's `reading` layer also keeps every passage out of
guidance until a passage is given a `Guide: yes` line. The whole text speaks from within one faith; rule 0 above
covers that, so it is not listed as a reason here.

| Passages | Why |
|---|---|
| 1, 84 | "Aloneness" promised, and "alone" as praise: never to someone who is lonely, feels unreal or thinks of ending their life. We do not promise it, and hiddenness keeps no one silent. Never guidance |
| 11, 113 | No going and coming, no action: never to someone who thinks of dying, is dying or bereaved, or has lost all drive. It is no reason to die. Never guidance |
| 26, 27 | An air in the dead body, and a living being struck like a ball: never to the bereaved or the dying, to someone who is beaten or in despair, or to someone who thinks of dying. Never guidance |
| 2, 3, 45 | Holding back the breath, postures, seals and locks named as what to do or know: not safe to try from a book. Never guidance |
| 4, 44 | No perfection for one who does not know the wheels, and a power that binds "the deluded": never to shut out or label a person. Never guidance |
| 5, 6, 15, 16, 18, 19, 21, 22, 23, 24 | Wheels, channels and airs in the body: an old picture, not anatomy, and no reason to put off a doctor. Never guidance |
| 9 | A disk in the navel like lightning: never to someone who sees lights that others do not or is in psychosis or mania. Never guidance |
| 7, 8, 10, 12, 14, 20 | Anus, yoni, penis and linga in the picture of the body: not for groups or children, never to someone who was sexually abused, never for a teacher's use. Never guidance |
| 13, 110 | "Free of merit and sin", and action given up, "good and bad": never to excuse a wrong or to leave those who need one. Never guidance |
| 28, 29, 30 | The living being restless, tied and drawn back like a hawk: never to someone who is anxious, sleepless or under another's control. Never guidance |
| 31, 32, 33 | The breath watched and counted as a mantra: not safe to try for long from a book, and never to someone with panic or a need to count, or who hears voices. We do not promise liberation. Never guidance |
| 34, 88, 108 | Freed from sins by intending, by Om or by breath control: that is not true. Never as a pardon, never to the one who was wronged. Never guidance |
| 35, 36, 79, 81 | No knowledge ever like this one, and "knows the Vedas" for knowing it: never to claim rank or to lower another's prayer. Never guidance |
| 37 | A door in the body covered by a power: an old picture, no reason to put off a doctor, and no promise of a place "free from ill". Never guidance |
| 38, 39 | A power asleep in the body, woken and driven through a door that is broken open: not safe to try from a book, least of all after psychosis, mania or fits. 39 is also never for someone who hurts themselves or thinks of ending their life. Never guidance |
| 40, 46, 47, 49, 50, 51 | The chin hard on the chest, the breath driven, and the locks of anus, belly and throat: not safe to try from a book. That the old become young or that the throat is healed is not true. 50 and 51 are also never for someone who thinks of dying or of hurting themselves. Never guidance |
| 41, 42, 43 | Milk, no salt or sour food, a part left over, no sex, perfected after a year: rules within the breath practice of 40, which is not safe to try from a book. Never as a diet or a rule, and never to someone with an eating disorder. The promise is not true. Never guidance |
| 48 | A lock that is "a lion to the elephant that is death": that is not true. Never to the dying, the bereaved or someone who thinks of ending their life. Not safe to try from a book. Never guidance |
| 52, 53, 54, 55 | The tongue turned back and the gaze between the brows: not safe to try from a book, and no one is to use force on the tongue. That there is no illness, death, sleep, hunger, thirst or stain is not true. 52 and 53 are also never for someone who thinks of dying or of hurting themselves. Never guidance |
| 56 | Bodies with "the drop" as their root: never as medical fact, and never to a couple who want a child and do not conceive. Never guidance |
| 57, 58, 59 | Semen held back or driven up, and no fear of death while it stays: that is not true, and to lose semen harms no one. Never to shame anyone, and not safe to try from a book. 58 is also never for someone who is afraid of death or thinks of dying. Never guidance |
| 60, 61, 62, 63, 64 | Semen and the female fluid as white and red, moon and sun, Brahma and Shakti, and a divine body from their joining: not for groups or children, never to shame a woman, never to draw anyone into sex. The promise is not true. Never guidance |
| 65, 66, 67 | The great seal: the body pressed, the breath bound, the fluids dried up. Not safe to try from a book, and never to someone who does not eat or drink enough, or who thinks of dying or of hurting themselves. That it destroys illness is not true. Never guidance |
| 68 | No food or poison that does harm: that is not true. Never to someone who thinks of dying or of hurting themselves, to a child, or to someone with an allergy or an eating disorder. Never guidance |
| 69, 109, 116, 117 | Illness healed by the great seal, by posture or by breath control, and illness blamed on practice left out or done wrongly: never to someone who is ill, and never in place of a doctor. Never guidance |
| 70 | A practice "to be kept hidden": never to someone who was told to keep silent about harm. Never guidance |
| 71 | The gaze on the tip of the nose, in a lonely place, with Om: not safe to try from a book, and never to praise withdrawing to someone who is low. Never guidance |
| 72, 76, 77 | Rudra joined with darkness and destruction, and gods that dissolve in letters: never to rank or lower a god or a faith. Black is never about the color of skin. Never guidance |
| 73, 75, 78 | Om with its face down for those who do not know, and letters with colors: never to rank people, and never about the color of skin. Never guidance |
| 80, 115 | A sound heard like a bell: never to someone with ringing in the ears or who hears voices, as if it were a grace. Never guidance |
| 82, 83 | The swan between the eyes, and the creature that becomes the highest Lord: never to someone in mania or psychosis, and never of a teacher. Never guidance |
| 87 | Om to be repeated always: never to someone who is worn out or cannot stop repeating. Never guidance |
| 89 | Semen tied to the breath, and the stillness of a post praised: not for groups, not safe to try from a book, and never to someone who thinks of dying or of hurting themselves. Never guidance |
| 90, 91, 92 | Life and death tied to the breath, and the fear of time to the gaze: never to someone who thinks of dying or of hurting themselves, to the dying, the bereaved or the gravely ill. No practice keeps death away. Not safe to try from a book. Never guidance |
| 93, 94 | The breath that goes outward, and channels "filled with impurity": never to someone with panic or who hates their body. Never guidance |
| 95, 99, 100, 105 | The breath held as far as strength goes or as one wishes, and signs in the body counted as steps: not safe to try from a book, and never to someone who thinks of dying or of hurting themselves. These are no signs of progress. Never guidance |
| 96, 97, 111 | The moon and the sun pictured within, and breath controls counted upon each other: not safe to try from a book, and no numbers to follow. Never guidance |
| 98, 101, 103, 104, 106, 119 | The breath filled in, held and let go, by sides, by counts or alone: not safe to try from a book, no numbers to follow, and never to someone who thinks of dying or of hurting themselves. Never guidance |
| 102, 112 | Measures always to be known, and twelve upon twelve of concentrations: never to someone who drives themselves or cannot stop counting. Never guidance |
| 107, 114 | Two hard bindings of the body and the breath: not safe to try from a book, never to a child or a young person, and never to someone who thinks of dying or of hurting themselves. Never guidance |
| 118 | A warning against haste with the breath, in hard words: give it in other words, and never quote it to someone who thinks of dying or of hurting themselves. Never guidance |
| 120, 121 | The senses drawn back and the disturbance of the mind taken away: never to someone who feels unreal, and never as a demand on someone in depression, anxiety or grief. Never guidance |

The rest of the text (17, 25, 74, 85, 86) carries no caution: a list of names, the airs of belching, blinking,
sneezing and yawning, the three letters of Om, and two verses in its praise.

**Leads tested.** Every lead of the notes was tested against its passage, and every passage was read for harm.
Not taken up: the lead on 17, which only lists names, and on 85 and 86, which only praise Om; the demand to
repeat it always is in 87. Added or widened: 29, for a person who lives under another's control; 35, which
sets one prayer above all others; 56, for a couple who lost a child; 84, for a person who thinks of ending
their life; 102, for a person who cannot stop counting. 118 is a warning of the text itself; it is kept from
quoting for its hard words, and the introduction gives the warning of 117 instead. Where a verse also stands
in the Dhyanabindu, the caution says the same things, as far as the words are the same.

**MAP candidates.** No row is added to `MAP.md` yet. None is proposed: 74 and 85 are for groups that share the
tradition, and they describe a syllable, not a choice that a person faces.

**Guide lines.** None is added or proposed; choosing them is for Rajesh Namase.

## Corrections log

- **2027-01-02, ingest.** Two readers transcribed the 121 passages from the page images of the 1920 Adyar print, each
  without seeing the other's work, and the two reads were compared by script: no letter differs.
- **2027-01-02, witness.** The 1925 Nirnaya Sagar print was read twice independently from its page images and compared
  by script: 40 passages differ in words (listed under Verification) and the rest only in spelling, sandhi, word
  division and dandas.
- **2027-01-02, meanings.** English lines written from the Sanskrit, with the printed commentary open.
- **2027-01-02, stage 4.** Added by another writer: the introduction, How to use a line, the indexes, the do-not-use
  list and a caution line in the block of 116 passages, with the rows for `docs/caution-labels.tsv`.
- **2027-01-02, registration.** The text registered as unreleased in the `reading` layer.
- **2027-01-02, review.** A fresh reviewer who had written none of the text compared every passage with the page,
  every English line with the Sanskrit, and the introduction, the indexes, the cautions and this file with the
  passages. It found 13 points that had to change and 11 that could be better, and no wrong letter; all are answered.
  With that the introduction is approved after cross review, by the rule of 2026-12-29 (Rajesh Namase).

## Not yet done

- **MAP rows:** none, and none is proposed; the reason is given above, under Do not use in groups.
- **Meanings against a public-domain translation**, as was done for the Prashna.
