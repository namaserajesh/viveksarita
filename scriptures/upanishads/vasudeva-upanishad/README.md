# Vasudeva Upanishad: the whole text

The *Vasudeva Upanishad*: 28 numbered passages, prose with verses set among it (3, 5 and 13 to 23), in one file,
[`vasudeva.md`](vasudeva.md).

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-29 from page images read on 2026-12-27, on the
instruction to add every Upanishad to the reading section (Rajesh Namase, 2026-12-22, GitHub issue #114). The base is
the 1923 Adyar print; that choice is ours, made for this text (see Edition and conventions), and is not yet confirmed.
Stage 3 (meanings) done 2026-12-27: every passage has our one-line English (see Meanings below). Stage 4 (indexes and
caution lines) done 2026-12-29; no MAP row is added, and MAP candidates are listed below. Stage 5 (a fresh-context
review) done 2026-12-29. The introduction below is approved after cross review (see the Corrections log). The text is
registered in `docs/texts.json` with `released: false`.

**Name.** Both prints head the text वासुदेवोपनिषत्, and that is the registry's Devanagari title, which the English
title follows: Vasudeva is Krishna, who answers Narada's question. The 1925 Nirnaya Sagar print adds ॥ ५९ ॥, its
number in that book, and closes the text इति वासुदेवोपनिषत्समाप्ता. The base print has no closing line that names the
text; its commentary counts it as the 56th of the 108.

**Layer.** Registered in the `reading` layer, so no passage is offered as guidance until a passage is chosen for the
Guide with a `Guide: yes` line.

## Introduction (approved after cross review; Rajesh Namase, 2026-12-29)

> This short Upanishad gives the rule of the urdhvapundra, the upright mark that devotees of Vishnu wear: the sage
> Narada asks Vasudeva, that is Krishna, the Lord of all, for the rule, with its substance, its mantra (a sacred
> formula) and its places (1). Vasudeva tells of gopichandana, which he calls Vishnu's sandal paste, the yellow
> ointment of his body, so named because the cowherd women washed it off, and he calls it a means of liberation (2). A
> prayer calls it destroyer of sin and asks it, by being worn, to give liberation (3), and the mantras for taking
> water, rubbing it and wearing it are named (4). That is not true of sin: no mark destroys a wrong deed. We do not
> promise liberation. Places on the body are named for a student, a forest dweller, a householder and an ascetic (5 to
> 7); a paramahamsa, a renouncer of the highest order, may instead wear a single mark on the forehead (10). The mark
> is explained through sets of three, among them the three times, the three states and the letters a, u and m of Om,
> and the text says that, because it leads upward, one who is fit for the syllable Om should wear it (8, 9). The text
> says that a yogi, one who practices meditation, reaches union with Vasudeva by seeing the self, bright with the lamp
> of truth (11), or by meditating on him in the middle of the mark or of the lotus of the heart (12); a tongue of fire
> stands there, thin as the beard of wild rice, and in it the highest self (13). One is told to bring to mind, step by
> step, one's own self as Hari, a name of Vishnu (14), and the text says that whoever meditates so with a one-pointed
> mind is liberated (15). Vasudeva says that his form is Brahman, the highest reality, without a second, known by
> devotion (16), that he stands in beings as oil in sesame seeds and scent in flowers (17, 18), and that this
> knowledge comes of itself through devotion to him (21). The text also says that one who smears on gopichandana and
> meditates on Hari would reach the highest, and that wearing it would always bring one-pointed devotion (19, 21). We
> promise neither. It praises an ascetic "with staff upright and seed drawn upward", that is, one who gives up all
> sexual life, and says that such a one reaches the upward place (20). That is a vow of ascetics and no rule for
> anyone else. The text lays the mark down for all Brahmins, the priestly caste, who follow the Veda (22). It names no
> other caste there; birth gives no one a better claim to a sign of devotion. Where there is no gopichandana, one who
> seeks liberation is told to wear earth from the root of the tulasi, the holy basil (23), and ash from two fire rites
> is dusted on (24). The text says that whoever does this, or even studies it, becomes purified of all sins, becomes
> one who has bathed in all the sacred fords, reaches union with Vishnu and does not return (26, 28). That is not true
> of sin: no mark and no study undoes a wrong deed. We do not promise the union.

## Numbering

By passage number (`Vasudeva 13`). The base print (Adyar, 1923) numbers its passages in one row from 1 to 28; the
number 11 is not printed, and the passage is numbered by its place. A footnote to 5 to 7 says that the order of the
lines in Jacob's Bombay edition is better; the order of the base print is kept. The 1925 Nirnaya Sagar print sets the
whole text as one paragraph without a number, on pp. 349 to 351, so every Check line here names all three pages.

## Edition and conventions

- **Base:** the text as printed in the 1923 Adyar print (below), the Upanishad's text set in larger type above the
  commentary, printed pp. 375 to 382. It is chosen as the base because it numbers the passages, 28 in all, while the
  1925 Nirnaya Sagar print runs the whole text on as one paragraph, and because it has the commentary, whose glosses
  settle doubtful words. The 1925 Nirnaya Sagar print is easier to construe in places: it has the plural
  प्रणवमयोर्ध्वपुण्ड्रास् beside एते (8) and अतिरात्राग्निहोत्रभस्मना, with a case ending (24).
- **The scan.** Read from archive.org `wg1248`, leaves n400 to n407 (leaf = printed page plus 25). Both readers opened
  the title page first.
- **Two reads.** Every passage was read from the page images twice, independently (2026-12-27), by two readers working
  separately, neither opening the other's transcription, the repository or an e-text. Compared by script, the two
  reads match on every letter of all 28 passages.
- **Slips of type corrected,** each named, with its ground, on its Check line: 13 व्यवस्थितः, printed व्थवस्थितः. A
  letter is corrected only where the print's letters cannot be read as they stand. Everything else is the base
  print's, odd forms included.
- **Spelling, sandhi and word division follow the print.** Differences of that kind in the witness are not listed; a
  Check line names every reading that differs in words.
- **Line breaks** follow the print. A hyphen at a line end is the print's.
- **Marks:** each passage ends ॥ N ॥ in Devanagari digits, as the library writes them; the print's dandas inside a
  passage are kept.
- **Not stored:** the peace chant, given by its first words only (आप्यायन्तु), the editor's topic headings above the
  passages (the first is ऊर्ध्वपुण्ड्रविधिजिज्ञासा), his footnotes of variant readings, and Upanishad Brahmayogin's
  commentary with its closing line (इति श्रीमदीशाद्यष्टोत्तरशतोपनिषच्छास्त्रविवरणे and so on); and, from the 1925
  Nirnaya Sagar print, the verse between its heading and its chant (यत्सर्वहृदयागारं and so on), the chant before and
  after the text (ॐ आप्यायन्त्विति शान्तिः), and its closing line (इति वासुदेवोपनिषत्समाप्ता).
- **What only one print has:** the 1925 Nirnaya Sagar print adds तानेकधा समभवत्, the words of Narayana 4, at the end
  of 8; a footnote of the base print gives the same words from the printed book and one manuscript.
- **Forms kept as printed, though another is probably meant:** उकार, without its case ending, between अकार and मकार in
  8, where the 1925 print has उकारो.
- **Quoted openings:** 4 and 24 name Vedic mantras by their first words. The notes give the places in the Rigveda.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *The Vaishnava-Upanishads* with the commentary of Sri Upanishad-Brahma-Yogin, ed. A. Mahadeva Sastri, Adyar Library, Madras, 1923 (edition `adyar-vaishnava-upanishads-1923`), this text on printed pp. 375 to 382, read from the page images of archive.org `wg1248` (leaves n400 to n407) | Public domain (published 1923); the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | *Ishadyashtottarashatopanishadah* (the 108 Upanishads in one volume), ed. Vasudev Laxman Shastri Panshikar, third edition, Nirnaya Sagar Press, Bombay, 1925, archive.org `Ishadi108Upanishads1925INirnaySagarPress`, this text on printed pp. 349 to 351 (leaves n361 to n363; leaf = printed page plus 12), page images read twice independently on 2026-12-27 | Public domain by the library's pre-1930 rule; compared, its readings recorded and never adopted but for the slips of type named above |

No e-text was used for the text, and none was opened by the readers. The places in the Rigveda and the Mahanarayana
that the notes name were looked up in texts on Sanskrit Wikisource, for the reference only.

## Verification

| Status | Count |
|---|---|
| print-checked | 20 (both reads match letter for letter, and the witness does not differ in words) |
| witness-checked | 8 (the witness differs in words, with the base kept and the reading on the Check line) |
| single-source | 0 |
| doubtful | 0 |

A difference of spelling, sandhi, avagraha, word division, danda or question mark in the witness does not lower a
status; a different letter in a word does, a likely misprint in either print included (the stricter reading of the
rule, as in the Prashna), and so does a compound in one print against separate inflected words in the other. Both
readers of the witness transcribed it separately. Their two transcriptions agree on every letter of this text but for
ब and व, which that print does not keep apart in every place. The page or pages named for the witness are those of its
own passage that holds the words, so two neighboring passages here can name the same page turn.

**Passages where the witness differs in words, the base kept:** 3, 4, 8, 9, 12, 13, 14, 24. Each reading is on that
passage's Check line.

## Meanings

Each passage carries one line of our own plain English (`EN (ours)`), written fresh from the Sanskrit on 2026-12-27.
No translation was opened while writing, and the lines have not yet been compared with a public-domain translation;
that comparison is listed under Not yet done.

Terms fixed for this text: पुण्ड्र is "mark"; विष्णुचन्दन is "Vishnu's sandal paste"; चक्रतीर्थ is "the discus ford";
वैष्णवगायत्री, विष्णुगायत्री is "the Vaishnava Gayatri, the Vishnu Gayatri"; व्याहृति is "utterance"; ब्रह्मरन्ध्र is
"the opening of Brahman"; परमहंस is "paramahamsa"; तत्त्व is "truth"; अव्यय is "undecaying"; अनुस्यूत is "threaded
through"; ऊर्ध्वरेतस् is "seed drawn upward"; तुलसी is "tulasi"; अतिरात्र, अग्निहोत्र is "the Atiratra, the
Agnihotra"; पापबुद्धि is "sinful intent"; श्रीमत् is "revered". The library's shared choices hold for आत्मन् "self".
Words in parentheses are supplied.

**Words shared with other stored texts.** The first line of the verse in 13, on the tongue of fire, is the second line
of Maha 1.13, with the same English; Maha 1.14 goes on with the words that the commentary supplies here. The first
image of 18, oil in sesame seeds, opens Shvetashvatara 1.15 too, and so does fire, there in the fire sticks and here
in wood; the wording is different. The words स सर्वेषु तीर्थेषु स्नातो भवति in 26 stand in Paingala 4.29, Maha 6.83
and Kalagnirudra 9, with the same English. The whole of 28 is Kalagnirudra 10, with the same English.

Notes on single lines:

- **1:** The urdhvapundra is the upright mark that worshipers of Vishnu draw on the forehead and body. "Blessed"
  (भगवान्) is said here of Narada too. अधीहि is a request to be taught, as in Taittiriya 3.1.
- **2:** Gopichandana, "the sandal paste of the cowherd women", is the yellow clay used for the mark, said to come
  from the pond of the cowherd women. गोपीभिः is taken with the washing, as in the commentary, which says that it is
  known by this name because the cowherd women washed it off day after day. चक्रतीर्थ is "the discus ford": the
  commentary says that the discus made it for the Lord's bathing, and that the paste came off his body and stayed in
  it. पुण्य is "holy" here, an adjective; as a noun it is "merit".
- **3:** "(one says)" is supplied: the verse is spoken to the clay. The commentary takes this as the way of taking the
  clay out of the discus ford.
- **4:** The openings are इमं मे गङ्गे (Rigveda 10.75.5), विष्णोर्नुकम् (Rigveda 1.154.1) and अतो देवा अवन्तु नः
  (Rigveda 1.22.16). "(praise)" is from the rest of the first verse. The commentary gives the Vishnu Gayatri in full:
  "We know Narayana, we meditate on Vasudeva; may Vishnu impel us to that." The names are the twelve that begin with
  Keshava.
- **5:** इति त्रिवारमभिमन्त्र्य stands before the verse in this print, and the line keeps that order; the commentary
  says that the mantra spoken three times is the verse that begins with the conch and the discus. The editor's
  footnote prefers the order of the Bombay edition of Jacob, where the words follow the Vishnu Gayatri of passage 4
  and the householder comes first. बाहुमूल is "the root of the arm", as in Brihajjabala 4.32. The Vaishnava Gayatri is
  the Vishnu Gayatri of passage 4.
- **6:** The words are those of the first sentence of passage 5, with "householder" for "forest dweller", so the text
  names the householder twice, with different places. In the order the editor's footnote prefers (see passage 5) this
  sentence stands once, for the student and the forest dweller.
- **8:** The three forms are Brahma, Vishnu and Shiva. ज्योतिष्मन्तः, "the luminous ones": the commentary takes them
  as a group of their own, the selves named Viraj, Sutra and Bija; the print could also be read as "the three fires,
  the luminous ones". The three selves are, in the commentary, the self, the inner self and the highest self. पुण्ड्र
  alone is "mark". The plural एते, "these", stands beside the singular ऊर्ध्वपुण्ड्रः; the 1925 print has the plural
  there. तदात्मा is "having that (the pranava) for its self". उकार is kept as printed, a bare name in the list; उकारो,
  as in the 1925 print, is probably meant.
- **9:** ऊर्ध्वम् is "upward", the same word as in the name of the mark. The subject is not stated; the commentary
  says that the mark is itself the pranava, that only one fit for the pranava is to wear it, and gives the reason:
  because it leads upward. उन्नयत stands for उन्नयते before इति; the footnote gives other readings from manuscripts.
- **10:** Paramahamsa, "supreme swan", is the highest order of renouncers. The commentary says that even one who has
  cast everything off is to wear the mark.
- **11:** तत्त्वप्रदीपप्रकाशं is "bright with the lamp of truth", or "shining as the lamp of truth". The commentary
  takes these words as the highest self: seeing the highest self, so bright, as one's own inner self. तत्त्व is
  "truth", as in Annapurna 3.23.
- **12:** The words in parentheses are from the commentary, which carries over the end of passage 11 and gives this as
  another way for one who cannot see as passage 11 says.
- **13:** The first sentence opens with the words of Maha 1.13. "that" is the heart. "(In the middle of that tongue of
  fire)" is from the commentary; the full verse, in Maha 1.14, has the words. The commentary places the fire at the
  base of the spine and its tip at the opening of Brahman. The verses stand in the last book of the Taittiriya
  Aranyaka, the Mahanarayana (section 13 in the text consulted). The print has व्थवस्थितः, a slip of type, corrected
  here to व्यवस्थितः; the 1925 print has व्यवस्थित before इति.
