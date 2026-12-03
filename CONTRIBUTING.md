# Contributing to the Wisdom Library

Thank you for helping. This library stores Sanskrit texts verse by verse, each line checked against
independent sources, with plain English meanings. A wrong word here gets quoted in someone's group chat,
so every change needs evidence a reader can check. The rules below keep that promise.

## Ways to help

| You want to | Do this |
|---|---|
| Report a wrong word, number or meaning | Open a [Report a reading](../../issues/new?template=1-report-a-reading.yml) issue with the source and what it reads |
| Add a proverb or saying | Open an [Add a saying](../../issues/new?template=2-add-a-saying.yml) issue, or send a pull request to the right file in `sayings/` |
| Suggest a situation for the map | Open a [Suggest a situation](../../issues/new?template=3-suggest-a-situation.yml) issue |
| Fix something yourself | Fork, edit, run the two checks below, open a pull request |

## Adding a text with your AI agent

A coding agent (Claude Code, Codex, Cursor or another) can do most of the work of adding a text, but no step
trusts it: each stage runs in a fresh session with things it may never do, and its output is a lead until a
source shows it. The stages are the ones in "Building a new text" in the [README](README.md#building-a-new-text).

**Your agent**

| Stage | What the agent does | Commands it runs | It may never |
|---|---|---|---|
| 1. Bring in the text | Registers the text in `docs/texts.json` (`released: false`) and its base edition in `docs/editions.json`, then copies the Sanskrit from a public-domain base, verse by verse, recording the source and its rights | `python3 tools/check_index.py` | Write a meaning, or "fix" a word by judgment |
| 2. Check every line | Compares each verse with an independent witness, logs every correction with the witness that shows it, and sets each status word | `python3 tools/check_index.py`, `python3 tools/check_meter.py` | Raise a status without its evidence |
| 3. Write the meanings | Writes our own one-line English for each verse, checked against public-domain translations | `python3 tools/check_index.py` | Change the Sanskrit, or copy a translation still in copyright |
| 4. Indexes and cautions | Picks the lines for Index A and B, lists the verses never to quote in a group, rebuilds the graph and a preview of the site | `python3 tools/build_graph.py`, `python3 -I -B tools/build_site.py --preview`, `python3 tools/check_site.py --strict` | Edit a verse file |

Every stage ends with every check at 0 problems. One stage per pull request.

**You**

1. **Review.** Read each verse against the page of the print or scan it came from, and each meaning against the
   Sanskrit. You are the second read: the agent's copy is never one.
2. **Correct.** Fix what the source shows is wrong, and log the witness for each fix in the text's corrections log (in its README).
   Anything you cannot settle from a source goes in as `doubtful`, never as a guess.
3. **Submit.** Open a pull request for that one stage, with the sources you used. The maintainer re-checks it
   against the witnesses before it is merged; a text is released only after all five stages, a reviewer's pass
   included.

## The rules every change follows

1. **Evidence for every word.** A change to the Sanskrit names the source that shows the new reading:
   an edition, a manuscript or scan page, or an e-text with a link. Judgment alone ("this looks like a
   typo") is a report, never a fix, and so is a translation alone: an English rendering can support a doubt,
   but only a Sanskrit witness can change a word.
2. **Status words.** Each verse carries one status (`print-checked`, `witness-checked`, `single-source`,
   `doubtful`), each with a written test in [`scriptures/README.md`](scriptures/README.md#status-words).
   Your reading from a printed edition counts as one read; a maintainer's independent read is the second,
   and only then can a verse become `print-checked`.
3. **Our own English.** Meanings are written fresh from the Sanskrit. Never paste or lightly reword a
   translation still in copyright (most translations published after about 1930). Public-domain
   translations (Telang, Arnold, Besant, Ganguli, Griffith, Whitney, Max Müller) may be used to check a
   meaning, never copied.
4. **Copyrighted e-texts stay out.** Some editions online are reference-only or non-commercial (the BORI
   critical edition, many GRETIL files, TITUS). Use them to check a reading; never paste their text.
5. **Lines unfit for a group.** Each text's README lists verses never to quote in a group: caste, gender
   roles, insults to a community, threats, sectarian lines. Add to these lists freely; never move such a
   verse into Index A.
6. **Guidance is a separate, explicit choice.** Whether a verse may be offered as guidance (in answers, on
   life pages, as today's verse) follows from its caution by default: a "Do not use in groups" reason about who
   may hear it (devotional, religion-specific, private counsel) keeps it eligible; any other reason keeps it out.
   A verse may carry one line `Guide: no` (keep a line out of guidance although nothing flags it) or `Guide: yes`
   (offer a line from a text in the reading layer). `Guide: yes` never overrides a caution: the build stops.
   See [`scriptures/README.md`](scriptures/README.md#guide-lines).
7. **Every verse names its source edition.** A verse rests on its text's first edition in `docs/texts.json`
   unless its block carries one line `Edition: <edition-id>` (a verse re-based on a print, for example). The id
   must be in `docs/editions.json` and in the text's `editions` list, or the build stops; the audit counts verses
   whose edition is missing and must find none. See [`scriptures/README.md`](scriptures/README.md#edition-lines).
8. **One stage per change.** A pull request that changes Sanskrit should not also rewrite meanings, and
   the other way round. See "Building a new text" in the [README](README.md).

## Before you open a pull request

Run both checks from the repository root (Python 3, no packages needed):

```
python3 tools/check_index.py
python3 tools/check_meter.py
```

Both must end at `0 problem(s)` and `0 line(s) flagged`. If you changed MAP.md, a verse file, an index
or a sayings file, also run `python3 tools/build_graph.py` and commit the regenerated `docs/graph.json`
and `docs/README.md`; CI checks that they are current. Lines starting with `known:` are accepted
warnings, each listed with its reason in `tools/known.py`. The same checks run on every pull request.

## Writing style

US English for our prose; quoted text stays exactly as published. Short plain sentences. Quote a Sanskrit
line together with its reference and its meaning, since editions number verses differently.

## Review and merging

The maintainer reviews every pull request and is the only one who merges. Changes that push a religious,
communal or political agenda, or that remove a text's do-not-use entries without evidence, are closed with
a pointer to these rules. Please be patient: checking a reading against a source takes time.

## License of contributions

By contributing you agree that your contribution is licensed under the same terms as the file you change:
[CC BY-SA 4.0](LICENSE) for texts, meanings and documentation, and the [MIT License](tools/LICENSE) for
code in `tools/`.

## Conduct

Everyone taking part follows the [Code of Conduct](CODE_OF_CONDUCT.md). Discuss readings and ideas, never
people or their faith.
