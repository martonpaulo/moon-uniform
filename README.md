<!-- header:start: written by readme_header.py from product.json; never edit by hand -->

<div align="center">

<a href="https://moonuniform.martonpaulo.com/"><img src="site/social-card.jpg" width="100%" alt="Moon Uniform on a green card: the words The alphabet you read by touch, beside rows of raised Moon letters with the word Moon in white."></a>

# Moon Uniform

Free font for Moon type, the raised alphabet read with a fingertip. Type English and get Moon with RNIB Grade 2 short forms, every sign traced to its source.

<a href="https://github.com/martonpaulo/moon-uniform/releases/latest"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/header/download-the-fonts-dark.svg"><img src="docs/readme/header/download-the-fonts-light.svg" height="66" align="middle" alt="Download the Fonts"></picture></a> &nbsp; <a href="https://moonuniform.martonpaulo.com/"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/header/website-dark.svg"><img src="docs/readme/header/website-light.svg" height="56" align="middle" alt="Visit the Website"></picture></a>

<a href="https://github.com/martonpaulo/moon-uniform/releases"><img src="https://img.shields.io/github/v/release/martonpaulo/moon-uniform?label=version&amp;style=flat&amp;labelColor=30363d&amp;color=1c5a49" height="20" alt="version"></a>
<a href="https://github.com/martonpaulo/moon-uniform/releases"><img src="https://img.shields.io/github/release-date/martonpaulo/moon-uniform?label=released&amp;style=flat&amp;labelColor=30363d&amp;color=1c5a49" height="20" alt="released"></a>
<a href="https://github.com/martonpaulo/moon-uniform/releases"><img src="https://img.shields.io/badge/format-OTF%2C%20TTF%2C%20WOFF2-1c5a49?style=flat&amp;labelColor=30363d" height="20" alt="format OTF, TTF, WOFF2"></a>

<a href="https://github.com/martonpaulo/moon-uniform/actions/workflows/validate.yml"><img src="https://img.shields.io/github/actions/workflow/status/martonpaulo/moon-uniform/validate.yml?branch=main&amp;style=flat&amp;labelColor=30363d&amp;label=validate" height="20" alt="validate"></a>
<a href="https://github.com/martonpaulo/moon-uniform/actions/workflows/deploy.yml"><img src="https://img.shields.io/github/actions/workflow/status/martonpaulo/moon-uniform/deploy.yml?branch=main&amp;style=flat&amp;labelColor=30363d&amp;label=deploy" height="20" alt="deploy"></a>

</div>

<!-- header:end -->

An open font family and research toolkit for the **Moon tactile alphabet**. Moon is the raised
alphabet William Moon published in 1845, for people who lose their sight later in life and find
braille hard to learn. This font draws the script, applies the historical short-form rules to
ordinary English, and names a source for every sign it contains.

Until now, setting Moon meant choosing between a **1998 freeware font that knows nothing about short
forms**, and **commercial transcription software made for embossing machines**. This is a third
option: a font that carries the rules, together with the research that says where each rule came
from.

---

<br />

## 🌱 Quick Start
Python 3.11+, plus `rsvg-convert` (librsvg) for the PNG and PDF proofs and the site's pictures.

```bash
git clone https://github.com/martonpaulo/moon-uniform.git
cd moon-uniform
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
python3 -m venv .venv-gftools && .venv-gftools/bin/pip install -r requirements-gftools.txt
make all
```

Install `fonts/otf/MoonUniform-Regular.otf` for reading on screen, or `MoonUniform-Bold.otf` for
embossing, and type ordinary English.

> [!IMPORTANT]
> Mark the text as English. The short forms are registered under the `latn/ENG` language system, so
> an unmarked or differently marked run keeps its letters and shortens nothing.

<br />

## 🛠 Commands

