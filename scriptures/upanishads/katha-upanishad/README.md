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
(meanings) done 2026-12-03: every verse has our one-line English (see Meanings below). No indexes, cautions or guide
lines yet: those are stages 4 and 5. The text is registered in `docs/texts.json` with
`released: false`, so only a preview build shows it.

**Layer.** Registered in the `reading` layer, so no verse is offered as guidance until a verse is chosen for the Guide
with a `Guide: yes` line, a separate later step.

**Five verses are also in the Vedic selection.** Katha 1.1.20, 1.1.21, 1.1.27, 1.2.2 and 1.3.14 were stored in
`../../vedic/upanishads.md` before this text existed and are cited from there by MAP.md, its indexes and the guide (as
"Katha Upanishad 1.3.14"). Those blocks stay where they are, as the guide-layer copies, as with the Isha Upanishad; the
verses here are separate blocks with their own ids (`Katha 1.3.14`), so no citation changes. The words agree in all five.
The spelling differs twice: 1.1.20 is written there मनुष्येऽस्तीत्येके, as the 1911 Basu print sets it, where this print
breaks the line after मनुष्ये and sets no avagraha; 1.2.2 is written there सम्परीत्य, here संपरीत्य. The four selection
verses other than 1.2.2 rest on the 1911 Basu print; this whole text rests on the 1910 print, the base of 1.2.2 there.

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
  witnesses have them (an anusvara where a witness writes ꣳ or a class nasal), 240 marks in 97 verses, each named on its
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
| Comparison e-text | GRETIL, *Kathopanisad* (`sa_kathopaniSad`), CC BY-NC-SA | Compared by script, never stored (CONTRIBUTING rule 4) |
| Meanings | Our own one-line English (`EN (ours)`), 2026-12-03, checked against the public-domain translations under Meanings | CC BY-SA 4.0, as the repository's meanings |

Sanskrit Wikisource's Katha pages copy a restricted e-text (`../../vedic/README.md`, Sources and rights) and were not used.

## Verification

| Status | Count |
|---|---|
| print-checked | 16 (both reads match letter for letter, no mark supplied, no correction) |
| witness-checked | 102 (a supplied mark, a damaged mark the reads took differently, or a letter settled from the witnesses) |
| single-source | 0 |
| doubtful | 1 (2.2.13: नित्यो नित्यानां in the base against नित्योऽनित्यानां in both witnesses and GRETIL; see its Check line) |

By valli: 1.1, 3 print-checked and 26 witness-checked; 1.2, 6 and 19; 1.3, 3 and 14; 2.1, 1 and 14; 2.2, 2 and 12 with 1
doubtful; 2.3, 1 and 17.

