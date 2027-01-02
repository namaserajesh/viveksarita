# Shukarahasya Upanishad: the whole text

The *Shukarahasya Upanishad*: 53 passages: 44 of verse and nine of prose, all stored in one file, [`shukarahasya.md`](shukarahasya.md).

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-23, on the instruction to add every Upanishad to the
reading section (Rajesh Namase, 2026-12-22, GitHub issue #114). The base is the 1921 Adyar print; that choice is ours,
made for this text on 2026-12-23 (see Edition and conventions), and is
confirmed (Rajesh Namase, 2027-01-02). Stage 3 (meanings) done
2026-12-23: every passage has our one-line English (see Meanings below). Stage 4 (indexes and caution lines) done 2026-12-29; no MAP row is added, and MAP candidates are
listed below. Stage 5 (a fresh-context review) done 2026-12-24. The introduction below is approved after cross review (see the Corrections log). The text is registered
in `docs/texts.json` with `released: false`.

**Name.** Both prints head the text शुकरहस्योपनिषत्, so the registry's Devanagari title is शुकरहस्योपनिषत्. The 1925
print adds ॥ ३७ ॥, its number in that book, and closes the text इति याजुषी शुकरहस्योपनिषत्समाप्ता. The text calls
itself रहस्योपनिषत् (in 1, 15 and 17, for example), and so do the Adyar editor's topic headings, so Rahasya Upanishad
is registered as another name. The Adyar print has no closing line that names the text, which ends with इत्युपनिषत्
inside 53; the closing line of the commentary counts it number 35.

**Layer.** Registered in the `reading` layer, so no passage is offered as guidance until a passage is chosen for the
Guide with a `Guide: yes` line.

## Introduction (approved after cross review; Rajesh Namase, 2026-12-29)

> The Shukarahasya Upanishad is a secret teaching in which Shiva teaches Shuka the four great sayings and the rite for repeating them (14, 20 to 22). The secret Upanishad is a teaching the divine seers ask Brahma for, and Brahma begins by telling of Vyasa (1
> to 3). Vyasa asks Shiva to teach Brahman to his son Shuka at the boy's initiation (the rite that begins a boy's study); Shiva warns that the son
> will then leave everything and go of himself to the light, and Vyasa accepts it (4 to 8). Shiva takes his
> seat to teach (9), Shuka receives the syllable Om (the sacred sound) and asks for the great sayings with their six limbs (the parts of the rite that go with a saying) (10 to
> 13), and Shiva praises the teaching as the head of the Upanishads, by merely understanding which liberation
> comes (14 to 19).
>
> Shiva gives the rite for repeating the sayings, with a seer, meter, deity, seed, power, pin, placings on the
> fingers and body, and meditation verses (20, 21), and names the four great sayings: Knowing is Brahman, I am
> Brahman, You are that, This self is Brahman (22). The rite is then given word by word, for That, for You and
> for Are (23 to 28), and the six limbs are complete (29). Verses then explain each saying (30 to 38).
>
> Then one who has been taught says that the great sayings have awakened him from the sleep of not discerning
> and the dream of I and mine (39). The next verses separate what the words state from what they indicate, and
> find the living being and the Lord one when their limiting adjuncts are set aside (40 to 42). Hearing,
> reflection and deep meditation are the cause of full awareness (43); mastery of other knowledge perishes
> (44), and the teacher should teach the sayings with their six limbs, not alone (45). At the end Shiva closes
> the teaching (46 to 48), Shuka gives up every possession and goes, Vyasa follows calling and the whole world
> answers, and father and son reach the highest bliss (49 to 52). Its close promises that whoever studies it is freed from all evil (53); study does not free a person from all evil, and that promise is not true. It also says that one repetition gives what a hundred autumns of inquiry give (19); we do not promise that.

## Numbering

By passage number (`Shukarahasya 22`): the 53 numbers of the base print (Adyar, 1921). The print sets no number after
24, only a double danda; the verse stands between ॥ २३ ॥ and ॥ २५ ॥ and is numbered by its place. The 1925 Nirnaya
Sagar print counts 1 to 17 (1 to 19 here), leaves the part with the mantras and placings (20 to 30 here) almost
without numbers, and starts again at 1 to 22 (31 to 52 here), with the last passage unnumbered, so its numbers cannot
be used. Some sentences run across two passages: 4 into 5, 7 into 8, 12 into 13, 46 into 47, 49 into 50 and 50 into
51.

