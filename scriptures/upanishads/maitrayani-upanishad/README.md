# Maitrayani Upanishad: the whole text

The *Maitrayani Upanishad*: 41 passages in four prapathakas: 26 of prose, two of them ending in a verse, and 15 verses, all stored in one file, [`maitrayani.md`](maitrayani.md).

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-24, on the instruction to add every Upanishad to the
reading section (Rajesh Namase, 2026-12-22, GitHub issue #114). The base is the 1921 Adyar print; that choice is ours,
made for this text on 2026-12-24 (see Edition and conventions), and is
confirmed (Rajesh Namase, 2027-01-02). Stage 3 (meanings) done
2026-12-24: every passage has our one-line English (see Meanings below). Stage 4 (indexes and caution lines) done 2026-12-29; no MAP row is added, and MAP candidates are
listed below. Stage 5 (a fresh-context review) done 2026-12-24. The introduction below is approved after cross review (see the Corrections log). The text is registered
in `docs/texts.json` with `released: false`.

**Name.** Both prints head the text मैत्रायण्युपनिषत्, so the registry's Devanagari title is मैत्रायण्युपनिषत्. The
1925 print adds ॥ २५ ॥, its number in that book, and closes the text इति मैत्रायण्युपनिषत्समाप्ता. The Adyar print has
no closing line that names the text, only the closing line of the last prapathaka, इति चतुर्थः प्रपाठकः; the closing
line of the commentary counts it number 24 and calls it by a second form of the name, मैत्रायणीय. The
मैत्रेय्युपनिषत्, number 31 in the 1925 book, is a different text.

**Layer.** Registered in the `reading` layer, so no passage is offered as guidance until a passage is chosen for the
Guide with a `Guide: yes` line.

## Introduction (approved after cross review; Rajesh Namase, 2026-12-29)

> The Maitrayani Upanishad is a dialogue in which the sage Shakayanya teaches King Brihadratha what the self is (1.1, 2.1). King Brihadratha has his eldest son set over the kingdom, goes to the forest, and stands gazing at the sun
> with arms raised until the sage Shakayanya comes and offers a boon; the king asks to be told of the self
> (1.1). In a body foul-smelling and without substance, in a world where kings, seas and mountains pass away,
> he asks what one gains by enjoying desires, and asks to be lifted out of the round of birth and death (1.2
> to 1.7).
>
> Shakayanya tells him: this is your self, the deathless, the fearless, Brahman (2.1, 2.2), and passes on the
> knowledge of Brahman explained by Maitreya, in which the Valakhilyas ask Prajapati what being sets up the
> body, without consciousness like a cart, as if conscious (2.3). The self stands in its own greatness and
> sets up the body as if conscious (2.4); with a part of itself it wakes even one fast asleep (2.5). Prajapati
> creates creatures, finds them without breath, and enters them divided five ways as the breaths (2.6, 2.7);
> the fire Vaishvanara within cooks the food, and its sound is heard on covering the ears (2.8). The self
> drives the body like a chariot, the senses its reins and the mind its driver, yet stands as if a doer, not a
> doer, like a spectator (2.9 to 2.11).
>
> Another self, the elemental self, is overcome by the qualities and by the fruits of action, and wanders to a
> good or bad womb (3.1 to 3.5); images of waves, a prison, a snake bite and a conjurer's show follow (4.1).
> Its remedy is the gaining of knowledge, the practice of one's own dharma (duty), and going in order through one's
> own stages of life (4.2). Verses then teach the stilling of thought, as a fire without fuel comes to rest in
> its source, and call the mind alone the cause of bondage and liberation (4.3.1 to 4.3.11). Kautsayani's hymn
> praises the one who is all the gods (4.4.1 to 4.4.4), and the close tells how tamas (darkness), rajas (stir) and sattva (clarity), the three qualities arose,
> how Brahma, Rudra and Vishnu are the foremost bodies of the one part, and how the one self became many
> (4.5), with Brahma from rajas, Rudra from tamas and Vishnu from sattva; that ranks no god or worship above another. It calls the body foul and, in a quoted passage, hell itself (1.2, 3.4); the body is not hell and is not foul by being born, and that claim is not true. The king's standing and gazing at the sun (1.1) is a story, not an instruction, and gazing at the sun injures the eyes.

## Numbering

By prapathaka and passage (`Maitrayani 2.4`), and by verse inside 4.3 and 4.4 (`Maitrayani 4.3.6`). The Adyar print
divides the text into four prapathakas and starts its numbers again in each, 1 to 7, 1 to 11, 1 to 5 and 1 to 5, which
makes 28 passages. Inside passages 3 and 4 of the fourth it numbers the verses too, 1 to 11 and 1 to 4, and sets the
number of the passage after the last verse (॥ ११ ॥ ३ ॥ and ॥ ४ ॥ ४ ॥); here each of these verses is a passage of its
own. The line that opens each group, अत्रैते श्लोका भवन्ति and अथ यथेयं कौत्सायनिस्तुतिः, has no number of its own and
is stored at the head of 4.3.1 and 4.4.1. In 4.1 and 4.2 one number closes the prose and the verse after it. The 1925
Nirnaya Sagar print has five prapathakas. It numbers the first three as here, but opens the fourth with a passage that
is not in the Adyar text, so that 4.1 and 4.2 here are its 4.2 and 4.3; it counts the verses of 4.3 and 4.4 in one
run, 1 to 15, inside its 4.4; and it has a fifth prapathaka that the Adyar print lacks, so its numbers cannot be used.
The words introduced by होवाच at the end of 2.1, 2.3, 2.4, 2.5 and 3.1 are those of the next passage, and the verse
announced at the end of 1.1 begins in 1.2.

## Edition and conventions

- **Base:** the text as printed in the 1921 Adyar print (below), the Upanishad's text set in larger type above the
  commentary, printed pp. 388 to 390, 392, 393, 395 to 403, 405 to 411, 413 and 414. It is chosen as the base because
  it numbers every passage and gives the verses of 4.3 and those of 4.4 each a passage and a count of their own, while
  the 1925 Nirnaya Sagar print runs those fifteen verses together in one count and leaves its last passage unnumbered.
- **The scan.** Read from archive.org `wg1243`, leaves n419 to n421, n423, n424, n426 to n434, n436 to n442, n444 and
  n445 (leaf = printed page plus 31). Both readers opened the title page first.
- **Two reads.** Every passage was read from the page images twice, independently (2026-12-24), by two readers working
  separately, neither opening the other's transcription, the repository or an e-text. Compared by script, the two
  reads match on every letter and mark of all 41 passages but one, looked at again on the enlarged page image: in 4.1
  one reader keyed विषद्दष्टं and the other विपद्दष्टं, and विपद्दष्टं is stored, which both scans of the page show.
- **A third reading, letters only** (2027-01-02). A fresh reader copied all 41 passages again from the enlarged page
  images, told to write the misprints too, and a script compared every letter with the stored text. Every passage was
  read. The reading agrees with the stored text on every letter, but for the words the print sets in square brackets,
  which are not stored.
- **No mark is supplied and no letter corrected from the witness.** The stored text is the base print's throughout.
- **Spelling, sandhi and word division follow the print.** Differences of that kind in the witness are not listed; a
  Check line names every reading that differs in words.
- **Line breaks** follow the print. A hyphen at a line end is the print's.
- **Marks:** each passage ends ॥ N ॥ in Devanagari digits, as the library writes them; the print's dandas inside a
  passage are kept.
- **Not stored:** the peace chant, given by its first words only (आप्यायन्तु—इति शान्तिः), the headings and closing
  lines of the four prapathakas (प्रथमः प्रपाठकः, इति प्रथमः प्रपाठकः and so on), the numbers ॥ ३ ॥ and ॥ ४ ॥ that
  close passages 3 and 4 of the fourth prapathaka after their last verses, the editor's topic headings above the
  passages, the letters set in square brackets, the footnotes of variant readings, among them a longer opening of 4.1,
  and Upanishad Brahmayogin's commentary with its closing lines.
- **A shorter text than the 1925 print's:** the 1925 print has a fifth prapathaka of eight passages, beginning द्विधा
  वा एष आत्मानं, which the Adyar print does not have. It also opens the fourth prapathaka with a passage beginning ते
  ह खल्वथोर्ध्वरेतसोऽतिविस्मिता, which the Adyar editor gives only in a footnote to 4.1, as an addition found in two
  of the sources used. Before the first words of 1.1 it sets two half-lines of names of Upanishads, मैत्रायणी to
  मन्त्रिका, which are the words of Muktika 1.1.32. None of this is in the stored text.
- **Square brackets:** the print sets [वा ३]वर्ण्य in 2.1, अथोपांशुरन्तर्याम्य[मम]भिभवत्यन्तर्याममु[म
  उ]पांशुमेतयोरन्तराले in 2.8 and प्रतोदनेन[स्तेन] in 2.9. The brackets are the print's own suggestions and are not
  stored; the stored text has the words without them.
- **Readings that look odd, kept as printed:** ह्मात्मापत्त्या in 4.2, where both readers saw the ह्म of ब्रह्मा and
  the 1925 print has ह्यात्मापत्त्या; विद्याऽधिगमं in 4.2, with a clear dot, though the commentary has विद्याऽधिगमः;
  अप्राणा in 2.6 without a visarga and योयमवाञ्चं in 2.7 without an avagraha, as in the 1925 print; राजसोंशोऽसौ in
  4.5, without the avagraha that तामसोंऽशोऽसौ has in the same passage; and प्रतिपूरुषं in 2.5 beside प्रतिपुरुषं in
  4.5.
- **A footnote of note:** on चक्रमिवानेनैवेदं in 2.9 the editor says that this reading follows the commentary, that
  the manuscripts have चक्रमिव मृतेचनेदं, and that चक्रमिव मृत्पचेनेदं, the reading Ramatirtha favors, seems more
  fitting. The 1925 print has चक्रमिव मृते च नेदं.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *The Samanya Vedanta Upanishads* with the commentary of Upanishad Brahmayogin, ed. A. Mahadeva Sastri, Adyar Library, Madras, 1921 (edition `adyar-samanya-vedanta-upanishads-1921`), this text on printed pp. 388 to 390, 392, 393, 395 to 403, 405 to 411, 413 and 414, read from the page images of archive.org `wg1243` (leaves n419 to n421, n423, n424, n426 to n434, n436 to n442, n444 and n445) | Public domain (published 1921); the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | *Ishadyashtottarashatopanishadah* (the 108 Upanishads in one volume), ed. Vasudev Laxman Shastri Panshikar, third edition, Nirnaya Sagar Press, Bombay, 1925, archive.org `Ishadi108Upanishads1925INirnaySagarPress`, this text on printed pp. 159 to 163 (leaves n171 to n175; leaf = printed page plus 12), page images read twice independently on 2026-12-24 | Public domain by the library's pre-1930 rule; compared, its readings recorded and never adopted |

No e-text was used for the text, and none was opened by the readers.

## Verification

| Status | Count |
|---|---|
| print-checked | 15 (both reads match letter for letter, and the witness does not differ in words) |
| witness-checked | 26 (the two reads match, and the witness differs in words, with the base kept; the reading is on the Check line) |
| single-source | 0 |
| doubtful | 0 |

A difference of spelling, sandhi, avagraha, word division, danda or question mark in the witness does not lower a
status; a different letter in a word does, a likely misprint in either print included (the stricter reading of the
rule, as in the Prashna), and so does a compound in one print against separate inflected words in the other. Both
readers of the witness transcribed it separately; where their two transcriptions differed, the place was looked at
again on the page image (none in this text). The page or pages named for the witness are those of its own passage that
holds the words, so two neighboring passages here can name the same page turn.

**Passages where the witness differs in words, the base kept:** 1.1, 1.2, 1.3, 1.5, 1.7, 2.1, 2.2, 2.3, 2.4, 2.6, 2.7,
2.8, 2.9, 2.11, 3.1, 3.2, 3.3, 3.4, 3.5, 4.1, 4.2, 4.3.2, 4.3.8, 4.3.11, 4.4.1, 4.5. Each reading is on that passage's
Check line.

## Meanings

Each passage carries one line of our own plain English (`EN (ours)`), written fresh from the Sanskrit on 2026-12-24.
No translation was opened while writing, and the lines have not yet been compared with a public-domain translation;
that comparison is listed under Not yet done.

Terms fixed for this text: भूतात्मन् is "the elemental self"; भूत is "element; being; ghost"; भगवन्, भगवान् is
"Blessed one, the blessed"; तत्त्ववित् is "knower of the truth"; संसार is "the round of birth and death"; कामोपभोग is
"enjoying desires"; गति is "way"; चेतनवत् प्रतिष्ठापितम् is "set up as if conscious"; प्रचोदयितृ is "mover"; ईरित is
"driven"; चेतनमात्र is "consciousness alone"; क्षेत्रज्ञ is "the knower of the field"; संकल्प is "resolve"; अध्यवसाय
is "determination"; अभिमान, अभिमानित्व is "self-regard"; अभिभू is "overcome"; सितासित कर्मफल is "the white and black
fruits of action"; सदसद्योनि is "a good or a bad womb"; योनि is "womb; source"; द्वन्द्व is "the pairs of opposites";
चित्त, चेतस् is "thought"; वृत्ति is "movement"; प्रसाद, प्रसन्न is "calm"; शान्त is "at peace"; अक्षय्य, अव्यय is
"undecaying"; विषय is "object of sense; object in 4.3.11, as in Amritabindu 2"; इन्द्रियार्थ is "object of sense";
अमनीभाव is "the state of no mind"; लय, विक्षेप is "sinking, scattering"; समाधि is "samadhi"; अन्तःकरण is "the inner
instrument"; मुक्ति is "release"; परं पदम्, परमं पदम् is "the highest place"; स्वधर्म is "one's own dharma"; आश्रम is
"stage of life"; अज्ञान is "lack of knowledge"; प्रभु is "master"; रश्मि is "rein"; सिरा is "vein"; नानात्व is "being
many"; वैश्वानर is "Vaishvanara"; सत्त्व, रजस्, तमस् is "sattva, rajas, tamas". The library's shared choices hold for
आत्मन् "self", ब्रह्म "Brahman", प्राण "breath", पुरुष "person". Words in parentheses are supplied.

**Words shared with other stored texts.** The second half of 2.2, from य एष संप्रसादो to ब्रह्मेति, is word for word
the first part of Chandogya 8.3.4, and the English is the same. मनोमयः प्राणशरीरो and सत्यसंकल्प in 2.9 are also in
Chandogya 3.14.2, with the same English ("made of mind, with breath for its body", "whose resolve is true"); between
them that text has भारूपः where this one has बहुरूपः. The words पञ्चधाऽऽत्मानं प्रविभज्य in 2.6 and 2.9 are also in
Prashna 2.3, and all three lines have "five ways". The sound heard on covering the ears, which 2.8 gives to the fire
Vaishvanara within a person, is described also in Chandogya 3.13.8, there of the light within a person that Chandogya
3.13.7 names. The closing words of 4.3.5, को न मुच्येत बन्धनात्, are also those of Chanakya Niti 14.6; the English is
"who would not come free of bondage?" here and "who would not be freed from bondage?" there. 4.3.6 is the same verse
as Amritabindu 1, which has ॐ before it, and 4.3.11 is the same verse as Amritabindu 2; the English is the same. The
second half of 4.3.7 is that of Amritabindu 4 but for one word (यात्यमनीभावं here, यात्युन्मनीभावं there), and 4.3.8
says what Amritabindu 5 says, partly in the same words (तावदेव निरोद्धव्यं, एतज्ज्ञानं च). The first line of 4.3.11,
मन एव मनुष्याणां कारणं बन्धमोक्षयोः, is also the second line of Chanakya Niti 13.12, whose first line is close to the
second line here; the English differs. The word अमनीभाव in 4.3.7 ("the state of no mind") is also in Mandukya Karika
3.31 ("no-mind").

Notes on single lines:

- **1.1:** सहस्रस्य has no noun; "(years)" is supplied from the commentary. What his brilliance burns is not said; the
  commentary makes it the king's own lack of knowledge. तत्त्ववित् is "knower of the truth", beside आत्मवित् "knower
  of the self". The footnote reading मुनेः has Shakayanya come near "the sage", that is, the king. एतद्वृत्तं
  पुरस्तात् is taken with the commentary as "this matter (of the self), first", the thing not to be asked about; it
  could also be a sentence of its own, "this took place long ago". अशक्यं is taken with प्रश्नम्, "a question that
  cannot be (answered)". The speaker of the refusal is not named; "(Shakayanya said:)" is supplied. गाथा is "verse",
  though what follows (1.2 to 1.7) is set as prose.
- **1.2:** किं कामोपभोगैः is "what does one gain by enjoying desires?" here and in 1.3 and 1.7. संघात is "heap".
  श्लेष्मन् is "mucus" and कफ "phlegm", two words for nearly the same thing.
- **1.4:** नश्यतया is an unusual form, taken as "by being perishable".
- **1.5:** अथ किमेतैर्वा is "But what of these?" here and in 1.6 and 1.7; "these" are the small creatures of 1.4. The
  names stand partly in one long compound. उक्षसेनोत्थ is taken as it stands, "the one sprung from Ukshasena"; the
  footnote readings (सेनोथ, सेनादयोथ) make Ukshasena himself one of the kings. अननूक्त and स्वयाति are taken as names.
- **1.6:** निरोधन is "stopping", their being brought to an end. ग्रह is "seizing spirits", beings thought to take hold
  of a person. भूत is "ghosts" here, in a list of such beings, and "beings" or "elements" elsewhere.
- **1.7:** संसार, literally "flowing on", is "the round of birth and death". अस्थानं वा is taken with the pole star
  before it, "or its losing its place", and तरूणां with निमज्जनम्, "the sinking of trees and of the earth", as the
  commentary divides the words; "trees losing their place" is also possible. The footnote reading स्थानं would give
  trees their "standing". सोऽहम् is taken as the thought by which one names oneself, as अहं सो ममेदम् in 3.2.
  अन्धूदपान joins two words for a well; the footnote reading अन्धोदपान is "a blind well". गति is "way" here and in
  3.1.
- **2.1:** कतमो भगवान्वर्ण्यः is translated as it stands, with भगवान् as the self that is asked about. The print's
  bracket [वा ३] suggests भगवा३, a call with a drawn-out vowel: "Which one, blessed one, is to be described?" The
  Sanskrit does not mark the change of speaker; "(The king said:)" is supplied.
- **2.2:** From अथ य एष संप्रसादः the passage is word for word Chandogya 8.3.4 and carries the library's line there.
  बाह्यावष्टम्भन is taken with the commentary as "the support of what is outer", the chariot on which the sun, its
  picture of the self here, has gone up; it could also be "holding back what is outer". व्यथमानोऽव्यथमानः is "shaken
  and yet not shaken". तमस् is "darkness" here, and keeps its name tamas where it is one of the three qualities (3.5,
  4.5).