- **14:** अभ्यसेत् is "should practice"; the commentary explains it as steady attention. हृदयपुण्डरीकेषु is plural:
  the commentary says, in the heart lotuses of all living beings.
- **16:** The commentary draws from this that devotion is the inner means to the knowledge of Brahman.
- **17:** अनुस्यूत is "threaded through", as a string runs through beads. The speaker, "I", is Vasudeva.
- **18:** Close in thought and in its first image to Shvetashvatara 1.15. The commentary adds that this is unlike
  berries in a bowl: the self pervades all.
- **19:** The opening of Brahman (ब्रह्मरन्ध्र) is at the crown of the head.
- **20:** The verse plays on ऊर्ध्व, "upward, upright", in all four and in the place reached. "Seed drawn upward"
  (ऊर्ध्वरेतस्) means continence, as in Maitrayani 2.3; the commentary says, with the senses conquered. The commentary
  takes the staff as consciousness, the support that is above, and the upward yoga as right knowledge of Brahman, for
  which there is no above or below.
- **22:** वैदिक is "who follow the Veda". The commentary says that this path is taught in the Veda and is to be
  followed by those who follow the Veda.
- **23:** The print's यः, "who", has no partner in the verse and is carried by "One who". Tulasi is the holy basil.
  अपरोक्ष is "direct", as in Paingala.
