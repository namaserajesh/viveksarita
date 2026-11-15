# Explorer design notes

The rules `docs/index.html` follows. Change them here first, then in the page.

## What the page is for

Visitor mode: **Operate**. A reader arrives with a feeling or a situation and leaves with one line they can
quote safely, or knowing which lines to keep private. Familiar patterns and legibility beat expression.

## Tokens

All colors, radii and spacing are CSS custom properties on `:root`, with a dark set under
`prefers-color-scheme: dark`. No other hex values in the page.

| Token | Use |
|---|---|
| `--bg`, `--surface`, `--ink`, `--muted`, `--line` | Page, cards, text, secondary text, borders |
| `--accent`, `--accent-soft` | The one action color (Search, selected chip, links) |
| `--safe`, `--private`, `--warn` (+ `-soft`) | Badges: fit for a group, private, not yet checked |
| `--t-<type>` | One color per node type (verse, situation, feeling, theme, saying, chain, arc, text, idea) |
| `--focus` | Focus ring, 3px |

Type: the system UI font for English; Noto Sans Devanagari, then the system Devanagari faces, for
Sanskrit (`lang="sa"`). Sizes in `rem`. No web fonts are loaded.

## Rules

- The map is decoration for sighted mouse users (`aria-hidden`); the list of buttons beside it holds the
  same first-step links and is the accessible path. Every control is a `<button>` or a link.
- The map is drawn at the box's own width, so labels stay at their CSS size on a phone.
- Structure edges (verse in text) never appear in the picture; computed and reviewed links are dashed and
  dotted so they never pass for curated ones.
- Private lines are faded and badged; "Only lines fit for a group" hides them everywhere.
- Every state is written: loading, load error with retry, no search results, no links left after filtering,
  more links than shown.
- The view lives in the URL hash, so a link opens the same node.
- No gradients, glows, emoji, icon bullets or decorative accent borders.
