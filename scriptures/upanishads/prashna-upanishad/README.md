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
the overnight run). Stage 3 (meanings) done 2026-12-14: every passage has our one-line English (see Meanings below). Stage 4 (indexes)
done 2026-12-15: Index A (8 passages), Index B (12 rows) and the do-not-use list below, with MAP rows where the fit
is clear, and an introduction drafted for Rajesh Namase's approval. No caution line has been written into a verse
file and no passage carries a `Guide: yes` line yet. The text is registered in `docs/texts.json` with
`released: false`: no guide lines or cover yet, and the introduction is a draft.

**Name.** The print titles only the commentary (प्रश्नोपनिषद्भाष्यम्) and never the Upanishad on its own, so the
registry carries no Devanagari title for it (`sa: null`) until a print that names it is read.

**Layer.** Registered in the `reading` layer, so no passage is offered as guidance until a passage is chosen for the
Guide with a `Guide: yes` line.

## Introduction (draft for Rajesh Namase's approval, 2026-12-15)

*Written 2026-12-15 for the text's Reading Room page. It goes live only once approved.*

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
> their king (2.4). Breath divides five ways and stands in the heart, where the channels run (3.5 and 3.6). In sleep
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
> crisis. One spelling to know: the base print writes the word for Om without the nasal in 5.1, 5.2 and 5.7, where
> both witnesses write it with the nasal, and the stored text keeps the base print.

## Numbering

Prashna and passage (`Prashna 3.6`), in the numbering of Shankara's text: 16, 13, 12, 11, 7 and 8 passages, 67 in all,
the count of Roer's and Basu's prints too. The base print sets no number at 3.9, 3.12, 4.9, 5.7 and 6.8; they are
numbered by their place, as the witnesses number them, and each Check line says so. Passage 4.10 includes its quoted
verse unnumbered, and तदक्षरम् is 4.11, as in both witnesses.

## Edition and conventions

- **Base:** the mantras of the Prashna in the 1910 Vani Vilas print of Shankara's commentary (below), printed in large
  type among the commentary, printed pp. 238 to 305. Only the mantra text is taken; the commentary is not stored.
- **Two reads.** Every passage was read from the page images twice, independently (2026-12-14): reader A and reader B,
  separate agents in fresh context, each given only the page images and the page map, and neither seeing the other's
  transcription. The two reads match on 21 passages; on 29 more they agree on every letter and differ only at a mark the
  scan does not show or shows half; they differ at a letter on 17, each settled by the witnesses and noted on the
  passage's Check line.
- **Marks the scan does not show.** As in the Katha in the same volume, the base print often prints no anusvara or
  visarga where the grammar and the witnesses have one, and often only one dot of a visarga. Both readers transcribed
  only what the page shows and listed each expected mark. A visarga of which one dot is printed is written ः. The
  missing marks are supplied in the stored text where the witnesses have them, each named on its passage's Check line.
  A passage with a supplied mark is at most `witness-checked`, since the stored text then differs from what the page
  shows.
- **Spelling and word division follow the print**, including its ओकार for ओङ्कार in 5.1, 5.2 and 5.7, where both
  witnesses write the ङ. The witnesses differ in spelling throughout: Roer doubles consonants after a reph, writes
  class nasals for anusvara and व for ब; Basu writes the Vedic nasal sign in places. Such differences are not listed
  one by one; a Check line names only readings that differ in words.
- **Line breaks** follow the print. A hyphen at a line end is the print's; the print also breaks a word across a line
  without one.
- **Marks:** each passage ends ॥ N ॥ in Devanagari digits, as the library writes them, also where the print's number
  is missing; the print's dandas inside a passage are kept.