| Command | What it does |
| :--- | :--- |
| `make validate` | Runs the full gate continuous integration runs: rebuilds and compares the committed fonts and generated files, runs the test suite, the fontbakery and OTS checks, and builds the proofs, specimens and site |
| `make all` | Builds and tests: builds every binary into `fonts/`, then the whole test suite |
| `make build` | Builds the feature file, the UFO and designspace sources, then three weights in OTF, TTF and WOFF2 with `gftools builder sources/config.yaml`, the way Google Fonts builds, and the braille transport table. Run it after changing anything in `sources/` |
| `make test` | Runs the regression, 1927-page, layout, braille transport, metadata, Google Fonts file, wanted-list, SEO and repository-link contracts |
| `make coverage` | Confirms that every target language still reaches full character coverage. Run it before a release |
| `make site` | Assembles the specimen site into `build/site/`, with its sitemap and `robots.txt` |
| `make specimens` | Checks in Chromium and WebKit that each page shows its specimens as live text, and as drawings where the browser does not apply the rules; needs Node and Playwright |
| `make overflow` | Checks in Chromium and WebKit that no page scrolls sideways at phone widths, 320 to 390 px; needs Node and Playwright |
| `make proof` | Writes the feature proof sheet, shaped with HarfBuzz, to `build/` |
| `make specimen` | Writes printable A4 tactile sheets at 8, 12, 16 and 20 mm; 8 mm is the size RNIB states Moon is produced at |
| `make boustrophedon` | Sets the 1927 page in the historical alternating layout |
| `make article` | Redraws the Google Fonts article's images and the request's picture in `documentation/` from the current build |
| `make banner` | Redraws `docs/figures/banner.png`, the name over the alphabet, from the current build |
| `make social-card` | Renders `site/social-card.jpg`, the card a shared link shows; needs Playwright and ImageMagick |
| `make wanted` | Rewrites this README's copy of the wanted list from `docs/materials.md` |
| `make features`, `make ufos`, `make fonts`, `make transport` | Build one stage of `make build` on its own |
| `make clean` | Deletes `build/`, with the generated proofs, sheets and assembled site, and the Python caches |
| `fontbakery check-universal fonts/ttf/MoonUniform-*.ttf` | Checks the TrueType binaries before a release |
| `fontbakery check-universal --exclude-checkid=opentype/monospace fonts/otf/MoonUniform-*.otf` | Checks the CFF binaries; `opentype/monospace` crashes on CFF ([fontbakery issue 4829](https://github.com/fonttools/fontbakery/issues/4829)) and the TrueType run covers the same ground |
| `make font-checks` | Runs fontbakery's `googlefonts` profile on the family staged for Google Fonts, the `universal` profile once per format as above, and OTS over every binary, one file per run |
| `python -m ots fonts/otf/MoonUniform-Regular.otf` | Sanitises one binary per run, so loop over the files rather than passing several |

`make` uses `.venv/bin/python` when it exists and `python3` otherwise, and continuous integration runs `make validate`, failing when the committed fonts no longer match the sources.

<br />

## 🔐 Secrets and variables
This repository holds no credentials, a local build reads none, and the workflows authenticate with the built-in `GITHUB_TOKEN` that GitHub provides to the run.

| Name | Where | What for |
| :--- | :--- | :--- |
| `PY` | `make PY=/path/to/python` | Optional. Overrides the interpreter, which defaults to `.venv/bin/python` when it exists and `python3` otherwise |
| `GFTOOLS_ENV` | `make GFTOOLS_ENV=/path/to/env` | Optional. The environment whose `bin/` holds `gftools`, defaults to `.venv-gftools` |
| `SOURCE_DATE_EPOCH` | Environment, at build time | Optional. Fixes the timestamp written into the binaries, so a rebuild is byte-identical. Defaults to a fixed epoch |
| `REPOSITORY_VISIBILITY` | Set by the Deploy workflow | Optional. Whether the specimen site may link into this repository, decided at build time instead of by the reader's browser |
| `LATEST_RELEASE_URL` | Set by the Deploy workflow | Optional. The release the site offers for download, or empty when there is none |

---

<br />

## What it does

- **Sets Moon from plain English.** Type `the thing that counts`, and the font produces the shortened
  Moon a reader expects, through OpenType features. Nothing is transliterated by hand.
- **Offers the levels Moon actually used.** Grade 2 by default, the level *The Moon Magazine*
  printed in 1927, Grade 1, and full spelling — each a switch, not a separate font.
- **Reproduces a documented historical page exactly.** Page 42 of the May 1927 magazine, as
  transcribed by Michael Everson, comes out with zero mismatches over its 179 words. That comparison
  runs on every build.
- **Keeps the historical variants.** Old-style and StaffsMaths digits, the 1877 letter shapes, and
  the forms traced on a Possum Moonwriter, from its handbook, all as switchable alternates.
- **Covers the adaptations Moon had.** Greek, Cyrillic, Armenian and Arabic, with what is attested
  kept apart from what is a guess.
- **Produces what a transcriber needs.** Three weights, a braille transport encoding and
  printable specimen sheets for swell paper. A page
  composer for the historical alternating-line layout.

On the web, load the WOFF2 and switch levels with feature settings:

```html
<style>
  @font-face { font-family: "Moon Uniform"; src: url("MoonUniform-Regular.woff2") format("woff2"); }
  .moon { font-family: "Moon Uniform"; }
  .moon-grade1 { font-feature-settings: "calt" 0, "clig" 0; }
</style>
<p class="moon" lang="en">the thing that counts is heather</p>
```

<br />

## Changing something

| I want to… | Do this |
| :--- | :--- |
| Change the version, the names, the contact or the licence | Edit [`metadata.json`](metadata.json). It is the only file that holds them |
| Add a short form | A row in [`sources/tables.py`](sources/tables.py), a case in [`tests/regression.py`](tests/regression.py), then `make all` |
| Change a glyph | The primitives in [`sources/build_moon.py`](sources/build_moon.py) |
| Change the OpenType rules | [`sources/gen_fea.py`](sources/gen_fea.py) — `sources/moon.fea` is generated from it |
| Change the site | The Jinja templates in [`site/`](site/), then `make site` |

> [!WARNING]
> `fonts/` and `sources/moon.fea` are build output. Editing them by hand is undone by the next
> build, and CI fails when they stop matching the sources.

<br />

## Repository layout

Laid out the way font projects are, so anyone who has seen one knows where to look.

| Path | What is in it |
| :--- | :--- |
| [`metadata.json`](metadata.json) | Every fact the project states about itself |
| [`sources/`](sources/) | Glyph generator, data tables, feature generator, metadata loader, generated `moon.fea`, the generated UFO and designspace sources and the `gftools` recipe |
| [`fonts/otf/`](fonts/otf/), [`fonts/ttf/`](fonts/ttf/), [`fonts/webfonts/`](fonts/webfonts/) | The compiled fonts, one folder per format |
| [`tools/`](tools/) | Proof sheet, specimen sheets, page composer, site builder, font comparison |
| [`tests/`](tests/) | Regression, the 1927 comparison, layout, braille transport, metadata and coverage |
| [`site/`](site/) | The specimen site's templates |
| [`docs/`](docs/) | Catalogue, product definition, font manual, sources, figures |
| [`documentation/`](documentation/) | The Google Fonts article, its images and their licence |
| `build/` | Generated proofs, sheets and the assembled site; never committed |

Unusually for a font project, the true source in `sources/` is Python rather than Glyphs or UFO files.
Every outline is generated from primitives, which keeps the repertoire consistent and lets stroke
weight be a parameter. `make build` is the one-command build. The Python writes one UFO per font and
a designspace, and `gftools builder sources/config.yaml` builds every file in `fonts/` from them. That
is the build Google Fonts runs, so the repository holds the same files Google Fonts receives. The UFOs
are generated, never edited by hand.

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
a copy, or work at one of these institutions, [get in touch](mailto:info+moonuniform@martonpaulo.com).

<!-- wanted:begin -->

| Want | What | Who is likely to hold it | What it would settle |
| :--- | :--- | :--- | :--- |
| ●●●● | RNIB, Moon Transcribers Instruction Manual, April 1996 | RNIB Research Library, RNIB Archive. Asked 2026-11-30 and 2026-12-01: RNIB Heritage Services offers no service for now, and the Perkins Hayes Research Library does not hold it. A request to Duxbury Systems, whose Moon table cites it, was drafted on 2026-12-02; the Library of Congress NLS is the last lead. Search closed 2026-12-02 with no copy: the contraction rules stand on the secondary sources, and a copy that arrives reopens its issue | The normative Grade 2 rules, the complete exception list, and §3.4, the shape of the capital indicator |
| ●●●○ | The Moon System, Regency Press, Brighton, 1962, complete | RNIB; no copy located. Two pages survive as photographs in Fulas 2021, p. 230 | It already settled the numeral history and the eight base signs from two pages. The rest is likely to settle as much again |
| ●●●○ | Moon, A Simplified Alphabet for the use of the Blind, an original sheet | Library Company of Philadelphia; one photograph in Fulas 2021, p. 218 | Moon's own instructions at full resolution: the classified alphabet, the star numerals, and whether other editions of the sheet differ |
| ●●●○ | Armenian Moon: Psalms 34 and 86; John, chap. 3; Primer; and Armeno-Turkish Matthew (2 vols) | No copy located. Listed in Rutherfurd 1898, Appendix D. Two archives hold the right kind of material: the Bible Society archive at Cambridge, because Moon published his foreign list with the BFBS and its manuscripts run to some 500 items in about 180 languages; and the ABCFM archives at Harvard, because John 3 was circulating in Anatolia by January 1865 through Dr Riggs, an American Board missionary. Searched 2026-11-29: HOLLIS for Archival Discovery has no Moon, embossed-Armenian or Armeno-Turkish title, but the ABCFM archives keep a subject file, Education of the blind and deaf (ABC 85.9, Box 1154, Houghton Library, open for research, not digitised), the one place there that could hold a copy or a letter about one. Asked 2026-12-01: Houghton Library registered a request for a scan of that folder (ticket 19673162) and answers within about four weeks. Search closed 2026-12-02 with no copy: the 26 letters stay unmapped, and a reply that holds Armenian Moon reopens its issue. Cambridge ArchiveSearch refuses automated browsers, and the Wellcome catalogue holds no Armenian Moon item | The 26 Armenian letters Everson leaves blank |
| ●●●○ | Portuguese John, chap. 3 | No copy located. Listed in the same two catalogues; c. 1850–1873. Searched online 2026-12-01 and not found in: Cambridge ArchiveSearch (the BFBS archive), the Cambridge library catalogue that holds the Bible Society Library's printed books, the Wellcome Collection, the British Library and the Biblioteca Nacional de Portugal. Each search is in the negative results below. The Bible Society Library holds only four Moon titles, all English. An enquiry went to the Bible Society Library at Cambridge on 2026-12-01, by email to its manuscripts address, asking for a copy or related correspondence and for page photographs; no reply. WorldCat, searched 2026-12-02, holds no Portuguese Moon item (see the negative results). Search closed 2026-12-02 with no copy; RNIB, whose historic Moon holdings have no public catalogue, is the last lead, and a reply that holds a copy reopens its issue | Whether Portuguese Moon marked accents, and whether it contracted anything |
| ●●●○ | Cryer, Home & Wilkins, User Requirements for Moon, RNIB, 2011 | RNIB. Known only from a later citation; request it with item 1 | What teachers and specialists said Moon readers actually need |
| ●●●○ | The Moon Magazine, vol. 86 no. 5, May 1927, the complete issue | RNIB Archive, British Library, Perkins; and US libraries received it monthly into the 1940s | Many pages of running text instead of one, to test the contraction rules against |
| ●●●○ | Clean Duxbury English/Moon output, outside demo mode | Any licensed user, or Duxbury Systems; the corpus to run is in duxbury-mac-inspection.md | Whether seven candidate contractions found in its tables are real rules |
| ●●○○ | Possum Moon-Writer User's Handbook (draft, with tactile graphics) | The Dot Experience, the museum of the American Printing House for the Blind (APH), accession 1992.359. A Perkins Archive photograph shows the machine. Obtained 2026-12-08, courtesy of The Dot Experience at the American Printing House for the Blind, and read: the ss05 forms now follow it | Settled: the ss05 letterforms and their stroke order follow the handbook |
| ●●○○ | Campbell, The Gospel of Matthew Adapted for Blind Readers on the Island of Formosa, 1888 | University of Glasgow Special Collections; one page is reproduced in Chiu 2023 | The complete Revised Moon alphabet and its seven tone marks |

●●●● foundational, ●●●○ very high, ●●○○ high. The full queue, what has already been read, and which searches came back empty are in [`docs/materials.md`](docs/materials.md).

<!-- wanted:end -->

---

<br />

## Limitations

- **Released.** Version 2.0 is the current release, on the repository's Releases page:
  the shapes and the rules are settled and built from cited sources. The next step is a request to
  Google Fonts.
- **Not a certified transcription.** The complete RNIB Grade 2 has exceptions no font can express.
  For official transcription, use dedicated software. What this font does is documented, tested and
  bounded. What it does not do is listed in the font manual.
- **Code point coverage is not language support.** The coverage check counts code points in the
  cmap. It does not measure preserved distinctions. Vietnamese tone marks, for example, fall back to
  the base letter, which is a lossy decision rather than full support.
- **Not validated by touch.** Stroke weights and cell sizes are typographic decisions. No Moon
  reader has tested them on paper, and no such test is planned. Braille norms are not Moon norms.
- **Not validated in relief.** No embossed print, swell-paper sheet or other raised output of the
  fonts or the specimen sheets has been made and checked.
- **Not validated on Windows.** The fonts have been checked on macOS only. No Windows application,
  browser or DirectWrite rendering has been tested.
- **Moon is not in Unicode.** The 2011 proposal was never approved, so exchanging text relies on
  Latin plus this font. The font does not map the proposal's code points, U+1BEA0 to U+1BEFF.
- **Rendering varies by browser.** Chrome (HarfBuzz) and Safari (CoreText) are verified on macOS. The specimen site sets its specimens as live text. Wherever the browser does
  not apply the rules, it falls back to images made at build time. Its browser-check page measures
  what a given browser actually does.

<br />

## License and attribution

[SIL Open Font License 1.1](OFL.txt). Copyright 2026 The Moon Uniform Project Authors (https://github.com/martonpaulo/moon-uniform).

The documentation and the research catalogue are under [CC BY 4.0](documentation-license-CC-BY-4.0.txt).
The images in `documentation/` are under [CC BY-SA 4.0](documentation/article/image-license.txt), as Google Fonts asks.

Authorship is recorded in [`AUTHORS.txt`](AUTHORS.txt) and [`CONTRIBUTORS.txt`](CONTRIBUTORS.txt).

This repository stores no third-party material. The charts, proposals, photographs and fonts behind the research are cited in [`docs/sources.md`](docs/sources.md), at the places they can be obtained.

Moon Uniform is an independent project, not affiliated with the RNIB, with Moon Literacy, or with any organisation that publishes in Moon.
