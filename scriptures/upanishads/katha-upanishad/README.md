# Katha Upanishad: the whole text

The *Katha Upanishad* (काठकोपनिषत्, as the 1910 base print titles it), of the Katha school of the Black Yajurveda: two
adhyayas of three vallis each, 119 verses, all stored, one file per valli:

| Adhyaya, valli | File | Verses |
|---|---|---|
| 1.1, प्रथमा वल्ली | [`adhyaya-1-valli-1.md`](adhyaya-1-valli-1.md) | 29 |
| 1.2, द्वितीया वल्ली | [`adhyaya-1-valli-2.md`](adhyaya-1-valli-2.md) | 25 |
| 1.3, तृतीया वल्ली | [`adhyaya-1-valli-3.md`](adhyaya-1-valli-3.md) | 17 |
| 2.1, चतुर्थी वल्ली | [`adhyaya-2-valli-1.md`](adhyaya-2-valli-1.md) | 15 |
| 2.2, पञ्चमी वल्ली | [`adhyaya-2-valli-2.md`](adhyaya-2-valli-2.md) | 15 |
| 2.3, षष्ठी वल्ली | [`adhyaya-2-valli-3.md`](adhyaya-2-valli-3.md) | 18 |

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-03, run as one job as the build rules allow, on the
decisions recorded on GitHub issue #114 (Rajesh Namase, 2026-12-03: base, witnesses, numbering, check level). Stage 3
(meanings) done 2026-12-03: every verse has our one-line English (see Meanings below). Stage 4 (indexes) done
2026-12-04: Index A (8 verses), Index B (14 rows, 16 verses) and the do-not-use list below. The caution lines for that
list are in the verse files since 2026-12-04, written by a separate worker; the 12 proposed guide lines were approved
and added on 2026-12-04 (see Guide lines below). Stage 5 (a fresh-context review) done 2026-12-04, its fixes applied the same day. The text
is registered in `docs/texts.json`; released to the public build on 2026-12-12 (Rajesh Namase, 2026-12-12: introduction "Go").

**Layer.** Registered in the `reading` layer, so no verse is offered as guidance until a verse is chosen for the Guide
with a `Guide: yes` line; 12 verses carry one since 2026-12-04 (see Guide lines below).

**Five verses are also in the Vedic selection.** Katha 1.1.20, 1.1.21, 1.1.27, 1.2.2 and 1.3.14 were stored in
`../../vedic/upanishads.md` before this text existed and are cited from there by MAP.md, its indexes and the guide (as
"Katha Upanishad 1.3.14"). Those blocks stay where they are, as the guide-layer copies, as with the Isha Upanishad; the
verses here are separate blocks with their own ids (`Katha 1.3.14`), so no citation changes. The words agree in all five.
The spelling differs twice: 1.1.20 is written there मनुष्येऽस्तीत्येके, as the 1911 Basu print sets it, where this print
breaks the line after मनुष्ये and sets no avagraha; 1.2.2 is written there सम्परीत्य, here संपरीत्य. The four selection
verses other than 1.2.2 rest on the 1911 Basu print; this whole text rests on the 1910 print, the base of 1.2.2 there.

## Introduction (approved by Rajesh Namase, 2026-12-12)

*Written 2026-12-12 for the text's Reading Room page. It goes live only once approved.*

> The Katha Upanishad opens on a story. A father, Vajashravasa, gives away everything he owns for the reward of a
> sacrifice, but the cows he gives are old and dry. His young son Nachiketas, troubled, keeps asking to whom he himself
> will be given, until the father says in anger: to Death. The boy goes to Death's house and waits three nights unfed,
> and Death, returning, offers him three boons. He asks first that his father be calm and kindly toward him again
> (1.1.10), then for a fire rite, and last for the hardest question of all: when a person dies, some say that one still
> is, and some say not (1.1.20).
>
> Death tries to buy him off with sons, cattle, gold and a life as long as he likes. The boy refuses: no one is
> satisfied by wealth (1.1.27). The teaching that follows is Death's answer. It begins with a choice everyone meets,
> between the good and the pleasant (1.2.1 and 1.2.2), and gives the book's best known image of self-control: the self
> as the rider in a chariot, the body the chariot, the intellect the charioteer, the mind the reins and the senses the
> horses (1.3.3 to 1.3.6). Then comes a call: arise, awake, go to the worthy and learn (1.3.14). The second adhyaya
> turns inward. The senses were made to face outward, so we look outward and not at the self within (2.1.1); yoga is
> the steady holding of the senses, and it comes and goes (2.3.11).
>
> Read the first adhyaya first; it holds the story and most of the lines for daily life. Death is the subject of the
> book, and it rests on the Upanishads' own belief about the self and what follows death; its verses on rebirth, the
> fire rite and the rewards it promises are translated as the text states them. Do not press it on someone newly
> bereaved. One verse, 2.2.13, survives in two readings, and its page marks both.

## Numbering

