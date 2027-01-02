# Bhikshu Upanishad: the whole text

The *Bhikshu Upanishad*: 5 passages, prose, in one file, [`bhikshu.md`](bhikshu.md).

**Build status.** Stages 1 and 2 (ingest and check) done 2027-01-02 from page images read that day, on the instruction
to add every Upanishad to the reading section (Rajesh Namase, 2026-12-22, GitHub issue #114) and the work list of
2027-01-02 (Rajesh Namase; GitHub issue #235, part E3). The base is the 1929 Adyar print, as that list names it. Stage
3 (meanings) done 2027-01-02: every passage has our one-line English (see Meanings below). Stage 4 (indexes and
caution lines) done 2027-01-02; no MAP row is added and none is proposed (see below). Stage 5 (a fresh-context review)
done 2027-01-02. The introduction below is approved after cross review (see the Corrections log). The text is
registered in `docs/texts.json` with `released: false`.

**Name.** The base print heads the text भिक्षुकोपनिषत्, and that is the registry's Devanagari title. The 1925 Nirnaya
Sagar print heads it भिक्षुकोपनिषत् too, adds ॥ ६३ ॥, its number in that book (63), and closes the text इति
भिक्षुकोपनिषत्समाप्ता.

**Layer.** Registered in the `reading` layer, so no passage is offered as guidance until a passage is chosen for the
Guide with a `Guide: yes` line.

## Introduction (approved after cross review; Rajesh Namase, 2026-12-29)

> This short Upanishad names four kinds of mendicants, people who have left home and live by begging: kutichakas,
> bahudakas, hamsas and paramahamsas (1). It does not say who speaks (1). Each kind, it says, seeks liberation alone,
> freedom from being born again, "on the path of yoga", a path of inner discipline (2, 3, 4, 5). We do not promise
> this. It says nothing of a wife, a husband, children or parents left behind, and it is no advice to leave them (2,
> 3, 4, 5). A person who leaves to be safe from abuse is another matter, and is right to go.
> 
> The kutichakas live on "eight mouthfuls" of food (2). The bahudakas bear a triple staff and an ochre robe, avoid
> honey and meat, and beg their eight mouthfuls "at the house of Brahmin seers", men of the priestly caste (3). So
> little food can harm a person, and no one's food is unfit because of birth.
> 
> The hamsas never stay long in one place (4). They live on "cow urine and cow dung" and keep always to the
> Chandrayana, a fast by the moon (4). We do not repeat this as advice: it can make a person very ill, and the text
> itself names no cure by it (4).
> 
> The paramahamsas live under a tree, in an empty house or in a cremation ground, clothed or naked (5). This is no
> advice to anyone. They beg "among all classes", not at the houses of one class only, and "see the self alone
> everywhere" (5). The text still counts people by class, and does not name those whom that order leaves out (5).
> "For them there is no right and wrong", the text says (5). We say that no one stands above right and wrong. They
> are given to "the white meditation", which is not safe to try from a book (5).
> 
> At the end "they give up the body by renunciation" (5). The commentary printed with the text speaks here of letting
> go of a mistaken notion about the body; it does not say whether death is meant too (5). Either way we do not repeat
> the words as advice: they are no reason to die, and we praise no ending of a life. Anyone who thinks of ending their
> life should talk at once to someone they trust or to a crisis line in their country.

## Numbering

By passage number (`Bhikshu 2`). The base print numbers its passages 1 to 5. The 1925 Nirnaya Sagar print sets no
numbers in this text.

## Edition and conventions

- **Base:** the text as printed in the 1929 Adyar print (below), the Upanishad's text set in larger type above the
  commentary, printed pp. 190 to 192. It is the base because it numbers its passages and has the commentary. It sets
  no footnotes of variant readings in this text.
- **The scan.** Read from archive.org `in.ernet.dli.2015.553699`, leaves n214 to n216 (leaf = printed page plus 24).
  The title page carries the year 1929.
- **Two reads.** Every passage was read from the page images twice, independently (2027-01-02), by two readers working
  separately, neither opening the other's transcription, the repository or an e-text, both told to copy misprints too.
  Compared by script, the two reads match on every letter of all 5 passages.
- **No mark is supplied and no letter corrected from the witness.** The stored text is the base print's throughout.
- **Spelling, sandhi and word division follow the print.** Differences of that kind in the witness are not listed; a
  Check line names every reading that differs in words.
- **Line breaks** follow the print. A hyphen at a line end is the print's.
- **Marks:** each passage ends ॥ N ॥ in Devanagari digits, as the library writes them; the print's dandas inside a
  passage are kept.
- **Not stored:** the peace chant, given by its first words only (पूर्णमद), the editor's topic headings above the
  passages, and Upanishad Brahmayogin's commentary; and, from the 1925 Nirnaya Sagar print, the verse between its
  heading and its chant, the chant before and after the text, and its closing line.

**What only one print has, and other things worth telling.**

- The 1925 print has no numbers and no headings; the Adyar print has five numbers and a heading for each kind.
- Only the Adyar print has, in 5, "they have no reckoning": the 1925 print runs "no right and wrong, gain and loss,
  pure and impure", and then "free of duality". Its शुद्धाशुद्धौं has a stray nasal dot, and its द्वैतवर्जिता lacks
  the visarga.
- The Adyar print has "abiding firmly in the self alone" (आत्ममात्रनिष्ठाः) where the 1925 print has "abiding firmly
  in the self".
- Both prints head the text भिक्षुकोपनिषत्, "the Upanishad of the mendicant"; "Bhikshu" is the short form. The 1925
  print numbers it 63; the Adyar commentary counts it as the sixtieth and places it in the White Yajurveda.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *The Samnyasa Upanishads* with the commentary of Sri Upanishad-Brahma-Yogin, ed. T. R. Chintamani Dikshit, Adyar Library, Madras, 1929 (edition `adyar-samnyasa-upanishads-1929`), this text on printed pp. 190 to 192, read from the page images of archive.org `in.ernet.dli.2015.553699` (leaves n214 to n216) | Public domain (published 1929); the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | *Ishadyashtottarashatopanishadah* (the 108 Upanishads in one volume), ed. Vasudev Laxman Shastri Panshikar, third edition, Nirnaya Sagar Press, Bombay, 1925, archive.org `Ishadi108Upanishads1925INirnaySagarPress`, this text on printed p. 368 (leaf n380; leaf = printed page plus 12), page images read twice independently on 2027-01-02 | Public domain by the library's pre-1930 rule; compared, its readings recorded and never adopted |

No e-text was used for the text, and none was opened by the readers.

## Verification

| Status | Count |
|---|---|
| print-checked | 0 (not given in this round: the highest status used is witness-checked) |
| witness-checked | 5 (the witness differs in words in 3, passages 1, 4 and 5, with the base kept and the reading on the Check line; in 2, passages 2 and 3, the two prints agree in words) |
| single-source | 0 |
| doubtful | 0 |

A difference of spelling, sandhi, avagraha, word division, danda or question mark in the witness is not counted; a
different letter in a word is, a likely misprint in either print included (the stricter reading of the rule, as in the
Prashna), and so is a compound in one print against separate inflected words in the other. Both readers of the witness
transcribed it separately. The page or pages named for the witness are those of its own passage that holds the words,
so two neighboring passages here can name the same page turn.

**Passages where the witness differs in words, the base kept:** 1, 4, 5. Each reading is on that passage's Check line.

## Meanings

Each passage carries one line of our own plain English (`EN (ours)`), written fresh from the Sanskrit on 2027-01-02
with the printed commentary open beside it; the commentary is named in the notes and not stored. No translation was
opened while writing, and the lines have not yet been compared with a public-domain translation; that comparison is
listed under Not yet done.

Terms fixed for this text: भिक्षु is "mendicant"; कुटीचक, बहूदक, हंस, परमहंस are kept as names, "kutichaka, bahudaka,
hamsa, paramahamsa"; ग्रास is "mouthful"; भैक्षाचरण is "begging alms"; त्रिदण्ड is "the triple staff"; काषायवस्त्र is
"ochre robe"; ब्रह्मर्षि is "Brahmin seer"; क्षेत्र is "holy place"; चान्द्रायण is "the Chandrayana fast"; साम्बर,
दिगम्बर is "clothed, sky-clad"; धर्माधर्म is "right and wrong"; कलना is "reckoning"; वर्ण is "class"; जातरूपधर is "in
the form one had at birth"; परायण is "given over to"; निष्ठा is "firm abiding"; निर्द्वन्द्व is "free of the pairs of
opposites"; शुक्लध्यान is "the white meditation"; देहत्याग is "giving up the body"; प्राणसंधारण is "holding up life",
literally of the breath. The library's shared choices hold for आत्मन् "self", ब्रह्म "Brahman", मोक्ष "liberation",
संन्यास "renunciation". Words in parentheses are supplied.

**Words shared with other stored texts.** No passage stands whole elsewhere in the library. Brihajjabala 7.6 opens a
list of paramahamsas with the same words, परमहंसा नाम संवर्तकारुणिश्वेतकेतु; it shares Samvartaka, Aruni, Shvetaketu,
Jadabharata and Dattatreya with 5 and names others where 5 has Shuka, Vamadeva and Haritaka. The compound
समलोष्टाश्मकाञ्चन of 5 is also in Bhagavad Gita 6.8 and 14.24, Vidura Niti 5.38.6 and Yoga Vasistha 6.2.17.2, and
निर्द्वन्द्वा निष्परिग्रहाः in Uddhava Gita 11.26.27. Begging alms among the classes is also in Uddhava Gita
11.18.18, which limits it to four classes and leaves some people out. In the texts added at the same time: one night
in a village, five in a town and seven in a holy place (4) stand in Paramahamsaparivrajaka 3, with three nights at a
sacred ford between; in 5, जातरूपधर, शुक्लध्यानपरायण, begging alms to hold up life, ब्रह्ममार्गे सम्यक्संपन्न,
शुद्धमानस and संन्यासेन देहत्यागं stand there too, and holding up life and giving up the body also in Turiyatita 1.
The English is the same. The town is नगर here and पट्टन there.

Notes on single lines:

- **1:** "(kinds)" is supplied. We give the plain sense of the names from the parts of the words, not from this text
  or its commentary: one who keeps to a hut (kutichaka), one of many waters (bahudaka), the swan (hamsa) and the
  highest swan (paramahamsa). The commentary on 5 takes hamsa as the highest self that is one with the inner self,
  and paramahamsa as that self beyond all distinction.
- **2:** The seers named are examples of the kind, not all of it. "Living on" is for चरन्तः with ग्रासान्, eight
  mouthfuls of food. एव is taken with मोक्षम्, "liberation alone", that is, nothing else. The commentary on 1 to 4
  says only that the ways of each kind are told.
- **3:** मधु is "honey"; it can also be strong drink. The Sanskrit sets the eight mouthfuls beside "begging alms"
  with no joining word, and so does the line. The participles and the gerund are given as plain verbs.
  ब्रह्मर्षिगृहे is singular, "at the house".
- **4:** क्षेत्र is a holy place; it can also be a field. ग्रामैकरात्रं is taken as "one night in a village"; the
  witness has ग्राम एकरात्रं, with "village" as a word of its own in the locative; the sense is the same. आहारिन् is
  "living on". Chandrayana is a fast by the moon; neither the text nor the commentary says how it goes.
- **5:** "(They live)", "(They are)" and "(they stay)" are supplied; the verb of the first list is only in "living in
  a cremation ground". The commentary says that they have no right and wrong because they turn from both the path of
  works and the path of giving up works, and no joy or dejection in gain and loss. It takes शुद्धाशुद्धद्वैत as the
  "pure" and "impure" kinds of duality taught by other schools; the line has the plain sense. सर्ववर्णेषु is "among
  all classes"; the commentary has Brahmins, those who are not Brahmins and so on, under the order of the four
  classes. जातरूपधर is one who goes naked as at birth. शुक्ल, "white", is explained there from a saying that Brahman
  is of the nature of white light. यथोक्तकाले is "at the time told", by other texts on begging. देवगृह is "a temple",
  literally a god's house; तृणकूट is a heap or a shelter of grass. देहत्यागं कुर्वन्ति is "they give up the body".
  The commentary explains this, or explains it also (its वा, "or", can be read both ways), as giving up the mistaken
  notion that the body, and all that ignorance has made, is or is not; it does not say whether death is meant too.

Places marked as uncertain:

- 3: मधु, honey or strong drink.
- 4: whether cow urine and cow dung are the whole of the food, or a part of it as a penance.
- 5: तृणकूट, and how the places in the long compound are to be divided (कन्दर, कुहर and कोटर can be three places or
  one within another).
- 5: देहत्याग: dying in the state of a renouncer, or giving up the notion of being the body, which the commentary
  gives, perhaps beside the first.

## How to use a line

0. **Only where the audience shares the tradition** (Rajesh Namase, 2026-11-09). The Bhikshu Upanishad tells how four
   kinds of renouncer live, and it rests on the Upanishads' own belief; in a mixed-faith thread, use the references
   in `../../../sayings/` instead.
1. No line is in Index A or Index B, so there is none to pick for a group or for a decision of one's own. Someone who
   studies the text and asks where a thing stands may be given the reference and a sentence of explanation. For that,
   open [`bhikshu.md`](bhikshu.md), copy the Sanskrit exactly (a hyphen at a line end is the print's; leave it out),
   and give our meaning in the same message.
2. Format, for study only:
   `Bhikshu 1: "कुटीचकबहूदकहंसपरमहंसाश्चेति चत्वारः"`
   `(there are four (kinds): kutichakas, bahudakas, hamsas and paramahamsas).`
3. Hard lines apply: a line supports the point and never labels a person. Never use the four names of 1 to set one
   monk or order below another, or to call a teacher, a leader or oneself a paramahamsa who is above others. Never
   quote "no right and wrong" to excuse anyone. Never use 4 to mock Hindus or anyone who honors the cow, or 3 to
   shame a person for what they eat.
4. **No one is ever told to try a practice from these lines.** Not the eight mouthfuls, the fast by the moon, the cow
   urine and cow dung, the nakedness, the sleeping in the open or in a cremation ground, nor the white meditation. No
   one should try the eight mouthfuls, the unending fast or the cow urine and cow dung, with a teacher or without
   one; the white meditation is not safe to try from a book.
5. **Nothing here is a reason to leave a family or to die.** Never hand the text to someone who thinks of leaving
   home, or to the one left behind. If someone brings up 5 while they speak of dying, do not discuss the text: ask
   how they are, stay with them, and help them reach someone they trust or a crisis line in their country. And never
   use this rule to keep a person in a home where they are abused.

## Index A: for groups (each passage witness-checked or better; meanings are ours)

No line is given. 1 only counts the four kinds and supports no point in a thread, and every other passage praises a
way of living that can do harm.

## Index B: personal counsel (for one's own decisions; not for quoting at a person)

No line is given, for the same reason: a person alone with a hard decision should not be sent to these passages.

## Do not use in groups

These passages stay readable in the Reading Room. Each one below carries its "Do not use in groups" line in its
block, with its row in `docs/caution-labels.tsv`; the text's `reading` layer also keeps every passage out of guidance
until a passage is given a `Guide: yes` line. The whole text speaks from within one faith; rule 0 above covers that,
so it is not listed as a reason here.

| Passages | Why |
|---|---|
| 2 | Praises living on "eight mouthfuls" and seeking "liberation alone": a danger to someone with an eating disorder, who is ill, or who would drop family or treatment. Never guidance |
| 3 | Has the eight mouthfuls again, begged "at the house of Brahmin seers", which can be used to rank people and their food by birth, and avoids honey and meat: it can harm someone who eats too little and shame others for caste or for what they eat. Never guidance |
| 4 | Praises living on "cow urine and cow dung" and a fast without end, and not staying anywhere for long: dangerous to health, no cure, a weapon for mockery, and no comfort to someone without a home. Never guidance |
| 5 | Says that "they give up the body by renunciation" and that for them "there is no right and wrong", after a life of few mouthfuls, naked or in the open, in cremation grounds and caves: the gravest passage of the text, a danger to anyone who thinks of dying, is ill in mind or body, or has no home, and an excuse for wrongdoing. Never guidance |

Only 1 carries no caution: it counts the four kinds and says nothing more of them; rules 3 and 5 say how it is never
to be used.

**Leads tested.** All the caution leads for 2, 3, 4 and 5 held, and each is in the caution line of its passage. The
lead on 1, that it ranks renouncers, is kept as rule 3: the passage gives four names and does not say that one is
higher. Added on reading every passage: in 4, that the text names no cure by cow urine and cow dung; in 5, the danger
of the white meditation tried from a book, and of a wish to own nothing in a person who is giving away what they own.
Added after a fresh review: in 2 to 5, a person who leaves to be safe from abuse; in 2 to 4, children and those who
think of dying; in 5, a teacher or group that uses it on a follower, and those who lost a person to suicide. Two lines
of 5 were weighed and left out of both indexes: "begging alms among all classes, they see the self alone everywhere",
which is wider than 3 but still counts people by class, and "seeing a clod, a stone and gold as the same". Both are
kind or plain words, but they stand in the passage that ends in giving up the body, and no index should send a reader
there. Bhagavad Gita 6.8 has the second without that ending.

**MAP candidates.** No row is added to `MAP.md` yet. None is proposed: no line is in either index.

**Guide lines.** None is added or proposed; choosing them is for Rajesh Namase.

## Corrections log

- **2027-01-02, ingest.** Two readers transcribed the 5 passages from the page images of the 1929 Adyar print, each
  without seeing the other's work, and the two reads were compared by script: no letter differs.
- **2027-01-02, witness.** The 1925 Nirnaya Sagar print was read twice independently from its page images and compared
  by script: 3 passages differ in words (listed under Verification) and the rest only in spelling, sandhi, word
  division and dandas.
- **2027-01-02, meanings.** English lines written from the Sanskrit, with the printed commentary open.
- **2027-01-02, stage 4.** Added by another writer: the introduction, How to use a line, the indexes, the do-not-use
  list and a caution line in the block of 4 passages, with the rows for `docs/caution-labels.tsv`.
- **2027-01-02, registration.** The text registered as unreleased in the `reading` layer.
- **2027-01-02, review.** A fresh reviewer who had written none of the text compared every passage with the page,
  every English line with the Sanskrit, and the introduction, the indexes, the cautions and this file with the
  passages. It found 10 points that had to change and 20 that could be better, and no wrong letter; all are answered.
  With that the introduction is approved after cross review, by the rule of 2026-12-29 (Rajesh Namase).
- **2027-01-02, one caution label.** The cautions of 2, 3 and 4 name a person who thinks of dying, so they now show
  the label "Not for a time when you think of dying or of hurting yourself" in place of "A hard verse", like 5 (the
  rule of 2027-01-02, Rajesh Namase). No caution was reworded.
- **2027-01-02, cautions reworded.** A caution that speaks to a person who thinks of dying or of hurting themselves,
  is dying or is bereaved no longer says why the passage could draw them, nor names an act that the text does not
  name. It says that help is there. A fresh reviewer read the new lines. The introduction was reworded in the same
  way.

## Not yet done

- **MAP rows:** none, and none is proposed; the reason is given above, under Do not use in groups.
- **Meanings against a public-domain translation**, as was done for the Prashna.
