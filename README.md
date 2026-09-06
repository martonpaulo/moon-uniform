# Moon Uniform

[![Build and check](https://github.com/martonpaulo/moon-uniform/actions/workflows/build.yml/badge.svg)](https://github.com/martonpaulo/moon-uniform/actions/workflows/build.yml)
[![Fonts: OFL 1.1](https://img.shields.io/badge/fonts-OFL%201.1-black)](OFL.txt)
[![Docs: CC BY 4.0](https://img.shields.io/badge/docs-CC%20BY%204.0-black)](documentation-license-CC-BY-4.0.txt)
[![Formats: OTF · TTF · WOFF2](https://img.shields.io/badge/formats-OTF%20%C2%B7%20TTF%20%C2%B7%20WOFF2-black)](fonts/)

An open font family and research toolkit for the **Moon tactile alphabet**, the embossed reading
system William Moon devised in 1845. The font draws the script, applies the historical contraction
rules to ordinary English, and cites the source of every sign it contains.

Moon is still read today, mostly by people who lost their sight late in life and find braille hard to
learn. Setting Moon text has meant choosing between a 1998 freeware font that knows nothing about
contractions and commercial transcription software aimed at embossers. This is the third option: a
font that carries the rules, plus the research that says where each rule comes from.

<br />

## I want to…

| Goal | Do this |
| :--- | :--- |
| Set some Moon right now | Install `fonts/otf/MoonUniform-Regular.otf` and type English |
| See what it produces | `make site`, then open `build/site/index.html` |
| See whether a browser applies the rules | `make site`, then open `build/site/browser-check.html` |
| Build every binary from source | `make build` |
| Prove nothing broke | `make test` |
| Look up a sign and its source | [`docs/catalogue.md`](docs/catalogue.md) |
| Look up a key, feature or level | [`docs/font-reference.md`](docs/font-reference.md) |
| Change the family name, version or contact | [`sources/metadata.py`](sources/metadata.py) — the only file that holds them |
| Add a contraction | A row in [`sources/tables.py`](sources/tables.py), a case in [`tests/regression.py`](tests/regression.py), then `make all` |

<br />

## What it does

- **Sets Moon from plain English.** Type `the thing that counts`; the font produces the contracted
  Moon a reader expects, through OpenType features. Nothing is transliterated by hand.
- **Offers the levels Moon actually used.** Grade 2 by default, the level *The Moon Magazine* printed
  in 1927, Grade 1, and fully spelled out — each a feature switch, not a separate font.
- **Reproduces a documented historical page exactly.** Page 42 of the May 1927 magazine, transcribed
  by Michael Everson, comes out with zero mismatches over its 179 words, as a test on every build.
- **Keeps the historical variants.** Old-style and StaffsMaths digits, the 1877 letter shapes, the
  forms traced on a Possum Moonwriter: all switchable alternates.
- **Covers the adaptations Moon had.** Greek, Cyrillic, Armenian and Arabic, with what is attested
  kept apart from what is conjectured.
- **Produces what a transcriber needs.** Three weights, a dot-matrix variant for braille embossers, a
  braille transport encoding, printable specimen sheets for swell paper, and a page composer for the
  historical boustrophedon layout.

<br />

## Quick start

Install a font from [`fonts/otf/`](fonts/otf/) — `MoonUniform-Regular.otf` for reading on screen,
`MoonUniform-Bold.otf` for embossing — and type ordinary English. On the web:

```html
<style>
  @font-face { font-family: "Moon Uniform"; src: url("MoonUniform-Regular.woff2") format("woff2"); }
  .moon { font-family: "Moon Uniform"; }
  .moon-grade1 { font-feature-settings: "calt" 0, "clig" 0; }
</style>
<p class="moon" lang="en">the thing that counts is heather</p>
```

> [!IMPORTANT]
> Mark the text as English. The contractions are registered under the `latn/ENG` language system, so
> an unmarked or differently marked run keeps its letters and contracts nothing.

<br />

## Building from source

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
make build
make test
```

`make` uses `.venv/bin/python` when that exists and `python3` otherwise; override with
`make PY=/path/to/python`. Requirements: Python 3.11+, and `rsvg-convert` (librsvg) for the PNG and
PDF proofs.

| Target | What it produces |
| :--- | :--- |
| `make build` | The feature file, three weights in OTF, TTF and WOFF2, and the Dotty variant |
| `make test` | Regression, the 1927 page, layout, dot-matrix and metadata contracts |
| `make all` | Both of the above |
| `make site` | The specimen site in `build/site/`, with every specimen shaped to SVG |
| `make proof` | The feature proof sheet |
| `make specimen` | Printable A4 tactile specimen sheets |
| `make boustrophedon` | The 1927 page composed in the historical layout |
| `make coverage` | Per-language character coverage (fetches language data) |

Continuous integration runs the same targets and fails if the committed fonts differ from a fresh
build.

<br />

## Repository layout

Laid out the way font projects are, so anyone who has seen one knows where to look.

| Path | What is in it |
| :--- | :--- |
| [`sources/`](sources/) | Font sources: glyph generator, data tables, feature generator, project metadata, generated `moon.fea` |
| [`fonts/otf/`](fonts/otf/), [`fonts/ttf/`](fonts/ttf/), [`fonts/webfonts/`](fonts/webfonts/) | The compiled fonts, one folder per format |
| [`tools/`](tools/) | Proof sheet, specimen sheets, boustrophedon composer, specimen-site assets |
| [`tests/`](tests/) | Regression suite, the 1927 comparison, layout, dot-matrix and metadata contracts |
| [`web/`](web/) | The specimen site's templates, built by `make site` |
| [`docs/`](docs/) | Catalogue, product definition, font reference, sources, figures |
| `build/` | Generated proofs, specimen sheets and the assembled site; never committed |

Unusually for a font project, `sources/` holds Python rather than Glyphs or UFO files: every outline
is generated from primitives, which is what keeps the repertoire consistent and lets stroke weight be
a parameter. The consequence is that `gftools builder` does not apply here; `make build` is the
one-command build.

<br />

## Documentation

| Document | What it answers |
| :--- | :--- |
| [`docs/catalogue.md`](docs/catalogue.md) | Every sign, its shape, its meaning, its source, and how source contradictions were resolved |
| [`docs/font-reference.md`](docs/font-reference.md) | Key map, features, levels, coverage, extensions, limitations |
| [`docs/product.md`](docs/product.md) | What this project is, who it is for, and what it will never do |
| [`docs/sources.md`](docs/sources.md) | Every source consulted: what it is, when it was accessed, what it establishes, where to obtain it |
| [`CHANGELOG.md`](CHANGELOG.md), [`FONTLOG.txt`](FONTLOG.txt) | What changed, in the project's own format and in the SIL one |

<br />

## Validation

```bash
make test
make coverage
.venv/bin/fontbakery check-universal fonts/ttf/*.ttf
.venv/bin/fontbakery check-universal --exclude-checkid=opentype/monospace fonts/otf/MoonUniform-*.otf
.venv/bin/fontbakery check-universal --exclude-checkid=opentype/monospace fonts/otf/MoonUniformDotty-*.otf
.venv/bin/python -m ots fonts/otf/*.otf fonts/ttf/*.ttf fonts/webfonts/*.woff2
```

One invocation per family: fontbakery treats every file in a run as one family, so checking Moon
Uniform and Moon Uniform Dotty together reports their deliberate differences as faults.

`check-universal` reports no failures on any binary. `opentype/monospace` is excluded from the CFF
runs because it crashes on them — [fontbakery issue 4829](https://github.com/fonttools/fontbakery/issues/4829),
a fault in the tool rather than in the font. The TrueType run covers the same check.

Rendering is verified in Chrome (HarfBuzz) and Safari (CoreText). Windows and DirectWrite are not
tested. The specimen site sidesteps the question: every fixed specimen on it is an outline shaped at
build time, so it shows what the rules produce regardless of what the reader's engine supports.

<br />

## Limitations

- **Not a certified transcription.** The complete RNIB Grade 2 has exceptions no font can express.
  For official transcription use dedicated software. What this font does is documented, tested and
  bounded; what it does not do is listed in the font reference.
- **Character coverage is not language support.** The coverage check counts code points in the cmap.
  It does not measure preserved distinctions: Vietnamese tone marks, for example, fall back to the
  base letter, which is a lossy transliteration decision rather than full support.
- **Not validated by touch.** Stroke weights and cell sizes are typographic decisions until a Moon
  reader tests them on paper. Braille norms are not Moon norms.
- **Moon is not in Unicode.** The 2011 proposal was never approved, so interchange relies on Latin
  text plus this font. The proposed code points are mapped for compatibility, not as an encoding to
  store text in.

<br />

## Licence

The fonts and the build sources are under the [SIL Open Font License 1.1](OFL.txt), with the reserved
font name "Moon Uniform". The documentation and the research catalogue are under
[CC BY 4.0](documentation-license-CC-BY-4.0.txt). Authorship is recorded in
[`AUTHORS.txt`](AUTHORS.txt) and [`CONTRIBUTORS.txt`](CONTRIBUTORS.txt).

This repository stores no third-party material. The charts, proposals, photographs and fonts behind
the research are cited in [`docs/sources.md`](docs/sources.md) at the places they can be obtained,
and what they establish lives here as description and measurement, not as copies.

Moon Uniform is an independent project. It is not affiliated with the RNIB, with Moon Literacy, or
with any organisation that publishes in Moon.
