# Prashna Upanishad: the whole text

The *Prashna Upanishad* of the Atharvaveda: six prashnas (questions), 67 passages, all stored, one file per prashna:

| Prashna | File | Passages |
|---|---|---|
| 1 | [`prashna-1.md`](prashna-1.md) | 16 |
| 2 | [`prashna-2.md`](prashna-2.md) | 13 |
| 3 | [`prashna-3.md`](prashna-3.md) | 12 |
| 4 | [`prashna-4.md`](prashna-4.md) | 11 |
| 5 | [`prashna-5.md`](prashna-5.md) | 7 |
| 6 | [`prashna-6.md`](prashna-6.md) | 8 |

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-14, run as one job as the build rules allow, on the
decisions recorded on GitHub issue #114 (Rajesh Namase, 2026-12-03: the 1910 Vani Vilas print of Shankara's text as the
base of the Katha, Mundaka, Prashna and Mandukya, with Roer's and Basu's prints as witnesses; Rajesh Namase, 2026-12-14:
the overnight run). Stage 3 (meanings) done 2026-12-14: every passage has our one-line English (see Meanings below).
Stage 4 (indexes) done 2026-12-15: Index A (8 passages), Index B (12 rows) and the do-not-use list below, with MAP rows
where the fit is clear, and an introduction approved by Rajesh Namase on 2026-12-22. Stage 5 (a fresh-context review)
done 2026-12-22: the 67 passages were read again, twice independently, from a clearer scan of the same print, every
witness page was opened again, and the review's fixes to the text, the statuses, the meanings and the indexes were
applied the same day by a separate worker (see the corrections log). The caution lines are in the verse files since
2026-12-29, on 21 passages; three carry a `Guide: yes` line (see Guide lines below). The text is registered in `docs/texts.json` and
released to the public site on 2026-12-29 (Rajesh Namase, 2026-12-29).

**Name.** The print titles only the commentary (प्रश्नोपनिषद्भाष्यम्) and never the Upanishad on its own. The
1925 Nirnaya Sagar print of the 108 Upanishads (archive.org `Ishadi108Upanishads1925INirnaySagarPress`) does: it heads the
text प्रश्नोपनिषत् (printed p. 10, leaf n22) and closes it इति प्रश्नोपनिषत्समाप्ता (printed p. 14, leaf n26), page images
read on 2026-12-29. So the registry's Devanagari title is प्रश्नोपनिषत् (asked for by Rajesh Namase, 2026-12-29).

**Layer.** Registered in the `reading` layer, so no passage is offered as guidance until a passage is chosen for the
Guide with a `Guide: yes` line.

## Introduction (approved by Rajesh Namase, 2026-12-22)

*Written 2026-12-15 for the text's Reading Room page. Live since 2026-12-29.*

> Six students come to the seer Pippalada with fuel in their hands, set on Brahman and seeking the highest Brahman
> (1.1). He does not answer at once. They are to live with him a year more, with discipline, chastity and faith, and
> then ask as they wish; if we know, he says, we will tell you everything (1.2). The book is their six questions. From
> what are creatures born (1.3)? How many gods uphold a creature, and who among them is the greatest (2.1)? From what
> is breath born, and how does it stand in the body and go out of it (3.1)? In a person, what sleeps, what wakes, who
> sees dreams, and in what does everything rest (4.1)? If someone meditates on Om until the end of life, which world
> does that person win (5.1)? And where is the person of sixteen parts (6.1)?
>
> The answers move from the world to the person. Creatures come from a pair, matter and breath, the moon and the sun
> (1.4 and 1.5), and the year, the month and the day and night are read the same way. Breath is then praised as the
> greatest of the powers in the body: when it makes as if to leave, speech, mind, eye and ear follow, as bees follow
> their king (2.4). Breath divides five ways through the body (3.5), and the self is in the heart, where the
> channels run (3.6). In sleep
> the senses gather into the mind as the rays of the setting sun gather into its circle of light (4.2), dreams replay
> what was seen and heard (4.5), and everything comes to rest in the highest self as birds come to rest in the tree
> where they roost (4.7). Om is taken measure by measure (5.3 to 5.6). Last, the sixteen parts of a person reach the
> person and vanish, as rivers reach the sea and lose name and form (6.5), and the students thank Pippalada for
> carrying them across to the far shore of their ignorance (6.8).
>
> Read the frame first (1.1 and 1.2), then the sixth prashna for the book's most human moment, a student who would
> rather say I do not know than speak untruth (6.1), and the fourth for sleep and dreams. Much of the rest is close
> teaching about breath, channels and the measures of Om, and it asks to be read slowly. The book rests on the
> Upanishads' own belief about rebirth, the worlds won after death and what meditation on Om brings; those passages
> are translated as the text states them, and none of them is a promise to hand to someone who is bereaved, ill or in
> crisis.

## Numbering

Prashna and passage (`Prashna 3.6`), in the numbering of Shankara's text: 16, 13, 12, 11, 7 and 8 passages, 67 in all,
the count of Roer's and Basu's prints too. The base print sets no number at seven passages, 3.9, 3.12, 4.9, 5.1, 5.7, 6.6
and 6.8; they are numbered by their place, and each Check line says so. Passage 4.10 ends at तदेष श्लोकः, and the verse it
announces, विज्ञानात्मा सह देवैश्च, is 4.11, as the base and Roer's print set it.

## Edition and conventions

- **Base:** the mantras of the Prashna in the 1910 Vani Vilas print of Shankara's commentary (below), printed in large
  type among the commentary, printed pp. 238 to 305. Only the mantra text is taken; the commentary is not stored.
