# What publishing this font requires

Publishing a typeface is not uploading a file. A font is a program that other people's documents
depend on, under a licence that binds whoever redistributes it. Once a version is out, it cannot be
recalled from the machines that installed it. This is the list of everything that has to be true
before Moon Uniform is published anywhere, each item with the thing that proves it.

Nothing here authorises a release. [`../AGENTS.md`](../AGENTS.md) records that publication needs the
owner's explicit authorisation, and [`product.md`](product.md) records that this project does not
publish on its own initiative. This file exists so that when the decision is made, the conditions
are already known rather than discovered halfway through.

## Contents

- [1. What is true before any release](#1-what-is-true-before-any-release)
- [2. The repository can be made public](#2-the-repository-can-be-made-public)
- [3. The licence obligations are met](#3-the-licence-obligations-are-met)
- [4. The binaries are correct, and it is proved rather than assumed](#4-the-binaries-are-correct-and-it-is-proved-rather-than-assumed)
- [5. The version is the version everywhere](#5-the-version-is-the-version-everywhere)
- [6. What a release contains](#6-what-a-release-contains)
- [7. If the family is ever submitted to Google Fonts](#7-if-the-family-is-ever-submitted-to-google-fonts)
- [8. Things that are explicitly not required](#8-things-that-are-explicitly-not-required)

## 1. What is true before any release

**Nobody has read this font by touch, and no such test will take place.** Stroke weights and cell
sizes are typographic decisions, built from cited sources. No release step, version number or page
waits for a tactile test any more (owner, 2026-12-02,
[#54](https://github.com/martonpaulo/moon-uniform/issues/54)). Instead, every release and page says
plainly that the fonts are untested by touch.

The fonts are version `0.x`. The next step is the question to Google Fonts in §7. The binaries
change only after its answer.

## 2. The repository can be made public

The fonts are public artefacts. The repository is a separate decision, and it has its own blocker.

- **The Git history was rewritten before publication** to drop third-party charts, the Unicode
  proposal and the RNIB font that were once in the tree. [`sources.md`](sources.md) records this.
- **Secret scanning and push protection are on** for the public repository, and the manual
  pre-publication check in the publishing conventions stays as well.
- **Workflows run on GitHub-hosted runners only**, since a public repository runs pull-request code.
- **The contact address must be the project's own**, `info@martonpaulo.com`, everywhere including
  commit authorship. `tests/metadata.py` proves the tree. The history has to be checked separately.
- **The specimen site learns the new visibility on its next deploy.** Whether its repository links
  are real or held back is decided when `.github/workflows/deploy.yml` builds it. A change of
  visibility raises no event, so run `gh workflow run deploy.yml` after making the repository public.
  A published release needs nothing: the finished Release run starts that workflow itself.

## 3. The licence obligations are met

The fonts are under the **SIL Open Font License 1.1**, with no reserved font name. Google Fonts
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

Every one of these already runs. The point is that a release must not skip them.

| Check | Command | What it catches |
|---|---|---|
| The sources still produce the committed fonts | `make build` then `tools/compare_fonts.py` | A binary edited by hand, or a build that drifted from its sources |
| Behaviour has not regressed | `make test` | A rule change that broke a contraction, the page layout, or the dot-matrix distinctions |
| The historical page still reproduces | `tests/compare_1927.py` | The rules stopped matching real Moon. Zero mismatches or it is not a release |
| The metadata agrees with itself | `tests/metadata.py` | The binaries, the documents and `metadata.json` disagreeing about the version, the names or the contact |
| The binaries are well formed | `fontbakery check-universal --error-code-on FAIL` | Name-table, metric and table faults that break a font in one application and not another |
| The binaries survive sanitisation | `python -m ots <font>` | Structures a browser's font sanitiser would reject, leaving the page with no font at all |

Five fontbakery checks warn deliberately, and each one is explained in
[`font-reference.md`](font-reference.md). That page also says why the command names the TTFs and
one family at a time. A warning that is not on that list is not yet understood, and understanding it is
part of the release rather than after it.

## 5. The version is the version everywhere

`metadata.json` holds it. It reaches the `name` and `head` tables through
[`../sources/metadata.py`](../sources/metadata.py), and `tests/metadata.py` proves the binaries and
the repository files still agree with it. The release workflow refuses a tag that does not match it.

A release therefore is: bump `metadata.json`, write the `CHANGELOG.md` entry, rebuild every binary
from a clean tree, run the full validation, tag, push the tag. Not one of those steps is optional,
and the version never moves because a build ran.

## 6. What a release contains

`.github/workflows/release.yml` assembles it. It holds the OTF, TTF and WOFF2 files for all three
weights, and the OTF and TTF of the Dotty variant. It also holds `OFL.txt`, `FONTLOG.txt`,
`AUTHORS.txt`, `CONTRIBUTORS.txt`, the CC BY licence, the README and the changelog. The fonts are unsigned, which
is correct: fonts are data and carry no code signature.

## 7. If the family is ever submitted to Google Fonts

Google Fonts is the largest way a free font reaches people. It is a distribution channel with its
own admission requirements, not simply a place to upload a release. Its
[onboarding guide](https://googlefonts.github.io/gf-guide/onboarding.html) sets them out. Two of
them conflict with decisions this project has already made, which is the reason this section exists.

**The two conflicts, stated plainly:**

1. **No Reserved Font Name is permitted.** Google Fonts requires that "the Open Font License should
   not have any Reserved Font Names". Settled: the owner gave the reservation up for Google Fonts
   (D7 B in [#7](https://github.com/martonpaulo/moon-uniform/issues/7), 2026-11-29). The owner
   accepted that a modified copy may now carry the name. `OFL.txt` reserves none since
   [#54](https://github.com/martonpaulo/moon-uniform/issues/54).
2. **The Latin glyph set requirement.** Google Fonts expects at least the "GF Latin Core" set. Moon
   Uniform maps those code points, but it draws **Moon** for them, not Latin letterforms. The owner
   decided to ask for the symbol classification instead, as an exception in the request (owner,
   2026-12-02, [#54](https://github.com/martonpaulo/moon-uniform/issues/54)).

The rest is ordinary work this project is already close to:

- Wholly OFL 1.1, with every current and future style in the family under it: true.
- Hosted in public version control: a decision, see §2.
- TTF binaries: built already.
- Sources in a font-editor format, or a build script that converts its sources to UFO, with the UFOs
  in the repository. This project generates its outlines from Python. So `make build` also writes
  one UFO per font and a designspace, and `gftools builder sources/config.yaml` builds the families
  from them ([#85](https://github.com/martonpaulo/moon-uniform/issues/85), see
  [The gftools build](#the-gftools-build)).
- Passing **fontbakery's `googlefonts` profile**, which is stricter than the `universal` profile.
  `make validate` runs it since [#54](https://github.com/martonpaulo/moon-uniform/issues/54), with
  the findings below excluded.
- A Contributor Licence Agreement signed by every copyright holder.

The owner decided to submit (D7 B in [#7](https://github.com/martonpaulo/moon-uniform/issues/7)).
So the first conflict is settled, and the second is an exception the request asks for.
[#54](https://github.com/martonpaulo/moon-uniform/issues/54) tracks the remaining work.

### The Google Fonts files

`googlefonts/moonuniform/` holds `METADATA.pb` and `DESCRIPTION.en_us.html`, the two files a family
folder of `google/fonts` carries. `tools/google_fonts.py` writes both from `metadata.json` and the
built TTFs. `make validate` writes them again and fails when the committed copy differs. Only the
Moon Uniform family is submitted. Moon Uniform Dotty is not part of the request.

### The gftools build

Google Fonts builds a family with `gftools builder` and labels a submission without sources it can
build "missing sources" ([google/fonts#11525](https://github.com/google/fonts/issues/11525)). So
`make build` writes, beside the Python that stays the true source:

- `sources/MoonUniform-Light.ufo`, `-Regular.ufo`, `-Bold.ufo` and `sources/MoonUniformDotty-Regular.ufo`,
  each read back from the CFF font just compiled. Each UFO holds the outlines (cubic, as Google Fonts
  reviewers ask, [google/fonts#10635](https://github.com/google/fonts/issues/10635)), advances,
  characters, name and metric values. It also holds `moon.fea` as `features.fea`.
- `sources/MoonUniform.designspace`, the three weights as masters and as static instances. The
  weights are drawn separately and do not interpolate, so nothing is variable.

`make validate` fails when the committed UFOs differ from what `make build` writes, and
`tests/ufo_sources.py` proves each UFO matches its OTF glyph for glyph. `make gftools` runs
`gftools builder sources/config.yaml`, which builds every family into `build/gftools/`. The gftools
package is not in `requirements.txt`, because its pins conflict with fontbakery's. Install it in an
environment of its own.

On the gftools TTFs, fontbakery's `googlefonts` profile reports no FAIL, as on `fonts/`. It runs
with the exclusions in the table below. The profile's successor, fontspector, which Google Fonts now
runs, has not been run on them yet. It builds only with network access to `learn.microsoft.com`.

Compared table by table with `fonts/` (gftools 0.10.8), the `GSUB`, `GDEF`, `OS/2` and `post`
tables match, and so do the `cmap` mappings. The CFF outlines match point for point. The differences, each
from gftools or fontmake rather than from the sources:

| Table | Difference | Why |
|---|---|---|
| `name` | ID 3 is `0.7;????;MoonUniform-Regular`; IDs 16 and 17 are dropped in Regular and Bold; the TTFs' ID 5 ends in `; ttfautohint (v1.8.4.16-eb64)` | gftools rewrites ID 3 and drops 16 and 17 by Google Fonts' rules (the `googlefonts/font_names` finding below); its autohint step keeps ttfautohint's version note, which the Python build turns off |
| `cmap` | an extra format 12 subtable under platform 0, encoding 4 | ufo2ft writes it when a font maps characters beyond the Basic Multilingual Plane; the mappings are the same |
| `hhea` | `caretSlopeRise` is 1000, not 1 | The same upright caret, scaled to the em |
| `hmtx` | 21 left side bearings of each OTF differ by 1 unit, and two of the TTFs' | Both builds set each bearing to the glyph's own xMin; fontmake measures the CFF box another way, and its TrueType outlines differ as the next row says |
| `glyf` | TrueType outlines differ by under 1 % of a glyph's area | fontmake converts the UFO's whole-unit cubics to quadratics; the Python build converts the unrounded curves |
| `CFF ` | the top and private dictionaries differ in `Weight`, `Copyright`, `isFixedPitch`, `version`, the underline values and the width defaults | fontmake's defaults and storage choices, not drawn differences |

### The googlefonts profile findings

`make font-checks` stages the family as a `google/fonts` folder in `build/google-fonts/moonuniform/`
and runs `fontbakery check-googlefonts` on it, failing on any FAIL. The checks in this table are
excluded from that run. `tools/google_fonts.py` reads their ids from this table, so this table is the
only list. Each row says why the check cannot pass today, and what would close it.

| Check | Kind | Why it is excluded |
|---|---|---|
| `googlefonts/font_copyright` | owner decision | Google Fonts wants `Copyright 2026 The Moon Uniform Project Authors (https://github.com/martonpaulo/moon-uniform)`. The font says `Copyright 2026 Marton Paulo (https://martonpaulo.com)`. Changing it changes every binary, `OFL.txt` and `metadata.json`. |
| `googlefonts/license/OFL_copyright` | owner decision | The first line of `OFL.txt`; the same copyright line as the row above. |
| `googlefonts/metadata/consistent_repo_urls` | owner decision | The copyright line names `martonpaulo.com`, not the repository; it passes when the copyright line changes. |
| `googlefonts/font_names` | owner decision | Google Fonts wants no typographic family and subfamily names (name IDs 16 and 17) in Regular and Bold, the two styles that style linking already names. Removing them changes the binaries. |
| `googlefonts/glyph_coverage` | Moon design | GF Latin Core asks for spacing accents such as U+0060, U+00A8 and U+02C7, which have no Moon sign. The request asks for the symbol classification instead. |
| `googlefonts/glyphsets/shape_languages` | Moon design | Moon's Arabic adaptation maps each Arabic letter to one Moon sign by the shape rule of the catalogue's §8, so the Arabic positional forms the check shapes do not exist, and the tatweel (U+0640) has no Moon sign. |
| `googlefonts/description/min_length` | fontbakery defect | fontbakery 1.1.0 measures the label of its METADATA.pb type, not the file, so it fails for every family. `tests/google_fonts.py` checks the 200-byte floor on the real file. |
| `googlefonts/metadata/includes_production_subsets` | network | Reads `fonts.google.com`, which the cloud network refuses; the gate must give the same answer on every machine. Run the profile without the exclusions on a network that reaches it before sending the request. |
| `googlefonts/axes_match` | network | As the row above. |
| `googlefonts/vertical_metrics` | network | As the row above. On an open network (2026-12-02) it fails: the `hhea` ascender, descender and line gap add up to 1000 units, the one Moon cell, and the check asks for at least 1200. Changing them changes the binaries. |
| `googlefonts/vertical_metrics_regressions` | network | As the row above. |
| `googlefonts/cjk_vertical_metrics` | network | As the row above. |
| `googlefonts/cjk_vertical_metrics_regressions` | network | As the row above. |
| `googlefonts/metadata/broken_links` | network | Opens every link of `METADATA.pb`; the cloud network refuses `martonpaulo.com`. |

### The request, ready to send

The owner chose a full **Add Font** submission with a "Requested exceptions" section below the
template (owner, 2026-12-02, [#54](https://github.com/martonpaulo/moon-uniform/issues/54)). A study
of earlier `google/fonts` issues showed why. The intake bot reads only the issue body, and an issue
that asks a question without the template gets "Form not completed" and stalls
([google/fonts#11304](https://github.com/google/fonts/issues/11304)). This replaces the earlier
question-first text of decision D14 A.

The channel is the **Add Font** issue template of
[`google/fonts`](https://github.com/google/fonts/issues/new?template=1_add-font.md). Its
[`CONTRIBUTING.md`](https://github.com/google/fonts/blob/main/CONTRIBUTING.md) says "In special
circumstances, you can request an exception to these requirements on your issue". The issue is
public. Opening it is the owner's step, or an agent's on his yes. Before opening it:

1. Check the family name on [namecheck.fontdata.com](https://namecheck.fontdata.com/). If the name
   is taken, do not send. If it is free, tick its checkbox in the text.
2. Set the title to `Add Moon Uniform`, and paste the text below as the issue body.
3. In the Image section, attach `site/social-card.jpg` in place of the line in brackets.

The text keeps the template's headings and requirement lines word for word. A checkbox is ticked only
where the family meets the requirement today. The googlefonts results are from a run without
exclusions on an open network, on 2026-12-02.

```markdown
**Font Project Git Repo URL:**

https://github.com/martonpaulo/moon-uniform

**Super short description of the Font Family:**

Moon Uniform sets Moon type, the raised script that William Moon published in 1845 for people who read by touch. It has three weights (Light, Regular, Bold). OpenType features apply the historical contraction rules. Specimen: https://moonuniform.martonpaulo.com

**Requirements:**

By opening this issue, I confirm the project meets the following requirements:

- [x] The entire font project is available in a Github repository (repo) and licensed under the [OFL](https://openfontlicense.org/open-font-license-official-text/)
- [x] I confirm that by 'entire font project', no "plus" or "pro" or other larger version of the project exists as a retail font anywhere
- [x] The source files are available in the repo
- [x] I am the sole copyright author of the entire project, or all other copyright authors have licensed their work to me under the OFL, and I commit to clearly disclosing if AI tools were used in the creation of this project.
- [x] There are no "Reserved Font Names" in the OFL license information, or in the project documentation of any known upstream projects. If there are RFNs, they are not used in whole or in part in this family name, or, I want to discuss how Google can work with my use of them.
- [ ] The family name is unique according to [namecheck.fontdata.com](https://namecheck.fontdata.com/)
- [x] The name of the font family expected to appear on app menus must be very clearly communicated and definitive. It should not include any copyright holder's full names or acronyms.
- [ ] The font supports at least the Google Fonts 'Latin Core' glyphset from [github.com/googlefonts/glyphsets](https://github.com/googlefonts/glyphsets) ([direct link](https://github.com/googlefonts/glyphsets/blob/main/data/results/txt/nice-names/GF_Latin_Core.txt))
- [x] The repo has the [Google Fonts preferred upstream repo structure](https://googlefonts.github.io/gf-guide/upstream.html)
- [ ] I have read, agree with, and comply with, the full [Google Fonts contributing requirements](https://googlefonts.github.io/gf-guide/index#pre-production-getting-your-fonts-ready-for-gf)
- [x] I will maintain the repository and participate in the onboarding process (addressing, solving, and responding to issues, merging pull requests, etc)

**Image:**

[attach site/social-card.jpg from the repository here]

**Use of AI tools**

An AI coding assistant (Claude Code) wrote most of the build scripts, the tests and the documentation. I directed and reviewed all of this work. No glyph is an AI image. The Python build script composes each outline from a few drawing primitives. Each sign and each rule cites its historical source in docs/catalogue.md.

**Limits**

- No Moon reader has tested the fonts by touch, and no such test is planned.
- No embossed or swell-paper print of the fonts has been made and checked. So the fonts are untested in relief.
- I checked the fonts on macOS only, in Chrome and Safari. Firefox, Windows and DirectWrite are untested.

**fontbakery googlefonts results**

The googlefonts profile of fontbakery 1.1.0 runs in CI on the three styles. A run without exclusions on 2026-12-02 gives 0 ERROR, 0 FATAL, 21 FAIL, 43 WARN and 407 PASS. The FAILs come from eight checks:

- googlefonts/glyph_coverage: GF Latin Core includes spacing accents such as U+0060, U+00A8 and U+02C7. Moon has no sign for them. See the first requested exception.
- googlefonts/glyphsets/shape_languages: the font maps each Arabic letter to one Moon sign. So the Arabic positional forms do not exist, and the tatweel (U+0640) has no Moon sign. This is also part of the first exception.
- googlefonts/font_copyright, googlefonts/license/OFL_copyright and googlefonts/metadata/consistent_repo_urls: the copyright line is "Copyright 2026 Marton Paulo (https://martonpaulo.com)". I will change it to "Copyright 2026 The Moon Uniform Project Authors (https://github.com/martonpaulo/moon-uniform)".
- googlefonts/font_names: Regular and Bold carry name IDs 16 and 17. I will remove them.
- googlefonts/vertical_metrics: the hhea ascender, descender and line gap add up to 1000 units, the height of one Moon cell. The check asks for at least 1200. I will change them.
- googlefonts/description/min_length: fontbakery 1.1.0 measures a label of its METADATA.pb type, not the description file. DESCRIPTION.en_us.html has 424 bytes.

I will make the font changes above after your answer to the exceptions below, so the binaries change only once. Each finding and its reason is also in docs/publishing.md: https://github.com/martonpaulo/moon-uniform/blob/main/docs/publishing.md#the-googlefonts-profile-findings

**Requested exceptions**

1. Classification as a symbol font. Moon has no Unicode block. People type Moon on Latin code points, so "A" gives the Moon sign for A. The font draws no Latin letterforms, so it cannot serve as a Latin text font. I ask you to classify the family as SYMBOLS ("not text"), as you did for Yarndings and for Datatype (google/fonts#10232). METADATA.pb gives the category MONOSPACE today. I will change it to the classification you choose.
2. A family name that names a script. The guide asks for no reference to a language or writing system in the family name. "Moon" is the historical name of the script, and it is the word readers use to find it. The name "Moon Type" is already in use by other fonts. So I ask to keep "Moon Uniform".

**Release and sources**

- Release: https://github.com/martonpaulo/moon-uniform/releases/tag/v1.0 with the OTF, TTF and WOFF2 files of each style.
- Sources: the Python build script (sources/build_moon.py) is the true source. The build also writes one UFO per style and a designspace in sources/. Then `gftools builder sources/config.yaml` builds the family from them. CI fails when the committed UFOs or fonts differ from what the script produces.
- Repository structure: METADATA.pb and DESCRIPTION.en_us.html are in googlefonts/moonuniform/, not in documentation/. The rest follows the upstream structure.
- This request is for Moon Uniform only. Moon Uniform Dotty, a dot-matrix style in the same repository, is not part of it.
- I am the one copyright holder, and I will sign the Contributor License Agreement.

**Contact**

Some questions may not belong in a public issue, for example the Contributor License Agreement. For those, please write to info@martonpaulo.com, or tell me which private channel to use.
```

## 8. Things that are explicitly not required

Recorded so nobody adds them out of habit:

- **No code signature.** Fonts are data. The release policy in `AGENTS.md` says so.
- **No secret storage.** Nothing in the build or the release needs a credential beyond the token
  GitHub Actions provides itself.
- **No package registry.** The font is not an npm or PyPI package. A release and the specimen
  site are the distribution.
