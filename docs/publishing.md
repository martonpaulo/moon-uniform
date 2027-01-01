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
- **The contact address must be the project's own**: `info@martonpaulo.com` in the authorship records and
  commit authorship, `info+moonuniform@martonpaulo.com` on the site and in the README. `tests/metadata.py` proves the tree. The history has to be checked separately.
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
| Behaviour has not regressed | `make test` | A rule change that broke a contraction, the page layout, or the braille transport |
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
weights. It also holds `OFL.txt`, `FONTLOG.txt`,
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
   Uniform maps those code points, but it draws **Moon** for them, not Latin letterforms. The request
   states the symbol classification as a fact, not as an exception (owner, 2026-12-02,
   [#54](https://github.com/martonpaulo/moon-uniform/issues/54)). The font maps every
   code point of the set. ˆ (U+02C6) and ˇ (U+02C7) draw a minimal mark that is not a Moon sign.

The rest is ordinary work this project is already close to:

- Wholly OFL 1.1, with every current and future style in the family under it: true.
- Hosted in public version control: a decision, see §2.
- TTF binaries: built already.
- Sources in a font-editor format, or a build script that converts its sources to UFO, with the UFOs
  in the repository. This project generates its outlines from Python. So `make build` writes one
  UFO per font and a designspace, and `gftools builder sources/config.yaml` builds `fonts/` from
  them ([#85](https://github.com/martonpaulo/moon-uniform/issues/85), see
  [The gftools build](#the-gftools-build)).
- Passing **fontbakery's `googlefonts` profile**, which is stricter than the `universal` profile.
  `make validate` runs it since [#54](https://github.com/martonpaulo/moon-uniform/issues/54), with
  the findings below excluded.
- A Contributor Licence Agreement signed by every copyright holder.

The owner decided to submit (D7 B in [#7](https://github.com/martonpaulo/moon-uniform/issues/7)).
So the first conflict is settled, and the request states the second as the classification.
[#54](https://github.com/martonpaulo/moon-uniform/issues/54) tracks the remaining work.

### The Google Fonts files

`googlefonts/moonuniform/` holds `METADATA.pb`, which `tools/google_fonts.py` writes from
`metadata.json` and the built TTFs. The family's About text is
`documentation/article/ARTICLE.en_us.html`, about 500 words with three images, where the
[upstream structure](https://googlefonts.github.io/gf-guide/upstream.html) puts it. It replaces
`DESCRIPTION.en_us.html` (owner, 2026-12-02, [#54](https://github.com/martonpaulo/moon-uniform/issues/54)).
`tools/article_images.py` renders the images from the fonts, and
`documentation/article/image-license.txt` puts them under CC BY-SA 4.0, as Google Fonts asks.
`METADATA.pb` maps the article and the images into the family's `article/` folder.
`documentation/request-image.png`, in the same style, is the picture for the request. `METADATA.pb` gives the category `MONOSPACE` and the classifications `MONOSPACE` and
`SYMBOLS`, since the font draws signs, not Latin text (owner, 2026-12-02,
[#54](https://github.com/martonpaulo/moon-uniform/issues/54)). It gives `en_Latn` as the primary language and
lists no other, since fontspector fails a non-Noto family with a language list. It also names the
subsets the font covers. Its `ordered_sample_glyphs` give the family page three groups: Letters, Figures and the
RNIB sheet's Punctuation.
`make validate` writes them again and fails when the committed copy differs.

### The gftools build

Google Fonts builds a family with `gftools builder` and labels a submission without sources it can
build "missing sources" ([google/fonts#11525](https://github.com/google/fonts/issues/11525)). The
owner chose one truth: the repository holds exactly what goes to Google Fonts, with no second build
(owner, 2026-12-02, [#54](https://github.com/martonpaulo/moon-uniform/issues/54)). So `make build`
runs in two steps.

1. `make ufos`: the Python, which stays the true source, draws every outline and writes
   - `sources/MoonUniform-Light.ufo`, `-Regular.ufo` and `-Bold.ufo`, each read back from a CFF
     font it compiles into `build/ufo-source/`. Each UFO holds the outlines (cubic, as Google Fonts
     reviewers ask, [google/fonts#10635](https://github.com/google/fonts/issues/10635)), advances,
     characters, name and metric values. It also holds `moon.fea` as `features.fea`.
   - `sources/MoonUniform.designspace`, the three weights as masters and as static instances. The
     weights are drawn separately and do not interpolate, so nothing is variable.
2. `make fonts`: `gftools builder sources/config.yaml` builds every OTF, TTF and WOFF2 in `fonts/`
   from those UFOs. `METADATA.pb` names the same recipe as `config_yaml`, and its `source.files`
   take the TTFs from `fonts/ttf/`, so Google Fonts' packager builds and copies the files the
   repository holds.

`make validate` fails when the committed UFOs differ from what `make ufos` writes, and when a fresh
`make build` gives fonts that differ from the committed ones, table by table.
`tests/ufo_sources.py` proves each UFO matches the CFF font the Python drew, glyph for glyph. The
gftools packages are pinned in `requirements-gftools.txt` and installed in `.venv-gftools`, apart
from `requirements.txt`, because their pins conflict with fontbakery's.

The profile's successor, fontspector, which Google Fonts now runs, has not been run on the fonts yet.
It builds only with network access to `learn.microsoft.com`.

### The googlefonts profile findings

`make font-checks` stages the family as a `google/fonts` folder in `build/google-fonts/moonuniform/`
and runs `fontbakery check-googlefonts` on it, failing on any FAIL. The checks in this table are
excluded from that run. `tools/google_fonts.py` reads their ids from this table, so this table is the
only list. Each row says why the check cannot pass today, and what would close it.

| Check | Kind | Why it is excluded |
|---|---|---|
| `googlefonts/description/min_length` | fontbakery defect | fontbakery 1.1.0 measures the label of its METADATA.pb type, not a file, so it fails for every family, even one with no `DESCRIPTION.en_us.html`. The article replaces that file, and `tests/google_fonts.py` checks its length, link and images. |
| `googlefonts/metadata/includes_production_subsets` | network | Reads `fonts.google.com`, which the cloud network refuses; the gate must give the same answer on every machine. Run the profile without the exclusions on a network that reaches it before sending the request. |
| `googlefonts/axes_match` | network | As the row above. |
| `googlefonts/vertical_metrics` | network | As the row above. On an open network (2026-12-02) it passes: the line is 1230 units since [#54](https://github.com/martonpaulo/moon-uniform/issues/54), and the check asks for at least 1200. |
| `googlefonts/vertical_metrics_regressions` | network | As the row above. |
| `googlefonts/cjk_vertical_metrics` | network | As the row above. |
| `googlefonts/cjk_vertical_metrics_regressions` | network | As the row above. |
| `fontdata_namecheck` | network | Asks namecheck.fontdata.com, which rate-limits a machine that runs the profile often («Rate limit exceeded», 2026-12-02), so the gate would fail for a reason outside the fonts. The name was checked by hand on 2026-12-02 (no font named Moon Uniform); step 1 below repeats it before sending. |
| `googlefonts/metadata/broken_links` | network | Opens every link of `METADATA.pb`; the cloud network refuses `martonpaulo.com`. |

### The request, ready to send

The owner chose a full **Add Font** submission with a "Requested exception" section below the
template, for the family name (owner, 2026-12-02, [#54](https://github.com/martonpaulo/moon-uniform/issues/54)). A study
of earlier `google/fonts` issues showed why. The intake bot reads only the issue body, and an issue
that asks a question without the template gets "Form not completed" and stalls
([google/fonts#11304](https://github.com/google/fonts/issues/11304)). This replaces the earlier
question-first text of decision D14 A.

The channel is the **Add Font** issue template of
[`google/fonts`](https://github.com/google/fonts/issues/new?template=1_add-font.md). Its
[`CONTRIBUTING.md`](https://github.com/google/fonts/blob/main/CONTRIBUTING.md) says "In special
circumstances, you can request an exception to these requirements on your issue". The issue is
public. The owner approves this text first. Opening it is then the owner's step, or an agent's on
his yes. Before opening it:

1. Release 2.0 ([#99](https://github.com/martonpaulo/moon-uniform/issues/99)), so the release
   link below exists.
2. Run `make font-checks`, then `.venv/bin/python -m fontbakery check-googlefonts
   build/google-fonts/moonuniform/*` with no exclusions, on a network that reaches
   `fonts.google.com` and `martonpaulo.com`. If it gives a FAIL other than
   `googlefonts/description/min_length`, do not send. Put its counts in the results paragraph.
3. Check the family name on [namecheck.fontdata.com](https://namecheck.fontdata.com/) again. On
   2026-12-23 it found no font named Moon Uniform, so its checkbox is ticked. If the name is taken
   now, do not send.
4. Set the title to `Add Moon Uniform`, and paste the text below as the issue body.
5. In the Image section, attach `documentation/request-image.png` in place of the line in brackets.

The designer profile the owner approved (`catalog/designers/martonpaulo/`) goes to `google/fonts`
with the request, as the issue's State comments record.

The text keeps the template's headings and requirement lines word for word. A checkbox is ticked only
where the family meets the requirement today. The results paragraph is from
step 2, run on 2026-12-23 with no exclusions; a later run replaces it.

```markdown
**Font Project Git Repo URL:**

https://github.com/martonpaulo/moon-uniform

**Super short description of the Font Family:**

Moon Uniform sets Moon type, the raised script that William Moon published in 1845 for people who read by touch. It has three weights (Light, Regular, Bold). OpenType features apply the RNIB Grade 2 short forms. Specimen: https://moonuniform.martonpaulo.com

**Requirements:**

By opening this issue, I confirm the project meets the following requirements:

- [x] The entire font project is available in a Github repository (repo) and licensed under the [OFL](https://openfontlicense.org/open-font-license-official-text/)
- [x] I confirm that by 'entire font project', no "plus" or "pro" or other larger version of the project exists as a retail font anywhere
- [x] The source files are available in the repo
- [x] I am the sole copyright author of the entire project, or all other copyright authors have licensed their work to me under the OFL, and I commit to clearly disclosing if AI tools were used in the creation of this project.
- [x] There are no "Reserved Font Names" in the OFL license information, or in the project documentation of any known upstream projects. If there are RFNs, they are not used in whole or in part in this family name, or, I want to discuss how Google can work with my use of them.
- [x] The family name is unique according to [namecheck.fontdata.com](https://namecheck.fontdata.com/)
- [x] The name of the font family expected to appear on app menus must be very clearly communicated and definitive. It should not include any copyright holder's full names or acronyms.
- [x] The font supports at least the Google Fonts 'Latin Core' glyphset from [github.com/googlefonts/glyphsets](https://github.com/googlefonts/glyphsets) ([direct link](https://github.com/googlefonts/glyphsets/blob/main/data/results/txt/nice-names/GF_Latin_Core.txt))
- [x] The repo has the [Google Fonts preferred upstream repo structure](https://googlefonts.github.io/gf-guide/upstream.html)
- [x] I have read, agree with, and comply with, the full [Google Fonts contributing requirements](https://googlefonts.github.io/gf-guide/index#pre-production-getting-your-fonts-ready-for-gf)
- [x] I will maintain the repository and participate in the onboarding process (addressing, solving, and responding to issues, merging pull requests, etc)

**Image:**

[attach documentation/request-image.png from the repository here]

**Classification**

Moon has no Unicode block. People type Moon on Latin code points, so "A" gives the Moon sign for A. The font maps every GF Latin Core code point, but it draws Moon signs for them, not Latin letterforms. So METADATA.pb gives the category MONOSPACE and the classifications MONOSPACE and SYMBOLS, as for Yarndings and Datatype (google/fonts#10232). The family is not meant as a Latin text font.

**Use of AI tools**

An AI assistant (Claude) wrote the code that generates every outline, and most of the build scripts, the tests and the documentation. The geometry follows the cited sources: each sign and each rule cites its historical source in docs/catalogue.md. I reviewed and decided each shape. No glyph is an AI image.

**Limits**

- No Moon reader has tested the fonts by touch, and no such test is planned.
- No embossed or swell-paper print of the fonts has been made and checked. So the fonts are untested in relief.
- I checked the fonts on macOS only, in Chrome and Safari. Firefox, Windows and DirectWrite are untested.

**fontbakery googlefonts results**

The googlefonts profile of fontbakery 1.1.0 runs in CI on the three styles. On 2026-12-23, with no check excluded and an open network, it gives 0 ERROR, 0 FATAL, 1 FAIL, 31 WARN and 427 PASS. The one FAIL is googlefonts/description/min_length. It fails for every family in fontbakery 1.1.0: it measures a label of its METADATA.pb type, not the article. Two WARNs are explained here:

- googlefonts/metadata/unreachable_subsetting: 126 code points are outside every declared subset: the combining marks U+0302–036F, and 22 spaces, dashes and bracket pieces. They stay in the font file, so a download keeps them.
- googlefonts/vendor_id: the vendor ID MART is pending registration with Microsoft.

CI excludes that check and eight checks that need the network. Each one and its reason is in docs/publishing.md: https://github.com/martonpaulo/moon-uniform/blob/main/docs/publishing.md#the-googlefonts-profile-findings

**Requested exception**

A family name that names a script. The guide asks for no reference to a language or writing system in the family name. "Moon" is the historical name of the script, and it is the word readers use to find it. The name "Moon Type" is already in use by other fonts. So I ask to keep "Moon Uniform".

**Release and sources**

- Release: https://github.com/martonpaulo/moon-uniform/releases/tag/v2.0 with the OTF, TTF and WOFF2 files of each style.
- Sources: the Python build script (sources/build_moon.py) is the true source. It writes one UFO per style and a designspace in sources/. Then `gftools builder sources/config.yaml` builds the family from them, and METADATA.pb names that recipe. The onboarding guide accepts a build script that converts its sources to UFO, with the UFOs in the repository. CI fails when the committed UFOs or fonts differ from what the script produces.
- Repository structure: METADATA.pb is in googlefonts/moonuniform/. The article and its images are in documentation/article/, as the upstream structure asks.
- I am the one copyright holder, and I signed the Google Contributor License Agreement.

**Contact**

Some questions may not belong in a public issue. For those, please write to info@martonpaulo.com, or tell me which private channel to use.
```

## 8. Things that are explicitly not required

Recorded so nobody adds them out of habit:

- **No code signature.** Fonts are data. The release policy in `AGENTS.md` says so.
- **No secret storage.** Nothing in the build or the release needs a credential beyond the token
  GitHub Actions provides itself.
- **No package registry.** The font is not an npm or PyPI package. A release and the specimen
  site are the distribution.
