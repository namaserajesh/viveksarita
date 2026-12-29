# Vasudeva Upanishad: the whole text

The *Vasudeva Upanishad*: 28 numbered passages, prose with verses set among it (3, 5 and 13 to 23), in one file,
[`vasudeva.md`](vasudeva.md).

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-29 from page images read on 2026-12-27, on the
instruction to add every Upanishad to the reading section (Rajesh Namase, 2026-12-22, GitHub issue #114). The base is
the 1923 Adyar print; that choice is ours, made for this text (see Edition and conventions), and is not yet confirmed.
Stage 3 (meanings) done 2026-12-27: every passage has our one-line English (see Meanings below). Stage 4 (indexes, MAP
rows, caution lines) is not done. Stage 5 (a fresh-context review) done 2026-12-29. The introduction below is a draft.
The text is registered in `docs/texts.json` with `released: false`.

**Name.** Both prints head the text वासुदेवोपनिषत्, and that is the registry's Devanagari title, which the English
title follows: Vasudeva is Krishna, who answers Narada's question. The 1925 Nirnaya Sagar print adds ॥ ५९ ॥, its
number in that book, and closes the text इति वासुदेवोपनिषत्समाप्ता. The base print has no closing line that names the
text; its commentary counts it as the 56th of the 108.

**Layer.** Registered in the `reading` layer, so no passage is offered as guidance until a passage is chosen for the
Guide with a `Guide: yes` line.

## Introduction (DRAFT, not yet approved)

> Narada asks for the rule of the upright mark (1), and Vasudeva tells of gopichandana and how it is taken up and worn
> (2 to 4), by student, householder, forest dweller and ascetic (5 to 7). The mark is explained through sets of three
> and Om (8, 9). A paramahamsa may wear a single mark (10). Then comes meditation: the flame in the heart and the
> highest self in it (11 to 15), the one Vishnu in all beings as oil is in sesame (17, 18). Devotion brings the
> knowledge (16, 21). Tulasi earth may stand in for the clay, and ash is added (23, 24). The fruits close the text (26
> to 28).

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

## Not yet done

- **Stage 4:** Index A, Index B, the do-not-use list, MAP rows and caution lines. Caution leads from the translator
  and the fresh review, for whoever writes that list:
  - **3:** Never quote to someone weighed down by guilt, or to someone they have wronged, as a promise that wearing a
    mark wipes the deed out: it makes light of the harm and of making it good.
  - **20:** Never quote to a married person, or to someone troubled about sexual desire, as a rule for living: it
    describes an ascetic.
  - **22:** Never quote to someone who has been shut out, or told they rank lower, because of caste: it lays the mark
    down for Brahmins.
  - **26, 28:** Never quote to someone weighed down by guilt, or to someone they have wronged, as a promise that a
    rite or a text wipes the deed out: it makes light of the harm and of making it good.
- **Meanings against a public-domain translation**, as was done for the Prashna.
- **Confirm the base print** (Rajesh Namase to decide): the choice of the 1923 Adyar print as the base for this text
  is ours.