**Recorded readings of the witnesses, the base kept.** Roer (Shankara's text): 1.1.19 स्वर्ग्योऽयम्; 1.1.22 सुविज्ञेयम्;
1.2.4 बहवो लोलुपन्तः; 1.2.8 अनुप्रमाणात्; 1.2.16 एतदेवाक्षरं (second line); 1.2.20 धातुः प्रसादात्; 1.2.23 वृणुते; 1.2.25
ओदनं; 1.3.10 मनसश्च; 1.3.12 गूढोत्मा (unclear); 2.2.13 नित्योऽनित्यानां; 2.3.8 यज्ज्ञात्वा; 2.3.10 विचेष्टते; 2.3.15
मर्त्यो मृतो and एतावदनुशासनं. Basu (Madhva's text): 1.1.4 तात; 1.1.22 सुविज्ञेयम्; 1.1.27 जीविस्यामो (a misprint);
1.2.2 योगक्षेमान्; 1.2.4 बहवो लोलुपन्तः; 1.2.11 क्रतोरानन्त्यम्; 1.2.16 एतदेवाक्षरं; 1.2.20 धातुः प्रसादात्; 1.3.2 शकेमसि;
1.3.3 रथमेव च; 1.3.12 गूढाऽत्मा; 2.1.1 प्रत्यागात्मानम् (a misprint); 2.2.13 नित्योऽनित्यानां; 2.3.4 स्वर्गेषु; 2.3.8
यज्ज्ञात्वा; 2.3.12 तदुपलभ्यये (a misprint); 2.3.15 एतावदनुशानम्, without हि; 2.3.18 विदध्यात्मेव. Where Roer differs in
words, the base agrees with GRETIL, and in 1.1.22, 1.2.4, 1.2.16 and 2.3.15 with Shankara's own commentary on the page,
except at 2.2.13, which stays `doubtful`.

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
word for word. 1.1.20 departs from it in one point: the selection says "some say he is, and some say he is not", and
here the line reads "some say that one still is, and some say not", which drops the gendered pronoun (the Sanskrit's
अयम् refers to the person who has died) without changing the sense; the speaker note is shortened to match the others
in this text. Nothing in the whole text gave a reason to change the sense of any of the five.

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
- **1.2.13, प्रवृह्य धर्म्यम्:** Shankara (Roer p. 105) and MM (p. 10): drawing the self apart from its attributes;
  Whitney (p. 100): flinging away what concerns duty. The last quarter, "I think Nachiketas an open dwelling", Shankara
  reads as a house whose door is open to Brahman (Roer); Whitney emends it. Ours follows Shankara.
- **1.2.20, धातुप्रसादात्:** the base, with Shankara, has one compound, "through the calm of the senses" (MM p. 11,
  note); Basu's print of Madhva's text reads धातुः प्रसादात्, "by the grace of the Creator" (see the recorded readings
  above), the sense MM and Whitney (p. 101) translate. Ours gives the stored reading.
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
  nonsense without emendation; Roer (pp. 110 to 111) follows Shankara (Hiranyagarbha, and Aditi as the senses). Ours
  stays with the words and supplies no verb.
- **2.2.13, नित्यो नित्यानां:** the stored reading, "the eternal among the eternal", is doubtful (see its Check line and
  the Verification table); Roer (p. 115) and MM (pp. 19 to 20) translate the witnesses' नित्योऽनित्यानां, "the eternal
  among things that pass". Whitney (p. 109) notes both and leans to the stored one for its match with "the conscious
  among the conscious". Our line carries "[reading uncertain]" with the other reading's sense.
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

## Index A, Index B and lines not to use in groups

None yet. Choosing lines for the Guide, with their indexes and cautions, is stage 4.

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
  - **2.1.12:** ईशान, with no o-sign, corrected to ईशानो.
  Each verse is `witness-checked`, since the base differs at that letter.
- **Kept as printed, though they look odd:** 1.1.13 भजन्त (both witnesses agree); 1.3.12 गूढोऽत्मा, with the avagraha the
  print sets; 2.3.10 विचेष्टति (Basu and GRETIL agree; Roer reads विचेष्टते).
- **Page map:** 1.1.23 lies wholly on PDF p. 165, as both readers noted.
- **Conventions applied to the print** (listed under Edition and conventions): 240 anusvara and visarga marks supplied from
  the witnesses; ꣳ written ं; verse numbers written ॥ N ॥, eleven of them missing in the print.

## Not yet done

- **Indexes and cautions (stage 4), and the fresh-context review (stage 5).**
- **2.2.13:** whether Shankara's text read नित्यो नित्यानां (the base and its commentary) or नित्योऽनित्यानां (Roer,
  Basu, GRETIL) is open; another print of Shankara's commentary (the Anandashrama edition, for one) would settle it.
- **Introduction and release:** a hand-written introduction before release; release is then a change of `released` to true
  in `docs/texts.json`, together with a sentence on this copy in the `changes` of `vani-vilas-sankara-works-4-1910` in
  `docs/editions.json`, kept out until then because the public Sources page prints that field.
- **Cover:** none painted; the shelf shows the cover drawn from the text's own numbers (`cover: null`).
