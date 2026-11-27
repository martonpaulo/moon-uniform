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

- **The Git history carries material that must not be redistributed.** Third-party charts, the
  Unicode proposal and the RNIB font were removed from the working tree, and files removed from a
  tree remain in its history. Publishing the repository means either a history rewrite
  (`git filter-repo`) or a fresh history. [`sources.md`](sources.md) records this.
- **The pre-publication check is the only gate.** Secret scanning and push protection are not
  available on this repository's plan, which `AGENTS.md` records; the manual check in the publishing
  conventions is what stands in for them.
- **The contact address must be the project's own**, `info@martonpaulo.com`, everywhere including
  commit authorship. `tests/metadata.py` proves the tree; the history has to be checked separately.
- **The specimen site learns the new visibility on its next deploy.** Whether its repository links
  are real or held back is decided when `.github/workflows/deploy.yml` builds it, and a change of
  visibility raises no event, so run `gh workflow run deploy.yml` after making the repository public.
  A published release needs nothing: the finished Release run starts that workflow itself.

## 3. The licence obligations are met

The fonts are under the **SIL Open Font License 1.1**, with the reserved font name "Moon Uniform".
That choice carries obligations on whoever redistributes them, and this project is the first such
person.

| Obligation | Where it is met |
|---|---|
| The licence travels with the fonts | `OFL.txt` is copied into every release archive by `.github/workflows/release.yml` |
| The fonts are never sold on their own | A release publishes them free; the licence forbids selling the font by itself |
| A modified version must be renamed | The reserved font name is what makes that binding, and it is declared in the font's `name` table |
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
   not have any Reserved Font Names". Moon Uniform reserves its name, and that reservation is
   recorded in `AGENTS.md` as a project decision. Submitting would mean giving it up, and the
   reservation is what stops a modified font being distributed as this one. That is the decision,
   and it is a real trade, not a formality.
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
- passing **fontbakery's `googlefonts` profile**, which is stricter than the `universal` profile CI
  runs today and has never been run here;
- a Contributor Licence Agreement signed by every copyright holder.

None of that is started, and none of it should be until the two conflicts above have an answer. The
open Google Fonts issue tracks the decision.

## 8. Things that are explicitly not required

Recorded so nobody adds them out of habit:

- **No code signature.** Fonts are data. The release policy in `AGENTS.md` says so.
- **No secret storage.** Nothing in the build or the release needs a credential beyond the token
  GitHub Actions provides itself.
- **No package registry.** The font is not an npm or PyPI package; a release and the specimen site
  are the distribution.