Adhyaya, valli and verse (`Katha 1.2.2`), in the numbering of Shankara's text as the base print sets it: 29, 25 and 17
verses in the first adhyaya, 15, 15 and 18 in the second, 119 in all, the count expected (issue #114). Some books count
the six vallis straight through (1.2.2 = 2.2, 2.3.14 = 6.14); the 1911 Basu print numbers the second adhyaya as vallis
IV to VI, with the same verse numbers in every valli. The base print numbers the closing peace chant (सह नाववतु) of the
last valli as its verse 19; it is not part of the text and is not stored, so 2.3 has 18 verses here. The print sets no
verse number at eleven verses (1.1.17, 1.1.23, 1.2.1, 1.2.10, 1.2.15, 1.2.23, 2.1.8, 2.1.9, 2.1.12, 2.1.13, 2.2.13); they
are numbered by their place, as the witnesses number them, and each Check line says so.

## Edition and conventions

- **Base:** the mantras of the Katha in the 1910 Vani Vilas print of Shankara's commentary (below), printed in large type
  among the commentary, printed pp. 131 to 230. Only the mantra text is taken; the commentary is not stored.
- **Two reads.** Every verse was read from the page images twice, independently (2026-12-03): reader A and reader B,
  separate agents in fresh context, each given only the page images, the page map and the conventions, and neither seeing
  the other's transcription. Compared letter by letter (ignoring spaces), the two reads match on 95 verses; on 18 more they
  agree on every letter and differ only at a damaged visarga or anusvara; they differ at a letter on 6 (see the corrections
  log), each settled by a third, enlarged look at the page and by the witnesses.
- **Marks the scan does not show.** The base print often prints no anusvara where the grammar and every witness have one
  (सर्ववेदस for सर्ववेदसं), and often only one dot of a visarga or none. Both readers transcribed only what the page
  shows and listed each expected mark. The missing marks are supplied in the stored text: anusvara or visarga where the
  witnesses have them (an anusvara where a witness writes ꣳ or a class nasal), 241 marks in 97 verses, each named on its
  verse's Check line. GRETIL's e-text was used, by script, only to find the places; every supplied mark rests on Roer's
  print, which shows each one (at 2.2.14 the nasal of कथं is unclear there; Basu has it), and on Basu's, which agrees.
  Basu prints no visarga at two places where the base shows a damaged one (1.3.2 यः, 2.1.11 मृत्योः); the base is kept. A verse with a
  supplied mark is at most `witness-checked`, since the stored text then differs from what the page shows.
- **Vedic nasal sign:** the print writes ꣳ in places (तꣳ ह, अग्निꣳ); it is written ं, the library's rule outside the Isha
  Upanishad (`../../vedic/README.md`, Numbering and editions).
- **Spelling, word division and avagraha follow the print** (तंह, उशन्ह, निरिन्द्रियाः, गूढोऽत्मा in 1.3.12), and so do its
  pausa forms where words stand apart (सूर्यः अस्तं in 2.1.9, मनुष्ये / अस्तीत्येके in 1.1.20). The witnesses differ in
  spelling throughout: Roer writes class nasals for anusvara, doubles consonants after a reph (कर्म्म, सूर्य्य), writes व
  for ब and adds avagraha; Basu writes ꣳ before sibilants and joins words by sandhi. Such differences are not listed one by
  one; a Check line names only readings that differ in words.
- **Line breaks** follow the print: most verses in four lines, some prose verses and the longer ones in two, three, five or
  six. A hyphen at a line end is the print's.
- **Marks:** each verse ends ॥ N ॥ in Devanagari digits, as the library writes them, also where the print's number is
  missing or set close (॥ २॥); the print's dandas inside a verse are kept. 1.3.17 keeps the print's repeated closing words
  (तदानन्त्याय कल्पत इति), which mark the end of the first adhyaya.
- **Not stored:** Shankara's commentary, the colophons of each valli and adhyaya, and the peace chant numbered 2.3.19.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *Works of Sri Sankaracharya* vol. 4 (Isha, Kena, Katha and Prasna with Shankara's commentary), Vani Vilas Press, Srirangam, 1910, archive.org `wg1059` (edition `vani-vilas-sankara-works-4-1910`), the Katha mantras on printed pp. 131 to 230 (PDF pp. 150 to 249), read from the grayscale page images (JP2, about 600 dpi) | Public domain (published 1910); the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | *The Isa, Kena, Katha, Prasna, Munda, Mandukya Upanishads* with Shankara's commentary, ed. E. Roer, Bibliotheca Indica vol. 8, Calcutta, 1850, archive.org `in.ernet.dli.2015.345131`, the Katha mantras on PDF pp. 79 to 164, page images read once | Public domain; compared, nothing copied beyond what the base holds |
| Witness | *Isa, Kena, Katha, Prasna, Mundaka and Mandukya Upanisads*, ed. B. D. Basu, with Madhva's commentary, Panini Office, Allahabad, 1911, archive.org `isakenakathapran00basu`, the Katha on PDF pp. 72 to 151, page images read once | Public domain; Madhva's recension, whose variants are recorded and never adopted |
| Witness (2.2.13 only) | *Kathopanishad* with Shankara's commentary and the glosses of Anandagiri and Gopalayatindra, ed. Rajwade and V. G. Apte, Anandashrama Sanskrit Series 7, Poona, 1935 reprint, archive.org `wg488`, printed pp. 103 to 104 (leaves 110 and 111), page images read twice | Compared only, nothing copied: the 1935 reprint is not treated as public domain |
| Comparison e-text | GRETIL, *Kathopanisad* (`sa_kathopaniSad`), CC BY-NC-SA | Compared by script, never stored (CONTRIBUTING rule 4) |
| Meanings | Our own one-line English (`EN (ours)`), 2026-12-03, checked against the public-domain translations under Meanings | CC BY-SA 4.0, as the repository's meanings |

Sanskrit Wikisource's Katha pages copy a restricted e-text (`../../vedic/README.md`, Sources and rights) and were not used.

## Verification

| Status | Count |
|---|---|
| print-checked | 16 (both reads match letter for letter, no mark supplied, no correction) |
| witness-checked | 102 (a supplied mark, a damaged mark the reads took differently, or a letter settled from the witnesses) |
| single-source | 0 |
| doubtful | 1 (2.2.13: the base reads नित्यो नित्यानां, every independent witness's main text नित्योऽनित्यानां; the base reading is a genuine manuscript reading of Shankara's text, but which one he wrote is not settled; see the corrections log) |

By valli: 1.1, 3 print-checked and 26 witness-checked; 1.2, 6 and 19; 1.3, 3 and 14; 2.1, 1 and 14; 2.2, 2 and 12, with 1 doubtful (2.2.13); 2.3, 1 and
17.

