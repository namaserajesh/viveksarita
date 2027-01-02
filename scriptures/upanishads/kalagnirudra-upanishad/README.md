# Kalagnirudra Upanishad: the whole text

The *Kalagnirudra Upanishad*: 10 numbered passages, all in prose, in one file, [`kalagnirudra.md`](kalagnirudra.md).

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-27 from page images read on 2026-12-24, on the
instruction to add every Upanishad to the reading section (Rajesh Namase, 2026-12-22, GitHub issue #114). The base is
the 1925 Adyar print; that choice is ours, made for this text (see Edition and conventions), and is
confirmed (Rajesh Namase, 2027-01-02).
Stage 3 (meanings) done 2026-12-27: every passage has our one-line English (see Meanings below). Stage 4 (indexes and
caution lines) done 2026-12-29; no MAP row is added, and MAP candidates are listed below. Stage 5 (a fresh-context
review) done 2026-12-27. The introduction below is approved after cross review (see the Corrections log). The text is
registered in `docs/texts.json` with `released: false`.

**Name.** Both prints head the text कालाग्निरुद्रोपनिषत्, so that is the registry's Devanagari title. The 1925 Nirnaya
Sagar print adds ॥ ३० ॥, its number in that book, repeats that number after the last sentence, and closes the text इति
कालाग्निरुद्रोपनिषत्समाप्ता. The base print has no closing line that names the text, which ends with the words
सत्यमित्युपनिषत् in 10; the closing line of its commentary, कालाग्निरुद्रोपनिषद्विवरणं सम्पूर्णम्, counts the text as
the 28th of the 108. The text names itself in its first words, अथ कालाग्निरुद्रोपनिषत्. Kalagnirudra (कालाग्निरुद्र),
Rudra as the fire of time, is the one who teaches in it.

**Layer.** Registered in the `reading` layer, so no passage is offered as guidance until a passage is chosen for the
Guide with a `Guide: yes` line.

## Introduction (approved after cross review; Rajesh Namase, 2026-12-29)

> The Kalagnirudra Upanishad is a short text that gives the rule of the tripundra, the three lines of ash that
> worshipers of Shiva draw across the forehead and body (2, 3). It opens by naming its seer, the Samvartaka fire (the
> fire that ends the world), its meter and its deity, and says that it is repeated to please the revered Kalagnirudra,
> whose name means Rudra, that is Shiva, as the fire of time (1). Sanatkumara asks him for the rule and what it means:
> which substance, how large a place, what measure, which lines, which mantras (sacred words), what power, which deity,
> who the doer is, and what fruit (2). The substance is ash that comes from fire (3). One takes it up with mantras, says
> over it that fire, air, space, water and earth are ash, lifts it out with a mantra that asks for no harm to our child
> or offspring, mixes it with water and draws three lines across on the head, the forehead, the chest and the shoulders
> (3). This is called the vow of Shambhu, a name of Shiva, and one who longs for liberation is told to practice it so as
> not to be born again (3). Sanatkumara asks for the measure (4), and the lines are said to reach from the eyes and the
> middle of the brows up to the forehead and the head (5).
>
> Each line then gets a meaning. The first is the sound a of the syllable Om, one's own self and the power of action
> (6); the second is the sound u, the inner self and the power of will (7); the third is the sound m, the highest self
> and the power of knowledge (8). The text says that whoever knows this and wears the lines, whether student,
> householder, forest dweller or ascetic, is purified of great and lesser sins, has bathed in all the sacred fords, has
> studied all the Vedas (the oldest sacred collections), has known all the gods, enjoys all enjoyments, and after death
> goes to union with Shiva and does not return (9). It says the same of one who only studies the text (10). These
> promises are not true: ash purifies no one of a sin, wipes away no wrong done to anyone, brings no gain, takes the
> place of no study, and settles nothing about what follows death.

## Numbering

By passage number (`Kalagnirudra 3`). The base print (Adyar, 1925) numbers its passages in one row from 1 to 10, and
no number is missing or doubled. The 1925 Nirnaya Sagar print has no passage numbers. It sets a double danda only
after our 1, 3, 9 and 10, so that our 2 and 3 are one piece there and our 4 to 9 another; the ॥ ३० ॥ at its end is the
number of the text in the book. Our 4 and 5 are one sentence there, the question and the answer together.

## Edition and conventions

- **Base:** the text as printed in the 1925 Adyar print (below), the Upanishad's text set in larger type above the
  commentary, printed pp. 39 to 44. It is chosen as the base because it divides the text into ten numbered passages,
  while the 1925 Nirnaya Sagar print has no numbers, and because its text is whole and the two reads of it agree on
  every letter. The Nirnaya Sagar print is the fuller one in 6 to 8, where it gives each line a world, as Jabali 21
  does; its readings are on the Check lines.
- **The scan.** Read from archive.org `dli.ernet.496565`, leaves n56 to n61 (leaf = printed page plus 17). Both
  readers opened the title page first.
- **Two reads.** Every passage was read from the page images twice, independently (2026-12-24), by two readers working
  separately, neither opening the other's transcription, the repository or an e-text. Compared by script, the two
  reads match on every letter of all 10 passages.
- **A third reading, letters only** (2027-01-02). A fresh reader copied all 10 passages again, told to write the
  misprints too, and a script compared every letter with the stored text. Every passage was read. This reading was
  made from enlarged page images of a second scan of the same print, archive.org `in.ernet.dli.2015.345350` (leaf =
  printed page plus 24), not of the scan named under Base, whose server could not be reached that day. Where the
  reading differed from the stored text, or a letter was worn, another fresh reader looked at the page again without
  being told which reading is stored. No letter changed. The round mark over सामवेदस् in 8 is a loose spot,
  which stands at the same place on many leaves of the scan.
- **No mark is supplied and no letter corrected.** The stored text is the base print's throughout.
- **Spelling, sandhi and word division follow the print.** Differences of that kind in the witness are not listed; a
  Check line names every reading that differs in words.
- **Line breaks** follow the print. A hyphen at a line end is the print's.
- **Marks:** each passage ends ॥ N ॥ in Devanagari digits, as the library writes them; the print's dandas inside a
  passage are kept.
- **Not stored:** the peace chant, given by its first words only (सह नाववतु, closed by इति शान्तिः), the editor's
  topic headings above the passages (the first is कालाग्निरुद्रोपनिषन्मन्त्रस्य ऋष्यादि), the footnotes of variant
  readings, Upanishad Brahmayogin's commentary with its closing line (इति श्रीमदीशाद्यष्टोत्तरशतोपनिषच्छास्त्रविवरणे
  and so on) and, from the 1925 Nirnaya Sagar print, the verse between its heading and its chant (ब्रह्मज्ञानोपायतया
  यद्विभूतिः प्रकीर्तिता and so on), the ॐ before the text, the peace chant before and after it (ॐ सह नाववत्विति
  शान्तिः) and its closing line (इति कालाग्निरुद्रोपनिषत्समाप्ता).
