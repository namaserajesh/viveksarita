# Site design notes

**Source of truth for values:** `web/css/tokens.css`. This file holds the rules and the reasons; when the
two disagree, the code wins and this file is corrected. It covers the site built by `tools/build_site.py`.
The earlier single-page explorer (`docs/index.html`) was removed in 1.2.0 once the site covered it; its
notes are in this file's git history.

## The idea: sutra, the thread

*Sutra* means thread. A pothi is leaves tied on a thread, a *grantha* (book) is "what is tied", and the
library's graph is threads between verses. Every rule below follows from that.

| Element | Rule | Reason |
|---|---|---|
| The mark | One node on a thread | The string hole of a manuscript leaf, and a node on a graph edge |
| Red (vermilion) | Marks the thread and the rubrics only: the line under the question, the line that ties the question to a verse, the threads of the wheel, verse references, dandas, the underline of a link under the pointer (a link is a thread to another page), and the underline of the current section in the header and the section bar (where you are on the thread). Never a button, never an error, never a focus ring | Scribes set structure in red (rubrication); a color that means one thing can be trusted |
| Covers and pages | Rajesh Namase, 2026-11-20, choosing the home page's design as the site's theme: the header sits on the page's paper and the footer on the wash, opened by a 1.5px red rule. The inner pages follow from that choice. A hub opens on paper, like the home hero. A cover is kept only where a text is bound: a text's own pages open on that text's deep pigment, a book on the shelf stands on its deep pigment, and the shelf itself stands on a night band (the home page, Scriptures, Niti); a line as a picture stays night, and leaf by leaf lies on the text's own pigment. A page is paper in light mode and dark in dark mode, and the header and footer change with it; night goes a shade darker in dark mode, so it still reads as the binding against the dark page | The page is the product and the header belongs to it; the binding is kept for the places where a text is the image |
| Sanskrit | The verse is the image: set large, as stored, with its dandas in red. On a cover it is orpiment yellow; on paper it is ink | No stock art and no drawn ornament; the material is the text and the real data |
| Buttons | A solid ink pill on paper, a paper pill on a cover. The second action is the quiet pill: the raised fill inside a 3:1 edge. An icon-only button is round, on the raised fill, inside a 3:1 edge. One primary action per page; the home page is the question, so its header drops the Ask button | The primary action must not compete with the red thread |
| Errors | Said in words and marked with a sign, in the text color | Red already has a meaning here |
| Radius | One small scale (Rajesh Namase, 2026-11-20): 12px for a field, a select or a small panel; 16px for a card inside a card; 22px for a card or a dialog; 28px for a large card (a book cover, today's leaf); a full pill for buttons, pills and round icon buttons. Chart marks keep 2px. The focus ring follows each control's own corners | Soft corners say "pick me up"; data stays crisp |

## Surfaces and visitor modes

| Surface | Mode | What it does |
|---|---|---|
| Home hero (question, the dial) | Operate | Rajesh Namase, 2026-11-20, approving the Composer layout: the hero is on paper, no longer a cover. The question is the page's headline, set as real text in the display face; the box under it carries its own label, "Your question". Under the box: the privacy line with a lock, the line that names what the typed words touch, the starting points as pills (each with its area's mark), "All starting points", and the crisis line in a quiet bordered card. The topics wheel stands beside them as the dial, on the right seven columns, its hub on the thread that runs across the hero through the box's label ring (the rules are under "The question box" below); on phones it comes after the starting points and the crisis line, and is a picture there. A faint dot grid sits behind the question (an exception, recorded below). The areas of life have their own band further down. The header keeps the Ask button at every width (the home page and the search page are the two that drop it: each is its own one action) |
| Today's verse, and every verse | Read | The Sanskrit, our meaning, and beside them the apparatus: topic, what the line answers, how it was checked. Today’s verse is one of the best lines of the map (fit for guidance, checked against a second source), a different one for each date on the reader’s own calendar; the page is built with one line under the heading "A verse to begin with", and the heading says "Today’s verse" only once the day’s line has replaced it. On the home page (Rajesh Namase, 2026-11-20) it is the large card of the "Read today" band, on the deep pigment of its own text, with the week's knots beside its heading, the reference as a chip, the meaning as the headline, the Sanskrit in the cover's yellow, then a paper card naming the situation the line is the best answer to ("A line for") with that situation's advice and its one step to take, then the actions. The card keeps that single step where an answer gives a course of three (Rajesh Namase, 2026-11-20): it is a daily line, and three steps would crowd it. The card takes the pigment of whichever line it shows. "Another verse" turns to the next line of the round and moves focus to the heading. Every verse fit for guidance has two actions: Copy as a quote, and Keep |
| Header, menu of life areas, footer | Operate | The same on every page. The menu is one component: a panel under the header on wide screens, a full screen sheet on narrow ones. Rajesh Namase, 2026-11-20, choosing this design: from a 1024 wide window up the header shows the search field itself (below that, its round icon, which opens the search page), with a key hint at its right end, "Ctrl K" or the Mac's sign, shown only where the script runs and a keyboard is likely; the hint gives way when the section names squeeze the field (an inner page at 1280 and up, where Ask stands beside it). The section names are set at 15px with tight padding so the field fits beside them. At the right end a round theme button shows the look the page has now (a sun on a light page, a moon on a dark one) and is named for what a press does ("Switch to the dark theme"); it is hidden without the script, and on a phone narrower than 400px it gives way where Ask is in the header, so the row never breaks in two |
| The answer (home, after a question) | Read | Plain advice first (Rajesh Namase, 2026-11-16: a person who asks wants an answer about their own situation, not a verse to interpret). Since Rajesh Namase, 2026-11-20 (the Composer layout) the answer is written in the hero's left column, under the box, and the wheel keeps its column: the heading, the lede and the starting points step away, the box becomes one line holding the question (it opens again when the cursor is put in it), and the line naming what the words touched stays under it. Then "Ask another question", the question echoed as the answer's heading, "It sounds like" with the situation as a chip, and the advice. The thread is drawn down from the box's lower edge, through the ring of that line, and ties on each part with a knot: the lines quoted as cards (meaning first, the Sanskrit in a quiet box), a further reading as a card, and "What to do next" as a night card at the close. The first part is the answer, in the order "An answer is one piece" gives below: "It sounds like" the situation or topic, what its lines advise (`docs/counsel.tsv`: the situation understood, one way to see it, one thing to do today, 30 to 55 words, said to the reader the way a teacher answers one person; it names no text and no speaker, because the source stands right under it), the first line quoted, the longer answer, the other lines, a saying, the course of three steps, and one quiet line, "More on" the situation or topic, to its own page: by the close, the chip at the head is screens away. A further part ("It may also be") is the advice a size down, its last sentence under "A step to take", with its verses folded under one line, so the page reads as one answer and two alternatives, never three answers. It keeps its one step, so the person is given one course, by the answer they are reading; its chip leads to its page, where its own course is. A situation with no written advice shows its verse as before and never leads when another part has advice. "Ask another question" returns to the empty box. Focus moves to the answer's heading. A crisis phrase gets the helplines and no verse; no match gets one line on asking; a question in Devanagari goes to the guide, which answers Hindi and Marathi; where answers come from this device (set so, or no guide behind the page) it is told the device reads English only and offered the search |
| Section bar and breadcrumbs | Operate | The bar under the header lists a section's own pages; breadcrumbs sit at the top of each opening band |
| A hub's opening band (Life areas, an area, a theme, Lines to live by, Sayings, Topics A to Z, a topic, Niti and its topics, How ideas connect and its pages, Search, the About pages, Saved lines, the missing page) | Scan | On paper, like the home hero (Rajesh Namase, 2026-11-20, choosing the theme; this layout follows from it): the breadcrumbs, the title large in the display sans with the thread's knot at it, one or two lines of what is here in the interface face. An area shows its mark above the title. A topic, Niti and a Niti topic set the everyday word as the title and the Sanskrit term as its second line. Where the band shows a verse (an area, a theme, a topic, the missing page), the verse is a card on the deep pigment of its own text, in the manner of today's card, smaller: the reference as a chip, our meaning as the headline, the Sanskrit in the cover's yellow, on the grid's last five columns beside the opening lines, under them on a narrow screen. Topics, starting points and a theme's "On this page" are pills |
| A text's opening band (a text's home, a chapter) | Scan | The one binding left on an inner page: the band is the text's deep pigment (`.surface-pig`, the same surface as today's card). A text's home sets its drawn figure (`covers.py`) beside the words on the grid's last five columns, above them on a narrow screen, with the pigment's light as a halo behind the drawing only; then the Sanskrit name in the cover's yellow where the text has one, the English name, the blurb and counts. A chapter sets its own Sanskrit name in the cover's yellow as the image, the chapter's English name under it, "Read leaf by leaf" and the sources. No word is set over the drawing or its light, so the yellow keeps 4.5:1 on the deep tone alone. Page to page, the browser waits for this band before the fade, as it did for a cover |
| Bands | Scan, then read | The parts of a page, each tied to the thread by a knot at its heading. A wash band (`.band-raised`) may alternate with paper where a page has three or more bands, never two wash bands in a row. Every page but the home page ends with "Where next", three tiles (name, what it is, an arrow); the home page ends with its texts and the footer |
| Tiles and cards | Scan | The home page's own: a tile (the home page's area tile) is the whole link, with a mark where there is one, the name, what it holds, a strip that repeats a count, and the counts in words. Tiles: the areas of life (home and Life areas), the themes of an area, the traditions of Sayings, the dialogues, the popular topics, the Niti topics (each with its line count per teacher). Cards: the Life hub's starting points, a card per area holding its pills; every leaf (a verse on a guidance surface); a tradition's sayings. A text's chapter list, the A to Z index, search results, the reader and the connection lists stay rows: they are read in order |
| A leaf (a verse on a guidance surface) | Read | A card on the raised tier: reference in red with the text's pigment beside it, the Sanskrit, our meaning, why it is here, the record, and the actions as pills. Leaves stand in a grid of cards (a text's lines people lean on, an area's lines to start with, a topic's lines, Saved lines). The builder refuses to put a line unfit for guidance on a leaf |
| Voice typing (the question box) | Operate | Rajesh Namase, 2026-12-05 ("proceed" on the ranked UX list): many elders find typing Hindi or Marathi hard, so the box takes speech. In the box's bar, beside the send button: a small pill to choose the language (English, हिन्दी, मराठी; from the page or the browser's own list at first, then remembered on the device) and a round microphone button on the raised fill, written by `web/js/voice.js` only where the browser has speech recognition (Chrome, Edge, Safari). Brave and Firefox have none, so there the box is as it was. The first press never listens: a card under the box says in one line where the speech goes ("Voice typing sends what you say to Google's speech service, which turns it into text. This site stores none of it.", naming Apple or Microsoft where that is the browser's maker) with Start listening and Not now; later presses listen at once. While it listens the button shows a filled square inside the text-color edge with a soft ring that breathes slowly (still under reduced motion), never red and never the solid ink of the send button beside it; the words appear in the box as they are heard, and the dial follows them as it follows typed ones. It never asks by itself: the reader checks the words and presses Enter or the arrow. One line under the box says the state in words (listening; check the words; nothing was heard; the microphone is blocked and how to allow it; no microphone; the speech service unreachable; the language not offered), a failure with the ringed "!", each said once through the page's status line. A second press, Escape or typing stops it, and typing keeps what was typed. While dictated words are in the box, the line "Private: your question stays on this device" steps back, since those words did not. Under an answer the microphone stays in the one-line box and the language pill returns when the box opens; the follow-up box takes the same control. "Listening" is said only once the microphone is open (before that, "Opening the microphone…" shows without being read out), and the blocked-microphone line names Safari's own menus on a Mac, iPhone or iPad. Brave and Opera, whose recognition has no service behind it, show no microphone. `Permissions-Policy` allows the microphone to the site's own pages only |
| Listen (a verse read aloud) | Read | Rajesh Namase, 2026-12-05: a small Listen button leads the row of a verse's actions (before Copy as a quote), in the look of the buttons beside it, wherever a verse has its actions: the reader, today's verse, an answer, a theme, a topic, an area, the wall of lines, Saved lines and leaf by leaf. `web/js/listen.js` adds it only when the browser can speak and has a fitting voice (voices arrive late, so it waits for them). The original is read slowly with a Hindi voice (a Marathi voice for Marathi text), then our meaning with an English voice, Indian English first; a voice kept on the device wins over an online one in every case, and novelty voices are never used. While a verse is read the button says Stop with a filled square and the text-color edge, and one line under the row says what is being read with the one choice there is: "Read the meaning only" or "Read the Sanskrit too", remembered on the device. A press, Escape, another verse's Listen or leaving the page stops it; only one verse is read at a time. A device with no Hindi voice reads the meaning and says so; one with no English voice reads the original alone; with neither there is no button. A failure is said in words beside the button. Nothing is announced while it reads: the button's own name changes ("Listen to Bhagavad Gita 2.55", "Stop reading Bhagavad Gita 2.55"), so a screen reader is not talked over. A hard verse and a verse kept only for the record have no actions and so no Listen |
| The reader (a chapter) | Read | Stays a reading page on paper (Rajesh Namase, 2026-11-20, choosing the theme): number, Sanskrit and meaning side by side on wide screens, stacked on phones; only its opening band (above) and its tools changed. The tools sit in a raised bar with the large radius: "Show" and "Text size" are segmented pills (`.seg`, the same control as the footer's theme choice), "Go to verse" a rounded field, "Leaf by leaf" a quiet pill. From tablet width the bar rides at the top of the screen. Each verse is a small knot on the thread and carries its speaker, its ties and its check note; where the check note names a print on the Internet Archive and its leaf, a quiet "See the printed page (Internet Archive)" line under it opens that leaf, naming the site it leaves for (a plain link: nothing is fetched from the archive, no preview, no embed). A hard verse steps back and wears a caution label with its reason; a verse kept only for the record says so. The tools above the text choose what is shown (Sanskrit, English or both) and one of three text sizes for the verse and its meaning; both are remembered on the device. The verse number is a link and the landing place of "Go to verse", but not a tab stop |
| The shelf (texts as covers) | Scan | One cover per text on the pigment's deep tone, with a drawing the builder makes from the text's own numbers (Rajesh Namase, 2026-11-20, choosing this design; `tools/sitegen/covers.py`). Every mark is a count from the library: the Gita, the Uddhava Gita, the Ramayana and the Vedic selection are a ring with one ray for each verse and a gap between chapters, a yellow arc on the rim as long as the share of the chapter's verses the map gives as answers, and a small ring in the middle for the text itself; Chanakya, Vidura and Krishna Niti are one row for each chapter with one tick for each verse on one scale and a yellow line under a row counting its verses the map uses; a short selection is one tick for each verse hanging on the red thread, a gap between passages, a verse the map uses ticked in yellow. The drawing is inline SVG written at build time, the same bytes every build, hidden from a screen reader; it has a band of its own at the top of the cover (beside the words on the large cover when it spans the page) that takes any spare height, so no text is ever set over it and no cover stands tall and empty. The text's mark is no longer on its cover: the drawing is the cover's image. Then the Sanskrit name in the cover's yellow where the text has one, the English name in the display face, the blurb and the count in the soft tone, and Start reading. The first cover of a shelf carries one line, hidden from a screen reader, saying what a mark stands for. On the home page the covers form a bento: the Gita large over two rows with four covers beside it, then two wide covers and the three short selections stacked as slim covers; between 640 and 1152 the Gita spans the page with its ring beside the words, the others two to a row, the selections three across; on a phone one under another. On the Scriptures and Niti pages the shelf is a regular grid of the same covers, on the night band as on the home page |
| Charts | Compare | Each chart is its own table: the numbers are in the cells and color only repeats them |
| A text's home | Scan | Its opening band on its pigment (above); its chapters as rows, each with a strip that shows its length and the verses the map uses; its own graph (below); how its verses are numbered; the lines people lean on as cards; how it was checked |
| A Niti topic | Compare | What Chanakya, Vidura and Krishna each say, in three columns that stack on a phone |
| Topics A to Z | Scan, find | The most-used topics as tiles (the everyday word, the Sanskrit term, what it is, its line count), then every topic, theme and area under its letter, as rows |
| A topic's intro ("What the books say together") | Read | Rajesh Namase, 2026-12-02, approving one page per key idea: every idea of the vocabulary already has its topic page, so its intro goes on that page and no second page is made for the same idea. A band after "In plain words", so the topic's own advice comes first (design review, Rajesh Namase, 2026-12-02): what the topic means across the books, in two to four sentences of our own (`docs/topic-intros.tsv`), then the lines it rests on, linked, in the small muted line the area pages use ("Drawn from"). A draft shows only in a preview build, with a note saying so; the public page gets the band once the wording is approved |
| Lines to live by | Scan, filter | Every line the map uses as an answer, thirty at a time, each a card, three across on a wide screen; the filters for area, topic, text and "Fine to forward" stay real form controls, set as rounded fields on a raised bar with the large radius, and narrow the wall and say how many match. A choice that would leave no line is grayed out; the empty state has "Show all lines". The home page's "Read today" band carries a small turner through the first twelve lines of the wall's own order that are fine to forward, with previous and next, a count, and the link to all of them; without JavaScript it shows the first line and the link |
| Kept lines | Read | The verses a reader pressed Keep on, newest first, read from the browser’s own storage and shown whole. Remove has Undo; Remove all asks once, on the page. The page is the same for everyone, so search engines are asked to leave it out |
| Continue reading | Operate | The reader notes the last chapter and verse on the device; the line above a shelf of texts offers the way back. On the home page it is a card of its own in the "Read today" band (and the shelf there drops its line): the chapter and verse kept, how far into its text that is ("6 of 18 chapters"), and the text's chapters as ticks on a thread with the kept one ringed and the ones before it in red, then Continue; with nothing kept, or storage off, it offers the Gita, its strip ringed at the first chapter. Lines to live by sits under it and sets its line at a reading size in the middle of the card, so the two cards meet today's card at top and bottom |
| Reading plans | Operate | A whole text a day at a time (`tools/sitegen/plans.py`, `web/js/plans.js`). The index is tiles (title, days, verses, the range a day, and "Started: N of M read" once begun); a plan's page opens on paper with its status line and one primary action (Start this plan, then Continue with day N), then the days as rows on the reading measure: the day, the reading as a link to its first verse, its length, and a real checkbox "Read". The next day is the first one not marked, named "Next: day N" in words and set heavier, never in red (plans go at the reader's pace, so no "Today"). A finished plan offers "Choose another plan". Start over asks once, on the page, as Remove all does on Saved lines; a save the browser refuses is said in words, never reported as done. A chapter opened from a day (a plan link or the bar's own Next, or Back, Forward and reload to such a chapter; never search or the text's page) shows a raised bar above the tools, again just before the day's first verse when the day starts mid-chapter (the page scrolls to it on arrival), and after the day's last verse: "Day N of M in the ... plan", a quiet Mark as read button (`aria-pressed` with a tick that is not read out; the label stays the same), once marked the next day as the solid button "Next day (day N)" or, on the last day, "Plan finished", a failed save in words beside the button, and Back to the plan. The tools are written hidden, and every sentence that promises a kept place shows only with the script: without scripts the pages list every day and its link (design review, Rajesh Namase, 2026-12-02: "Fix all") |
| Search | Operate | The box takes the question box's look (a raised card, the largest radius, the 3:1 edge, the float shadow), with no label ring and no thread through it; its label stands above it; the missing page's box is the same. Results stay rows. One box for words, Sanskrit, topics and references; a reference is offered first and the header box goes straight to it. A number may be typed with dots, colons or spaces; Vidura may be cited by its own chapter number; a number no verse has gets a sentence saying so. Nothing typed is sent anywhere |
| Connection map | Explore | Rajesh Namase, 2026-11-20, asking for one point in the middle with its ties around it as cards: the chosen point is a card in the middle columns (a verse shows its reference, its Sanskrit as stored and its meaning on its text's deep pigment; a topic, a situation, a starting point or a theme can stand there too) and its ties stand around it as cards, under headings that read on from its name ("Bhagavad Gita 2.47 / teaches"): on the left what leads to it (its text and chapter, the verse before, the starting points and situations it answers), on the right what follows from it (the topics it teaches, the same line elsewhere, the ladder it is a step of, the verse after). Three spans of four columns; the cards stand at the outer edge of their column and curved wires run through the inner part: solid for a tie from the map, a topic tag or the text's order, dotted for one worked out by a rule (the same line found in the Sanskrit, or a tie that runs through the point's lines), with a one-line key. A card's name puts it in the middle (a real link, the id after `#id=`); its second link opens its page. A line unfit for guidance never stands in the middle and is never styled as an answer: it steps back (no fill, a dashed edge) under its caution label. On a phone it is a reading list under the same headings, center first, with no wires. Another point is picked by typing its name or its reference |
| The whole library | Explore | Rajesh Namase, 2026-11-20, asking for the whole library as one graph to turn and zoom, with a legend and a path between two points told in words (`wisdom-map/library/`). The graph is one large rounded object of night on the paper page, like the dial (on the dark page the raised tone), drawn on a canvas by the site's own renderer from places worked out at build time (`tools/build_layout.py`, below): drag to turn; pinch, the round buttons, or the wheel with Ctrl or Command held to zoom (a plain wheel scrolls the page, so the picture never traps someone reading past it); the page's opening band is short (`cover-tool`), so the picture starts inside the first screen; a slow turn at rest that stops on any input and never runs under reduced motion, with a control to stop and start it. Each kind has its own shape (a text a large ring, a topic a yellow dot, a situation a light dot, a starting point a small ring, a theme a square, a saying a small gray dot, a ladder or a dialogue a diamond, a verse a speck), so color is never the only cue; color by kind, by text (the pigments' light marks, which keep 3:1 on night) or by area of life (named in a list too). Choosing a point centers it and shows at most 40 of its ties, one of each kind in turn, the map's first, with a panel: what it is, its words, its ties under headings as links, "Open its ties as cards". Find a path walks the cheapest route over the tie table's costs and tells it as an ordered list of sentences; the thread red is used in the picture only for a path and for the focus ring. The canvas is hidden from a screen reader: the search box, the legend (real checkboxes), the panel and the path are HTML and carry everything it shows. On a phone the verses start switched off and the cards sit under the picture; with scripts off the page explains and links to the tables. Its data file is fetched (342 KB, 93 KB gzipped); a verse's words come from one file per text, only when it is opened |
| The whole library on the hub | Scan | A band on How ideas connect shows the whole library as a still picture drawn by the builder as inline SVG from the same saved places: each text's verses as one soft field in its pigment, the texts as rings with their names, the topics as yellow dots, and for each topic a line to the two texts whose verses teach it most. No verses are drawn; the picture is a link to the page that turns |
| A text's own graph | Explore | Rajesh Namase, 2026-11-21, asking for each text's page to show its own graph: a band after the chapters, "How this text connects", that is the topics wheel drawn for one text (`tools/sitegen/textgraph.py`, the wheel's script and styles). The text is the hub, ringed in its pigment's light mark; on one ring, clockwise from twelve, its chapters in reading order (a short bar along the ray, as long as its share of the verses), the topics its guidance lines teach most (a yellow dot sized by its lines), the situations its lines answer (a light dot) and the other texts it meets (a ring with a dot in that text's light mark), each group under its name on an arc, as an area is on the wheel. Caps: 10 topics, 8 situations, 6 other texts, every chapter (up to 30), the strongest first, so a five-verse selection and a thousand-verse text read alike. Threads wear the whole library's tie looks (topic tag yellow, map light, a line found in the Sanskrit dotted). Pointing at a point, or moving to it with the arrow keys, lights its threads and names it in the hub with a short fact (a long Sanskrit name is set smaller until it fits); the rest steps back. One tab stop in a layout grid (a row per group); Page Up and Page Down move between groups; the focused point gets a ring in the focus color; without the script every point is a plain link. On a phone it is a picture without names, and on a touch screen a picture with names, because its points sit closer than a finger. Beside it (under it below 1152 wide) every point of the ring as a link, the first five topics and situations open and the rest and the chapters in folds, the key, and "See it in the whole library", which opens the library's graph with the text chosen. A text with fewer than three points besides its chapters, or more than 30 parts, has no band. In forced colors it keeps its own colors on its disc, as the wheel does |
| Shared lines, ladders, dialogues | Read | Record surfaces, like the reader: a hard verse may appear, stepped back and labeled, and is never styled as an answer |

## The graph's ties and places

| Piece | Rule | Reason |
|---|---|---|
| Tie table (`tools/sitegen/ties.py`) | Rajesh Namase, 2026-11-20, for the two graphs: one row per edge type gives the words a tie reads in each way ("opens" and "is opened by"), its group (map: an editorial row of MAP.md; tagged: a reviewed topic tag; derived: found from the Sanskrit by a fixed rule; structure: a verse in its text and the verse after it in its chapter), a cost for routes (map 2 to 3, tagged 4, derived 6 to 7, structure 8 to 10) and the basis its edges carry. The builder stops if an edge's basis differs from its row, so a derived tie is never drawn or told as a curated one. `mixed` (a situation's saying) is an editorial MAP.md row and sits in the map group. The table ships to the pages as data, so the sentences, the legend and the route finder read one list | A tie told in words is a sentence a reader can check; one table keeps the words, the look and the costs from drifting apart |
| Places (`tools/build_layout.py`, `docs/layout.json`) | Rajesh Namase, 2026-11-20: worked out at build time, never in the browser. The ten texts on a ring in the library's order; each text's verses open outward as a petal, a sunflower spiral in reading order with a gap between chapters, the rim dipping a little so the petals have depth; no force acts on a verse. The other points sit in the disc inside the ring by a small simulation of the tool's own (pulled toward the verses they are tied to and along their ties, pushed from neighbors, pulled toward the plane, topics drawn toward an inner circle in the order of the areas of life). Standard library, a fixed seed, whole numbers, about a second to run; `--check` stops CI when the file is stale, and the site builder stops when the digest of what the places depend on no longer matches | A picture that moves on every visit cannot be learned; pure Python cannot afford a simulation over 3,687 verses, and a petal per text reads at a glance |

## Tokens

Three layers in `web/css/tokens.css`: primitives (raw values in OKLCH, a light `--lt-*` and a dark `--dk-*` of
each, all on `:root`), semantic roles (`--color-*`, with a separate `--color-cover-*` set), and surface tokens
(`--s-*`) that components read. A surface class (`.surface-page`, `.surface-cover`) points the surface tokens at
the right roles, and `.surface-pig` points them at the deep pigment of a text (today's card, a line's card in an
opening band, a text's opening band); the wash band (`.band-raised`) and the footer point `--s-bg` at `--s-wash`. Dark mode re-points
the semantic roles at the dark primitives, for pages and covers alike; no primitive is redefined anywhere.

| Group | Rule |
|---|---|
| Palette | From manuscript materials: lampblack ink, paper, vermilion, orpiment yellow (Rajesh Namase, 2026-11-20: the recolored theme). Grounds: paper, raised (cards, fields, pills; lighter than the page in both themes), wash (an alternate band, the footer; in dark mode 4.2 L above the page, so the band shows), night (a cover). Every text pair is 4.5:1 or more and every line that carries meaning (the thread, a chart mark) 3:1 or more, in both themes, checked by script against the final tokens; the weakest are a control edge on the light wash (3.26:1), on the dark raised tier (3.55:1) and the cover's yellow on Vidura's deep tone (4.56:1). A field, an icon-only button and a state marker (the focus ring, a pressed knot, the chosen theme) keep a 3:1 edge; a pill, a tag or a text button is named by its own words, so a hairline is enough (WCAG 1.4.11 asks for 3:1 only where the edge is what identifies the control). Hairline dividers are decoration. Text that steps back uses `--s-faint`, which still passes, never opacity. Selection is an orpiment tint with ink text |
| Red, twice | `--s-thread` is red as text (4.5:1); `--s-thread-line` is red as a line (3:1), so the thread keeps one bright shade across cover and page |
| Type | `--font-read` (Tiro Devanagari Sanskrit: its Devanagari and its own Latin) for everything read (advice, meanings, verses, quotes), and `--font-read-mr` (the same family's Marathi cut, Tiro Devanagari Marathi, then `--font-read`) for text marked `lang="mr"`; `--font-ui` (Anek Latin) for controls and, since Rajesh Namase, 2026-11-20, for display headings: a page's title and a band's heading, at `--weight-display` (700) with tight tracking. A text's or a chapter's own Sanskrit name stays in the reading face. Sizes are a fixed scale in rem |
| Thread geometry | `--thread-pad` is the room content gives up for the thread, `--thread-off` how far left of the content it runs. On phones the thread runs inside the page's own side gutter, so content keeps its width. On the home page `--thread-ring-y` is the height, from the question box's top edge, of the middle of its label ring: the thread across the hero runs at that height and the dial's hub is pulled up to it. The dial's size (`--dial-d`, in `home.css`) is seven of the hero's columns, measured from the hero's own width in container units, or less on a short window so the whole dial is in view |
| Targets | 44px on touch screens; pointer-only rows may be 36px |
| Install as an app | Rajesh Namase, 2026-12-05 ("Add this"): a quiet text button, "Install as an app", at the foot of every page beside the theme, shown only where the browser can install (navigator.install(), else beforeinstallprompt, whose own banner is held back so the reader asks when they want to). One line beside it says how it went. Never shown inside the installed app. No step-by-step text for browsers that cannot do it: their own menus stay the way | Installing is the reader's choice, offered where it works and nowhere else |
| Motion | 150ms state changes, and one drawn moment: the thread coming down to an answer (700ms), which says "this came from your question"; the parts tie on inside that moment (220ms each, the last settling at 500ms). A page eases in once it loads (300ms, skipped when it arrives through the fade between pages) and in-page links scroll smoothly; position corrections in code jump at once. The microphone's ring breathes while it listens (1.8s each way), the one looping motion, because "still listening" is a state that lasts. None under reduced motion |
| Pigments | One per text, in the library's fixed order: a mark for each theme (`--pig-*`: charts, tags, a cover's top edge), a deep tone for a book cover and today's leaf (`--pig-*-deep`) and a soft tone for secondary text on it (`--pig-*-soft`). The marks were retuned within the theme's hues (2026-11-20) and pass the dataviz palette validator as a set on paper, raised and wash in both themes: neighbors' color-blind separation 12.4 (light) and 8.0 (dark), normal-vision separation 17.9 and 19.3, every mark 3:1 or more. Every series is also named in words. On a deep tone the cover's text is 4.5:1 or more, its soft tone 4.81:1 or more, its yellow Sanskrit 4.56:1 or more; the deep tones of shelf neighbors stay apart under the three color-blind simulations (0.058 OKLab or more). The red family is left out, since red is the thread. A short selection (a few passages, `texts.SHORT`) does not get a hue of its own: all of them share one slate (`--pig-slate`, 3.98:1 or more on the page surfaces), so the set stays at seven hues and a new hue is earned by a text that has grown |
| Magnitude | `--seq-1` to `--seq-5`: the orpiment hue, pale to deep, with its own steps in dark mode. Cell text stays in the text color and passes 4.5:1 on every step (6.61:1 at the weakest) |
| Order | `--ord-1` to `--ord-3`: one ink in three steps (text, faint text, control edge), for how a line was checked; each 3:1 or more on every page ground |
| Depth | No resting shadow on a page. A small lift (`--shadow-lift`) answers the pointer on a pill or a tile; the large one (`--shadow-float`) is for what floats over the page: the menu panel, a dialog, the notice, the question box, the search box, today's card, a line's card in an opening band, the night card that closes an answer, and the dial |

## Rules

**The built site names no one.** A comment in `web/css/` may say who decided a rule and when; the builder
ships every stylesheet without its comments, and the site check fails on the owner's name in any file a
browser can fetch. A script's comments do ship, so they give the reason and never a name.

**One grid.** Content sits on twelve columns with one gutter, `--grid-gap` (2rem), measured from the text's left
edge (after the room the thread takes) to the page's right edge. Every row of columns starts on those lines:
two columns are six and six, three are four each, four are three each; the reader is one, five and six;
on the home page (Rajesh Namase, 2026-11-20) the hero is five and seven (the question, then the dial: seven columns let the dial show every topic name at 12px or more from a 1024 wide window up), "Read today"
is seven and five (today's card, then Continue reading over Lines to live by), and the areas of life are four tiles
of three. No thread runs down the left of the home page at rest, so its twelve columns start at the page's gutter. A new layout takes its column gap
from `--grid-gap` and its widths from spans of the twelve, never from a width of its own. The header and the
footer sit on the page's outer edge.

**An answer is one piece** (Rajesh Namase, 2026-11-17), and it runs longer and closes on a course of action
(Rajesh Namase, 2026-11-20: "Answer should be bit long and should tell the person next course of action"). In
order: the advice; the first line quoted by name; the longer answer under the plain heading "The longer answer"
(`docs/explain.tsv`, one to three paragraphs); the other lines; one saying from another tradition; then "What to do
next", three steps in order, each under its label: Today (the advice's own last sentence), This week, and If it keeps
coming back (the two from `docs/next.tsv`, one sentence each, checked by the builder like the advice). The three are
an ordered list on the night card, each label in the cover's yellow on a ring, the rings tied down the card by a red
thread, so they read as one course; in a high-contrast mode the thread is a border and stays drawn. An item without
next steps keeps its one step under "A step to take", exactly as before.

- **How much shows.** On the home answer the longer answer shows whole at every width. Read at 375 on three real
  answers (fear of failing, grief, a fight with a neighbor), the course starts about three screens below the
  question with it shown, and the longer answer is the length the person asked for; a disclosure would hide that
  very part. A theme page holds 5 to 20 answers, so there each longer answer is a disclosure, "Read the longer
  answer", closed by default: a real `details`, which opens without script and announces its state. A topic page
  holds one answer and shows it whole. Today's card keeps its single step (above).
- **Where the words travel.** The longer answers and the steps are in `assets/data/answer-text.json`, fetched beside
  `ask.json` on the first question and added to their items. `ask.json`'s guidance content names the build the
  answer service's pack carries on its first line, and text the engine and the model never read must not change
  the pack. If that file fails to load, the answer still comes, closing on its one step.
- **One look.** The answer has one look wherever it appears (Rajesh Namase, 2026-11-20, choosing the home page's
  design as the theme): the Ask answer, a situation on a theme page and a topic's advice share the styles in
  `web/css/verse.css`. A quote is a card, our meaning first and the Sanskrit in a quiet wash box under it, the
  actions as pills; a saying is a card on the wash; the close is a night card, its labels in the cover's yellow;
  "It sounds like" is a chip. The home page's column adds only its knots, sizes, motion and the "More on" line
  (`answer.css`). Running text keeps a reading measure.

**The everyday word leads.** A topic is titled in English with its Sanskrit term as the second line. Only a text
or a chapter, whose own name is Sanskrit, opens on Sanskrit set large.

**A shelf fills its rows.** Short selections (a few verses each) stand together as slim covers in one place. A cover's drawing takes the height a row gives it beyond its words, so a row of covers never leaves one of them tall and empty.

**The question box** is a raised card with a 3:1 edge on all four sides, the largest radius and the float shadow
(Rajesh Namase, 2026-11-20). Its label, "Your question", opens with a small open ring in the thread's red: the
knot at which the thread ties the box to the dial. The thread never runs over the box or its words (Rajesh Namase,
2026-11-17: the line was mixing with the box). Under an answer the thread leaves the box at its lower edge, and the
box shows up to two lines of the question. The send button is round, the solid ink of the
primary action, with an arrow and the name "Ask"; while the first question waits for the library its name says
"Asking…" and the arrow stays. A row of keys says how to send (Enter; Shift and Enter for a new line; "/" to come
back), hidden from a screen reader; a phone shows only Enter.

- **The dial and the thread** (Rajesh Namase, 2026-11-20, choosing this design). On wide screens one red line runs
  across the whole hero at the height of the box's label ring, behind the box and behind the dial, and meets the
  dial's rim in a knot on its left and on its right; the ring in the label is the knot at the box. The dial's hub
  sits on that line. All of it is CSS sized from the hero's width, so it holds with scripts off and does not move
  when the fonts arrive. While a question is typed, the thread runs on from the left knot to the hub and the topics
  the words touch are tied to the hub by short dashed ties; under an answer the thread turns down along the answer,
  nothing runs across the hero, and the ties stay. In a crisis nothing is lit or tied and the dial steps back.
- The wheel is drawn at build time (`tools/sitegen/wheel.py`) from the same data as the topic pages, so it never
  moves in the browser. Its areas are laid out in two halves, one over the top and one under the bottom, so a gap
  between two areas always sits at nine and at three o'clock: the thread enters through the gap at nine and the
  ties run from the hub inside the ring of dots, where no name is set, so neither can cross a name. The builder
  stops if a name or a dot ever reaches into a gap, or if the ring would crowd the names. A name may use its
  neighbor's spare arc as long as two area names keep their distance. Every topic name is set 12 units high and
  every area name 15; at a 1024 to 1440 wide window the dial is drawn at a scale of 1 or more (12.4px names at
  1024, 15px at 1280 and 1440, measured in Chrome on 2026-11-20). A topic's name on the ring may be a short form
  (`wheel.SHORT`, 15 letters at most); the link's label, the hub and the topic page keep the full name.
- The dial is an object: a disc of night with a rim line and the float shadow, the area names inside the rim, the
  dots in the cover's yellow, the threads in the thread's red, the hub with its counts ("N topics touch your
  question" when lit). On the dark page it takes the raised tone that cards have (7.3 L above the page), so it
  reads as an object and is never darker than the page. It is one stop in the tab order, a layout grid to a screen reader (a row per area, a cell per topic, added by the script); arrow keys move around the ring and the focused topic
  takes the cover's yellow. Beside an answer on a wide screen it stays in view (sticky), sized to the window, while
  the cards scroll, and stops at the end of the hero; on phones nothing is sticky. On phones it is a picture without
  names (56 dots are too small to tap). Under it: one note on how to read it (the arrow keys are named only where a
  fine pointer can hover, so a keyboard is likely) and "List the 56 topics", a disclosure with every topic as a link
  grouped by area, built by the builder: the way to the topics on a phone. At rest the wheel's threads are
  decoration (they show that topics share lines, and nothing is read from one thread); the table under the Wisdom
  Map's wheel carries the same facts in words. Under the question there is one quiet line: at rest it is empty;
  while a question is typed it names the three topics the words point at most, as links, at every width.
- Advice has one shape wherever it appears (an answer, a situation on a theme page, a topic page, today's
  verse): the reading of the situation, the verse as the source with our meaning ahead of a quieter Sanskrit,
  and the step. On an answer, a theme page and a topic page the close is "What to do next", the course of three,
  for an item that has next steps, and "A step to take" marked with the thread's ring for one that has a single
  step; today's card always keeps the single step under its advice. The verse is the image on covers, in the
  reader and as today's verse; where a person came for guidance, the guidance is.
- The web fonts come from the site itself (`web/fonts/`, cut by script so a page fetches only what its text
  needs; the header's face is preloaded). No page loads a file from another host, and the site check holds
  that line.
- The page does not move when the web fonts arrive. Until they do, text is set in a font on the device,
  given the web font's own measure by a stand-in face in `web/css/tokens.css` (width, rise and fall,
  measured in Chrome on 2026-11-16 for Iowan Old Style, Georgia, Noto Serif, Kohinoor Devanagari, Noto Sans
  Devanagari and Roboto). With the font files held back 1.2 seconds, the shift on a topic page fell from
  0.36 to under 0.001. Windows fonts (Segoe UI, Nirmala UI) are not measured yet.
- In forced colors (a high-contrast mode chosen on the device) chart marks and pigment squares keep their
  fill, and the numbers beside them carry the same facts. A pigment band and a line's card take the system's
  colors with a drawn edge; every tile, card, bar and wash band keeps a drawn edge. The topics wheel keeps its own colors on its own disc,
  inside an edge in the text color (its colors carry the lit and tied states, and every pair in it is checked);
  the thread across the hero is drawn in the text color.
- Selected text is never the thread's red: it takes an orpiment tint with ink text on a page, and a dark yellow ground on a cover and on a book.
- A wide table scrolls inside its own box. Its caption stands above the box and wraps; the box fades at
  the edge it runs past and a line under it says to slide it.
- An error is said in words and marked with a ringed "!", on the question box, the search page and the
  connection map alike.
- One status region per page announces a copy or a keep; the words also show beside the button pressed,
  and an earlier one is cleared.
- A page title is 60 characters or fewer and a description 158 or fewer; a page gives several wordings,
  fullest first, and the shell takes the first that fits.
- Nothing typed is sent anywhere: inputs carry no `name` and forms no `action`.
- Hover looks sit inside `@media (hover: hover)`, so a tap never leaves a control looking hovered.
- Nothing disappears on a timer; a notice stays until it is dismissed.
- A link to a page a partial build has not written carries `data-soon` and says so instead of opening a
  missing page.
- Going from page to page is a short fade where the browser supports it, and only when the reader has not
  asked for less motion. Firefox has no page-to-page fade yet and changes pages as it always has. Pages
  that open on a cover wait for the cover before the fade, so it never lands on a half-drawn page.
- The question box asks writing-helper extensions to stay out (they would send the words to their own
  servers); the question itself never leaves the browser.
- Situations whose map label carries group wording or a posting note in brackets get a plain name on the
  site, from `docs/situation-names.tsv`; the note is shown under the heading as a note on quoting the line.
  The Ask engine still matches on the map's own label.
- The not-found page names every address from the top of the site, because a miss can be at any depth.
- The chapter thread at the side ends with the chapter: the reader clips it, so it never rides on over the
  next band or the footer.
- On paper a page is a leaf: the header, the menus, the footer and every control stay behind, covers print
  as ink on white, and the thread and the rubrics keep their red.
- The crisis line puts India first (Tele-MANAS 14416, toll-free and open 24x7 in 20 languages as opted by States, per
  PIB releases of 4 Apr 2025 and 6 Feb 2026; 112 for an emergency, per the MHA ERSS page), then findahelpline.com
  for everyone else, and names abuse at home beside self-harm (wording of 2026-11-21). It sits under the
  question box and its starting points, because the page invites questions about grief, fear and death; under an
  answer it follows the answer. A crisis phrase is found on the device before anything is fetched: the page
  carries the lexicon's cues and the situations' names, reads the question as the Ask engine does
  (`tools/check_ask.mjs` holds the two to the same verdict), shows the help lines and no verse, makes no request,
  leaves the question out of the address, and steps back the wheel, its lit topics and the "Read today" band.
- On the home page "/" puts the cursor in the question box; on every other page it goes to the search box. It
  works only outside a text field and with no modifier key held (WCAG 2.1.4: a key typed into a field is text).
  Ctrl K (Command and K on a Mac) puts the cursor in the header's search field on every page, from a text field
  too, since a combination is never typed text; where the field is not shown it goes to the page's own search box,
  or opens the search page (Rajesh Namase, 2026-11-20).

## The design pass of 2026-11-20

Rajesh Namase, 2026-11-20: a design people bookmark, remember and talk about. The site was graded first: a
designed screen with almost none of the generated-design tells, so nothing is redesigned. What it lacked was
memory at the edges: covers that differ only by their title, with two fifths of their width empty; a missing
page, empty states and a chapter's end in one gray sentence each; a line that could be shared only as text.
Six pieces answer that. Each was judged on the real pages beside the version the site had before, through a
panel that switched every piece between the two. He kept all six (Rajesh Namase, 2026-11-20: "All upgraded");
the earlier versions left the code. A later open choice is shown the same way, in a build made with
`--design` (`tools/sitegen/design.py`): both versions on the real pages, switchable, and nothing settled until
he picks.

| Piece | Rule | Reason |
|---|---|---|
| Cover verse | A theme, a topic and an area of life carry one of their own lines in their opening band, beside the opening lines on the grid's last five columns, under them on a narrow screen; since the theme of 2026-11-20 it is a card on the deep pigment of its own text (above). The line is the page's first best line that is fit for guidance and sets in a few short lines. The title stays English and stays the largest thing | "The verse is the image" held for texts and chapters only; the other covers were a title on empty ink |
| Missing page | Says it in the library's terms (leaves, the thread), carries Gita 2.16, shows an open ring for its knot, and holds a search box. The line is named in the builder, which stops if it is ever unfit for guidance | A missing page is read by people who followed an old link: it should be the site, and useful |
| Chapter close | *iti* in the Sanskrit color, "Here ends" the chapter, on a filled knot. The last chapter closes the text with its count of verses | Manuscripts close this way; the footer already explains the word, and here it does its real work |
| A line as a picture | A 1080 square on the cover's night (a shade darker when the page is dark): the text's pigment along the top edge, the thread with a knot at the reference, the Sanskrit as stored with its dandas in red, our meaning, the mark and the name. Drawn in the browser from the tokens; one main action in its dialog (share where the device can, save where it cannot) | A line passed on carries the site's look with it. A cover does not change with the reading light, and the picture is a cover |
| Send on WhatsApp | Rajesh Namase, 2026-12-05 ("Send this to someone who needs it": "Add this"): beside "Share as a picture" on every line that can be pictured, a link dressed as the buttons beside it, "Send on WhatsApp", opening WhatsApp's message address with the reference in bold, the original, our meaning and the verse's own address. The label says the app by name because that is how readers here forward a line; a link, not a button, since it leaves the site; its accessible name carries the reference and "(opens WhatsApp)". Lines carrying an editor's note are left out, as they are for the picture. Only lines marked "Fine to forward" get it (Rajesh Namase, 2026-12-06: "Yes show only on Fine to forward lines"), since one tap puts the line in a group chat | A line forwarded as text can be read, copied and searched, and its link brings the next reader back to the line in its place |
| Empty states | Saved lines with nothing saved offers one line to keep first; a search that finds nothing lists the topics with the most lines (a count, never a claim about what people open) and the way to the question box | An empty state is a place to start from |
| Back to the top | The mark turned upright: the ring, a red thread for the shaft, the way up. It appears a screen and a half down, a round button in the cover's night on every page, and stands above the reader's own corner link on a phone | Chapters run to twenty screens |

### Round two: the core screens

Rajesh Namase, 2026-11-20, after the six pieces: "still it's not at the level where people will bookmark it or
will discuss its design. So let's try harder." The first pass worked at the edges; the pages a reader spends
time on were still well-set documents. This round gives the core its own moments. He kept both ("Upgraded").
Two small points of the first pass were settled the same day on his "do the needful": a theme cover takes its
line from a later situation, so it is not the line the page opens with one screen lower; and a chapter page's
footer drops its own closing word, which the chapter's close has just said.

| Piece | Rule | Reason |
|---|---|---|
| Leaf by leaf | A chapter can be read one verse at a time as a pothi (Rajesh Namase, 2026-11-20 and 2026-11-21). The screen is the text's deep pigment as a woven cloth in both themes; on it lies one leaf of paper (dimmed in dark mode, never inverted) with red double ruled margins, the string hole on the red thread in the left margin, the book's short name set vertically and the leaf's number in red in the right margin, and under it the edges of the leaves still to read, fewer as the reader goes. The leaf carries only its words: copy, save and share sit on the cloth under the book. Type never drops below 16px English and 20px Sanskrit; a longer leaf scrolls. A turn lifts the leaf over its top edge and lays it out of sight (back: the earlier leaf comes down over the one it covers), with the lifted leaf's shadow; only transform and opacity move, and reduced motion or a jump along the thread gets a short fade. The thread along the foot is a slider: where this leaf is, and a way through the chapter. Arrow keys, a swipe (touch only) or the two round buttons turn the leaf; the place is noted as on the chapter page; closing lands on the verse that was being read. The last leaf is the chapter's own close and the way to the next | A manuscript is read leaf by leaf. A chapter page is a reference; this is reading, and the object should feel like the one it stands for |
| Today's leaf | Today's verse stands on the deep pigment of its own text: meaning as the headline, Sanskrit in the cover's yellow, dandas in the paper color (red does not carry on every pigment), the advice on a paper card. Beside the heading, the past week on a thread of seven knots; a knot shows that day's line | The home page should be different tomorrow, and say so in color. A week to step back through is a reason to return |
| Theme choice (decided) | Three options side by side, the chosen one filled: radio buttons in one frame. They hold the choice. The header's round button (Rajesh Namase, 2026-11-20) sets Light or Dark there, through the same code and the same stored key, and its name follows the look the page has, also when the device changes its own setting while System is chosen | A list that must be opened hides two of three options; one press in the header is the quick way, and one place holds the state, so the two never disagree |

## The review of 2026-11-20 and what it settled

The theme was reviewed against our 20 checks by five read-only readers; the list (1 Blocker, 5 High, 26
Medium, 7 Low, 11 Nit) went to Rajesh, who answered "Fix all" (Rajesh Namase, 2026-11-20) and settled the
open choices the same day. These are the rules that came out of it.

| Rule | Reason |
|---|---|
| An answer takes the full width of the page, with the question in its box above it; the dial steps away while an answer shows (Rajesh Namase, 2026-11-20: "answer should be full width. Show the question at top"). Prose keeps a reading measure of 46rem; a quoted line is a card across the full width, its meaning at the left and its Sanskrit at the right | The answer is what the reader came for; beside the dial it was a narrow column. Hiding the dial is our reading of the ask (inferred) |
| In a crisis the question and the help lines stand alone in the middle of the page (Rajesh Namase, 2026-11-20, choice 2B) | Nothing competes with the help lines, and the page looks finished |
| Six starting points on a wide screen, four on a phone, each followed by the way to all of them (Rajesh Namase, 2026-11-20, choice 1C) | The desktop has the room; the phone reaches the dial one row sooner |
| The same-hue corner glow on a pigment card stays (Rajesh Namase, 2026-11-20: "keep") | It is the light of the text's own pigment, on today's card, a line's card, the books and a text's opening band |
| No element wears the browser's own look (Rajesh Namase, 2026-11-20: "don't use browser CSS"). Fields, lists to choose from, tick boxes, the search clear mark, folds, `kbd`, `mark`, `hr`, `dialog` and the scroll bar are drawn from the surface tokens in `base.css`; a page adds only sizes. Where the browser allows it and the pointer is a mouse, the open list of a `select` is ours too (`appearance: base-select`); a phone keeps its own picker, and a browser without the feature keeps its own list | One look across the site; the phone's picker is the better control on a touch screen (ours, inferred) |
| One focus ring (Rajesh Namase, 2026-11-20: "Fix double border issue across the site"): a control with an edge of its own shows focus on that edge (`outline-offset: -1px`); only a solid button, which has no edge, carries a ring standing off it | An edge with a second ring around it read as a double border |
| Each question is one step in the browser's history; "Ask another question" is one more; a crisis question keeps nothing in the address and still takes a step, so Back returns to the empty box. Leaf by leaf takes a step when it opens, and Back closes it | Back after an answer used to leave the site |
| An answer that found nothing carries four starting points of its own | Its words pointed at starting points the answered page had hidden |
| The wall of lines keeps its choices in the `#` part of the address, never offers a choice that leaves nothing (the tick box included, with a line saying why), and is drawn again from its controls when the page is shown | Reload and a shared link kept nothing; the tick box could empty the wall |
| One control for what can be done with a line (copy, save, share): 40px, the control edge, 44px on a touch screen. A starting point has the control edge on every page | Three looks for the same three actions |
| Four weights in the interface face: 400, 500, 600, 700. Display sizes have role tokens (`--text-title-home`, `-hub`, `-band`, `-answer`, `--text-lede`) and the smallest label is `--text-2xs` | 600 and 650 were not a visible step; sizes were set privately page by page |
| A night band on a dark page has a hairline rule above and below (`--color-cover-edge`) | The two grounds are 1.05:1 apart |
| At any text size nothing runs off the screen: a box inside a grid or a row may shrink to its track, long words break, a button may take two lines on a narrow screen, and the week's row and the theme switch wrap | WCAG 1.4.10 failed at 320px on today's card; 200% text overflowed on a phone |
| The label is "Saved lines" and "Save"; the address stays `life/kept/` | Addresses do not change once made; only the words did |

Not changed, with the reason: the wall of lines still ships all 290 cards (76 KB compressed; cards past the
first 30 are not laid out, and holding them back would take them from a reader without JavaScript and from a
search engine); the Enter hint in the question box stays on a phone (Enter asks there too); four status lines
on the home page stay separate (each belongs to a different card); components that build a surface of their
own (a card on a pigment, the notice, a book) read the `--color-*` roles directly, since `--s-*` is what they
set; the drawn marks for each text in `icons.py` are kept though no page uses them now; the About link stays
in the menu and the footer.

## The whole library, full screen

Rajesh Namase, 2026-11-20: "Show it full screen and show filters etc at the top". On a wide screen the
picture of the whole library runs the full width of the window and a screen's height. Above it is one bar:
the search for a point, then "What is drawn" (the filters for points and ties, and the color choice) and
"Find a path", each a menu that opens as a card under its button, one at a time, closed by Escape or a press
outside. The chosen point's card stands over the picture's right side and scrolls inside itself. A round
button fills the screen through the browser's own full-screen mode where it has one. On a narrow screen the
same parts stack: the search and the two folds, the picture, then the chosen point's card.
## Guides

Plan v2 section 7.2, the editorial knowledge layer (Rajesh Namase, 2026-11-16: "One issue = one blog post with
detailed explanation"). A guide is one common trouble, written by hand in `docs/guides/<slug>.md` and built by
`tools/sitegen/guides.py`; the file's header and body rules are in that module's docstring.

| Rule | Why |
|---|---|
| Address `guides/<slug>/`, the slug being the file's name; the index is `guides/` | One folder per kind of page, as the other sections; the slug is chosen once and never changes |
| A guide reads like a hub: the opening band on paper with the title and the description as its lede, then one band per heading with its knot, then "In the library" (its situations, topics and chapters) on the wash, then "Where next" | The parts of a page are bands tied to the thread; the closing lists make every guide a door back into the library |
| Prose keeps the About pages' reading measure (`.prose`); a cited verse is the card an answer quotes a line in, our meaning first, the original in its quiet box, the check record and the actions | One look for a quoted line wherever it appears |
| A verse is set by reference (`[[Gita 2.47]]`) from the library's data, and only a line fit for guidance, under no caution label, checked against a second source or a print | The article never carries its own copy of a verse, so a correction to the line reaches the guide at the next build |
| Unreleased guides are built only in a preview build; the index, the footer's "Guides" and the "A longer read" line under a situation or a topic's advice exist only while a guide is shown | The release flag of section 4.5, mirrored: production never links to an unreleased page |
| No byline and no person named; no medical, legal or financial advice beyond pointing to a counselor or a doctor when a weight lasts | The site names no author, and a guide is reading, not a consultation |

## Painted covers

Rajesh Namase, 2026-11-20, after seeing a painted and a drawn shelf side by side on the real page: painted.
Each text has one painted scene in a single style of our own (a small scene in a wide quiet space, lit by one
low light, in the text's own color, its lower third left dark), made as an image and kept as a master outside
the repository; `tools/make_covers.py` turns the masters into the WebP files in `web/img/covers/` and writes
`docs/covers.json`. The site build needs neither the masters nor an image library.

| Rule | Reason |
|---|---|
| On a cover the scene's ground line sits at the foot of the picture band and the picture goes on under the words, fading at both ends into the cover's ground, which continues the picture's own edge colors | One picture from the top of the cover to its foot; no box inside the box |
| The words stand on the painting's dark lower part. `tools/check_site.py` holds the cover's two text colors against the brightest ground a word can meet on each painting (measured by the tool): 4.5:1 at the least; the covers shown today keep 7.9:1 or more | The rule "no text over a picture" gives way here, and the check is what makes that safe |
| A short selection's slim cover carries a square close-up at its left, fading into the cover | A tall scene cropped to a strip showed nothing |
| A text's own opening band shows its painting as a plate beside the title, cropped around the scene | The shelf and the text's page show the same picture |
| A text without a painting keeps the drawing made from its own counts (`covers.py`), and the line that explains the drawing's marks is shown only then | New texts arrive before their paintings |
| Every painting has words of its own (alt). In forced colors the picture keeps to its band; in print it is left out | A picture is content here, not ornament |
| The share card (1200 x 630) and the icons (32, 180, 192, 512) are drawn by `tools/make_share.py` from the Gita's painting, the mark and the home page's question. The card is named in a page only once the site has a public address | A shared link had no picture; an address is needed for one |

**A plate crops past the painting's shaded sides (Rajesh Namase, 2026-11-20: "Why edges are not straight").** Each
painting darkens softly toward its left and right sides; inside a plate that shading made the plate's sides look
bowed. The plate shows the picture at 1.2 times, about its subject's height, so the shaded strips fall outside it,
and a one-pixel light line draws the plate's edge. A shelf cover keeps the whole width: there the shading runs
into the cover's own ground.

## The Mind page review of 2026-11-21

Rajesh Namase, 2026-11-21, asking how the Mind page could be more useful to someone new to the site and its ideas, then
"fix all" on the issue list. Five read-only auditors found that a newcomer met twelve Sanskrit topic pills before
anything they could use, that the page never said what the books were, and that it ran to 29 phone screens with the
newcomer's parts deepest. What it settled for every area page:

| Decision | Why |
|---|---|
| The opening band leads with starting points in the reader's words, four shown, then "Or say it in your own words" | A choice of more than four slows a newcomer; the question box stays one step away |
| Bands in the order a newcomer needs them: questions, themes, key ideas, the books, the ladders, lines, where to read | The plain parts first, the reading last |
| "On this page" links under the opening band | A long page needs a contents |
| Each book of the opening folds, with the registry's line on what the book is under its name | A reader who has never heard of Vidura Niti learns what it is before reading it, and the long essays stay out of the way until opened |
| Where to read is a ranked list with a bar per text and one sentence on where to start | The table asked the reader to compare numbers; the list answers "where do I start" |
| Mind and Life and death carry the quiet help line | Fear, a mind that will not settle, grief and illness are where a crisis can hide |
| Q1: the cover verse stays on its text's deep pigment, as on every hub | Rajesh Namase, 2026-11-21, on the navy card: "This color is good" (a paper card was tried under "fix all" and dropped) |
| Q2: on a guidance surface our meaning comes first and the Sanskrit after it, smaller | Inferred from "fix all": a newcomer reads the meaning; the reader keeps the Sanskrit first |
| Q3: a quote inside the opening folds its actions under "Copy, save or share" | Inferred from "fix all": a row of pills under every paragraph read as noise |
| Q4: the topic pills leave the cover for Key ideas | Inferred from "fix all": the Sanskrit terms were the first thing a newcomer met |

## AI answers on the home page

Plan v2 Phase C, slice 1 (Rajesh Namase, 2026-11-16 and 2026-11-21: AI answers on by default, an on-device
setting, the guide disclosed as an AI; Rajesh Namase, 2026-11-22: no choice card, "similar to Joost Ask, user will
hit enter", details on a Disclaimer page rather than at the answer). The order is in `web/js/ask-service.js`;
`home.js` draws.

| Rule | Why |
|---|---|
| No choice card: the reader types and presses Enter, and the question goes to the AI guide wherever the service answers behind the page (a bodiless probe; only the service's own 405 counts). Where none answers, the device answers | A person who came to ask wants the answer, not a question about how it will be written; a choice before the first answer was one more step between them and it |
| Nothing beside the question box but the "Private" line, and that only where answers stay on this device (the Disclaimer page setting, or no service behind the page) (Rajesh Namase, 2026-11-22: "We have disclaimer in footer so is this needed? I wish to not have it") | The box is a place to ask; the setting lives on the Disclaimer page, which the footer line links to |
| The disclosure that answers come from an AI is the last line of every page, in the footer: "Answers draw on the Gita, Vidura, Chanakya and other old Indian wisdom: an AI guide finds the lines that fit your question and writes the answer around them", linking to the Disclaimer page (Rajesh Namase, 2026-11-22: "one line at the very bottom"; wording changed the same day, "Perfect all 3 points": name familiar books, no "scriptures" or "texts" as a block) | Anthropic's Usage Policy asks a consumer chat to say it is AI in the product interface (read 2026-11-22); the footer line does that without a mark on the box or on an answer. It is less prominent than a line by the box, a weaker reading of the policy, chosen knowingly |
| The setting "Answer every question on this device" lives on the Disclaimer page only, hidden where the browser keeps no site data; the home page follows it at once, across tabs and on Back | One place for the few who want it, reached from the footer line |
| While an answer is prepared, the line under the box names the stage ("Reading your question.", "Finding verses for you.", "Writing your answer.") and one thin bar moves on as the reply comes in, creeping within each stage so it never looks stuck; the answer is drawn once, when it is whole, its follow-ups with it, and a status line says it is complete. A device answer comes at once, so the stage and bar show only after 300 ms (Rajesh Namase, 2026-11-22: "page blinks 4-6 times… show the progress bar") | Drawing the reply at every line redrew the page several times and read as blinking; one draw keeps the page still, and the bar says the guide is working |
| No line above or under an answer says what wrote it | The footer line already says so; a mark on every answer reads as a disclaimer and pulls the eye from the counsel |
| When the AI guide cannot answer, the device answer stands in under one quiet line that says so | The reader always gets an answer, and is told which kind |
| A question from the address (Back, Forward, a reload, a saved link) is never sent on its own: a kept answer from this visit, else the device answer under a quiet line with a "Get the full answer" button | Moving through history must not spend money or send words again without a press |
| A starting point followed from another page asks the AI guide at once: following the link leaves a one-shot marker with its question in sessionStorage, and the home page counts the address question as an ask only when it matches, then removes the marker | A press on a starting point is an ask; a marker in the address would travel with a shared link and send again |
| The answer is a conversation (task #213, PR B of the follow-up plan, Rajesh Namase, 2026-12-05): a list of exchanges, each an article headed by its question ("For “…”"; a follow-up whose answer has another title keeps it as the first line of its body; a crisis answer keeps "Please talk to someone now"). Under the latest answer, a labeled "Ask a follow-up" box and the guide's NEXT chips; earlier exchanges lose their chips. "Start a new conversation" (above and under the thread) replaces "Ask another question" | A reader keeps asking where the answer left off, and can always see which question each answer is for |
| A follow-up appends its exchange, focus moves to its heading and it fades in (tie-on, 220 ms; none under reduced motion); its stage shows in a quiet line under the follow-up box, not a live region | The new answer is read out first; the stages are not announced one by one |
| Each answer is one history step, `{ conv, step }`: Back and Forward show exactly that many exchanges from the tab's copy and send nothing; a new question after Back starts a branch, and only the branch on screen is sent (Rajesh Namase, 2026-12-05) | Moving through history must not spend money, and steps from two branches must never be mixed |
| The conversation is kept in this tab only (sessionStorage, `web/js/thread.js`), with a format number and the library build, each exchange as it was drawn (every quote written out), never as line numbers. A thread from another build still shows, but the box under it says "The library was updated." with "Start a new conversation". A crisis or abuse answer is never kept and ends the thread: no follow-up box under it | An old thread must show the verses it showed; a follow-up the service cannot verify would get an answer with no context |
| A follow-up answered on the device says so and that the guide will not remember it; the next follow-up carries the guide's last answers | The reader knows which answers are part of the conversation |
| The page uses the conversation body only when the service's probe answer carries `v: 2`; any other service gets the old body, two turns, as before | Rolling back the service leaves the page working |

## Addresses and languages

Plan v2 section 7.3, items 4 and 6 (master plan v2 approved by Rajesh Namase, 2026-11-21). An address changed
after search engines know it costs that page its ranking, so the scheme is settled before launch.
`tools/sitegen/urls.py` and the page table in `tools/build_site.py` decide each kind of address in one place.

| Rule | Why |
|---|---|
| The English addresses stay as they are, with no language prefix: `life/<area>/<theme>/`, `topics/<topic>/`, `scriptures/<text>/<chapter>/`, `niti/<text>/<chapter>/`, `niti/topics/<topic>/`, `wisdom-map/<page>/`, `about/<page>/` and the rest | English is the site's first language and every page today is English; a prefix now would only lengthen every address |
| A released address is permanent. A page that has to move gets a permanent redirect (301) from its old address, and the old address leaves the sitemap | Links and rankings follow the redirect; a dead address loses both |
| Hindi and Marathi pages, when they come, live under `/hi/` and `/mr/` with the English path after the prefix (`/hi/life/mind/`) | One pattern a reader and a crawler can guess; each language can be released and measured on its own |
| `hreflang` links are written only between pages that have a real translation, on every language version of that page, each naming the others and itself, with `x-default` on the English page. A page with no translation carries none, and no machine-translated page is published | A crawler trusts the links only when they agree both ways; a page that only repeats the English in another script is thin |
| No page per verse. A verse lives at its anchor on its chapter page (`scriptures/gita/2/#v2-47`), and search, Ask and the graph link there | About 3,700 near-empty pages would dilute the chapters that carry the reading and the context |
| No page per AI answer. An answer lives after the `#` of the home page's address, which no server receives and no crawler indexes | Answers are written for one person; published, they would be thin and unchecked pages |
| Editorial articles, written and reviewed by hand a few at a time (plan v2 7.2), live at `guides/<slug>/`, listed on a hub at `guides/`. The slug is the article's short title in lowercase ASCII words joined by hyphens, with no date and no number (`guides/what-the-gita-teaches-about-failure/`); the breadcrumb trail is Home, Guides, the article | A plain word readers search for; the path stays short and outlives a retitled article; a date in the address would make an updated article look old |
| Canonical links, `og:url`, breadcrumb data, `sitemap.xml` and `robots.txt` are written only when the build is given the public address (`tools/build_site.py --site-url https://<domain>/`). Until the domain is chosen the site runs on localhost and the default build writes none of them | Every one of them needs the full address; a guessed domain would put wrong addresses in front of crawlers |
| `sitemap.xml` lists every page not marked noindex, each with the date its sources last changed in git (`tools/sitegen/lastmod.py`). The search page, the reader's saved lines and the not-found page are marked noindex and left out. `tools/check_site.py` builds with a stand-in address and fails on any break of these rules | One list and one date rule, proved on every check |

## Recorded exceptions to our own checklists

| Item | Why it stays |
|---|---|
| Off-white paper background | From the manuscript-paper system, with ink and red rubrics; chosen for that, and never pure white |
| A red line down the left of the page | It is the thread tying the question to the verse below, present at every width; it is on no card |
| Reader tools scroll away on a phone | Sticky tools would take a fifth of a phone's screen from the verse. Once they have scrolled away, a small link at the foot of the screen ("Verse list and text size") brings them back in one tap (Rajesh Namase, 2026-11-17: fix it) |
| A check line is plain on one verse and opens on another | A line opens only where there is a note to read; the triangle says which. A plain line with a triangle would promise a note that is not there |
| A drawn mark on each box (17 in all) | Rajesh Namase, 2026-11-17: the boxes needed icons. The rule against drawn ornament stays for pages; a box that opens an area of life or a text carries one mark, drawn in `tools/sitegen/icons.py` on a 48 grid in the thread's own line weight, never filled. An area's mark holds the site's sign, a ring on a thread, at the point the area is about; a text's mark is one object from its own story (the chariot wheel, the bow, the lamp). A mark sits beside the written name, is hidden from a screen reader, and is used only on the Life menu, an area's opening band, the area tiles (the home page and Life areas), the Life hub's cards of starting points, and on the home page the starting points (each pill wears the mark of the area it opens into first; Rajesh Namase, 2026-11-20). Since the covers carry a drawing made from their own numbers (Rajesh Namase, 2026-11-20), a text's mark is off its cover; the text marks stay drawn in `icons.py`. The few interface signs (the send arrow, the lock, the arrows on links and the turner, the sun and the moon of the theme button) are drawn on a 24 grid in the same line weight, beside words or inside a named control. No icon library and no emoji |
| A dot grid behind the home page's question | Rajesh Namase, 2026-11-20, approving the Composer layout: a faint grid of dots behind the hero, fading out from the question, decoration only (`::before`, no pointer events, its dots 9% of the text color). It is the one drawn ornament on a page |
| The home page's bands carry no knot | The home page is the question, the thread is the one drawn from the box, and its bands ("Read today", the areas of life, the texts) follow the approved layout: a heading and a note on one row, no line down the left. Every other page keeps a knot at each band |
| Seven text colors, and one slate for short selections | Wayfinding, like line colors on a transit map: covers, small tags and charts only, and always beside the text's written name. Pages stay ink and red |