**Recorded readings of the witnesses, the base kept.** Roer (Shankara's text): 1.1.19 स्वर्ग्योऽयम्; 1.1.22 सुविज्ञेयम्;
1.2.4 बहवो लोलुपन्तः; 1.2.8 अनुप्रमाणात्; 1.2.16 एतदेवाक्षरं (second line); 1.2.20 धातुः प्रसादात्; 1.2.23 वृणुते; 1.2.25
ओदनं; 1.3.10 मनसश्च; 1.3.12 गूढोत्मा (unclear); 2.2.13 नित्योऽनित्यानां; 2.3.8 यज्ज्ञात्वा; 2.3.10 विचेष्टते; 2.3.15
मर्त्यो मृतो and एतावदनुशासनं. Basu (Madhva's text): 1.1.4 तात; 1.1.22 सुविज्ञेयम्; 1.1.27 जीविस्यामो (a misprint);
1.2.2 योगक्षेमान्; 1.2.4 बहवो लोलुपन्तः; 1.2.11 क्रतोरानन्त्यम्; 1.2.16 एतदेवाक्षरं; 1.2.20 धातुः प्रसादात्; 1.3.2 शकेमसि;
1.3.3 रथमेव च; 1.3.12 गूढाऽत्मा; 2.1.1 प्रत्यागात्मानम् (a misprint); 2.2.13 नित्योऽनित्यानां; 2.3.4 स्वर्गेषु; 2.3.8
यज्ज्ञात्वा; 2.3.12 तदुपलभ्यये (a misprint); 2.3.15 एतावदनुशानम्, without हि; 2.3.18 विदध्यात्मेव. Where Roer differs in
words, the base agrees with GRETIL, and in 1.1.22, 1.2.4, 1.2.16 and 2.3.15 with Shankara's own commentary on the page,
except at 2.2.13, where the base's reading is a manuscript reading of Shankara's text but no independent witness's main text has it, so the verse stays `doubtful` (see the corrections log).

## Meanings

Each verse carries one line of our own plain English (`EN (ours)`), written fresh from the Sanskrit on 2026-12-03 and
then checked against three public-domain translations: F. Max Müller, *The Upanishads* part 2, Sacred Books of the East
15 (Oxford, 1884), Katha on printed pp. 1 to 24 (archive.org `p2upanishads00mluoft`), cited below as MM; W. D. Whitney,
"Translation of the Katha-Upanishad", *Transactions of the American Philological Association* 21 (1890), the translation
on printed pp. 92 to 112 (archive.org `jstor-2935810`), cited as Whitney; and E. Roer, *The Taittiriya, Aitareya,
Svetasvatara, Kena, Isa, Katha, Prasna, Mundaka and Mandukya Upanishads*, Bibliotheca Indica 15 (Calcutta, 1853), Katha on
printed pp. 99 to 118 (archive.org `10248668bsb`), which follows Shankara's commentary and is cited as Roer. No wording is
taken from any of them, and no translation still in copyright was consulted. Mead and Chattopadhyaya's 1896 version
(archive.org `upanishads01meaduoft`) was looked for, but the scan's text layer is unreadable, so it was not used; the
English part of Basu's 1911 print was likewise unreadable in its text layer.

Conventions: the speaker is named in parentheses at the end of a verse where the speaker changes, as in the Vedic
selection's copies; the refrain एतद्वै तत् is rendered "This, truly, is that" (the thing Nachiketas asked about, as the
commentary takes it); ब्रह्मलोक is "the world of Brahman"; आत्मन् is "self" and the self is "it", as the Sanskrit's
neuter and masculine words for it allow. Words supplied to make an English sentence are the fewest the Sanskrit needs,
and where a commentary supplies more, they stand in parentheses (2.3.4).

**The five verses also in the Vedic selection.** 1.1.21, 1.1.27, 1.2.2 and 1.3.14 keep the selection's approved English
word for word, speaker notes included (1.1.27: "(Nachiketas refusing Death's offer of riches.)"). 1.1.20 departs from it in
two points: the selection says "some say he is, and some say he is not", and
here the line reads "some say that one still is, and some say not", which drops the gendered pronoun (the Sanskrit's
अयम् refers to the person who has died) without changing the sense; and its speaker note, "(Nachiketas asking Death for his
third boon.)" there, is shortened here to "(Nachiketas asking for the third boon.)". Nothing in the whole text gave a reason to change the sense of any of the five.