- **Places where the two prints part in sense:** in 1 the use is in repetition (जपे विनियोगः) here, and in the wearing
  of the three lines of ash (भस्मत्रिपुण्ड्रधारणे विनियोगः) in the 1925 Nirnaya Sagar print. In 3 the vow is declared
  in all the Vedas (सर्वेषु वेदेषु) here, and among all the gods (सर्वेषु देवेषु) there. The stored text has the words
  of the base print.
- **What only one print has:** no passage is missing from either. In 3 the base print alone has खमिति भस्म ("space is
  ash") and names two mantras by more of their words (मानस्तोके तनय इति, त्रियायुषं जमदग्नेरिति); the Nirnaya Sagar
  print alone has व्योमेति भस्म ("the sky is ash"). In 6, 7 and 8 the Nirnaya Sagar print alone has the worlds:
  भूर्लोकः, अन्तरिक्षम् and द्यौर्लोकः.
- **Footnote readings of the base print that matter:** two sources (मु, क) have भूर्लोकः in 6, and one (मु) has
  अन्तरिक्षम् in 7 and द्यौर्लोकः in 8, as the Nirnaya Sagar print has. In 3 one source (क) has गोमयं before भस्म,
  which makes it the ash of cow dung. In 1 two (मु, उ) have निषदः for निषत्, again as in the Nirnaya Sagar print.
- **Odd forms, kept as printed:** आमूर्ध्नोर् in 5, a dual, in both prints; स सर्वान् देवान् ज्ञातो भवति in 9, with an
  accusative beside ज्ञातो, in both prints; and त्रियायुषं in 3, with the fuller first syllable, beside त्र्यम्बकैः,
  in both prints. In 2 का रेखाः sets a singular beside a plural; the Nirnaya Sagar print and the commentary have का
  रेखा.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *The Saiva Upanishads* with the commentary of Sri Upanishad Brahmayogin, ed. A. Mahadeva Sastri, Adyar Library, Madras, 1925 (edition `adyar-saiva-upanishads-1925`), this text on printed pp. 39 to 44, read from the page images of archive.org `dli.ernet.496565` (leaves n56 to n61) | Public domain (published 1925); the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | *Ishadyashtottarashatopanishadah* (the 108 Upanishads in one volume), ed. Vasudev Laxman Shastri Panshikar, third edition, Nirnaya Sagar Press, Bombay, 1925, archive.org `Ishadi108Upanishads1925INirnaySagarPress`, this text on printed pp. 200 and 201 (leaves n212 and n213; leaf = printed page plus 12), page images read twice independently on 2026-12-24 | Public domain by the library's pre-1930 rule; compared, its readings recorded and never adopted |

No e-text was used for the text, and none was opened by the readers.

## Verification

| Status | Count |
|---|---|
| print-checked | 1 (both reads match letter for letter, and the witness does not differ in words) |
| witness-checked | 9 (the witness differs in words, with the base kept and the reading on the Check line) |
| single-source | 0 |
| doubtful | 0 |

A difference of spelling, sandhi, avagraha, word division, danda or question mark in the witness does not lower a
status; a different letter in a word does, a likely misprint in either print included (the stricter reading of the
rule, as in the Prashna), and so does a compound in one print against separate inflected words in the other. Both
readers of the witness transcribed it separately. Their two transcriptions agree on every letter of this text but for
ब and व, which that print does not keep apart in every place. The page or pages named for the witness are those of its
own passage that holds the words, so two neighboring passages here can name the same page turn.

**Passages where the witness differs in words, the base kept:** 1, 2, 3, 4, 5, 6, 7, 8, 9. Each reading is on that
passage's Check line.

## Meanings

Each passage carries one line of our own plain English (`EN (ours)`), written fresh from the Sanskrit on 2026-12-27.
No translation was opened while writing, and the lines have not yet been compared with a public-domain translation;
that comparison is listed under Not yet done.

Terms fixed for this text: तत्त्व is "reality"; श्री (before a name) is "the revered"; अकार, उकार, मकार is "the sound
a, the sound u, the sound m"; स्वात्मन्, अन्तरात्मन्, परमात्मन् is "one's own self, the inner self, the highest self";
शाम्भव (व्रत) is "(the vow) of Shambhu"; वेदवादिन् is "those who speak the Veda"; मुमुक्षु is "one who longs for
liberation"; कर्तृ is "doer"; महापातक, उपपातक is "great sin, lesser sin"; अनुष्टुप् is "Anushtubh". The library's
shared choices hold for आत्मन् "self", ब्रह्म "Brahman". Words in parentheses are supplied.

**Words shared with other stored texts.** The text has much in common with the Jabali. In 3 the words from तिस्रो
रेखाः प्रकुर्वीत to वेदवादिभिरुक्तं भवति also stand in Jabali 19, with the same English for the sentence on the vow of
Shambhu ("declared in all the Vedas by those who speak the Veda"); the rest of 3 is longer here. 5 is the second
sentence of Jabali 20 but for आमूर्ध्नोर् ("up to the head"), which is not there; the English is otherwise the same. 6
to 8 are Jabali 21 but for two things: that text gives each line a world as well, and its deities are the god
Prajapati, the god Vishnu and Mahadeva, where they are Maheshvara, Sadashiva and Mahadeva here. The English is the
same where the words are. 9 has nearly all the clauses of Jabali 22, in another order, with देवान् ज्ञातो ("known all
the gods") for देवान् ध्यातो ("meditated on all the gods"); the clauses on enjoyments and on union with Shiva are only
here. The clause स सर्वेषु तीर्थेषु स्नातो भवति in 9 also stands in Atharvashiras 68, Paingala 4.29 and Maha 6.83,
with the same English. The words न स पुनरावर्तते, said twice at the end of 9, also stand twice in Jabali 22, Sharabha
39, Brihajjabala 7.4 and 7.14 and Bhasmajabala 2.25 and in Niralamba 40, with the same English, "does not return
again". The opening of 2, अथ कालाग्निरुद्रं भगवन्तं सनत्कुमारः पप्रच्छ, also opens Rudrakshajabala 46 and Brihajjabala
7.15; the English is the same. The words जपे विनियोगः at the end of 1 also stand in Surya 1 and Shukarahasya 23, 25
and 27, with the same word, "repetition". Elsewhere in this group जप is "murmuring".

Notes on single lines:

- **1:** Samvartaka (संवर्तक) is the fire that ends the world. कालाग्निरुद्र, Kalagnirudra, is Rudra as the fire of
  time. श्री before a name is "the revered". जप is "repetition" in this formula of use, as in Surya 1; it is
  "murmuring" in 9. The 1925 Nirnaya Sagar print gives the use as the wearing of the tripundra of ash.
- **2:** त्रिपुण्ड्र, the tripundra, is the three lines of ash drawn across the forehead and body. सतत्त्वम् is
  "together with its reality" (तत्त्व), what the rule really is. The questions are paired as question word and noun:
  कियत् स्थानम्, कति प्रमाणम्. शक्ति is "power" here, since the answers in 6 to 8 are the powers of action, will and
  knowledge.
- **3:** The mantras are named by their opening words: मानस्तोके तनये and मा नो महान्तम् (Rigveda 1.114.8 and
  1.114.7), त्रियायुषं जमदग्नेः, and त्र्यम्बकम् (Rigveda 7.59.12). The five Brahman mantras are Sadyojata, Vamadeva,
  Aghora, Tatpurusha and Ishana. "One should" stands first in English and governs the gerunds; the Sanskrit has one
  finite verb, प्रकुर्वीत, "should draw". आग्नेय is "that comes from fire"; it can also be "belonging to Agni". The
  1925 Nirnaya Sagar print lacks "space is ash" here and adds "the sky is ash" after earth; it also has "among all the
  gods" (देवेषु) for "in all the Vedas". The commentary takes "the three powers" as the mantras of Durga, Lakshmi and
  Sarasvati, or as the powers of action, knowledge and will, and uses all the mantras for the three lines together.
- **5:** The prefix आ- with an ablative can mean "from" or "as far as". The line follows the commentary printed with
  the text, which draws the lines from the eyes and brows up to the forehead and the head (चक्षुर्भ्रूयुगमारभ्य
  ललाटमस्तकपर्यन्तं). The dual मूर्ध्नोः, "of the two heads", is odd and is translated as "the head", perhaps its two
  sides. भ्रुवोर्मध्यतः is "the middle of the brows".
- **6:** "Its" is of the tripundra. The sounds a, u and m of 6 to 8 are those of the syllable Om. स्वात्मन् is "one's
  own self", अन्तरात्मन् "the inner self" (7), परमात्मन् "the highest self" (8). The 1925 Nirnaya Sagar print adds a
  world to each line: the earth here, the space between in 7, the world of heaven in 8, as Jabali 21 also has. Rajas
  is the quality of stir.
- **7:** Sattva is the quality of clarity.
- **8:** Tamas is the quality of darkness.
- **9:** विद्वान् is "knowing (this)"; it can also be "a wise person". ज्ञातो with the accusative is taken as active,
  "one who has known". The list is close to Jabali 22, which has another order, "meditated on" for "known", and no
  word on enjoyments or on union with Shiva.
- **10:** वा is carried by "even": to study the text is set beside carrying out the rule. ओं सत्यम् has no verb; it
  could also be read "Om is the truth".

Places marked as uncertain:

- 5: आ- with ablative or locative-genitive forms may give the limit "as far as" or the start "from", and मूर्ध्नोः is
  an odd dual; both senses are used here, with the commentary. "As far as" in all four places is also possible.

## How to use a line

0. **Only where the audience shares the tradition** (Rajesh Namase, 2026-11-09). The Kalagnirudra Upanishad teaches
   the wearing of the tripundra, the three lines of ash of the worshipers of Shiva, and it rests on the Upanishads'
   own belief; in a mixed-faith thread, use the references in `../../../sayings/` instead.
1. Pick a line from Index A for a group, or from Index B for your own decisions; open
   [`kalagnirudra.md`](kalagnirudra.md), copy the Sanskrit exactly (a hyphen at a line end is the print's; leave it
   out), and give the reference and our meaning in the same message. Quote only the words the row gives. The meaning
   beside them is the part of our own line that goes with those words.
2. Format: `Kalagnirudra 6: "याऽस्य प्रथमा रेखा सा गार्हपत्यश्चाकारो रजः स्वात्मा क्रियाशक्तिर्ऋग्वेदः प्रातःसवनं महेश्वरो देवतेति" (Its first line is the Garhapatya fire, the sound a, rajas, one's own self, the power of action, the Rigveda, the morning pressing, and Maheshvara is its deity).`
3. Hard lines apply: a line supports the point and never labels a person. The lines of ash are the sign of one
   tradition; never use the text to tell anyone that they must wear them, or to rank them over the mark of another
   tradition.
4. **The ash is a sign, not a cure and not a cleansing of guilt.** Never put ash on a wound or give it to eat, and
   never use ash that may still be hot. Never hand 3, 9 or 10 to someone ill, dying or bereaved, or to someone who did
   or suffered a wrong, as if a mark on the skin settled it.

## Index A: for groups (each passage witness-checked or better; meanings are ours)

| Situation in a thread | Passage | Line to quote | Our meaning |
|---|---|---|---|
| Someone asks what the first of the three lines of ash stands for (a group that shares the tradition) | **6** | याऽस्य प्रथमा रेखा सा गार्हपत्यश्चाकारो रजः स्वात्मा क्रियाशक्तिर्ऋग्वेदः प्रातःसवनं महेश्वरो देवतेति | Its first line is the Garhapatya fire, the sound a, rajas, one's own self, the power of action, the Rigveda, the morning pressing, and Maheshvara is its deity. The whole passage. "Its" is of the tripundra; the Garhapatya is the fire of the house, and rajas the quality of stir |
| The same question, of the second line | **7** | याऽस्य द्वितीया रेखा सा दक्षिणाग्निरुकारः सत्त्वमन्तरात्मा चेच्छाशक्तिर्यजुर्वेदो माध्यंदिनं सवनं सदाशिवो देवतेति | Its second line is the southern fire, the sound u, sattva, the inner self, the power of will, the Yajurveda, the midday pressing, and Sadashiva is its deity. The whole passage. Sattva is the quality of clarity |
| The same question, of the third line | **8** | याऽस्य तृतीया रेखा साऽऽहवनीयो मकारस्तमः परमात्मा ज्ञानशक्तिः सामवेदस्तृतीयसवनं महादेवो देवतेति | Its third line is the Ahavaniya fire, the sound m, tamas, the highest self, the power of knowledge, the Samaveda, the third pressing, and Mahadeva is its deity. The whole passage. Tamas is the quality of darkness, set here beside the highest self; it is no word against anyone |

## Index B: personal counsel (for one's own decisions; not for quoting at a person)

| Situation | Passage | Line | Our meaning |
|---|---|---|---|
| I wear a sign of my tradition out of habit and want to know what it means | **2** | अधीहि भगवंस्त्रिपुण्ड्रविधिं सतत्त्वं | Teach (me), Blessed one, the rule of the tripundra together with its reality. Quote these words only. "Together with its reality" is the point: Sanatkumara asks for the meaning along with the rule |

## Do not use in groups

These passages stay readable in the Reading Room. Each one below carries its "Do not use in groups" line in its block,
with its row in `docs/caution-labels.tsv`; the text's `reading` layer also keeps every passage out of guidance until a
passage is given a `Guide: yes` line. The whole text speaks from within one faith; rule 0 above covers that, so it is
not listed as a reason here. The table is made from the caution lines in the verse file by a script, so the two agree.

| Passages | Why |
|---|---|
| 3 | Tells one who longs for liberation to wear the ash "so as not to be born again": to someone ill, dying or bereaved it reads as a promise about what follows death, and no mark on the skin can give that. It also names a mantra that begins "Do not (harm) us in our child": to someone who has lost a child it can sound as if the right rite would have kept the child safe, which is not true. Never guidance |
| 9 | Says that one who wears the three lines of ash "becomes purified of great sins and lesser sins", "enjoys all enjoyments" and after death "goes to union with Shiva": to someone who did or suffered a grave wrong it can sound as if ash wiped the deed out, and to someone in need, dying or bereaved it raises a false hope. None of this is promised by us, and a wrong still has to be made good. Never guidance |
| 10 | Says that whoever only studies this text "becomes just so", with all that passage 9 promises, freedom from great sins and union with Shiva after death: to someone who did or suffered a wrong, or who is dying or bereaved, it is a false comfort. It is not promised by us. Never guidance |

The rest of the text (1, 2, 4 to 8) carries no caution. Of it, 6 to 8 are in Index A and 2 in Index B. 1 names the
seer, meter and deity, 4 is a question and 5 gives the length of the lines; they are in no index.

**Leads tested.** Both caution leads held (3 and 9). One caution was added: 10, which gives the promises of 9 to
anyone who studies the text.

**MAP candidates.** No row is added to `MAP.md` yet. For a later change:

- The meaning of a sign or rite that I keep out of habit: Kalagnirudra 2 (Index B).

**Guide lines.** None is added or proposed; choosing them is for Rajesh Namase.

## Corrections log

- **2027-01-02, letters read a third time.** All 10 passages were copied again by a fresh reader from a second scan of
  the print and compared by script (see Edition and conventions). No letter, English line or status changed.
- **2026-12-24, ingest.** Two readers transcribed the 10 passages from the page images of the 1925 Adyar print, each
  without seeing the other's work. The script comparison found no difference in any passage.
- **2026-12-27, witness.** The 1925 Nirnaya Sagar print was read twice independently from its page images on
  2026-12-24 and compared by script: 9 passages differ in words (listed under Verification) and the rest only in
  spelling, sandhi, word division and dandas.
- **2026-12-27, meanings and registration.** English lines written; the text registered as unreleased in the `reading`
  layer.
- **2026-12-27, fresh review.** A reviewer who had not worked on the text read every passage, the statuses and the
  commentary printed with the base text. No line of English changed; notes 1, 3 and 5 now give the commentary's
  readings.
- **2026-12-27, outside reading.** An outside reader wrote out a meaning of every passage from the Sanskrit and
  compared it with ours. A fresh reader checked each point against the Sanskrit and the commentary printed with the
  base text. English changed in 5: the lines run from the eyes and the middle of the brows up to the forehead and the
  head, as the commentary has it, where the line had "as far as" for all four. Two small corrections in 3. Changed
  together with Jabali 20. No Sanskrit letter and no status changed.
- **2026-12-29, stage 4.** Every passage was read for cautions, not only the leads. Added: How to use a line, Index A
  (3 lines), Index B (1 line), the do-not-use list, MAP candidates (no MAP row), and a caution line in the block of 3
  passages (3, 9, 10), with their rows in `docs/caution-labels.tsv`. No Sanskrit, English line or status was changed.
- **2026-12-29, introduction.** The draft was read one sentence at a time against the passages and rewritten: it now
  opens by saying what the text is, explains its Sanskrit words, and says plainly where a promise of the text is not
  ours.
- **2027-01-02, second reading of stage 4.** A reader who had not worked on stage 4 read every passage against the
  introduction, the indexes, the MAP candidates and the cautions. The introduction now explains Samvartaka and Rudra;
  nothing else needed a change. No Sanskrit, English line or status was changed. The introduction is approved after this
  cross review (Rajesh Namase, 2026-12-29: introductions are reviewed by a second reader and then approved).
- **2027-01-02, base print.** Rajesh Namase, 2027-01-02, confirmed the base print.

## Not yet done

- **MAP rows:** none yet; the candidates are listed above, under Do not use in groups.
- **Meanings against a public-domain translation**, as was done for the Prashna.
