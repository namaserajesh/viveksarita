# Kena Upanishad: the whole text

The *Kena Upanishad* (also *Talavakara*, from the Talavakara school of the Samaveda): four khandas, the first two in
verse and the last two in prose, all stored, one file per khanda: [`khanda-1.md`](khanda-1.md),
[`khanda-2.md`](khanda-2.md), [`khanda-3.md`](khanda-3.md), [`khanda-4.md`](khanda-4.md). Added 2026-11-22 with the
Isha Upanishad as the first complete texts of the Reading Room (decision: two layers, a Reading Room holding complete
texts and a Guide answering only from curated checked lines, Rajesh Namase, 2026-11-21; the Upanishads next in the
content order, the same day). No verse of the Kena was stored before.

**Layer and release.** The text is in the `reading` layer of `docs/texts.json`: a verse is offered as
guidance only with a `Guide: yes` line. Two carry one, 1.7 and 2.3 (Rajesh Namase, 2026-12-22). It is marked
`released: true` (Rajesh Namase, 2026-11-29: "Do it"), its hand-written introduction approved (plan v2, section 7.2).

## Introduction (approved by Rajesh Namase, 2026-11-22)

*Written 2026-11-22 for the text's Reading Room page. It goes live only once approved.*

> The Kena Upanishad takes its name from its first word, "by whom". It belongs to the Talavakara school of the
> Samaveda and is short: four sections, the first two in verse and the last two in prose, thirty-four verses in the
> print followed here (Shankara's text counts thirty-five, splitting one verse in two).
>
> It opens with a question anyone can ask: what sets the mind thinking, the breath moving, the tongue speaking, the eye
> and ear at work? Its answer is that what we are looking for is the ear of the ear and the mind of the mind, the
> awareness by which we know anything at all, which can never be held as one more thing known. Hence its best-known
> turn: it is known by the one who does not claim to know it, and the one who claims to know it does not. The line
> warns against the pride of a settled answer.
>
> The prose half tells the same truth as a story. After a victory the gods grow proud and call it their own. A strange
> being appears before them. Agni, the fire, boasts that he can burn up the whole earth, and cannot burn a blade of
> grass set in front of him; Vayu, the wind, cannot lift it. When Indra comes near, the being vanishes, and in its place
> stands Uma, a woman of great radiance, who tells him the victory was Brahman's. Anyone can follow the story, and its
> point stays: success we call our own was never wholly ours.
>
> Read the story first (sections 3 and 4), then the verses. The second section speaks most directly to everyday life:
> humility about what we know, and seeing the same life in every being. The lines on worship and on the gods speak
> from within one faith and are kept as the text has them.

## Numbering

Cited as khanda.verse in the numbering of Shankara's text (35 verses: 9, 5, 12 and 9), the numbering of the 1910
witness and the one most readers will meet. The 1911 base print counts 34: it prints 1.3 and 1.4 as one verse, so its
khanda 1 has 8 verses and its 4 to 8 are 1.5 to 1.9 here; khandas 2 to 4 number alike in both. The base's single
verse is stored as one block headed **1.3-4**, its words untouched (the print joins अनुशिष्यादन्यदेव across the two
verses by sandhi, so splitting it would change a letter). The build's heading-range rule (`covers()` in
`tools/check_index.py`) resolves an index or MAP citation of 1.3 or of 1.4 to that block, and site search answers
"kena 1.3" and "kena 1.4" with it (`web/js/search.js`, 2026-11-22: a block holding a run of verses answers each number
in the run, which also serves Uddhava 11.11.12-13). Each Check
line gives the print's own number ("its mantra 4").

| Here | 1911 print | Words |
|---|---|---|
| 1.1, 1.2 | 1, 2 | केनेषितं ..., श्रोत्रस्य श्रोत्रं ... |
| 1.3-4 | 3 | न तत्र चक्षुर्गच्छति ... ये नस्तद्व्याचचक्षिरे |
| 1.5 to 1.9 | 4 to 8 | यद्वाचानभ्युदितं ... to यत्प्राणेन ... |
| 2.1 to 4.9 | 9 to 34 (khanda numbers 2.1 to 4.9) | |

## Edition and conventions

