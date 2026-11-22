# Vairagya Shataka: full text and index

Bhartrihari's *Vairāgya Śataka*, the hundred verses on detachment, in the 113 verses of K. T. Telang's 1874 edition,
ten verses to a file (`verses-001-010.md` to `verses-091-100.md`, then `verses-101-113.md`), each verse with our own
one-line English meaning. Added 2026-11-22 (Rajesh Namase, 2026-11-22: his Mama's sources go in the order Niti Shataka,
Vairagya Shataka, Yoga Vasistha, then Mahabharata and Ramayana lines; the Shringara Shataka is not wanted).

The text sits in the **Reading Room** (`layer: reading` in `docs/texts.json`) and is **not released**: it builds only
in a preview build (`tools/build_site.py --preview`) until the introduction below is approved (Rajesh Namase,
2026-11-21: whole texts go into the Reading Room, only curated and checked lines are offered as guidance, and each
Reading Room text gets a hand-written introduction before release).

**Why `scriptures/kavya/`.** The Vairagya Shataka is a poem collection (a *śataka*, a century of independent stanzas),
not a treatise: it is neither Niti (its companion, the Niti Shataka, belongs there) nor a Vedanta text, though its last
verses turn to Brahman and to Shiva. A `kavya` group keeps it apart from both and leaves room for other poem
collections.

## Introduction (draft for the owner to read and correct)

The builder has no place for a text introduction yet, so the draft lives here.

> **What it is.** About fifteen hundred years ago a poet named Bhartrihari wrote three "centuries" of short poems: one
> on worldly wisdom (Niti), one on love (Shringara) and one on letting go (Vairagya). Tradition makes him a king who gave
> up his throne; nothing certain is known. The Vairagya Shataka is the third: about a hundred self-contained verses,
> each a small picture with a sting at the end. It is poetry, not doctrine. The speaker begs at rich men's doors and
> hates himself for it, watches his body age, laughs at kings who quarrel over a clod of earth, and keeps turning to
> the same question: why do we hold on so tightly to what is certain to leave us?
>
> **How to read it.** Read a verse at a time, slowly, and stop where one catches. The verses are not an argument in
> order; Telang's print groups the early ones under small headings (against craving, on the proud, on Time) and then
> lets them run. Many are spoken to the poet's own mind ("Heart, why do you suffer so"), and they read best that way:
> as someone talking himself out of a habit. Expect sharp pictures and strong words. A few verses speak about women,
> the body or worldly life with a disgust that belongs to an ascetic tradition and to its age; they are kept, so the
> book is whole, and marked so that no one quotes them as counsel. The closing verses are devotional, addressed to
> Shiva.
>
> **Which situations it speaks to.** Wanting more and never feeling it is enough (verses 12, 14, 50); chasing other
> people's approval (34); the pride that comes with a little knowledge (31); putting off what matters until it is too
> late (88); the slow work of letting go of something we have outgrown (16, 108). It is a book for a quiet hour and a
> settled mind. It is not a book to hand to someone grieving or in crisis: its talk of the body as worthless and of life
> as empty was written for people choosing renunciation, and it can wound someone who did not choose their loss.

## Numbering: Telang's 1874 count

Verse numbers follow our base print, Telang's edition, which numbers the Vairagya Shataka 1 to 113 straight through
(verse 1 is the opening salutation). Editions of Bhartrihari differ widely in which verses they include and in what
order, so **always paste the Sanskrit line with the number**. The 1899 Nirnaya Sagar print, our second witness, arranges
the verses in ten sections and numbers them differently; the corrections log gives its number beside ours where it has
the verse. Telang's further "Miscellaneous" stanzas (printed pp. 68 onward) are not part of his text and are not stored.
Kosambi's 1948 critical edition was not consulted, so no Kosambi numbers are given.

Telang prints headings between the early verses. They are kept in the files as section headings (in Devanagari, with
our English gloss).

Short meters are stored one half-verse to a line and long meters one quarter-verse (pada) to a line, as the print sets
them, with the print's hyphen where a word runs over a line. Verse 27, printed as four short lines, is stored as two
half-verses.

## How to use a verse

0. **Only where the audience shares the tradition** (Rajesh Namase, 2026-11-09). The last part of the book is Shiva
   devotion; in a mixed-faith thread use the Greek, Stoic, Thirukkural, Rahim or Kabir references in
   `../../../sayings/README.md` instead.
1. Pick it from the index below, open the file, copy the Sanskrit exactly.
2. Quote **one line** unless the verse is short. Give the reference and our one-line meaning in plain English.
3. Format: `वैराग्यशतकम् 50: "मनसि च परितुष्टे कोर्थवान्को दरिद्रः" (when the mind is content, who is rich and who is poor?).`
4. Never hand a verse about the body, old age or the emptiness of life to someone who is grieving, ill or in crisis as if
   their loss did not matter. Those verses are marked "Do not use in groups" and are never offered as guidance.

## Index A: for groups

Pending: filled once every verse is print-checked (second independent read and the 1899 witness comparison under way, 2026-11-22). No verse is offered as guidance or quoted in a group until then.

## Index B: personal reflection (for one's own decisions; not for quoting at a person)

Pending: filled once every verse is print-checked (second independent read and the 1899 witness comparison under way, 2026-11-22). No verse is offered as guidance or quoted in a group until then.

## Proposed guide lines

The text is in the Reading Room, so a verse is offered as guidance only with a `Guide: yes` line. The lines below
carry one; this is a proposal for the owner to trim. Each is print-checked, carries no caution, and reads well alone.

Pending: filled once every verse is print-checked (second independent read and the 1899 witness comparison under way, 2026-11-22). No verse is offered as guidance or quoted in a group until then.

## Do not use in groups

The verse files mark every such verse with a "Do not use in groups" line and the reason.

Verses 3, 105, 106, 107 and 111 (despair: they say life holds no happiness), 96 (welcomes death; Kashi), 11, 20, 27, 60, 62 and 106 (women and the body), 56 (caste names as labels), 81 (dismisses Vedic ritual), 22 (calls a person wicked; private counsel only), and the Shiva devotion verses (32, 42, 43, 49, 72, 75, 91, 93, 97, 99, 100, 113: religion-specific).

## Sources and verification

| Part | Source | Check |
|---|---|---|
| Base text | K. T. Telang, *The Nitisataka and Vairagyasataka of Bhartrihari*, Bombay Sanskrit Series 11, Bombay, 1874; archive.org item `dli.granth.78136_202305` (Public Domain Mark), PDF pages 85 to 117 (printed pp. 35 to 67) | Transcribed from the page images (the scan's OCR is unusable for Devanagari); first read complete, all 113 verses pass the meter check; second independent read pending |
| Second witness | *Nitishringaravairagyashatakas* with Hari Prasad's commentary, Nirnaya Sagar Press, Bombay, 1899; archive.org item `PLQL_niti-shringar-vairagya-shatakam-with-tika-by-hari-prasad-1899-nirnaya-sagar-press` (CC0), PDF pages 128 to 200 | Verse-by-verse comparison pending |
| English | Our own one-line meanings (2026-11-22) | Not taken from any published translation |

## Corrections log

- 2026-11-22: first read of every verse from the Telang page images (reader A). Pending: the second independent read (reader B, page images only), the comparison of the two reads, and the 1899 witness comparison. Statuses stay `single-source` until both reads agree.
