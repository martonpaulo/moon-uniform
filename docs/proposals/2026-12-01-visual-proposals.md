# Visual proposals, 2026-12-01

A visual design critique of the specimen site, written as a senior visual designer would review a
type specimen: what to change so it looks more beautiful and more finished. It does not check the
site against its rules, and it does not repeat the UI and UX audit of the same day. The owner
approved every proposal on 2026-12-01; each one is an issue, listed in [Issues](#issues).

## Contents

- [How it was looked at](#how-it-was-looked-at)
- [Reading order of each page](#reading-order-of-each-page)
- [Proposals, ranked by visual impact](#proposals-ranked-by-visual-impact)
- [What already works](#what-already-works)
- [Compared with other specimen sites](#compared-with-other-specimen-sites)
- [Issues](#issues)

## How it was looked at

- Build: `origin/main` at `d1edd06`, assembled with `make site` and served locally. The live domain
  was not reachable from the session (the network policy refused it), so every screenshot is of the
  local build.
- Interface type: the site uses the system stack (`ui-sans-serif, system-ui, …`). The session's
  Linux Chromium resolves it to Inter; on a Mac it is SF Pro. The two have close metrics, so sizes
  and line lengths hold, but letter shapes in the screenshots are Inter's. The Moon specimens are
  drawn SVG and are identical everywhere.
- Widths 390, 834, 1280 and 1920 px, at a device scale of 2 for the first screen of each page and
  at 1 for full pages. The site has one scheme (light, `color-scheme: light`), so there is no dark
  capture.
- Pages: home, Try it, Alphabet, Short forms, History, Research, Browser check and 404.
- Values were measured in Chromium with `getComputedStyle` and `getBoundingClientRect`, in CSS px
  at the width named.

Screenshots are in [`2026-12-01/`](2026-12-01/).

## Reading order of each page

| Page          | First                              | Second                       | Third                     |
| :------------ | :--------------------------------- | :--------------------------- | :------------------------ |
| Home, phone   | The word MOON in Moon, 87 px high  | The title "Moon Uniform"     | The lead paragraph        |
| Home, desktop | The title "Moon Uniform", 64 px    | The lead paragraph           | The alphabet strip, 36 px |
| Alphabet      | The two-line title                 | The 26-cell grid             | The shape table           |
| Try it        | The title                          | The live text box            | The comparison table      |
| Research      | The titles                         | A 761 px column of fine type | The tables                |

On a phone the product is the focal point. On a desktop it is third: the name of the font is
larger and darker than the font.

## Proposals, ranked by visual impact

### 1. Make the specimen the focal point on wide screens

What looks weak: from 48 rem up, the masthead shows all 26 letters as one strip 928 px wide and
36 px high. At that size the strokes are about 2.6 px wide, and with anti-aliasing they read as
mid-grey, lighter than the 64 px title below
([m01](2026-12-01/m01-home-1280-2x.jpg),
[m07](2026-12-01/m07-strip-1x-upscaled-vs-2x.png), top row 1x enlarged, bottom row 2x). The
same page on a phone shows the word MOON in an 87 px box in full black, and it is the best screen of the
site ([m02](2026-12-01/m02-home-390-2x.jpg)).

Proposed change: on wide screens show the MOON word too, at a sign height of 10 rem (160 px), left
on the text column, and move the full alphabet to its existing section on the Alphabet page or
under the facts row. Mockup: [mock-hero-focal](2026-12-01/mock-hero-focal.jpg).

### 2. Show the weights large enough to see

What looks weak: the three weight rows on the home page (and on the Alphabet page) set the
specimen at a 40 px box. The stroke goes from 70 to 130 units of 1000, which at that size is about
2.8 px against 5.2 px; with three identical rows stacked the difference is hard to see
([m04](2026-12-01/m04-home-1280-full.jpg)). A specimen exists to make the difference
obvious.

Proposed change: set the weight rows at a 3.5 rem sign (56 px). Mockup:
[mock-weights-size](2026-12-01/mock-weights-size.jpg). For the same reason, the short-form
tables and the Try it comparison table, now at 24 px signs, read better at the 32 px step
(`--sign-md`).

### 3. One leading and one measure for prose

What looks wrong:

- In section 01 of the home page, the first paragraph has `line-height` 30.8 px (1.4) and the next
  one 35.2 px (1.6), at the same 22 px size. Side by side the first looks cramped
  ([m03](2026-12-01/m03-home-1920-2x.jpg)).
- Prose runs the full 928 px column at 22 px, about 90 characters a line. A comfortable line is 60
  to 75.

Proposed change: one body leading of 1.5 for the 22 px text, and `max-width: 34em` (about 750 px,
about 70 characters) for paragraphs, leaving tables, specimens and code at the full 928 px. The
wide specimens then frame the narrower text, which is how printed specimens are laid out.

### 4. Move "Likely held by" out of the narrow column

What looks wrong: on the Research page each wanted document has a 192 px left column for its
marks, its weight, and a "Likely held by" note at 14 px. One note (Armenian Moon) is 761 px tall,
over 40 short lines, while the main column beside it holds two lines
([m08](2026-12-01/m08-four-pages-1280.jpg), first panel). The page loses
its column structure there.

Proposed change: keep the marks and weight in the 192 px column, and place "Likely held by" under
the description in the main column, at 14 px with the label inline in bold small capitals. The
longest note then takes about eight lines.

### 5. Grids that end on a full row

What looks weak: the alphabet grid uses `repeat(auto-fill, minmax(var(--cell-min), 1fr))`, which
gives 16 cells then 10 at 1280 px; the numbers and punctuation grid gives 16 then 4
([m05](2026-12-01/m05-alphabet-1280-full.jpg)). The half-empty last rows make the grids look
unfinished.

Proposed change: from 60 rem, set the alphabet to `repeat(13, 1fr)` (two even rows, A to M and N to
Z, which is also how alphabet charts are often printed) and the numbers grid to `repeat(10, 1fr)`
(two rows of 10). Mockup: [mock-alphabet-grid](2026-12-01/mock-alphabet-grid.jpg).

### 6. Fewer levels of small capitals

What looks weak: 12 px capitals tracked 0.12 em are used for the navigation, the rail labels, the
facts row, the table heads, the Try it tabs, the Copy buttons and the download pill. With seven
uses, none of them stands out, and the navigation in particular reads as fine print: seven items at
12 px in `--ink-soft` across about 680 px of a 61 px bar
([m01](2026-12-01/m01-home-1280-2x.jpg)).

Proposed change: set the navigation in sentence case at 15 px, weight 500, in `--ink`, with the
current item in `--accent`. Keep tracked capitals for the rail labels and table heads only.

### 7. A quieter pre-release button

What looks weak: "DOWNLOAD — NOT YET RELEASED" is a pill with a 1 px dashed border in
`--rule-strong` (2.3:1 on the paper), and the dashes fall unevenly around the 999 px radius. A
dashed outline reads as a drop zone or a placeholder, and it is the only dashed line on the site
([m01](2026-12-01/m01-home-1280-2x.jpg)).

Proposed change: replace it with a small solid badge, "Pre-release", 13 px, `--paper-sunk` fill,
`--radius-pill`, followed by the existing sentence that explains it. When the release exists, the
button takes the accent fill.

### 8. Align the masthead's rail label

What looks wrong: the "SPECIMEN" rail label sits at y = 234 at 1280 px, while the alphabet strip
starts at y = 125 and the title at y = 193. It lines up with nothing. In every other section the
rail label's top meets the heading's top (y = 638 against 637)
([m01](2026-12-01/m01-home-1280-2x.jpg)).

Proposed change: align the label's top with the top of the first item of the masthead (the
specimen), as the sections do.

### 9. One corner and one control style on Try it

What looks weak: the Try it box has `--radius` (8 px) corners, the grade control inside it 4 px,
the text area 0 px, and the two selects show the browser's own menu chrome at 4 px
([m06](2026-12-01/m06-try-1280-full.jpg)). Three corner sizes and two control families meet
in one 928 px box.

Proposed change: give the grade control and the selects `--radius-sm` and a 44 px height, draw the
selects with `appearance: none` and a 12 px chevron in `--ink-soft`, so they match the grade
control's border and fill.

### 10. Fade the specimens that overflow on Browser check

What looks weak: on Browser check, long rows ("Abbreviations", "Not inside a word", "German, no
English rules") scroll sideways and are cut mid-sign at the right edge of the column, with no sign
that more follows (10 boxes overflow at 1280 px,
[m08](2026-12-01/m08-four-pages-1280.jpg), third panel).

Proposed change: add `mask-image: linear-gradient(to right, #000 calc(100% - 2rem), transparent)` to
the scrolling rows, removed when scrolled to the end, so the cut reads as "more to the right".

### 11. Rules that start on the text edge

What looks weak: the tables and the weight rows are 952 px wide and start at x = 252, 12 px left of
the text column (x = 264), while the facts rule, the cards and the code blocks start on the text
edge. The page has two left
edges for its hairlines ([m06](2026-12-01/m06-try-1280-full.jpg)).

Proposed change: either hang every rule by 12 px, or none. Starting every rule on the text edge is
the simpler and calmer choice.

## What already works

- The palette: warm stock (#fbf7ef), near-black ink (15.7:1), and one bound-volume green for
  everything that acts. It fits the subject and needs no change.
- The rail with green section numbers (01, 02…) gives every page a clear, printed structure.
- Every specimen is drawn SVG with rounded joins; at 2x the strokes are clean, even and free of
  hinting artefacts ([m07](2026-12-01/m07-strip-1x-upscaled-vs-2x.png), bottom row).
- The phone masthead, with MOON at full width, is a strong opening.
- The Browser check page, with "yours" above "font" for every rule, is a clear and unusual idea,
  well set.
- The footer, three columns on a sunk panel, closes each page quietly.

## Compared with other specimen sites

These were not reachable from the session, so this is from the reviewer's knowledge of them, not a
fresh measurement.

- [Klim Type Foundry](https://klim.co.nz) specimens open with the typeface at display size, often
  one word across the screen, and put the facts underneath. Proposal 1 follows that order.
- [rsms.me/inter](https://rsms.me/inter/) (Rasmus Andersson's Inter page) shows weights as large
  rows of the same text, so the change of weight is the only thing that changes. Proposal 2 asks
  for that size.
- [Google Fonts](https://fonts.google.com) specimen pages keep body copy narrow beside wide
  specimens, which is proposal 3's measure.

## Issues

| Proposal | Issue |
| :------- | :---- |
| 1 | [#68](https://github.com/martonpaulo/moon-uniform/issues/68) |
| 2 | [#69](https://github.com/martonpaulo/moon-uniform/issues/69) |
| 3 | [#70](https://github.com/martonpaulo/moon-uniform/issues/70) |
| 4 | [#71](https://github.com/martonpaulo/moon-uniform/issues/71) |
| 5 | [#72](https://github.com/martonpaulo/moon-uniform/issues/72) |
| 6 | [#73](https://github.com/martonpaulo/moon-uniform/issues/73) |
| 7 | [#74](https://github.com/martonpaulo/moon-uniform/issues/74), after [#62](https://github.com/martonpaulo/moon-uniform/issues/62) |
| 8 | [#75](https://github.com/martonpaulo/moon-uniform/issues/75) |
| 9 | [#76](https://github.com/martonpaulo/moon-uniform/issues/76) |
| 10 | [#77](https://github.com/martonpaulo/moon-uniform/issues/77) |
| 11 | [#78](https://github.com/martonpaulo/moon-uniform/issues/78), after [#66](https://github.com/martonpaulo/moon-uniform/issues/66) |
