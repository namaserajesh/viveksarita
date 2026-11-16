# Explorer design notes

**Source of truth:** the `:root` token block at the top of `docs/index.html`. This file holds the rules and
the reasons; when the two disagree, the code wins and this file is corrected.

## The surfaces

One page, three surfaces. Life guidance comes first (Rajesh Namase, 2026-11-15); replying in a group is a
feature behind a disclosure. The page opens on Ask and Guidance (Rajesh Namase, 2026-11-15: "New explorer
home").

| Surface | Visitor mode | What it does differently |
|---|---|---|
| Ask and Guidance (first screen) | Operate | Two tabs. Ask: one question box whose label is the page's headline, set in the reading face; example questions; a privacy line that states exactly where the question goes. Guidance: the life feelings and themes as chips |
| Answer | Read | A calm reading column (about 40rem): the question restated, then up to three lines, each with its Sanskrit, our meaning and why it was chosen. Fewer lines when the match is narrow; never padding |
| Explore the library | Operate | Search, the group filter, the connection map, the detail card and Browse, as before |

## Tokens (names follow `--{category}-{item}-{variant}`)

| Group | Tokens | Rule |
|---|---|---|
| Color roles | `--color-bg`, `-surface`, `-text`, `-text-muted`, `-border`, `-border-control`, `-placeholder`, `-edge`, `-focus`, `-selection` | Text roles at 4.5:1 or more, control borders and map lines at 3:1 or more, in both palettes |
| Action | `--color-accent`, `-accent-strong` (hover), `-on-accent`, `-accent-soft` | The accent means "act here" only: buttons, links, the current chip. Never a type or a status |
| Status | `--color-safe`, `-private`, `-warn` (+ `-soft`) | Every status is also written in words; color never carries it alone |
| Node types | `--color-type-<type>` | Distinct hues for verse, situation, feeling, theme, saying, chain, arc, idea, text; used only as a small dot or a map mark, with the type written beside it |
| Space | `--space-1` to `--space-6` (0.25 to 2.5rem) | |
| Radius | `--radius-control` 8px, `-card` 10px, `-pill` 1.25rem, `-badge` 6px | Pills use 1.25rem so a wrapped label never runs into a curve |
| Type | `--text-xs` 12px, `-sm` 14px, `-md` 16px, `-lg` 18px, `-xl` 20px, `-2xl` 26px, `-3xl` 36px | Seven steps; `-3xl` is only the question headline |
| Faces | `--font-sans` (UI), `--font-reading` (answers, the headline, the wordmark), `--font-deva` (Sanskrit) | The reading face is a system serif stack (Iowan Old Style, Palatino, Georgia): no download, and a book's voice for counsel |
| Motion | `--duration-fast` 150ms | Only a 1px press on the primary button, off under reduced motion |
| Target | `--target` 2.75rem | Every control is at least 44px tall |

Dark mode overrides the color roles only: under `prefers-color-scheme: dark`, and again under
`:root[data-theme="dark"]` so the Theme picker (System, Light, Dark; stored in `localStorage`) wins either way.
Fonts: the system UI face, a system serif for reading, and Noto Sans Devanagari then the system
Devanagari faces for Sanskrit (`lang="sa"`). No web fonts, shadows, gradients, glows, emoji or icon bullets.

## Rules

- Ask routes a question to curated material only: everyday words in `docs/ask/lexicon.tsv` point at
  themes, situations and ideas, and the lines offered are those situations' best lines and reviewed idea
  tags. A line flagged for what it says (`guide_ok` false) is never offered. A crisis phrase shows the
  helpline and nothing else. No model writes an answer until an AI service is approved and wired; the
  privacy line changes with it.
- The tabs follow the WAI-ARIA pattern (roving tabindex, arrow keys, Home and End); the selected tab is an
  underline drawn with a border, so forced-colors mode keeps it.
- Enter asks and Shift and Enter adds a line, with the input-method guard (`isComposing`, `keyCode` 229).

- The map is decoration (`aria-hidden`); the list of buttons in the detail card holds the same first-step
  links and is the accessible path. Every map mark has a `<title>` and a tap area of at least 44px.
- Private lines are a hollow ring on the map and carry a "Private" or "Do not quote in a group" badge in
  every list; "Quoting in a group?" hides them everywhere, chain steps included, and says how many it hid.
- The small uppercase type label above a heading is wayfinding (which kind of entry this is), set in the
  muted color with a type dot; it is the one eyebrow on the page and is kept for that reason.
- The view lives in the hash: `id`, `via` (the chain or arc being stepped through), `q` and `safe=1`.
- Focus moves to the entry heading after every navigation except the first load; one status region
  announces search counts and filter changes.
- Every state is written: loading, load error with retry, no JavaScript, an unknown link, no search
  results, an empty query, no links left after filtering, a verse with no curated links (nearby verses and
  the text's README are offered), more links than shown (a Show all button).
- The crisis line (Tele-MANAS 14416, from the Ministry of Health's own posts, checked 2026-11-15) stays in the
  header because the page offers guidance on grief, fear and death.
