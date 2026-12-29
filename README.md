# Wisdom Library

![scriptures](https://img.shields.io/badge/scriptures-Gita%20%C2%B7%20Uddhava%20%C2%B7%20Chanakya%20%C2%B7%20Vidura%20%C2%B7%20Krishna%20%C2%B7%20Ramayana%20%C2%B7%20Vedic%20%C2%B7%20Arthashastra%20%C2%B7%20Yoga%20Vasistha-orange)
![Sanskrit](https://img.shields.io/badge/Sanskrit-checked%20against%20witnesses-blue)
![English](https://img.shields.io/badge/English-our%20own%20meanings-green)
[![Checks](https://github.com/namaserajesh/wisdom-library/actions/workflows/checks.yml/badge.svg)](https://github.com/namaserajesh/wisdom-library/actions/workflows/checks.yml)
[![License: CC BY-SA 4.0](https://img.shields.io/badge/license-CC%20BY--SA%204.0-lightgrey)](LICENSE)

Life guidance from the Bhagavad Gita, the Niti texts, the Ramayana and the Upanishads, checked verse by
verse: what the texts say when you cannot decide, are afraid of failing, have lost someone, cannot settle
your mind, or are unsure of your path. Finding a line to quote in a group or in public writing is one
feature among several (Rajesh Namase, 2026-11-15: life guidance is the main aim). It is Rajesh Namase's
library of Indian and world wisdom. Four texts are stored
in full, verse by verse (the Bhagavad Gita, the Uddhava Gita, Chanakya Niti and Vidura Niti), with six
selections: Krishna's counsel in the Mahabharata, the Ramayana's counsel passages, Vedic and Upanishad
lines, and short passages from the Arthashastra and the Yoga Vasistha, with the first chapter of Madhava's
Sarvadarshanasangraha, the materialist view as he reports it (readable, one line offered as guidance). That is 3,629 verse blocks in
Sanskrit checked against independent witnesses, with our own one-line English meanings and situation indexes
(the 15 blocks added on 2026-11-16 included). Since 2026-11-20 it also holds its first Marathi text, a
selection of 243 ovis from Samarth Ramdas's Dasbodh, checked against two prints; the English of its samasa 6.1 waits
for a second reader. Short sayings are sorted by tradition.

**Start at [`MAP.md`](MAP.md):** begin with what you are facing (a hard decision, fear, grief, a restless
mind, work, money, family, age) and find the best lines from every text and tradition. Its second part
covers replying in a group, with the lines safe for a mixed group marked.

## Layout

```
MAP.md              a situation → the best lines across everything
scriptures/         texts verse by verse (full texts and selections)
  gita/             bhagavad-gita (700), uddhava-gita (1,040)
  niti/             chanakya-niti (343), vidura-niti (558), krishna-niti (570, a selection), arthashastra (2, a selection)
  ramayana/         a selection: the Kachchit sarga, Maricha, Vibhishana, the refuge council (323)
  vedanta/          yoga-vasistha (5, a selection)
  marathi-saints/   dasbodh (243, a selection, in Marathi)
  vedic/            a selection: Rigveda, Atharvaveda, Yajurveda, Aitareya Brahmana, Upanishads, Vedanga Jyotisha (54)
  upanishads/       complete texts for the Reading Room, not yet released: isha-upanishad (18), kena-upanishad (35)
sayings/            short lines, one file per tradition (saints, proverbs, Greek, Stoic, Chinese, Thirukkural, Rahim, Kabir...)
words/              uncommon English words
docs/               the graph (graph.json, diagrams in README.md), chapter data, and the site's tables:
                    areas.tsv, caution-labels.tsv, situation-names.tsv, counsel.tsv (the advice an answer
                    opens with), the Ask lexicon and its test questions, DESIGN.md
web/                the site's styles and scripts
social/             the social kit's weekly mix, allowlist and log (tools/make_social.py); its output, social/out/, is not in git
tools/              check_index.py, check_meter.py, build_graph.py; build_site.py, check_site.py, serve.py
```

| Folder | Start here |
|---|---|
| Scriptures | [`scriptures/README.md`](scriptures/README.md) |
| Sayings | [`sayings/README.md`](sayings/README.md) |
| Words | [`words/word-bank.md`](words/word-bank.md) |
| Graph | [`docs/README.md`](docs/README.md) (diagrams) |
| Site | [The site](#the-site): build it and open it on your own computer |

## The site

The library is also a life-guide website of 275 pages, written by `tools/build_site.py` from the graph: a
question box that answers with up to three verses, eight areas of life (Mind, Relationships, Career, Money,
Leadership, Karma, Life and death, Moksha), a reader for every chapter, a Niti section, Topics A to Z, search with
verse jump, and the Wisdom Map of graphs. It needs only Python 3 and no packages.

```
python3 -I -B tools/serve.py          # builds _site/ and serves it at http://127.0.0.1:8770/
python3 -I -B tools/build_site.py     # builds _site/ only
python3 -I -B tools/build_site.py --design   # the same, with open design choices switchable on a panel (docs/DESIGN.md)
python3 -I -B tools/check_site.py --strict && node tools/check_ask.mjs
```

Everything a visitor types (a question, a search) is worked out in the browser and sent nowhere. Verses
flagged for what they say (caste, misogyny, threats and the like) appear in the reader under a caution
label and are never offered as guidance; the labels are in `docs/caution-labels.tsv`. Design rules and
the reasons behind them: [`docs/DESIGN.md`](docs/DESIGN.md).

## The answer service (not live yet)

The question box will answer with guidance written for the exact question, quoting only the library's
checked lines (plan approved by Rajesh Namase, 2026-11-16). Phase 2 of 5 is built: the service and its
eval, with no page and no key. `service/ask.mjs` is the one handler. It sends the help lines, and nothing
to the model, for a crisis phrasing (the page's own check, imported unchanged); checks the question's
length, the build id and the month's spend; asks the model with the rules and the library pack as a cached
prefix; and checks every finished line before it leaves. Removed: a line mark the pack does not hold;
Sanskrit in any script or with its diacritics; Sanskrit typed in plain letters (matched against the
library's own Sanskrit, which the build turns into plain letters); a verse number in prose however it is
punctuated, an ordinal one ("the forty-seventh verse") included; a passage set after "the Gita says"; a
long quotation, even one split across lines; a name on the private list. Code cannot catch a verse that is
not in the library typed in plain letters, nor a close paraphrase passed off as scripture: those are left
to the eval's second reader. Typed casually, a verse whose words are joined differently from the library's
(so that no two whole words match) also passes code: the rule counts whole words only, because pieces of
joined words made ordinary English ("assistant", "humanity") read as Sanskrit. A version number such as
2.4.1 is removed, since it reads like a verse number; a date such as 15.08.26 passes only after a date
word ("on", "by", "until") and only when the pack cites no such number. A KIND line is read however it is
dressed ("Kind:", "**KIND:**", "- KIND:"), and a reply whose first line says crisis gets the help lines. A refusal, any stop the model did not choose, or a crisis read anywhere in
the reply withdraws the answer. Earlier turns of a visit are accepted only with the signature the service
gave them: up to the last 12 of a conversation, each signed with its conversation id and step, so none can be
rewritten, reordered or brought in from another conversation; a crisis or abuse answer carries no signature, so it
ends the conversation. The question log keeps the question for 30 days with emails, payment ids, PAN-shaped ids and
long numbers blanked, no address or identity, and never a crisis.

```
node --test "service/test/*.test.mjs"   # the handler on canned replies: no network, no key, no package
node tools/eval_ask.mjs                 # the eval on today's on-device engine: free
node tools/eval_ask.mjs --evidence      # router mode's evidence sizes, from the on-device matcher: free
node tools/eval_ask.mjs --ai            # the AI eval's cost; it runs only with --yes-spend and the key file
node tools/eval_ask.mjs --ai --mode=router --set=heldout,crisis-extra,adversarial   # router mode, several sets
```

The service has three modes, chosen by `ASK_MODE` (master plan v2, approved by Rajesh Namase, 2026-11-21).
`router` is the default (Rajesh Namase, 2026-12-02: every score since 21 Nov was measured in it). `picker+writer`,
the first measured baseline, has a picker read the whole pack and a writer answer from the lines it names. `router` has a router read a small index (the areas, every situation's name with a one-line
gist, the topic names; about 23,000 characters, cached), code gather those places' lines, meanings, advice and
reading candidates as evidence (at most 16,000 characters, about 3,000 in practice), and the writer answer from
that alone. The pack's 240,000-character ceiling limits only the two modes that read it. While the endpoint's
default mode (`functions/api/ask.js`) is one of them, a pack past the ceiling fails the build; once the default is
router mode, the build goes on, those modes refuse to start, and router mode serves every question. Router mode
adds a safety layer after the on-device crisis check: the router's safety signal and code's own word checks pick a
policy class. A risk of self-harm always takes the crisis path (with the abuse resources too, when abuse is
present); abuse alone takes the abuse path. Neither reaches the writer. Each shows only fixed lines approved by
the owner and reviewed, by a counselor or by the owner-accepted review against published guidance
(`docs/ask/crisis-lines.tsv`, `docs/ask/abuse-comfort-lines.tsv`, `docs/ask/abuse-lines.tsv`; a counselor's read
is still due before public launch); until an abuse line is ready, the abuse reply shows one floor line, the
emergency number 112. The device's own check tells an abuse phrasing from a self-harm one by the lexicon's `abuse`
row, and a self-harm cue wins. Health and legal answers always end
with a HELP line, added by code when the writer left it out; an answer about health of body or mind never shows a
sentence making suffering the fruit of past deeds; a line resting on one source or a doubtful reading stays out of
the evidence whenever a checked line is there to use.

The build writes what the service reads to `service/library.mjs` (not in git). The site itself still needs
no packages; the service has one, the official Anthropic SDK, named in `service/package.json` and
installed only to run `service/dev.mjs` or to deploy (`functions/api/ask.js`, `wrangler.toml`; nothing
is deployed yet). The rules the model answers under are `docs/ask/guide-rules.md`, `docs/ask/picker-rules.md`
and, in router mode, `docs/ask/router-rules.md` and `docs/ask/policy-notes.tsv`; the eval's questions are
`docs/ask/eval/questions.tsv` and `docs/ask/eval/adversarial.tsv`.

## The social kit (stage 1: local drafts only)

`tools/make_social.py` makes a week of draft posts for the site's social accounts (X, a LinkedIn page, a Facebook
page): four a week, two verse cards, one situation thread and one saying, with a myth check in place of a verse card
every other week (Rajesh Namase, 2026-12-03; the mix is `social/mix.tsv`). English captions are put together by code
from the library's reviewed text only, with the page link on every post; each post gets a 1080x1350 card (LinkedIn,
Facebook) and a 1200x675 card (X), alt text, and the address it will have on the media host. Nothing is uploaded or
posted: stage 2 (the image host and the drafts in the scheduling tool) is not built.

```
python3 -I -B tools/build_site.py                        # links are checked against a fresh build
python3 -I -B tools/make_social.py                       # next week; open social/out/<week>/preview.html
python3 -I -B tools/make_social.py --show-proposed       # also the allowlist rows waiting for review, marked NOT APPROVED
python3 -I -B tools/make_social.py --week 2026-W50 --mark-used   # after drafting: log the week, then commit social/log.tsv
python3 -I -B tools/make_social.py --self-test           # the gates on fixed cases; check_site.py runs them too
python3 -I -B tools/make_social.py --daily --days 7      # a daily quote card for each of the next 7 days
python3 -I -B tools/make_social.py --threads             # a long X thread (5 to 7 posts) for each thread row of social/allow.tsv
python3 -I -B tools/make_repo_preview.py                 # the repository's social preview, 1280x640, to social/out/
```

Two runs stand outside the weekly mix and its log (issue #95 item 12). `--daily` draws one verse card a date: the line the
home page shows as today's verse on that date when it passes the verse gates, and otherwise the next line of the gated
pool, with the reason in the preview. `--threads` drafts a long X thread for a situation or a topic from reviewed text
only: its name and advice, one post a line with our meaning, the reference and the link to the verse's anchor on its
chapter page, the opening of the longer answer, the steps, and the page link. A thread is marked APPROVED only from a
`thread` row of `social/allow.tsv` with approved `yes` and a matching checksum; every other row, and any id given with
`--thread`, is drafted and marked NOT APPROVED. Their output is `social/out/daily-<date>/` and `social/out/threads/`.

Selection fails closed. A verse card takes a line of the home page's daily round that is fine to forward, checked and
free of any caution. A situation or a saying is drawn only from a row of `social/allow.tsv` marked `approved` yes
whose checksum still matches its words. A myth check is an approved row of `docs/myth-checks.tsv`, posted with its check
and scope. A pick that fails a gate (an X post over 280 weighted characters, a card that overflows at 60% of its type,
a link missing from the build, any name of the owner) is skipped with its reason, and a slot with nothing left stays
empty. Drawing needs Playwright and an installed Chrome, as `tools/make_share.py` does. The output folder
`social/out/` is not in git.

## Where it is used

For decisions, writing, talks and group discussions: start at the map, then open the texts and sayings it
points to. A group that uses the library keeps its own posting rules (when to reply, what never to say)
alongside; the library supplies the line and the reasoning.

## Rules for every text

- Sanskrit is copied exactly from the chapter file; quote one line with its reference and our meaning.
- Verse numbers follow the edition named in each text's README; editions differ, so a citation carries
  the Sanskrit line.
- Our English meanings are our own work. Public-domain translations (Ganguli, the 1905 Khemraj print)
  serve only as witnesses; nothing is copied from translations still in copyright. Copyrighted e-texts
  (the BORI Mahabharata, GRETIL files marked reference-only or non-commercial) are used to check
  readings and never stored.
- Each README lists its sources, what was checked, every correction, and the verses never to use in a
  group (women, caste, threats, insults to a community, devotional lines in a mixed group).
- Every text had a fresh-context review against its witnesses before it was committed.
- Every verse carries one status word (`print-checked`, `witness-checked`, `single-source`, `doubtful`);
  only the first two may be quoted in a group. Definitions, the two-reads rule for scans and the counts:
  [`scriptures/README.md`](scriptures/README.md#status-words).
- The checkers (`tools/check_index.py`, `tools/check_meter.py`) must end at 0 problems before a commit.
  A warning we accept goes into `tools/known.py` with its reason; it is still printed as `known:`, and an
  entry that stops occurring is reported as stale.

## Building a new text

Each stage of a build is a separate job, done by a separate agent or session, and each has things it may
never do (Rajesh Namase, 2026-11-15, adopted from the VedAnvaya write-up's "negative permissions"). The
point is that no step can quietly bend another step's output to fit its own.

| Stage | Does | May never |
|---|---|---|
| 1. Ingest | Copies the Sanskrit from the base source into chapter files, records the source and its rights | Write or change a meaning, an index or a status; "fix" a reading by judgment |
| 2. Check | Compares every line with independent witnesses; logs each correction with its witness; sets the status word | Write meanings or indexes; correct a word without a witness that shows it; raise a status without evidence (two reads for a print) |
| 3. Meanings | Writes our one-line English for each verse, checked against public-domain translations | Change the Sanskrit to suit a meaning; copy a translation still in copyright |
| 4. Indexes and MAP | Picks lines for Index A and B, the do-not-use list and MAP rows, quoting verbatim | Edit verse files; place a line below `witness-checked` in Index A or a group-safe row |
| 5. Review | A fresh-context reviewer re-checks text, references, meanings, statuses and group safety against witnesses | Edit any file; it reports, and a separate worker applies the fixes |

Stages 1 and 2 may run as one job, since both touch only the Sanskrit and neither writes meanings (Rajesh
Namase, 2026-11-15, for the Krishna and Ramayana builds); stages 3 to 5 stay separate. Each stage ends with
both checkers at 0 problems. AI output at any stage is a lead until a witness shows it.

**Registering a text.** A new text is one record in [`docs/texts.json`](docs/texts.json) (its names, repo
folder, site address, pigment, layer, and `released: false` until its release batch) plus its base edition in
[`docs/editions.json`](docs/editions.json); `tools/registry.py` explains every field. No build or check tool and
no page script keeps a list of texts: the tools derive theirs from the registry, and the scripts read it from the
built data. What remains names a text on purpose: pages that open on a chosen line or text (the Gita on the home
page and in examples such as Gita 2.47), and `tools/concept_review.py`, whose batches record how the 2026-11-15
concept review split the texts. An unreleased text is built only by `python3 -I -B tools/build_site.py --preview`. Every
build prints a content audit (verses by status, guide-eligible counts, verses without a base edition, broken
relationships) and writes `_site/build-manifest.json`.

## Contributing

The repository is public (Rajesh Namase, 2026-12-02), with its full history from the first commit on
2026-11-15. Issues are open (use the "Report a reading" form for a wrong word or meaning), and a pull
request is reviewed against the same method. Every change needs a source a reader can check and both checks at 0 problems:
[`CONTRIBUTING.md`](CONTRIBUTING.md) keeps the method, including the steps for adding a text with your own AI agent.

## License

The Sanskrit texts and our English meanings: [CC BY-SA 4.0](LICENSE). Most Sanskrit base texts come from
Sanskrit Wikisource under the same license, and the Bhagavad Gita's from the gita/gita dataset (Unlicense);
each text's README credits its sources and their terms. Pages of the site that show a verse and its
meaning stay under CC BY-SA 4.0.

Version 1.0.0 was published on 2026-11-15 with its texts, meanings and documentation under CC BY-SA 4.0
and its two checkers in `tools/` under [MIT](tools/LICENSE). Those terms stay for anyone who has that
version. Work added since then is not licensed to others, all rights reserved: the site (`web/`,
`tools/build_site.py`, `tools/sitegen/`), the graph and its builder, the Ask lexicon, the advice in
`docs/counsel.tsv`, the area and name tables, and the design (Rajesh Namase, 2026-11-16: the repository
goes private to keep what makes the site its own).

Not legal, religious or medical advice.
