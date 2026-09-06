# Changelog — Moon Uniform

## Unreleased

Fixes for every finding of the independent audit of 0.7, a repository reorganised along the
conventions of open font projects, and documentation that cites its sources instead of storing them.

### Fixed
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
- `knowledge` composes as K + hyphen + LEDGE, the attested form, as a sourced table entry (F11).
- `tests/layout.py` and `tests/dot_matrix.py`: contracts for page layout and for distinctness in
  every reduced output.
- Continuous integration that builds from sources and fails when the committed fonts disagree.
- `AUTHORS.txt`, `CONTRIBUTORS.txt`, and `make build` beside `make test`.

### Changed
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
