# Yoga Sutras of Patanjali: the whole text

The *Yoga Sutras* (पातञ्जलयोगसूत्राणि, as the 1904 print titles them) of Patanjali: 195 sutras in four padas, all
stored, one file per pada:

| Pada | File | Sutras |
|---|---|---|
| 1, समाधिपादः | [`chapter-01.md`](chapter-01.md) | 51 |
| 2, साधनपादः | [`chapter-02.md`](chapter-02.md) | 55 |
| 3, विभूतिपादः | [`chapter-03.md`](chapter-03.md) | 55 |
| 4, कैवल्यपादः | [`chapter-04.md`](chapter-04.md) | 34 |

Added 2026-12-02 (Rajesh Namase, 2026-12-02: "Patanjali Yog Sutras we must add"). The book is the root text of the
Yoga school, one of the darshanas, so it sits in `darshana/` beside the Sarvadarshanasangraha, whose last chapters
survey the same school.

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-02, run as one job as the build rules allow. Stage 3
(meanings) done 2026-12-03: every sutra has our one-line English (see Meanings below). Stage 4 (indexes) done
2026-12-03: Index A and B, the do-not-use list, and a "Do not use in groups" line on 53 sutras in the pada files (see
below). Stage 5 (a fresh-context review) done 2026-12-03, and its fixes applied the same day: 19 meanings revised and
8 more caution lines (2.12 to 2.15, and the breath sutras 1.34 and 2.49 to 2.51), 61 in all. The guidance decisions
followed on 2026-12-03 (Rajesh Namase, 2026-12-03: "Yoga Sutras guidance decisions - Proceed"): 17 sutras carry
`Guide: yes`, 2.42 takes a private-counsel caution in place of the promised-result one, and the caution labels drafted
in stages 4 and 5 are confirmed as written (see Guide lines below). MAP rows for nine sutras were added on 2026-12-11 for the release (proposed in stage 4). The text is registered
with `released: false` until its introduction is approved, so only a preview build shows it.

**Layer.** Registered in the `reading` layer of `docs/texts.json`, so a sutra is offered as guidance only when its block
carries `Guide: yes` (Rajesh Namase, 2026-12-03: "Yoga Sutras guidance decisions - Proceed"); the other 178 stay in
the Reading Room.

## Introduction (draft 2026-12-11)

*Written 2026-12-11 for the text's Reading Room page. It goes live only once approved.*

> The Yoga Sutras of Patanjali are the root text of the Yoga school, one of the six classical schools of Indian
> thought: 195 short sutras in four padas. A sutra is a thread, a line short enough to memorize and meant to be
> unpacked by a teacher, so most sutras run to a handful of words. The second sutra gives the whole subject: yoga is
> the stilling of the movements of the mind. When the mind is still, the next sutra says, the seer rests in its own
> nature.
>
> The first pada describes those movements and how they settle: by practice and by letting go (1.12), practice kept
> up for a long time and without a break (1.14). It names the obstacles every practice meets, from illness and doubt
> to sloth, and offers a way to keep one's own mind clear among happy, suffering, good and difficult people (1.33).
> The second pada turns to method. It names the afflictions that trouble the mind, then lays out the eight limbs,
> starting with five restraints everyone can recognize: nonviolence, truthfulness, not stealing, continence and not
> grasping. Posture, which most people now mean by yoga, gets one line: steady and comfortable (2.46). The third pada
> moves through concentration, meditation and absorption to a long list of powers, which the text itself calls
> obstacles (3.37). The fourth closes on freedom, kaivalya.
>
> Read the first two padas first; they hold nearly every line that speaks to daily life, among them 2.33, on turning
> a troubling thought toward its opposite. The powers, and the results the text promises from its disciplines, are
> translated as the text states them and are no promise; the sutras on breath control are no medical advice. The
> text names Ishvara, the Lord, and Om (1.23 to 1.28), and rests on the Yoga school's view of the self.

## Numbering

Pada and sutra (`Yoga Sutras 2.46`), as the 1904 print numbers its sutra list: 51, 55, 55 and 34 sutras, 195 in all,
the count of the text read with Vyasa's commentary. Mitra's print of the text read with Bhoja's commentary has the same
order but numbers the fourth pada one lower in the sutras compared here (its 4.16 is 4.17 here, its 4.31 is 4.32);
where a Check line cites it, Mitra's number is given.

