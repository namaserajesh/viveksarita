# Site design notes

**Source of truth for values:** `web/css/tokens.css`. This file holds the rules and the reasons; when the
two disagree, the code wins and this file is corrected. It covers the site built by `tools/build_site.py`.
The earlier single-page explorer (`docs/index.html`) is being replaced by the site; its notes are in this
file's git history.

## The idea: sutra, the thread

*Sutra* means thread. A pothi is leaves tied on a thread, a *grantha* (book) is "what is tied", and the
library's graph is threads between verses. Every rule below follows from that.

| Element | Rule | Reason |
|---|---|---|
| The mark | One node on a thread | The string hole of a manuscript leaf, and a node on a graph edge |
| Red (vermilion) | Marks the thread and the rubrics only: the line under the question, the line that ties the question to a verse, the threads of the wheel, verse references, dandas, and the underline of a link under the pointer (a link is a thread to another page). Never a button, never an error, never a focus ring | Scribes set structure in red (rubrication); a color that means one thing can be trusted |
| Covers and pages | A cover is ink in both themes: the header, the footer, the opening band of a hub. A page is paper in light mode and dark in dark mode. Dark mode changes pages only | A book's binding does not change with the reading light |
| Sanskrit | The verse is the image: set large, as stored, with its dandas in red. On a cover it is orpiment yellow; on paper it is ink | No stock art and no drawn ornament; the material is the text and the real data |
| Buttons | Solid ink on paper, paper on ink. One primary action per page; the home page is the question, so its header drops the Ask button | The primary action must not compete with the red thread |
| Errors | Said in words and marked with a sign, in the text color | Red already has a meaning here |
| Radius | 2px on every control | A formal voice; one radius family |

## Surfaces and visitor modes

| Surface | Mode | What it does |
|---|---|---|
| Home cover (question, topics wheel, seven areas) | Operate | The question is the page's headline and the label of its box. The wheel shows all 55 topics by area of life; typing lights the topics the words touch and names them under the question |
| Today's verse, and every verse | Read | The Sanskrit, our meaning, and beside them the apparatus: topic, what the line answers, how it was checked |
| Header, menu of life areas, footer | Operate | The same on every page. The menu is one component: a panel under the header on wide screens, a full screen sheet on narrow ones |

## Tokens

Three layers in `web/css/tokens.css`: primitives (raw scales), semantic roles (`--color-*`, with a separate
`--color-cover-*` set), and surface tokens (`--s-*`) that components read. A surface class (`.surface-page`,
`.surface-cover`) points the surface tokens at the right roles. Dark mode overrides semantic page roles only.

| Group | Rule |
|---|---|
| Palette | From manuscript materials: lampblack ink, paper, vermilion, orpiment yellow. Every text pair is 4.5:1 or more and every line or control border 3:1 or more, in both themes; text that steps back uses `--s-faint`, which still passes, never opacity |
| Red, twice | `--s-thread` is red as text (4.5:1); `--s-thread-line` is red as a line (3:1), so the thread keeps one bright shade across cover and page |
| Type | `--font-read` (Tiro Devanagari Sanskrit: its Devanagari and its own Latin) for everything read; `--font-ui` (Anek Latin) for controls. Sizes are a fixed scale in rem |
| Thread geometry | `--thread-pad` is the room content gives up for the thread, `--thread-off` how far left of the content it runs. On phones the thread runs inside the page's own side gutter, so content keeps its width |
| Targets | 44px on touch screens; pointer-only rows may be 36px |
| Motion | 150ms state changes only; none under reduced motion |

## Rules

- The wheel is drawn at build time (`tools/sitegen/wheel.py`) from the same data as the topic pages, so it
  never moves in the browser. It is one stop in the tab order; arrow keys move around the ring. On phones
  it is a picture without names (55 dots are too small to tap), and the topics a question touches are
  named as links under the question, at every width.
- Nothing typed is sent anywhere: inputs carry no `name` and forms no `action`.
- Hover looks sit inside `@media (hover: hover)`, so a tap never leaves a control looking hovered.
- Nothing disappears on a timer; a notice stays until it is dismissed.
- A link to a page a partial build has not written carries `data-soon` and says so instead of opening a
  missing page.
- The crisis line (Tele-MANAS 14416, from the Ministry of Health's own posts, checked 2026-11-15) sits
  directly under the question, because the page invites questions about grief, fear and death.

## Recorded exceptions to our own checklists

| Item | Why it stays |
|---|---|
| Off-white paper background | From the manuscript-paper system, with ink and red rubrics; chosen for that, and never pure white |
| A red line down the left of the page | It is the thread tying the question to the verse below, present at every width; it is on no card |
| Seven text colors (planned) | Wayfinding, like line colors on a transit map: covers, small tags and charts only |