**Where the verse is ambiguous or the reading rests on a commentator** (28 places; our line gives the plainest sense the
words defend, and the stored text is Shankara's):

- **1.1.5:** Shankara reads the first half as Nachiketas's thought that among his father's pupils he is first or middling,
  never the worst, and the second half as a complaint about his father (MM p. 2, note, which rejects it; Roer p. 99).
  MM and Whitney (p. 93) take it as the boy going at the head of, and among, the many who die. Ours keeps the words.
- **1.1.6:** Roer (p. 99), after Shankara, has Nachiketas urge his father to remember how the forefathers acted, keeping
  their word; MM and Whitney (p. 93) read it as the boy's own thought on those who died before and will die after.
  Ours: how they "fared".
- **1.1.7 and 1.1.8:** the speaker is not named. MM (p. 3) supposes one of Yama's attendants; Roer (p. 100, note) has
  Shankara's "counsellors or wives" of Yama; Whitney (p. 93) a chorus. Ours: "Words spoken in Yama's house."
- **1.1.11, मत्प्रसृष्टः:** "released by me" stands beside the father's name. MM and Roer (p. 100) read it as "through my
  favour"; Whitney (p. 94) emends it to apply to Nachiketas. Ours: "By my leave".
- **1.1.14, प्रजानन्:** Shankara takes the participle with the speaker ("from me, who knows the fire", MM p. 4, note, and
  Whitney p. 95, both reading it so); MM's own line takes it with Nachiketas ("when you understand"). Ours follows
  Shankara. गुहायाम्, "in the secret place", is the heart in Shankara's reading (Roer p. 101).
- **1.1.16 and 1.2.3, सृङ्का:** an obscure word. MM has "chain" at 1.1.16 and "road" at 1.2.3; Roer (pp. 101, 103) has
  "chain" and "road"; Whitney (pp. 95, 98) calls it wholly obscure and suggests "slough" at 1.2.3, since many "sink" in
  it. Ours keeps "chain" in both, the sense of the commentary on 1.1.16.
- **1.1.17:** "the three" and "the three works" are not named in the verse; Shankara (Roer p. 101) has mother, father and
  teacher, and sacrifice, study and giving. ब्रह्मजज्ञ is obscure (Whitney p. 95); ours, "born of Brahman, the knowing
  one", follows the commentary's division. MM (p. 5) and Whitney (p. 96) think 1.1.16 to 18 a later addition.
- **1.1.27:** MM (p. 6) and Whitney (p. 97) make the middle clauses questions ("Shall we have wealth, when we have seen
  you?"); Roer (p. 102), after Shankara, makes them statements. Ours keeps the Vedic selection's statements.
- **1.1.28:** obscure; MM (p. 7, note) and Whitney (p. 97) both call it so. क्वधःस्थः is read as "here below"; MM notes
  Shankara's variant क्व तदास्थः. Ours gives the drift the translators agree on.
- **1.2.8, अनन्यप्रोक्ते:** "taught by no other" or "taught by one not other". MM (p. 9) and Whitney (p. 99): unless
  another teaches it; Shankara (Roer p. 104): taught by a teacher who sees no difference from the self. Ours: "Unless
  another teaches it".
- **1.2.9, आपनेया:** "to be brought", which Shankara also reads as "to be destroyed": the understanding cannot be taken
  away by argument (Roer p. 104, note). Ours: "is not reached by argument", with MM and Whitney.
- **1.2.10:** the speaker is not named. MM (p. 9) and Whitney (p. 100) give it to Nachiketas; Roer (p. 104), after
  Shankara, gives it to Death, who won his lasting place through the fire. Ours names no speaker.
- **1.2.13, प्रवृह्य धर्म्यम्:** Shankara's commentary on the page (printed p. 162) reads धर्म्यम् as "never departing
  from dharma", said of the self, which is drawn apart from the body and the rest; Roer (p. 105) has the soul "endowed
  with qualities" set apart from the body; MM (p. 10) separates all qualities from it; Whitney (p. 100): flinging away
  what concerns duty. In the last quarter the commentary makes Brahman the dwelling, its door open toward Nachiketas,
  and MM reads it so too; Roer makes Nachiketas the house; Whitney emends it. Ours follows the commentary on the page.
- **1.2.20, धातुप्रसादात्:** the base, with Shankara, has one compound, "through the calm of the senses" (MM p. 11,
  note), and Shankara's commentary on the page reads धातूनां प्रसादात्; both witnesses, Roer's print of Shankara's text
  and Basu's of Madhva's, read धातुः प्रसादात्, "by the grace of the Creator" (see the recorded readings above), the sense
  MM and Whitney (p. 101) translate. Ours gives the stored reading.
- **1.2.21, मदामद:** Shankara divides it "rejoicing and not rejoicing" (Roer p. 106, MM p. 11); Whitney (pp. 101 to
  102) takes it as one word, "ever excited". Ours follows Shankara.
- **1.2.23, यमेवैष वृणुते:** who chooses whom? MM (p. 11) and Whitney (p. 102): the self chooses the seeker; Roer (p.
  106), after Shankara: the self is won by the one who seeks it. Ours keeps the words, "won by the one it chooses".
- **1.3.1:** "the two" are not named. Shankara (Roer p. 107): the supreme and the individual self; MM (p. 12, note):
  the commentator's higher and lower Brahman. Ours leaves them unnamed.
- **1.3.13, वाङ्मनसी:** Shankara reads "speech in the mind" (MM p. 13, note); MM's line and Whitney (p. 103) read
  "speech and mind". Ours follows Shankara.
- **1.3.14, वरान्:** "the worthy" (Shankara: excellent teachers, MM p. 13, note) or "your boons" (MM, Whitney p. 104).
  Ours keeps the Vedic selection's "go to the worthy".
- **2.1.5 and 2.1.12, न ततो विजुगुप्सते:** MM (pp. 15, 16): fears no more; Whitney (p. 105): feels no abhorrence; Roer (pp.
  110 to 111), after Shankara: no longer tries to guard the self. Ours: "no longer shrinks from anything".
- **2.1.6 and 2.1.7:** abrupt and obscure. MM (p. 15, note) supplies "knows" from 2.1.4; Whitney (p. 105) calls 2.1.6
  nonsense without emendation; Roer (pp. 110 to 111) follows Shankara (Hiranyagarbha, and Aditi as the senses). In
  2.1.6 the first-born (जातम्, तिष्ठन्तम्) is what is seen, and ours follows the commentary on the page (printed pp. 194 to
  195): whoever sees him, dwelling with the beings, sees Brahman. In 2.1.7 ours stays with the words and supplies no verb.
- **2.2.13, नित्यो नित्यानां:** the stored reading, "the eternal among the eternal", is a manuscript reading of Shankara's text,
  but which reading he wrote is not settled (see its Check line and the corrections log); Roer (p. 115) and MM (pp. 19 to 20) translate the witnesses' नित्योऽनित्यानां, "the eternal
  among things that pass". Whitney (p. 109) notes both and leans to the stored one for its match with "the conscious
  among the conscious". Our line gives the stored reading and marks it "[reading uncertain]", naming the other reading's sense in the same brackets.
- **2.2.14, अनिर्देश्यम्:** the stored text, with its avagraha, reads "which no words can point to", as MM (p. 20) and
  Roer (p. 115) translate; Whitney (p. 109) translates निर्देश्यम्, "definable", holding that the meter opposes the
  negative. Roer has the wise think the bliss to be this self. The asker is not named.
- **2.3.1:** Shankara takes the tree as the world and its root as Brahman (MM p. 21, note, and Roer p. 116); MM thinks
  tree, root and branches together stand for Brahman. Ours keeps the image.
- **2.3.4:** the verse breaks off; Shankara supplies "one is freed; if not" (MM p. 21, note). Ours gives the supplied
  words in parentheses. Basu's print (Madhva's text) reads स्वर्गेषु, "in the heavens", for सर्गेषु, "in the created
  worlds"; the base is kept.
- **2.3.9, अभिक्लृप्तः:** uncertain; Whitney (p. 110) queries it, MM (p. 22) has "imagined", Roer (p. 117) "gets
  manifest". Ours: "grasped".
- **2.3.11, प्रभवाप्ययौ:** "arising and passing away", which Shankara reads as yoga's coming and going (MM p. 22, note);
  Roer (p. 117) has "furtherance and hindrance". Ours: "yoga comes and goes".
- **2.3.13:** Shankara (Roer p. 117) reads the two ways as the notion of existence and the self's true nature; MM (p.
  23) reads "both" as the unseen Brahman and the seen world. Ours: "in both ways", without choosing.