## Edition and conventions

- **Base:** the sutra list (सूत्रपाठ) printed at the end of the 1904 Anandashrama edition (below), printed pp. 1 to 5
  (scan leaves 283 to 287). It gives the sutras of the text with Vyasa's commentary, as the same volume prints them in
  full with Vyasa and Vachaspati.
- **Two reads.** Every sutra was read from the page images twice, independently (2026-12-02): reader A, the ingesting
  worker, from crops of the 3301-pixel page images; then reader B, a fresh agent given only the page images and the
  conventions, without seeing reader A's transcription. Compared letter by letter, the two reads match on 194 sutras
  and differ on one (1.50; see the corrections log).
- **Spelling and word division follow the print:** anusvara where it sets one (संप्रज्ञातः, संयमः), its joined words
  and its spaces (तत्स्थतदञ्जनता समापत्तिः, तथा रूढोऽभिनिवेशः), its double avagraha (दृश्यस्याऽऽत्मा, चाऽऽशिषो).
  The old ligature forms of the type (प्र, त्पि) are written in standard Unicode.
- **Marks:** each sutra ends with its number, written ॥ १ ॥ as the print sets it. The ॐ and danda that open the list
  before 1.1, the pada headings and closing lines, and the closing line of the list (समाप्तोऽयं
  श्रीमत्पतञ्जलिप्रणीतो योगसूत्रपाठः) are not stored.
