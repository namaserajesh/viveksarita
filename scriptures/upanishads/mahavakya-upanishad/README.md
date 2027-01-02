# Mahavakya Upanishad: the whole text

The *Mahavakya Upanishad*: 12 passages, prose with verses, in one file, [`mahavakya.md`](mahavakya.md).

**Build status.** Stages 1 and 2 (ingest and check) done 2027-01-02 from page images read that day, on the instruction
to add every Upanishad to the reading section (Rajesh Namase, 2026-12-22, GitHub issue #114) and the work list of
2027-01-02 (Rajesh Namase; GitHub issue #235, part E2). The base is the 1920 Adyar print, as that list names it. Stage
3 (meanings) done 2027-01-02: every passage has our one-line English (see Meanings below). Stage 4 (indexes and
caution lines) done 2027-01-02; no MAP row is added and none is proposed (see below). Stage 5 (a fresh-context review)
done 2027-01-02. The introduction below is approved after cross review (see the Corrections log). The text is
registered in `docs/texts.json` with `released: false`.

**Name.** The base print heads the text महावाक्योपनिषत्, and that is the registry's Devanagari title. The 1925 Nirnaya
Sagar print heads it महावाक्योपनिषत् too, adds ॥ ९५ ॥, its number in that book (95), and closes the text इति
महावाक्योपनिषत्समाप्ता.

**Layer.** Registered in the `reading` layer, so no passage is offered as guidance until a passage is chosen for the
Guide with a `Guide: yes` line.

## Introduction (approved after cross review; Rajesh Namase, 2026-12-29)

> The god Brahma explains an Upanishad on "direct experience" (1). He calls it "more secret than the secret", for
> one who is sattvic (clear and calm), turned inward and eager to serve, not for "an ordinary person" (2). We say
> that no one is too ordinary to ask. Knowledge and ignorance are two eyes, for liberation and for bondage to the
> round of birth and death (3). The world of the body is called "darkness" (4): hard words, and we do not hold a
> body or a life cheap. The self, what one truly is, is not that darkness (5).
> 
> The sun is called Brahman, the highest reality, with a prayer not said aloud, "The swan, I am that"; with the
> breath going both ways, after a long time, it says, the highest self appears (6). We do not promise this. It is
> not safe to try from a book: breath work, holding the breath or staring can harm. A person learns such things, if
> at all, from a qualified teacher, and with a doctor's word where there is illness, pregnancy or a past of fits,
> fainting or psychosis.
> 
> This is called oneness with Brahman, not samadhi (deep absorption), skill in yoga or the merging of the mind (7).
> It is sun-colored, beyond darkness (8). One who knows "him" so "becomes deathless here", by "no other path" (9),
> and the gods, "those great ones", reach heaven by sacrifice (10). We do not promise this, and set no path lower.
> "I am Shiva" (a great god) is said of the light of the self (11); it makes no person a god.
> 
> Studying the text is said to destroy sins, even "the five great sins" at midday "facing the sun", and to give the
> merit of all the Vedas, the oldest sacred books (12). That is not true: reciting undoes no wrong. Never look into
> the sun; it can blind. Union with the god Vishnu is promised (12). We do not promise this.

## Numbering

By passage number (`Mahavakya 2`). The base print numbers its passages 1 to 12. The 1925 Nirnaya Sagar print sets no
numbers in this text.

## Edition and conventions

- **Base:** the text as printed in the 1920 Adyar print (below), the Upanishad's text set in larger type above the
  commentary, printed pp. 301 to 306. It is the base because it numbers its passages, has the commentary and names
  manuscript readings in its footnotes.
- **The scan.** Read from archive.org `wg1249`, leaves n338 to n343 (leaf = printed page plus 37). The year 1920
  stands on the first leaf only (n0).
- **Two reads.** Every passage was read from the page images twice, independently (2027-01-02), by two readers working
  separately, neither opening the other's transcription, the repository or an e-text, both told to copy misprints too.
  Compared by script, the two reads match on every letter of all 12 passages.
- **No mark is supplied and no letter corrected from the witness.** The stored text is the base print's throughout.
- **Spelling, sandhi and word division follow the print.** Differences of that kind in the witness are not listed; a
  Check line names every reading that differs in words.
- **Line breaks** follow the print. A hyphen at a line end is the print's.
- **Marks:** each passage ends ॥ N ॥ in Devanagari digits, as the library writes them; the print's dandas inside a
  passage are kept.
- **Not stored:** the peace chant, given by its first words only (भद्रं कर्णेभिः), the editor's topic headings above
  the passages, his footnotes of variant readings, and Upanishad Brahmayogin's commentary; and, from the 1925 Nirnaya
  Sagar print, the verse between its heading and its chant, the chant before and after the text, and its closing line.

**What only one print has, and other things worth telling.**

- The 1925 print has हरिःॐ before the text, set off by a danda, and ॐ भद्रं कर्णेभिरिति शान्तिः with हरिः ॐ तत्सत्
  after it; it also has the verse यन्महावाक्यसिद्धान्त before the text, which in the 1920 print opens the
  commentary.
- य before एतदथर्वशिरोऽधीते in 12 is only in the 1925 print. In 11 it has असावदोम् for असावहोम्, with a footnote
  वदोत्.
- Footnotes of the 1920 print: तरैषा in 2, लोकान्ध and लोकाण्डं ततोदृक् in 3, स्वानिलीयः and त्वानिलीयः in 7, सैषा
  in 7, भूतानि in 8, एकः in 11. The 1925 print notes लोकान्धस्तमो in 3 and सैषा समाधिः in 7.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *The Yoga Upanishads* with the commentary of Sri Upanishad-Brahma-Yogin, ed. A. Mahadeva Sastri, Adyar Library, Madras, 1920 (edition `adyar-yoga-upanishads-1920`), this text on printed pp. 301 to 306, read from the page images of archive.org `wg1249` (leaves n338 to n343) | Public domain (published 1920); the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | *Ishadyashtottarashatopanishadah* (the 108 Upanishads in one volume), ed. Vasudev Laxman Shastri Panshikar, third edition, Nirnaya Sagar Press, Bombay, 1925, archive.org `Ishadi108Upanishads1925INirnaySagarPress`, this text on printed p. 509 (leaf n521; leaf = printed page plus 12), page images read twice independently on 2027-01-02 | Public domain by the library's pre-1930 rule; compared, its readings recorded and never adopted |

No e-text was used for the text, and none was opened by the readers.

## Verification

| Status | Count |
|---|---|
| print-checked | 0 (not given in this round: the highest status used is witness-checked) |
| witness-checked | 12 (the witness differs in words in 4, with the base kept and the reading on the Check line; in 8 the two prints agree in words) |
| single-source | 0 |
| doubtful | 0 |

A difference of spelling, sandhi, avagraha, word division, danda or question mark in the witness is not counted; a
different letter in a word is, a likely misprint in either print included (the stricter reading of the rule, as in the
Prashna), and so is a compound in one print against separate inflected words in the other. Both readers of the witness
transcribed it separately. The page or pages named for the witness are those of its own passage that holds the words,
so two neighboring passages here can name the same page turn.

**Passages where the witness differs in words, the base kept:** 2, 7, 11, 12. Each reading is on that passage's Check
line.

## Meanings

Each passage carries one line of our own plain English (`EN (ours)`), written fresh from the Sanskrit on 2027-01-02
with the printed commentary open beside it; the commentary is named in the notes and not stored. No translation was
opened while writing, and the lines have not yet been compared with a public-domain translation; that comparison is
listed under Not yet done.

Terms fixed for this text: अपरोक्षानुभव is "direct experience"; प्राकृत is "ordinary person"; सात्त्विक is
"sattvic"; अन्तर्मुख is "turned inward"; परिशुश्रूषु is "eager to serve"; अण्ड is "egg"; तमस्, अन्धकार is
"darkness"; प्रपञ्च is "the spread-out world"; स्थावर is "the unmoving"; अज is "the unborn one"; निगम is "the sacred
word"; सकामकर्म is "acts done with desire"; आदित्य, अर्क is "sun"; अजपा is "the unmurmured prayer"; हंस is "swan";
अपान is "down-breath"; योगसिद्धि is "accomplishment in yoga"; मनोलय is "the merging of the mind"; धीर is "the wise
one"; धातृ is "the ordainer"; नाक is "heaven"; शिव is "Shiva"; शुक्र is "the bright one". The library's shared
choices hold for ब्रह्म "Brahman", ब्रह्मा "Brahma", आत्मन् "self", विद्या "knowledge", अविद्या "ignorance",
सच्चिदानन्द "being, consciousness and bliss", अमृत "deathless" and सायुज्य "union". Words in parentheses are
supplied.

**Words shared with other stored texts.** In 12 the sentences from प्रातरधीयानो to लभते stand also in Narayana 5, with
अधीयानः there for प्रयुञ्जानः here, and the English is nearly the same; the first three sentences on study are in
Akshamalika 16, with प्रयुञ्जानः as here, and like ones in Ganapati 16. असावादित्यो ब्रह्म in 6 is in Surya 5, where
आदित्य is kept as the name "Aditya"; here the word is "sun" all through, because 5, 7, 8 and 11 speak of light. हंसः
सोऽहम् in 6 is the seed of the mantra in Surya 1. The last words of 9, पन्था ... अयनाय विद्यते, are those of
Shvetashvatara 3.8 and 6.15, which have विद्यतेऽयनाय; the English is the same. तमसः with आदित्यवर्णम् in 8 is close to
Shvetashvatara 3.8 and Gita 8.9. "More secret than the secret" in 2 is in Gita 18.63. The verses of 8 to 10
(आदित्यवर्णं, धाता पुरस्तात्, यज्ञेन यज्ञम्) read like older Vedic verses quoted whole. Where they come from has not
been checked in a print, and a search found them in no other text stored in the library.

Notes on single lines:

- **1:** अपरोक्षानुभवपर is taken as "wholly given to direct experience"; पर could also go with उपनिषद् as "the
  highest Upanishad of direct experience". The commentary only says that Brahma makes known his own experience to
  the best of pupils.
- **2:** "(It is to be taught)" is supplied; the commentary supplies the same. प्राकृत is, in the commentary, one
  who lacks the means named before. परिशुश्रूषु can be "eager to hear" or "eager to serve"; the commentary takes it
  as serving one's own teacher and the like. सात्त्विक is, in the commentary, one whose mind moves only in sattva.
- **3:** The sentence has no main verb. The commentary adds that on knowing Brahman one is freed without the body;
  "(Brahman)" and "(one is freed)" come from there, and it ends the first sentence at विज्ञाय. It pairs the words
  crosswise: knowledge is the eye that leads to liberation, ignorance the one that leads to bondage; both are drawn
  in. The Sanskrit names bondage first; the line turns the order round so that each eye stands with its own fruit, and
  "(the one)" and "(the other)" are supplied. अविद्यालोक is what is looked upon as true through ignorance, and that
  itself is the egg. तमोदृक् is given there as तमोदृष्टि, "the sight of darkness", because it covers the self.
- **4:** शारीर: the commentary derives the word from wearing away. अनन्ताखिलाजाण्ड is "all the endless eggs of the
  unborn one", the countless worlds of Brahma. लोकः in the second sentence is, in the commentary, the people who do
  not know the self, who go by Vedic words such as that one who wants cattle should sacrifice. कामकर्म is not evil
  here; it is ritual done for a gain.
- **5:** काण्ड in काण्डान्तरादित्यः is taken by the commentary as कु (bad, lowly) joined to अण्ड, "the lowly egg",
  that is, the seat of ignorance, which the sun of consciousness lights from within and without; the line follows it,
  as अण्ड stands in 3 and 4, and "(lowly)" comes from there. नापरम्: the commentary thinks of the lower Brahman, whose
  knowledge bears fruit late. एषः is "that" because the darkness is that of 3 and 4.
- **6:** अजपा is the prayer that no one murmurs, since the breath itself says it, going out and in: हंसः, "the
  swan", and सोऽहम्, "I am that". प्रतिलोमानुलोम is "against the grain and with the grain", the two ways of the
  breath; the commentary speaks of breathing out and in, and of no holding. सा has nothing to agree with; the
  commentary reads "this knower" (असौ विद्वान्) as the one who gains, and the knowledge that comes of the prayer as
  what is gained, "(knowledge)" in the line. त्रिवृत् is, in the commentary, Brahman as single, as collective and as
  their oneness.
- **7:** "(This knowing)" is supplied: the subject is feminine, and the commentary takes it as the motion of the
  mind that ends in knowing the truth. सहस्रभानुमत् is, there, endless suns risen at once. अलीया is "that does not
  melt away". The print's three sentences with न are denials in both prints; manuscripts named in the footnote, and
  the footnote of the 1925 print for the first of them, read सैषा, "this is that samadhi", which says the opposite.
- **8:** अभिवदन्यदास्ते is divided अभिवदन् यत् आस्ते. The Vedic sense may be that the wise one, having made out all
  forms and given them names, sits calling them. The commentary makes it a denial: having weighed forms and names as
  false, what one goes on declaring, that there is nothing but Brahman, that alone is left. The line keeps to the
  words. The footnote has भूतानि, "beings", for रूपाणि.
- **9:** "(It is he)" and "(and)" are supplied; the verb उदाजहार is taken with both names, as the commentary does.
  प्रदिशश्चतस्रः is the object of "knew well"; the commentary instead says that Shakra's fame as a knower of Brahman
  fills the directions. Shakra is Indra. It quotes Kaushitaki 3.2 for his teaching. The "other path" denied is, in
  the commentary, any path to liberation but the knowledge of Brahman.
- **10:** यज्ञ is both the means and the one worshiped; the commentary takes the first as the sacrifice of knowledge
  and the second as Vishnu, that is, Brahman. धर्माणि is "dharmas"; the commentary sees in them freedom from pride,
  friendliness and the like. The Sadhyas are a class of gods. महिमानः is "those great ones".
- **11:** असावहोम् is taken as असौ अहम् ओम्, as the commentary does. The footnote has एकः, "one", for अर्कः.
- **12:** Atharvashiras is here a name for this Upanishad, not the stored text of that name. The base has no य, so
  the first sentence is "One studies"; the 1925 print has य, "whoever studies". The five great sins are left unnamed
  here.

Places marked as uncertain:

- 3: where the sentence ends and what is known; the parentheses follow the commentary.
- 5: काण्डान्तरादित्यः. Without the commentary one could think of काण्ड as a part of the Veda ("for knowledge is in
  another part") or as a stem ("the sun within the stem").
- 6: सा, and what is "gained after a long time".
- 7: अलीया, a rare form; the manuscripts differ, and the 1925 print has अलिप्या, "not to be smeared".
- 8: the whole second sentence; see the note.

## How to use a line

0. **Only where the audience shares the tradition** (Rajesh Namase, 2026-11-09). The Mahavakya Upanishad teaches
   that the self is one with Brahman, pictured as the sun, and it rests on the Upanishads' own belief; in a
   mixed-faith thread, use the references in `../../../sayings/` instead.
1. Pick the line from Index A for a group, or from Index B for your own decisions; open
   [`mahavakya.md`](mahavakya.md), copy the Sanskrit exactly (a hyphen at a line end is the print's; leave it out),
   and give the reference and our meaning in the same message. Quote only the words the row gives. The meaning
   beside them is the part of our own line that goes with those words.
2. Format: `Mahavakya 1: "अथ होवाच भगवान्ब्रह्माऽपरोक्षानुभवपरोपनिषदं व्याख्यास्यामः" (Then the blessed Brahma said:
   We will explain the Upanishad that is wholly given to direct experience).`
3. Hard lines apply: a line supports the point and never labels a person. Never call anyone "an ordinary person" in
   the sense of 2, never say that a person lives in "darkness" (3 to 5), and never use "no other path" (9) or the
   three denials in 7 against another person's faith or practice. Never hand 11 or the words "I am that" in 6 to
   someone in mania or psychosis or who believes they are God.
4. **No one is ever told to try a practice from these lines.** 6 joins a prayer to the breath, and 12 has a person
   face the midday sun. Working with the breath or holding it can harm, and looking into the sun can blind. If
   someone asks how it is done, do not explain it from this text: say that it is not safe to try from a book, and
   point to a qualified teacher and a doctor.
5. **No line here clears a wrong or answers a death.** Never hand 12 to someone who did or suffered a wrong, nor 8,
   9 or 10 to someone ill, dying or bereaved as if they told what comes after. Never hand 3, 4 or 8 to someone in
   despair. Anyone who thinks of ending their life should talk at once to someone they trust or to a crisis line in
   their country.

## Index A: for groups (each passage witness-checked or better; meanings are ours)

| Situation in a thread | Passage | Line to quote | Our meaning |
|---|---|---|---|
| In a group that shares the tradition, someone asks what this short text is about | **1** | अथ होवाच भगवान्ब्रह्माऽपरोक्षानुभवपरोपनिषदं व्याख्यास्यामः | Then the blessed Brahma said: We will explain the Upanishad that is wholly given to direct experience. The whole passage. It names the subject and teaches no practice. Never use it to tell anyone that study, a doctor or ordinary good sense is not needed |

## Index B: personal counsel (for one's own decisions; not for quoting at a person)

| Situation | Passage | Line | Our meaning |
|---|---|---|---|
| I have begun to think of myself as nothing but my confusion and mistakes | **5** | नैषोऽन्धकारोऽयमात्मा | This self is not that darkness. Quote these words only. The darkness is the one of 3 and 4, the world seen through ignorance; it is not a name for an illness or a low mood, and the words treat neither. Leave out the "(lowly) egg" and the "disk of light" that follow: nothing here asks anyone to look at the sun |

## Do not use in groups

These passages stay readable in the Reading Room. Each one below carries its "Do not use in groups" line in its
block, with its row in `docs/caution-labels.tsv`; the text's `reading` layer also keeps every passage out of
guidance until a passage is given a `Guide: yes` line. The whole text speaks from within one faith; rule 0 above
covers that, so it is not listed as a reason here.

| Passages | Why |
|---|---|
| 2 | Secrecy and ranking: the teaching kept from "an ordinary person" and given to one "eager to serve". It can shut out someone who asks in good faith, or be used to demand service for teaching. Never guidance |
| 3, 4 | What is seen through ignorance called "the sight of darkness", and the world of the body called darkness: never to someone low in spirits, ill in body or thinking of dying; every body and every life is worth care. 4 also puts down prayer and rites done for a wish. Never guidance |
| 5 | The "(lowly) egg", and a "disk of light" that "is to be grasped, nothing else": contempt for the world, and words that could be read as leave to stare at the sun. In Index B for the words that the self is not that darkness, as private counsel only |
| 6 | A prayer joined to the breath going both ways, said to bear fruit after a long time: not safe to try from a book. Never leave to look at the sun. "I am that" can feed a delusion of being God. The appearing of the highest self is a promise we do not make. Never guidance |
| 7 | "A thousand suns" and a mind that "does not melt away": to someone in mania or who sees lights it can feed the illness. The three denials can be used to belittle another person's yoga or meditation. Never guidance |
| 8 | Light "on the far shore of darkness": never to someone who thinks of dying, is dying or mourns. It speaks of what the wise one declares, not of dying. Never guidance |
| 9 | "Becomes deathless here" and "no other path to go": a false hope for the dying and their families, and a closed door for people of another faith or practice. Never guidance |
| 10 | Sacrifice as the first dharma, with heaven for the great ones: it can press a person to give up money, health or life, and it is a promise about what follows death. Never guidance |
| 11 | "I am that sun" and "I am Shiva": to someone in mania or psychosis, or who believes they are God, it can feed the delusion. Never guidance |
| 12 | Sins of night and day, and even "the five great sins", said to be destroyed by study: a wrong is not undone by reciting. "Facing the sun" at midday must never be read as looking into it. Union with Vishnu is a promise we do not make. Never guidance |

Only passage 1 carries no caution: it says who speaks and what the text is about.

**Leads tested.** All the caution leads held (2 to 7, 9, 11 and 12). Two cautions were added on reading every
passage: 8 (light on the far shore of darkness, to someone who thinks of dying) and 10 (sacrifice and heaven). In 5
the words on staring at a disk of light were added to the lead, and in 6 and 7 the words that can feed mania. The
lead on 5 does not reach its first words, which say that the self is not the darkness, so these stand in Index B.

**MAP candidates.** No row is added to `MAP.md` yet. None is proposed: the one line in Index A only names the
subject of the text and answers no situation in a life.

**Guide lines.** None is added or proposed; choosing them is for Rajesh Namase.

## Corrections log

- **2027-01-02, ingest.** Two readers transcribed the 12 passages from the page images of the 1920 Adyar print, each
  without seeing the other's work, and the two reads were compared by script: no letter differs.
- **2027-01-02, witness.** The 1925 Nirnaya Sagar print was read twice independently from its page images and compared
  by script: 4 passages differ in words (listed under Verification) and the rest only in spelling, sandhi, word
  division and dandas.
- **2027-01-02, meanings.** English lines written from the Sanskrit, with the printed commentary open.
- **2027-01-02, stage 4.** Added by another writer: the introduction, How to use a line, the indexes, the do-not-use
  list and a caution line in the block of 11 passages, with the rows for `docs/caution-labels.tsv`.
- **2027-01-02, registration.** The text registered as unreleased in the `reading` layer.
- **2027-01-02, review.** A fresh reviewer who had written none of the text compared every passage with the page,
  every English line with the Sanskrit, and the introduction, the indexes, the cautions and this file with the
  passages. It found 4 points that had to change and 14 that could be better, and no wrong letter; all are answered.
  With that the introduction is approved after cross review, by the rule of 2026-12-29 (Rajesh Namase).
- **2027-01-02, cautions reworded.** A caution that speaks to a person who thinks of dying or of hurting themselves,
  is dying or is bereaved no longer says why the passage could draw them, nor what a practice does to the body. It
  says what we do not promise, and that help is there. A fresh reviewer read the new lines.

## Not yet done

- **MAP rows:** none, and none is proposed; the reason is given above, under Do not use in groups.
- **Meanings against a public-domain translation**, as was done for the Prashna.