- **Not stored:** Shankara's commentary and the colophons of each prashna.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *Works of Sri Sankaracharya* vol. 4 (Isha, Kena, Katha and Prashna with Shankara's commentary), Vani Vilas Press, Srirangam, 1910, archive.org `wg1059` (edition `vani-vilas-sankara-works-4-1910`), the Prashna mantras on printed pp. 238 to 305 (leaves 257 to 324), read from the page images | Public domain (published 1910); the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | *The Isa, Kena, Katha, Prasna, Munda, Mandukya Upanishads* with Shankara's commentary, ed. E. Roer, Bibliotheca Indica vol. 8, Calcutta, 1850, archive.org `in.ernet.dli.2015.345131`, the Prashna mantras on PDF pp. 166 to 261, page images read once | Public domain; compared, nothing copied beyond what the base holds |
| Witness | *Isa, Kena, Katha, Prasna, Mundaka and Mandukya Upanisads*, ed. B. D. Basu, with Madhva's commentary, Panini Office, Allahabad, 1911, archive.org `isakenakathapran00basu`, the Prashna mantras on PDF pp. 161 to 211, page images read once | Public domain; Madhva's recension, whose variants are recorded and never adopted |

No e-text was used. Reference-only e-texts (GRETIL, TITUS, BORI) were not consulted for the text.

## Verification

| Status | Count |
|---|---|
| print-checked | 3 (both reads match letter for letter, no mark supplied, no correction: 1.3, 1.5, 3.9) |
| witness-checked | 64 (a supplied or half-printed mark, a letter settled or corrected from the witnesses, or a recorded variant with the base kept) |
| single-source | 0 |
| doubtful | 0 |

**Recorded readings of the witnesses, the base kept,** are named on each passage's Check line. The largest: 4.9, where
Basu prints स परेऽक्षरे आत्मनि संप्रतिष्ठते in square brackets, its gloss saying the words are not in Madhva's text;
5.1, 5.2 and 5.7, where both witnesses write ओङ्कार for the base's ओकार; and the places where Roer or Basu reads a
different verb form (for example 1.2 पृच्छथ for पृच्छत).

## Meanings

Each passage carries one line of our own plain English (`EN (ours)`), written fresh from the Sanskrit on 2026-12-14 and
then checked against two public-domain translations: F. Max Müller, *The Upanishads* part 2, Sacred Books of the East
15 (Oxford, 1884), the Prashna on printed pp. 271 to 286 (archive.org `p2upanishads00mluoft`), cited below as MM; and
E. Roer, *The Taittiriya, Aitareya, Svetasvatara, Kena, Isa, Katha, Prasna, Mundaka and Mandukya Upanishads*,
Bibliotheca Indica 15 (Calcutta, 1853), the Prashna on printed pp. 123 to 141 (archive.org `10248668bsb`), which
follows Shankara's commentary and is cited as Roer. Both were read whole from their text layers. No wording is taken
from either, and no translation still in copyright was consulted. Both number the passages as stored here (67).

Conventions: आत्मन् is "self" and the self is "it"; ब्रह्म is "Brahman" and ब्रह्मलोक "the world of Brahma"; प्राण is
"breath" throughout, even in prashna 1 where it stands against रयि, "matter"; मात्रा is "measure". Where the Sanskrit's
pronoun is masculine but refers to anyone, the line says "that person" or "they".

**Where the passage is ambiguous or the line rests on Shankara's commentary** (our line gives the plainest sense the
words defend, and the stored text is Shankara's):

- **1.8:** हरिणम्, "golden", following MM; Shankara reads "rayed" or "carrying away". परायणम्, "highest to rise to",
  is loose, as MM's rendering is.
- **1.10:** निरोधः, "the end"; the word can mean stopping, and Shankara reads the final resting place of no return.
- **1.11:** the five feet, twelve shapes, seven wheels and six spokes are not explained in the verse; Shankara and MM
  supply seasons, months and divisions of time. The line keeps the numbers. MM notes the Rigveda verse (1.164.12)
  reads उपरे विचक्षणम् where the stored text has परे विचक्षणम्.