## Edition and conventions

- **Base:** the text as printed in the 1921 Adyar print (below), the Upanishad's text set in larger type above the
  commentary, printed pp. 429 to 437 and 439 to 443. It is chosen as the base because it numbers every passage but one
  (24), while the 1925 Nirnaya Sagar print leaves the part with the mantras and placings almost without numbers and
  starts its count again after it.
- **The scan.** Read from archive.org `wg1243`, leaves n460 to n468 and n470 to n474 (leaf = printed page plus 31).
  Both readers opened the title page first.
- **Two reads.** Every passage was read from the page images twice, independently (2026-12-23), by two readers working
  separately, neither opening the other's transcription, the repository or an e-text. Compared by script, the two
  reads match on every letter and mark of all 53 passages.
- **A third reading, letters only** (2027-01-02). A fresh reader copied all 53 passages again from the enlarged page
  images, told to write the misprints too, and a script compared every letter with the stored text. Every passage was
  read. Where the reading differed from the stored text, another fresh reader looked at the page again without being
  told which reading is stored. No letter changed. The dark spot over महामन्त्रस्य in 20 is a stain, and the small
  mark over मया in 46 a speck.
- **Two forms of द्व्य:** in 27 the द्व्य of द्व्यणुकाय is set in two pieces after अब् and in the last word, and with
  a single sign that looks like द्द्य after पृथ्वी, तेजो, वायु and आकाश. That is this type's own form: it stands for
  द्व्य in other Upanishads of the Adyar prints too, and a real द्द्य, as in Savitri 6, is set in two pieces.
- **No mark is supplied and no letter corrected from the witness.** The stored text is the base print's throughout.
- **Spelling, sandhi and word division follow the print.** Differences of that kind in the witness are not listed; a
  Check line names every reading that differs in words.
- **Line breaks** follow the print. A hyphen at a line end is the print's.
- **Marks:** each passage ends ॥ N ॥ in Devanagari digits, as the library writes them; the print's dandas inside a
  passage are kept.
- **Not stored:** the peace chant, given by its first words only (सह नाववतु—इति शान्तिः), the editor's topic headings
  above the passages, his footnotes of variant readings, and Upanishad Brahmayogin's commentary with its closing
  lines.
- **Square brackets:** in 40 the print sets वाच्य[क्य]स्य. The bracket is the print's own suggestion (वाक्यस्य) and is
  not stored; the stored text has वाच्यस्य.
- **Worn type in the scan:** the vowel sign े often shows only its slanting head, without the thin stem; both readers
  told it from the round anusvara dot by its shape and place. The places include महातेजाः and सर्ववेद in 3, शाश्वते in
  6, तत्त्वेन and षडङ्गेन in 13 and उच्यते in 15.
- **Spacing and dandas kept as printed:** in 23 a danda stands after तत्पदमहामन्त्रस्य and भूर्भुवःसुवरोमिति has no
  space, unlike 20, 25 and 27; उपनिषदःशिरः in 17 has no space after the visarga. The speaker lines (such as श्रीशुक
  उवाच) and the word ध्यानम् are stored with the passage they open.
- **Footnote variants of note:** the editor records that verse 8 is missing in one of his sources (the 1925 print has
  it), and in 28 he gives ऐक्यं तत्त्वं लये from another source for ऐक्यत्वं तल्लये, which is the reading of the 1925
  print.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *The Samanya Vedanta Upanishads* with the commentary of Upanishad Brahmayogin, ed. A. Mahadeva Sastri, Adyar Library, Madras, 1921 (edition `adyar-samanya-vedanta-upanishads-1921`), this text on printed pp. 429 to 437 and 439 to 443, read from the page images of archive.org `wg1243` (leaves n460 to n468 and n470 to n474) | Public domain (published 1921); the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | *Ishadyashtottarashatopanishadah* (the 108 Upanishads in one volume), ed. Vasudev Laxman Shastri Panshikar, third edition, Nirnaya Sagar Press, Bombay, 1925, archive.org `Ishadi108Upanishads1925INirnaySagarPress`, this text on printed pp. 219 to 222 (leaves n231 to n234; leaf = printed page plus 12), page images read twice independently on 2026-12-23 | Public domain by the library's pre-1930 rule; compared, its readings recorded and never adopted |