- **2.3:** The Valakhilyas are a group of seers. ऊर्ध्वरेतस्, "their seed drawn upward", means that they live in
  chastity. चेतनवत् is "as if conscious" and प्रचोदयितृ "mover", here and in 2.4, 2.5 and 2.9.
- **2.4:** वाचोपरिस्थः is divided as वाचा and उपरिस्थः, the regular sandhi, "heard of through speech as standing
  above"; "(the Upanishads)" and "(all)" are supplied from the commentary. अनीशात्मा is taken with it as a self that
  has nothing to be lord over. शून्य is "empty".
- **2.5:** बुद्धिपूर्वम् is "by intent", literally "with understanding going before". क्षेत्रज्ञ is "the knower of the
  field", the field being the body. अभिमान is "self-regard", the thought of I and mine (3.2). The description of the
  part comes again in 4.5. इहैवावर्तते is taken with the commentary (वर्तमानः) as "is present right here", in the
  body; the verb can also be "turns here". तेन चेतनेन is "by that conscious one", the self itself.
- **2.6:** स एको नाविशत् stands beside प्राविशत् just before it; it is taken as "not as one", since he enters divided
  five ways. अस्मै is "before him", literally "for him". अभिध्या is "fix one's thought on".
- **2.7:** सिरा is "veins"; the Prashna's नाडी is "channel". समं नयति, "carries evenly", explains the name समान, as in
  Prashna 3.5.