- **1.13:** the day and night rule is the text's own, kept plainly without softening.
- **2.2 and 2.3:** बाणम्, "this body", following Shankara; MM objects that the word means arrow or harp and
  Shankara's sense has no authority, though he translates "body" in the end.
- **2.11:** व्रात्य and एकर्षि kept by name; Shankara's explanation of व्रात्य is, in MM's word, doubtful. मातरिश्व is
  the stored irregular vocative; MM notes the variant मातरिश्वनः would change the sense.
- **3.3:** मनोकृतेन, "by the mind's doing", the deeds that bring breath into the body, as Shankara and MM take it.
- **3.5:** सप्तार्चिषः, "the seven flames", the eyes, ears, nostrils and mouth in Shankara and MM; the line keeps the
  number. समान is "the even breath", from its carrying food evenly.
- **3.6:** the channel counts are kept as stated; the arithmetic does not settle the total, as MM notes.
- **4.2:** परे देवे मनसि, "in the highest god, the mind", as Shankara reads it.
- **4.3 and 4.4:** the three fires are kept by name; in 4.4 Brahman is, in Roer's note, heaven.
- **4.8:** मात्रा, "measure", the subtle element answering to each gross one, as Roer gives it.
- **4.9:** the second sentence is the part Basu's print brackets as not in Madhva's text; the meaning follows the
  stored text.
- **5.3 to 5.5:** "one measure", "two measures", "three measures" kept without naming the sounds a, u and m, which
  Shankara supplies.
- **6.4:** कर्मलोका read as "works, and worlds", as Roer gives it, so the sixteen parts count holds.

## How to use a line

0. **Only where the audience shares the tradition** (Rajesh Namase, 2026-11-09). The Prashna is a book of questions
   about creation, breath, sleep, Om and the self, and it rests on the Upanishads' own belief; in a mixed-faith
   thread, use the references in `../../../sayings/` instead.
1. Pick a line from Index A for a group, or from Index B for your own decisions; open the prashna file, copy the
   Sanskrit exactly, and give the reference and our meaning in the same message. Quote only the line the row gives,
   unless the row says otherwise.
2. Format: `Prashna 6.1: "समूलो वा एष परिशुष्यति योऽनृतमभिवदति तस्मान्नार्हाम्यनृतं वक्तुम्" (who speaks untruth dries up, root and all, so I must not speak untruth).`
3. Hard lines apply: a line supports the point and never labels a person. The book calls the other powers deluded
   for not believing breath (2.3), says one who speaks untruth dries up root and all (6.1), and speaks of ignorance
   crossed over (6.8); never point any of these at anyone.
4. **Breath, sleep and death are the subjects of this book.** Its passages on breath in the body, on sleep and dreams
   and on what follows death are teaching within the tradition, not medical advice, and never a word to hand to
   someone who is grieving, ill or in crisis as if their loss or pain did not matter. The passages that read worst
   that way are in the do-not-use list below; others carry no caution but are still not for a bereaved friend.

## Index A: for groups (each passage witness-checked or better; meanings are ours)