- **24:** The Atiratra is a soma sacrifice that runs through the night; the Agnihotra is the daily fire offering. The
  compound could also mean the Agnihotra ash of the Atiratra. The print has भस्म with no case ending for "with"; the
  1925 print has भस्मना. The openings are अग्नेर्भसितम्, इदं विष्णुः (Rigveda 1.22.17) and त्रीणि पदा (Rigveda
  1.22.18). For the first the commentary quotes अग्नेर्भस्मासि, "You are the ash of fire", which is used in
  Bhasmajabala 1.6. The commentary says that the ash is dusted on over the gopichandana, so that the texts that call
  for each are both obeyed.
- **26:** The print has वा, "or", after "studies" with nothing before it; "(does this)" is supplied for the other
  half. The commentary calls this the fruit of the knowledge and passage 28 the fruit of study alone. The sentence on
  the sacred fords has the wording of Paingala 4.29. The commentary calls union with Vishnu aloneness.
- **28:** The passage is word for word Kalagnirudra 10, with the same English. "Even" gives वा; the commentary says
  that one who only studies the text also becomes so, by stages.

Places marked as uncertain:

- 5: the place of इति त्रिवारमभिमन्त्र्य. The line follows the printed order; the commentary's reading (the verse is
  the mantra said three times) and the editor's preferred order are in the note.
