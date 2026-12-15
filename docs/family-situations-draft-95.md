# Family situations, issue 95 item 1: draft for approval

Status: draft. Rajesh Namase has not approved this wording yet, and nothing in this note ships
anything by itself. It records a check of the five family situations named in issue 95 item 1
against the rows already in the library, plus the one wording change proposed with it.

## What was found

All five situations already exist. Adding them again would duplicate them, so this draft keeps
the existing labels and ids and changes only the dowry counsel, which named no law.

| Issue 95 item 1 situation | Existing MAP.md row, theme L9 | Counsel id in docs/counsel.tsv |
|---|---|---|
| Love or marriage the parents oppose | My parents disapprove of the person I want to marry, line 188. The parent side is its own row: I object to my child's marriage, line 189 | s:L9:my-parents-disapprove-of-the-person-i-want-to-marry and s:L9:i-object-to-my-child-s-marriage |
| Choosing a partner | Whom to marry, line 190 | s:L9:whom-to-marry |
| An elder caught between a youngster and the parents | Mediating between a young couple and their parents, line 191 | s:L9:mediating-between-a-young-couple-and-their-parents |
| In-laws | Friction with in-laws, line 192 | s:L9:friction-with-in-laws |
| Dowry pressure | Dowry, and what to do about it, line 193 | s:L9:dowry-and-what-to-do-about-it |

## Shape, field by field

Each situation is a set of records that must agree with one another:

1. One row in MAP.md with five fields: Situation, Best line, Also, For a mixed group, and
   Group-safe. A line cites its text and reference, then (A) for Index A, (B) for Index B, or
   (file) for a verse file line no index lists, then the Sanskrit in quotes and our meaning in
   brackets. Group-safe is Yes or Private. The six rows above are Private, Private, Private,
   Yes, Yes and Private in row order. The two Yes rows lead with an Index A line, and the
   Private rows lead with a (file) line, which is private counsel.
2. One row in docs/counsel.tsv with two fields: id and counsel. The voice rules in that file
   header: it speaks to you, the situation is understood first, then one way to see it, and the
   last sentence is one step to take. It names no text and no speaker. The other five counsel
   rows run 51 to 55 words, inside the 30 to 55 word rule.
   The dowry row runs 66 words. That row already carried a recorded exception, dated
   2026-12-06 in the same header, because it states the law and puts safety first.
3. One row each in docs/explain.tsv (id and explain, one to three paragraphs), docs/next.tsv
   (id and next steps) and docs/examples.tsv (id, status and example). All six ids have all
   three rows, and all six examples are marked approved. No change is proposed to them.
4. Ask matching rows in docs/ask/lexicon.tsv for all six ids, so a question about a love
   marriage, a partner choice, an elder between the two sides, in-laws or dowry reaches the
   right situation. No change is proposed to them.

## The one proposed change

The dowry counsel said dowry is against the law in India and named no law. It now reads:

> A marriage is being weighed in cash, gold or a car, and it sits wrong with you. Giving,
> taking or demanding dowry is an offense in India under the Dowry Prohibition Act, 1961, sections 3 and 4, and
> wealth counts for little where conduct is poor. If anyone threatens or harms you over it,
> your safety comes first: call 112. Today, tell one person in your family where you stand.

Law check, 2026-12-15, against the Act text on India Code
(https://www.indiacode.nic.in/bitstream/123456789/18459/1/dowry_prohibition_act_1961.pdf):
section 1 gives the short title, the Dowry Prohibition Act, 1961, sections 3 and 4. Section 3 is the penalty for
giving or taking dowry, and it covers a person who gives, takes or abets the giving or taking
of dowry. Section 4 is the penalty for demanding dowry, directly or indirectly, from the
parents, other relatives or guardian of a bride or bridegroom. So giving, taking or demanding
dowry is an offense in India under that Act, and the counsel says no more than that. It does
not call a gift given with no demand dowry. The same sentence shape already stands in
docs/ask/policy-notes.tsv for the dowry topic.

No situation here judges a community, a caste or a religion. The marriage rows judge character
and conduct only, and the parent side longer answer in docs/explain.tsv already says an
objection that rests on caste, income or what relatives will say ranks below one that rests on
character.

## Verses used, with status evidence

Every verse the six rows cite was read in its verse file. All 14 are witness-checked or
better, and none carries a do not use line in its block. Thirteen are witness-checked and one,
Kumarasambhava 5.5, is print-checked.

| Verse | Where it stands in the rows | Status in its verse file |
|---|---|---|
| Gita 17.15 | Best line, parents oppose; Also, parent side | witness-checked, scriptures/gita/bhagavad-gita/chapter-17.md line 121 |
| Vidura 5.34.9 | Also, parents oppose | witness-checked, scriptures/niti/vidura-niti/chapter-34.md line 83 |
| Vidura 5.34.46 | Also, parents oppose; Best line, parent side and whom to marry | witness-checked, scriptures/niti/vidura-niti/chapter-34.md line 426 |
| Kumarasambhava 5.5 | Also, parent side | print-checked, scriptures/kavya/kumarasambhava/canto-05.md line 20, with a Guide yes line |
| Vidura 5.39.34 | Also, whom to marry | witness-checked, scriptures/niti/vidura-niti/chapter-39.md line 322 |
| Vidura 5.36.29 | Also, whom to marry and dowry | witness-checked, scriptures/niti/vidura-niti/chapter-36.md line 306 |
| Krishna Niti 5.91.15 | Best line, mediating | witness-checked, scriptures/niti/krishna-niti/udyoga-5-91-to-vidura.md line 142 |
| Krishna Niti 12.82.11 | Also, mediating | witness-checked, scriptures/niti/krishna-niti/shanti-12-82-narada.md line 111 |
| Krishna Niti 5.91.17 | Also, mediating | witness-checked, scriptures/niti/krishna-niti/udyoga-5-91-to-vidura.md line 160 |
| Atharvaveda 3.30.5 | Best line, in-laws | witness-checked, scriptures/vedic/atharvaveda.md line 25 |
| Vidura 5.39.22 | Also, in-laws | witness-checked, scriptures/niti/vidura-niti/chapter-39.md line 214 |
| Vidura 5.35.36 | Also, in-laws | witness-checked, scriptures/niti/vidura-niti/chapter-35.md line 354 |
| Vidura 5.36.28 | Best line, dowry | witness-checked, scriptures/niti/vidura-niti/chapter-36.md line 297 |
| Vidura 5.40.2 | Also, dowry | witness-checked, scriptures/niti/vidura-niti/chapter-40.md line 17 |

## What approval would settle

1. The dowry counsel wording above, with the Act named and the safety step kept.
2. Whether the five situations as they stand, with the parent side row beside the first one,
   close item 1 of issue 95 once the wording is approved.