| Situation in a thread | Passage | Line to quote | Our meaning |
|---|---|---|---|
| Opening a study group: ask freely, and the teacher answers only what is known | **1.2** | यथाकामं प्रश्नान्पृच्छत यदि विज्ञास्यामः सर्वं ह वो वक्ष्याम | The seer said to them: Live here a year more with discipline, chastity and faith, then ask your questions as you wish; if we know, we will tell you everything. Quote this part only; the passage first asks for a year of discipline, chastity and faith |
| Character in a group that shares the tradition: nothing crooked, false or deceitful | **1.16** | न येषु जिह्ममनृतं न माया च | Theirs is that stainless world of Brahma, theirs in whom there is nothing crooked, nothing false and no deceit. Quote this part only; the whole passage speaks of the stainless world of Brahma, which is the text's own belief and not a promise to make to a person |
| First rain and the hope of food (a monsoon greeting in a group that shares the tradition) | **2.10** | यदा त्वमभिवर्षस्यथेमाः प्राण ते प्रजाः । आनन्दरूपास्तिष्ठन्ति कामायान्नं भविष्यतीति | When you rain down, breath, these creatures of yours stand full of joy, thinking there will be food as they wish. The whole verse, from the praise of breath; it is a prayer of thanks, not a forecast |
| A closing prayer for guarding and wisdom, in a group that shares the tradition | **2.13** | मातेव पुत्रान्रक्षस्व श्रीश्च प्रज्ञां च विधेहि न इति | All this is in the power of breath, whatever stands in the third heaven; guard us as a mother guards her children, and give us prosperity and wisdom. Quote the second half only; the first half says all this is in the power of breath |
| Welcoming a hard question that goes beyond the usual questions | **3.2** | तस्मै स होवाचातिप्रश्नान्पृच्छसि ब्रह्मिष्ठोऽसीति तस्मात्तेऽहं ब्रवीमि | He said to him: You ask questions beyond questioning, but you are set on Brahman, so I will tell you. The whole passage; Pippalada answers because the questioner is set on Brahman |
| Rest at the end of the day: birds coming home to their tree | **4.7** | स यथा सोम्य वयांसि वासोवृक्षं सम्प्रतिष्ठन्ते एवं ह वै तत्सर्वं पर आत्मनि सम्प्रतिष्ठते | As birds, my dear, come to rest in the tree where they roost, so all this comes to rest in the highest self. The whole passage; in its place it answers where everything rests in sleep |
| Saying I do not know instead of bluffing | **6.1** | समूलो वा एष परिशुष्यति योऽनृतमभिवदति तस्मान्नार्हाम्यनृतं वक्तुम् | Then Sukesha Bharadvaja asked him: Sir, Hiranyanabha, a prince of Kosala, came to me and asked this question: Bharadvaja, do you know the person of sixteen parts? I said to the young man: I do not know it. If I knew it, why would I not tell you? Who speaks untruth dries up, root and all, so I must not speak untruth. He went away in silence, mounting his chariot. I ask you: where is that person? Quote this part only; Sukesha says it about himself, and the drying up root and all is never to be pointed at another person |
| Thanking a teacher (Teachers' Day, Guru Purnima) | **6.8** | त्वं हि नः पिता योऽस्माकमविद्यायाः परं पारं तारयसीति | They honoured him and said: You are our father, who carries us across to the far shore of our ignorance. Reverence to the highest seers, reverence to the highest seers. Quote this part only; the students say it to Pippalada at the end of the book |

## Index B: personal counsel (for one's own decisions; not for quoting at a person)

| Situation | Passage | Line | Our meaning |
|---|---|---|---|
| Seeking the self with discipline, faith and knowledge (one's own resolve) | **1.10** | अथोत्तरेण तपसा ब्रह्मचर्येण श्रद्धया विद्ययात्मानमन्विष्यादित्यमभिजयन्ते | But those who seek the self by the northern path, with discipline, chastity, faith and knowledge, win the sun; this is the home of the breaths, the deathless, the fearless, the highest goal, and from it they do not return, for this is the end. On this there is a verse. Quote the first sentence only; the northern path and not returning are the text's own belief, never a promise to press on someone bereaved, ill or in crisis |
| Wanting a truthful life, with discipline held firm | **1.15** | येषां तपो ब्रह्मचर्यं येषु सत्यं प्रतिष्ठितम् | Those who keep this rule of Prajapati produce a pair, and theirs is this world of Brahma, theirs in whom discipline and chastity stand firm and in whom truth is established. Quote this part only; the passage ties it to producing a pair and to the world of Brahma, so it stays private counsel |
| The senses and speech all follow the breath, as bees follow their king | **2.4** | तद्यथा मक्षिका मधुकरराजानमुत्क्रामन्तं सर्वा एवोत्क्रामन्ते तस्मिंश्च प्रतिष्ठमाने सर्वा एव प्रातिष्ठन्त | Out of pride it made as if to rise up and go out; as it went out, all the others went out, and as it settled back, all the others settled back, as bees go out when their king goes out and settle when he settles. So speech, mind, eye and ear, pleased, praise breath. Quote the bee image only; it is about breath in the body, not advice about leading people |
| Everything held together in one place, as spokes in the hub of a wheel | **2.6** | अरा इव रथनाभौ प्राणे सर्वं प्रतिष्ठितम् | As spokes are fixed in the hub of a wheel, so everything is fixed in breath: the Rig verses, the Yajus formulas, the Saman chants, the sacrifice, the warrior order and the priestly order. Quote the first half only; the second half lists the Vedas, the sacrifice and the warrior and priestly orders |
| Breath born from the self, spread like a shadow, coming by the mind's doing | **3.3** | आत्मन एष प्राणो जायते । यथैषा पुरुषे च्छायैतस्मिन्नेतदाततं मनोकृतेनायात्यस्मिञ्छरीरे | This breath is born from the self; as a shadow is cast on a person, so this is spread over the self, and by the mind's doing it comes into this body. The whole passage; how the mind's doing works is Shankara's reading (see Meanings) |
| Turning inward: the self is in the heart | **3.6** | हृदि ह्येष आत्मा | The self is in the heart; there are a hundred and one channels there, a hundred branch channels for each, and seventy-two thousand smaller channels for each of those, and in these the through-breath moves. Quote the first words only; the rest counts channels in the body, and the arithmetic does not settle the total (see Meanings) |
| Sleep coming on: the rays gather in, as at sunset | **4.2** | यथा गार्ग्य मरीचयोऽर्कस्यास्तं गच्छतः सर्वाः एतस्मिंस्तेजोमण्डल एकीभवन्ति | He said to him: Gargya, as the rays of the setting sun all become one in that circle of light, and spread out again and again as it rises, so all this becomes one in the highest god, the mind. Then this person does not hear, see, smell, taste or touch, does not speak, take, enjoy, let go or move; they say, it sleeps. Quote the sunset image only; the passage goes on to list what a sleeping person does not do. It is not medical advice about sleep |
| Dreams replaying what was seen and heard in the day | **4.5** | यद्दृष्टं दृष्टमनुपश्यति श्रुतं श्रुतमेवार्थमनु शृणोति | Here this god enjoys its greatness in dream. What was seen, it sees again; what was heard, it hears again as the same thing; what was experienced in other places and directions, it experiences again and again. Seen and unseen, heard and unheard, experienced and not experienced, real and unreal, it sees all; it, being all, sees. Quote this part only; the passage also claims seen and unseen, real and unreal are all seen in dream |
| Deep sleep with no dreams, and the happiness of it | **4.6** | स यदा तेजसाभिभूतो भवति । अत्रैष देवः स्वप्नान्न पश्यत्यथैतदस्मिञ्छरीरे एतत्सुखं भवति | When it is overcome by light, this god sees no dreams; then this happiness arises in this body. The whole passage; it describes deep sleep and is not a treatment for poor sleep |
| A practice held together, not in pieces: the knower unshaken | **5.6** | तिस्रो मात्रा मृत्युमत्यः प्रयुक्ता अन्योन्यसक्ता अनविप्रयुक्ताः । क्रियासु बाह्याभ्यन्तरमध्यमासु सम्यक्प्रयुक्तासु न कम्पते ज्ञः | The three measures, used apart, are subject to death; joined to one another and not separated, used rightly in the outer, inner and middle acts, they leave the knower unshaken. The whole verse; the three measures are the measures of Om (see Meanings), so it belongs to a practice within the tradition |
| Name and form loosening, as rivers reach the sea | **6.5** | स यथेमा नद्यः स्यन्दमानाः समुद्रायणाः समुद्रं प्राप्यास्तं गच्छन्ति भिद्येते तासां नामरूपे समुद्र इत्येवं प्रोच्यते | As these flowing rivers, bound for the sea, reach the sea and vanish, their name and form broken, and are called simply the sea, so these sixteen parts of the one who sees, bound for the person, reach the person and vanish, their name and form broken, and are called simply the person. That one is without parts and deathless. On this there is this verse: Quote the river image only; the passage goes on to the sixteen parts and the deathless, the text's own belief. Never press it on someone newly bereaved |
| A teacher marking the limit of what is known | **6.7** | तान्होवाचैतावदेवाहमेतत्परं ब्रह्म वेद नातः परमस्तीति | He said to them: This far I know this highest Brahman; there is nothing beyond it. The whole passage; Pippalada says it of the highest Brahman, so it is a model of candor for one's own teaching, not a verdict to lay on another tradition |

## Do not use in groups

These passages stay readable in the Reading Room. No caution line has been written into a verse file yet, and no
passage carries a `Guide: yes` line; the text's `reading` layer keeps every passage out of guidance until a passage
is chosen for the Guide. Index A quotes only the part its row gives where a row below covers the rest of a passage.

| Passages | Why |
|---|---|
| 1.3, 2.1, 3.1, 4.1, 5.1, 6.2, 6.3 | The questions themselves and the setting of the last answer: they make sense only inside the dialogue and are in no index. 6.1 is in Index A for its honesty line only |
| 1.4 to 1.8, 1.11, 1.14 | Creation from matter and breath, the sun and the moon, the year as a father with five feet and twelve shapes, food and seed: the book's own account of how creatures are born, religion-specific and no counsel for a group. Readable, never guidance |
| 1.9 | The southern path: those who honor sacrifice and public works win the world of the moon and come back again, and seers who want offspring take that path. Rebirth and ritual reward stated as fact. Never guidance |
| 1.10 | The northern path and not returning: in Index B as private counsel only, for the discipline, faith and knowledge it names. Said to someone bereaved or ill it presses a belief on them |
| 1.12 | Offerings made in the bright half of the month and in the dark half: ritual timing. Religion-specific |
| 1.13 | Joining in love by day spills the breath, and by night is chastity itself: a rule about sex stated as fact. Never guidance, and never a word about anyone's marriage |
| 1.15 | Producing a pair and the world of Brahma for those in whom truth stands firm: in Index B as private counsel only. Read as a promised reward it misleads |
| 1.16, first part; 2.13, first half; 6.8, second sentence | The stainless world of Brahma, all this in the power of breath in the third heaven, and reverence to the highest seers: each passage is in Index A for the part its row quotes, and the rest is the text's own belief or praise. Quote only as Index A gives it |
| 2.2, 2.3 | The powers boasting that they hold the body up, and breath telling them not to fall into delusion: aimed at anyone, the second is an insult, and the word for the body rests on Shankara's reading (see Meanings). No index |
| 2.5 to 2.9, 2.11 | Breath praised as fire, sun, rain, Indra and Rudra, as the eater of all and as father: deity praise, religion-specific. 2.6 is in Index B for its first half only; its second half names the warrior and priestly orders. 2.7 speaks of moving in the womb and being born again, and 2.8 of offerings for the fathers |
| 2.12 | Make kind your form in speech, ear, eye and mind; do not go out: a prayer that breath not leave the body. To someone ill or in crisis it can read as a plea against dying. Never guidance |
| 3.4, 3.5, 3.8 | Breath setting the other breaths in place like a king his officers, the breaths in the organs of excretion and generation, the seven flames, and the deity in the earth: close teaching about the body. The king image is not advice about managing people, and none of it is medical advice |
| 3.7, 3.9, 3.10 | By good deeds to the good world and by bad deeds to the bad, born again when the light goes out, and led to the world resolved on by the thought at death: rebirth stated as fact. Said to the bereaved it judges the dead, and to someone ill or in crisis it frightens. Never guidance |
| 3.11, 3.12 | Who knows breath, their offspring do not perish and they become deathless; who knows its origin and working wins the deathless: promised results. Read as a guarantee they mislead. Never guidance |
| 4.3, 4.4 | The breath-fires waking in the town, named for the three ritual fires, with the mind as sacrificer led day by day to Brahman: ritual names and a promised fruit. Religion-specific |
| 4.8 | The long list of elements, senses, organs and powers, including the organ of generation and the organ of excretion: technical teaching, and no line for a group |
| 4.9 to 4.11 | The seer and hearer resting in the highest imperishable self, and who knows it knows all and becomes all: a teaching on the self with a promised result. The second sentence of 4.9 is bracketed in Basu's print as not in Madhva's text (see Meanings), so it stays out of Index A. Never guidance |
| 5.1 to 5.5, 5.7 | Meditating on Om measure by measure and winning this world, the world of the moon or the world of Brahman, returning again, and being freed from evil as a snake from its skin: religion-specific practice with promised results and rebirth. 5.6 is in Index B as private counsel only. Never guidance, and never a promise to a person |
| 6.4 | The sixteen parts created in order, breath, faith, space, air, light, water, earth, senses, mind, food, strength, austerity, sacred verses, works, worlds and name: close teaching, and the count rests on a reading (see Meanings) |
| 6.5, second part; 6.6 | The sixteen parts vanishing into the person, without parts and deathless, and knowing the person so that death may not trouble you: 6.5 is in Index B for the river image only, and 6.6 stays out of the indexes. Never to someone bereaved, ill or in crisis, and never as an answer to whether to go on living |
| 6.7 | This far I know the highest Brahman; there is nothing beyond it: in Index B as a teacher's candor about a limit. Quoted at another tradition it becomes a verdict and starts a fight |
| 1.8, 2.2, 2.3, 2.11, 3.5, 3.6, 4.2, 4.8, 5.3 to 5.5, 6.4 | Our line rests on a commentator or a word is obscure (golden, the body, the vratya, the seven flames, the channel counts, the highest god the mind, measure, the unnamed measures of Om, works and worlds; see Meanings): kept out of Index A, and quoted, if at all, with that said. No caution line needed for this |

## Corrections log

- **Ingest, two reads (2026-12-14):** reader A and reader B, fresh-context agents, read every passage from the page
  images of the base, each without seeing the other's work, after a page map (prashna to leaves) was drawn from the
  scan. 21 passages match letter for letter, 29 differ only at a mark the scan does not show or shows half, and 17
  differ at a letter, each settled by the witnesses and noted on the passage's Check line.
- **Misprints corrected from the witnesses (2026-12-14):** 1.9 and 1.12 एत for एते; 3.4 विनियुङ्क्त for विनियुङ्क्ते;
  4.7 सप्रतिष्ठन्त and सप्रतिष्ठते for सम्प्रतिष्ठन्ते and सम्प्रतिष्ठते; 4.9 परेऽक्षर and सप्रतिष्ठते for परेऽक्षरे and
  सम्प्रतिष्ठते; 4.11 सप्रतिष्ठन्ति for सम्प्रतिष्ठन्ति; 6.1 अब्रव and कासौ for अब्रुवं and क्वासौ. Each such passage is
  at most `witness-checked`, since the base differs at that letter.
- **Conventions applied to the print** (listed under Edition and conventions): anusvara and visarga marks supplied
  from the witnesses, each named on its Check line; half-printed visargas written ः; passage numbers written ॥ N ॥,
  five of them missing in the print.

## Not yet done

- **Caution lines, guide lines and the fresh-context review (stage 5).** The do-not-use list is in this README; writing
  its caution lines into the verse files, and choosing any `Guide: yes` passages for Rajesh Namase's approval, are
  separate work, as they were for the Katha.
- **Introduction and release:** the introduction above is a draft for Rajesh Namase's approval; release is then a
  change of `released` to true in `docs/texts.json`.
- **Cover:** none painted; the shelf shows the cover drawn from the text's own numbers (`cover: null`).