- **2.8:** Upamshu and Antaryama are the names of two Soma cups of the sacrifice, which stand here for two breaths;
  the commentary has the two overcome each other. The first sentence does not construe as it stands. Outside the
  brackets it has अन्तर्यामी and then अन्तर्यामम् and उपांशुम् as objects. The print's brackets suggest अन्तर्यामम्
  and अन्तर्याम उपांशुम्: "the Upamshu overcomes the Antaryama, the Antaryama the Upamshu". The line follows them,
  takes अन्तर्यामी as the name and not as "the inner ruler", and sets the second half in parentheses. This is a
  deliberate exception: the print's bracketed suggestions are otherwise kept out of the English, but as printed this
  sentence has one verb and two objects and does not make sense without them. "Cooked" is पच्यते, digested.
  Vaishvanara is the fire that belongs to all people.
- **2.9:** मनोमयः प्राणशरीरः and सत्यसंकल्पः stand also in Chandogya 3.14.2 and carry its words; there the text has
  भारूपः, "light for its form", as two manuscripts do here, where the print has बहुरूपः. "(of the heart)" is supplied
  from the next sentence. There अस्य, "of this", is taken as the body, and "(body)" is supplied. अर्थानसानि is
  literally "let me be", with "objects" as its object; the commentary explains it as प्राप्नुवानि, "let me reach". The
  footnote readings with अश्नामि mean "I enjoy the objects". स्वानीमानि is "these its own"; "(bodies)" is supplied
  from the commentary. रश्मि means both "rein" and "ray". प्रकृतिमयः is given to the goad, as in the commentary; it
  could also go with the mind. The print's bracket [स्तेन] suggests प्रतोदस्तेन: "its goad is made of nature; driven
  by it". The editor's footnote says that चक्रमिव follows the commentary, and prefers Ramatirtha's reading, a wheel
  turned by the potter.
