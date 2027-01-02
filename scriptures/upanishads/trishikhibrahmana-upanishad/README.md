# Trishikhibrahmana Upanishad: the whole text

The *Trishikhibrahmana Upanishad*: 174 passages, prose in the first part and verse in the second, in one file,
[`trishikhibrahmana.md`](trishikhibrahmana.md).

**Build status.** Stages 1 and 2 (ingest and check) done 2027-01-02 from page images read that day, on the instruction
to add every Upanishad to the reading section (Rajesh Namase, 2026-12-22, GitHub issue #114) and the work list of
2027-01-02 (Rajesh Namase; GitHub issue #235, part E2). The base is the 1920 Adyar print, as that list names it. Stage
3 (meanings) done 2027-01-02: every passage has our one-line English (see Meanings below). Stage 4 (indexes and
caution lines) done 2027-01-02; no MAP row is added and none is proposed (see below). Stage 5 (a fresh-context review)
done 2027-01-02. The introduction below is approved after cross review (see the Corrections log). The text is
registered in `docs/texts.json` with `released: false`.

**Name.** The base print heads the text त्रिशिखिब्राह्मणोपनिषत्, and that is the registry's Devanagari title. The 1925
Nirnaya Sagar print heads it त्रिशिखिब्राह्मणोपनिषत् too, adds ॥ ४६ ॥, its number in that book (46), and closes the
text इति त्रिशिखिब्राह्मणोपनिषत्समाप्ता.

**Layer.** Registered in the `reading` layer, so no passage is offered as guidance until a passage is chosen for the
Guide with a `Guide: yes` line.

## Introduction (approved after cross review; Rajesh Namase, 2026-12-29)

> Trishikhi, of the priestly Brahmin caste, goes to Aditya, the sun god, and asks: what are body, breath, cause and
> self (1.1)? All this, he is told, is the god Shiva alone; Brahman, the highest reality, makes it shine, and from
> it come the elements and the world (1.2, 1.3). By taking the sense of I as himself, it says, Shiva becomes the
> living being, is deluded, and wanders through "hundreds of various wombs" (2.16, 2.17). No one has earned an
> illness or a loss that way.
> 
> Yoga, a discipline of body, breath and mind, is of two kinds, it says: action and knowledge (2.23 to 2.27). It
> asks for harmlessness, truth, chastity and measured food (2.32, 2.33), and for indifference "toward all things"
> (2.29). To care is good, and desire is no fault.
> 
> Then it teaches postures, some pressing on private parts (2.35 to 2.51), a fixed gaze (2.92), breath held by count
> (2.97, 2.101), the senses closed by hand (2.116), breath set in parts of the body (2.135 to 2.142), little food
> and very little sleep (2.103). None of this is safe to try from a book: it can harm. Such things are learned, if
> at all, from a qualified teacher, and with a doctor's word in illness, pregnancy or after fits, fainting or
> psychosis. The fire in the body, its channels and a coiled power, kundali (2.56, 2.62, 2.75), are a picture, not
> anatomy.
> 
> A posture takes away all diseases and poisons, it says (2.39); one day of breath control frees from all sins
> (2.102), more of it brings long life (2.104), and air held in a sick limb heals it (2.113). That is not true.
> Illness is a matter for a doctor, and a wrong must still be put right.
> 
> It also lists signs in the body by which, it says, a person knows when they will die (2.121 to 2.128). None of it
> is true. No such sign tells anyone's time of death. If your body worries you, see a doctor. If you are afraid,
> talk to someone you trust.
> 
> At the end one meditates on Vasudeva, the god Vishnu (2.147, 2.148). Sin of seven births is destroyed, it says
> (2.149), and powers come with ease (2.160). That is not true. Someone who takes "I alone am the highest Brahman"
> (2.161) to mean that they alone are God needs a doctor. The living being, it says, is dissolved "like a lump of
> salt" and attains "aloneness", final freedom (2.164, 2.165). We do not promise this, and it is no call to die:
> anyone who thinks of ending their life should talk at once to someone they trust or to a crisis line in their
> country.

## Numbering

By passage number (`Trishikhibrahmana 1.2`). The base print has two parts, headed ब्राह्मणम् (prose) and मन्त्रः
(verse), and numbers each from 1: 9 passages in the first and 165 in the second. It sets no number at 1.4 and 1.5,
which are numbered by their place, as its commentary counts them. The 1925 Nirnaya Sagar print sets the prose without
numbers and numbers the verses 1 to 164, so quote the Sanskrit with the number.

## Edition and conventions

- **Base:** the text as printed in the 1920 Adyar print (below), the Upanishad's text set in larger type above the
  commentary, printed pp. 116 to 150. It is the base because it numbers its passages, has the commentary and names
  manuscript readings in its footnotes.
- **The scan.** Read from archive.org `wg1249`, leaves n155 to n189 (leaf = printed page plus 39). The year 1920
  stands on the first leaf only (n0).
- **Two reads.** Every passage was read from the page images twice, independently (2027-01-02), by two readers working
  separately, neither opening the other's transcription, the repository or an e-text, both told to copy misprints too.
  Compared by script, the two reads match on every letter of all 174 passages.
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

- Sixty-five of our 174 passages differ in words. The greater differences of the witness: "having seen all this" for
  "having sent forth all this" (1.2); "hearing" for "cooking" (1.6); "whoever knows so" for "so one knows" (1.9);
  "for the sake of oneself" for "one's own half" (2.1); "made of knowledge" for "made of breath" (2.23); "the
  strength of the air, and burning and the like" for "the movement of the air, and water, food and the rest" (2.63);
  "joined with the breath and the down-breath" for "surrounded by many channels" (2.67); "of sneezes" for "of the
  shutting and the opening" (2.87).
- In the signs of death the two prints part often. The witness has "no hearing" where the base has "is lost"
  (2.122), "one whose elbow throbs" for "one whose elbow does not throb" (2.124), "the belly" for "the armpit", and
  "when it is seen" for "when a being is seen" (2.125). So even the words of these lines are not sure.
- Likely misprints of the witness: यत्त (2.26), गोर्मुखं (2.36), दिप्यते (2.55), त्रिकोण (2.56), ब्रह्मरन्ध्रमुख
  (2.64), द्द्वयङ्गुला (2.66), मातारिश्वना (2.99), दशनेरपि (2.121), विलान्तरम् (2.151), निःपृह (2.163). Its verse 58
  is numbered 28.
- Likely slips or odd forms of the base: समानोदानोव्याना (1.5), where the witness has समानोदानव्याना; भूतमया for
  भूतमयी (2.4), अभ्यस्यतुश्च (2.112), कारणानि for करणानि (2.115), आकृष्येत् (2.115), in the witness too, यावन्तश्
  (2.118), क्षर for क्षय (2.128).
- Where the witness has the easier reading: पञ्चभूतमयी (2.4), देशाभ्यां (2.44), पादौ (2.45), अभ्यासतश्च (2.112),
  करणानि (2.115), यावन्तं (2.118).
- Many of the witness's readings are in the base's footnotes as those of manuscripts, as दृष्ट्वा and एकं (1.2),
  तत्तत्कार्य (1.4), श्रवणो (1.6), ज्ञानमयी (2.23), ज्वलनादि (2.63), अतिक्रम्य (2.104) and तुरीयस्य (2.152). Four it
  names as those of the printed book: शोभादेर्धनञ्जयः (2.87), अभ्यासतश्च (2.112), मासमृत्वय (2.120) and पित्तला
  (2.135), all in our witness too.
- The witness has footnotes of its own: another reading at 2.45, नानानाडीसमावृतम् at 2.67, which is our text, one at
  2.87, and "the air, drawn by the mind" at 2.117.
- The base has headings of its own above the passages, which name the matter: the questions, Shiva as all, the rise
  of the world, the four states, the southern and the northern course, the eight limbs, the postures, the circle of
  fire, the navel, the coiled power, the channels, the airs, breath control and its fruit, the six-mouth seal, the
  course of the breath, withdrawal at the vital spots, the elements held in the body, and the meditations. Some
  stand between the halves of a verse (2.4, 2.19, 2.21, 2.23, 2.28, 2.32, 2.34, 2.62, 2.89, 2.94, 2.95, 2.104,
  2.117, 2.119, 2.129, 2.133, 2.142, 2.145, 2.149, 2.152, 2.156).
- The witness opens with a verse in praise, which in the base belongs to the commentary, and has the peace chant
  before and after the text, and a closing line; the base names the chant only before the text.
- The witness gives the text the number 46 in the 108; the commentary counts it as the forty-fourth, and places it
  with the White Yajurveda, as the witness does.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *The Yoga Upanishads* with the commentary of Sri Upanishad-Brahma-Yogin, ed. A. Mahadeva Sastri, Adyar Library, Madras, 1920 (edition `adyar-yoga-upanishads-1920`), this text on printed pp. 116 to 150, read from the page images of archive.org `wg1249` (leaves n155 to n189) | Public domain (published 1920); the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | *Ishadyashtottarashatopanishadah* (the 108 Upanishads in one volume), ed. Vasudev Laxman Shastri Panshikar, third edition, Nirnaya Sagar Press, Bombay, 1925, archive.org `Ishadi108Upanishads1925INirnaySagarPress`, this text on printed pp. 281 to 289 (leaves n293 to n301; leaf = printed page plus 12), page images read twice independently on 2027-01-02 | Public domain by the library's pre-1930 rule; compared, its readings recorded and never adopted |

No e-text was used for the text, and none was opened by the readers.

## Verification

| Status | Count |
|---|---|
| print-checked | 0 (not given in this round: the highest status used is witness-checked) |
| witness-checked | 174 (the witness differs in words in 65, with the base kept and the reading on the Check line; in 109 the two prints agree in words) |
| single-source | 0 |
| doubtful | 0 |

A difference of spelling, sandhi, avagraha, word division, danda or question mark in the witness is not counted; a
different letter in a word is, a likely misprint in either print included (the stricter reading of the rule, as in the
Prashna), and so is a compound in one print against separate inflected words in the other. Both readers of the witness
transcribed it separately. The page or pages named for the witness are those of its own passage that holds the words,
so two neighboring passages here can name the same page turn.

**Passages where the witness differs in words, the base kept:** 1.1, 1.2, 1.4, 1.5, 1.6, 1.8, 1.9, 2.1, 2.2, 2.3, 2.4,
2.5, 2.9, 2.23, 2.26, 2.29, 2.35, 2.36, 2.44, 2.45, 2.48, 2.51, 2.53, 2.55, 2.56, 2.63, 2.64, 2.66, 2.67, 2.70, 2.71,
2.72, 2.73, 2.75, 2.83, 2.84, 2.86, 2.87, 2.88, 2.89, 2.92, 2.99, 2.101, 2.104, 2.111, 2.112, 2.115, 2.118, 2.120,
2.121, 2.122, 2.123, 2.124, 2.125, 2.126, 2.128, 2.135, 2.136, 2.137, 2.139, 2.151, 2.152, 2.153, 2.163, 2.165. Each
reading is on that passage's Check line.

## Meanings

Each passage carries one line of our own plain English (`EN (ours)`), written fresh from the Sanskrit on 2027-01-02
with the printed commentary open beside it; the commentary is named in the notes and not stored. No translation was
opened while writing, and the lines have not yet been compared with a public-domain translation; that comparison is
listed under Not yet done.

Terms fixed for this text: शिव is "Shiva"; निरञ्जन is "stainless"; अव्यक्त is "the unmanifest", महत् "the great",
अहंकार "the sense of I", तन्मात्र "subtle element", as in Gopala Tapini 2.40; पिण्ड is "body" and, of iron, darkness
and salt, "lump"; अन्तःकरण is "the inner instrument"; मनस्, बुद्धि, चित्त are "mind, intellect, thought"; प्राण,
अपान, समान, उदान, व्यान are "the breath, the down-breath, the even breath, the up-breath, the through-breath"; वायु
and अनिल are "air", पवन, प्रभञ्जन, मातरिश्वन् and नभस्वत् "wind"; कोश is "sheath"; धातु is "bodily element"; प्रपञ्च
is "the display"; विकल्प is "imagining"; विकार is "change"; वासना is "latent impression"; यम is "restraint", नियम
"observance", आसन "posture" (and "seat" in 2.90 and 2.91), प्राणायाम and प्राणसंयम "breath control, restraint of the
breath", प्रत्याहार "withdrawal", धारणा "concentration", धारण "holding"; कुम्भक is "the holding", पूरक "the
filling", रेचक "the breathing out"; सीवनी is "the seam"; योनि in 2.49 stays "yoni"; कन्द is "the bulb (kanda)"; नाडी
is "channel"; कुण्डली is "the coiled power (kundali)"; चक्र in 2.60 is "wheel"; गुद and पायु are "anus"; मेढ्र and
मेहन are "penis"; उपस्थ is "generative organ"; ब्रह्मरन्ध्र and ब्रह्मणो विवरम् are "the opening of Brahman",
ब्रह्मबिल "the hollow of Brahman"; स्फुरण is "throbbing"; अरिष्ट is "sign of death"; मर्मस्थान is "vital spot";
मात्रा is "measure"; घटिका and नाडिका (as a time) keep their names; याम is "watch"; तुरीय and तुर्य are "the fourth
(turiya)"; वृत्ति is "working"; सिद्धि is "perfection"; कैवल्य is "aloneness"; निर्वाण is "nirvana"; मुक्ति is
"liberation". The channels, the lesser airs and the postures keep their names, with the sense beside them where it
is plain. Brahma is the god, Brahman the highest reality. Words in parentheses are supplied, or give the Sanskrit
name or the sense of a name. "The commentary" is that of Upanishad Brahmayogin in the 1920 Adyar print.

**How the numbers match.** The Adyar print has a prose part, 1.1 to 1.9, and a verse part, 2.1 to 2.165. The witness
sets the prose without numbers, and the words "On this there are these verses", which open our 2.1, stand at its
end. Its verses 1 to 56 are our 2.1 to 2.56. Its 57 holds our 2.57 and 2.58. From there its number is one less: its
58 to 164 are our 2.59 to 2.165, and the closing words after its 164 are the end of our 2.165.

**Words shared with other stored texts.** Found by searching the stored Sanskrit. No stored text has a whole run of
these verses; what is shared is single halves, quarters and lists.

- 1.1: near Brihajjabala 7.9 and Aruni 1 (new this week), going to a god's world and asking. Mandalabrahmana 1.1.1
  (new this week) has the world of Aditya too, and so has Akshi 1.1.
- 1.3: near Gopala Tapini 2.40, the same row from the unmanifest to the elements, with the same English.
- 1.4 to 1.6: near Paingala 2.3, Surya 5 and Shariraka 2 to 4, the same lists of instrument, airs, senses, organs
  and objects.
- 2.1: अत्रैते श्लोका भवन्ति is in Maitrayani 4.3.1, Tarasara 2.2, Brihajjabala 5.8 and elsewhere, with the same
  English. 2.2: near Paingala 1.7, the making fivefold of the elements.
- 2.5: near Garbha 1, the seven bodily elements.
- 2.17: near Brihadaranyaka 4.3.18, the fish and the two banks; there it is said of dream and waking.
- 2.18: ततः कालवशादेव is in Muktika 1.1.43 and Nadabindu 29 (new this week), with the same English.
- 2.19: its first half has the words of Gita 8.12, second half, मूर्ध्न्याधायात्मनः प्राणम्.
- 2.30 to 2.32: near Mandalabrahmana 1.1.7 to 1.1.10 (new this week), withdrawal, concentration, meditation and
  samadhi as the forgetting of meditation. प्राणायाम and the other names of the limbs are as in Dhyanabindu 41.
- 2.32: अहिंसा सत्यमस्तेयम् is in Shariraka 8, with the same English, and in Bhagavata 11.17.21 and 11.19.33.
- 2.58: the bulb (kanda) is also in Dhyanabindu 50, like a bird's egg there.
- 2.62 to 2.64: near Yogachudamani 36 and 44 (new this week), the coiled power above the bulb in eight coils, and
  Dhyanabindu 66, which covers a door with her mouth.
- 2.65 and 2.68: near Dhyanabindu 66 and 67, the waking with fire and air, and the way up by the Sushumna.
- 2.70 and 2.71: near Dhyanabindu 52, 53 and 55, and Yogachudamani 16 to 19, the channels by name; the lists there
  have Kuhu and Shankhini where this text has the fair one and Kaushiki.
- 2.75: the seventy-two thousand channels are in Dhyanabindu 51 and 98, and Kshurika 17 (new this week).
- 2.77: near Dhyanabindu 56 and 57; its second half is the second half of Brahmavidya 67 (new this week), with the
  same English, and Yogachudamani 23 has the same five names.
- 2.96: इडया वायुमापूर्य is in Dhyanabindu 20, with the same English. 2.96 and 2.97: the count of sixteen,
  sixty-four and thirty-two is in Mandalabrahmana 1.1.6.
- 2.102: सर्वपापैः प्रमुच्यते is in Gita 10.3, Rudrahridaya 16 and 25, Rudrakshajabala 44 and Yogachudamani 34.
- 2.104 and 2.105: near Yogachudamani 105, sweat and trembling as the lowest and the middle degree.
- 2.108: near Brahmavidya 21, leaving the breathing out and the filling and staying with the holding.
- 2.115: अपानमूर्ध्वमाकृष्य is near Dhyanabindu 75 and Yogachudamani 46, where it is the root lock.
- 2.130: प्रत्याहारः स उच्यते closes Amritanada 5 and Yogachudamani 120, each with another meaning of withdrawal.
- 2.145: बद्ध्वा योगासनम् is in Amritanada 18 (new this week). 2.147: near Gita 6.24, the range of the senses.
- 2.148: कैवल्यसिद्धिदम् is in Yogachudamani 1, with the same English.
- 2.155: near Panchabrahma 10 and Dhyanabindu 29, a splendor equal to ten million suns or moons.
- 2.158: near Mandalabrahmana 2.3.6, liberation that stands in the hand. 2.158: the lamp where there is no wind is
  in Gita 6.19 and Adhyatma 2.35.
- 2.162: ब्रह्म संपद्यते is in Gita 13.30, Annapurna 5.79 and Amritabindu 6, with the same English, and in Maha
  4.91.
- 2.163: near Maitrayani 4.3.1, the fire that has no fuel, with the same English for the shared words.
- 2.165: सुषुप्तिवद्यश्चरति is in Maha 2.46, with the same English; कैवल्यमश्नुते with the closing word is in
  Dhyanabindu 106 and Shukarahasya 53.

Notes on single lines:

- **1.1:** The name means "one with three tufts". The commentary says that ब्राह्मण here means a child of Brahma,
  and that his name is Sanatana, a sage. "Went to the world of Aditya": the sun god is asked.
- **1.2:** The commentary takes किं तु as "but": what people imagine is not lasting, yet Shiva, its ground, is.
  ऐक्यं भिन्नवत् is taken as "the oneness, as if divided"; the commentary supplies "having gone into" oneness. The
  likeness is iron in which fire and metal seem one. सच्छब्द is the word "being", from Chandogya 6.2.1, as the
  commentary says. शबल is by the letter "variegated"; "mixed with" follows Paingala 3.3 and its like.
- **1.3:** The commentary adds the three qualities: each step has more of darkness than the one before.
- **1.4:** अखिल, "the whole", is taken as "having many divisions". The commentary says that one body, the world, is
  meant. The long compound at the end is a list; the commentary gives an example for each word.
- **1.5:** "(Is)" is supplied. The commentary says that these are the shares of space, and then of air and the rest.
- **1.6:** The five airs are not named with their works; the order is that of 1.5: the even breath makes even, the
  up-breath leads up, the through-breath seizes, the down-breath cooks, the breath breathes out. The witness has
  "hearing" for "cooking". The commentary says only that the objects are now told.
- **1.7:** One work for each element: space gives room, air shakes, fire sees, water makes a lump, earth holds.
  विधूत is "shaken", taken as the act. जैव is "of the living being"; a manuscript corrects it to एव, "only".
- **1.8:** The twelve are the twelve gods named. "The senses" is अक्ष. The commentary takes the knower as the living
  self which takes the inner instrument, the knowledge of all limbs, as itself.
- **1.9:** The subject changes from sentence to sentence; only one predicate, "stands", is given. अधिष्ठित is taken
  as "presided over by"; it could also be "resting on". "Space stands" and the like: the commentary says that in
  space it stands as space. At the end it supplies: whoever knows so becomes the inner ruler. अन्न, "food", is here
  earth.
- **2.1, 2.2:** One sentence runs over the verse end and has no main verb; "(set)" and "(Brahman)" are supplied with
  the commentary, which takes पृथग्भूते as "in the partless Brahman, which is separate from the sixteen parts". The
  five words inner instrument, through-breath, eye, taste and anus stand, it says, for space, air, fire, water and
  earth. Each element keeps half of itself and gives the other half, cut in four, to the four others.
- **2.2:** संस्थितः is singular; "(A share)" is supplied with the commentary.
- **2.3:** The print has ना[अ]परान्, with the letter in brackets set by its editor. The commentary says: they know
  the later ones as the lower. It leaves the न without a place, and so does our line; with the न the words would say
  "they do not know the later ones as lower", and in the witness "they do not know the later ones as higher".
  ऊर्ध्वे is taken with the commentary as "first"; it is also "above".
- **2.4:** ओतं प्रोतं, "warp and weft", is given as "woven lengthwise and crosswise". चेतन is what is conscious.
- **2.5:** The four kinds are, in the commentary, those born from a womb, and the rest: from an egg, from sweat and
  from a sprout. शुक्ल, "the white", is semen.
- **2.6:** "(Say that)" is supplied with the commentary, which says: some say so, and the joining is that of semen
  and blood. "In that" is, there, in the heap of the elements.
- **2.7:** The commentary takes the gods as Indra, Brahma and the others, in whom sattva prevails, or else as the
  senses.
- **2.8:** The commentary says that the dense lump is one's own ignorance, and that it rests on the mind, whose seat
  is the throat.
- **2.9:** The commentary quotes a saying that the fourth is set in the head. परंपदे is taken as "in the highest
  state".
- **2.10:** The commentary says: the three other states are found in waking, and not in the others.
- **2.11, 2.12:** One sentence runs over the verse end. "(The self)" and "(other)" are supplied. The commentary
  says: as the sheath of food bears the other sheaths, so the living being bears the sheaths, and Shiva is there
  untouched by their changes.
- **2.13:** तथा, "so", stands twice in the base and is left out as a mere joining word.
- **2.14:** रसाशय is "a store of juice", any liquid that is churned.
- **2.15 to 2.17:** The commentary says that Shiva becomes the living being by taking the not-self as the self, and
  that the southern course is reached by rites done from desire. The sentence runs from 2.15 into 2.16. विमोक्षात्
  is taken as "until release"; it could be "from release".
- **2.18, 2.19:** One sentence runs over the verse end. "(Goes)" is supplied.
- **2.19:** The commentary takes the first yoga as hearing the Vedanta, and the second as dwelling on it.
- **2.20:** The commentary quotes "all this is Brahman": first one sees Shiva in every change, then no change in
  Shiva.
- **2.21:** "What makes yoga shine" is, in the commentary, the self. The plural योगैः is "by the ways of yoga".
- **2.22:** "(Ignorance)" and "(as)" are supplied from the commentary, which says that what is cut is the ignorance
  that bars the way to Brahman, and that the razor is the yoga of practice. The verse itself names no object and has
  no "as". Nothing on the body is meant.
- **2.23:** शिखा is "crest" or "flame"; elsewhere in the library it is the hair tuft. The commentary has "the crest
  of yoga", and so "(of yoga)" is supplied.
- **2.24 to 2.28:** The sentences run over the verse ends. क्रियायोग is the same as कर्मयोग here.
- **2.28 to 2.32:** The eight limbs are told here as states of mind; the commentary says that this is for the best
  pupils, and that the postures and the breath control after 2.34 are for the middling ones.
- **2.31:** धारणा धारणं विदुः has two words for holding; the line takes the second as an explanation.
- **2.34:** The word इति stands after the first half in the base, and is given as "these (are the ten observances)";
  they are counted from 2.33. मति is "conviction". Two manuscripts have no मति. The list of restraints and
  observances is by ten and ten.
- **2.35:** पूर्वोत्तरे is hard. It is taken as "before and behind"; it could be "first and last" or "in front and
  above". The commentary only says that the svastika is told.
- **2.36:** गोमुखं यथा, "as a cow's face is", explains the name.
- **2.38, 2.40, 2.44, 2.46:** व्युत्क्रमेण is "in reversed order", taken as "crosswise", the left on the right side
  and the right on the left. In 2.40 "(holding)" is supplied; the commentary says: bound with the two hands.
- **2.41:** व्योमस्थ is "in the air": the body is lifted on the hands.
- **2.44 to 2.46:** The seam is the line between the genitals and the anus. The plural in 2.44 is the print's. In
  2.45 "(the feet)" is supplied; the witness has the word.
- **2.48, 2.49:** The fish seat begins in the middle of 2.48. The sense of the hand wound around the knees is not
  plain.
- **2.49, 2.50:** योनि is here the place between anus and genitals, as in Dhyanabindu 74. "(Heel)" is supplied.
- **2.51:** पश्चिम is "west" and "the back". ताण is taken as "stretching"; the witness has the common word तान. In
  Yogachudamani 49 the same words mean the drawing back of the belly.
- **2.54, 2.55:** The commentary says that the measure of body and breath is told because it helps the practice, and
  after it the fruit. "Than it" is supplied in sense: the breath is to go no farther than the body, or less far.
- **2.56, 2.57:** "(Is the fire)" is supplied; the commentary has "know the fire". अन्यत् is taken as "otherwise".
- **2.58, 2.59:** आयत is "wide" here. द्विज in 2.59 is "bird"; elsewhere in the text it is the twice-born pupil.
- **2.60:** "I" is, in the commentary, the inner ruler; it quotes Gita 18.61.
- **2.62:** "Above it" is, in the commentary, above the wheel of channels.
- **2.63:** The eight natures are, in the commentary, those of Gita 7.4: earth, water, fire, air, space, mind,
  intellect and the sense of I. It takes the movement of the air as the breath and the down-breath made one.
- **2.63, 2.64:** One sentence runs over the verse end. What she holds in check is taken as the air, the water and
  the food.
- **2.66:** The commentary explains nothing here. अपान is taken as the anus, the place of the down-breath.
- **2.67:** चतुष्प्रकारद्व्ययुते is dark: "joined with the two of four kinds". It may mean twice four channels
  around the Sushumna. The footnote says that this half-verse is set from two manuscripts. The commentary is silent.
- **2.69:** The commentary says that she is called Vaishnavi because Vishnu presides over her.
- **2.73:** शुभा is "fair"; it is taken as the name of a channel, since 2.74 counts ten. In the base अवलम्बुसा could
  also be read.
- **2.79:** जीवात्मन् is "the living self". The list of places runs into 2.80.
- **2.83:** The verb कुर्यात्, "would make", is kept.
- **2.85:** उज्जीर्यते is a rare word, taken as "is digested"; it could be "is raised up".
- **2.87:** क्षपयोः, a dual, is explained by the commentary as the closing and the opening of the eyes. By the
  letter it is "the two nights" or "the two wastings"; the witness has "sneezes".
- **2.90, 2.91:** "Supplied with the things" goes with the place. तावद्, "so much", has no measure beside it.
- **2.93, 2.94:** One sentence runs over the verse end. The commentary takes the seal of yoga as the closing of the
  nose, or as the three locks, or takes it that the hands are in the seal of consciousness.
- **2.94, 2.95:** The commentary says: first the bad air is let out, then air is filled in, then it is cleansed by
  the holding, then all is let out.
- **2.98:** "In order" is, in the commentary, in by the Ida and out by the Pingala, and "in reversed order" the
  other way.
- **2.101:** The commentary says that it is to grow by one measure each day.
- **2.106, 2.107:** The second half of 2.106 runs into 2.107, which tells the signs of the highest. पापरोग is taken as
  "sins, diseases"; it can also be one word, "foul disease".
- **2.108:** The commentary says that this is for one who is firm in the holding alone.
- **2.111, 2.112:** The hour of Brahma is the last part of the night before dawn. अभ्यस्यतुश्च is as printed; the
  footnote says that अभ्यस्यतश्च would be right, and the line follows that sense.
- **2.113:** The commentary says that by holding the air in the sick limb the disease there stops and life grows
  longer. That is not true.
- **2.114 to 2.116:** The commentary calls this the six-mouth seal (shanmukhi), for the sake of power over the mind.
  The base has कारणानि, "causes", where the witness has करणानि, "instruments"; the line takes it as the instruments.
- **2.118, 2.119:** यावन्तः is plural and fits no word; the line takes it as "as long as", with the witness and the
  commentary. The commentary takes the Shankhini as the nose, which has turns inside like a conch, the southern
  opening as the right nostril and the northern as the left, and says that in good yogis the breath goes in the
  Sushumna.
- **2.120:** मत्वायनादिकम् is taken as मत्वा and अयनादिकम्; the witness has "month, season, half-year".
- **2.121:** The commentary says that this is how the division of time is known. अङ्गुष्ठ is the thumb or the big
  toe.
- **2.122 to 2.127:** An old belief, told as the text has it. The commentary says only that the text explains its
  own words. It gives no reason for any sign.
- **2.125:** सत्व is "being", "creature" or "spirit"; सत्वदर्शने is not plain. The witness has "when it is seen".
- **2.126:** The first words have no subject; "(it)" is supplied. The throbbing or the breath may be meant.
- **2.128:** क्षर is "perishing"; four manuscripts and the witness have क्षय, "wasting", which has the same sense
  here.
- **2.129:** "If" has no "then"; the words run on into 2.130.
- **2.130:** "(The breath)" is supplied from the commentary, which speaks of going up and down the eighteen places.
- **2.132, 2.133:** मूलमूर्ध्वं च जानुनी मूलं च is hard: what the "root" is the root of is not said. The commentary
  counts eighteen places; the list can be counted in more than one way.
- **2.136, 2.137:** A ghatika, or nadika, is a sixtieth of a day and a night, about twenty-four minutes. अर्जुन is
  "white" or "silver".
- **2.135 to 2.141:** The commentary says that whoever does this conquers the elements. That is not true.
- **2.138, 2.139:** The number runs over the verse end. "From the middle of the body to the hips" is by the letter.
- **2.141:** भिन्नाञ्जन is eye-black that has been broken up, a shining dark blue.
- **2.142, 2.143:** One sentence runs over the verse end; the commentary takes it as meditation. पूरयेत्, "should
  fill in", stands for thinking of Narayana while the breath is filled in.
- **2.146:** In the print both dandas are missing after the number.
- **2.148:** In the print one danda is missing after the number. The commentary says that sin stands for all three
  kinds of karma.
- **2.151, 2.152:** The commentary says that what is beyond the fourth is the truth of Vishnu and nothing else.
- **2.152, 2.153:** "Joined with meditation alone" goes with the one who meditates. अधोक्षज is a name of Vishnu.
- **2.156 to 2.158:** A new meditation begins in the middle of 2.156, without qualities, as the commentary says. It
  takes the kadamba ball as the wheel of a thousand spokes in the head.
- **2.160:** The commentary says that the powers come to one who desires, and samadhi to one who does not.
- **2.161, 2.162:** One sentence runs over the verse end.
- **2.163, 2.164:** "(Comes to rest)" is supplied. In 2.164 मनःप्राणः is hard; the commentary has "the one whose
  limiting adjunct is the breath". The lump of salt is thought of as dissolved in water. शुद्धसत्त्व is "pure being";
  it can also be "pure sattva".
- **2.165:** The print sets its number before the closing words. विश्व is "everything".

Places marked as uncertain:

- 1.9: अधिष्ठित, "presided over by" or "resting on".
- 2.1 and 2.2: how the words hang together.
- 2.3: the न before अपरान्, and the letter in brackets.
- 2.6: whether "some say" or "some bodies".
- 2.17: विमोक्षात्.
- 2.23: शिखा, "crest" or "flame".
- 2.35: पूर्वोत्तरे.
- 2.48: the hand wound around the knees.
- 2.67: चतुष्प्रकारद्व्ययुते.
- 2.73: whether शुभा is a name.
- 2.85: उज्जीर्यते.
- 2.87: क्षपयोः.
- 2.91: तावद्, without a measure.
- 2.112: अभ्यस्यतुश्च.
- 2.118: यावन्तः.
- 2.125: सत्वदर्शने.
- 2.126: what has settled in the belly.
- 2.132 and 2.133: the "roots", and the count of eighteen.
- 2.163 and 2.164: where the sentence ends, and मनःप्राणः.

## How to use a line

0. **Only where the audience shares the tradition** (Rajesh Namase, 2026-11-09). The Trishikhibrahmana Upanishad is
   told by the sun god, calls the highest Shiva and also Vishnu, and rests on the Upanishads' own belief; in a
   mixed-faith thread, use the references in `../../../sayings/` instead.
1. Pick the line from Index A for a group, or the one from Index B for your own decisions; open
   [`trishikhibrahmana.md`](trishikhibrahmana.md), copy the Sanskrit exactly (a hyphen at a line end is the print's;
   leave it out), and give the reference and our meaning in the same message. Quote only the words the row gives.
2. Format: `Trishikhibrahmana 1.1: "भगवन् किं देहः किं प्राणः किं कारणं किमात्मा" (Blessed one, what is the body? What
   is the breath? What is the cause? What is the self?).` Always give the number with its dot: the prose part is 1,
   the verse part is 2, and another print counts the verses one lower from 2.59 on.
3. Hard lines apply: a line supports the point and never labels a person. Leave out "best of Brahmins" (2.24), "best
   of the twice-born" (2.25, 2.61, 2.80, 2.88, 2.114) and "twice-born one" (2.34, 2.133): they address one pupil, and
   no one is better than another by birth. Never say of a person that they are deluded (2.16) or dark at heart (2.8).
4. **The signs of death (2.121 to 2.128) are never quoted, listed or retold, not even as a curiosity, and never with
   their numbers.** They are not true. If a person says that they have found such a sign in themselves, tell them
   plainly that it tells nothing about the time of anyone's death, that what they feel or see is a matter for a
   doctor, and do not leave them alone with the fear. Say the same to a family at a sickbed.
5. **No one is ever told to try a practice from these lines.** That holds for the postures, the gaze, the breath
   control with its counts and times, the closing of the senses with the hands, the places of 2.130 to 2.133, and the
   little food and little sleep of 2.103. If a person says that they have tried it and feel faint, in pain or in fear,
   tell them to stop and to see a doctor.
6. **The cures are not true.** Never bring 2.39, 2.106 or 2.109 to 2.113 to someone who is ill or to those who care
   for them, and never as a reason to put off a doctor, a medicine, an operation, food or sleep.
7. **2.22 is never quoted, not in part and not on a picture or a card.** Its likeness is for ignorance alone and never
   for a person or a body.
8. **The private parts (2.38, 2.44 to 2.46, 2.49, 2.66, 2.73, 2.80, 2.125, 2.131) are not for groups and not for
   children.** No teacher may use these lines to look at or touch a pupil. A person to whom this was done may always
   tell, whatever they were asked to keep secret, and help from outside is right: a friend, a doctor, a helpline, the
   police.
9. **Never bring this text to someone who thinks of dying or of hurting themselves.** Leave it aside, stay with them
   if you can, and help them reach a person they trust or a crisis line in their country, at once. If they are in
   danger now, call the local emergency number.

## Index A: for groups (each passage witness-checked or better; meanings are ours)

| Situation in a thread | Passage | Line to quote | Our meaning |
|---|---|---|---|
| A group that shares the tradition asks what this Upanishad sets out to answer | **1.1** | भगवन् किं देहः किं प्राणः किं कारणं किमात्मा | Blessed one, what is the body? What is the breath? What is the cause? What is the self? The second half of the passage; Trishikhi asks it of Aditya, the sun god. Quote it as the text's questions, and not to someone who feels unreal |
| A group that shares the tradition asks how this text tells the rise of the world | **1.3** | ब्रह्मणोऽव्यक्तम् । अव्यक्तान्महत् । महतोऽहंकारः । अहंकारात् पञ्चतन्मात्राणि । पञ्चतन्मात्रेभ्यः पञ्चमहाभूतानि । पञ्चमहाभूतेभ्योऽखिलं जगत् | From Brahman (came) the unmanifest. From the unmanifest, the great. From the great, the sense of I. From the sense of I, the five subtle elements. From the five subtle elements, the five great elements. From the five great elements, the whole world. The whole passage. Quote it as what this tradition teaches, not as natural science |

## Index B: personal counsel (for one's own decisions; not for quoting at a person)

| Situation | Passage | Line | Our meaning |
|---|---|---|---|
| I keep going over a quarrel and imagine more and more of what the other person meant | **2.14** | यथा रसाशये फेनं मथनादेव जायते । मनोनिर्मथनादेव विकल्पा बहवस्तथा | As in a store of juice foam is born from churning alone, so from the churning of the mind alone many imaginings (are born). The whole passage. It is a reminder to let the matter settle before I answer. It is not for thoughts that come from an illness, a shock or a real danger |
| I am about to send something and want to test it first: would it hurt, is it true, is it mine to use | **2.32** | अहिंसा सत्यमस्तेयं | Harmlessness, truth, not stealing. Quote these words only, the first three of the ten restraints. Harmlessness counts for me too: it is no reason to stay with a person who harms me |

## Do not use in groups

These passages stay readable in the Reading Room. Each one below carries its "Do not use in groups" line in its
block, with its row in `docs/caution-labels.tsv`; the text's `reading` layer also keeps every passage out of
guidance until a passage is given a `Guide: yes` line. The whole text speaks from within one faith; rule 0 above
covers that, so it is not listed as a reason here.

| Passages | Why |
|---|---|
| 2.121, 2.122, 2.123, 2.124, 2.125, 2.126, 2.127, 2.128 | Signs in the body that are said to tell when a person will die: none of it is true, and no such sign tells anyone's time of death. Never to anyone who is ill, dying, old or afraid for their health, to their family, to the bereaved or to a child, and never to someone who thinks of dying or of hurting themselves. What a person feels or sees in their body is a matter for a doctor. Never with the numbers. Never guidance |
| 2.120 | Time read from one's own breath, which leads to those signs: not true, and not safe to try from a book. Never to someone who is ill or afraid of death, or who thinks of dying. Never guidance |
| 2.118, 2.119 | The breath passing from one nostril to the other: never to someone who is anxious about their breathing or their health. Never guidance |
| 2.22 | A likeness that is for ignorance alone and never for a person or a body: never to someone who hurts themselves or thinks of dying, not in part, not on a card. The breath practice it names is not safe to try from a book. Never guidance |
| 2.94, 2.95, 2.96, 2.97, 2.98, 2.99, 2.101, 2.108, 2.109 | Breath control, with counts, a long holding and many rounds: not safe to try from a book, least of all with an illness of the heart, lungs or eyes, in pregnancy, or after fits, fainting or psychosis. Never with the counts, never to a child, and never to someone who thinks of dying or of hurting themselves. Never guidance |
| 2.19, 2.53, 2.55 | The breaths set in the head, breath control named, the air made less by yoga: not safe to try from a book, and never to someone who thinks of dying or of hurting themselves. Never guidance |
| 2.115, 2.116 | The senses closed with the hands: not safe to try from a book, alone or with others, and no one should have it done to them. Never to a child or a young person, never to someone who thinks of dying or of hurting themselves. Never guidance |
| 2.114, 2.117 | The wind held by the mind, and mind and breath in one's own power: not safe to try from a book, and never to tell someone with racing thoughts, panic or a breathing illness that they lack will. 2.114 is also never for someone who thinks of dying. Never guidance |
| 2.110, 2.111, 2.112, 2.113 | Freedom from all diseases, long life, perfect speech and a sick limb made well by held breath: that is not true. Never to someone ill or to those who care for them, never in place of a doctor, and never to someone who thinks of dying or of hurting themselves. The practice is not safe to try from a book. Never guidance |
| 2.102, 2.104, 2.105, 2.106, 2.107 | Freedom from all sins, long life, a body that rises, illnesses and sins destroyed, and knowledge of past and future from breath control: that is not true. Sweat, trembling and little urine are no steps upward. Not safe to try from a book, and never to someone who thinks of dying or of hurting themselves. Never guidance |
| 2.103 | Little food, very little sleep, and so bright and strong: that is not true. Never to someone who eats too little, cannot sleep or is in mania, or who thinks of dying or of hurting themselves. Never guidance |
| 2.129, 2.130, 2.131, 2.132, 2.133 | The breath drawn from place to place in the body and held: not safe to try from a book, and nothing is to be done to these places. Never to someone who thinks of dying or of hurting themselves. 2.129 is also never for someone in mania or psychosis, 2.131 never for groups or children. Never guidance |
| 2.135, 2.136, 2.137, 2.138, 2.139, 2.140, 2.141, 2.142, 2.143 | The breath set and held in the parts of earth, water, fire, air and space, for set times: not safe to try from a book, never with the times, and never to someone who thinks of dying or of hurting themselves. Never guidance |
| 2.148, 2.149 | A god thought of with held breath, and the sin of seven births destroyed by it: that is not true, and the practice is not safe to try from a book. Never as a pardon, never to someone full of guilt, and never to someone who thinks of dying or of hurting themselves. Never guidance |
| 2.92, 2.93, 2.145, 2.146 | Posture, fixed gaze and tongue: not safe to try from a book, least of all with an illness of the eyes or after fits. "Very soon" is no promise of ours. Never guidance |
| 2.65, 2.100 | A power woken by air and fire, and the lotus of the heart opened: not safe to try from a book. Never to someone who feels heat, shaking or a pain in the chest, as if it were a good sign; that needs a doctor. Never guidance |
| 2.35, 2.36, 2.40, 2.41, 2.42, 2.43, 2.47, 2.48, 2.50, 2.51, 2.91 | Postures told step by step: not safe to try from a book, least of all with hurt joints, in pregnancy, after an operation or for a child. Never guidance |
| 2.37, 2.39 | A posture that "destroys sin" and one that takes away all diseases and poisons: that is not true. Never as a pardon, never in place of a doctor. Never guidance |
| 2.38, 2.44, 2.45, 2.46, 2.49 | Postures that press on the anus, the penis and the places between: not for groups or children, never to someone who was sexually abused, never for a teacher's use, and not safe to try from a book. Never guidance |
| 2.52 | The easy posture for one "who is not able": never to shame a person for a stiff, old, ill or disabled body. Never guidance |
| 2.23 | The crest of yoga reached by eight limbs, control of the breath among them: not safe to try from a book. Never guidance |
| 2.33 | Measured food, austerity, patience, giving: never to someone who starves or hurts their body, to a child or to someone ill, and never to keep anyone with a person who harms them or to press for money. Never guidance |
| 2.89 | A solitary place "free of all ties": never to push anyone to leave their people, and never to someone who is lonely or who thinks of dying or of hurting themselves. Never guidance |
| 2.28, 2.29, 2.30 | Dispassion toward the body, indifference toward all things, and the world a false appearance: never to someone who starves or hurts their body, is depressed, feels unreal, was wronged or thinks of dying. Never guidance |
| 2.18, 2.62, 2.69, 2.134 | A turn to the north, a living being mounted on the breath, a way to nirvana and a sea crossed over: never to someone who is dying, bereaved or thinks of dying. We do not promise it, and it is no reason to die. Never guidance |
| 2.87 | A dead body and the air it is given: never to someone who is bereaved, near a person who has died, or who thinks of dying. Never guidance |
| 2.156, 2.162, 2.163, 2.164, 2.165 | The mind's working destroyed, no more birth and death, a fire without fuel, a lump of salt dissolved, a life as if in deep sleep: never to someone who thinks of dying or of hurting themselves, is dying, bereaved, depressed or lonely, or feels unreal. Peace can be found alive, with help. We do not promise it, and it is no reason to die. Never guidance |
| 1.2, 2.9, 2.60, 2.152, 2.161 | All as Shiva, the self with endless power, "I" who turn the wheel, the self called Vishnu, "I alone am the highest Brahman": never to someone in mania or psychosis, and never for a teacher's standing. Never guidance |
| 2.31 | "I am that, consciousness alone", and thought that does not move: never to someone in mania or psychosis, or whose thoughts race. Never guidance |
| 1.8, 1.9 | Gods who preside over the senses: never to or about a person with a disability, as if a god had left them. Never guidance |
| 1.5, 1.6, 2.5, 2.6, 2.7, 2.54, 2.56, 2.57, 2.58, 2.59, 2.63, 2.64, 2.67, 2.68 | Elements, fire, bulb, coiled power and the first channels: an old picture, not anatomy, and no reason to put off a doctor. Never guidance |
| 2.70, 2.71, 2.72, 2.74, 2.75, 2.76, 2.78, 2.79, 2.81, 2.82, 2.83, 2.84, 2.85, 2.86, 2.88 | Channels and airs with their places and their work: an old picture, not anatomy, and never to explain a pain, a numbness or trouble with breathing, eating or passing water. Never guidance |
| 2.66, 2.73, 2.80 | The same picture, with the anus and the penis named: not for groups or children. Never guidance |
| 2.8, 2.16 | A seed of darkness in the heart, and a living being deluded: never to someone who is depressed, ashamed or in doubt, and never to belittle a person. Never guidance |
| 2.17 | "Hundreds of various wombs": never to someone ill, disabled, poor or abused, as if they had earned it, and never to someone who lost a child. Never guidance |
| 2.15, 2.25, 2.26 | Peace by giving up action, and the mind bound to what must be done: never to push anyone to drop their work or their treatment, to drive someone who is worn out, or to hold a person to the work of their caste. Never guidance |
| 2.20, 2.21, 2.27 | A yogi who "does not perish", no success without yoga, and "every perfection": that is not true as a promise, and never to someone who is ill, dying, bereaved or slow to learn. Never guidance |
| 2.24 | The hearer called "best of Brahmins": never to rank people by birth. Never guidance |
| 2.34, 2.144 | The hearing of the Vedanta, prayer and a vow, and forms of Vishnu in the body: never to tell a person of another faith how they must pray. Never guidance |
| 2.61 | A spider in its cage of threads: never to someone who feels trapped, driven or watched. Never guidance |
| 2.90 | A seat with an antelope skin: no reason to buy or hunt one, and no first step to a practice of one's own. Never guidance |
| 2.147 | The whole range of the senses held back: never to someone who feels numb, or who is ashamed of desire. Never guidance |
| 2.150, 2.151 | Waking, dream, sleep and the highest placed in throat, palate, brows and head: never to explain bad sleep, fainting, a coma or an injury of the brain. Never guidance |
| 2.153, 2.154, 2.155 | Ten million suns, and a god with many faces and raised weapons: never as leave to look at the sun, never as a call to violence, and never to someone in psychosis or to a frightened child. Never guidance |
| 2.157, 2.158, 2.159 | A light and a god seen in the heart, and liberation in the palm of the hand: never to someone who sees what others do not, and never as a test. We do not promise it. Never guidance |
| 2.160 | Powers that come "with ease": that is not true. Never for a teacher's standing. Never guidance |
| 2.14 | Imaginings from "the churning of the mind alone": never to someone with troubled or forced thoughts, or in psychosis. In Index B, for thoughts one has stirred up oneself, as private counsel only |
| 2.32 | "Chastity" can be used to shame or to press, and "forgetting the meditation" to praise an absent state that needs a doctor. In Index B for three words only, as private counsel only |

The rest of the text (1.1, 1.3, 1.4, 1.7, 2.1 to 2.4, 2.10 to 2.13, 2.77) carries no caution: the four questions, the
rise and the sharing out of the elements, the states and the sheaths, and a list of names.

**Leads tested.** Every lead of the notes was tested against its passage, and every passage was read for harm. Not
taken up: the leads on 1.3, 1.4 and 1.7, which only tell how the world is divided, and on 2.10 to 2.13, which speak of
states and sheaths and of no one's illness; the lead on 1.1 became a note in Index A. Since 2.121 to 2.128 are the
gravest lines of the text, each of their cautions says in its first sentence that it is not true, and none repeats a
time. The cautions on 2.22, 2.115 and 2.116 say who must not be given the line and do not retell it. Added, where the
notes have none: the addresses "best of Brahmins", "best of the twice-born" and "twice-born one" in 2.24, 2.25, 2.34,
2.61, 2.80, 2.88, 2.114 and 2.133, and what a person may do about a teacher in 2.160 and 2.161.

**MAP candidates.** No row is added to `MAP.md` yet. None is proposed: 1.1 and 1.3 are for groups that share the
tradition, and 2.14 and 2.32 are for one's own reading, 2.32 in three words alone.

**Guide lines.** None is added or proposed; choosing them is for Rajesh Namase.

## Corrections log

- **2027-01-02, ingest.** Two readers transcribed the 174 passages from the page images of the 1920 Adyar print, each
  without seeing the other's work, and the two reads were compared by script: no letter differs.
- **2027-01-02, witness.** The 1925 Nirnaya Sagar print was read twice independently from its page images and compared
  by script: 65 passages differ in words (listed under Verification) and the rest only in spelling, sandhi, word
  division and dandas.
- **2027-01-02, meanings.** English lines written from the Sanskrit, with the printed commentary open.
- **2027-01-02, stage 4.** Added by another writer: the introduction, How to use a line, the indexes, the do-not-use
  list and a caution line in the block of 161 passages, with the rows for `docs/caution-labels.tsv`.
- **2027-01-02, registration.** The text registered as unreleased in the `reading` layer.
- **2027-01-02, review.** A fresh reviewer who had written none of the text compared every passage with the page,
  every English line with the Sanskrit, and the introduction, the indexes, the cautions and this file with the
  passages. It found 7 points that had to change and 22 that could be better; all are answered. With that the
  introduction is approved after cross review, by the rule of 2026-12-29 (Rajesh Namase).

## Not yet done

- **MAP rows:** none, and none is proposed; the reason is given above, under Do not use in groups.
- **Meanings against a public-domain translation**, as was done for the Prashna.
