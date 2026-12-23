# Changelog — Moon Uniform

## Unreleased

The `ss05` Moonwriter forms follow the Possum Moon-Writer *User's Handbook*, the first primary
source for them ([#119](https://github.com/martonpaulo/moon-uniform/issues/119)).

### Added
- `ss05` draws P and Q as the handbook does: from the centre down a diagonal to a bottom corner,
  then along the bottom edge. Composites that hold P or Q get their `ss05` variant too.

- The specimen site publishes `/release-notes/`, every version of this changelog newest first,
  and a page for each version at `/release-notes/<version>/`
  ([#121](https://github.com/martonpaulo/moon-uniform/issues/121)).
- The specimen site publishes `/.well-known/security.txt`, and `SECURITY.md` says how to report a
  security problem ([#121](https://github.com/martonpaulo/moon-uniform/issues/121)).

### Changed
- The site's downloads, the OTF set and the printable sheets, moved to `/downloads/`; the OTF set
  is now `moon-uniform-otf.zip`. The old addresses still serve the same files
  ([#121](https://github.com/martonpaulo/moon-uniform/issues/121)).
- `ss05` A: the right side now reaches the baseline.
- `ss05` no longer changes B, J, F or G: the handbook draws them as the default glyphs. Their four
  `.mw` glyphs and the composite variants that existed only for them are gone.
- The documentation cites the handbook (courtesy of The Dot Experience at the American Printing
  House for the Blind, accession 1992.359), and the specimen site's `ss05` sample shows P and Q.
- The social card, the picture a shared link shows, now leads with the promise "The alphabet you
  read by touch" beside raised Moon letters, and it is the README's cover
  ([#131](https://github.com/martonpaulo/moon-uniform/issues/131)).
- The site's home page is rebuilt from the approved drawing: the promise "The alphabet you read by
  touch", the download, and a row of raised Moon letters that a finger or the pointer reads, with a
  field to type a word and a button that reads the signs for a keyboard user. It keeps every fact
  of the page before it, and no longer says that no release is published when it links one. Every
  link of the bar and the footer is at least 44 px high, on every page
  ([#132](https://github.com/martonpaulo/moon-uniform/issues/132)).
- The home page's demonstration shows a hand that points, not a circle, and the arrow after an
  outside link stays on the line of the link's last word. A link that opens a new tab says so to a
  screen reader ([#134](https://github.com/martonpaulo/moon-uniform/issues/134)).

## 2.0 — 2026-12-05

Changes that meet the Google Fonts requirements
([#54](https://github.com/martonpaulo/moon-uniform/issues/54)).

### Added
- `METADATA.pb` names three glyph groups for the family page: Letters (A to Z), Figures (0 to 9)
  and Punctuation (the RNIB sheet's . , : ' ! ? - ( )).
- The line and paragraph separators (U+2028, U+2029) map to the zero-width glyph. 1345 code points.
- `documentation/article/ARTICLE.en_us.html`, the family's About text for Google Fonts, about 500
  words with three images rendered from the fonts by `tools/article_images.py` (`make article`), under
  CC BY-SA 4.0. It replaces `DESCRIPTION.en_us.html`. The alphabet image is the README's picture
  too, and `documentation/request-image.png` is the request's.
- Google Fonts' Latin Core set. The dotless ȷ (U+0237) draws the Moon J. The spacing accents
  U+0060, U+00A8, U+00AF, U+00B4, U+00B8 and U+02D8 to U+02DD have no Moon sign, so each sets an
  empty cell of the standard advance. ˆ (U+02C6) and ˇ (U+02C7), which Unicode calls letters, set one
  short high bar, a minimal mark that is not a Moon sign. The Arabic tatweel (U+0640) draws the same
  mark.
- Arabic initial, medial and final forms through `init`, `medi` and `fina`, each drawn exactly as
  the isolated sign, since Moon signs never join. The digraph signs form as before.
- Base-letter fallbacks: ɛ Ɛ → E, ɔ Ɔ → O, ɲ Ɲ → N, ɓ Ɓ → B, ɗ Ɗ → D, ƙ Ƙ → K, ƴ Ƴ → Y, ʼ → the
  apostrophe sign, and the Urdu ٹ ڈ ڑ → the signs of ت د ر with their positional forms.

### Removed
- The soft hyphen (U+00AD) is no longer in the cmap, as Google Fonts asks, so applications handle
  it themselves. 1343 code points.
- Moon Uniform Dotty, the 5×5 dot-matrix family, by the owner's decision: its fonts, UFO source,
  builder, tests and site specimens are gone. The 3×3 braille transport stays, now built by
  `sources/braille_transport.py`.
- Everson's proposed block, U+1BEA0 to U+1BEFF, is no longer in the cmap: Unicode never assigned
  it. The dotted letters for mathematics and the turned Q, which only that block reached, left the
  font with it. The catalogue still records both signs.

### Changed
- The OS/2 vendor ID is `MART` in every weight, from `metadata.json`. The owner is registering it
  with Microsoft.
- PANOSE gives family type 5, Latin Pictorial, with the spacing digit 3, monospaced, in every
  weight, since the font draws signs, not Latin text.
- `METADATA.pb` classifies the family as `MONOSPACE` and `SYMBOLS`, and keeps the category
  `MONOSPACE`.
- Cleaner outlines, as Google Fonts' outline checks ask: every arc has an on-curve point at its
  horizontal and vertical extremes, a second round cap is not drawn where a stroke end is already
  round, and each glyph's outline loses its straight curves, slivers and collinear lines. On-curve
  points up to 2.5 units off the baseline or the cap height move onto it (the high bar, five,
  W with stroke and others). No sign changes shape beyond that.
- The font description (name ID 10, from `metadata.json`) is 194 characters, within the 200 Google
  Fonts allows.
- `METADATA.pb` gives `en_Latn` as the primary language. It lists no other language, since
  fontspector fails a family that is not Noto and has a language list.
- `METADATA.pb` declares the subsets `latin-ext`, `vietnamese`, `greek-ext` and `cyrillic-ext` as well,
  since the one font covers them. The code points no subset holds stay in the downloaded file.
- `gftools builder sources/config.yaml` builds every file in `fonts/` from the UFO sources, which the
  Python still writes. The repository now holds the files Google Fonts builds and receives, with no
  second build. `METADATA.pb` names the recipe as `config_yaml`. gftools is pinned in
  `requirements-gftools.txt` and runs from `.venv-gftools`. The characters, advances and features
  stay the same. fontmake converts the TrueType outlines from the UFO's whole-unit curves, and the
  name ID 3 form, the hinting and the CFF dictionaries follow gftools. `make gftools` is gone:
  `make fonts` is that build.
- The copyright line is `Copyright 2026 The Moon Uniform Project Authors
  (https://github.com/martonpaulo/moon-uniform)`, the form Google Fonts asks for, in every font,
  `metadata.json`, `METADATA.pb` and the first line of `OFL.txt`. `AUTHORS.txt` lists the authors.
- Regular and Bold no longer carry the typographic family and subfamily names (name IDs 16 and
  17), which repeated IDs 1 and 2, as Google Fonts' naming rules ask. Light keeps them.
- The vertical metrics are one set in `hhea`, OS/2 typo and OS/2 win: ascender 965, descender −265,
  no line gap, a line of 1230 units where it was 1000 (Dotty 950 and −250). Google Fonts asks for at
  least 1.2 UPM. No outline or advance changed, but the default line height grows.
  The specimen site moves its live Moon text back by 0.05em, so each sign sits where it sat on the
  1000-unit line, beside its words and its drawing ([#100](https://github.com/martonpaulo/moon-uniform/issues/100)).

## 1.0 — 2026-12-02

The first public release.

Fixes for every finding of the independent audit of 0.7, a repository reorganised along the
conventions of open font projects, and documentation that cites its sources instead of storing them.

### Changed
- The Alphabet page shows the keyboard map with the sign each key gives, every print sign the
  font adds and every Greek, Cyrillic, Armenian and Arabic letter, the seven stylistic sets set
  without and with each set beside its source, Dotty among the weights, an Arabic sample with what
  coverage does not mean, and links to the printable A4 sheets, which the site build now publishes
  ([#94](https://github.com/martonpaulo/moon-uniform/issues/94)).
- The Try it page turns on any of the seven stylistic sets, with any level, and offers Dotty in
  the weight menu; the sentence it repeated from Short forms is gone. `make try-page` checks both
  in a real browser ([#95](https://github.com/martonpaulo/moon-uniform/issues/95)).
- The History page sets the ten digits in each of Moon's four numeral systems with its date, lists
  the languages with the most Moon books and Campbell's Taiwanese Moon of 1888, and sums up what
  the 2003 study found about reading dotted Moon. The home page no longer counts Roman letters
  ([#96](https://github.com/martonpaulo/moon-uniform/issues/96)).
- The Research page sets the opening of the 1927 page in Moon beside its English, explains the
  braille transport with a sample, and says how to cite the project from `CITATION.cff`, with a
  link to this changelog ([#97](https://github.com/martonpaulo/moon-uniform/issues/97)).
- The Short forms page names the feature tags each level turns off and links the web section, and
  the Browser check gains an `ss05` case and says where the font has been checked: Chrome and
  Safari on macOS, not Firefox, not Windows
  ([#98](https://github.com/martonpaulo/moon-uniform/issues/98)).
- The home page is ordered by who reads it: the name and one sentence, the font set large with a
  field to type your own English and switches for the weight and the short forms; then the
  downloads, each row saying what its format is for; the alphabet, the weights with Dotty, and
  cards comparing letter by letter with Grade 2 and showing `ss01` and `ss05`; the specification
  with five limits; two sentences on Moon; and a corrected web sample with every weight, the `.moon`
  rule and a feature table. The menu gains Download and loses Home. Moon Uniform Dotty is now
  built as WOFF2 too, so the Dotty row is live text
  ([#86](https://github.com/martonpaulo/moon-uniform/issues/86)).
- The repository carries UFO sources: `make build` writes one UFO per font and a designspace into
  `sources/`, read back from the compiled CFF fonts, and `gftools builder sources/config.yaml`
  (`make gftools`) builds every family from them, as Google Fonts builds. `make validate` fails when
  the committed UFOs differ from the build, and `tests/ufo_sources.py` proves each matches its OTF.
  Moon Uniform Dotty is now built as TTF too. `docs/publishing.md` names how the gftools build differs
  from `fonts/` ([#85](https://github.com/martonpaulo/moon-uniform/issues/85)).
- Every glyph's left side bearing is its outline's own xMin. The TTFs had bearings taken from the
  curve before its quadratic conversion, so TrueType rasterizers moved up to 235 glyphs per weight
  by as much as 3 units; the `.notdef` box now runs counter-clockwise like every other outline.
  `tests/layout.py` checks both ([#85](https://github.com/martonpaulo/moon-uniform/issues/85)).
- No release, version or page waits for a tactile test any more: that test will not take place.
  The home page, the README, the product definition and `docs/publishing.md` say the fonts are
  built from cited sources and untested by touch, and that the next step is a question to Google
  Fonts, whose answer comes before any change to the fonts. The request in `docs/publishing.md` is
  rewritten as that question, for the Add Font template of `google/fonts`. `tests/site_copy.py`
  fails on a page that promises a tactile test
  ([#54](https://github.com/martonpaulo/moon-uniform/issues/54)).
- The Google Fonts submission is prepared: `tools/google_fonts.py` writes `METADATA.pb` and
  `DESCRIPTION.en_us.html` into `googlefonts/moonuniform/` from `metadata.json`, `make validate`
  runs fontbakery's `googlefonts` profile on the family, and `docs/publishing.md` records each
  finding it still reports, with its reason, and the request text for the owner to send
  ([#54](https://github.com/martonpaulo/moon-uniform/issues/54)).
- Every page of the site was reread against the repository: the pre-release sentence says what is
  true now (the built fonts are in `fonts/`), the licence
  card drops the reserved-name clause, the wanted list records the 2026-12-01 replies from RNIB,
  Perkins and Houghton Library, each page has one name wherever it is linked, and no dash is used
  as punctuation. `tests/site_copy.py` checks the built pages for both in `make validate`
  ([#83](https://github.com/martonpaulo/moon-uniform/issues/83)).
- The Try it text box has a visible label, a line saying the sample can be replaced, a placeholder
  and the text cursor, and the Moon output shows the sample with JavaScript off
  ([#82](https://github.com/martonpaulo/moon-uniform/issues/82)).
- Site running text fills the page's one column width again, so the home page shows one right edge,
  and the copied width and repetition checks match the baseline; the reading measure of [#70](https://github.com/martonpaulo/moon-uniform/issues/70) is gone
  ([#87](https://github.com/martonpaulo/moon-uniform/issues/87)).
- The fonts reserve no font name any more: `OFL.txt` drops "Moon Uniform" as a Reserved Font Name,
  because Google Fonts accepts none and the family is to be submitted there. A modified copy may now
  carry the name ([#54](https://github.com/martonpaulo/moon-uniform/issues/54)).
- The site footer has a Report a bug link to the bug form, prefilled with the title prefix and the
  font version; the form's field ids are the shared ones, so `application` is now `system` ([#60](https://github.com/martonpaulo/moon-uniform/issues/60)).
- Site text fills its column: the reading caps in `ch` are gone, the page column is `--column`
  in rem, `.prose` is renamed `.flow`, and every page reserves the scrollbar's space so short and
  long pages share one left edge. `scripts/text_width_check.py site` runs in `make validate`.
- Each site page is served at a folder address (`/try/`, `/alphabet/`) and the old `/<name>.html`
  addresses answer with a redirect page, so no address on the site shows a file extension ([#46](https://github.com/martonpaulo/moon-uniform/issues/46)).

### Fixed
- The site's specimens are live text in the webfont, which a 1x screen draws as smoothly as the Try
  it page, instead of SVG paths, which stepped there. Each keeps its build-time drawing hidden
  beside it; the browser check's probe, now shared in `site.js` and strict to a fraction of one
  cell, runs once per page and shows the drawings wherever the browser does not apply the rules.
  With scripts off the text shows. The 1.5× size on 1x screens is removed. The drawings' paths
  are relative, so each page's HTML is lighter than before. `tests/specimen_text.py` proves each text
  sets its drawing's glyphs, and `make specimens` checks the fallback in Chromium and WebKit
  ([#81](https://github.com/martonpaulo/moon-uniform/issues/81)).
- The two drawings that cannot be live text, the History page's boustrophedon figure and the
  browser check's reference rows, are PNGs drawn at build time instead of inline SVG, which stepped
  on a 1x screen: rendered at four times the size with the outline thickened by 0.58 device pixels,
  then reduced with a Lanczos filter, the rendering the owner chose by eye. Each screen gets its own
  device pixels through `srcset` (1x, 2x and 3x for the rows, widths up to twice the column for the
  figure), and `tests/drawings.py` fails if either surface is drawn as SVG again or a size is missing
  ([#81](https://github.com/martonpaulo/moon-uniform/issues/81)).
- The Try it focus ring follows the card's rounded corner instead of crossing it
  ([#84](https://github.com/martonpaulo/moon-uniform/issues/84)).
- Selecting live Moon text never cuts a sign in half. Browsers split a short form's width evenly
  between its letters and ignore the font's caret table, so the site moves each selection edge to
  the nearest cell boundary; `make selection` checks it in Chromium, and `tests/layout.py` checks
  that every contraction glyph carries its carets ([#50](https://github.com/martonpaulo/moon-uniform/issues/50)).
- English contractions no longer reach other languages or scripts: the lexical features are
  registered under `latn/ENG` alone, so Polish, Czech, Turkish, Vietnamese, Greek and Arabic keep
  their characters (F01).
- The 3×3 braille transport no longer merges letters. It is an explicit code table, unique by
  construction, it keeps line breaks, and it raises on a character it cannot carry (F02).
- The 5×5 dot variant no longer merges signs: 26 collision groups became none, by sampling glyphs
  that draw outside the body over their own extent and composites cell by cell (F03).
- Boustrophedon lines reverse Moon cells rather than glyphs, so a composite is read in the direction
  the finger travels, and a short reverse line starts under its guide bracket (F04).
- Specimen sheets paginate: every cell size carries the full repertoire, nothing falls off the page,
  and each page has the font version and a 50 mm calibration ruler (F05).
- `;` is the comma sign and `·` the middle dot, as documented; Greek punctuation has its own entries (F06).
- A typed numeral sign is no longer doubled, the fraction rule is bounded to digit/digit, and `5p`
  produces the pence form (F07).
- The ignorable glyph has zero advance instead of taking a cell (F08).
- Word boundaries are derived from the real cmap, so a contraction cannot fire beside a letter or
  digit the repertoire gained later (F09).
- Stylistic sets reach the letters inside composites, not only isolated ones (F10).

### Added
- Esperanto ĉ ĝ ĥ ĵ ŝ ŭ have their own signs instead of falling back to the base letter: ĉ is CH, the
  others carry a dot, after CH and WH. They are a labelled extension, since no Moon adaptation for
  Esperanto was found, and `lang="eo"` keeps English contractions off Esperanto text ([#21](https://github.com/martonpaulo/moon-uniform/issues/21)).
- `ss07` draws the Arabic figures Moon used from 1880 to 1937 (*The Moon System*, 1962, p. 8), so a
  page from a book of that period can be set with its own numerals. The shapes are reconstructed
  from the photographed plate, and the numeral sign stays before each run because the 0 is the
  letter O ([#23](https://github.com/martonpaulo/moon-uniform/issues/23)).
- `knowledge` composes as K + hyphen + LEDGE, the attested form, as a sourced table entry (F11).
- `tests/layout.py` and `tests/dot_matrix.py`: contracts for page layout and for distinctness in
  every reduced output.
- Continuous integration that builds from sources and fails when the committed fonts disagree.
- `AUTHORS.txt`, `CONTRIBUTORS.txt`, and `make build` beside `make test`.

### Changed
- The specimen site follows the frame of the 2026-09-26 site standard: every local file a page or a
  stylesheet names, fonts and icons included, carries a content version; the external-link arrow is
  one CSS rule; stacking uses `--z-` tokens; and hover reactions apply to a fine pointer only.
  `tests/site_assets.py` checks the built site.
- The fonts state one address. `vendorUrl` and `authorSite` in `metadata.json` are both
  `https://martonpaulo.com`, so name ID 0, name ID 11 and the new name ID 12 agree; the notice at the
  head of `OFL.txt` and the `W:` field in `FONTLOG.txt` are now checked against `metadata.json` so
  the two hand-written copies cannot drift.
- `OS/2.xAvgCharWidth` is derived from `hmtx` rather than declared as the cell width: from OS/2
  version 3 the spec defines it as the mean of every positive advance, which is 1674 here. The old
  value of 1000 served an untested claim about Windows GDI. Five fontbakery checks now warn where
  six did.
- Font metadata passes `fontbakery check-universal` with no failure on every binary: Macintosh name
  records dropped, `usWinAscent`/`usWinDescent` measured from the drawn extent instead of assumed,
  `head.flags` bit 3 set on the hinted TrueType files, RIBBI style linking through name IDs 16 and 17,
  and a `.notdef` box in the Dotty variant as well.
- Characters Moon does not write are treated by three rules instead of one: the invisible ones keep
  the zero-width glyph, while legacy spacing accents and the Arabic tatweel are left out of the cmap,
  because a font must not silently delete visible text or claim a letter it does not draw. The bare
  hamza ء now follows its carrier, like the alif carriers already did. 1394 code points.
- Repository layout follows open font project conventions: `sources/`, `fonts/{otf,ttf,webfonts}`,
  `OFL.txt` with `LICENSE` pointing at it, generated output in `build/`.
- Documentation is English throughout and cites its sources rather than storing them: the
  third-party charts, the Unicode proposal, photographs of unknown provenance and the RNIB font were
  removed from the working tree, with what they establish kept as description and measurement.

### Research — eleven sources read in full

Twelve historical and modern sources were obtained and read, and the catalogue changed where they
disagreed with it. Nothing they establish changed a glyph, a rule or a test: the 1927 comparison
stays at zero mismatches.

- **The numeral history is dated.** *The Moon System* (Regency Press, 1962) names three systems:
  star numerals adopted 1847, Arabic figures adopted 1880, and in 1937 "a numeral sign, which is an
  inverted TH character". The catalogue had the first as "Even/Odd numerals, 1877–1927", did not
  have the second at all, and had no date for the third. The eight `ss01` shapes were compared with
  the 1962 plate and match it ([#22](https://github.com/martonpaulo/moon-uniform/issues/22); the Arabic set is [#23](https://github.com/martonpaulo/moon-uniform/issues/23)).
- **The eight base signs have names.** Sharp angle, Half circle, Rounded hook, Right angle, Line,
  and the three pairs N Z, O H, P Q. H is not unique: it is the small circle ([#24](https://github.com/martonpaulo/moon-uniform/issues/24)).
- **Moon's own alphabet sheet is a source.** It states boustrophedon and the guide brackets, the
  suffix rule, the full stop and short stop, and that the initials of Lord, God, Jesus and Christ
  stood for those names — which §15.5 had recorded as a lead ([#25](https://github.com/martonpaulo/moon-uniform/issues/25)).
- **A Moon adaptation outside the 1877 plate.** William Campbell's Revised Moon type for romanised
  Taiwanese, 1888: fewer letters, seven tone marks, redrawn shapes, Arabic figures, and no
  boustrophedon, a century before the RNIB dropped it ([#26](https://github.com/martonpaulo/moon-uniform/issues/26)).
- **Moon has attested production sizes.** 8 × 8 mm (RNIB 2008) and about point 28 for dotted Moon
  (VICTAR 2003). `make specimen` now prints 8 mm first ([#27](https://github.com/martonpaulo/moon-uniform/issues/27)).
- **Dotted Moon has published reader evidence.** The 5 × 5 matrix is attested, not chosen; no
  measured difference from lined Moon; the characters teachers doubted were A K V X, then O H, then
  N Z; and two embosser vendors produce two different standards ([#28](https://github.com/martonpaulo/moon-uniform/issues/28)).
- **The Duxbury corrections are applied.** Grade 1 keeps limited contractions, capitals have an
  optional indicator, 22 × 21 is a Juliet example, and the seven candidate contractions are recorded
  as demo-mode candidates rather than repertoire ([#29](https://github.com/martonpaulo/moon-uniform/issues/29)).
- **Esperanto: a documented negative.** A complete-text search of the 334-page history of the blind
  Esperanto movement returns zero occurrences of "Moon" ([#21](https://github.com/martonpaulo/moon-uniform/issues/21)).

### Added
- [`docs/materials.md`](docs/materials.md): what the project still wants to read, what it has read
  with the link it was reached through, the negative results worth not repeating, and the sources
  only a person can fetch ([#30](https://github.com/martonpaulo/moon-uniform/issues/30)).
- A README banner drawn from the font's own outlines by `tools/banner.py`, and the ten wanted
  materials with who is likely to hold them.
- `make banner`, and 8 mm on the specimen sheets.


## 0.7 — 2026-09-05
- 100 % coverage of the fontvs.com language sets (Arabic, Czech, German, Greek, English, Spanish, French, Indonesian,
  Italian, Dutch, Polish, Portuguese, Russian, Turkish, Vietnamese): capital ẞ, ordinal indicators ª º, Persian/Urdu
  letters and Arabic punctuation by Everson's shape rule, Greek letter symbols and polytonic Greek. 1401 code points.
- `tests/coverage_fontvs.py` reproduces the fontvs.com calculation from its own language data.

## 0.6 — 2026-09-04
- Character coverage completed for the fontvs.com language sets: print symbols mapped as documented extensions
  (− × ÷ ± ¼ ½ ¾ < | € ¥ ¢ ₫ ₺ © ® ™ @ § ¶ ° µ), 1130 code points.
- `NUMSIGN` no longer repeats the numeral sign after a currency letter or the solidus.
- Dot-matrix variant "Moon Uniform Dotty" (5×5) and Moon-9 style 3×3 braille encoding (`build_dotty.py`).
- Line breaking of composite glyphs verified in the browser; SOURCES.md, CONTRIBUTING.md, CHANGELOG.md.

## 0.5 — 2026-09-04
- Three static weights: Light (stroke 70), Regular (95), Bold (130); OTF, TTF (cu2qu + ttfautohint) and WOFF2.
- `ss05` Moonwriter forms, `ss06` H as the 1877 solid dot.
- Tools: `tools/boustrophedon.py` (historical page layout with guide brackets), `tools/specimen.py` (A4 tactile sheets).
- 1927 page compared with the embossed photograph; hinting compared; rendering verified in Safari.

## 0.4 — 2026-09-04
- All code and documentation in `font/` in English; SIL OFL 1.1; copyright holder set.
- Conjectured punctuation (quotation as two high dots `ss04`, solidus, equals), dotted letters for mathematics
  (U+1BEF0–1BEF9), guide brackets (U+1BEFC–1BEFF).
- Validation against *The Moon Magazine* (May 1927, p. 42): 179 words, 0 mismatches; new "1927 style" level
  (`clig`: the four 1927 suffixes; `calt`: RNIB suffixes, word signs, abbreviations); THE as a whole word in `liga`;
  suffix signs before plural s.
- Regression test (31 cases), fontbakery/ots clean, TTF output, OS/2 and head metadata fixed.

## 0.3 — 2026-09-04
- Stylistic sets `ss01` (old-style digits), `ss02` (StaffsMaths digits), `ss03` (H as a ring).
- Greek, Cyrillic, Armenian (12 attested letters) and Arabic mapped per Everson N4128 p. 3; letters with stroke.
- `locl` for Swedish; German umlauts; Everson's proposed block U+1BEA0… in the cmap.

## 0.2 — 2026-09-04
- OpenType features: `ccmp` (numeral sign, decimal point, quotes), `liga` (th/ch/wh, and), `calt` (Grade 2:
  abbreviations, suffixes, word sign + suffix, one-letter word signs); language systems.

## 0.1 — 2026-09-04
- First outlines from geometric primitives: 26 letters, and, the, numeral sign, CH, WH, punctuation.