- **Not stored:** the commentaries of Vyasa, Vachaspati and Bhoja that the same volume prints.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *Patanjalayogasutrani* (with Vyasa's commentary and Vachaspati's gloss, and with Bhoja's Rajamartanda), ed. Kashinath Shastri Agashe, Anandashrama Sanskrit Series 47, Anandashrama Press, Poona, 1904 (title page: शालिवाहनशकाब्दाः १८२६, ख्रिस्ताब्दाः १९०४), archive.org `pys-agase-1904` (edition `agashe-yogasutras-1904`), the sutra list at the end, printed pp. 1 to 5 (leaves 283 to 287) | Public domain (published 1904); the Sanskrit is copied from the page images, never from an e-text |
| Witness, every sutra | Sanskrit Wikisource योगसूत्रम्/पादः १ to पादः ४ (revisions 75719, 31155, 31156, 31157), compared by script | Compared, never stored: see the provenance finding below |
| Witness, where those two differ | *The Yoga Aphorisms of Patanjali, with the commentary of Bhoja Raja*, ed. and tr. Rajendralala Mitra, Bibliotheca Indica, Baptist Mission Press, Calcutta (issued 1881 to 1883; the scan's catalog record dates it 1881), archive.org `yogaaphorismspa00malwgoog`, Sanskrit part, page images read once | Public domain; compared, nothing copied beyond what the base holds |
| Meanings | Our own one-line English (`EN (ours)`), 2026-12-03, checked against the public-domain translations below | CC BY-SA 4.0, as the repository's meanings |

**Why the base is a print, not Wikisource (provenance finding, 2026-12-02).** The four Wikisource pages
योगसूत्रम्/पादः १ to ४ were each created in one edit, a whole pada at a time, minutes apart on 2012-03-06 (first
revisions 29082, 29084, 29086, 29087), with no source named, and they carry the marks of a converted ITRANS e-text:
भुउमिक for भूमिक (1.30), र्तंभरा for ऋतंभरा (1.48), the stray full stops of चित्तविक्षेपास्. (1.30) and संकरः.तत्
(3.17), and final म् written apart before vowels throughout. The likeliest source is an e-text such as the
sanskritdocuments.org Yoga Sutra file, whose terms forbid reposting; that site refused our script (HTTP 403), so the
match was not confirmed and was not pursued. The page योगसूत्राणि (भाष्यसहितम्) names Agashe's edition as its basis but
was pasted whole in one edit (revision 43178, 2015). As with the Upanishads (`../../vedic/README.md`, Sources and
rights), no such page is stored: the text rests on the 1904 print, and the 2012 pages serve only as an independent
witness, compared and never copied. A later edition of the same series, the third (archive.org
`in.ernet.dli.2015.311724`, dated Shaka 1854, that is 1932), was found first and set aside: it is not yet in the public
domain everywhere, and its scan is of low resolution.

## Verification

| Status | Count |
|---|---|
| print-checked | 191 |
| witness-checked | 4 (1.44 and 1.45: a last letter cut by the edge of the scan; 1.50 and 3.24: a misprint of the print corrected from both witnesses) |
| single-source | 0 |
| doubtful | 0 |

Every sutra was compared with the Wikisource e-text: 151 agree after spelling and word division are set aside, and
the other 44 differ by word division, punctuation or spelling only, except for four slips of the e-text (1.9, 1.30,
1.48, 3.18), the two misprints of the print (1.50, 3.24) and seven sutras where the e-text words differently (1.33,
2.54, 3.35, 4.17, 4.24, 4.25, 4.32). Those nine sutras, and 3.30 and 4.18, were read in Mitra's print. Mitra
agrees with the base at 1.33, 4.17, 4.24, 4.25 and 4.32, where the e-text differs. At 2.54, 3.35 and 4.18 Mitra gives
the wording of the text read with Bhoja's commentary; the base keeps the wording of the text read with Vyasa's, and
each Check line records the variant.

## Meanings

Each sutra carries one line of our own plain English (`EN (ours)`), written fresh from the Sanskrit on 2026-12-03 and
then checked against three public-domain translations: J. H. Woods, *The Yoga-System of Patanjali*, Harvard Oriental
Series 17 (1914), whose translation of the sutras without the commentary is on printed pp. xxx to xli (archive.org
`yogasystemofpata00wooduoft`); Swami Vivekananda, *Raja Yoga* (1896), its translation of the aphorisms (archive.org
`RajaYogaAndPatanjalisYogaAphorisms`); and Rajendralala Mitra's translation with Bhoja's commentary (the print named
under Sources, archive.org `yogaaphorismspa00malwgoog`). No wording is taken from any of them, and no translation still
in copyright was consulted. A technical word (citta, samadhi, klesha, ishvara, kaivalya and the like) keeps its Sanskrit
name with a short gloss in parentheses the first time it appears in each pada. The sutras are terse and lean on the
commentaries for their sense; where a few words must be supplied to make an English sentence, they are the fewest the
Sanskrit needs. The claims of powers in pada 3 (3.16 to 3.49) and the results promised in 2.35 to 2.45 are translated
as the text states them; whether any line may be offered as guidance, and which need a caution, is for stage 4.

Vivekananda's 1896 text numbers the third pada one higher from 3.22 on (his 3.22 is a sutra on the disappearance of
sound and the like, which the 1904 print's sutra list does not have) and the fourth pada differently in places; his
numbers below are his own.

**Where the sutra is ambiguous or the translators differ** (14 places; our line gives the most literal sense that can
be defended):

- **1.11, असंप्रमोषः:** literally "not stealing away". Woods (p. xxx) reads "not-adding-surreptitiously" to the object;
  Vivekananda (1.11) and Mitra (1.11, "the not letting go") read the object as not slipping away. Ours says the
  object "is not lost" and gives the literal image, "not stolen away", in parentheses.
- **1.19, भवप्रत्ययः:** Woods (p. xxxi, "caused by worldly [means]") and Mitra (1.19, "the world is the cause") take
  भव as worldly existence; Vivekananda (1.19) takes it as the cause of rebirth. Ours says the state "comes from their
  very mode of being (bhava)".
- **2.30, अपरिग्रहः:** Woods (p. xxxv) has "abstinence from acceptance of gifts", Vivekananda (2.30) "non-receiving";
  the word means not grasping or not taking. Ours: "not grasping at possessions".
- **2.36, क्रियाफलाश्रयत्वम्:** Woods (p. xxxvi) has "actions and consequences depend upon him"; Vivekananda (2.36)
  reads a power to gain the fruits of work without the work. Ours stays with the words: actions and their fruits
  "come to rest on that person", and adds the commentaries' sense in parentheses: what such a person says comes to
  pass.
- **2.39, जन्मकथंतासंबोधः:** Woods (p. xxxvi) has "illumination upon the conditions of birth"; Vivekananda (2.39) has
  "the memory of past life". Ours: understanding of "the how and why of one's births".
- **2.47, अनन्त:** Woods (p. xxxvi) keeps "Ananta" as a name (the serpent of the commentaries); Vivekananda (2.47) has
  "the unlimited". Ours: "the endless (ananta)", which allows both.
- **2.51, बाह्याभ्यन्तरविषयाक्षेपी:** Woods (p. xxxvi) has the fourth breath control "transcends" the outward and
  inward; Vivekananda (2.51) has it restrain the breath "by reflecting on" an outward or inward object. Ours: it
  "leaves behind" the outward and inward range, as आक्षेपी (throwing aside) suggests.
- **3.19, प्रत्ययस्य:** the sutra says only "of the idea". Woods (p. xxxviii) has samyama on "a presented-idea";
  Vivekananda (3.19) has "the signs in another's body". Ours: "another's idea".
- **3.31, स्थैर्यम्:** steadiness of what? Woods (p. xxxviii) supplies the mind ("motionlessness of the mind-stuff");
  Vivekananda (3.32 in his numbering) supplies the body. Ours says only "steadiness", as the sutra does.
- **3.39, उत्क्रान्तिः:** Woods (p. xxxix) supplies "[at death] the upward flight"; Vivekananda (3.40) reads a power
  over the moment of death. Ours: "passes upward (utkranti) at death".
- **3.43, बहिरकल्पिता वृत्तिः:** Woods (p. xxxix) has "an outwardly unadjusted fluctuation"; Vivekananda (3.44) has
  "real modifications of the mind, outside of the body". Ours: a movement of mind "outside the body and not merely
  imagined".
- **3.54, सर्वथाविषयम्:** Woods (p. xl) has "has all times for its object"; the word reads "having every manner as
  its object". Ours: "in every way".
- **4.29, धर्ममेघः:** the name of this samadhi is opaque; Woods (p. xli) has "Rain-cloud of [knowable] things",
  taking धर्म as the knowable things. Ours keeps the name with a literal gloss, "cloud of dharma", and does not choose
  between the readings.
- **4.33, क्रमः:** a dense definition of sequence; Woods (p. xli) has "the positive correlate to the moment ...
  is a sequence". Ours, "the succession of moments, grasped only at the end of a change", is a plain rendering; the
  commentaries are needed for its full sense.

## How to use a line

0. **Only where the audience shares the tradition** (Rajesh Namase, 2026-11-09). Most sutras are a method of training
   the mind, but the text names Ishvara and Om (1.23 to 1.28) and rests on the Yoga school's view of the self; in a
   mixed-faith thread, use the references in `../../../sayings/` instead.
1. Pick a line from Index A for a group, or from Index B for your own decisions; open the pada file, copy the Sanskrit
   exactly, and give the reference and our meaning in the same message. The sutras are short: quote the whole sutra,
   except where a row says otherwise.
2. Format: `Yoga Sutras 2.33: "वितर्कबाधने प्रतिपक्षभावनम्" (when troubled by wrong thoughts, cultivate their opposites).`
3. Hard lines apply: a line supports the point and never labels a person. 1.33 is about one's own attitude; its last
   pair (indifference toward wrongdoers) aimed at anyone calls them a wrongdoer.
4. The powers (pada 3) and the promised results (2.35 to 2.45) are never offered as promises, and the sutras on posture
   and breath (1.34, 2.46 to 2.55) are not medical advice: anyone with a heart, lung or blood-pressure condition, or
   who is pregnant, asks a doctor before holding or controlling the breath. The four on holding and controlling the
   breath (1.34, 2.49 to 2.51) carry a caution line and are never guidance.

## Index A: for groups (each sutra print-checked; meanings are ours)

| Situation in a thread | Verse | Line to quote | Our meaning |
|---|---|---|---|
| Yoga is more than exercise (Yoga Day, a class, a debate on what yoga is) | **1.2** | योगश्चित्तवृत्तिनिरोधः | Yoga is the stilling of the movements of the mind (citta: thought, feeling and memory) |
| How to settle a restless mind: practice and letting go | **1.12** | अभ्यासवैराग्याभ्यां तन्निरोधः | These movements are stilled by practice and by detachment |
| A good habit or a group effort fades after a few days | **1.14** | स तु दीर्घकालनैरन्तर्यसत्कारासेवितो दृढभूमिः | Practice becomes firmly grounded when it is kept up for a long time, without a break, and with devotion |
| Keeping one's own calm among happy, suffering, good and difficult people (about one's own attitude; never to label anyone the wrongdoer) | **1.33** | मैत्रीकरुणामुदितोपेक्षाणां सुखदुःखपुण्यापुण्यविषयाणां भावनातश्चित्तप्रसादनम् | The mind becomes clear and calm by cultivating friendliness toward the happy, compassion toward the suffering, gladness toward the virtuous and even-minded indifference toward wrongdoers |
| Fix it before it breaks: preventing trouble rather than reacting to it | **2.16** | हेयं दुःखमनागतम् | The suffering yet to come is what is to be avoided |
| A code of conduct everyone can sign | **2.30** | अहिंसासत्यास्तेयब्रह्मचर्यापरिग्रहा यमाः | The restraints are nonviolence, truthfulness, not stealing, continence (brahmacharya) and not grasping at possessions |
| One rule for all: no exceptions by birth, place, time or occasion | **2.31** | जातिदेशकालसमयानवच्छिन्नाः सार्वभौमा महाव्रतम् | When these restraints are kept everywhere, unlimited by birth, place, time or circumstance, they become the great vow |
| Stuck in angry or resentful thoughts: turn to their opposite | **2.33** | वितर्कबाधने प्रतिपक्षभावनम् | When troubled by wrong thoughts, one should cultivate their opposites |
| Yoga Day or a class: no strain in a posture | **2.46** | स्थिरसुखमासनम् | Posture should be steady and comfortable |
| Courted or flattered by people in power | **3.51** | स्थान्युपनिमन्त्रणे सङ्गस्मयाकरणं पुनरनिष्टप्रसङ्गात् | When invited by those in high places, one should feel neither attachment nor pride, for the unwanted could come again (in the text the invitation tempts a yogi far along the path; the point holds for any flattery) |
| Same facts, different readings: two people see one thing differently | **4.15** | वस्तुसाम्ये चित्तभेदात्तयोर्विभक्तः पन्थाः | Since the same object is seen differently by different minds, object and mind go separate ways (the sutra argues that the thing does not depend on any one mind) |

## Index B: personal counsel (for one's own decisions; not for quoting at a person)

| Situation | Verse | Line | Our meaning |
|---|---|---|---|
| What practice actually is | **1.13** | तत्र स्थितौ यत्नोऽभ्यासः | Practice is the effort to stay steady in that stillness |
| Letting go of a craving | **1.15** | दृष्टानुश्रविकविषयवितृष्णस्य वशीकारसंज्ञा वैराग्यम् | Detachment (vairagya) is the self-mastery of one who no longer thirsts for objects, whether seen in this world or heard of in scripture |
| What a long effort draws on | **1.20** | श्रद्धावीर्यस्मृतिसमाधिप्रज्ञापूर्वक इतरेषाम् | For others it (samadhi) comes through faith, energy, mindfulness, absorption and insight |
| Half-hearted effort | **1.21**, **1.22** | तीव्रसंवेगानामासन्नः | It (samadhi) is near for those whose zeal is intense; 1.22: even among these, zeal is mild, moderate or intense |
| Naming what gets in the way of any practice | **1.30** | व्याधिस्त्यानसंशयप्रमादालस्याविरतिभ्रान्तिदर्शनालब्धभूमिकत्वानवस्थितत्वानि चित्तविक्षेपास्तेऽन्तरायाः | Illness, dullness, doubt, carelessness, sloth, craving for pleasure, false perception, failure to reach a stage of practice and failure to hold it: these scatter the mind, and they are the obstacles |
| Too many things at once | **1.32** | तत्प्रतिषेधार्थमेकतत्त्वाभ्यासः | To prevent them (the obstacles of 1.30), one should practice on a single principle |
| Small daily disciplines | **2.1** | तपःस्वाध्यायेश्वरप्रणिधानानि क्रियायोगः | Austerity (tapas), self-study and devotion to Ishvara (the Lord) together make up the yoga of action (kriya yoga) |
| What troubles the mind, named | **2.3** | अविद्यास्मितारागद्वेषाभिनिवेशाः क्लेशाः | The afflictions are ignorance, the sense of "I am", attachment, aversion and clinging to life |
| Mistaking the passing for the lasting | **2.5** | अनित्याशुचिदुःखानात्मसु नित्यशुचिसुखात्मख्यातिरविद्या | Ignorance is taking the impermanent, the impure, the painful and what is not the self to be permanent, pure, pleasant and the self |
| Why I keep chasing some things and avoiding others | **2.7**, **2.8** | सुखानुशयी रागः | Attachment is what dwells on pleasure; 2.8: aversion is what dwells on pain |
| One's own observances | **2.32** | शौचसंतोषतपःस्वाध्यायेश्वरप्रणिधानानि नियमाः | The observances are cleanliness, contentment, austerity, self-study and devotion to Ishvara |
| Before acting on an angry or greedy thought | **2.34** | वितर्का हिंसादयः कृतकारितानुमोदिता लोभक्रोधमोहपूर्वका | Wrong thoughts such as violence, whether done, caused or approved, whether born of greed, anger or delusion, whether mild, moderate or intense, bear endless fruit in suffering and ignorance; to reflect on this is cultivating the opposite. Quote the first half; the meaning is of the whole sutra |
| Bothered by every discomfort | **2.48** | ततो द्वंद्वानभिघातः | Then one is no longer struck by the pairs of opposites (the commentaries give heat and cold as examples; it follows a steady posture, 2.46 and 2.47) |
| Learning to concentrate | **3.1**, **3.2** | देशबन्धश्चित्तस्य धारणा | Concentration (dharana) is binding the mind to one place; 3.2: meditation (dhyana) is an unbroken flow of the same idea toward that object |
| Tempted by special experiences or results in one's practice | **3.37** | ते समाधावुपसर्गा व्युत्थाने सिद्धयः | These are obstacles to samadhi; in the outgoing mind they count as powers (siddhis): the text's own warning about the powers it lists |

## Do not use in groups

The pada files mark every sutra in the rows below with a "Do not use in groups" line and the reason, 61 in all, except
1.33: it is in Index A, carries no line, and the row is a note on how to quote it. All stay readable in the Reading
Room.

| Sutras | Why |
|---|---|
| 1.23 to 1.28 | Ishvara (the Lord) and Om: religion-specific. For a group that shares the tradition only; kept out of Index A |
| 2.35 to 2.39, 2.41, 2.43 to 2.45 | Results the text promises from the restraints and observances: hostility falling away, actions and their fruits resting on the truthful, all treasures, vigor, knowledge of one's births, purity and fitness to see the self, perfection of body and senses, communion with one's chosen deity, perfection in samadhi. Translated as stated; read as guarantees they mislead. Never guidance |
| 2.42 said to someone with a grievance | "From contentment comes happiness beyond compare": aimed at someone with a grievance, it tells them to accept their lot. Private counsel only; its caution line says so (Rajesh Namase, 2026-12-03: "Yoga Sutras guidance decisions - Proceed"), and it is in no index |
| 2.40 | A distaste for one's own body and keeping from contact with others: read alone it can feed shame about the body, and the line on contact echoes the purity rules once used to keep people apart. Never guidance |
| 3.16 to 3.21, 3.23 to 3.34, 3.36, 3.38 to 3.49 | Claims of powers (siddhis): knowledge of past and future and of former births, of other minds, of the worlds and the stars; invisibility, the strength of an elephant, the end of hunger and thirst, entering another body, moving through space, becoming minute and the rest. Never as a promise, as proof that the powers are real, or as advice on health or diet. Never guidance |
| 3.22 | A power claim that also reads omens as foretelling one's death: said to someone ill or old it frightens. Never guidance |
| 4.1, 4.2, 4.4, 4.5 | Powers that come from birth, herbs, mantras, austerity or samadhi (4.1: never as advice on herbs or drugs), change into another kind of being, and minds a yogi creates. Never guidance |
| 1.34, 2.49 to 2.51 | Breathing out and holding the breath, and breath control (pranayama) with its kinds: a practice translated as the text states it, never medical advice. Anyone with a heart, lung or blood-pressure condition, or who is pregnant, asks a doctor first. Readable, never guidance |
| 1.33 aimed at a person | A note only: it is in Index A and carries no caution line, but its last pair (indifference toward wrongdoers) pointed at a named person calls them one. Quote it about one's own attitude only |
| 2.12 to 2.15 said to someone suffering | The store of karma (2.12), karma ripening as one's birth, length of life and experiences (2.13, 2.14), and "to one who discerns, all is suffering" (2.15): said to someone ill, grieving or poor they say it was earned, or that life is only pain. Private counsel only; each carries a caution line, and none is in an index |

Two sutras inside the range of the powers carry no caution: 3.35, on knowledge of purusha (the aim of the whole text,
not a power), and 3.37, the text's warning that the powers are obstacles (Index B).

**Guide lines.** The text is in the `reading` layer, so a sutra is offered as guidance only with a `Guide: yes` line.
`Guide: yes` stands on 17 sutras (proposed in stage 4, approved by Rajesh Namase, 2026-12-03: "Yoga Sutras guidance
decisions - Proceed"); each is print-checked and carries no caution: 1.2 (what yoga is), 1.12 (practice and
detachment), 1.14 (practice kept up long and without a break), 1.30 (the obstacles to any practice), 1.33 (one's own
attitude toward the happy, the suffering, the good and wrongdoers; the note above on not aiming it at a person stands),
2.3 (the afflictions named), 2.5 (mistaking the passing for the lasting), 2.7 and 2.8 (attachment and aversion), 2.16
(preventing suffering before it comes), 2.30 (the five restraints), 2.31 (one rule for all), 2.33 (turning to the
opposite thought), 2.34 (reflecting on what wrong thoughts bring; offered whole), 2.46 (a steady, comfortable posture;
never medical advice), 3.51 (no attachment or pride when courted by the powerful) and 4.15 (one object, different
minds). Every other sutra carries no `Guide:` line and stays in the Reading Room. A cautioned sutra above can never
take one, except 1.23 to 1.28 (religion-specific) and 2.12 to 2.15 and 2.42 (private counsel), whose reasons concern
only who may hear them; none of these is promoted.

**Caution labels.** The rows of `docs/caution-labels.tsv` for this text's reasons (drafted in stages 4 and 5, with the
2.42 row added on 2026-12-03) are confirmed as written (Rajesh Namase, 2026-12-03: "Yoga Sutras guidance decisions -
Proceed").

## Corrections log

- **Ingest, two reads (2026-12-02):** reader A transcribed all 195 sutras from crops of the page images of leaves 283 to
  287; reader B, a fresh agent given only the page images and the conventions, transcribed them without seeing reader
  A's work. The two transcriptions match letter for letter on 194 sutras. They differ once:
  - **1.50, प्रतिबन्धी:** reader A read प्रतिबन्धी, reader B प्रतिवन्धी. A third look at full resolution shows व,
    without the inner stroke that this type gives ब elsewhere on the page: the print has the misprint प्रतिवन्धी, and
    reader A had read the word as expected. प्रतिबन्धी is stored, as the Wikisource e-text and Mitra's print (printed
    p. 29, leaf n375) read; the sutra is witness-checked.
