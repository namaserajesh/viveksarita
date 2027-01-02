# Pranagnihotra Upanishad: the whole text

The *Pranagnihotra Upanishad*: 23 numbered passages, prose and verse mixed, all stored in one file, [`pranagnihotra.md`](pranagnihotra.md).

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-23, on the instruction to add every Upanishad to the
reading section (Rajesh Namase, 2026-12-22, GitHub issue #114). The base is the 1921 Adyar print; that choice is ours,
made for this text on 2026-12-23 (see Edition and conventions), and is
confirmed (Rajesh Namase, 2027-01-02). Stage 3 (meanings) done
2026-12-23: every passage has our one-line English (see Meanings below). Stage 4 (indexes and caution lines) done 2026-12-29; no MAP row is added, and MAP candidates are
listed below. Stage 5 (a fresh-context review) done 2026-12-24. The introduction below is approved after cross review (see the
Corrections log). The text is registered
in `docs/texts.json` and released to the
public site on 2027-01-02.

**Name.** Both prints head the text प्राणाग्निहोत्रोपनिषत्, so the registry's Devanagari title is
प्राणाग्निहोत्रोपनिषत्. The 1925 print adds ॥ ९७ ॥, its number in that book, and closes the text इत्यथर्ववेदे
प्राणाग्निहोत्रोपनिषत्समाप्ता. The Adyar print has no closing line that names the text, which ends with इत्युपनिषत्
inside 23; the closing line of the commentary counts it number 94.

**Layer.** Registered in the `reading` layer, so no passage is offered as guidance until a passage is chosen for the
Guide with a `Guide: yes` line.

## Introduction (approved after cross review; Rajesh Namase, 2026-12-29)

> The Pranagnihotra Upanishad turns a meal into a sacrifice offered to the breaths. It opens by promising to
> explain the sacrifice in the body, by which the round of births ends in this very body, even without the
> Agnihotra, the daily offering into the fire, and even without Samkhya, the way of discriminating knowledge
> (1).
>
> Food is set on the ground, and verses to the herbs and to the lord of food are spoken over it (2 to 6). One of
> them is a charm that ties on a herb and asks it to bring life and drive away harmful spirits (5); it is no
> treatment for any illness. Ishana, a name of Shiva, is asked to make kindly the food that fire, the Rudras or
> flesh-eating spirits have taken (7). The one who moves within beings is praised as Brahma, Rudra, Vishnu and
> Brahman (8), and the waters are asked to purify food held impure and bad deeds (9). Offerings are made to the
> five breaths, with set fingers (10, 11), and into the fires (12). Water is sipped (13); then, with water in
> the left hand, one touches the heart and wishes all beings freedom from fear (14). The meal closes with praise
> and sprinkling (15, 16).
>
> From there the text turns inward. Four fires stand in the head, the mouth, the heart and the navel (18, 19);
> three atonements lie below, and the moon is the lord whose work is begetting (20). A long list of questions
> asks who and what the parts of this sacrifice are (21). The answers name the self as the sacrificer, the
> intellect as the wife, the syllable Om as the post, and giving up as the gift to the priests; the closing bath
> comes from death, and all the deities are placed together in this body (22). The end promises liberation in a
> single birth to one who has died in Varanasi, or to a Brahmin who reads this (23).

## Numbering

By passage number (`Pranagnihotra 22`): the 23 numbers of the base print (Adyar, 1921), which run through the whole
text without a break. The 1925 Nirnaya Sagar print divides the text into four parts, the first three closed as
khandas. It numbers only the opening of the first part, 1 to 5 (1 to 7 here), and runs the rest on with almost no
numbers; the figure at the end of its fourth part is ॥ ३ ॥. Its numbers cannot be used. Passage 21 is a list of
questions, and 22 answers them.

## Edition and conventions

- **Base:** the text as printed in the 1921 Adyar print (below), the Upanishad's text set in larger type above the
  commentary, printed pp. 217 to 221, 223 and 224. It is chosen as the base because it numbers every passage, while
  the 1925 Nirnaya Sagar print leaves most of this text without numbers (see Numbering).
- **The scan.** Read from archive.org `wg1243`, leaves n250 to n254, n256 and n257 (leaf = printed page plus 33). Both
  readers opened the title page first.
- **Two reads.** Every passage was read from the page images twice, independently (2026-12-23), by two readers working
  separately, neither opening the other's transcription, the repository or an e-text. Compared by script, the two
  reads match on every letter and mark of all 23 passages.
- **No mark is supplied and no letter corrected from the witness.** The stored text is the base print's throughout.
- **Spelling, sandhi and word division follow the print.** Differences of that kind in the witness are not listed; a
  Check line names every reading that differs in words.
- **Line breaks** follow the print. A hyphen at a line end is the print's.
- **Marks:** each passage ends ॥ N ॥ in Devanagari digits, as the library writes them; the print's dandas inside a
  passage are kept.
- **Not stored:** the peace chant, given by its first words only (सह नाववतु—इति शान्तिः), the editor's topic headings
  above the passages, his footnotes of variant readings, and Upanishad Brahmayogin's commentary with its closing
  lines.
- **Readings that look odd, kept as printed:** यातयायु रुपाहरादप in 5, with the space where the print has it (both
  readers); किं नारमर्धयाः in 18, where the 1925 print has किंभागधेयाः; and महऋत्विजः in 22, printed as one word.
- **स्वादितं in 19:** both readers give स्वादितं. One of them adds that the commentary on p. 222 prints खादितं and
  that the footnote variant begins खादितादि, so it may be a misprint for खादितं; the 1925 print has खादितानि.
- **A footnote on 10:** the editor notes that the two sentences from ॐ ब्रह्मणे स्वाहा to the end of the passage are
  missing in four of his sources. The 1925 print does not have them either.
- **Passages that begin inside a line:** the print runs several prose passages on in one block, so a passage can begin
  or end in the middle of a printed line. Each is stored with only its own part of that line.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *The Samanya Vedanta Upanishads* with the commentary of Upanishad Brahmayogin, ed. A. Mahadeva Sastri, Adyar Library, Madras, 1921 (edition `adyar-samanya-vedanta-upanishads-1921`), this text on printed pp. 217 to 221, 223 and 224, read from the page images of archive.org `wg1243` (leaves n250 to n254, n256 and n257) | Public domain (published 1921); the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | *Ishadyashtottarashatopanishadah* (the 108 Upanishads in one volume), ed. Vasudev Laxman Shastri Panshikar, third edition, Nirnaya Sagar Press, Bombay, 1925, archive.org `Ishadi108Upanishads1925INirnaySagarPress`, this text on printed pp. 512 to 514 (leaves n524 to n526; leaf = printed page plus 12), page images read twice independently on 2026-12-23 | Public domain by the library's pre-1930 rule; compared, its readings recorded and never adopted |

No e-text was used for the text, and none was opened by the readers.

## Verification

| Status | Count |
|---|---|
| print-checked | 7 (both reads match letter for letter, and the witness does not differ in words) |
| witness-checked | 16 (the two reads match, and the witness differs in words, with the base kept; the reading is on the Check line) |
| single-source | 0 |
| doubtful | 0 |

A difference of spelling, sandhi, avagraha, word division, danda or question mark in the witness does not lower a
status; a different letter in a word does, a likely misprint in either print included (the stricter reading of the
rule, as in the Prashna), and so does a compound in one print against separate inflected words in the other. Both
readers of the witness transcribed it separately; where their two transcriptions differed, the place was looked at
again on the page image (none in this text). The page or pages named for the witness are those of its own passage that
holds the words, so two neighboring passages here can name the same page turn.

**Passages where the witness differs in words, the base kept:** 1, 2, 5, 7, 10, 11, 12, 13, 14, 17, 18, 19, 20, 21,
22, 23. Each reading is on that passage's Check line.

## Meanings

Each passage carries one line of our own plain English (`EN (ours)`), written fresh from the Sanskrit on 2026-12-23.
No translation was opened while writing, and the lines have not yet been compared with a public-domain translation;
that comparison is listed under Not yet done.

Terms fixed for this text: शारीरयज्ञ is "the sacrifice in the body"; संसार is "the round of births"; अग्निहोत्र is
"Agnihotra"; वायु (पञ्च) is "the five airs"; रक्षस् is "rakshasa"; ईशान is "Ishana"; आहवनीय, दक्षिणाग्नि, गार्हपत्य is
"Ahavaniya, the southern fire, Garhapatya"; एकऋषि is "Ekarshi"; कोष्ठाग्नि is "the belly fire"; प्रायश्चित्ति,
सर्वप्रायश्चित्तीय is "atonement, the (fire) of all atonement"; बुद्धि is "intellect"; चित्त is "thought"; अहंकार is
"the sense of I"; इन्द्रिय, कर्मेन्द्रिय is "senses, organs of action"; अहिंसा is "non-harming"; वेदि, अन्तर्वेदि is
"altar, inner altar"; स्रुव is "ladle"; हविस् is "oblation"; आहुति is "offering"; प्रयाज, अनुयाज, पत्नीसंयाज is
"fore-offerings, after-offerings, the wives' offerings"; इष्टि is "smaller sacrifice"; दक्षिणा is "the gift to the
priests"; अवभृथ is "the closing bath"; स्वाहा, वषट् is "svaha, vashat". The library's shared choices hold for आत्मन्
"self", ब्रह्म "Brahman", प्राण "breath", पुरुष "person". Words in parentheses are supplied. "The commentary" in the
notes is that of Upanishad Brahmayogin, printed below the text in the base print.

**Words shared with other stored texts.** The words भूर्भुवः सुवरों in 8 are also in Shukarahasya 20, 23, 25 and 27,
and are written "bhuh, bhuvah, suvah, Om" in both texts. अग्निहोत्रं जुहोति in 17 is also in Chandogya 5.24.1 and
5.24.2, and is "offers the Agnihotra" in both texts. विश्वरूप in 15 is "what has every form"; the same word is "of
every form" in Prashna 1.7 and 1.8 and in Akshi 1.1. The five breaths of 10 and 11 have the same English names as in
Chandogya 5.19 to 5.23, where they come in another order.

Notes on single lines:

- **1:** अग्निहोत्र is the daily offering into the fire; सांख्य is the way of discriminating knowledge. शारीरयज्ञ is
  "the sacrifice in the body" throughout. Footnote variants read विमुक्ति, "release from the round of births", for
  निवृत्ति, "coming to an end". यस्मिन्नेव is taken with पुरुषशारीरे, "in this very body of a person", as in the
  commentary: the round of births ends without the outer Agnihotra, by a sacrifice made in the mind alone.
- **2:** The three verses are passages 3 to 5 and the two are passages 6 and 7. A footnote variant has अनुमन्त्रयति
  for अभिमन्त्रयति, with nearly the same sense.
- **3:** शतविचक्षणाः is "seeing in a hundred ways". अंहस् is "distress", the narrow place, and also guilt.
- **4:** The herbs of passage 3 are still meant.
- **5:** A charm of tying on a healing herb. जीवला is "life-giving" and नघारिषा "doing no harm", both names of a herb.
  यातयायु रुपाहरात् is read as या ते आयुः उपाहरात्, "which may bring you life". रक्षांसि are harmful spirits, kept as
  rakshasas because "demon" is the word for असुर. The syllable मा ("not", or "me") cannot be construed with the verb
  and is left out.
- **6:** प्रप्र is "on and on": carry the giver ever forward through life. The two-footed are people and the
  four-footed animals.
- **7:** ईशान, "the one who rules", is a name of Shiva. शिवम् is the common adjective here, "kindly, auspicious".
  पिशाच is a flesh-eating spirit. Both "(taken)" are supplied, because the first line has no verb. स्वाहा is the call
  made with an offering. विरुद्ध, "opposed", is here "unfit".
- **8:** गुहा, "the cave", is the hidden place within. वषट् is the call at which an offering is poured. भूः, भुवः and
  सुवः are the sacred words for earth, the space between and heaven, kept as sounds. ब्रह्मा is the god Brahma and
  ब्रह्म is Brahman.
- **9:** ब्रह्मणस्पति is the lord of the sacred word. ब्रह्म पूता is read as one compound, "purified by Brahman",
  because पूता is feminine and fits the earth. उच्छिष्ट is food left over from someone's eating, held to be impure.
  सर्वम्, माम् and प्रतिग्रहम् are all objects of पुनन्तु, "let (the waters) purify".
- **10:** उपस्तरण is what is spread beneath, said of the water sipped before the meal; its partner is अपिधान, "the
  covering", in passage 13. The compound अमृतोपस्तरणम् could also be "what is spread beneath the deathless", that is,
  beneath the food. A footnote variant has जुहोमि, "I offer", for होम्यम्, "to be offered". Several manuscripts lack
  the two sentences with Brahman.
- **11:** Only the first offering names the thumb (अङ्गुष्ठेन); it may be meant with each.
- **12:** The Ahavaniya (offering fire), the southern fire and the Garhapatya (householder's fire) are the three fires
  of the Vedic rite; passage 19 places them in the body. सर्वप्रायश्चित्तीय is "the one for all atonement". "(fire)"
  is supplied. एकऋचा is "with a single verse", as the base prints it. The 1925 print reads एकऋषौ, "in the Ekarshi
  (fire)", the fire named in passage 19, which fits the list of fires better; the base is kept.
- **13:** अपिधान, "the covering", answers "spread beneath" in passage 10: water before the meal and water after it.
  "(water)" is supplied from आपः in passage 14. उपस्पृश्य is literally "having touched", the usual word for sipping
  water in a rite.
- **14:** जपेत् is to repeat under the breath. The five airs (वायु) are the five breaths of passage 10. "(Let there
  be)" is supplied. For अन्वालभ्य, "touching", two manuscripts have उपलभ्य.
- **15:** विश्व is "all" and वैश्वानर "belonging to all people", a name of fire. विश्वरूपं is "that which has every
  form". विश्व is kept as a name in the first sentence and is "the all" in the last. "(go to)" is supplied; त्वाहुतयः
  is read as त्वा आहुतयः.
- **16:** अङ्गुष्ठ is the thumb and also the big toe; the commentary has the tips of the two big toes, and quotes the
  text in which Brahman enters the person by the feet. महानवः is read as "great and new"; the commentary has "new with
  every breath". अस्यान्ते is "at the end of this", and "(meal)" is supplied from the commentary, which joins these
  words to the sprinkling.
- **17:** अनौ is kept as a sound because its sense is uncertain. "(With the word)" follows from इति. "(rite)" is
  supplied for अस्य, "of this". सूनु is "son". परिवृताः, "surrounded", is feminine plural and describes the offerings.
  The commentary explains अनौ as "the two marked by movement", makes a person the one who meditates and offers, and
  takes "the son of all" of the breath, whom all feed like a son.
- **18:** The print's नारमर्धयाः gives no sense; "(called)" is supplied from passage 19, which answers with names
  (नाम).
- **19:** एकऋषि, Ekarshi, is "the one seer", the name of a ritual fire. चतुराकृति is "of fourfold shape", here
  "four-sided". विषयित्वा is "having made (it) its object". व्यष्ट्यं is read as "piece by piece", from व्यष्टि, the
  single part.
- **20:** हिमांशु, "the cool-rayed one", is the moon. प्रायश्चित्ति is "atonement", and takes up the fire of all
  atonement in passage 12. The passage is terse; "(of them)" is supplied.
- **21:** यूपरशनाऽशोभितस्य is taken as the print sets it, with अशोभित, "not adorned": this sacrifice has no outward
  post and rope. Adhvaryu, Hotri, Brahmanacchamsin, Pratiprasthatri, Prastotri, Maitravaruna, Udgatri and Potri are
  priests with set tasks. The Ida is the share of the offering that is eaten; the Suktavaka and the Shamyorvaka are
  closing recitations; पत्नीसंयाज, "the wives' offerings", are made near the end for the wives of the gods.
- **22:** The words of the rite are explained at passage 21. The chariot is answered twice, by the foot (पाद) and by
  the mind (मनस्), and अहिंसा, "non-harming", stands twice, as in the print. त्याग is "giving up". अवभृथ is the bath
  that ends a sacrifice; the text joins it to death with मरणात्, "from death"; "(comes)" is supplied. For आघारौ, "the
  two pourings", footnote variants have आध्वरौ and अध्वरौ.
- **23:** The two halves are set side by side with वा, "or": dying in Varanasi, or reading this text.

Places marked as uncertain:

- 5: मा cannot be construed with the indicative बध्नामि and is left out of the English. जीवला (nominative), नघारिषां
  (accusative) and ओषधीः (plural) do not agree, and the verbs that follow are singular; the line gives the sense of
  the words as they stand.
- 7: the first line has no verb for अग्निः and रुद्रैः, and प्रजार्धं ("half of the creatures" or "the creatures'
  half") is obscure; the variant प्रजाद्धं does not help. The 1925 print reads प्रजग्धं, "eaten up", which gives the
  line a verb; the base is kept. Translated word by word with "(taken)" supplied.
- 9: पुनन्तु is plural with the singular ब्रह्मणस्पतिः; पूता is feminine, so ब्रह्म पूता is read as "purified by
  Brahman", said of the earth.
- 10: होम्यमाशिष्यन्तोऽसि: आशिष्यन्तः is read as "those about to eat", but it is plural (or irregular) with the
  singular असि. Very uncertain.
- 12: एकऋचा is translated "with a single verse", which sits badly with "silently". The list of fires in 19 (एकऋषि,
  आहवनीय, दक्षिणाग्नि, गार्हपत्य) fits the reading of the 1925 print, एकऋषौ, "in the Ekarshi (fire)"; the base is
  kept.
- 15: विश्वं त्वाहुतयः सर्वा has no verb; "(go to)" is supplied.
- 16: महानवः may be महा and नव ("great and new") or conceal another reading; सोऽस्यान्ते अमृताय च has no verb and is
  joined to the sentence before it, as in the commentary.
- 17: अनावित्येष: अनौ is unclear. It could be a locative of अनु or of a word for the living one; it is kept as a
  sound. एष बाह्यात्मा is taken as the subject of ध्यायेत; it could also be what is meditated on. सूनुर्भवतु ("let it
  be the son") and होमयति are translated as they stand.
- 18: नारमर्धयाः cannot be construed and is not translated; the context expects a word asking for the fires' names.
- 19: यस्मादुक्तः is loose ("from which it is said" or "because it is said"); जराप्रणुदा (instrumental or feminine) is
  taken as "driving off old age"; अवस्कन्दति is "leaps on"; व्यष्ट्यं is uncertain.
- 20: a string of nouns with no verb; whether the three atonements are fires or channels is not said.
- 21 and 22: यूपरशनाऽशोभितस्य as printed is "not adorned"; read as आशोभित it would be "adorned", and the text does go
  on to name a post and a rope.
- 22: ग्रीवा धारा पोता gives one subject for two items of 21; "(and)" is supplied. In 21 the 1925 print has them as
  one item, धारापोता. सर्वाणि does not agree with देवताः; taken as "all the deities".

## How to use a line

0. **Only where the audience shares the tradition** (Rajesh Namase, 2026-11-09). The Pranagnihotra is a rite
   that offers a meal to the five breaths, and it rests on the Upanishads' own belief about sacrifice, purity
   and liberation; in a mixed-faith thread, use the references in `../../../sayings/` instead.
1. Pick a line from Index A for a group, or from Index B for your own decisions; open
   [`pranagnihotra.md`](pranagnihotra.md), copy the Sanskrit exactly, and give the reference and our meaning
   in the same message. Quote only the line the row gives, unless the row says otherwise.
2. Format: `Pranagnihotra 8: "अन्तश्चरसि भूतेषु गुहायां विश्वतोमुखः" (you move within beings, in the cave,
   facing every way).`
3. Hard lines apply: a line supports the point and never labels a person. The rite speaks of food not to be
   eaten, leavings and gifts from bad people (9), and of set fingers and counted offerings (10 to 13): never
   quote those passages to someone shamed about food, eating, poverty or purity, or to someone with an eating
   disorder. The closing promise names only the Brahmin as the reader (23); that is never a ranking by birth.
4. Never hand the herbs that free from distress (3 to 5) to someone ill as if they were a cure, and never hand
   the promise of liberation to one who dies in Varanasi (23) to someone who is dying, bereaved or thinking of
   ending their life.

## Index A: for groups (each passage witness-checked or better; meanings are ours)

| Situation in a thread | Passage | Line to quote | Our meaning |
|---|---|---|---|
| A prayer before a shared meal, to the one who moves within all of us | **8** | अन्तश्चरसि भूतेषु गुहायां विश्वतोमुखः | You move within beings, in the cave, facing every way. You are the sacrifice, you are Brahma, you are Rudra, you are Vishnu, you are the vashat call, the waters, light, essence, the deathless, Brahman, bhuh, bhuvah, suvah, Om: homage. Quote the first line only; the passage goes on to name the sacrifice, Brahma, Rudra, Vishnu, the vashat call, the waters, light, essence, the deathless and Brahman. "You" is the one praised, never a person in the group. |
| A prayer at the close of a shared meal, to the fire that holds everything born | **15** | विश्वोऽसि वैश्वानरो विश्वरूपं त्वया धार्यते जायमानम् | You are Vishva, you are Vaishvanara. By you what has every form is held as it is born. All the offerings (go to) you, the all, where you are Brahma, the deathless. Quote the first line only; the second line says all the offerings go to you, the all, where you are Brahma, the deathless. "You" is the one praised, never a person in the group; Vaishvanara, "belonging to all people", is a name of fire. |

## Index B: personal counsel (for one's own decisions; not for quoting at a person)

| Situation | Passage | Line | Our meaning |
|---|---|---|---|
| A prayer over my own food | **6** | अन्नपतेऽन्नस्य नो धेह्यनमीवस्य शुष्मिणः | Lord of food, give us food that is free of disease and full of strength. Carry the giver on and on. Give vigor to us, to the two-footed and the four-footed. Quote the first line only, for oneself; the passage goes on to ask vigor for the two-footed and the four-footed. A prayer over food, never a promise about health. |

## Do not use in groups

These passages stay readable in the Reading Room. Each one below carries its "Do not use in groups" line in
its block, with its row in `docs/caution-labels.tsv`; the text's `reading` layer also keeps every passage out
of guidance until a passage is given a `Guide: yes` line. The whole text speaks from within one faith; rule 0
above covers that, so it is not listed as a reason here. The reasons are the caution leads that stood under
"Not yet done", each tested against its passage; no lead was dropped, and the cross review of 2026-12-29 changed some (see the Corrections log). The lead for 9 said the same
eating-disorder caution holds for 10 to 13, with their set fingers and counted offerings; those four passages
carry their own lines below.

| Passages | Why |
|---|---|
| 1 | Never quote to anyone whose own rites or worship would be belittled by it: it says the round of births ends even without the Agnihotra. Never quote it to anyone thinking of ending their life: "the round of births comes to an end" speaks of release and gives no praise to dying. Never guidance |
| 3 | Never quote to anyone ill as if it were a cure: it is a prayer to healing herbs and no substitute for treatment. Never guidance |
| 4 | Never quote to anyone ill as if it were a cure: it is a prayer to herbs of every kind and no substitute for treatment. Never guidance |
| 5 | Never quote to anyone ill or to their family as if it were a cure: it is a charm that asks a herb tied on the body to bring life and to drive away harmful spirits. A herb tied on treats nothing, and illness does not come from spirits; an ill person needs a doctor. Never guidance |
| 7 | Never quote to anyone frightened of spirits, or anxious about whether food is safe: it speaks of food taken by flesh-eating spirits. Never guidance |
| 9 | Never quote to anyone shamed about food, eating, poverty, or caste and ideas of purity: it treats some food and some givers as impure. Never quote it to anyone with an eating disorder: its impure food can feed fear of food. Never guidance |
| 10 | Never quote to anyone with an eating disorder, or anxious about whether food is safe: the counted offerings to the five breaths can feed fear of food. Never guidance |
| 11 | Never quote to anyone with an eating disorder, or anxious about whether food is safe: the set fingers for each breath can feed fear of food. Never guidance |
| 12 | Never quote to anyone with an eating disorder, or anxious about whether food is safe: the counted offerings into the fires can feed fear of food. Never guidance |
| 13 | Never quote to anyone with an eating disorder, or anxious about whether food is safe: the sipping and touching of water to close the meal can feed fear of food. Never guidance |
| 14 | Never quote to anyone in real danger or living with abuse: "for me there is no fear at any time" could be heard as telling them not to fear. Never quote it to anyone with panic or anxiety as if fear were a failing. Never guidance |
| 19 | Never quote to anyone ill or aging as a statement about health: the fire that drives off old age and the belly fire are images of a rite, with no medical meaning. Never guidance |
| 20 | Never quote to anyone grieving over childlessness or a lost pregnancy: it speaks of a power whose work is begetting. Never guidance |
| 22 | Never quote to anyone dying, gravely ill, bereaved or thinking of ending their life: it has the closing bath of the sacrifice come from death. Never quote it to a woman as a statement of her place: the wife here is a role in the rite. Never guidance |
| 23 | Never quote to anyone dying, bereaved or thinking of ending their life: it promises liberation to one who dies in Varanasi, which is never a reason to stop treatment or to seek death. Never quote it to anyone made to feel shut out by birth: it names only the Brahmin as the reader. Never guidance |

No caution lead was dropped: each lead under "Not yet done" was tested against its passage and held, and the
lead for 9 was carried to 10 to 13 as it directed. The rest of the text carries no caution.

**MAP candidates.** No MAP row is added at stage 4. Candidates for a later row, each from Index A above: 8,
the one who moves within beings, for the indwelling one; 15, Vishva and Vaishvanara holding what has every
form.

**Guide lines.** None is added or proposed; choosing them is for Rajesh Namase.

## Corrections log

- **2026-12-23, ingest.** Two readers transcribed the 23 passages from the page images of the 1921 Adyar print, each
  without seeing the other's work. The script comparison found no difference in any passage.
- **2026-12-23, witness.** The 1925 Nirnaya Sagar print was read twice independently from its page images and compared
  by script: 16 passages differ in words (listed under Verification) and the rest only in spelling, sandhi, word
  division and dandas. The two transcriptions of the witness agree on every letter of this text.
- **2026-12-23, meanings and registration.** English lines written; the text registered as unreleased in the `reading`
  layer.
- **2026-12-24, fresh review.** A reviewer who had not seen the drafting read every passage and this file against the
  Sanskrit. English lines changed: 1, 3, 7, 8, 12, 15, 17, 19, 21, 22, 23, and the introduction. Notes changed: 7, 10,
  12, 15, 22, 23. Caution leads added: 1, 7, 14. Statuses changed: none; the counts stay 7 and 16. Check lines
  corrected: 10 (the two ॐ of the quoted words), 21 (the word division of an unclear reading), 22 (a difference of
  sandhi taken out) and 23 (the witness page). The terms list and the sentences on words shared with other stored
  texts were brought up to date. No Sanskrit was changed.
- **2026-12-27, outside reading.** An outside reader wrote out a meaning of every passage from the Sanskrit and
  compared it with ours. A fresh reader checked each point against the Sanskrit and the commentary printed with the
  base text. The sense changed in 1 (in this very body of a person) and 16 (the big toe, and at the end of the meal).
  English changed as well in 9, 17, 21 and 22 ("ladle", as in the other texts). No Sanskrit letter and no status
  changed.

- **2026-12-29, stage 4.** Added: How to use a line, Index A (2 passages), Index B (2), the do-not-use list,
  MAP candidates in this README with no MAP row added, and a caution line in the block of 15 passages, with
  their rows in `docs/caution-labels.tsv`. No caution lead was dropped after testing against the passage; the
  lead for 9 was carried to 10 to 13 as it directed. The draft introduction was reviewed sentence by sentence
  and rewritten. In `docs/texts.json` the unit is set to `parts`,
  since the text is held in one file. No Sanskrit, English line or status was changed.
- **2026-12-29, review of stage 4.** A second reader read every passage against the introduction, the indexes and the
  caution lines; its corrections are applied. No Sanskrit, English line or status changed. The introduction is approved
  after this cross review (Rajesh Namase, 2026-12-29: introductions are reviewed by a second reader and then approved).
- **2026-12-29, cross review.** A second reader tested the introduction, the caution lines and the indexes against
  every passage. The introduction was corrected at 7, 14 and 22, and it and the caution on 5 now say that the herb
  charm is no treatment. Caution lines changed: 4, 5, 22, 23; labels changed: 9, 22, 23. Index rows changed: 6, 8,
  15; dropped: 2. No Sanskrit, English line or status was changed.
- **2027-01-02, letters read again.** Two new readers, neither seeing the other's copy, the stored text or an e-text,
  copied all 23 passages from the enlarged page images of the base print. Compared by script, the two agree with each
  other and with the stored text in every letter. Nothing changed.
- **2027-01-02, base print and release.** Rajesh Namase, 2027-01-02, confirmed the base print. Released to
  the public site with three other Upanishads.

## Not yet done

- **Meanings against a public-domain translation**, as was done for the Prashna.
- **Cover**: none painted; the shelf shows the drawn cover (`cover: null`).