## How to use a line

0. **Only where the audience shares the tradition** (Rajesh Namase, 2026-11-09). The Katha is a dialogue with Death
   about the self and what survives death, and it rests on the Upanishads' own belief; in a mixed-faith thread, use the
   references in `../../../sayings/` instead.
1. Pick a line from Index A for a group, or from Index B for your own decisions; open the valli file, copy the Sanskrit
   exactly, and give the reference and our meaning in the same message. Quote only the line the row gives, unless the
   row says otherwise.
2. Format: `Katha 1.3.14: "उत्तिष्ठत जाग्रत प्राप्य वरान्निबोधत" (arise, awake; go to the worthy and learn from them).`
   The five verses also in the Vedic selection (1.1.20, 1.1.21, 1.1.27, 1.2.2, 1.3.14) may be cited from there as
   `Katha Upanishad 1.3.14`, as MAP.md does; the words are the same.
3. Hard lines apply: a line supports the point and never labels a person. Several verses call those who choose
   otherwise fools or childish (1.2.2, last quarter; 1.2.5; 2.1.2); never point them at anyone.
4. **Death is the subject of this book.** Never hand a verse about death, the body cast off or what follows death to
   someone who is grieving, ill or in crisis as if their loss or pain did not matter, and never as an answer to whether
   to go on living. The verses that read worst that way are in the do-not-use list below; others carry no caution but
   are still not for a bereaved friend.

## Index A: for groups (each verse witness-checked or better; meanings are ours)