- **Base:** the 1911 Panini Office print (below), Basu's edition with Madhva's commentary. Every verse was read from
  its page image twice, independently: reader A, then reader B in fresh context given only the page images
  (2026-11-22; see the corrections log).
- **Accents** (svara), which the print sets, are dropped.
- **Vedic nasal sign:** the print writes ꣳ five times (वाचꣳ, चक्षूꣳषि, अपीदꣳ twice, ताꣳ); it is written ं, the
  library's rule outside the Yajurveda lines (`../../vedic/README.md`, Numbering and editions).
- **Spelling, word division and avagraha follow the print** (प्रतिबोध विदितं, ह्येनं नेदिष्ठं, वेदाऽभि,
  अब्रुवन्जातवेद with न्ज).
- **Line breaks:** in khandas 1 and 2 they follow the print, except that 2.1's last word, which the print runs onto a
  third line, is joined to the second. Khandas 3 and 4 are prose, and each section is set on one line, as the library
  sets prose (Brihadaranyaka 4.4.5); the words the print divides at line ends (महि-/मेति and the like, each named on
  its Check line) are written whole.
- **Marks:** the print numbers khandas 2 to 4 twice (॥ १४ ॥ १ ॥, a running count, then the number in the khanda);
  only the khanda number is kept, written ॥ १ ॥, and the block 1.3-4 ends ॥ ३-४ ॥. The print's few slipped number
  marks (2.3, 2.5, 3.3, 4.2) are written the same way. Its commas (1.1, 1.3-4) are dropped; its ॥ at the end of a
  first line (1.5, 1.6, 1.7, 1.9, 2.5; 1.8 has a danda) and before इति in 1.3-4 are kept; the single danda inside 3.11, where two print lines
  become one, is dropped. The ॐ that opens 1.1 is left out, as in the Isha Upanishad; the prolonged-vowel mark ३ in 4.4
  is kept.
- **Not stored:** the peace chant (आप्यायन्तु) printed before 1.1 and after 4.9, and the closing line of each khanda
  (इति प्रथमः खण्डः and the rest).

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *Isa, Kena, Katha, Prasna, Mundaka and Mandukya Upanisads*, ed. B. D. Basu, with Madhva's commentary, Panini Office, Allahabad, 1911, archive.org `isakenakathapran00basu` (edition `basu-upanishads-1911`), printed pp. 22 to 44 (PDF pp. 38 to 60), page images at 300 dpi, one at 600 dpi | Public domain (published 1911); the Sanskrit is copied from the page images, never from an e-text |
| Witness | *Works of Sri Sankaracharya* vol. 4, Vani Vilas Press, Srirangam, 1910, archive.org `wg1059`: the Kena with Shankara's word commentary (padabhashya), printed pp. 36 to 75 (PDF pp. 56 to 95), page images read once | Public domain; compared, nothing copied beyond what the base holds |
| Meanings | Our own, one line per verse. The base print's English gloss was read where it bears on a word (1.2, 2.1, 3.11, 4.3) | Ours |

No e-text was copied or compared for this text.

## Verification

| Status | Count |
|---|---|
| print-checked | 31 |
| witness-checked | 3 (2.1 and 3.11: a misprint in the base corrected from its own gloss and the witness; 4.3: the two reads differ at one vowel sign, settled the same way) |
| single-source | 0 |
| doubtful | 0 |

34 blocks for 35 verse numbers (the block 1.3-4 holds two). Recorded readings of Shankara's text in the witness,
with the base kept: 2.1 दभ्रमेवापि for दहरमेवापि and no च before देवेष्वथ; 3.2 व्यजानत for व्यजानन्त; 3.9 आददीय for
आददीयं; 4.2 पस्पर्शुः for पस्पृशुः; 4.4 इतीन्न्यमीमिषदा३ for इतीति न्यमीमिषदा ३ (3.9 and 4.2 were added on 2026-12-23,
after a fresh reading of the witness from a clearer scan on 2026-12-22 showed that their Check lines said "agrees" where
the witness has another form; the stored text was right and is unchanged). Under the status rules (`../../README.md`) a recorded variant of another
tradition with the base reading kept does not lower a status. Every other difference from the witness is spelling
(ꣳ, anusvara for a class nasal), word division, avagraha, or a mark the scan does not show.

## Index A, Index B and lines not to use in groups