- **2.10:** अदोवशं is taken as "under the power of that", and "(body)" is supplied from 2.9. White and black fruits
  are the good and bad results of deeds. इव, "as if", is said each time: the binding and the doing are only apparent.
- **2.11:** स्वस्य चरितभुक् is "experiencing its own conduct". गुण is "quality": sattva (clearness), rajas (restless
  activity) and tamas (darkness, inertia). The closing word is said twice, as the text ends its second part.
- **3.1:** सदसद्योनि is "a good or a bad womb", that is, birth. द्वन्द्व is "the pairs of opposites", such as heat and
  cold, pleasure and pain. गति is "way", as in 1.7. अन्यो वा परः is taken with the commentary as a statement, that the
  highest self is another than the one that suffers; the question starts at कोऽयम्, "who is this".
- **3.2:** अपरः is "lower", as the commentary explains it (अश्रेष्ठः), against परः in 3.1; it could also be
  "different". भूतात्मन् is "the elemental self", and the passage explains the name from भूत, "element". बिन्दु is "a
  drop of water" and पुष्कर "a lotus": the drop rests on it and does not wet it. The print has प्रयात्यसंमूढत्वात्,
  which gives असंमूढत्वात्, "from being undeluded"; it is joined to the master who stands in the self, as in the
  commentary. Read without that अ, the words would say that it does not see him because it is deluded. तृप्यमान is
  "sating itself". The qualities are sattva, rajas and tamas.
