<div align="center">

<img src="web/social-card.jpg" width="100%" alt="Moon Uniform: an open-source typeface for Moon type, the raised alphabet read by touch, with the word Moon and the letters A to Z set in it">

# Moon Uniform

Set and study Moon tactile text — an open font family that applies the historical contraction rules and cites the source of every sign.

[![Validate](https://github.com/martonpaulo/moon-uniform/actions/workflows/validate.yml/badge.svg)](https://github.com/martonpaulo/moon-uniform/actions/workflows/validate.yml) [![Deploy](https://github.com/martonpaulo/moon-uniform/actions/workflows/deploy.yml/badge.svg)](https://github.com/martonpaulo/moon-uniform/actions/workflows/deploy.yml) [![Release](https://github.com/martonpaulo/moon-uniform/actions/workflows/release.yml/badge.svg)](https://github.com/martonpaulo/moon-uniform/actions/workflows/release.yml)

[![Python 3.12](https://img.shields.io/badge/Python-3.12-1C5A49)](https://www.python.org/) [![fontTools 4.64](https://img.shields.io/badge/fontTools-4.64-1C5A49)](https://github.com/fonttools/fonttools) [![fontbakery 1.1](https://img.shields.io/badge/fontbakery-1.1-1C5A49)](https://github.com/fonttools/fontbakery)

</div>

An open font family and research toolkit for the **Moon tactile alphabet**. Moon is the raised
alphabet William Moon published in 1845, for people who lose their sight later in life and find
braille hard to learn. This font draws the script, applies the historical short-form rules to
ordinary English, and names a source for every sign it contains.

Until now, setting Moon meant choosing between a **1998 free font that knows nothing about short
forms**, and **commercial transcription software made for embossing machines**. This is a third
option: a font that carries the rules, together with the research that says where each rule came
from.

---

<br />

## 🌱 Quick Start

There is no public release yet. Version 0.7 is a pre-release: the shapes and the rules are settled,
but nobody has read the font by touch, and that test comes first. Until then, build it yourself:

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
make all
```

That builds every binary into [`fonts/`](fonts/) and runs the whole test suite. Install
`fonts/otf/MoonUniform-Regular.otf` for reading on screen, or `MoonUniform-Bold.otf` for embossing,
and type ordinary English. On the web:

```html
<style>
  @font-face { font-family: "Moon Uniform"; src: url("MoonUniform-Regular.woff2") format("woff2"); }
  .moon { font-family: "Moon Uniform"; }
  .moon-grade1 { font-feature-settings: "calt" 0, "clig" 0; }
</style>
<p class="moon" lang="en">the thing that counts is heather</p>
```

> [!IMPORTANT]
> Mark the text as English. The short forms are registered under the `latn/ENG` language system, so
> an unmarked or differently marked run keeps its letters and shortens nothing.

<br />

## 🛠 Commands

`make` is the only interface. It uses `.venv/bin/python` when that exists and `python3` otherwise;
override with `make PY=/path/to/python`. Requirements: Python 3.11+, and `rsvg-convert` (librsvg)
for the PNG and PDF proofs.

Three commands cover normal work:

- **`make build`** — the feature file, three weights in OTF, TTF and WOFF2, and the Dotty variant.
  Run it after changing anything in `sources/`.
- **`make test`** — regression, the 1927 page, layout, dot-matrix and metadata contracts. Run it
  before every commit.
- **`make all`** — both, which is what to run when you are not sure.

To look at the result:

- **`make site`** builds the specimen site into `build/site/index.html`, with its sitemap and
  `robots.txt`.
- **`make proof`** writes the feature proof sheet, shaped with HarfBuzz, to `build/`.
- **`make specimen`** writes printable A4 tactile sheets at 8, 12, 16 and 20 mm. 8 mm is the size
  RNIB states Moon is produced at; the rest are larger for comparison.
- **`make boustrophedon`** sets the 1927 page in the historical alternating layout.
- **`make banner`** redraws `docs/figures/banner.png`, the name over the alphabet, from the current
  build. **`make social-card`** renders the card at the top of this README.

Before a release, run `make coverage` to confirm that every target language still reaches full
character coverage, and check the binaries:

```bash
fontbakery check-universal fonts/ttf/*.ttf
fontbakery check-universal --exclude-checkid=opentype/monospace fonts/otf/MoonUniform-*.otf
fontbakery check-universal --exclude-checkid=opentype/monospace fonts/otf/MoonUniformDotty-*.otf
for f in fonts/otf/*.otf fonts/ttf/*.ttf fonts/webfonts/*.woff2; do python -m ots "$f"; done
```

Two things about those commands. fontbakery treats every file in one run as one family, so Moon
Uniform and Moon Uniform Dotty are checked separately; run together, their deliberate differences
are reported as faults. And `ots` takes one file per run, which is why it is a loop: given several
files it checks the first and ignores the rest.

`opentype/monospace` is left out of the CFF runs because it crashes on them
([fontbakery issue 4829](https://github.com/fonttools/fontbakery/issues/4829)). The TrueType run
covers the same ground.

Continuous integration runs all of it, and fails when the committed fonts no longer match the
sources.

<br />

## 🔐 Secrets and variables

This repository holds no credentials, and a local build reads none: `make all` runs entirely
offline. Four variables exist, and all four are optional.

| Variable | Where | What it does |
| :--- | :--- | :--- |
| `PY` | `make PY=/path/to/python` | Overrides the interpreter. Defaults to `.venv/bin/python` when it exists, `python3` otherwise |
| `SOURCE_DATE_EPOCH` | Environment, at build time | Fixes the timestamp written into the binaries, so a rebuild is byte-identical. Defaults to a fixed epoch |
| `REPOSITORY_VISIBILITY` | Set by the Deploy workflow | Whether the specimen site may link into this repository, decided at build time instead of by the reader's browser |
| `LATEST_RELEASE_URL` | Set by the Deploy workflow | The release the site offers for download, or empty when there is none |

The workflows use no repository secrets. Pages and Release authenticate with the built-in
`GITHUB_TOKEN` (`github.token`), which GitHub provides to the run; nothing has to be configured for
them to work.

---

<br />

## What it does

- **Sets Moon from plain English.** Type `the thing that counts`; the font produces the shortened
  Moon a reader expects, through OpenType features. Nothing is transliterated by hand.
- **Offers the levels Moon actually used.** Grade 2 by default, the level *The Moon Magazine*
  printed in 1927, Grade 1, and full spelling — each a switch, not a separate font.
- **Reproduces a documented historical page exactly.** Page 42 of the May 1927 magazine, as
  transcribed by Michael Everson, comes out with zero mismatches over its 179 words. That comparison
  runs on every build.
- **Keeps the historical variants.** Old-style and StaffsMaths digits, the 1877 letter shapes, and
  the forms traced on a Possum Moonwriter, all as switchable alternates.
- **Covers the adaptations Moon had.** Greek, Cyrillic, Armenian and Arabic, with what is attested
  kept apart from what is a guess.
- **Produces what a transcriber needs.** Three weights, a dot-matrix variant for braille embossers,
  a braille transport encoding, printable specimen sheets for swell paper, and a page composer for
  the historical alternating-line layout.

<br />

## Changing something

| I want to… | Do this |
| :--- | :--- |
| Change the version, the names, the contact or the licence | Edit [`metadata.json`](metadata.json). It is the only file that holds them |
| Add a short form | A row in [`sources/tables.py`](sources/tables.py), a case in [`tests/regression.py`](tests/regression.py), then `make all` |
| Change a glyph | The primitives in [`sources/build_moon.py`](sources/build_moon.py) |
| Change the OpenType rules | [`sources/gen_fea.py`](sources/gen_fea.py) — `sources/moon.fea` is generated from it |
| Change the site | The Jinja templates in [`web/`](web/), then `make site` |

> [!WARNING]
> `fonts/` and `sources/moon.fea` are build output. Editing them by hand is undone by the next
> build, and CI fails when they stop matching the sources.

<br />

## Repository layout

Laid out the way font projects are, so anyone who has seen one knows where to look.

| Path | What is in it |
| :--- | :--- |
| [`metadata.json`](metadata.json) | Every fact the project states about itself |
| [`sources/`](sources/) | Glyph generator, data tables, feature generator, metadata loader, generated `moon.fea` |
| [`fonts/otf/`](fonts/otf/), [`fonts/ttf/`](fonts/ttf/), [`fonts/webfonts/`](fonts/webfonts/) | The compiled fonts, one folder per format |
| [`tools/`](tools/) | Proof sheet, specimen sheets, page composer, site builder, font comparison |
| [`tests/`](tests/) | Regression, the 1927 comparison, layout, dot-matrix, metadata and coverage |
| [`web/`](web/) | The specimen site's templates |
| [`docs/`](docs/) | Catalogue, product definition, font manual, sources, figures |
| `build/` | Generated proofs, sheets and the assembled site; never committed |

Unusually for a font project, `sources/` holds Python rather than Glyphs or UFO files: every outline
is generated from primitives, which keeps the repertoire consistent and lets stroke weight be a
parameter. So `gftools builder` does not apply here; `make build` is the one-command build.

<br />

## Documentation

| Document | What it answers |
| :--- | :--- |
| [`docs/catalogue.md`](docs/catalogue.md) | Every sign, its shape, its meaning, its source, and how source contradictions were settled |
| [`docs/font-reference.md`](docs/font-reference.md) | Key map, features, levels, coverage, extensions, limitations |
| [`docs/product.md`](docs/product.md) | What this project is, who it is for, and what it will never do |
| [`docs/sources.md`](docs/sources.md) | Every source consulted: what it is, when it was read, what it establishes, where to obtain it |
| [`docs/duxbury-inspection.md`](docs/duxbury-inspection.md) | Complete Duxbury Moon research: evidence, binary candidates, limitations, proposed improvements and context for the next agent |
| [`docs/duxbury-mac-inspection.md`](docs/duxbury-mac-inspection.md) | Mac runtime research: grade differences, demo observations, transport compatibility, crash evidence and proposed next steps |
| [`docs/materials.md`](docs/materials.md) | What the project still wants to read, what it has read, and where each thing is |
| [`docs/publishing.md`](docs/publishing.md) | What has to be true before this font is published anywhere, and what Google Fonts would additionally require |
| [`docs/research/material-priorities.md`](docs/research/material-priorities.md) | Received source-acquisition priorities and historical leads; archived snapshot, with claims not independently revalidated |
| [`CHANGELOG.md`](CHANGELOG.md), [`FONTLOG.txt`](FONTLOG.txt) | What changed, in the project's own format and in the SIL one |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | How to add short forms, glyphs and languages |

<br />

## Wanted

Moon's rules were written down in places this project has not been able to read yet. These ten
would change the most, and every one of them exists — the blocker is access, not doubt. If you hold
a copy, or work at one of these institutions, [get in touch](mailto:info@martonpaulo.com).

<!-- wanted:begin -->

| Want | What | Who is likely to hold it | What it would settle |
| :--- | :--- | :--- | :--- |
| ●●●● | RNIB, Moon Transcribers Instruction Manual, April 1996 | RNIB Research Library, RNIB Archive | The normative Grade 2 rules, the complete exception list, and §3.4 — the capital indicator's shape |
| ●●●○ | The Moon System, Regency Press, Brighton, 1962 — complete | RNIB; no copy located. Two pages survive as photographs in Fulas 2021, p. 230 | It already settled the numeral history and the eight base signs from two pages. The rest is likely to settle as much again |
| ●●●○ | Moon, A Simplified Alphabet for the use of the Blind — an original sheet | Library Company of Philadelphia; one photograph in Fulas 2021, p. 218 | Moon's own instructions at full resolution: the classified alphabet, the star numerals, and whether other editions of the sheet differ |
| ●●●○ | Armenian Moon: Psalms 34 and 86; John, chap. 3; Primer — and Armeno-Turkish Matthew (2 vols) | No copy located. Listed in Rutherfurd 1898, Appendix D. Two archives hold the right kind of material: the Bible Society archive at Cambridge — Moon published his foreign list with the BFBS, and its manuscripts run to some 500 items in about 180 languages — and the ABCFM archives at Harvard, because John 3 was circulating in Anatolia by January 1865 through Dr Riggs, an American Board missionary | The 26 Armenian letters Everson leaves blank |
| ●●●○ | Portuguese John, chap. 3 | No copy located. Listed in the same two catalogues; c. 1850–1873. The Bible Society archive at Cambridge is the same route as item 4, and the likelier of the two for a Portuguese scripture portion | Whether Portuguese Moon marked accents, and whether it contracted anything |
| ●●●○ | Cryer, Home & Wilkins, User Requirements for Moon, RNIB, 2011 | RNIB. Known only from a later citation; request it with item 1 | What teachers and specialists said Moon readers actually need |
| ●●●○ | The Moon Magazine, vol. 86 no. 5, May 1927 — the complete issue | RNIB Archive, British Library, Perkins — and US libraries received it monthly into the 1940s | Many pages of running text instead of one, to test the contraction rules against |
| ●●●○ | Clean Duxbury English/Moon output, outside demo mode | Any licensed user, or Duxbury Systems; the corpus to run is in duxbury-mac-inspection.md | Whether seven candidate contractions found in its tables are real rules |
| ●●○○ | Possum Moon-Writer User's Handbook (draft, with tactile graphics) | The Dot Experience, formerly the APH Museum, accession 1992.359. A Perkins Archive photograph shows the machine | Whether the ss05 letterforms and their stroke order are right |
| ●●○○ | Campbell, The Gospel of Matthew Adapted for Blind Readers on the Island of Formosa, 1888 | University of Glasgow Special Collections; one page is reproduced in Chiu 2023 | The complete Revised Moon alphabet and its seven tone marks |

●●●● foundational · ●●●○ very high · ●●○○ high. The full queue, what has already been read, and which searches came back empty are in [`docs/materials.md`](docs/materials.md).

<!-- wanted:end -->

---

<br />

## Limitations

- **Not a certified transcription.** The complete RNIB Grade 2 has exceptions no font can express.
  For official transcription, use dedicated software. What this font does is documented, tested and
  bounded; what it does not do is listed in the font manual.
- **Character coverage is not language support.** The coverage check counts code points in the
  cmap. It does not measure preserved distinctions: Vietnamese tone marks, for example, fall back to
  the base letter, which is a lossy decision rather than full support.
- **Not validated by touch.** Stroke weights and cell sizes are typographic decisions until a Moon
  reader tests them on paper. Braille norms are not Moon norms.
- **Moon is not in Unicode.** The 2011 proposal was never approved, so exchanging text relies on
  Latin plus this font. The proposed code points are mapped for compatibility, not as an encoding to
  store text in.
- **Rendering varies by browser.** Chrome (HarfBuzz) and Safari (CoreText) are verified; Windows and
  DirectWrite are not. The specimen site avoids the question by drawing every fixed specimen at
  build time, and its browser-check page measures what a given browser actually does.

<br />

## License and attribution

The fonts and the build sources are under the [SIL Open Font License 1.1](OFL.txt), with the
reserved font name "Moon Uniform". The documentation and the research catalogue are under
[CC BY 4.0](documentation-license-CC-BY-4.0.txt). Authorship is recorded in
[`AUTHORS.txt`](AUTHORS.txt) and [`CONTRIBUTORS.txt`](CONTRIBUTORS.txt).

This repository stores no third-party material. The charts, proposals, photographs and fonts behind
the research are cited in [`docs/sources.md`](docs/sources.md) at the places they can be obtained,
and what they establish lives here as description and measurement, not as copies.

Moon Uniform is an independent project. It is not affiliated with the RNIB, with Moon Literacy, or
with any organisation that publishes in Moon.
