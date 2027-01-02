# Adhyatma Upanishad: the whole text

The *Adhyatma Upanishad*: 72 numbered passages: one of prose, then 70 verses and a closing passage of prose, all stored in one file, [`adhyatma.md`](adhyatma.md).

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-23, on the instruction to add every Upanishad to the
reading section (Rajesh Namase, 2026-12-22, GitHub issue #114). The base is the 1921 Adyar print; that choice is ours,
made for this text on 2026-12-23 (see Edition and conventions), and is
confirmed (Rajesh Namase, 2027-01-02). Stage 3 (meanings) done
2026-12-23: every passage has our one-line English (see Meanings below). Stage 4 (indexes and caution lines) done 2026-12-29; no MAP row is added, and MAP candidates are
listed below. Stage 5 (a fresh-context review) done 2026-12-24. The introduction below is approved after cross review (see the
Corrections log). The text is registered
in `docs/texts.json` and released to the
public site on 2027-01-02.

**Name.** Both prints head the text अध्यात्मोपनिषत्, so the registry's Devanagari title is अध्यात्मोपनिषत्. The 1925
print adds ॥ ७६ ॥, its number in that book, and closes the text इति अध्यात्मोपनिषत्समाप्ता. The Adyar print has no
closing line that names the text, which ends with इत्युपनिषत् inside 2.71; the closing line of the commentary counts
it number 73.

**Layer.** Registered in the `reading` layer, so no passage is offered as guidance until a passage is chosen for the
Guide with a `Guide: yes` line.

## Introduction (approved after cross review; Rajesh Namase, 2026-12-29)

> The Adhyatma Upanishad opens with the one unborn self, always within the body, in a hidden place it calls the
> cave. Earth, water, fire, air, space, mind, intellect, ego and even death are its body, and none of them knows
> it. It is the inner self of all beings, the one god, Narayana (1.1).
>
> The verses then teach how to remove the sense of I and mine from what is not the self, such as the body and
> the senses (2.1 to 2.11). One of them calls the body impure and compares it to a Chandala, a person whom the
> caste order treated as an outcast (2.6). That comparison is an insult, and no person and no body is impure.
> Latent impressions, the traces that the past leaves in the mind, wear away (2.12, 2.13), and in firm abiding
> in Brahman one must never be careless (2.14, 2.15). From the god Brahma down to a tuft of grass, the limiting
> adjuncts, which make the one self seem many, are merely false, and in the one reality there is no difference
> (2.19 to 2.27). Dispassion leads to awakening, awakening to withdrawal, and withdrawal to peace (2.28, 2.29).
> The words "That" and "You", from the saying "You are that", are explained (2.30 to 2.32). Hearing, reflection,
> deep meditation and samadhi are defined; in samadhi the mind is like a lamp where there is no wind (2.33 to
> 2.35). Samadhi dissolves the store of karma, the deeds of the past, and then the sentence, known before only
> indirectly, gives direct awakening (2.36 to 2.40). Then come the limits of dispassion, awakening and
> withdrawal (2.41, 2.42) and the person liberated while living (2.42 to 2.48).
>
> A discussion of karma follows. Karma that has begun to bear fruit runs its course, like an arrow already let
> go (2.49, 2.53, 2.54); stored karma dissolves through knowledge, and karma to come does not touch the one who
> knows (2.50, 2.51). Then even begun karma is denied for one who stands as the self (2.55 to 2.60). Brahman is
> described (2.61 to 2.64). One who has known the self speaks, saying among other things "I am Hari" and "I am
> Sadashiva", names of Vishnu and Shiva (2.65 to 2.70). A line of teachers, from Apantaratama to Rama, who gave
> the knowledge to all beings, closes the text (2.71).

## Numbering

By part and passage (`Adhyatma 2.12`). The Adyar print numbers the opening prose ॥ १-१ ॥ and then starts again at 1
and runs to 71. The opening prose is 1.1 here, stored with ॥ १ ॥, and the numbers 1 to 71 are 2.1 to 2.71; the "2" is
ours, since the print has no name or number for this part. After the number of 2.6 only one danda shows in the print,
and the usual two are written. The 1925 Nirnaya Sagar print gives the opening prose no number and sets its ॥ १ ॥ after
the prose and the first verse together. It counts 69 verses, because it sets three lines under its 59 and its 63, so
from 2.60 on its division differs and from 2.65 on its number is one lower; it leaves the closing prose unnumbered.
Its numbers cannot be used. Some sentences run across passages, for example 2.42 into 2.43, 2.59 into 2.60, and 2.61
to 2.64.

## Edition and conventions

- **Base:** the text as printed in the 1921 Adyar print (below), the Upanishad's text set in larger type above the
  commentary, printed pp. 12 to 25. It is chosen as the base because it numbers every passage, while the 1925 Nirnaya
  Sagar print gives the opening and the closing prose no number of their own and divides the verses differently from
  2.60 on (see Numbering).
- **The scan.** Read from archive.org `wg1243`, leaves n45 to n58 (leaf = printed page plus 33). Both readers opened
  the title page first.
- **Two reads.** Every passage was read from the page images twice, independently (2026-12-23), by two readers working
  separately, neither opening the other's transcription, the repository or an e-text. Compared by script, the two
  reads match on every letter and mark of all 72 passages.
- **No mark is supplied and no letter corrected from the witness.** The stored text is the base print's throughout.
- **Spelling, sandhi and word division follow the print.** Differences of that kind in the witness are not listed; a
  Check line names every reading that differs in words.
- **Line breaks** follow the print. A hyphen at a line end is the print's.
- **Marks:** each passage ends ॥ N ॥ in Devanagari digits, as the library writes them; the print's dandas inside a
  passage are kept.
- **Not stored:** the peace chant, given by its first words only (पूर्णमदः—इति शान्तिः), the editor's topic headings
  above the passages, his footnotes of variant readings, and Upanishad Brahmayogin's commentary with its closing
  lines.
- **A likely misprint kept:** 1.1 has मृन्युमन्तरे, with a clear half न, between मृत्युः and मृत्युर्न; both readers
  saw the same letters on the enlarged page. The 1925 print has मृत्युमन्तरे, and our English reads the word so. Also
  kept: यस्यापःशरीरं without a space in 1.1 (the 1925 print has it so too), and कथाऽपि in 2.46, where a footnote gives
  कदा and the 1925 print has कदापि.
- **Square brackets:** in 2.58 the print sets कुतस्त[स]त्त्वमसत्यस्य. The bracket is the print's own suggestion and is
  not stored; the stored text has कुतस्तत्त्वमसत्यस्य.
- **The scan:** printed p. 20 (2.37 to 2.41 and the first line of 2.42) is worn, and स often looks like म there
  because its tail is gone; both readers read स. The same happens in places on p. 24. In 2.38 the last letter of मेघ
  is damaged. Both give घ, one of them because the heading just above prints धर्ममेघत्वम्. A former owner's marks and
  underlines stand beside some verses (pencil in one reader's account, pen in the other's) and are not part of the
  print.
- **Verses parted by the commentary:** in 2.42 and 2.44 the commentary and a topic heading stand between the first
  line and the second, and the number comes only after the second. The two lines are stored together. Verse 2.57 is a
  single line in both prints.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *The Samanya Vedanta Upanishads* with the commentary of Upanishad Brahmayogin, ed. A. Mahadeva Sastri, Adyar Library, Madras, 1921 (edition `adyar-samanya-vedanta-upanishads-1921`), this text on printed pp. 12 to 25, read from the page images of archive.org `wg1243` (leaves n45 to n58) | Public domain (published 1921); the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | *Ishadyashtottarashatopanishadah* (the 108 Upanishads in one volume), ed. Vasudev Laxman Shastri Panshikar, third edition, Nirnaya Sagar Press, Bombay, 1925, archive.org `Ishadi108Upanishads1925INirnaySagarPress`, this text on printed pp. 445 to 448 (leaves n457 to n460; leaf = printed page plus 12), page images read twice independently on 2026-12-23 | Public domain by the library's pre-1930 rule; compared, its readings recorded and never adopted |

No e-text was used for the text, and none was opened by the readers.

## Verification

| Status | Count |
|---|---|
| print-checked | 56 (both reads match letter for letter, and the witness does not differ in words) |
| witness-checked | 16 (the two reads match, and the witness differs in words, with the base kept; the reading is on the Check line) |
| single-source | 0 |
| doubtful | 0 |

A difference of spelling, sandhi, avagraha, word division, danda or question mark in the witness does not lower a
status; a different letter in a word does, a likely misprint in either print included (the stricter reading of the
rule, as in the Prashna), and so does a compound in one print against separate inflected words in the other. Both
readers of the witness transcribed it separately; where their two transcriptions differed, the place was looked at
again on the page image (none in this text). The page or pages named for the witness are those of its own passage that
holds the words, so two neighboring passages here can name the same page turn.

**Passages where the witness differs in words, the base kept:** 1.1, 2.6, 2.12, 2.16, 2.29, 2.33, 2.34, 2.37, 2.40,
2.43, 2.46, 2.52, 2.57, 2.64, 2.65, 2.70. Each reading is on that passage's Check line.

## Meanings

Each passage carries one line of our own plain English (`EN (ours)`), written fresh from the Sanskrit on 2026-12-23.
No translation was opened while writing, and the lines have not yet been compared with a public-domain translation;
that comparison is listed under Not yet done.

Terms fixed for this text: वृत्ति is "movement (of the mind)"; बुद्धि is "intellect"; चित्त, चेतस् is "the thinking
mind"; अहंकार is "ego"; अहंभाव is "sense of I"; अव्यक्त is "the unmanifest"; अक्षर is "the imperishable";
प्रत्यगात्मन्, प्रत्यक् is "inner self, inward"; विकल्प, निर्विकल्प is "imagining, free of imagining"; भेद, भिदा is
"difference"; निर्विशेष is "without distinction"; अखण्ड is "unbroken"; पूर्ण, परिपूर्ण is "full, wholly full"; अद्वय,
अद्वितीय; अद्वैत is "without a second; non-dual"; तत्त्व is "truth"; वस्तु is "reality; thing"; चित् is
"consciousness"; सच्चिदानन्द is "being, consciousness and bliss"; सदानन्द is "constant bliss"; बोध is "awakening;
awareness"; अज्ञान is "ignorance"; निष्ठा is "firm abiding"; श्रुति; शास्त्र is "revelation; scriptures"; वाक्य is
"sentence"; परोक्ष, अपरोक्ष is "indirect, direct"; अन्तःकरण is "inner instrument"; संसार, संसृति is "round of births";
यति is "ascetic"; स्थितप्रज्ञ is "one of steady knowing"; केवल is "alone"; कल्प is "world-age"; कल्पना is
"supposition"; धर्म is "dharma; property"; अनघ is "sinless one"; असङ्ग is "unattached"; उदासीन is "indifferent". The
library's shared choices hold for आत्मन् "self", ब्रह्म "Brahman". Words in parentheses are supplied. "The commentary"
in the notes is that of Upanishad Brahmayogin, printed below the text in the base print.

**Words shared with other stored texts.** The whole of 2.3 is also Akshi 2.41 (second half) and 2.42 (first half), and
the English is the same in both texts. The words तद्ब्रह्माहमिति ज्ञात्वा in 2.10 also stand in Amritabindu 8 and
Kaivalya 17, and all three lines have "Knowing: I am that Brahman". The words नेह नानाऽस्ति किंचन in 2.64 are also in
Katha 2.1.11, with the same English, "there is nothing here that is many"; Niralamba 9 and 39 have them too. The word
सर्वभूतान्तरात्मा in 1.1 is "the inner self of all beings", as in Mundaka 2.1.4 and Shvetashvatara 6.11; Katha 2.2.9
to 2.2.12 also has the word. The compound ब्रह्मादिस्तम्बपर्यन्तम् in 2.19 is also in Paingala 2.15, and both lines
have "from Brahma down to a tuft of grass". Paingala 3.3 to 3.5 says in prose, in many of the same words, what 2.30 to
2.40 say in verse; the English terms are fixed for each text separately. The close of 2.71 is also the close of Skanda
15, which adds इति after निर्वाणानुशासनम् and after the first वेदानुशासनम्; both have "the teaching of nirvana" and
"the teaching of the Veda".

Notes on single lines:

- **1.1:** The Sanskrit runs on relative pronouns ("whose body is the waters, who moves within the waters, whom the
  waters do not know"); the line breaks them into short sentences and says "it", since the subject is named at the end
  as the inner self (अन्तरात्मा). The first member, on the earth, has अस्य, "its", where the others have यस्य,
  "whose". नित्यम् is taken as "always". गुहा, "cave", is a hidden place; the text does not say which. मनस् is "mind"
  and चित्त "the thinking mind", so that the two stay apart; अहंकार is "ego". The print has मृन्युमन्तरे in the last
  member; the line reads it as मृत्युमन्तरे, "within death", which the words on both sides of it require.
- **2.1:** अक्ष is "sense" (an organ of sense). निष्ठा is "firm abiding" throughout.
- **2.2:** वृत्ति is "movement" (of the mind or intellect) throughout. तद्वृत्त्या is taken as the movement of thought
  whose content is सोऽहम्, "I am that".
- **2.3:** शास्त्र is "scriptures"; श्रुति, in 2.4 and 2.60, is "revelation". स्वाध्यास is taken as what is
  superimposed on oneself; it could also be "your own superimposition". For the second "having given up" two of the
  print's sources read "likewise" (तथा), with the same sense.
- **2.4:** सार्वात्म्यम् आत्मनः is "the self's being the self of all".
- **2.5:** शब्दादि is "sound and the rest", the usual short form for the objects of the senses.
- **2.6:** चण्डाल names a person whom the caste order treated as an outcast; the comparison is the text's own and is
  translated, not endorsed. मल is "impurity" here and "filth" in 2.8, where it is what a pot holds. कृती is
  "fulfilled".
- **2.7:** अखण्डभावेन is literally "with the state of the unbroken"; "oneness" gives भाव its sense here.
- **2.8:** ब्रह्माण्ड, "the egg of Brahma", is the universe, and पिण्डाण्ड, "the egg of the body", is the single body
  seen as a small universe. सदात्मना is taken as सत् + आत्मना, "as the self that is being"; सदा, "always", is also
  possible. The variant त्यजताम् does not change the sense.
- **2.9:** लिङ्ग is literally "mark"; beside the body it is taken as the subtle body, and the gloss in parentheses is
  ours. सदानन्द is "constant bliss" throughout; it could also be read as "being and bliss". केवल is "alone", as कैवल्य
  is "aloneness".
- **2.11:** ग्रह, "grip", is also the word for the seizing of the moon in an eclipse, which the comparison with the
  moon plays on. The words from "spotless" on are masculine and describe the person who is freed.
- **2.12:** चिन्ता is "thinking"; it also means worry.
- **2.13:** The Sanskrit names no person; the seeing (अवलोकनम्) is taken as the subject of "attains" (अश्नुते). सद्भाव
  is "true being" and भावना "dwelling on".
- **2.14:** विद्यायाम् is "in the matter of knowledge".
- **2.15:** The Sanskrit leaves the water unnamed: the weed closes over it again. For "so maya" two of the print's
  sources read "so ignorance" (तथाविद्या). पराङ्मुखम् is "with the face turned away"; "(from abiding in Brahman)" is
  supplied from 2.14 and the commentary, which speaks here of falling from that abiding.
- **2.16:** विकल्प is "imagining", the mind's setting up of distinctions, and निर्विकल्प is "free of imagining"
  throughout.
- **2.17:** अज्ञान is "ignorance", as अविद्या is in 2.32.
- **2.18:** अत्र, "in this", is taken as the non-dual self of 2.17. One of the print's sources reads यत्र, "in which".
- **2.20:** स्वयम् is "oneself", the self of 2.19.
- **2.21:** आरोपित is "laid upon", kept apart from अध्यस्त, "superimposed" (2.58).
- **2.22:** एकवस्तु is "the one reality". Two of the print's sources read इत्येव (एव, "only") in place of इत्येक (एक,
  "one").
- **2.23:** The verse is a string of locatives with no question of its own; the question is supplied from 2.22 and
  2.24. कल्पार्णव is the ocean that covers everything when a world-age (कल्प) ends. Two of the print's sources read
  "empty of states" (भावशून्ये) in place of "wholly full".
- **2.24:** तत्त्व is "truth" throughout, and तेजस् is "light" here, where it is set against darkness, but "fire" in
  1.1, where it stands among the elements.
- **2.25:** For "dwell" two of the print's sources read "be" (भवेत्).
- **2.27:** The Sanskrit has no finite verb; "(there is)" is supplied.
- **2.29:** The "later" and "earlier" are the steps of 2.28: dispassion, awakening, withdrawal, peace. निवृत्ति is
  "ceasing", turning back from activity.
- **2.30:** This verse and the next explain the words "That" (तत्) and "You" (त्वम्) of तत्त्वमसि, "You are that",
  which the text itself does not quote. पारोक्ष्य is "being known only indirectly", out of direct sight. सत्य,
  "truth", heads a list the text does not complete.
- **2.31:** बोध is "awareness" here, because it is the consciousness joined to the inner instrument (अन्तःकरण);
  "awakening", used elsewhere, would name an event.
- **2.32:** विलक्ष्यते is "is indicated", pointed to by the words once the adjuncts are set aside; one of the print's
  sources reads विवक्ष्यते, "is meant".
- **2.33:** The "sentences" (वाक्यैः) are statements such as "You are that", whose two words 2.30 and 2.31 explain.
  तदर्थ is taken as their meaning; it could also be "the meaning of That".
- **2.34:** चेतस् is "the thinking mind", like चित्त. एकतानत्व is "one continuous flow", steady attention to a single
  thing.
- **2.36:** तदानीम्, "at that time", is during samadhi (2.35). For "arisen" (समुत्थिताः) one of the print's sources
  reads समुज्झिताः, "abandoned".
- **2.37:** "This" (अनेन) is the samadhi of 2.35. A crore (कोटि) is ten million. संसार is "the round of births".
- **2.38:** यथा is taken as "since". अमृत, elsewhere "deathless", is "nectar" here, because it falls as rain.
- **2.39:** The sentence is completed in 2.40. "This" (अमुना) is the samadhi of 2.38.
- **2.40:** This completes 2.39. The "sentence" (वाक्यम्) is a statement such as "You are that" (2.33). An amalaka
  fruit (आमलक), also called amla, on the palm is the stock image for what is seen plainly. The variants for अवभासते
  (भासिते, भासितम्) make it "shone" as a participle and leave the sense much the same.
- **2.41:** अवधि, "limit", is the furthest point a thing reaches.
- **2.42:** यति is "ascetic", literally one who strives. स्थितप्रज्ञ is "one of steady knowing". The description runs
  on into 2.43.
- **2.43:** The first half completes 2.42; the second half is completed in 2.44, from which "(the movement)" is
  supplied. शोधित, "cleared", means freed of their limiting adjuncts, as in 2.32.
- **2.44:** The first half completes 2.43; its noun is वृत्ति, "movement", given there. प्रज्ञा is "knowing".
- **2.45:** The "sense of this" (इदंभाव) is taking a thing as an object apart from oneself.
- **2.46:** प्रत्यक्, "the inner", stands for the inner self. The print has कथाऽपि, "even talk"; one of the print's
  sources reads कदाऽपि, "ever", which gives "never perceives a difference between the inner self and Brahman, or
  between Brahman and creation".
- **2.47:** "(body)" is supplied from 2.45; the Sanskrit has only "this" (अस्मिन्).
- **2.48:** संसृति is "the round of births", like संसार.
- **2.49:** प्रारब्ध is "karma that has begun to bear fruit", and "begun karma" after this. "Happiness and the rest"
  (सुखादि) includes suffering.
- **2.50:** संचित, literally "stored", is "stored karma". कर्म is "deeds" in the comparison with a dream and "karma"
  elsewhere. प्रबोध is "waking", set against the dream. A crore is ten million.
- **2.51:** श्लिष्यते is literally "is clung to". भाविकर्म is "karma to come".
- **2.52:** "The sky" (नभस्) is the same open space that seems to be inside the pot (2.7). धर्म here is "property", a
  quality belonging to a thing.
- **2.54:** The verse explains the arrow of 2.53: the archer takes a cow for a tiger and learns the truth too late.
  बुद्धि is a passing "thought" here and "intellect" elsewhere.
- **2.55:** अमर is "undying", kept apart from अमृत.
- **2.56:** देहात्मना is "as the body", with the body taken for the self. The verse denies begun karma to one who
  knows the self, against the view of 2.53 and 2.54.
- **2.57:** A half verse in the print. एष is masculine beside the feminine भ्रान्तिः; two of the print's sources read
  एव, "is only a delusion".
- **2.58:** The print sets कुतस्त[स]त्त्वम्: the text reads तत्त्वम्, "truth", and the bracket suggests सत्त्वम्,
  "existence" ("How could what is superimposed exist?"). For "the untrue" one of the print's sources has असत्वस्य,
  "what has no existence".
- **2.59:** The sentence is completed in 2.60. "As for" stands for the accusative of जडान्, "the dull", the object of
  "to satisfy" there.
- **2.60:** This completes 2.59: "(them)" is supplied for the dull who doubt. समाधातुम् is "to satisfy", to settle
  their doubt.
- **2.61:** 2.61 to 2.64 are one sentence; its subject, Brahman, comes in 2.64. घन, "solid", means being that and
  nothing else through and through.
- **2.62:** The sentence runs from 2.61 to 2.64.
- **2.63:** The sentence runs from 2.61 to 2.64.
- **2.64:** This completes 2.61 to 2.63. अनीदृशम् is literally "not such as this".
- **2.65:** The Sanskrit has only the participle "staying" (तिष्ठन्) and no main verb; "(says)" is supplied because
  2.66 to 2.70 are spoken in the first person.
- **2.66:** किं महदद्भुतम् is taken as an exclamation; it could also be a question.
- **2.67:** पीयूष is "nectar".
- **2.68:** स्वलक्षण is "having oneself as one's mark", known by nothing else. Two of the print's sources read
  विलक्षणः, "distinct".
- **2.69:** अलिङ्ग is "without mark"; लिङ्ग is also the subtle body (2.9). Hari is a name of Vishnu.
- **2.70:** बोध is "awareness" here, as in 2.31, because it names what the self is. सदाशिव is a name of Shiva,
  literally "ever Shiva" or "ever auspicious".
- **2.71:** The Sanskrit names no first giver, and "(He)" is supplied. Two sources in the print's footnote name him,
  reading सदाशिव एतां, "Sadashiva (gave) this". निर्वाण keeps its name.

Places marked as uncertain:

- 1.1: the print has मृन्युमन्तरे, which is no word here; translated as मृत्युमन्तरे, "within death", as the words on
  both sides require.
- 2.13: अवलोकनम् has no clear place in the sentence; taken as the subject of अश्नुते. It could also be loosely
  attached, with an unnamed person as the subject.
- 2.27: no finite verb; "(there is)" supplied with आस्वादनम्.
- 2.29: यदि has no matching main clause of its own; the first half is translated as a plain condition. The second half
  could be divided otherwise ("ceasing is the highest; contentment is bliss without compare"); it is taken as one
  statement.
- 2.36: the syntax of व्युत्थितस्य and समुत्थिताः is loose; taken as the memory of one who has come out, from which
  the movements are inferred to have arisen.
- 2.40: परोक्षावभासते joins परोक्ष to a finite verb, which is irregular; taken as "shines indirectly", in the past
  because of प्राक्.
- 2.46: कथाऽपि is a nominative beside the accusative भेदम्; translated as it stands with "(has)" and "(of it)"
  supplied. The variant कदाऽपि construes easily.
- 2.57: एष does not agree with भ्रान्तिः; translated for the sense, with the variant एव in the note.
- 2.58: कुतस्त[स]त्त्वम् is translated as तत्त्वम्, the text outside the bracket.
- 2.65: no finite verb; "(says)" supplied to lead into the first-person verses.
- 2.71: the first giver is unnamed in the text; "(He)" is supplied, and the footnote variant that names Sadashiva is
  in the note only.

## How to use a line

0. **Only where the audience shares the tradition** (Rajesh Namase, 2026-11-09). The Adhyatma teaches removing
   the sense of I and mine from what is not the self, and it rests on the Upanishads' own belief about the
   self, karma and liberation; in a mixed-faith thread, use the references in `../../../sayings/` instead.
1. Pick a line from Index A for a group, or from Index B for your own decisions; open
   [`adhyatma.md`](adhyatma.md), copy the Sanskrit exactly, and give the reference and our meaning in the same
   message. Quote only the line the row gives, unless the row says otherwise.
2. Format: `Adhyatma 2.28: "वैराग्यस्य फलं बोधो बोधस्योपरतिः फलम्" (the fruit of dispassion is awakening; the
   fruit of awakening is withdrawal).`
3. Hard lines apply: a line supports the point and never labels a person. One verse compares the body to a
   Chandala (2.6): that comparison insults a community and is never quoted. Verses that say stored karma
   dissolves, or that the knower is never touched by karma to come (2.37, 2.50, 2.51), never excuse a teacher
   or anyone else who has harmed people; a person stays answerable for what they do.
4. Never hand "I am ageless, I am undying" (2.55), "I am without limbs" (2.69) or "I am not the doer" (2.70)
   to someone who is dying, bereaved, disabled or wronged as if the words were about their body or their hurt;
   they speak of the self.

## Index A: for groups (each passage witness-checked or better; meanings are ours)

| Situation in a thread | Passage | Line to quote | Our meaning |
|---|---|---|---|
| Letting go of the ego, and coming to one's own nature | **2.11** | अहंकारग्रहान्मुक्तः स्वरूपमुपपद्यते | Freed from the grip of the ego, one comes to one's own nature, spotless like the moon, full, constant bliss, shining by one's own light. Quote the first line only; the second line says spotless like the moon, full, constant bliss, shining by one's own light. |
| A talk on the one self in all beings, from the highest to the smallest | **2.19** | ब्रह्मादिस्तम्बपर्यन्तं मृषामात्रा उपाधयः | From Brahma down to a tuft of grass, the limiting adjuncts are merely false. So one should see one's own self as full, standing as the one self. Quote the first line only; the second line says to see one's own self as full, standing as the one self. Limiting adjuncts are what makes the one self seem many; Brahma here is the god, not Brahman. Never a word to someone whose body or suffering would be waved away by it. |
| What letting go leads to: dispassion, awakening, withdrawal | **2.28** | वैराग्यस्य फलं बोधो बोधस्योपरतिः फलम् | The fruit of dispassion is awakening; the fruit of awakening is withdrawal. The peace that comes from experiencing one's own bliss: this itself is the fruit of withdrawal. Quote the first line only; the second line calls the peace from experiencing one's own bliss the fruit of withdrawal. |
| In the ocean of Brahman, what is to be given up or taken up | **2.67** | किं हेयं किमुपादेयं किमन्यत् किं विलक्षणम् । अखण्डानन्दपीयूषपूर्णब्रह्ममहार्णवे | In the great ocean of Brahman, full of the nectar of unbroken bliss, what is to be given up? What is to be taken up? What is other? What is distinct? Quote the whole passage. The questions are the knower's, never a word to someone who has lost what they had. |

## Index B: personal counsel (for one's own decisions; not for quoting at a person)

| Situation | Passage | Line | Our meaning |
|---|---|---|---|
| Maya covering even a wise person who turns away, like waterweed | **2.15** | यथाऽपकृष्टं शैवालं क्षणमात्रं न तिष्ठति । आवृणोति तथा माया प्राज्ञं वाऽपि पराङ्मुखम् | As waterweed drawn aside does not stay so even for a moment, so maya covers even a wise person who has turned away (from abiding in Brahman). Quote the whole passage, for oneself: a reason to keep up the practice, never a verdict on someone else. |
| Imagining has the thinking mind as its root | **2.26** | चित्तमूलो विकल्पोऽयं चित्ताभावे न कश्चन | This imagining has the thinking mind as its root; when the thinking mind is absent there is none. So settle the thinking mind in the supreme self, whose form is inward. Quote the first line only, for oneself; the second line says to settle the thinking mind in the supreme self. Never a word about another person's thoughts. |

## Do not use in groups

These passages stay readable in the Reading Room. Each one below carries its "Do not use in groups" line in
its block, with its row in `docs/caution-labels.tsv`; the text's `reading` layer also keeps every passage out
of guidance until a passage is given a `Guide: yes` line. The whole text speaks from within one faith; rule 0
above covers that, so it is not listed as a reason here. The reasons are the caution leads that stood under
"Not yet done", each tested against its passage; no lead was dropped, and the cross review of 2026-12-29 changed some (see the Corrections log).

| Passages | Why |
|---|---|
| 1.1 | Never quote "Death is its body" to someone who is dying or newly bereaved, as if it explained their loss: it speaks of the self within all things. Never guidance |
| 2.3 | Never quote this to someone who is ill, or who is neglecting food, sleep or medical care: "having given up following the body" could be heard as advice to stop looking after it. Never quote it to someone as a reason to drop family duties or withdraw from people. Never guidance |
| 2.4 | Never quote "a yogi's mind perishes" to someone in mental distress or living with memory loss: it speaks of absorption in the self. Never guidance |
| 2.5 | Never quote this to someone who sleeps badly or is worn out, as if sleep were a fault: it gives no opening to sleep, talk of the world or forgetting the self, and the body needs its sleep. Never guidance |
| 2.6 | Never quote this to or about anyone from a community that has been called untouchable: the comparison of the body to a Chandala insults them. Never quote it to a parent, a pregnant woman, or anyone ashamed of their body or harming it: it calls the body impure from birth. Both are wrong: no person, no birth and no body is impure. Never guidance |
| 2.7 | Never quote "be silent always" to someone who has been abused or wronged and needs to speak, or to someone who is withdrawn: it speaks of a sage's absorption in the supreme self. Never guidance |
| 2.8 | Never quote this to someone who is ill, ashamed of their body, or having thoughts of ending their life: "the egg of the body be cast off" could be heard as a call to die. Never guidance |
| 2.9 | Never quote "be alone always" to someone who is lonely, isolated or grieving: it speaks of the self freed from what is not the self. Never guidance |
| 2.10 | Never quote this to someone who feels that the world is unreal: it calls the world an appearance, like a city within a mirror. Never quote it to someone in a manic or psychotic state, who could take "I am that Brahman" as a claim about their own person: it speaks of the one self. Never guidance |
| 2.14 | Never quote "carelessness is death" to someone bereaved by an accident, or to someone who blames themselves for a death: it speaks only of lapses in abiding in Brahman. Never guidance |
| 2.16 | Never quote this to someone who is lonely, bereaved or near death: "aloneness" here is the freedom of the self, and could be heard as abandonment. Never guidance |
| 2.18 | Never quote "with indifference" to someone who is neglecting themselves or numb from depression: it speaks of no longer taking the ego and the rest as the self. Never guidance |
| 2.20 | Never quote this to someone in a manic or psychotic state, who could take "oneself is Brahma, oneself is Vishnu" as a claim about their own person: it speaks of the one self. Never guidance |
| 2.21 | Never quote this to someone in a manic or psychotic state, who could take "one is oneself the supreme Brahman" as a claim about their own person: it speaks of the one self. Never guidance |
| 2.22 | Never quote this to someone who feels that the world is unreal, or whose real suffering would be waved away by it: it calls the universe an imagining, "as good as unreal". Never guidance |
| 2.37 | Never quote this to someone who is ill, disabled or suffering, as if their trouble came from a store of old karma: it speaks of karmas stored up in the beginningless round of births going to dissolution. Never guidance |
| 2.39 | Never quote this to excuse a teacher or anyone else who has harmed people, as if samadhi cancelled what they did: a person stays answerable for what they do. Never guidance |
| 2.45 | Never quote this to someone who feels cut off from their own body or from the world, as if that distress were liberation: it describes a person who knows the self. Never guidance |
| 2.47 | Never quote this to someone who is being abused, bullied or attacked: it describes a liberated person and does not ask anyone to put up with cruelty. Never guidance |
| 2.49 | Never quote this to someone who is ill, disabled, abused or bereaved: it ties everything a person goes through, suffering included, to earlier action, and to them it would sound like blame. Never guidance |
| 2.50 | Never quote this to excuse a teacher or anyone else who has harmed people, as if knowledge cancelled what they did: a person stays answerable for what they do. Never guidance |
| 2.51 | Never quote this to excuse a teacher or anyone else who harms people, as if their deeds could not touch them: a person stays answerable for what they do. Never guidance |
| 2.53 | Never quote this to someone who is ill or suffering: it says that karma once begun must give its fruit, and to them it would make their pain sound like a debt that has to be paid. Never guidance |
| 2.54 | Never quote this to someone who has caused harm by accident or mistake, or to those they harmed: an arrow released at a tiger does not stop at the thought of a cow. Never guidance |
| 2.55 | Never quote "I am ageless, I am undying" to someone who is dying or bereaved, or in reply to a fear of illness: it speaks of the self, and the body does age and die. Never guidance |
| 2.56 | Never quote this to someone who is ill or in pain, as if their body did not matter: it denies only that the body is the self. Never guidance |
| 2.57 | Never quote this to someone who is ill or in pain, as if their illness were a delusion: it calls even the supposition of begun karma for this body a delusion. Never guidance |
| 2.58 | Never quote this to someone bereaved, or to parents who have lost a child or a pregnancy: "how could the unborn have an end" would deny their loss. Never guidance |
| 2.59 | Never quote "the dull" at a person who asks an honest question or has a learning disability: it speaks of those who doubt how the body remains. Never guidance |
| 2.66 | Never quote this to someone who is frightened because the world feels unreal to them, or who is newly bereaved: the knower asks where the world has dissolved. Never guidance |
| 2.68 | Never quote this to someone losing their sight, hearing or memory: it speaks of a state in which there is no second thing to perceive. Never guidance |
| 2.69 | Never quote "I am without limbs" to or about someone who has lost a limb or lives with a disability: it speaks of the self, which has no parts. Never quote it to someone in a manic or psychotic state, who could take "I am Hari" as a claim about their own person. Never guidance |
| 2.70 | Never quote "I am not the doer" to someone who has been wronged, or let it excuse a person who has done harm: it speaks of the self, and leaves a person answerable for what they do. Never quote it to someone in a manic or psychotic state, who could take "I am Sadashiva" as a claim about their own person. Never guidance |

No caution lead was dropped: each lead under "Not yet done" was tested against its passage and held. The rest
of the text carries no caution.

**MAP candidates.** No MAP row is added at stage 4. Candidates for a later row, each from Index A above: 2.11,
freed from the grip of the ego, for coming to one's own nature; 2.19, from Brahma to a tuft of grass, for the
adjuncts being false; 2.28, dispassion, awakening, withdrawal and peace; 2.67, what is to be given up or taken
up, for the knower's questions.

**Guide lines.** None is added or proposed; choosing them is for Rajesh Namase.

## Corrections log

- **2026-12-23, ingest.** Two readers transcribed the 72 passages from the page images of the 1921 Adyar print, each
  without seeing the other's work. The script comparison found no difference in any passage.
- **2026-12-23, witness.** The 1925 Nirnaya Sagar print was read twice independently from its page images and compared
  by script: 16 passages differ in words (listed under Verification) and the rest only in spelling, sandhi, word
  division and dandas. The two transcriptions of the witness agree on every letter of this text.
- **2026-12-23, meanings and registration.** English lines written; the text registered as unreleased in the `reading`
  layer.
- **2026-12-24, fresh review.** A reviewer who had not seen the drafting read every passage and this file against the
  Sanskrit. English lines changed: 1.1, 2.8, 2.10, 2.11, 2.19, 2.30, 2.33, 2.34, 2.40, 2.44, 2.54, 2.58, 2.59, 2.60,
  2.64, 2.68, 2.71, and the introduction. Notes changed: 1.1, 2.11, 2.34, 2.40, 2.50, 2.54, 2.59, 2.60, 2.71. Caution
  leads added: 2.7, 2.18, 2.20, 2.39, 2.45, 2.50, 2.51, 2.56, 2.57. Statuses changed: none; the counts stay 56 and 16.
  Check line corrected: 2.60 (the witness page). The terms list and the sentences on words shared with other stored
  texts were brought up to date. No Sanskrit was changed.
- **2026-12-27, outside reading.** An outside reader wrote out a meaning of every passage from the Sanskrit and
  compared it with ours. A fresh reader checked each point against the Sanskrit and the commentary printed with the
  base text. English changed in 2.15 (turned away from abiding in Brahman) and 2.50 (a hundred crores). No Sanskrit
  letter and no status changed.

- **2026-12-29, stage 4.** Added: How to use a line, Index A (4 passages), Index B (3), the do-not-use list,
  MAP candidates in this README with no MAP row added, and a caution line in the block of 30 passages, with
  their rows in `docs/caution-labels.tsv`. No caution lead was dropped after testing against the passage. The
  draft introduction was reviewed sentence by sentence and rewritten; it is still a draft waiting for
  approval. In `docs/texts.json` the unit is set to `parts`, since the text is held in one file. No Sanskrit,
  English line or status was changed.
- **2026-12-29, review of stage 4.** A second reader read every passage against the introduction, the indexes and the
  caution lines; its corrections are applied. No Sanskrit, English line or status changed. The introduction is approved
  after this cross review (Rajesh Namase, 2026-12-29: introductions are reviewed by a second reader and then approved).
- **2026-12-29, cross review.** A second reader tested the introduction, the caution lines and the indexes against
  every passage. The introduction now names the comparison with a Chandala (2.6) and says that it is wrong, gives
  the direct awakening to the sentence (2.40), and names Hari and Sadashiva (2.69, 2.70). Caution lines changed:
  1.1, 2.4, 2.5, 2.6, 2.39, 2.49, 2.50, 2.53; label changed: 2.59; added: 2.10, 2.21, 2.22, so 33 passages carry
  one. Index rows changed: 2.11, 2.15, 2.19, 2.28, 2.67; dropped: 2.10. No Sanskrit, English line or status was
  changed.
- **2027-01-02, letters read again.** Two new readers, neither seeing the other's copy, the stored text or an e-text,
  copied all 72 passages from the enlarged page images of the base print. Compared by script, the two agree with each
  other and with the stored text in every letter; the only difference is the letter स that the print sets in square
  brackets in 2.58, which is named on its Check line and not stored. Nothing changed.
- **2027-01-02, base print and release.** Rajesh Namase, 2027-01-02, confirmed the base print. Released to
  the public site with three other Upanishads.

## Not yet done

- **Meanings against a public-domain translation**, as was done for the Prashna.
- **Cover**: none painted; the shelf shows the drawn cover (`cover: null`).