- **3.3:** करणैः, "by means of the instruments" (the senses and organs), is taken with कारयिता; it could also go with
  the one who acts. कर्तृभिः, "by those who work it", are the smiths. नानात्व is "being many", the taking of many
  forms. चतुरशीतिलक्ष is literally "eighty-four hundred thousand", that is, eighty-four times 100,000, the traditional
  number of kinds of birth. चक्रिन् is "the one who turns the wheel", the potter. "(with them)", the qualities, is
  supplied.
- **3.4:** निरय एव is taken as "hell itself", said of the body; it can also be read "in hell itself", said of the
  womb. कोश is "storehouse" here, because it is filled; as a term it is "sheath". अवसन्न is "sunk down". Ramatirtha's
  reading in the footnote, वसुना, gives "like a storehouse with wealth".
- **3.5:** तमस् is the quality of darkness and inertia, रजस् the quality of restless activity. अज्ञान is "lack of
  knowledge", since "ignorance" is kept for अविद्या. निकृतत्व is "deceitfulness", as the commentary explains it
  (शठत्वम्). वैकारिण्य is "changeableness"; the footnote reading वैकारुण्य is "pitilessness". दृष्टि, "seeing", is
  "looking about" in this list. The closing word is said twice, as the text ends its third part.
- **4.1:** The passage has no noun for what it describes; "it" is the elemental self with its body, as in the passages
  before, and "(It is)" is supplied. निवर्तकम् is "turns (it) back", as printed. विपद्दष्टं is "bitten by misfortune".
  यम is the god of death. इन्द्रजाल is "a conjurer's show". अर्था अनर्था इव is a play on words: objects (अर्थ) that
  are like what is worthless (अनर्थ). A footnote gives an added opening found in some copies, in which the seers bow
  and ask how the elemental self can be left behind for union with the self.
- **4.2:** स्वधर्म is "one's own dharma"; आश्रम is "stage of life" (student, householder, forest dweller, renouncer).
  स्तम्भशाखा is "a branch of a post"; the commentary pictures the middle branch, which bears the branches on both
  sides, and "(middle)" and "(holds up)" come from there. ऊर्ध्वभाज् is "comes to share in what is above". सत्त्व is
  the quality of clearness. निवर्तते is "turns back"; the verse does not say from what, and "(from the round of birth
  and death)" is supplied from the commentary. The print has ह्मात्मा in the last line, read as हि with आत्मा. For
  आत्मज्ञाने the footnote has आत्मध्याने, "meditation on the self".
- **4.3.1:** चित्त is "thought" in 4.3, since "mind" is kept for मनस्. योनि is "source" here, of fire and of thought;
  it is "womb" in 3.1 to 3.3. वृत्ति is "movement".
- **4.3.2:** The words divide as इन्द्रियार्थ and अविमूढस्य, "not deluded by the objects of sense". अनृताः, "untrue",
  has no noun; "the things" are the results that follow from action.
- **4.3.3:** एव is "alone", said of thought. तन्मय is "made of that".
- **4.3.4:** प्रसाद is "calm", with a sense of clearness. कर्म is "action", with its results, good and bad. अव्यय is
  "undecaying", as in Katha 1.3.15; अक्षय्य in 2.4 has the same English.
- **4.3.5:** The print has यदा, "when"; the footnote reading यथा, "as", joins the two halves more smoothly: as it is
  fixed on objects, if it were so on Brahman.
- **4.3.6:** This is Amritabindu 1 without its opening Om, and the English is the same.
- **4.3.7:** लय is "sinking", the mind's dropping off as in sleep, and विक्षेप "scattering". अमनीभाव is "the state of
  no mind". The subject of याति is the mind in the commentary; it could also be the person.
- **4.3.8:** "It" is the mind of 4.3.7. तावदेव is "only until". ग्रन्थविस्तर is "a spreading out of books".
  Amritabindu 5 is close, with the words in another order.
- **4.3.9:** चेतस् is "thought", like चित्त. अन्तःकरण is "the inner instrument", the mind and its powers taken
  together.
- **4.3.10:** The verb न लक्षयेत्, "cannot make out", is carried over to चित्तम् in the second half; "(it is with)" is
  supplied. व्योमन् is "space", like आकाश.
- **4.3.11:** This is Amritabindu 2, with the same English. मोक्ष is "liberation" and मुक्ति "release".
- **4.4.1:** निशाकर, "maker of the night", is the moon. यथेयम् is "now this is", literally "as this is". The hymn does
  not name the one it praises.
- **4.4.2:** अच्युत, "the unfallen", is a name of Vishnu. स्वार्थे and स्वाभाविकेऽर्थे are "for your own end" and "for
  the end that belongs to nature".
- **4.4.3:** विश्व is "all" in each word of the verse. विश्वमाय is "the one of all maya", to whom all maya belongs.
  प्रभु is "master", as in 3.2, since "the Lord" is kept for ईश्वर.
- **4.4.4:** चेति, "and" with the mark of quotation, closes the hymn.
- **4.5:** तमस् is the quality of darkness, रजस् of restless activity, सत्त्व of clearness. परेण is "by the highest";
  it could also be "by another". विषमत्व is "unevenness", the loss of balance among the qualities. The description of
  the part is that of 2.5. उद्भूतत्वात्, "because it has arisen", plays on भूत, "being". The closing words are said
  twice, as the text ends.

Places marked as uncertain:

- 1.1: सहस्रस्य has no noun of time (years supplied from the commentary); एतद्वृत्तं पुरस्तात् is taken with मा पृच्छ,
  as in the commentary, and could also stand alone, "this took place long ago"; अशक्यं is taken with प्रश्नम्, and
  could also stand alone, "it is impossible".
- 1.4: नश्यतया is irregular; taken as "by being perishable".
- 1.5: उक्षसेनोत्थ is translated as it stands, "the one sprung from Ukshasena"; it could instead describe Marutta, or
  hide a slip for a list of names (footnote readings). अननूक्त and स्वयाति are taken as names; अननूक्त could also mean
  "not mentioned".