No indexes yet. Two verses carry `Guide: yes`, approved by Rajesh Namase on 2026-12-22 for the answer to a doubter asking
for proof of God: 1.7 (what the eye cannot see, by which one sees the eyes) and 2.3 (known by one who does not claim to
know it). The second line of 1.7, "not this that people worship here", is never pointed at anyone's worship; quote the
first line alone to a believer. The same second line closes 1.5, 1.6, 1.8 and 1.9, which carry a "Do not use in groups"
line saying so (approved by Rajesh Namase, 2026-12-27). Choosing further lines, with indexes and cautions, is a separate
step (plan v2, sections 4 and 7.2).

## Corrections log

- **Ingest, two reads (2026-11-22):** reader A read each verse from crops of the 300 dpi page images, then reader B,
  a fresh agent given only the page images and the reading conventions, read them without seeing reader A's
  transcription (told, midway, that several crops were cut off, and to confirm every verse on the whole page, which it
  did). Compared letter for letter, the two final transcriptions match on 33 of the 34 printed verses. They differ
  once:
  - **4.3, नेदिष्ठं:** reader A read ह्येनन्नैदिष्ठं, reader B ह्येनन्नेदिष्ठं. A third look at 600 dpi shows two
    slanted strokes over न्न, the print's ै: a slip, since नैदिष्ठ is no form. The print's own gloss on the same page
    reads नेदिष्ठं, as do 4.2 and the witness, so नेदिष्ठं is stored and the verse is witness-checked.
- **Two misprints both readers saw, corrected (2026-11-22):**
  - **2.1, देवेस्वथ → देवेष्वथ:** both readers read स (reader B flagged it as unsure, reader A read it clearly). देवेसु
    is no Sanskrit form; the print's gloss on the same page spells देवेषु and the witness reads देवेष्वथ.
  - **3.11, तिरोधे → तिरोदधे:** both readers read तस्मात्तिरोधे, one syllable short; the print's gloss on p. 36 reads
    तिरोदधे ("Tirodadhe, disappeared") and so does the witness.
  Each correction rests on a Sanskrit witness (the gloss of the base print and the 1910 print), as the status rules
  require; both verses are witness-checked, because the base differs at that letter.
- **Settled within one reader:** reader B first read the khanda number of 2.1 as ६ and settled it as ९ by comparing the
  print's digits; reader A read a slightly odd च in 4.5 as च, as reader B did. The breaks in the type inside श्रोत्र
  (1.2, 1.8) were read by both as no mark.
- **Conventions applied to the print** (listed under Edition and conventions): ꣳ written ं; khanda numbers only; prose
  sections on one line; 2.1's runover joined; commas and one danda dropped; 1.1's opening ॐ left out.
- **Outside review (2026-12-27, approved by Rajesh Namase the same day; GitHub issue #229):** the English of 1.2 says
  what the wise let go of, "(of the senses as the self)", as both printed commentaries explain अतिमुच्य; "these" had read
  as if they let go of Brahman. Cautions added on 1.5, 1.6, 1.8 and 1.9. No Sanskrit and no status changed.

## Not yet done

- **Introduction** (what the text is, how to read it, which situations draw on it), hand-written, before release
  (plan v2, section 7.2). Release is then a change of `released` to true in `docs/texts.json`, together with a sentence on
  this copy in the `changes` of `basu-upanishads-1911` in `docs/editions.json`, kept out until then because the public
  Sources page prints that field.
- **Curation for the Guide:** choosing verses for guidance beyond 1.7 and 2.3, with Index A or B rows and cautions, as a separate step.
- **Cover:** none painted; the shelf shows the cover drawn from the text's own numbers (`cover: null`).
- **Madhva's readings:** whether दहरमेवापि, the च in 2.1 and इतीति in 4.4 are readings of the Madhva tradition or of
  this edition alone is open, as for the 1911 print's योगक्षेमान् in Katha 1.2.2 (`../../vedic/README.md`).

**Devanagari title.** केनोपनिषत्: cut from the closing colophon of the 1911 Panini Office print, इति सामवेदीयकेनोपनिषत्समाप्ता ॥ (archive.org `isakenakathapran00basu`, leaf 0061, printed p. 45); the print's own heading is in Roman letters only. Page image read twice on 2026-12-04, both reads agreeing. The site shows it on the text's card.