- **3.24, बलेषु:** both reads have वलेषु, with व where the same sutra sets ब in हस्तिबलादीनि. बलेषु is stored, as the
  e-text and Mitra's print (printed p. 73, leaf n419) read, Mitra's gloss repeating बलेषु; witness-checked.
- **1.44 and 1.45:** the scan cuts the last letter of the first two lines of leaf 284 (एतयैव, सूक्ष्मविषयत्वं, its
  anusvara partly visible). Both reads agree, and the e-text has both words; witness-checked, because part of a letter
  is not on the page image.
- Hesitations noted by the readers and settled on enlargement, with the reads agreeing: क्षुत्पिपासा (3.30), set as
  the old ligature that looks like क्षुतिपपासा at a glance; बहिरकल्पिता (3.43), which looks like बाहिर at strip size;
  वितर्का (2.34), with a broken त; ल at a line break that looks like ळ (3.20, 4.11); पूर्वक without a visarga before
  इतरेषाम् (1.20), as printed.
- **Conventions applied to the print** (listed under Edition and conventions): the opening ॐ and danda left out;
  headings and closing lines not stored. No word of the print is changed apart from the two misprints above.

## Not yet done

- **Introduction:** drafted 2026-12-11 (above), awaiting approval; release is then a change of `released` to true in
  `docs/texts.json`. MAP rows for nine sutras were added the same day.
- **Concept tags** (a `tools/concept_review.py` pass): not a release step; several released texts carry few or none.
- **Cover:** none painted; the shelf shows the cover drawn from the text's own numbers (`cover: null`).