- 1.7: the pairing of the genitives (the pole star with अस्थानम्, trees and earth with निमज्जनम्, as in the
  commentary; trees could also go with अस्थानम्) and सोऽहम् before इत्येतद्विधे; सोऽहम् is taken as the thought "I am
  he", on the pattern of 3.2.
- 2.1: कतमो भगवान्वर्ण्य इति does not run smoothly; translated with भगवान् as the self asked about. ध्वजशीर्षात्मज्ञः
  is divided as ध्वजशीर्ष and आत्मज्ञ.
- 2.2: बाह्यावष्टम्भनेन can be "by the support of what is outer" (chosen, with the commentary) or "by holding back
  what is outer".
- 2.4: वाचोपरिस्थः is taken as वाचा and उपरिस्थः, with the commentary; read as वाचः with irregular sandhi it would be
  "standing above speech". अनीशात्मा is "a self that is lord over nothing"; "a self with no lord over it" is also
  possible.
- 2.5: सुषुप्तस्यैव with निबोधयति: the genitive is taken as the object, "wakes even one who is fast asleep".
- 2.6: स एको नाविशत् contradicts प्राविशत् if taken alone; read as "as one he did not enter".
- 2.8: the first sentence does not construe outside the brackets; the line takes अन्तर्यामी as the name Antaryama,
  with the commentary, and supplies the second half from the print's bracket, in parentheses.
- 2.9: अर्थानसानि as printed is "let me be" with an accusative; given as "let me reach", with the commentary.
  प्रकृतिमयः is joined to the goad, with "(its goad)" supplied, as the commentary and the print's bracket have it; it
  could also describe the mind.
- 2.10: अदोवशम् is taken as one compound, "under the power of that"; "(body)" supplied.
- 3.2: प्रयात्यसंमूढत्वात् gives असंमूढत्वात्, "from being undeluded"; joined to the master who stands in the self.
  The expected sense, "because it is deluded, it did not see", needs संमूढत्वात्. जालेनेव is left as "as if with a
  net", with no bird supplied.
- 3.3: करणैः can go with either half; भूतत्रिगुणम् is taken as "the three qualities in beings".
- 3.4: निरय एव can be "hell itself" (chosen) or "in hell itself"; कोश इवावसन्नेति is taken as अवसन्नः with इति,
  irregular sandhi, "like a storehouse that has sunk down".
- 3.5: दृष्टि, व्यावृतत्व and ईर्ष्याकामम् are uncertain in this list: "looking about", "being turned away", "envious
  desire".
- 4.1: निवर्तकम् is translated as printed, "turns it back"; the neuter participles have no noun, and "it" is taken as
  the elemental self with its body.
- 4.2: स्तम्भशाखेवेतराणि is read with the commentary as the branch that holds up the others; it could also be "the
  others are like a branch of a post". निवर्तते has no stated object ("(from the round of birth and death)" supplied);
  ह्मात्मा is read as हि and आत्मा.
- 4.3.2: अनृताः has no noun; "the things" supplied by the English plural.
- 4.3.5: with यदा the first half has no main clause; left open with a colon.
- 4.3.10: अग्निः is nominative where the verb wants an object, and चित्तं has no verb of its own; न लक्षयेत् is
  carried over.
- 4.5: तमस् comes both first and third in the series, as printed; परेण can be "by the highest" (chosen) or "by
  another".

## How to use a line

0. **Only where the audience shares the tradition** (Rajesh Namase, 2026-11-09). The Maitrayani teaches the
   self that moves the body and the elemental self that wanders, and it rests on the Upanishads' own belief
   about karma, rebirth and the qualities; in a mixed-faith thread, use the references in `../../../sayings/`
   instead.
1. Pick a line from Index A for a group, or from Index B for your own decisions; open
   [`maitrayani.md`](maitrayani.md), copy the Sanskrit exactly, and give the reference and our meaning in the
   same message. Quote only the line the row gives, unless the row says otherwise.
2. Format: `Maitrayani 4.4.4: "नमः शान्तात्मने तुभ्यं नमो गुह्यतमाय च" (homage to you, whose self is at peace,
   and homage to the most secret one).`
3. Hard lines apply: a line supports the point and never labels a person. The king's question calls the body
   foul and without substance (1.2) and lists hunger, old age, disease and grief (1.3): never quote those
   passages to someone ill, old, bereaved, hungry, depressed or ashamed of their body. The elemental self
   coming to a good or bad womb by the fruits of action (3.1, 3.2) is never a word about anyone's birth,
   caste, family, disability or illness.
4. Never hand the stilling of thought (4.3.1 to 4.3.11) to someone thinking of ending their life or living
   with mental illness as if the state of no mind were the loss of the mind, and never use "one's own dharma"
   (4.2) to tell anyone to keep to the duties of a caste or stay in a harmful household.

## Index A: for groups (each passage witness-checked or better; meanings are ours)

| Situation in a thread | Passage | Line to quote | Our meaning |
|---|---|---|---|
| The body as chariot, the mind its driver | **2.9** | रथः शरीरं मनो नियन्ता | This one, having divided itself five ways, is hidden in the cave (of the heart), made of mind, with breath for its body, of many forms, whose resolve is true: the self. Standing within the heart of this (body), its purpose not attained, it thought: Let me reach the objects. So, having broken through these (bodies) of its own, it has risen, and with five reins it eats the objects of sense. These senses of knowledge are its reins, the organs of action its horses, the body its chariot, the mind its driver, (its goad) made of nature. Driven by its goad, this body turns round like a wheel. By this one alone this body is set up as if conscious, and it is the body's mover. Quote these words only; the long passage has the self hidden in the cave of the heart, the senses of knowledge as reins and the organs of action as horses, and the body turning like a wheel. |
| You are Brahma, Vishnu, Rudra, Prajapati | **4.4.1** | त्वं च ब्रह्मा त्वं च वै विष्णुस्त्वं रुद्रस्त्वं प्रजापतिः | Now this is Kautsayani's hymn of praise: You are Brahma, and you indeed are Vishnu; you are Rudra, you are Prajapati; you are Agni, Varuna, Vayu; you are Indra, you are the moon. Quote the second line only; the passage is Kautsayani's hymn of praise and goes on to Agni, Varuna, Vayu, Indra and the moon. Never to rank one god or one worship above another. |
| Homage to the self at peace, the most secret one | **4.4.4** | नमः शान्तात्मने तुभ्यं नमो गुह्यतमाय च | Homage to you, whose self is at peace, and homage to the most secret one, beyond thought, beyond measure, without beginning or end. Quote the first line only; the second line adds beyond thought, beyond measure, without beginning or end. |