- **Two scans of one print.** The text was first read on 2026-12-14 from archive.org `wg1059`. That scan has lost many
  small marks, above all anusvara and visarga dots, and gaps in the scan had been recorded here as if they were the
  print. The text now follows a second, clearer scan of the same 1910 print, archive.org `dli.ernet.496569`, leaves 237
  to 304 (leaf = printed page minus 1), which shows the dots. In `wg1059` the leaf is the printed page plus 18; the leaf
  numbers given here before 2026-12-22 were one too high.
- **Two reads.** Every passage was read from the page images of the second scan twice, independently (2026-12-22): reader
  B and reader C, separate agents in fresh context, neither opening the stored text, an e-text or the other's
  transcription. Compared by script, the two reads match on every letter and mark of all 67 passages. A few letters are
  damaged in the second scan at 3.2, 4.8 and 5.3 and whole in the first; the Check lines name them.
- **No mark is supplied from the witnesses.** The Check lines of 63 passages once named some 250 marks as supplied. The
  second scan shows them printed, apart from eight that are not in the print and are removed: the visarga of वाङ्मनः
  (2.4, where the print has वाङ्मनश्चक्षुः), सूर्यः (2.5), प्राणः (3.4), सर्वाः (4.2), प्राणाग्नयः (4.3), प्राणाः (4.11)
  and कलाः (6.6), and the anusvara of श्रद्धां (6.4).
- **No letter is corrected from the witnesses.** Every place once logged as a misprint of the base is a regular form in
  the clear scan (see the corrections log), so the stored text is the print's throughout.
- **Vedic nasal sign:** the print writes ꣳ three times (तस्मिꣳश्च twice in 2.4, यजूꣳषि in 2.6); it is written ं, the
  library's rule outside the Isha Upanishad (`../../vedic/README.md`, Numbering and editions), as in the Katha.
- **Spelling, sandhi and word division follow the print**, including its anusvara where other prints write a class nasal
  (संप्रतिष्ठते, संपद्यते, अहंकार, ईक्षांचक्रे, and ओंकार in 5.1, 5.2 and 5.7), its ञ्श in अस्मिञ्शरीरे (3.1, 3.3, 4.6),
  and its unjoined अभिवर्षसि / अथेमाः in 2.10. The witnesses differ in spelling throughout: Roer doubles consonants
  after a reph, writes class nasals for anusvara and व for ब; Basu writes the Vedic nasal sign in places; both in places
  leave out a sandhi the base makes (एते ऋषयः for एत ऋषयः). Such differences are not all listed; a Check line names
  every reading that differs in words.
- **Line breaks** follow the print. A hyphen at a line end is the print's; the print also breaks a word across a line
  without one.
- **Marks:** each passage ends ॥ N ॥ in Devanagari digits, as the library writes them, also where the print's number
  is missing (see Numbering); the print's dandas inside a passage are kept.
- **Not stored:** Shankara's commentary and the colophons of each prashna.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *Works of Sri Sankaracharya* vol. 4 (Isha, Kena, Katha and Prashna with Shankara's commentary), Vani Vilas Press, Srirangam, 1910 (edition `vani-vilas-sankara-works-4-1910`), the Prashna mantras on printed pp. 238 to 305, read from the page images of the second scan, archive.org `dli.ernet.496569` (leaves 237 to 304); the scan first used is archive.org `wg1059` (leaves 256 to 323) | Public domain (published 1910); the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | *The Isa, Kena, Katha, Prasna, Munda, Mandukya Upanishads* with Shankara's commentary, ed. E. Roer, Bibliotheca Indica vol. 8, Calcutta, 1850, archive.org `in.ernet.dli.2015.345131`, the Prashna mantras on PDF pp. 166 to 261 (leaf = PDF page minus 1), page images read on 2026-12-14 and every claim checked again on 2026-12-22 | Public domain; compared, nothing copied beyond what the base holds |
| Witness | *Isa, Kena, Katha, Prasna, Mundaka and Mandukya Upanisads*, ed. B. D. Basu, with Madhva's commentary, Panini Office, Allahabad, 1911, archive.org `isakenakathapran00basu`, the Prashna mantras on PDF pp. 161 to 211, page images read on 2026-12-14 and every claim checked again on 2026-12-22 | Public domain; Madhva's recension, whose variants are recorded and never adopted |

No e-text was used for the text. The stage 5 reviewer compared the stored text with three e-texts (GRETIL,
sanskritdocuments.org and Sanskrit Wikisource) to find places to check; every reading stored rests on the print.

## Verification