No e-text was used for the text, and none was opened by the readers.

## Verification

| Status | Count |
|---|---|
| print-checked | 37 (both reads match letter for letter, and the witness does not differ in words) |
| witness-checked | 16 (the two reads match, and the witness differs in words, with the base kept; the reading is on the Check line) |
| single-source | 0 |
| doubtful | 0 |

A difference of spelling, sandhi, avagraha, word division, danda or question mark in the witness does not lower a
status; a different letter in a word does, a likely misprint in either print included (the stricter reading of the
rule, as in the Prashna), and so does a compound in one print against separate inflected words in the other. Both
readers of the witness transcribed it separately; where their two transcriptions differed, the place was looked at
again on the page image (one place in this text; see the Corrections log). The page or pages named for the witness are
those of its own passage that holds the words, so two neighboring passages here can name the same page turn.

**Passages where the witness differs in words, the base kept:** 10, 12, 13, 18, 19, 21, 22, 23, 27, 28, 34, 37, 39,
40, 45, 51. Each reading is on that passage's Check line.

## Meanings

Each passage carries one line of our own plain English (`EN (ours)`), written fresh from the Sanskrit on 2026-12-23.
No translation was opened while writing, and the lines have not yet been compared with a public-domain translation;
that comparison is listed under Not yet done.