## Index B: personal counsel (for one's own decisions; not for quoting at a person)

| Situation | Passage | Line | Our meaning |
|---|---|---|---|
| Happiness that cannot be described in speech | **4.3.9** | समाधिनिर्धूतमलस्य चेतसो निवेशितस्यात्मनि यत् सुखं लभेत् । न शक्यते वर्णयितुं गिरा तदा स्वयं तदन्तःकरणेन गृह्यते | The happiness that comes to thought whose stains samadhi has washed away, and which is settled in the self, cannot then be described in speech. It is grasped by oneself, by the inner instrument. Quote the whole verse, for oneself. |
| Lord of all, self of all, doer of all works | **4.4.3** | विश्वेश्वर नमस्तुभ्यं विश्वात्मा विश्वकर्मकृत् | Lord of all, homage to you. You are the self of all, the doer of all works, the enjoyer of all, the one of all maya, whose delight is in the play of all, the master. Quote the first line only, for oneself; the second line calls him the enjoyer of all, the one of all maya, whose delight is in the play of all. |

## Do not use in groups

These passages stay readable in the Reading Room. Each one below carries its "Do not use in groups" line in
its block, with its row in `docs/caution-labels.tsv`; the text's `reading` layer also keeps every passage out
of guidance until a passage is given a `Guide: yes` line. The whole text speaks from within one faith; rule 0
above covers that, so it is not listed as a reason here. The reasons are the caution leads that stood under
"Not yet done", each tested against its passage; no lead was dropped.

| Passages | Why |
|---|---|
| 1.1 | Never quote to someone tempted to walk out on family or duties, or drawn to harsh practices: standing for years and gazing at the sun injure the body and the eyes, and this is a story, never an instruction. Never guidance |
| 1.2 | Never quote to someone with an eating disorder, shame or distress about the body, an illness or disability, or depression: it calls the body foul-smelling and without substance. Never guidance |
| 1.3 | Never quote to someone who is ill, old, bereaved, hungry or depressed: it lists their suffering as a reason to take no joy in life. Never guidance |
| 1.4 | Never quote to someone bereaved or in despair: it compares all that lives to gadflies and mosquitoes that arise and perish. Never guidance |
| 1.5 | Never quote to someone dying or newly bereaved: it speaks of great kings giving up splendor and going from this world while their kin look on. Never guidance |
| 1.6 | Never quote to someone frightened of spirits or possession, or living with delusions: it speaks of gandharvas, demons, yakshas, rakshasas, ghosts and pishachas as real. Never guidance |
| 1.7 | Never quote to someone in despair or thinking of suicide, or who has lived through a flood, an earthquake or another disaster: it asks what is gained by any enjoyment and pictures oceans drying and mountains falling. Never guidance |
| 2.2 | Never quote to someone who is dying, bereaved or thinking of suicide: rising up from the body to the highest light is never a promise about a death or a reason to seek one. Never guidance |
| 2.3 | Never quote to someone paralyzed, or to the family of a person in a coma or with dementia: it likens the body to a cart without consciousness. Never guidance |
| 2.4 | Never quote to someone who feels empty or numb, or who is dying or newly bereaved: "empty, at peace, without breath" is said of the self and is never a picture of death or of their own state. Never guidance |
| 2.5 | Never quote to the family of someone in a coma or who died in sleep: the waking of one fast asleep is never a promise that a person will wake. Never guidance |
| 2.6 | Never quote to someone who has lost a baby or is grieving a stillbirth: it speaks of creatures standing lifeless and without breath until they are entered. Never guidance |
| 2.7 | Never quote as an explanation of anyone's breathing trouble, vomiting or digestion, and never to someone with an eating disorder: it is an old picture of the body and no medical advice. Never guidance |
| 2.8 | Never quote to someone who is dying, deaf, losing their hearing or troubled by ringing in the ears, or to their family: the sound heard or not heard is never a sign of how near death is. A fire within cooking the food is an old picture of the body, not how the body works; that picture is not true. Never guidance |
| 2.10 | Never quote to someone ill, disabled, bereaved or poor as a reason for their state: the fruits of action are never an explanation of a person's suffering. Never quote it to excuse a wrong with the words not a doer. Never guidance |
| 2.11 | Never quote to someone who feels cut off from their own life or body, or who should act to stop a harm: standing like a spectator is said of the self and is never advice to do nothing. Never guidance |
| 3.1 | Never quote about anyone's birth, caste, family or disability, and never to someone who is pregnant or has lost a child: no person's birth is to be called a bad womb or the fruit of their deeds. Never guidance |
| 3.2 | Never quote about anyone's birth, caste, family, disability or illness: no person's birth or suffering is to be called the fruit of their deeds. Never guidance |
| 3.3 | Never quote to someone who has been beaten or abused: being struck is an image for the qualities at work, never a good or a lesson, and never a reason to say that the person within was not hurt. Never guidance |
| 3.4 | Never quote to someone with an eating disorder, shame about the body or about sex, an illness, or a history of sexual abuse, and never to someone pregnant, giving birth or newly a parent: it calls the body, sex and birth foul. The body is not hell and is not foul by being born; that claim is not true. Never guidance |
| 3.5 | Never quote to someone who is grieving, depressed, ill, old, hungry or unable to sleep or wake: it lists these states beside faults such as anger and arrogance, and none of them is a fault. Never guidance |
| 4.1 | Never quote to someone dying or bereaved, in prison, struggling with drink or drugs, bitten or poisoned, or in despair: it says that death cannot be held off and calls life a false show. Never guidance |
| 4.2 | Never quote to tell anyone to keep to the duties of a caste, a birth or a role, or to stay in a harmful marriage or household, and never to say that someone who left a way of life will fall: one's own dharma is spoken of here in the terms of its time. Never guidance |
| 4.3.1 | Never quote to someone thinking of suicide: the fire going out is the quieting of thought and never the ending of a life. Never guidance |
| 4.3.2 | Never quote to excuse a wrong, or to tell someone that what happened to them was not real: it calls the things that follow in the power of action untrue for a mind at rest. Never guidance |
| 4.3.3 | Never quote to someone with intrusive thoughts, obsessive fears or mental illness: a thought does not make the person. Never guidance |
| 4.3.4 | Never quote to excuse a wrong, or to tell someone that guilt for a harm done needs no amends: it says calm of thought destroys action, good and bad. Never guidance |
| 4.3.5 | Never quote to someone struggling with an addiction or a compulsion, as if they had only to turn their thought elsewhere. Never guidance |
| 4.3.6 | Never quote to someone ashamed of their desires, their sexuality or their thoughts: impure here means moved by desire and is never a verdict on a person. Never guidance |
| 4.3.7 | Never quote to someone thinking of suicide, or living with dementia, brain injury or mental illness, or to their family: the state of no mind is a stillness reached in meditation and never the loss of the mind. Never guidance |
| 4.3.8 | Never quote to someone in mental distress as a way to suppress it, and never to a student as a reason to give up study: it holds thought back in the heart until it has come to its end. Never guidance |
| 4.3.10 | Never quote to someone thinking of suicide or bereaved: the merging is of thought in meditation and never a picture of death. Never guidance |
| 4.3.11 | Never quote to someone with a mental illness, in prison, or held or abused by another: it is never to say that their own mind is the cause of what binds them. Never guidance |
| 4.5 | Never quote to rank one god or one tradition of worship above another, and never to a devotee of Shiva as a slight: tamas is named here as a power at work in the world. Never guidance |