| Status | Count |
|---|---|
| print-checked | 31 (both reads of the second scan match letter for letter, and neither witness differs in words) |
| witness-checked | 36 (the two reads match, and a witness differs in words or records another recension's reading, with the base kept; the reading is on the Check line) |
| single-source | 0 |
| doubtful | 0 |

By prashna, print-checked and witness-checked: 1, 10 and 6; 2, 8 and 5; 3, 6 and 6; 4, 5 and 6; 5, 2 and 5; 6, 2 and 6.
A difference of spelling, sandhi, word division or danda in a witness does not lower a status; a likely misprint in a
witness is counted as a difference in words, the stricter reading of the rule.

**Recorded readings of the witnesses, the base kept.** Both: 1.2 पृच्छथ for पृच्छत; 1.12 इष्टिं for इष्टं; 2.4 उत्क्रमत
for उत्क्रामत; 2.7 प्राणः for प्राण; 2.11 प्राणैकऋषिरत्ता for प्राणैकर्षिरत्ता; 3.6 शतमेकैकस्यां for शतमेकैकस्या; 4.6 अथ
तदैतस्मिन् for अथैतदस्मिन्; 5.4 an extra स before सोमलोकं; 5.5 त्रिमात्रेणैव for त्रिमात्रेण; 5.7 an extra स before
सामभिः; 6.1 अब्रुवं for अब्रवं; 6.4 श्रद्धां for श्रद्धा; 6.5 तासां for चासां. Roer (Shankara's text): 1.2 सवत्स्यथ, no
anusvara visible; 1.6 यदुचीं; 3.9 ह वै for ह वाव; 4.5 without सच्चासच्च; 6.1 तुष्णीं; 6.2 शोडश (a likely misprint); 6.8
तं for त्वं. Basu (Madhva's text): 1.7 प्राणाऽग्निः; 1.15 without वै; 1.16 तेषामसो; 2.4 प्रतिष्ठन्ते, एवमस्मिंश्च and
प्रतिष्ठ त; 2.5 सदासत्; 2.11 मातरिश्वनः for मातरिश्व नः; 2.13 without न; 3.1 प्रतिष्ठते and प्रणो; 3.3 मनोधिकृतेन; 3.5
प्रतिष्ठते and समुन्नयति; 3.12 आयति and अश्नुते इति; 4.2 तेजोमण्डले and उदतः, without नाभिवदते; 4.5 सर्वं पश्यति once;
4.8 रसितव्यं; 4.9 स परेऽक्षरे आत्मनि संप्रतिष्ठते in square brackets, its gloss saying the words are not in Madhva's
text; 4.10 सर्वज्ञ सर्वो and तदच्छायशमरीरम्; 5.3 संवेदिस्तूर्णम्; 5.5 एतत् for एतं; 5.6 अनुविप्रयुक्ताः; 6.1 bracketed
words after वेत्थ, and इमंवेदिषं; 6.5 कला without visarga; 6.6 without मा वो; 6.8 अविद्याया without visarga. Several of
Basu's are likely misprints, since its own gloss has the base's word; the Check lines say where.

## Meanings

Each passage carries one line of our own plain English (`EN (ours)`), written fresh from the Sanskrit on 2026-12-14 and
then checked against two public-domain translations: F. Max Müller, *The Upanishads* part 2, Sacred Books of the East
15 (Oxford, 1884), the Prashna on printed pp. 271 to 286 (archive.org `p2upanishads00mluoft`), cited below as MM; and
E. Roer, *The Taittiriya, Aitareya, Svetasvatara, Kena, Isa, Katha, Prasna, Mundaka and Mandukya Upanishads*,
Bibliotheca Indica 15 (Calcutta, 1853), the Prashna on printed pp. 123 to 141 (archive.org `10248668bsb`), which
follows Shankara's commentary and is cited as Roer. Both were read whole from their text layers. No wording is taken
from either, and no translation still in copyright was consulted. Both number the passages as stored here (67). Sixteen
lines were revised on 2026-12-22 after the stage 5 review (see the corrections log); one of them, 1.11, had stood close to
MM's wording and was written again from the Sanskrit.

Conventions: आत्मन् is "self" and the self is "it"; ब्रह्म is "Brahman" and ब्रह्मलोक "the world of Brahma"; प्राण is
"breath" throughout, even in prashna 1 where it stands against रयि, "matter"; its divisions are "down-breath" (अपान),
"even breath" (समान), "through-breath" (व्यान) and "up-breath" (उदान) in prashnas 3 and 4 alike; तपस् is "discipline"
and ब्रह्मचर्य "chastity"; मात्रा is "measure". Where the Sanskrit's pronoun is masculine but refers to anyone, the
line says "that person" or "they". Words in parentheses are supplied (1.8, 1.11, 2.2, 2.5, 2.8, 3.5, 3.6, 3.10, 5.4,
5.5 and 6.5).

**Where the passage is ambiguous or the line rests on Shankara's commentary** (our line gives the plainest sense the
words defend, and the stored text is Shankara's):

- **1.8:** जातवेदसम्, "knowing all", as in Akshi 1.1, which has the same verse; it is also a name of fire, Jatavedas.
  हरिणम्, "golden", following MM; Shankara reads "rayed" or "carrying away". The verse opens in the accusative with no
  verb, so "(They know it,)" is supplied. शतधा is "in a hundred ways", as Shankara takes it. परायणम् is "the highest
  goal", as in 1.10.
- **1.10:** निरोधः, "the end"; the word can mean stopping or a bar, and Shankara reads it as a bar for those who do not
  know (अविदुषां निरोधः, printed p. 245).
- **1.11:** the five feet, twelve shapes, seven wheels and six spokes are not explained in the verse; Shankara and MM
  supply seasons, months and divisions of time. पुरीषिणम् is "full of water", as Shankara explains it (उदकवन्तम्). The
  line keeps the numbers and supplies "(a chariot of)". The stored text has उ परे, "others", which Shankara also takes
  as other knowers (printed p. 246). The Rigveda verse (1.164.12) reads उपरे, "in the lower", as MM notes and
  translates; our line gives the stored text.
- **1.12:** "these seers" are, in Shankara's reading, those who see everything as breath; for them even an offering in
  the dark half is made in the bright.
- **1.13:** the day and night rule is the text's own, kept plainly without softening.
- **2.2 and 2.3:** बाणम्, "this body", following Shankara; MM objects that the word means arrow or harp and
  Shankara's sense has no authority, though he translates "body" in the end.
- **2.8 and 2.9:** "(of offerings)" is Shankara's, and चरितं सत्यम्, "true conduct", is in his reading the true
  working of the breaths. तेजसा is "in your might", as he explains it (वीर्येण). अन्तरिक्षम् is "the space between",
  here and in 5.4 and 5.7, as in the library's other Upanishads.
- **2.11:** सत्पतिः is "the lord of all that is", the first of Shankara's two readings; the other is "the good lord".
  व्रात्य and एकर्षि kept by name; Shankara's explanation of व्रात्य is, in MM's word, doubtful. मातरिश्व is the
  stored irregular vocative; MM notes the variant मातरिश्वनः would change the sense.
- **3.2:** ब्रह्मिष्ठः is "foremost in Brahman", as in Brihadaranyaka 3.1.2; Shankara: one who knows Brahman to the
  highest degree (अतिशयेन त्वं ब्रह्मवित्).
- **3.3:** मनोकृतेन, "by the mind's doing", the deeds that bring breath into the body, as Shankara and MM take it. The
  shadow is the person's own, as Shankara reads it (printed p. 261), not one cast on the person.
- **3.5:** सप्तार्चिषः, "the seven flames", the eyes, ears, nostrils and mouth in Shankara and MM; the line keeps the
  number. समान is "the even breath", from its carrying food evenly.
- **3.6:** "(divisions)" is Shankara's word (भेदाः); the branch channels, प्रतिशाखानाडी, are the seventy-two thousand.
  The channel counts are kept as stated; the arithmetic does not settle the total, as MM notes.
- **3.11 and 3.12:** न हीयते is "is not cut off", as Shankara explains it (न छिद्यते). विभुत्वम् is "lordship": he
  takes it as breath, like an emperor, setting its workings in five places, which goes back to 3.4.
- **4.2:** परे देवे मनसि, "in the highest god, the mind", as Shankara reads it.
- **4.3 and 4.4:** the three fires are kept by name; in 4.4 Brahman is, in Roer's note, heaven. 4.3 plays on प्रणयन,
  "leading out", and प्राण, "breath", which English cannot carry.
- **4.8:** मात्रा, "measure", the subtle element answering to each gross one, as Roer gives it.
- **4.9 and 4.11:** विज्ञानात्मा is "the self that knows", as Shankara explains it (विज्ञातृस्वभाव). In 4.9 the second
  sentence is the part Basu's print brackets as not in Madhva's text; the meaning follows the stored text.
- **4.10:** अलोहितम् is literally "without redness"; "without color" is Shankara's sense.
- **5.3 to 5.5:** "one measure", "two measures", "three measures" kept without naming the sounds a, u and m, which
  Shankara supplies.
- **5.4 and 5.5:** संपद् with the locative is "becomes one with" here (in 3.9, of the senses and the mind, it is
  "gathered into"): Shankara has the one who meditates come to be the mind itself, with a mind gathered to one point
  (एकाग्रतयात्मभावं गच्छति).
- **5.5:** जीवघनात्परात्परम् is a comparison, "higher than this high mass of life", as Shankara reads it. पुरिशयम् is
  "who lies in the town"; the town is the body, which the line adds in parentheses.
- **5.6:** अनविप्रयुक्ताः is a double negative, which Shankara opens as "not un-separated" (printed p. 287), so the
  measures are linked yet used separately, and as such subject to death. MM also puts the separate use on the mortal
  side. We are not sure that only one construction is possible, and say so here and not in the line: the doubt is about
  how the words join. The Sanskrit itself is firm, and the status stays `witness-checked`.
- **6.4:** कर्मलोका read as "works, and worlds", as Roer gives it, so the sixteen parts count holds. The base sets the
  parts in the nominative (श्रद्धा, वायुः, आपः), as what arises from breath; the sense is the same with the witnesses'
  श्रद्धां.
- **6.5:** भवति is "becomes"; Shankara (printed pp. 303 to 304) and MM apply it to the one who knows, whom the line
  supplies in parentheses.

## How to use a line

0. **Only where the audience shares the tradition** (Rajesh Namase, 2026-11-09). The Prashna is a book of questions
   about creation, breath, sleep, Om and the self, and it rests on the Upanishads' own belief; in a mixed-faith
   thread, use the references in `../../../sayings/` instead.
1. Pick a line from Index A for a group, or from Index B for your own decisions; open the prashna file, copy the
   Sanskrit exactly, and give the reference and our meaning in the same message. Quote only the line the row gives,
   unless the row says otherwise.
2. Format: `Prashna 6.1: "समूलो वा एष परिशुष्यति योऽनृतमभिवदति तस्मान्नार्हाम्यनृतं वक्तुम्" (who speaks untruth dries up, root and all, so I must not speak untruth).`
3. Hard lines apply: a line supports the point and never labels a person. The book has breath warn the
   other powers against delusion (2.3), says one who speaks untruth dries up root and all (6.1), and speaks of ignorance
   crossed over (6.8); never point any of these at anyone.
4. **Breath, sleep and death are the subjects of this book.** Its passages on breath in the body, on sleep and dreams
   and on what follows death are teaching within the tradition, not medical advice, and never a word to hand to
   someone who is grieving, ill or in crisis as if their loss or pain did not matter. The passages that read worst
   that way are in the do-not-use list below; others carry no caution but are still not for a bereaved friend.

## Index A: for groups (each passage witness-checked or better; meanings are ours)

| Situation in a thread | Passage | Line to quote | Our meaning |
|---|---|---|---|
| Opening a study group: ask freely, and the teacher answers only what is known | **1.2** | यथाकामं प्रश्नान्पृच्छत यदि विज्ञास्यामः सर्वं ह वो वक्ष्याम | The seer said to them: Live here a year more with discipline, chastity and faith, then ask your questions as you wish; if we know, we will tell you everything. Quote this part only; the passage first asks for a year of discipline, chastity and faith |
| Character in a group that shares the tradition: nothing crooked, false or deceitful | **1.16** | न येषु जिह्ममनृतं न माया चेति | That stainless world of Brahma belongs to those in whom there is no crookedness, no untruth and no deceit. Quote this part only; the whole passage speaks of the stainless world of Brahma, which is the text's own belief and not a promise to make to a person |
| First rain and the hope of food (a monsoon greeting in a group that shares the tradition) | **2.10** | यदा त्वमभिवर्षसि अथेमाः प्राण ते प्रजाः । आनन्दरूपास्तिष्ठन्ति कामायान्नं भविष्यतीति | When you rain down, breath, these creatures of yours stand full of joy, thinking there will be food as they wish. The whole verse, from the praise of breath; it is a prayer of thanks, not a forecast |
| A closing prayer for guarding and wisdom, in a group that shares the tradition | **2.13** | मातेव पुत्रान्रक्षस्व श्रीश्च प्रज्ञां च विधेहि न इति | All this is in the power of breath, whatever stands in the third heaven; guard us as a mother guards her children, and give us prosperity and wisdom. Quote the second half only; the first half says all this is in the power of breath |
| Welcoming a hard question that goes beyond the usual questions | **3.2** | तस्मै स होवाचातिप्रश्नान्पृच्छसि ब्रह्मिष्ठोऽसीति तस्मात्तेऽहं ब्रवीमि | He said to him: You ask questions beyond questioning; you are foremost in Brahman, so I will tell you. The whole passage; Pippalada answers because the questioner knows Brahman so well |
| Rest at the end of the day: birds coming home to their tree | **4.7** | स यथा सोम्य वयांसि वासोवृक्षं संप्रतिष्ठन्त एवं ह वै तत्सर्वं पर आत्मनि संप्रतिष्ठते | As birds, my dear, come to rest in the tree where they roost, so all this comes to rest in the highest self. The whole passage; in its place it answers where everything rests in sleep. Not for a death |
| Saying I do not know instead of bluffing | **6.1** | समूलो वा एष परिशुष्यति योऽनृतमभिवदति तस्मान्नार्हाम्यनृतं वक्तुम् | Then Sukesha Bharadvaja asked him: Sir, Hiranyanabha of Kosala, a king's son, came up to me and put this question: Bharadvaja, do you know the person of sixteen parts? I said to the young man: I do not know it. If I knew it, why would I not tell you? Who speaks untruth dries up, root and all, so I must not speak untruth. He went away in silence, mounting his chariot. I ask you: where is that person? Quote this part only; Sukesha says it about himself, and the drying up root and all is never to be pointed at another person |
| Thanking a teacher (Teachers' Day, Guru Purnima) | **6.8** | त्वं हि नः पिता योऽस्माकमविद्यायाः परं पारं तारयसीति | They honored him and said: You are our father, who carries us across to the far shore of our ignorance. Homage to the highest seers, homage to the highest seers. Quote this part only; the students say it to Pippalada at the end of the book |

## Index B: personal counsel (for one's own decisions; not for quoting at a person)

| Situation | Passage | Line | Our meaning |
|---|---|---|---|
| Seeking the self with discipline, faith and knowledge (one's own resolve) | **1.10** | अथोत्तरेण तपसा ब्रह्मचर्येण श्रद्धया विद्ययात्मानमन्विष्यादित्यमभिजयन्ते | But those who seek the self by the northern path, with discipline, chastity, faith and knowledge, win the sun; this is the dwelling of the breaths, the deathless, the fearless, the highest goal, and from it they do not return, for this is the end. On this there is a verse. Quote the first sentence only; the northern path and not returning are the text's own belief, never a promise to press on someone bereaved, ill or in crisis |
| Wanting a truthful life, with discipline held firm | **1.15** | येषां तपो ब्रह्मचर्यं येषु सत्यं प्रतिष्ठितम् | Those who keep this rule of Prajapati produce a pair, and theirs alone is this world of Brahma, who have discipline and chastity and in whom truth is established. Quote this part only; the passage ties it to producing a pair and to the world of Brahma, so it stays private counsel. The rule of Prajapati is the one on sex by day and by night in 1.13 |
| The senses and speech all follow the breath, as bees follow their king | **2.4** | तद्यथा मक्षिका मधुकरराजानमुत्क्रामन्तं सर्वा एवोत्क्रामन्ते तस्मिंश्च प्रतिष्ठमाने सर्वा एव प्रातिष्ठन्त | Out of pride it made as if to rise up and go out; as it went out, all the others went out, and as it settled, all the others settled, as bees go out when their king goes out and settle when he settles. So speech, mind, eye and ear, pleased, praise breath. Quote the bee image only; it is about breath in the body, not advice about leading people |
| Everything held together in one place, as spokes in the hub of a wheel | **2.6** | अरा इव रथनाभौ प्राणे सर्वं प्रतिष्ठितम् | As spokes are fixed in the hub of a wheel, so everything is fixed in breath: the Rig verses, the Yajus formulas, the Saman chants, the sacrifice, the warrior order and the priestly order. Quote the first half only; the second half lists the Vedas, the sacrifice and the warrior and priestly orders |
| Breath born from the self, spread like a shadow, coming by the mind's doing | **3.3** | आत्मन एष प्राणो जायते । यथैषा पुरुषे च्छायैतस्मिन्नेतदाततं मनोकृतेनायात्यस्मिञ्शरीरे | This breath is born from the self; as a shadow goes with a person, so this is spread over the self, and by the mind's doing it comes into this body. The whole passage; how the mind's doing works is Shankara's reading (see Meanings) |
| Turning inward: the self is in the heart | **3.6** | हृदि ह्येष आत्मा | The self is in the heart; there are a hundred and one channels there, a hundred (divisions) for each, and seventy-two thousand branch channels for each of those, and in these the through-breath moves. Quote the first words only; the rest counts channels in the body, and the arithmetic does not settle the total (see Meanings) |
| Sleep coming on: the rays gather in, as at sunset | **4.2** | यथा गार्ग्य मरीचयोऽर्कस्यास्तं गच्छतः सर्वा एतस्मिंस्तेजोमण्डल एकीभवन्ति | He said to him: Gargya, as the rays of the setting sun all become one in that circle of light, and spread out again and again as it rises, so all this becomes one in the highest god, the mind. Then this person does not hear, see, smell, taste or touch, does not speak, take, enjoy, let go or move; they say, this person sleeps. Quote the sunset image only; the passage goes on to list what a sleeping person does not do. It is not medical advice about sleep |
| Dreams replaying what was seen and heard in the day | **4.5** | यद्दृष्टं दृष्टमनुपश्यति श्रुतं श्रुतमेवार्थमनुशृणोति | Here this god enjoys its greatness in dream. What was seen, it sees again; what was heard, that very thing it hears again; what was experienced in other places and directions, it experiences again and again. Seen and unseen, heard and unheard, experienced and not experienced, real and unreal, it sees all; it, being all, sees. Quote this part only; the passage also claims seen and unseen, real and unreal are all seen in dream |
| Deep sleep with no dreams, and the happiness of it | **4.6** | स यदा तेजसाभिभूतो भवति । अत्रैष देवः स्वप्नान्न पश्यत्यथैतदस्मिञ्शरीरे एतत्सुखं भवति | When it is overcome by light, this god sees no dreams; then this happiness arises in this body. The whole passage; it describes deep sleep and is not a treatment for poor sleep |
| Acts rightly done, outer, inner and middle: the knower does not waver | **5.6** | क्रियासु बाह्याभ्यन्तरमध्यमासु सम्यक्प्रयुक्तासु न कम्पते ज्ञः | The three measures, linked to one another yet used separately, are subject to death; when the outer, inner and middle acts are rightly done, the knower does not waver. Quote the second half only; how the words of the first half join is uncertain (see Meanings). The three measures are the measures of Om, so it belongs to a practice within the tradition |
| Name and form loosening, as rivers reach the sea | **6.5** | स यथेमा नद्यः स्यन्दमानाः समुद्रायणाः समुद्रं प्राप्यास्तं गच्छन्ति भिद्येते तासां नामरूपे समुद्र इत्येवं प्रोच्यते | As these flowing rivers, bound for the sea, reach the sea and vanish, their name and form broken, and are called simply the sea, so these sixteen parts of the one who sees, bound for the person, reach the person and vanish, their name and form broken, and are called simply the person. (Who knows this) becomes without parts and deathless. On this there is this verse: Quote the river image only; the passage goes on to the sixteen parts and the deathless, the text's own belief. Never press it on someone newly bereaved |
| A teacher marking the limit of what is known | **6.7** | तान्होवाचैतावदेवाहमेतत्परं ब्रह्म वेद नातः परमस्तीति | He said to them: This far I know this highest Brahman; there is nothing beyond it. The whole passage; Pippalada says it of the highest Brahman, so it is a model of candor for one's own teaching, not a verdict to lay on another tradition |

## Do not use in groups

These passages stay readable in the Reading Room. Since 2026-12-29 the 21 passages named under "Caution lines" below
the table each carry a "Do not use in groups" line in their block, with its row in `docs/caution-labels.tsv`; the other
passages in the table have none, for the reasons given there. Three passages carry a `Guide: yes` line; the text's `reading` layer keeps every other passage out of guidance until a passage
is chosen for the Guide. Index A quotes only the part its row gives where a row below covers the rest of a passage.

| Passages | Why |
|---|---|
| 1.1, 1.3, 2.1, 3.1, 4.1, 5.1, 6.2, 6.3 | The arrival of the six students, the questions themselves and the setting of the last answer: they make sense only inside the dialogue and are in no index. 6.1 is in Index A for its honesty line only |
| 1.4 to 1.8, 1.11, 1.14 | Creation from matter and breath, the sun and the moon, the year as a father with five feet and twelve shapes, food and seed: the book's own account of how creatures are born, religion-specific and no counsel for a group. Readable, never guidance |
| 1.9 | The southern path: those who honor sacrifice and public works win the world of the moon and come back again, and seers who want offspring take that path. Rebirth and ritual reward stated as fact. Never guidance |
| 1.10 | The northern path and not returning: in Index B as private counsel only, for the discipline, faith and knowledge it names. Said to someone bereaved or ill it presses a belief on them |
| 1.12 | Offerings made in the bright half of the month and in the dark half: ritual timing. Religion-specific |
| 1.13 | Joining in love by day spills the breath, and by night is chastity itself: a rule about sex stated as fact. Never guidance, and never a word about anyone's marriage |
| 1.15 | Producing a pair and the world of Brahma for those in whom truth stands firm: in Index B as private counsel only. The rule of Prajapati it names is the one on sex by day and by night in 1.13. Read as a promised reward it misleads |
| 1.16, first part; 2.13, first half; 6.8, second sentence | The stainless world of Brahma, all this in the power of breath in the third heaven, and homage to the highest seers: each passage is in Index A for the part its row quotes, and the rest is the text's own belief or praise. Quote only as Index A gives it |
| 2.2, 2.3 | The powers boasting that they hold the body up, and breath telling them not to fall into delusion: aimed at anyone, the second is an insult, and the word for the body rests on Shankara's reading (see Meanings). No index |
| 2.5 to 2.9, 2.11 | Breath praised as fire, sun, rain, Indra and Rudra, as the eater of all and as father: deity praise, religion-specific. 2.6 is in Index B for its first half only; its second half names the warrior and priestly orders. 2.7 speaks of moving in the womb and being born again, and 2.8 of offerings for the fathers |
| 2.12 | Make kind your form in speech, ear, eye and mind; do not go out: a prayer that breath not leave the body. To someone ill or in crisis it can read as a plea against dying. Never guidance |
| 3.4, 3.5, 3.8 | Breath setting the other breaths in place like an emperor his officers, the breaths in the organs of excretion and generation, the seven flames, and the deity in the earth: close teaching about the body. The emperor image is not advice about managing people, and none of it is medical advice |
| 3.7, 3.9, 3.10 | By good deeds to the good world and by bad deeds to the bad, born again when the light is stilled, and led to the world resolved on by the thought at death: rebirth stated as fact. Said to the bereaved it judges the dead, and to someone ill or in crisis it frightens. Never guidance |
| 3.11, 3.12 | Who knows breath, their line of offspring is not cut off and they become deathless; who knows its origin and working wins the deathless: promised results. Read as a guarantee they mislead. Never guidance |
| 4.3, 4.4 | The breath-fires waking in the town, named for the three ritual fires, with the mind as sacrificer led day by day to Brahman: ritual names and a promised fruit. Religion-specific |
| 4.5, 4.6 | Dreams that bring back what was lived through, and the happiness of dreamless sleep: both in Index B as private counsel only. Said to someone whose dreams bring back a painful event, 4.5 makes light of it; 4.6 is no health advice and no comfort for someone sleepless, ill, grieving or longing not to wake |
| 4.8 | The long list of elements, senses, organs and powers, including the organ of generation and the organ of excretion: technical teaching, and no line for a group |
| 4.9 to 4.11 | The seer and hearer resting in the highest imperishable self, and who knows it knows all and becomes all: a teaching on the self with a promised result. The second sentence of 4.9 is bracketed in Basu's print as not in Madhva's text (see Meanings), so it stays out of Index A. Never guidance |
| 5.1 to 5.5, 5.7 | Meditating on Om measure by measure and winning this world, the world of the moon or the world of Brahma, returning again, and being freed from evil as a snake from its skin: religion-specific practice with promised results and rebirth. 5.6 is in Index B as private counsel only. Never guidance, and never a promise to a person |
| 6.4 | The sixteen parts created in order, breath, faith, space, air, light, water, earth, senses, mind, food, strength, discipline, sacred verses, works, worlds and name: close teaching, and the count rests on a reading (see Meanings) |
| 6.5, second part; 6.6 | The sixteen parts vanishing into the person, without parts and deathless, and knowing the person so that death may not trouble you: 6.5 is in Index B for the river image only, and 6.6 stays out of the indexes. Never to someone bereaved, ill or in crisis, and never as an answer to whether to go on living |
| 6.7 | This far I know the highest Brahman; there is nothing beyond it: in Index B as a teacher's candor about a limit. Quoted at another tradition it becomes a verdict and starts a fight |
| 1.8, 2.2, 2.3, 2.11, 3.5, 3.6, 4.2, 4.8, 5.3 to 5.5, 6.4 | Our line rests on a commentator or a word is obscure (golden, the body, the vratya, the seven flames, the channel counts, the highest god the mind, measure, the unnamed measures of Om, works and worlds; see Meanings): kept out of Index A, and quoted, if at all, with that said. No caution line needed for this |

**Caution lines (2026-12-29).** All 67 passages were read again, and each row above was tested against its passage:

- **Carry a line (21):** 1.9, 1.10, 1.13, 1.15, 2.12, 3.7, 3.9 to 3.12, 4.5, 4.6, 4.10, 4.11, 5.3 to 5.5, 5.7 and 6.5 to
  6.7. The lines on 4.5 and 4.6 are new, found in this reading.
- **In Index A, so no line:** 1.16, 2.13, 4.7, 6.1 and 6.8. Quote each only as its Index A row says.
- **Only religion-specific or technical, which rules 0 and 4 cover, as in the Kaivalya:** 1.4 to 1.8, 1.11, 1.12, 1.14, 2.5
  to 2.9, 2.11, 3.4, 3.5, 3.8, 4.3, 4.4, 4.8, 4.9, 5.2 and 6.4. None makes a promise or a threat to a person or speaks of
  what follows a death.
- **The story and the questions:** 1.1, 1.3, 2.1, 3.1, 4.1, 5.1, 6.2 and 6.3, and also 2.2 and 2.3, where breath speaks to
  the other powers and to no person; rule 3 covers pointing 2.3 at anyone.

**Guide lines.** Three passages carry a `Guide: yes` line: 1.2, 1.16 and 6.1 (chosen by Rajesh Namase, 2026-12-29), each linked
from `MAP.md` under the situations it answers.

## Corrections log

- **Caution lines (2026-12-29).** 21 passages carry a "Do not use in groups" line, with 19 rows in
  `docs/caution-labels.tsv`, and the do-not-use list has a new row for 4.5 and 4.6. No Sanskrit, English or status
  changed.
- **Second scan, two new reads (2026-12-22).** The stage 5 review, by a fresh-context reviewer, found that the stored text
  departed from its own base print and that the `wg1059` scan had lost dots which this README had blamed on the print.
  Reader B and reader C, two more fresh-context agents, then read all 67 passages from the second scan of the same print
  (archive.org `dli.ernet.496569`), each without seeing the stored text or the other's work. They match on every letter
  and mark. The text now follows them in 32 passages, each change named on its Check line:
  - **Regular sandhi restored,** where an ending had been taken from the witnesses and logged as a misprint of the base:
    1.9 and 1.12 एत ऋषयः; 3.4 विनियुङ्क्त एतान्; 4.7 संप्रतिष्ठन्त एवं; 4.9 परेऽक्षर आत्मनि.
  - **Marks the print does not have, removed:** 2.4, 2.5, 3.4, 4.2, 4.3, 4.11 and 6.6 (visarga), 6.4 (the anusvara of
    श्रद्धां); listed under Edition and conventions.
  - **Marks the print has, restored:** 3.4 संनिधत्ते; 3.8 पृथिव्यां; 5.1, 5.2 and 5.7 ओंकार.
  - **Letters:** 2.4 स्तुन्वन्ति for स्तुवन्न्ति; 3.6 शतमेकैकस्या for शतमैकैकस्या; 3.12 आयतिं for आयातिं; 6.1 अब्रवं for
    अब्रुवं, both "I said", the first the regular form.
  - **Spelling and joining as printed:** 2.10 अभिवर्षसि / अथेमाः; ञ्श in 3.1, 3.3 and 4.6; anusvara for a class nasal in
    4.1, 4.7, 4.8, 4.9, 4.11, 5.3, 5.4, 5.5 and 6.3; 1.6 उदयन्यत्, 3.5 चक्षुःश्रोत्रे and 4.5 अर्थमनुशृणोति in one.
  - **Numbers:** ॥ N ॥ written at 3.9, 3.12 and 4.9 too, as the library's rule asks; the print has none at seven passages,
    and the five this README named left out 5.1 and 6.6.
- **Witness records corrected (2026-12-22).** Two more checkers opened every cited page of Roer's and Basu's prints. Of 67
  claims each, 17 about Roer and 14 about Basu were wrong and 3 and 4 incomplete; all are rewritten on the Check lines.
- **Statuses reset from the new evidence (2026-12-22):** 31 `print-checked` and 36 `witness-checked`, where this README
  had 3 and 64. 1.5, which the review found marked too high on `wg1059`, where its dots are lost, is `print-checked` on
  the second scan; 3.9 goes down to `witness-checked`, since Roer reads ह वै there. The earlier Check lines gave 3, 45
  and 19 passages for the reads that matched, differed at marks and differed at a letter, not the 21, 29 and 17 this
  README stated.
- **Meanings revised (2026-12-22),** sixteen lines: 1.8, 2.2, 3.10 (supplied words marked), 1.9 and 1.15 ("only" and
  "alone", for एव), 1.11 (the stored उ परे, "others"), 2.1 (कतरे, "which of them"), 3.2 (no "but" in the Sanskrit), 3.3
  (the person's own shadow), 4.3 (a clause not in the text dropped), 4.3 and 4.4 (the names of the breaths as in prashna
  3), 5.3 and 6.4 ("discipline", "chastity", as in prashna 1), 5.5 (the comparison, and "the world of Brahma"), 5.6 (the
  double negative) and 6.5 ("becomes", said of the one who knows). Index rows repeat the changed lines.
- **Superseded by the entries above, kept for the record. Ingest (2026-12-14):** two fresh-context agents read every
  passage from the page images of `wg1059`, each without seeing the other's work. The marks that scan does not show were
  supplied from the witnesses, and these were logged as misprints of the base and changed: 1.9 and 1.12 एत; 3.4
  विनियुङ्क्त; 4.7 सप्रतिष्ठन्त and सप्रतिष्ठते; 4.9 परेऽक्षर and सप्रतिष्ठते; 4.11 सप्रतिष्ठन्ति; 6.1 अब्रव and कासौ.
  None is a misprint: the endings are regular sandhi, and the clear scan shows the lost dots and the क्वासौ.
- **Conventions applied to the print** (listed under Edition and conventions): ꣳ written ं; passage numbers written ॥ N ॥,
  seven of them missing in the print.
- **2026-12-27, outside reading.** An outside reader wrote out a meaning of every passage from the Sanskrit and
  compared it with ours. A fresh reader checked each point against the Sanskrit and the commentary printed with the
  base text. Of 30 points, 1 was accepted, 19 in part and 10 rejected. The sense changed in 2.9 ("in your might") and
  3.12 (lordship). English changed in many other passages, in wording: words of the commentary now stand in
  parentheses, words that had been lost are back, and runs of words shared with the old translations are broken. No
  Sanskrit letter and no status changed.
- **2026-12-29, released.** Rajesh Namase, 2026-12-29: "Go", on the question to put the Mundaka, Mandukya and Prashna on
  the live site.

## Not yet done

- **Guide lines:** any beyond the three of 2026-12-29 are Rajesh Namase's choice.
- **Cover:** painted (2026-12-29): six seekers with fuel in their hands (1.1).