| Situation in a thread | Verse | Line to quote | Our meaning |
|---|---|---|---|
| Wealth never satisfies (a debate on money and happiness) | **1.1.27** | न वित्तेन तर्पणीयो मनुष्यो | No one is satisfied by wealth. We shall have wealth, now that we have seen you, and we shall live as long as you rule; the boon I choose is that one alone. Quote the first quarter only; the rest belongs to Nachiketas's refusal of Death's gifts |
| The right course or the easy one (a committee weighing a quick fix against a lasting one) | **1.2.1** | अन्यच्छ्रेयोऽन्यदुतैव प्रेयस्ते उभे नानार्थे पुरुषं सिनीतः | The good is one thing and the pleasant another; both, with their different ends, bind a person. Of the two, it goes well with one who takes the good; one who chooses the pleasant falls short of the goal. (Death.) Quote the first half; the meaning is of the whole verse |
| Choosing the harder, better option | **1.2.2** | श्रेयो हि धीरोऽभि प्रेयसो वृणीते | The good and the pleasant both come to a person; the wise examines the two and tells them apart. The wise prefers the good to the pleasant; the fool picks the pleasant for the sake of getting and keeping. Quote only this third quarter: the last quarter calls the chooser of the pleasant a fool |
| Thanking a good teacher (Teachers' Day, Guru Purnima) | **1.2.7** | आश्चर्यो वक्ता कुशलोऽस्य लब्धा | Many never even get to hear of it, and many who hear of it do not understand it. Wonderful is one who can teach it, and skilled one who grasps it; wonderful is one who knows it, taught by the skilled. Quote the third quarter |
| Welcoming a hard question (from a student, or a member who asks what others will not) | **1.2.9** | त्वादृङ् नो भूयान्नचिकेतः प्रष्टा | This understanding is not reached by argument; taught by another, dearest one, it is easily known. You have reached it, steadfast in truth as you are. May we always find a questioner like you, Nachiketas. Quote the last quarter: Death's praise of the boy who would not stop asking |
| A talk on self-discipline (Yoga Day, a youth session): the chariot image | **1.3.3** | आत्मानं रथिनं विद्धि शरीरं रथमेव तु | Know the self as the rider in the chariot and the body as the chariot; know the intellect as the charioteer and the mind as the reins. Quote the first half, or the whole verse |
| Self-control: a steady mind keeps the senses in hand (about one's own discipline) | **1.3.6** | यस्तु विज्ञानवान्भवति युक्तेन मनसा सदा । तस्येन्द्रियाणि वश्यानि सदश्वा इव सारथेः | But one who has understanding, whose mind is always held firm, has senses under control, like a charioteer's good horses. The whole verse; its pair 1.3.5, on the one without control, is in Index B |
| Wake up and act; learn from those who know | **1.3.14** | उत्तिष्ठत जाग्रत प्राप्य वरान्निबोधत | Arise, awake; go to the worthy and learn from them. Sharp as a razor's edge, hard to cross, so the wise describe that path. Quote the first line; the second, on the hard path, may follow it |

## Index B: personal counsel (for one's own decisions; not for quoting at a person)

| Situation | Verse | Line | Our meaning |
|---|---|---|---|
| A rift with a parent: wanting their anger gone before anything else | **1.1.10** | शान्तसंकल्पः सुमना यथा स्याद्वीतमन्युर्गौतमो माभिमृत्यो | That Gautama, my father, may be calm in mind and kindly toward me, his anger gone, Death; that he may know me and greet me when you send me back: this I choose as the first of the three boons. (Nachiketas.) The boy whose father gave him away in anger asks first for his father's peace |
| Whether anything of a person survives death | **1.1.20** | येयं प्रेते विचिकित्सा मनुष्ये अस्तीत्येके नायमस्तीति चैके | When a person has died, there is this doubt: some say that one still is, and some say not. Taught by you, I would know this; of my boons, this is the third. (Nachiketas asking for the third boon.) The Upanishad's answer is its teaching on the self, which is its own belief |
| A question with no easy answer | **1.1.21** | देवैरत्रापि विचिकित्सितं पुरा न हि सुविज्ञेयमणुरेष धर्मः | Even the gods of old were in doubt about this; it is not easy to know, so subtle is this matter. Choose another boon, Nachiketas; do not hold me to this one; let it go. (Death answering.) Nachiketas refuses every other boon and keeps asking |
| Tempted by comforts and shows that fade | **1.1.26** | श्वोभावा मर्त्यस्य यदन्तकैतत्सर्वेन्द्रियाणां जरयन्ति तेजः | These things last only until tomorrow, Ender, and they wear down the vigor of all a mortal's senses. Even a whole life is short. Let the chariots be yours, and the dancing and singing too. (Nachiketas.) Quote the first half, on what pleasures cost |
| The pull of money | **1.2.3** | नैतां सृङ्कां वित्तमयीमवाप्तो यस्यां मज्जन्ति बहवो मनुष्याः | But you, Nachiketas, have weighed the pleasures that are dear and look dear, and let them go. You did not take up this chain of wealth, in which many people sink. "Chain" renders an obscure word (see Meanings, 1.1.16 and 1.2.3) |
| Sure of my own learning (a self-check; never at a person) | **1.2.5** | अविद्यायामन्तरे वर्तमानाः स्वयं धीराः पण्डितंमन्यमानाः | Living in the midst of ignorance, yet wise in their own eyes and sure of their learning, fools go round and round, stumbling, like the blind led by the blind. Aimed at anyone it calls them a fool |
| Choosing the lasting over the passing | **1.2.10** | न ह्यध्रुवैः प्राप्यते हि ध्रुवं तत् | I know that what is called treasure does not last, for what is lasting is not reached by things that pass. So the Nachiketa fire was built by me, and with things that pass I have won what lasts. Quote the second quarter; the second half is about the fire rite, and its speaker is disputed (see Meanings) |
| Swinging between highs and lows | **1.2.12** | अध्यात्मयोगाधिगमेन देवं मत्वा धीरो हर्षशोकौ जहाति | The ancient one, hard to see, gone deep within, set in the cave, dwelling in the depths: knowing that god by turning inward in yoga, the wise leave joy and sorrow behind. Quote the second half |
| Thinking more reading will settle it | **1.2.23** | नायमात्मा प्रवचनेन लभ्यो न मेधया न बहुना श्रुतेन | This self is not won by teaching, nor by intellect, nor by much learning. It is won by the one it chooses; to that one the self reveals its own form. Quote the first half; who chooses whom in the second is disputed (see Meanings). Never to sneer at someone's learning |
| Seeking calm without first giving up the wrong | **1.2.24** | नाविरतो दुश्चरितान्नाशान्तो नासमाहितः | One who has not turned from wrongdoing, who is not calm, not collected, whose mind is not at peace, cannot reach it, even by insight |
| The senses running away with me | **1.3.4**, **1.3.5** | इन्द्रियाणि हयानाहुर्विषयांस्तेषु गोचरान् | The senses, they say, are the horses, and the objects of sense the ground they range over. The self yoked to body, senses and mind, the wise call the enjoyer; 1.3.5: one who lacks understanding, whose mind is never held firm, has senses out of control, like a charioteer's unruly horses |
| Always looking outward (approval, screens, other people's lives) | **2.1.1** | पराञ्चि खानि व्यतृणत्स्वयंभूस्तस्मात्पराङ् पश्यति नान्तरात्मन् | The self-existent one pierced the openings of the senses outward, so one looks outward and not at the self within. But someone wise, seeking deathlessness, turned the eyes inward and saw the inner self. (Death.) Quote the first half |
| Slipping after a good start | **2.3.11** | अप्रमत्तस्तदा भवति योगो हि प्रभवाप्ययौ | This steady holding of the senses they call yoga. Then one must stay watchful, for yoga comes and goes. Quote the second half; "comes and goes" is Shankara's reading of प्रभवाप्ययौ (see Meanings) |
| Cravings and grudges that knot me up | **2.3.14**, **2.3.15** | यदा सर्वे प्रमुच्यन्ते कामा येऽस्य हृदि श्रिताः | When all the desires lodged in one's heart are let go, then the mortal becomes immortal and reaches Brahman here; 2.3.15: when all the knots of the heart are cut here, then the mortal becomes immortal. This much is the teaching. Quote the first half of 2.3.14 |

## Do not use in groups

These verses stay readable in the Reading Room. Since 2026-12-04 each verse below carries its "Do not use in groups"
line in its verse block, written by a separate worker after stage 4, with its row in `docs/caution-labels.tsv`; the
text's `reading` layer also keeps every verse out of guidance until a verse is given a `Guide: yes` line.

| Verses | Why |
|---|---|
| 1.1.3 | Joyless worlds await one who gives away worn-out cows: an afterlife threat over a gift. Said about someone's donation it accuses them. Never guidance |
| 1.1.4 | "To Death I give you": a father's words in anger, inside the story. Alone it reads as a curse, and to someone in crisis as being given up. Never guidance |
| 1.1.6 | "A mortal ripens like grain, and like grain is born again": rebirth stated as fact. Said to someone grieving it presses a belief on them. Readable, never guidance |
| 1.1.7, 1.1.8 | The Brahmin guest as fire, who takes hope, merit, sons and cattle from the host who leaves him unfed: honor owed by birth, and a threat. Never guidance |
| 1.1.12 | Heaven as a world without fear, old age, hunger or sorrow, where Death is absent: said to someone in crisis it can read as an escape from life. Never guidance |
| 1.1.13 to 1.1.19, 1.3.1, 1.3.2 | The Nachiketa fire: a rite (its bricks, building it three times) with its promised reward (crossing birth and death, throwing off death's snares, rejoicing in heaven). Religion-specific ritual, and read as a guarantee it misleads. Never guidance |
| 1.1.23, 1.1.24 | Death's offers (sons who live a hundred years, cattle, gold, land, a life as long as one wishes, every desire): quoted alone they read as a promise the story rejects. Never guidance |
| 1.1.25 | Women offered as gifts beside chariots and music: speaks of women in the terms of its age. Never guidance |
| 1.1.28 | "Who would delight in a very long life?": said to someone ill, old or in crisis it reads as a life not worth going on with. Readable, never guidance |
| 1.2.2, last quarter; 1.2.5 and 2.1.2 aimed at a person | 1.2.2 is in Index A and carries the Vedic selection's partial caution line on its last quarter (Index A quotes only the third quarter, a known exception in `tools/known.py`); 1.2.5 (in Index B) and 2.1.2 carry a "private counsel only" line. प्रेयो मन्दो ... calls the chooser of the pleasant a fool; 1.2.5 calls others fools, blind led by the blind; 2.1.2 calls those who chase pleasures childish. Pointed at a named person, each is an insult. Quote 1.2.2 only as Index A gives it |
| 1.2.6 | "This world is all, there is no other": they fall into Death's power again and again. Rebirth framed as Death's threat, and the doubter called childish; aimed at an unbeliever it is an insult. Never guidance |
| 1.2.15, 1.2.17 | Om, and the student's life of chastity: religion-specific. Readable; for a group that shares the tradition only |
| 1.2.16 | Om, religion-specific, and a promised result: "whoever knows this syllable gains whatever they wish"; read as a guarantee it misleads. Readable, never guidance |
| 1.2.18, 1.2.19 | "It is not killed when the body is killed"; "this one neither kills nor is killed" (the Gita's 2.19 and 2.20 say the same). A teaching on the self; alone it can make killing or dying seem of no account. Never to someone in crisis, ill or bereaved, never to excuse harm. Never guidance |
| 1.2.22, 2.1.4, 2.3.6 | "The wise do not grieve": a teaching on the self, but said to someone grieving it can read as calling their grief unwise. Private counsel only, never to the newly bereaved; open to reflective questions (Rajesh Namase, 2026-12-04) |
| 1.2.25 | The Brahmin and the Kshatriya as rice, and death as the sauce poured over it: caste names, and death as a devourer. Never guidance |
| 1.3.7 | "Never pure ... goes on into the round of births": rebirth as a threat and purity as a test; aimed at a person it is an insult. Never guidance |
| 1.3.9 | "That highest place of Vishnu": names one deity as the goal. Religion-specific |
| 1.3.16, 1.3.17 | Telling the story wins honor in the world of Brahman; reciting it before an assembly of Brahmins, or at the rites for the ancestors, gains a reward without end. Ritual eligibility tied to Brahmins, and a promised reward. Never guidance |
| 2.1.6 to 2.1.8 | Hiranyagarbha, Aditi "made of all the gods", and Agni in the fire sticks praised day after day: deity and ritual matter, and 2.1.6 and 2.1.7 are obscure (see Meanings). Religion-specific |
| 2.1.10, 2.1.11 | One who sees difference "goes from death to death": rebirth as a threat. Aimed at someone who disagrees it condemns them. Never guidance |
| 2.2.4, 2.2.6, 2.2.7 | The embodied one slipping out of the body, and what becomes of the self at death: some enter a womb, others a stationary thing, by their deeds and learning. Said to the bereaved it judges the dead, and to someone ill it frightens. Never guidance |
| 2.3.4 | If one does not know it before the body falls away, one takes a body again: rebirth as a threat. Said to someone ill or old it frightens. Never guidance |
| 2.3.16, 2.3.17 | The channel to the crown of the head by which one goes up at death to deathlessness, and drawing the self out of one's own body like a stalk from grass: practices about leaving the body. To someone in crisis they can read as an invitation; never practice advice. Never guidance |
| 1.1.20, 1.1.21 as a verdict on whether God exists, or on whether the dead live on | Both are in Index B. 1.1.20 reports a disagreement that the Upanishad goes on to answer with its own teaching; quoted as "even the Upanishad doubts it" against a believer, or as settling the question for a doubter, they mislead and start a fight (as in the Vedic selection's list). Index B only |
| 1.1.14, 1.2.13, 1.2.20, 1.2.21, 1.3.13 | Our line follows Shankara's reading where the translators differ (see Meanings): kept out of Index A, and quoted, if at all, with that said. 1.3.14, which also follows Shankara ("the worthy"), is the exception: it keeps the Vedic selection's approved line and is in Index A. 1.2.21 ("Who but I can know that god?") is also Death's boast inside the dialogue. No caution line needed for this (1.1.14 carries the Nachiketa fire line above) |
| 2.2.13 | `doubtful` (the base's नित्यो नित्यानां against every independent witness's नित्योऽनित्यानां; see the corrections log), so it is in no index; group use needs `witness-checked` or better. No caution line needed |

The rest of 1.1 (1.1.1, 1.1.2, 1.1.5, 1.1.9, 1.1.11, 1.1.22, 1.1.29) is the story of the boy and his boons; it
carries no caution, but it makes sense only inside the dialogue and is in no index.

**Guide lines.** The text is in the `reading` layer, so a verse is offered as guidance only with a `Guide: yes` line,
and 12 carry one, approved by Rajesh Namase on 2026-12-04 ("Yes to all 12"): 1.1.26, 1.2.1, 1.2.7, 1.2.10, 1.2.12,
1.2.23, 1.2.24, 1.3.3, 1.3.6, 2.1.1, 2.3.11, 2.3.14. They take effect when the text is released. The five verses also in the Vedic selection are already offered from
their copies there, so their blocks here are not proposed.

## Corrections log

- **Ingest, two reads (2026-12-03):** reader A and reader B, fresh-context agents, read every mantra from crops of the
  grayscale page images, each without seeing the other's work, after a page map (verse to page) was drawn from contact
  sheets of the scan. Compared by script, ignoring spaces: 95 verses match letter for letter, 18 differ only at a damaged
  visarga or anusvara (reader A wrote a visarga where one dot shows, reader B none), and 6 differ at a letter:
  - **1.1.23:** reader A read भूमेर्महदायतनन, reader B भूमेर्महदायनन. A third, enlarged look shows two न after य: the
    print's misprint for आयतनं. Corrected from Roer and Basu.
  - **1.1.25:** reader A read दुर्लभा, reader B दुलर्भा. A third look shows the reph set over भा, a displaced reph.
    दुर्लभा stored, as both witnesses read.
  - **1.2.7:** reader A read विदुः, reader B विद्यु. A third, enlarged look could not settle the conjunct. Roer, Basu and
    GRETIL read विद्युः, which is stored; Shankara's commentary on the page glosses न विदुः.
  - **1.3.13:** reader A read वाङ्मनसी, reader B वाङ्मनमी. A third look shows म, a misprint; मनसी stored from both witnesses.
  - **2.2.2:** reader A read सद्धोता, reader B सद्होता. A third look reads the ligature as द्ध, the sandhi form both
    witnesses print.
  - **2.3.16:** reader A read विष्वङ्ङन्या, reader B विष्वड्डन्या. The dots of ङ do not show in the scan; ङ्ङ stored, as
    both witnesses read.
- **Misprints both readers saw, corrected (2026-12-03),** each from Roer's and Basu's prints:
  - **1.1.13:** श्रद्धानाय, a syllable short, corrected to श्रद्दधानाय.
  - **1.1.17:** निचाय्य माꣳ, corrected to निचाय्येमां (Shankara's commentary on the page: निचाय्य ... इमां).
  - **2.1.8:** अरण्योर्निर्हितो, with a reph over हि, corrected to निहितो (Basu's gloss: निहितः).
  - **2.1.12:** ईशान, with no mark over न, was corrected to ईशानो; undone on 2026-12-29 (below), the print has ईशानं.
  Each verse is `witness-checked`, since the base differs at that letter.
- **A fifth misprint, recorded 2026-12-23:** in **1.1.18** the print has मृत्पुपाशान् (त्पु for त्यु; seen again on the page
  image of printed p. 143). Both readers keyed मृत्युपाशान्, the word both witnesses print, and it stays stored; a fresh
  reading from a clearer scan on 2026-12-22 showed that the Check line did not record the correction, and now it does.
  The verse was and is `witness-checked`.
- **Kept as printed, though they look odd:** 1.1.13 भजन्त (both witnesses agree); 1.3.12 गूढोऽत्मा, with the avagraha the
  print sets; 2.3.10 विचेष्टति (Basu and GRETIL agree; Roer reads विचेष्टते).
- **2.2.13 evidence recorded, status stays `doubtful` (2026-12-04):** reader A and reader B, fresh-context agents, each read the Anandashrama page images
  (archive.org `wg488`, leaves 110 and 111, printed pp. 103 to 104) and the base's pages (leaf 230, p. 212; leaf 59, p. 40)
  without seeing the other's work, and agree: Anandashrama prints नित्योऽनित्यानां, footnote 5 "ख. छ. झ. ञ. नित्यो नि°"
  (both readers unsure whether the fourth siglum is ञ or ज), and its commentary opens नित्योऽविनाश्यनित्यानां विनाशिनाम्;
  the base prints नित्यो नित्याना with no avagraha, its commentary glosses नित्यानाम् अविनाशिनाम्, and its Kena
  pada-bhashya cites the Kathaka as 'नित्यो नित्याना चेतनश्चेतनानाम्'. The evidence shows the base reading is a genuine
  manuscript reading of Shankara's text and no misprint. Which reading Shankara wrote is not settled: no independent
  witness's main text reads नित्यो नित्यानां (Roer, Basu, GRETIL and Anandashrama's main text all read नित्योऽनित्यानां),
  Anandashrama's footnote is apparatus, and the base's gloss and its Kena citation come from the same 1910 print. So the
  verse stays `doubtful`, and the meaning keeps "[reading uncertain; many prints read: among things that pass]". The scan
  drops small dots, so the anusvara stays supplied, as before; the supplied anusvara of स्तेषां, missing from the Check
  line's list, was added at the stage 5 review (241 marks in all).
- **Page map:** 1.1.23 lies wholly on PDF p. 165, as both readers noted.
- **Conventions applied to the print** (listed under Edition and conventions): 241 anusvara and visarga marks supplied from
  the witnesses; ꣳ written ं; verse numbers written ॥ N ॥, eleven of them missing in the print.
- **Outside review (2026-12-27, approved by Rajesh Namase the same day; GitHub issue #229):** five English lines changed to
  follow the commentary on the page. 1.1.26 has the chariots (वाहाः, glossed रथादयः) for the horses; 1.2.13 draws the self
  out of the body and makes Brahman the dwelling open to Nachiketas, with its Meanings entry; 1.2.18 says that nothing
  else came from the self; 1.3.1 no longer gives सुकृतस्य twice; 2.1.6 makes the first-born the one who is seen, and no
  longer the one who looks, with its Meanings entry. 1.1.17 has the US spelling "forever". No Sanskrit and no status
  changed.

- **2.1.12 corrected from a clearer scan (2026-12-29):** the live texts were read again, blind, from the page (Rajesh
  Namase, 2026-12-29). All 119 verses were read once from archive.org `dli.ernet.496569`, another scan of the base print,
  and compared by script. One letter was wrong here: the page has ईशानं भूतभव्यस्य in 2.1.12, and the commentary on
  printed p. 199 has ईशानं too. The scan used before had lost the anusvara, and ईशानो had been taken from Roer and Basu.
  The English line follows: the lord of past and future is now what the knower knows. The other differences the
  reading found are the misprints listed above and the nasal sign ꣳ.

## Not yet done

- **2.2.13 remains open.** Only a further independent Sanskrit witness whose main text reads नित्यो नित्यानां would settle
  it (see the corrections log).
- **Concept tags** (a `tools/concept_review.py` pass). The MAP rows were added at release (2026-12-12): 1.2.7, 1.2.12, 1.2.24 and 2.1.1 as new situations; 1.1.26, 1.2.1, 1.2.23, 1.3.3, 1.3.6, 2.3.11 and 2.3.14 under Also.
- **Cover:** painted (2026-12-13): Nachiketas waiting at Death's door.