No caution lead was dropped: each lead under "Not yet done" was tested against its passage and held. The rest
of the text carries no caution.

**MAP candidates.** No MAP row is added at stage 4. Candidates for a later row, each from Index A above: 2.9,
the body as chariot and the mind its driver; 4.4.1, you are Brahma, Vishnu, Rudra and Prajapati, for the one
praised as all the gods; 4.4.4, homage to the self at peace.

**Guide lines.** None is added or proposed; choosing them is for Rajesh Namase.

## Corrections log

- **2027-01-02, letters read a third time.** All 41 passages were copied again from the page images by a fresh reader
  and compared by script (see Edition and conventions). No letter, English line or status changed.
- **2026-12-24, ingest.** Two readers transcribed the 41 passages from the page images of the 1921 Adyar print, each
  without seeing the other's work. The script comparison found one difference, a single letter in 4.1, which was
  looked at again on the enlarged page image (see Edition and conventions).
- **2026-12-24, witness.** The 1925 Nirnaya Sagar print was read twice independently from its page images and compared
  by script: 26 passages differ in words (listed under Verification) and the rest only in spelling, sandhi, word
  division and dandas. The two transcriptions of the witness agree on every letter of this text.
- **2026-12-24, meanings and registration.** English lines written; the text registered as unreleased in the `reading`
  layer.
- **2026-12-24, fresh review.** A reviewer who had not seen the drafting read every passage and this file against the
  Sanskrit. English lines changed: 1.6, 1.7, 2.5, 2.6, 2.8, 2.9, 3.3, 4.3.4. Notes changed: 1.7, 2.8, 2.9, 3.3, 4.3.4.
  Caution leads added: 2.4, 4.3.5. Statuses changed: none; the counts stay 15 and 26. Check lines corrected: 3.3 (the
  witness adds one word there) and 4.5 (which of two places differs). The terms list and the sentences on words shared
  with other stored texts were brought up to date. No Sanskrit was changed.
- **2026-12-27, outside reading.** An outside reader wrote out a meaning of every passage from the Sanskrit and
  compared it with ours. A fresh reader checked each point against the Sanskrit and the commentary printed with the
  base text. The commentary had not been read for the meanings before, and it settles many hard words. The sense
  changed in 1.1, 1.7, 2.2, 2.4, 2.5, 2.8, 2.9, 3.1, 3.2 and 4.2, and one word in 3.5. No Sanskrit letter and no
  status changed.

- **2026-12-29, stage 4.** Added: How to use a line, Index A (3 passages), Index B (2), the do-not-use list,
  MAP candidates in this README with no MAP row added, and a caution line in the block of 34 passages, with
  their rows in `docs/caution-labels.tsv`. No caution lead was dropped after testing against the passage. The
  draft introduction was reviewed sentence by sentence and rewritten; it is still a draft waiting for
  approval. In `docs/texts.json` the unit is set to `parts`, since the text is held in one file. No Sanskrit,
  English line or status was changed.
- **2026-12-31, later review of stage 4.** Index B 4.3.9 now quotes the whole verse, since the word for
  happiness stands in its first line. 34 passages carry a caution line, as before. No Sanskrit, English line or
  status was changed.
- **2027-01-02, introduction approved.** Readers who did not write it checked the introduction against the passages
  (2026-12-30 and 2026-12-31) and their corrections are in, so it stands approved (Rajesh Namase, 2026-12-29: an
  introduction is reviewed by a second reader and then approved). No text changed.
- **2027-01-02, base print.** Rajesh Namase, 2027-01-02, confirmed the base print.

## Not yet done

- **Meanings against a public-domain translation**, as was done for the Prashna.
- **Release and cover:** `released` stays false in `docs/texts.json`; no cover painted (`cover: null`).
