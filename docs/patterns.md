# Moon Uniform patterns

The layout, patterns, font rules, tests and safety-classifier notes this project repeats, moved
unchanged out of `AGENTS.md` with the route map of the Workbench baseline ([#37](https://github.com/martonpaulo/moon-uniform/issues/37)).
`AGENTS.md` routes here before any edit. A change that breaks one of these patterns or establishes
a new one stops and asks first.

## Contents

- [Repository layout](#repository-layout)
- [The patterns this project repeats](#the-patterns-this-project-repeats)
- [Font-specific engineering rules](#font-specific-engineering-rules)
- [Working with automated safety classifiers](#working-with-automated-safety-classifiers)
- [Tests and validation](#tests-and-validation)

## Repository layout

| Path | Holds | Rule |
|---|---|---|
| `metadata.json` | Every fact the project states about itself: version, names, copyright, contact, licence | The only place those values are written; `sources/metadata.py` loads it and never restates it |
| `sources/` | Font sources: glyph generator, data tables, feature generator, metadata loader, generated `moon.fea` | `moon.fea` is generated; never edit it by hand |
| `tools/` | Proof sheet, boustrophedon page composer, specimen sheets, specimen-site assets | Read the fonts, write into `build/` |
| `tests/` | Regression suite, historical comparison, coverage check, fixtures | Every behaviour change adds a case with its expected glyph sequence |
| `fonts/otf`, `fonts/ttf`, `fonts/webfonts` | The compiled fonts, one folder per format | Build output, committed so a reader needs no toolchain and so CI can prove the sources still produce them; never hand-edited |
| `site/` | Specimen site: one Jinja template per page, `_base.html`, the shared macros in `partials/`, and `static/` | Built by `make site` into `build/site/`; `moon()` shapes every fixed specimen to SVG at build time, so the page never depends on the browser applying the features. Structure repeated on more than one page is a macro, not a copy. `static/images/` holds the only third-party images in the repository, and their licence and credit are in [`docs/sources.md`](sources.md) |
| `docs/` | Catalogue, product definition, font reference, sources, material tracker, figures, received research | `docs/figures/` holds only images rendered from this project's own fonts. `docs/materials.md` owns the wanted list; the README and the site read it through `tools/materials.py` |
| `build/` | Proof sheets, specimen pages, composed pages | Generated output, never committed |

Rebuild with `make build`, check with `make test`, both with `make all`; `make validate` is the full
gate continuous integration runs. `make` targets are the canonical commands; a documented command
that no target runs is a defect.

## The patterns this project repeats

These are the conventions the code already follows. A change that would break one of them, or
establish a new one, stops and asks first, naming the existing pattern, the proposed one, and why
the existing one does not fit. Deviating is allowed; deviating silently produces two patterns.

- **Glyphs are generated, never drawn by hand.** Every outline comes from the primitives in
  `sources/build_moon.py` (`seg`, `poly`, `arc`, `ring`, `dot`, `disc`, `joint`) inside the 700×700 body
  of a 1000-unit cell. A new glyph is a new primitive composition, not an imported contour.
- **Data lives in `sources/tables.py`.** Word signs, abbreviations, suffixes and the other-script
  mappings are data. The feature file and the composite glyphs are derived from them, so a new
  contraction is a table entry plus a test, not hand-written feature code.
- **Feature classes are derived from the real repertoire.** Word-boundary classes come from the
  cmap, so a character added later cannot silently break a boundary rule.
- **Every sign carries its provenance.** A shape or a mapping enters the font only with a source in
  the catalogue, or explicitly labelled as an extension or a conjecture. Both labels are load-bearing.
- **Sources are cited, not copied.** Third-party charts, proposals, photographs and fonts are
  consulted at their own locations and recorded in `docs/sources.md`; what stays in the repository is
  this project's own description of what they establish. Adding a third-party file to the repository
  is a decision to redistribute it, and needs its licence checked first.
- **English contractions are registered for English only.** Other languages and scripts receive the
  digraph letters and nothing lexical.
- **Composite glyphs occupy whole cells.** A composite is a whole number of 1000-unit advances, so
  the monospaced grid holds; the ignorable glyph is the single exception, at zero advance.
- **Tests state the expectation first.** A regression case carries the exact glyph-name sequence,
  written before the run. A test that records whatever the font currently does proves nothing.
- **Historical fidelity is a test, not a claim.** The 1927 page comparison must stay at zero
  mismatches; a rule change that moves it is either wrong or a documented finding.

## Font-specific engineering rules

- Never edit `sources/moon.fea` or any file in `fonts/`: both are build output. Change the generator
  or the tables and rebuild. CI fails when a fresh build differs from what is committed.
- A repertoire change is complete only when `make test` passes on the OTF, the TTF and the Dotty
  variant, and the 1927 comparison still reports zero mismatches.
- Do not let two distinct signs collapse into one shape in any shipped variant. A dot-matrix or
  reduced output that loses a distinction is experimental until the distinction is restored, and it
  says so where a reader can see it.
- Keep conjecture visible. A mapping without a source is labelled in the catalogue and in
  `docs/font-reference.md`, never presented as attested.
- Validate binaries before claiming a release is ready: `fontbakery check-opentype fonts/ttf/*.ttf` and
  `python -m ots <font>`.
- Metrics are a contract: whole-cell advances, `nothing` at zero advance, monospaced flags coherent
  with the design.

## Working with automated safety classifiers

Agent sessions on this project have been interrupted by a provider-side classifier, which reported
that broad safeguards "can sometimes flag legitimate coding, cybersecurity, and biology tasks" and
switched the model mid-task. Nothing in this project is sensitive: it is font engineering and
historical research. The classifier's reasons are not visible to the agent, so what follows is
prudence, not a diagnosis, and none of it is worth contorting the work for.

- Prefer the file-editing tools over long shell pipelines that rewrite files through `sed`, `perl` or
  chained heredocs. A dense one-liner that patches source is the shape of obfuscation, and it is also
  harder to review, so this rule pays for itself either way.
- Keep generated content in files rather than in enormous inline command strings, and never paste
  base64 or other opaque blobs into a command.
- Write plainly. This project has no reason to use the vocabulary of exploitation — payload, bypass,
  injection — and its absence costs nothing.
- Keep credentials and long random strings out of commands and commits entirely, which the data rules
  above already require.
- If a session is interrupted anyway, resume from the repository state rather than replaying the last
  command: every task here ends in a commit, so the work is recoverable by design.

## Tests and validation

- Add or update focused tests for changed behavior, and state the expected result before running.
- Run the smallest relevant check while iterating; inspect the first useful failure before rerunning.
- Once stable, run `make test`, and `make coverage` when the cmap changed. Before a commit that
  touches the build, run `make validate`, the gate continuous integration runs.
- Never claim a check passed unless it ran. Report exact skips, blockers and residual risk.
- Tactile and cross-platform claims need evidence from the device or engine in question. An untested
  environment is reported as untested.