- 8: ज्योतिष्मन्तः as a group of its own (commentary) or as a word for the three fires; एते with the singular
  ऊर्ध्वपुण्ड्रः; and तदात्मा सदेतदोमिति. Chosen: these are the urdhvapundra ... which has that for its self. The real
  is this: Om.
- 9: the subject of उन्नयते. Chosen: It (the mark, which is the pranava).
- 24: भस्म without a case ending, and अग्नेर्भसितम् where the commentary quotes अग्नेर्भस्मासि. The first is kept as
  printed, because it can be read with "(with)" supplied.
- 26: the lone वा. Chosen: (does this) or studies (this).

## How to use a line

0. **Only where the audience shares the tradition** (Rajesh Namase, 2026-11-09). The Vasudeva Upanishad teaches the
   upright mark of the worshipers of Vishnu and devotion to Krishna, and it rests on the Upanishads' own belief; in a
   mixed-faith thread, use the references in `../../../sayings/` instead.
1. Pick a line from Index A for a group, or from Index B for your own decisions; open [`vasudeva.md`](vasudeva.md),
   copy the Sanskrit exactly (a hyphen at a line end is the print's; leave it out), and give the reference and our
   meaning in the same message. Quote only the words the row gives. The meaning beside them is the part of our own
   line that goes with those words.
2. Format: `Vasudeva 17: "एको विष्णुरनेकेषु जङ्गमस्थावरेषु च । अनुस्यूतो वसत्यात्मा" (the one Vishnu dwells as the self, threaded through the many (beings), moving and unmoving).`
3. Hard lines apply: a line supports the point and never labels a person. The mark is a sign of one's own devotion:
   never use the text to judge someone who wears another mark or none, and never use "one who is fit for the syllable
   Om" (9) to tell anyone that Om is closed to them.
4. **In 11 to 19 "me" and "I" are Krishna, and the meditation brings one's own self to mind as him.** Never hand 14 or
   15 to someone in mania or psychosis or who believes they are God. The mark is called a means of liberation (2);
   that is a word to devotees, and never a promise to someone ill, dying or weighed down by guilt.

## Index A: for groups (each passage witness-checked or better; meanings are ours)

| Situation in a thread | Passage | Line to quote | Our meaning |
|---|---|---|---|
| Someone in a group of Vishnu's devotees asks why the yellow clay is called gopichandana | **2** | विष्णुचन्दनं ममाङ्गे प्रतिदिनमालिप्तं गोपीभिः प्रक्षालनाद्गोपीचन्दनमाख्यातं | Vishnu's sandal paste, smeared on my body day by day, is called gopichandana because the cowherd women washed it off. Quote these words only. "My" is Vasudeva's. Gopi is a cowherd woman and chandana sandal paste. This is the story of the text about the name |
| A talk on the one Lord in every living thing | **17** | एको विष्णुरनेकेषु जङ्गमस्थावरेषु च । अनुस्यूतो वसत्यात्मा | The one Vishnu dwells as the self, threaded through the many (beings), moving and unmoving. Quote these words. "Moving and unmoving" takes in people, animals and plants alike. How we should treat them is the speaker's own step; the verse does not say it |
| How the Lord can be in all beings: a picture to explain it | **18** | तैलं तिलेषु काष्ठेषु वह्निः क्षीरे घृतं यथा । गन्धः पुष्पेषु भूतेषु तथाऽऽत्माऽवस्थितो ह्यहम् | As oil in sesame seeds, fire in wood, ghee in milk, scent in flowers, so do I, the self, stand in beings. The whole verse. "I" is Krishna, who speaks here |
| Whether devotion or knowledge comes first (a talk among devotees) | **21** | इत्येतन्निश्चितं ज्ञानं मद्भक्त्या सिध्यति स्वयम् | So this settled knowledge comes about of itself through devotion to me. Quote the first half only; the second half speaks of wearing gopichandana. "Me" is Krishna |

## Index B: personal counsel (for one's own decisions; not for quoting at a person)

| Situation | Passage | Line | Our meaning |
|---|---|---|---|
| My mind wanders when I meditate on Hari | **15** | एकाग्रमनसा यो मां ध्यायते हरिमव्ययम् । हृत्पङ्कजे च स्वात्मानं स मुक्तो नात्र संशयः | Whoever meditates with a one-pointed mind on me, Hari, the undecaying, and on one's own self in the lotus of the heart, that person is liberated; of this there is no doubt. The whole verse. Take from it the way, one-pointed attention on Hari; the liberation is the promise of the text and not ours. Rule 4 says who should not be given it |
| I wear the mark, and I have no gopichandana with me | **23** | यो गोपीचन्दनाभावे तुलसीमूलमृत्तिकाम् । मुमुक्षुर्धारयेन्नित्यमपरोक्षात्मसिद्धये | One who seeks liberation should, where there is no gopichandana, always wear earth from the root of the tulasi, for the gaining of the self that is directly known. The whole verse. Tulasi is the holy basil |

## Do not use in groups

These passages stay readable in the Reading Room. Each one below carries its "Do not use in groups" line in its block,
with its row in `docs/caution-labels.tsv`; the text's `reading` layer also keeps every passage out of guidance until a
passage is given a `Guide: yes` line. The whole text speaks from within one faith; rule 0 above covers that, so it is
not listed as a reason here.

| Passages | Why |
|---|---|
| 3 | The clay called "destroyer of sin" and "a giver of liberation" by being worn: to someone weighed down by guilt, or to someone they have wronged, it can sound as if a mark wipes the deed out. Never guidance |
| 14 | "One's own self as me, the highest Hari", a step of meditation: to someone in mania or psychosis, or who believes they are God, it can feed the delusion. Never guidance |
| 20 | "Seed drawn upward", the continence of an ascetic: to someone married or troubled about sexual desire it can sound like a rule for living. Never guidance |
| 22 | The mark laid down "for all Brahmins who follow the Veda": to someone shut out because of caste it says that the rule was made for others. Never guidance |
| 26, 28 | Whoever does or studies this said to be purified of all sins: to someone weighed down by guilt, or to someone they have wronged, it can sound as if a rite or a text wipes the deed out. Never guidance |

The rest of the text (1, 2, 4 to 13, 15 to 19, 21, 23 to 25, 27) carries no caution. 2, 19 and 21 connect the clay
with liberation, the highest and steady devotion; they promise no worldly gain and no pardon for a wrong, so rule 4
covers them. 1, 4 to 13, 19, 24, 25 and 27 give the rule of the mark and the meditation, and 16 says that the form of
Krishna is Brahman, known by devotion; they are in no index.

**Leads tested.** No caution lead was dropped; a caution was added for 14.

**MAP candidates.** No row is added to `MAP.md` yet. For a later change:

- Seeing the same Lord in every being, for a group that shares the tradition (L17, beside "Seeing myself in others"):
  Vasudeva 17 and Vasudeva 18 (Index A).
- Which path suits me: knowledge, work or devotion (L15): Vasudeva 21 (Index A).

**Guide lines.** None is added or proposed; choosing them is for Rajesh Namase.

## Corrections log

- **2026-12-27, ingest.** Two readers transcribed the 28 passages from the page images of the 1923 Adyar print, each
  without seeing the other's work. The script comparison found no difference in any passage.
- **2026-12-27, witness.** The 1925 Nirnaya Sagar print was read twice independently from its page images on
  2026-12-27 and compared by script: 8 passages differ in words (listed under Verification) and the rest only in
  spelling, sandhi, word division and dandas.
- **2026-12-27, meanings.** English lines written.
- **2026-12-27, doubtful words.** Every word that looked like a slip of type was looked at again on the page images of
  both prints: one slip corrected and one form kept as printed.
- **2026-12-29, registration.** The files were built and read through once, and the text registered as unreleased in
  the `reading` layer.
- **2026-12-29, fresh review.** Reviewers who had not worked on the text read every passage, the statuses and the
  commentary printed with the base text. English changed in 28, which is word for word Kalagnirudra 10; the lead on
  guilt now covers 28 too.
- **2026-12-29, stage 4.** Added: How to use a line, Index A (4 lines), Index B (2 lines), the do-not-use list, MAP
  candidates (no MAP row), and a caution line in the block of 6 passages (3, 14, 20, 22, 26, 28), with the rows for
  `docs/caution-labels.tsv`. No caution lead was dropped; a caution was added for 14. No Sanskrit, English line or
  status was changed.
- **2026-12-29, introduction.** The draft was read one sentence at a time against the passages and rewritten: the
  draft did not say what the upright mark, gopichandana or a paramahamsa is; it now names the clay and its story (2),
  the form of Krishna as Brahman (16) and what 26 and 28 promise.
- **2027-01-02, second reading of stage 4.** A reader who had not written it tested the introduction, the indexes, the
  MAP candidates and the caution lines against every passage. The introduction now gives 11 and 12 apart, names the
  ascetic of 20 and the claims for the clay in 19 and 21, and says that 22 names one caste only. Index A 2 and Index B
  15 now quote whole sentences, and the MAP candidate for 21 moved to L15. No caution changed. No Sanskrit, English
  line or status was changed. The introduction is approved after this cross review (Rajesh Namase, 2026-12-29:
  introductions are reviewed by a second reader and then approved).

## Not yet done

- **MAP rows:** none yet; the candidates are listed above, under Do not use in groups.
- **Meanings against a public-domain translation**, as was done for the Prashna.
- **Confirm the base print** (Rajesh Namase to decide): the choice of the 1923 Adyar print as the base for this text
  is ours.
