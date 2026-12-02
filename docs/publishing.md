# What publishing this font requires

Publishing a typeface is not uploading a file. A font is a program that other people's documents
depend on, under a licence that binds whoever redistributes it, and once a version is out it cannot
be recalled from the machines that installed it. This is the list of everything that has to be true
before Moon Uniform is published anywhere, each item with the thing that proves it.

Nothing here authorises a release. [`../AGENTS.md`](../AGENTS.md) records that publication needs the
owner's explicit authorisation, and [`product.md`](product.md) records that this project does not
publish on its own initiative. This file exists so that when the decision is made, the conditions
are already known rather than discovered halfway through.

## Contents

- [1. The gate that comes before all the others](#1-the-gate-that-comes-before-all-the-others)
- [2. The repository can be made public](#2-the-repository-can-be-made-public)
- [3. The licence obligations are met](#3-the-licence-obligations-are-met)
- [4. The binaries are correct, and it is proved rather than assumed](#4-the-binaries-are-correct-and-it-is-proved-rather-than-assumed)
- [5. The version is the version everywhere](#5-the-version-is-the-version-everywhere)
- [6. What a release contains](#6-what-a-release-contains)
- [7. If the family is ever submitted to Google Fonts](#7-if-the-family-is-ever-submitted-to-google-fonts)
- [8. Things that are explicitly not required](#8-things-that-are-explicitly-not-required)

## 1. The gate that comes before all the others

**Nobody has read this font by touch.** Stroke weights and cell sizes are typographic decisions
until a Moon reader tests them on paper — see the tactile-evaluation issue. Version `1.0` waits on
that, and shipping a font for blind readers that no blind reader has touched would be the one
mistake this project cannot take back.

A pre-release may still be published, if it says plainly that it is one.

## 2. The repository can be made public

The fonts are public artefacts; the repository is a separate decision, and it has its own blocker.

- **The Git history was rewritten before publication** to drop third-party charts, the Unicode
  proposal and the RNIB font that were once in the tree. [`sources.md`](sources.md) records this.
- **Secret scanning and push protection are on** for the public repository, and the manual
  pre-publication check in the publishing conventions stays as well.
- **Workflows run on GitHub-hosted runners only**, since a public repository runs pull-request code.
- **The contact address must be the project's own**, `info@martonpaulo.com`, everywhere including
  commit authorship. `tests/metadata.py` proves the tree; the history has to be checked separately.
- **The specimen site learns the new visibility on its next deploy.** Whether its repository links
  are real or held back is decided when `.github/workflows/deploy.yml` builds it, and a change of
  visibility raises no event, so run `gh workflow run deploy.yml` after making the repository public.
  A published release needs nothing: the finished Release run starts that workflow itself.

## 3. The licence obligations are met

The fonts are under the **SIL Open Font License 1.1**, with no reserved font name: Google Fonts
admits none, and the owner chose that channel ([#54](https://github.com/martonpaulo/moon-uniform/issues/54)).
That choice carries obligations on whoever redistributes them, and this project is the first such
person.

| Obligation | Where it is met |
|---|---|
| The licence travels with the fonts | `OFL.txt` is copied into every release archive by `.github/workflows/release.yml` |
| The fonts are never sold on their own | A release publishes them free; the licence forbids selling the font by itself |
| A modified version is marked as modified | With no reserved font name, a modified copy may keep the name; `FONTLOG.txt` asks it to record its changes |
| Authorship is recorded | `AUTHORS.txt`, `CONTRIBUTORS.txt`, and the copyright line in every binary |
| Changes are logged | `FONTLOG.txt`, in SIL's own format, alongside `CHANGELOG.md` |

The documentation and the research catalogue are **CC BY 4.0**, a different licence with a different
obligation: attribution. Both files ship in the release archive so a reader has the terms for
whichever part they are using.

## 4. The binaries are correct, and it is proved rather than assumed

Every one of these already runs; the point is that a release must not skip them.

| Check | Command | What it catches |
|---|---|---|
| The sources still produce the committed fonts | `make build` then `tools/compare_fonts.py` | A binary edited by hand, or a build that drifted from its sources |
| Behaviour has not regressed | `make test` | A rule change that broke a contraction, the page layout, or the dot-matrix distinctions |
| The historical page still reproduces | `tests/compare_1927.py` | The rules stopped matching real Moon. Zero mismatches or it is not a release |
| The metadata agrees with itself | `tests/metadata.py` | The binaries, the documents and `metadata.json` disagreeing about the version, the names or the contact |
| The binaries are well formed | `fontbakery check-universal --error-code-on FAIL` | Name-table, metric and table faults that break a font in one application and not another |
| The binaries survive sanitisation | `python -m ots <font>` | Structures a browser's font sanitiser would reject, leaving the page with no font at all |

Five fontbakery checks warn deliberately, and each one is explained in
[`font-reference.md`](font-reference.md), which also says why the command names the TTFs and one
family at a time. A warning that is not on that list is not yet understood, and understanding it is
part of the release rather than after it.

## 5. The version is the version everywhere

`metadata.json` holds it. It reaches the `name` and `head` tables through
[`../sources/metadata.py`](../sources/metadata.py), and `tests/metadata.py` proves the binaries and
the repository files still agree with it. The release workflow refuses a tag that does not match it.

A release therefore is: bump `metadata.json`, write the `CHANGELOG.md` entry, rebuild every binary
from a clean tree, run the full validation, tag, push the tag. Not one of those steps is optional,
and the version never moves because a build ran.

## 6. What a release contains

`.github/workflows/release.yml` assembles it: the OTF, TTF and WOFF2 files for all three weights and
the Dotty variant, plus `OFL.txt`, `FONTLOG.txt`, `AUTHORS.txt`, `CONTRIBUTORS.txt`, the CC BY
licence, the README and the changelog. The fonts are unsigned, which is correct: fonts are data and
carry no code signature.

## 7. If the family is ever submitted to Google Fonts

Google Fonts is the largest way a free font reaches people, and it is a distribution channel with
its own admission requirements — not simply a place to upload a release. Its
[onboarding guide](https://googlefonts.github.io/gf-guide/onboarding.html) sets them out. Two of
them conflict with decisions this project has already made, which is the reason this section exists.

**The two conflicts, stated plainly:**

1. **No Reserved Font Name is permitted.** Google Fonts requires that "the Open Font License should
   not have any Reserved Font Names". Settled: the owner gave the reservation up for Google Fonts
   (D7 B in [#7](https://github.com/martonpaulo/moon-uniform/issues/7), 2026-11-29), accepting that
   a modified copy may now carry the name; `OFL.txt` reserves none since
   [#54](https://github.com/martonpaulo/moon-uniform/issues/54).
2. **The Latin glyph set requirement.** Google Fonts expects at least the "GF Latin Core" set. Moon
   Uniform maps those code points, but it draws **Moon** for them, not Latin letterforms. Whether a
   font that answers `A` with a Moon A satisfies a Latin-coverage requirement is a question for
   Google Fonts, and it should be asked before any work is done, not after.

The rest is ordinary work this project is already close to:

- wholly OFL 1.1, and every current and future style in the family under it — true;
- hosted in public version control — a decision, see §2;
- TTF binaries — built already;
- sources in a font-editor format, or a build script when they are not — this project generates its
  outlines from Python, so the build script *is* the source, and that has to be explained rather
  than assumed acceptable;
- passing **fontbakery's `googlefonts` profile**, which is stricter than the `universal` profile;
  `make validate` runs it since [#54](https://github.com/martonpaulo/moon-uniform/issues/54), with
  the findings below excluded;
- a Contributor Licence Agreement signed by every copyright holder.

The owner decided to submit (D7 B in [#7](https://github.com/martonpaulo/moon-uniform/issues/7)),
so the first conflict is settled and the second is a question the request asks.
[#54](https://github.com/martonpaulo/moon-uniform/issues/54) tracks the remaining work.

### The Google Fonts files

`googlefonts/moonuniform/` holds `METADATA.pb` and `DESCRIPTION.en_us.html`, the two files a family
folder of `google/fonts` carries. `tools/google_fonts.py` writes both from `metadata.json` and the
built TTFs; `make validate` writes them again and fails when the committed copy differs. Only the
Moon Uniform family is submitted; Moon Uniform Dotty is not part of the request.

### The googlefonts profile findings

`make font-checks` stages the family as a `google/fonts` folder in `build/google-fonts/moonuniform/`
and runs `fontbakery check-googlefonts` on it, failing on any FAIL. The checks in this table are
excluded from that run; `tools/google_fonts.py` reads their ids from this table, so this table is the
only list. Each row says why the check cannot pass today, and what would close it.

| Check | Kind | Why it is excluded |
|---|---|---|
| `googlefonts/font_copyright` | owner decision | Google Fonts wants `Copyright 2026 The Moon Uniform Project Authors (https://github.com/martonpaulo/moon-uniform)`. The font says `Copyright 2026 Marton Paulo (https://martonpaulo.com)`. Changing it changes every binary, `OFL.txt` and `metadata.json`. |
| `googlefonts/license/OFL_copyright` | owner decision | The first line of `OFL.txt`; the same copyright line as the row above. |
| `googlefonts/metadata/consistent_repo_urls` | owner decision | The copyright line names `martonpaulo.com`, not the repository; it passes when the copyright line changes. |
| `googlefonts/name/version_format` | owner decision | Google Fonts wants version 1.000 or higher. This project keeps `0.x` until the tactile evaluation (`AGENTS.md`, Product versioning). |
| `googlefonts/font_names` | owner decision | Google Fonts wants no typographic family and subfamily names (name IDs 16 and 17) in Regular and Bold, the two styles that style linking already names. Removing them changes the binaries. |
| `googlefonts/glyph_coverage` | Moon design | GF Latin Core asks for spacing accents such as U+0060, U+00A8 and U+02C7, which have no Moon sign. Whether a Moon font must cover Latin at all is the question the request asks. |
| `googlefonts/glyphsets/shape_languages` | Moon design | Moon's Arabic adaptation maps each Arabic letter to one Moon sign by the shape rule of the catalogue's §8, so the Arabic positional forms the check shapes do not exist, and the tatweel (U+0640) has no Moon sign. |
| `googlefonts/description/min_length` | fontbakery defect | fontbakery 1.1.0 measures the label of its METADATA.pb type, not the file, so it fails for every family. `tests/google_fonts.py` checks the 200-byte floor on the real file. |
| `googlefonts/metadata/includes_production_subsets` | network | Reads `fonts.google.com`, which the cloud network refuses; the gate must give the same answer on every machine. Run the profile without the exclusions on a network that reaches it before sending the request. |
| `googlefonts/axes_match` | network | As the row above. |
| `googlefonts/vertical_metrics` | network | As the row above. |
| `googlefonts/vertical_metrics_regressions` | network | As the row above. |
| `googlefonts/cjk_vertical_metrics` | network | As the row above. |
| `googlefonts/cjk_vertical_metrics_regressions` | network | As the row above. |
| `googlefonts/metadata/broken_links` | network | Opens every link of `METADATA.pb`; the cloud network refuses `martonpaulo.com`. |

### The request, ready to send

Sending it is the owner's step, after the owner decisions of the table above. It is an issue on
[`google/fonts`](https://github.com/google/fonts/issues) with this text:

```markdown
Title: Add Moon Uniform

Moon Uniform is an OFL 1.1 font family (Light, Regular, Bold) that sets Moon type, the tactile
script William Moon published in 1845, with its historical contraction rules as OpenType features.

- Repository: https://github.com/martonpaulo/moon-uniform
- Specimen: https://moonuniform.martonpaulo.com
- Licence: SIL Open Font License 1.1, with no Reserved Font Name
- Files: fonts/ttf/MoonUniform-{Light,Regular,Bold}.ttf, OFL.txt, and
  googlefonts/moonuniform/METADATA.pb and DESCRIPTION.en_us.html

Three points need your view before onboarding:

1. Latin coverage. The font maps the GF Latin Core code points, but it draws Moon signs for them,
   not Latin letterforms: a Moon reader reads "A" as the Moon sign for A. Spacing accents such as
   U+0060 and U+02C7 have no Moon sign. Does a font for a script outside Unicode qualify under the
   Latin requirement, and if so, which glyph set applies?
2. Sources. The outlines are generated by a Python build script (sources/build_moon.py) from a
   small set of drawing primitives, not drawn in a font editor. `make build` rebuilds every binary
   from a clean clone, and CI proves the committed fonts match the sources. Is a build script
   accepted as the source?
3. Contributor License Agreement. The one copyright holder, Marton Paulo, will sign it.

fontbakery's googlefonts profile runs in our CI; the findings it still reports, each with its
reason, are listed in docs/publishing.md.
```

## 8. Things that are explicitly not required

Recorded so nobody adds them out of habit:

- **No code signature.** Fonts are data. The release policy in `AGENTS.md` says so.
- **No secret storage.** Nothing in the build or the release needs a credential beyond the token
  GitHub Actions provides itself.
- **No package registry.** The font is not an npm or PyPI package; a release and the specimen site
  are the distribution.
