# UI and UX audit proposals, 2026-12-01

An interface audit of the Moon Uniform landing page at depth high. It changes no code and opens no
issue: each finding below is a proposed issue for the owner to accept, change or drop.

## Contents

- [Scope and coverage](#scope-and-coverage)
- [Proposed issues](#proposed-issues)
- [Considered and rejected](#considered-and-rejected)
- [Verification](#verification)
- [Verdict](#verdict)

## Scope and coverage

- **Page:** `https://moonuniform.martonpaulo.com/` (the home page). The other pages (Try it,
  Alphabet, Short forms, History, Research, Browser check, 404) were measured only as a smoke check
  and are not reviewed here.
- **Brief:** a specimen and research site for an open Moon type family. Readers are teachers,
  transcribers and type people who want to see, test and later download the font. The product is in
  pre-release: no public download until a tactile test. The page should feel like printed material:
  warm stock, black type, green where you can act.
- **Rendered source:** the live host was not reachable from the audit session (the network proxy
  refused it). The site was built locally from `main` at `d1edd06` with
  `REPOSITORY_VISIBILITY=public make site`, which is what the Deploy workflow did for that commit
  (the repository is public; it has no release, so `LATEST_RELEASE_URL` is empty).
- **Not covered:** WebKit and real iOS Safari (only Chromium ran), screen reader output, and the
  exact system font of macOS (the page uses `system-ui`).

## Proposed issues

Ranked most important first. Severity and confidence follow the audit skill's scales.

### 1. Show the copy button of code samples on touch screens

- **Severity:** MEDIUM. **Confidence:** Confirmed.
- **Page and element:** home, section 04 «Install it, or use it on a web page», the `.code .copy`
  button on the CSS and HTML samples (`site/static/site.css`, the `.code .copy` rule).
- **Evidence:** the button has `opacity: 0` at rest and becomes visible only on `.code:hover` or
  `:focus-visible`. In an iPhone 13 emulation (390 px, touch, light scheme) the computed opacity was
  `0` before and after a tap on the code sample. The same in the dark color scheme, which renders
  the same light page.
- **Proposed fix:** show the button at rest when the device has no hover
  (`@media (hover: none)`), and give the `pre` enough top padding that the visible button does not
  cover the first line.
- **Size:** XS. **Who:** cloud.

### 2. Replace the disabled download control in the hero with a link to the type tester

- **Severity:** MEDIUM. **Confidence:** Judgment call (it depends on what the hero should ask the
  reader to do before a release).
- **Page and element:** home, hero, `span.cta` «Download — not yet released»
  (`role="link"`, `aria-disabled="true"`, `tabindex="0"`, `cursor: not-allowed`, dashed border).
- **Evidence:** the hero's only action cannot act. A tap shows a tooltip, «No public release yet.
  The fonts are published once a Moon reader has tested them on paper.», which repeats the line
  printed directly under the control, «This is still a pre-release. The fonts will be published here
  once a Moon reader has tested them on paper.» (390 px, light and dark scheme, Chromium). The
  landing-page standard says a product with no release shows no download button and no version.
  The most useful next step, the type tester at `/try/`, is reached only from the header and from
  section 03.
- **Proposed fix:** in the hero, show one primary link, «Try it», to `/try/`, and keep the
  pre-release sentence under it; bring back a real download button when a release exists.
- **Size:** S. **Who:** cloud.

### 3. Use one name for the History page in the navigation, the card and the page

- **Severity:** LOW. **Confidence:** Confirmed.
- **Page and element:** home, header nav item «History» and section 03 card «What is Moon type?»;
  both lead to `/history/`.
- **Evidence:** the same page has four names: «History» (nav), «What is Moon type?» (home card),
  «History of Moon type · Moon Uniform» (title) and «Moon type, in short» (its `h1`). A reader who
  follows the card does not find its words on the page.
- **Proposed fix:** choose one name, for example «History of Moon type», and use it in the card
  label, the page `h1` and the title; the nav may keep the short «History».
- **Size:** XS. **Who:** cloud.

### 4. Wrap or mark the cut lines of code samples on phones

- **Severity:** LOW. **Confidence:** Confirmed.
- **Page and element:** home, section 04, the CSS and HTML `pre` blocks.
- **Evidence:** at 390 px the CSS `pre` is 356 px wide with 587 px of content (`overflow-x: auto`);
  lines end mid-token («"MoonUniform-Regular.woff2"», «"ca…») with no edge cue that the block
  scrolls. Same at 320 and 375 px, in both color schemes. With the copy button hidden (proposal 1),
  a phone reader has no easy way to get the whole sample.
- **Proposed fix:** wrap the lines at narrow widths (`white-space: pre-wrap` with
  `overflow-wrap: anywhere`), or add a fade on the right edge while the block can scroll.
- **Size:** XS. **Who:** cloud.

### 5. Show each destination once and keep the footer for outward links

- **Severity:** LOW. **Confidence:** Confirmed against the landing-page standard.
- **Page and element:** home, footer link list, section 04 prose and the specification table.
- **Evidence:** the browser check is linked from the header nav, from section 04 and from the
  footer («Browser rendering check», a same-site page). The repository is linked from section 04
  prose, the specification table and the footer; the contact address from the table and the
  footer. The landing-page standard says a link appears once per page and the footer carries only
  outward links.
- **Proposed fix:** remove «Browser rendering check» from the footer, and keep the repository and
  the email in the footer only, with the specification table showing them as plain text or
  dropping those rows.
- **Size:** XS. **Who:** cloud.

### 6. Decide whether the specimen site offers a dark scheme

- **Severity:** LOW. **Confidence:** Judgment call.
- **Page and element:** every page; `site/static/site.css` declares `color-scheme: light` and has
  no `prefers-color-scheme` rule.
- **Evidence:** with the dark color scheme requested, the page renders exactly as in light (same
  measurements and screenshots at 320 to 1440 px). The footer explains the colours come from the
  material (warm stock, black type), so this looks deliberate. The landing-page standard asks each
  header to offer System, Light and Dark, and the specimen exception does not name this part.
- **Proposed fix:** record the decision: either add a dark palette and the appearance control, or
  add «a single light scheme» to the specimen exception in the standard.
- **Size:** XS to decide, M to build. **Who:** owner.

### 7. Align the rules of the weight rows and the specification table with the text column

- **Severity:** LOW. **Confidence:** Judgment call (the overhang gives room to the hover band).
- **Page and element:** home, section 02 weight rows (`.steps.steps--stacked`) and section 05
  `dl.spec`.
- **Evidence:** at 1440 px (DPR 1, light and dark) the column is 354.2 to 1282.2 px, while these
  rows and their dividing rules run 342.2 to 1294.2 px (`margin: 0 -12px`). Their rules stick out
  12 px past the card borders and code blocks above and below them. The text inside stays on the
  354 px edge.
- **Proposed fix:** keep the rows inside the column and draw the hover band with an inset
  (`box-shadow` or a pseudo-element) instead of a negative margin.
- **Size:** XS. **Who:** cloud.

## Considered and rejected

- **Wide spaces around hyphens («pre - release»):** the page uses `system-ui`, and the Linux
  fallback font in the audit session drew them. macOS uses another font, so this is not evidence.
- **A band above the sticky header in full-page captures:** an artefact of the capture method; the
  header sits at `top: 0` when measured.
- **Section 03 cards linking only their small label:** each label link has a `::after` with
  `position: absolute; inset: 0`, so the whole card is the target.
- **Focus visibility:** Tab moved through skip link, brand and nav with a 3 px solid outline that
  was visible on the capture.
- **Contrast:** no text pair under WCAG AA was found at 375 or 1440 px in either scheme.
- **Hero entry animation:** short, and `prefers-reduced-motion` turns it off.

## Verification

- Chromium (Playwright) at 320, 375, 768, 1024 and 1440 px, DPR 1, color schemes light and dark;
  the audit skill's geometry snippet on every width; full-page captures at 375 and 1440 px.
- iPhone 13 emulation (touch, DPR 3) for the copy button and the hero control.
- Keyboard: Tab order and focus capture on the header.
- Source read: `site/static/site.css`, `tools/site_assets.py`, `sources/metadata.py`,
  `.github/workflows/deploy.yml`.
- Not verified: the live host, WebKit, a screen reader.

## Verdict

Needs changes: two MEDIUM and five LOW findings, no HIGH.