Terms fixed for this text: रहस्योपनिषद् is "the secret Upanishad"; महावाक्य is "great saying"; प्रणव is "the pranava";
षडङ्ग is "six limbs"; सच्चिदानन्द is "being, consciousness and bliss"; साक्षात् is "directly"; महाप्राज्ञ is "great in
knowing"; निधि is "treasury"; विज्ञान is "understanding"; प्रज्ञान is "Knowing", as the word of the saying; बुद्धि, धी
is "intellect"; चित्त is "thought"; बोध is "awareness"; अहंकार is "the sense of I"; वाच्य, लक्ष्य is "the stated, the
indicated"; तत्पद, त्वंपद, असिपद is "the word That, the word You, the word Are"; सायुज्य is "union"; ऐक्य, एकता is
"oneness, being one"; भूमन् is "the vast"; सत्यं ज्ञानमनन्तं ब्रह्म is "Brahman is truth, knowledge, without end"; पर,
परम is "highest, but supreme with self and swan"; हंस, परमहंस is "the swan (Hamsa), the supreme swan (Paramahamsa)";
नमः is "homage"; दिग्बन्ध is "the binding of the directions"; प्रकृति is "nature"; पाप is "evil"; स्थावरजङ्गम is "the
unmoving and the moving"; देवर्षि is "divine seer"; तत्त्व is "truth". The library's shared choices hold for आत्मन्
"self", पुरुष "person". Words in parentheses are supplied, or give the Sanskrit name beside its English (as in "the
swan (Hamsa)"). "The commentary" in the notes is that of Upanishad Brahmayogin, printed below the text in the base
print.

**Words shared with other stored texts.** The four sayings in 22 are stored elsewhere in the library, with the same
English: प्रज्ञानं ब्रह्म in Aitareya 3.1.3, तत्त्वमसि in Chandogya 6.8.7 and after, अयमात्मा ब्रह्म in Mandukya 2,
and अहं ब्रह्मास्मि, as a quoted saying, in Paingala 3.2 and 3.4. सत्यं ज्ञानमनन्तं ब्रह्म in 20 is from Taittiriya
2.1, with the same English. यो वै भूमा in 20 opens Chandogya 7.23.1, and भूमन् is "the vast" in both. एकमेवाद्वितीयम्
in 20 and 35 is from Chandogya 6.2.1, "one only, without a second" in both.

Notes on single lines:

- **1:** रहस्योपनिषद् is "the secret Upanishad", the name this text uses for itself; the title शुकरहस्य adds the name
  of Shuka, to whom it is taught.
- **2:** ब्रह्माणम् is masculine, the god Brahma.
- **3:** साम्बम् is "with Amba" (the Mother), Shiva's consort, called Uma in 11. From here to the end Brahma is
  telling the divine seers what happened.
- **4:** The sentence runs on into 5. पाश, "bonds", is what ties a being to the world; वेदसंस्कार is the sacrament
  that opens the study of the Veda, called उपनायन in 7.
- **5:** The sentence begins in 4.
- **6:** विहाय, "having left", has no object in the Sanskrit; "(everything)" is supplied. निर्वेद is weariness with
  the world. स्वयम् is taken with the going ("of himself"); it could also be joined to प्रकाशम्, "the light that is
  his own". साक्षात् is "itself" here, because it goes with the noun Brahman; elsewhere it is "directly". The
  commentary takes the light as Brahman alone, and what is left as the delusion that anything else exists.
- **7:** The sentence runs on into 8. उपनायन is the rite in which a boy is brought to the teacher. "Be that as it may"
  (यथा तथा वा भवतु) is said of Shuka in the commentary: let him go on in the world or go forth.
- **8:** One manuscript (उ) leaves this verse out. The text does not say what the four kinds of liberation are.
- **9:** Shambhu is Shiva. देवर्षि is taken as "divine seers", as in 2; it could also mean "gods and seers".
- **10:** प्रणव is the syllable Om. "Him" is Shiva. कृतकृत्यः is said of Shuka before he is taught: the commentary
  explains that he already knew what is to be known, and came to the teacher for the sake of the rule.
- **11:** सच्चिदानन्द is "being, consciousness and bliss" throughout.
- **12:** The sentence runs on into 13. परम् stands twice in the first line and is kept twice. प्रज्ञा here points to
  the saying प्रज्ञानं ब्रह्म (22).
- **13:** षडङ्ग, "six limbs", are the six parts that go with a mantra; the placings on the hand and on the body in 20
  each have six.
- **14:** वेदगर्भितम् is literally "having the Veda as what it carries in the womb"; it could also be taken as "held
  within the Veda".
- **15:** साक्षात् is "directly".
- **16:** महावाक्य is "great saying", one of the four sentences listed in 22.
- **18:** रहस्योपनिषद्ब्रह्म is taken as "the Brahman of the secret Upanishad"; it could also be "the Brahman that is
  the secret Upanishad".
- **19:** शरद्, "autumn", stands for a year. न्यास, "placing", is the setting of the parts of a mantra on the body, as
  in 20.
- **20:** हंस is also the sound of हं and सः, the seed and the power; सोऽहम् means "I am that". नमः is given as
  "homage"; svaha, vashat, hum, vaushat and phat are ritual calls and are left as sounds, as are bhuh, bhuvah and
  suvah, the names of the three worlds. भूमन् is "the vast". The first six placings are on the hands, the second six
  on the body, where "the armor" and "the weapon" are gestures of protection.
- **21:** धी is "intellect", as बुद्धि is in 33. The three qualities (गुण) are sattva (clearness), rajas (drive) and
  tamas (dullness). भावातीतम् is "beyond conceiving", as the commentary explains it: out of reach of anything the mind
  can bring before itself. It can also be "beyond states" or "beyond being".
- **22:** अभेदवाचकम्, "which states non-difference", describes तत्त्वमसि. सायुज्य is "union".
- **23:** तत्पद is the word तत्, "that", of तत्त्वमसि. The five names are the five faces of Shiva. The ritual calls
  are as in 20.
- **24:** The print gives this verse no number. ध्यायेदेवम् is read as ध्यायेत् एवम्, "should meditate in this way".
  महस् is "splendor".
- **25:** त्वंपद is the word त्वम्, "you", of तत्त्वमसि. The four names are the four forms of Vishnu; as only four
  fill five places, Vasudeva comes twice. The seed syllables are left as sounds.
- **26:** जीवत्वम् is "the state of being a living being", set beside the word You. चित्त is "thought" and अहंकार "the
  sense of I".
- **27:** असिपद is the word असि, "are", of तत्त्वमसि. Ardhanarishvara is the Lord who is half woman; Nrisimha is the
  man-lion. द्व्यणुक, "double atom", is the smallest joining of two atoms. अव्यक्तादिः has no noun: "that which begins
  with the unmanifest".
- **28:** तल्लये, "in its dissolving", is taken of the mind. Other copies read ऐक्यं तत्त्वं लये ("oneness, the truth,
  in the dissolving") and ऐक्यं तावत्तयोः ("the oneness of the two, that long").
- **30:** विभागशः is "by divisions": the verses take the four sayings one after another (31 to 38).
- **31:** 31 and 32 explain प्रज्ञानं ब्रह्म, "Knowing is Brahman". व्याकरोति is "speaks", bringing out words.
- **32:** The four-faced one is Brahma.
- **33:** 33 and 34 explain अहं ब्रह्मास्मि, "I am Brahman". विद्याऽधिकारिणि is "fit for (entitled to) knowledge" and
  describes the body.
- **34:** स्वतः पूर्णः is "full by itself", with nothing added. परामर्श is "touching on", a pointing back; its
  ablative gives the reason, "because".
- **35:** 35 and 36 explain तत्त्वमसि, "You are that".
- **36:** वस्तु is "reality", the thing itself.
- **37:** 37 and 38 explain अयमात्मा ब्रह्म, "This self is Brahman". अपरोक्ष is "immediate", known without anything
  between. The verse explains the word "self". प्रत्यगात्मा is read with the commentary as one compound, "the inward
  self", and the ablative देहान्तात् goes with its first part, प्रत्यक्: turned inward, away from the sense of I and
  the rest. "(everything)" is supplied.
- **38:** तत्त्व is "truth", what the world really is.
- **39:** The Sanskrit does not name the speaker here; the print's topic title and the commentary give the verse to
  Shuka. अनात्मदृष्टेः is read with the commentary as a genitive, "of me, whose sight was on what is not the self".
- **40:** वाच्य is what a word states outright, लक्ष्य what it indicates beyond that. वाच्यस्य, "of what is stated",
  is joined to "in the word You", as in the commentary; the print suggests in brackets वाक्यस्य, "of the saying".
  ईशताकृतमतिः is "the notion shaped by lordship": the commentary explains it as being all-knowing, being the Lord of
  all, and the rest.
- **41:** The example is a man seen before in one place and now in another: "that" and "this" differ by place and
  time, the man is one. The effect is the adjunct of You, the cause that of That, as 42 says.
- **43:** The three are श्रवण, मनन and निदिध्यासन.
- **44:** परिज्ञान, "complete knowing", is given as "mastery" to keep it apart from विद्या, "knowledge".
- **45:** ब्रह्मणः can be "of Brahma" or "of Brahman" (the Veda); it is taken as the god Brahma, as in the commentary,
  where these are his words to the divine seers.
- **46:** The sentence runs on into 47. The Sanskrit has उक्त्वा, "having told", with no main verb of its own.
- **47:** The sentence begins in 46. विहरिष्यसि is "you will go about, roam at ease".
- **48:** The sound (स्वर) is Om. वेदान्त, "the end of the Veda", is also the name for the Upanishads. प्रकृति is
  "nature". The commentary takes "the one who is beyond" as the student so taught, who becomes the highest self.
- **49:** The sentence runs on into 50. "He" is Shuka. जगत्तन्मयता is literally "the state of being made of that, the
  world". The commentary explains: by the power of Shiva's teaching he became the self of all.
- **50:** The sentence begins in 49 and the next runs on into 51. Krishna Dvaipayana is Vyasa. प्रव्रजन्तम् is the
  word for going forth as a renouncer.
- **51:** The sentence begins in 50. प्रतिनेदुः is plural though जगत् is singular; other copies read सर्वे, "all", in
  the plural.
- **52:** सकलाकारम्, "having the form of all", is taken with the answer of the whole world in 51; "(answer)" is
  supplied.
- **53:** कैवल्य, "aloneness", is final liberation, being Brahman alone (6). The last words are repeated to mark the
  end.

Places marked as uncertain:

- 6: विहाय has no object and स्वयम् can go with the light or with the going; chose "leave (everything)" and "go of
  himself".
- 12: the genitives of the second line hang on 13; translated as a topic ("as to the sayings"), and परम् is kept
  twice.
- 14: वेदगर्भितम् can be "holding the Veda within" or "held within the Veda"; chose the first, the plain sense of the
  compound.
- 27: अव्यक्तादिः has no noun; chose "that which begins with the unmanifest".
- 28: the accusative वाक्यार्थम् is read in apposition to असिपदम्, and तल्लये as the dissolving of the mind; the
  syntax is loose and the variants differ.
- 37: the ablative अहंकारादिदेहान्तात् is read with the प्रत्यक् of प्रत्यगात्मा ("inward of"), as in the commentary.
- 39: अनात्मदृष्टेः is read with the commentary as a genitive, said of the speaker; it could be an ablative of cause,
  "from seeing the self in what is not the self".
- 40: वाच्यस्य stands as printed (bracket: वाक्यस्य) and is read with त्वंपदे; ईशताकृतमतिः is read with the commentary
  as "the notion shaped by lordship", though it could also be "the one whose notion is shaped by lordship".
- 41: the last quarter is compressed; the example of Devadatta is spelled out with supplied words.
- 45: ब्रह्मणः may be Brahma or Brahman (the Veda); chose Brahma.
- 46: उक्त्वा has no main verb and रहस्योपनिषत् is nominative; joined to 47 as "having been told".
- 49: जगत्तन्मयताम् may also be split as जगत् तन्मयतां गतः, "the world became one with him"; chose one compound
  describing Shuka.
- 51: plural प्रतिनेदुः with singular जगत्; translated by the sense.
- 52: सकलाकारम् may describe the answer or the son; chose the answer.

## How to use a line

0. **Only where the audience shares the tradition** (Rajesh Namase, 2026-11-09). The Shukarahasya is Shiva's
   teaching of the four great sayings to Shuka, with the rite for repeating them, and it rests on the
   Upanishads' own belief about Brahman and liberation; in a mixed-faith thread, use the references in
   `../../../sayings/` instead.
1. Pick a line from Index A for a group, or from Index B for your own decisions; open
   [`shukarahasya.md`](shukarahasya.md), copy the Sanskrit exactly, and give the reference and our meaning in
   the same message. Quote only the line the row gives, unless the row says otherwise.
2. Format: `Shukarahasya 35: "एकमेवाद्वितीयं सन्नामरूपविवर्जितम् । सृष्टेः पुराऽधुनाऽप्यस्य तादृक्त्वं तदितीर्यते" (before creation there was being, one only,
   without a second, free of name and form; that it is such even now is called That).`
3. Hard lines apply: a line supports the point and never labels a person. "I am Brahman" (22, 34) and Knowing
   as Brahman "in me too" (32) are never handed to someone in mania or who has lost hold of who they are. The
   promises of liberation by merely understanding (15) and of a great reward for one repetition (19) are never
   a reason to give up study or treatment.
4. Never hand Shuka giving up every possession and going (49 to 52) to a parent whose child has died, left
   home or cut off contact, or to someone in low spirits who is giving away their belongings, and never use
   the teacher's grace (16, 45, 53) to bind someone harmed or controlled by a teacher.

## Index A: for groups (each passage witness-checked or better; meanings are ours)

| Situation in a thread | Passage | Line to quote | Our meaning |
|---|---|---|---|
| Meditating on the shining splendor, truth, knowledge, bliss | **24** | सत्यं ज्ञानं सच्चिदानन्दरूपं ध्यायेदेवं तन्महो भ्राजमानम् | Meditation verse: Knowledge, what is to be known, beyond what knowledge can reach, pure, awakened, free as well, and without decay, truth, knowledge, whose form is being, consciousness and bliss: in this way one should meditate on that shining splendor. Quote the second line only; the first line calls it knowledge, what is to be known, beyond what knowledge can reach, pure, awakened, free and without decay. The passage is a meditation verse of the rite. |
| Before creation, being one only, without a second | **35** | एकमेवाद्वितीयं सन्नामरूपविवर्जितम् । सृष्टेः पुराऽधुनाऽप्यस्य तादृक्त्वं तदितीर्यते | Before creation (there was) being, one only, without a second, free of name and form. That it is such even now is called That. Quote the whole verse. |
| You and That are two with an adjunct, otherwise one | **41** | त्वमिति तदिति कार्ये कारणे सत्युपाधौ द्वितयमितरथैकं सच्चिदानन्दरूपम् | You and That are two when there is a limiting adjunct, effect and cause; otherwise they are one, whose form is being, consciousness and bliss, just as in the world, when place and time, the grounds of the two words, are set aside, (the man in) This is that Devadatta is one. Quote the first two lines only; the passage goes on with the example of This is that Devadatta, one when place and time are set aside. |

## Index B: personal counsel (for one's own decisions; not for quoting at a person)

| Situation | Passage | Line | Our meaning |
|---|---|---|---|
| That by which one sees, hears, smells and speaks | **31** | येनेक्षते शृणोतीदं जिघ्रति व्याकरोति च | That by which one sees, hears this, smells and speaks, and knows what is sweet and what is not sweet, is called Knowing. Quote the first line only, for oneself; the second line calls it Knowing, that which knows what is sweet and what is not sweet. |
| The reality beyond the body and senses of the hearer | **36** | श्रोतुर्देहेन्द्रियातीतं वस्त्वत्र त्वंपदेरितम् | The reality beyond the body and senses of the hearer is here called by the word You. By Are, being one is made to be grasped. Let that oneness be experienced. Quote the first line only, for oneself; the second line says by Are, being one is made to be grasped, and let that oneness be experienced. Never to someone who feels cut off from their body. |
| Effect and cause set aside, full awareness remains | **42** | कार्यकारणतां हित्वा पूर्णबोधोऽवशिष्यते | This living being has the effect as its limiting adjunct; the Lord has the cause as his limiting adjunct. When being effect and being cause are set aside, full awareness remains. Quote the second line only, for oneself; the first line gives the living being the effect and the Lord the cause as limiting adjunct. |

## Do not use in groups

These passages stay readable in the Reading Room. Each one below carries its "Do not use in groups" line in
its block, with its row in `docs/caution-labels.tsv`; the text's `reading` layer also keeps every passage out
of guidance until a passage is given a `Guide: yes` line. The whole text speaks from within one faith; rule 0
above covers that, so it is not listed as a reason here. The reasons are the caution leads that stood under
"Not yet done", each tested against its passage; no lead was dropped.

| Passages | Why |
|---|---|
| 6 | Never quote to a parent whose child has died, left home or cut off contact, nor to anyone thinking of ending their life: it speaks of a son leaving everything and going to the light. Never guidance |
| 15 | Never quote to someone as a reason to give up study or treatment: it promises liberation, with no doubt, by merely understanding this teaching. Never guidance |
| 16 | Never quote to someone harmed or controlled by a teacher: it makes the right teaching depend on the teacher. Never guidance |
| 18 | Never quote to someone on a pilgrimage, keeping a vow or finding comfort in prayer, as a way to belittle it: it asks what use holy places, vows and repetitions are to the wise. Never guidance |
| 19 | Never quote to someone as a reason to give up study or treatment: it promises a great reward for one repetition with a rite. One repetition does not gain what a hundred years of inquiry gains; that promise is not true. Never guidance |
| 22 | Never quote to someone in a state of mania or who has lost hold of who they are: it says flatly "I am Brahman". Never guidance |
| 28 | Never quote to someone who fears losing their mind, or lives with dementia, dissociation or psychosis: it speaks of meditating as the mind dissolves. Never guidance |
| 32 | Never quote to someone in a state of mania or who has lost hold of who they are: it says that knowing is Brahman "in me too". Never guidance |
| 33 | Never quote to someone told that their birth, sex, disability or illness shuts them out: "this body fit for knowledge" can be heard as saying that their body is not fit. Never guidance |
| 34 | Never quote to someone in a state of mania or who has lost hold of who they are: it says flatly "I am Brahman". Never guidance |
| 39 | Never quote to someone living with dissociation or who has lost hold of who they are: it calls the sense of I and mine a dream. Never guidance |
| 44 | Never quote to a student or a skilled worker as a way to belittle what they have learned: it says mastery of any other knowledge is sure to perish. Never guidance |
| 45 | Never quote to someone harmed or controlled by a teacher: it makes the right teaching depend on the teacher. Never guidance |
| 49 | Never quote to someone in low spirits who is giving away their belongings, nor to a family left by someone who has renounced: Shuka gives up every possession. Never guidance |
| 50 | Never quote to a parent whose child has left or died: it shows a son going away while his father looks on. Never guidance |
| 51 | Never quote to a parent parted from a child by death, distance or a quarrel: Vyasa follows, anguished at the parting from his son. Never guidance |
| 52 | Never quote to a parent grieving for a child, as if the grief should now turn to joy: father and son reach the highest bliss in gladness. Never guidance |
| 53 | Never quote to someone burdened by guilt or facing death, as if study of a text would settle it. Never quote it to someone harmed or controlled by a teacher: it makes liberation depend on the teacher's grace. Study does not free a person from all evil; that promise is not true. Never guidance |

No caution lead was dropped: each lead under "Not yet done" was tested against its passage and held. The rest
of the text carries no caution.

**MAP candidates.** No MAP row is added at stage 4. Candidates for a later row, each from Index A above: 24,
meditating on the shining splendor; 35, being one only before creation, for what That names; 41, You and That
one when the adjunct is set aside.

**Guide lines.** None is added or proposed; choosing them is for Rajesh Namase.

## Corrections log

- **2027-01-02, letters read a third time.** All 53 passages were copied again from the page images by a fresh reader
  and compared by script (see Edition and conventions). No letter, English line or status changed.
- **2026-12-23, ingest.** Two readers transcribed the 53 passages from the page images of the 1921 Adyar print, each
  without seeing the other's work. The script comparison found no difference in any passage.
- **2026-12-23, witness.** The 1925 Nirnaya Sagar print was read twice independently from its page images and compared
  by script: 16 passages differ in words (listed under Verification) and the rest only in spelling, sandhi, word
  division and dandas. The two transcriptions of the witness differed at one letter in 40 (एव or एष before च
  तयोरैक्य); the enlarged page image shows एष, which is the reading recorded.
- **2026-12-23, meanings and registration.** English lines written; the text registered as unreleased in the `reading`
  layer.
- **2026-12-24, fresh review.** A reviewer who had not seen the drafting read every passage and this file against the
  Sanskrit. English lines changed: 5, 18, 20, 21, 23, 25, 26, 27, 34, 37, 39, 42, 43, and the introduction. Notes
  changed: 6, 20, 26, 34, 37, 39. Caution leads added: 15, 16, 22, 28, 32, 33, 34, 45. Status changed: 53 is now
  print-checked, because its one recorded difference (अश्नुत इति for अश्नुते इति) is sandhi, so the counts are 37 and
  16. The terms list and the sentences on words shared with other stored texts were brought up to date. No Sanskrit
  was changed.
- **2026-12-27, outside reading.** An outside reader wrote out a meaning of every passage from the Sanskrit and
  compared it with ours. A fresh reader checked each point against the Sanskrit and the commentary printed with the
  base text. The sense changed in 37 (the inward self), 39 (my sight on what is not the self) and 40 (the path of
  meaning is twofold). English changed as well in 10, 21, 31, 32 and 45, and a caution lead was added for 39. No
  Sanskrit letter and no status changed.

- **2026-12-29, stage 4.** Added: How to use a line, Index A (3 passages), Index B (3), the do-not-use list,
  MAP candidates in this README with no MAP row added, and a caution line in the block of 18 passages, with
  their rows in `docs/caution-labels.tsv`. No caution lead was dropped after testing against the passage. The
  draft introduction was reviewed sentence by sentence and rewritten; it is still a draft waiting for
  approval. In `docs/texts.json` the unit is set to `parts`, since the text is held in one file. No Sanskrit,
  English line or status was changed.
- **2026-12-31, later review of stage 4.** Index A 35 and the example under "How to use a line" now quote
  the whole verse, since "before creation" stands in its second line. 18 passages carry a caution line, as before.
  No Sanskrit, English line or status was changed.
- **2027-01-02, introduction approved.** Readers who did not write it checked the introduction against the passages
  (2026-12-30 and 2026-12-31) and their corrections are in, so it stands approved (Rajesh Namase, 2026-12-29: an
  introduction is reviewed by a second reader and then approved). No text changed.
- **2027-01-02, base print.** Rajesh Namase, 2027-01-02, confirmed the base print.

## Not yet done

- **Meanings against a public-domain translation**, as was done for the Prashna.
- **Release and cover:** `released` stays false in `docs/texts.json`; no cover painted (`cover: null`).
