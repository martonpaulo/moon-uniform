# Project Working Agreements

## Project identity and policy

- Display name: `Moon Uniform`
- Code name: `MoonUniform`
- Slug: `moon-uniform`
- Identifier name: `moonuniform`
- Benefit-first description: Set and study Moon tactile text — an open font family that applies the
  historical contraction rules and cites the source of every sign.
- Repository: `martonpaulo/moon-uniform` (private until publication is authorised)
- Public identifiers: font family `Moon Uniform`; PostScript names `MoonUniform-Light`,
  `MoonUniform-Regular`, `MoonUniform-Bold`, `MoonUniformDotty-Regular`
- Landing page: `https://moon.martonpaulo.com/`, live since 2026-09-06. The specimen
  site lives in `site/`, is assembled by `make site` and is deployed by `.github/workflows/deploy.yml`.
  The repository is private and the site is public: that is what GitHub Pages does on a private
  repository on a paid plan, and it is a decision, not an accident — see issue #8.
- Secret scanning and push protection: not available on this repository (private, on a plan that does
  not include them). The pre-publication check in the publishing conventions is the only gate.
- License: `OFL-1.1` for the fonts and the build sources, reserved font name "Moon Uniform", in
  `OFL.txt` with `LICENSE` pointing at it; `CC-BY-4.0` for the documentation and the research
  catalogue, in `documentation-license-CC-BY-4.0.txt`. Authorship in `AUTHORS.txt` and
  `CONTRIBUTORS.txt`. Third-party reference material keeps its own status, recorded in
  [`docs/sources.md`](docs/sources.md), and is never redistributed by default.
- Copyright: 2026 Marton Paulo
- Contact address: `info@martonpaulo.com`. It is the only address this repository may carry — in
  `AUTHORS.txt`, `CONTRIBUTORS.txt`, font metadata, commit authorship and anywhere else. The personal
  address of the account belongs nowhere in the tree or the history.
- Development language: English. Code, comments, commits, filenames, tests, configuration and
  documentation are written in English, including the research catalogue.
- Product copy: English only. The font has no user interface and no localizable strings; the
  specimen sheets and the proof page are English. Non-English text appears solely as language
  samples, in the language being sampled.
- Branch policy: work on `main`.
- Commit policy: commit at the end of every task, one commit per concern.
- Push policy: push at the end of every task, to `main`, once a remote exists.
- Product versioning: SemVer, currently `0.x`. The canonical source is `version` in
  [`metadata.json`](metadata.json), which also holds every other fact the project states about
  itself — family names, copyright, contact, the specimen page's information table.
  [`sources/metadata.py`](sources/metadata.py) only loads that file for the builders and the site;
  the version is mirrored into the font `name` and `head` tables and checked by `tests/metadata.py`.
  Versions increment only during an explicitly requested release, which updates `metadata.json`, adds
  a `CHANGELOG.md` entry, rebuilds every binary and tags the commit. `1.0` waits for tactile
  evaluation.
- Merge policy: merge commits only, every commit of the branch preserved. Never squash.
- Commit subject: a commit made for an issue ends with `(#<issue number>)`.
- Delete branches after merge: enabled
- Release, signing, and secret-storage policy: GitHub Releases carrying the OTF, TTF and WOFF2 files,
  unsigned (fonts need no code signature). No secrets are stored. Google Fonts submission is backlog,
  not policy. Publication requires explicit authorisation, and what publishing a typeface requires —
  the licence obligations, the binary checks, the release contents, and the two Google Fonts
  requirements that conflict with decisions recorded here — is in
  [`docs/publishing.md`](docs/publishing.md).
- Browser engine families: **Chromium (Blink/HarfBuzz) and WebKit (CoreText)** are acceptance
  targets and are verified; **Gecko is not a target** and is untested. Windows and DirectWrite are
  untested on any engine. The specimen site is built so this matters as little as possible — every
  fixed specimen is drawn to SVG at build time — and the browser check measures what a given browser
  actually does, so a reader on an untested engine finds out rather than being told.
- Skills baseline revision: `cb0247845389b2e48b8204832c4d59fd0c1fe07c`
- Skills baseline applied: `2026-09-06`
- Skills baseline divergence `font-convention-root-files`: `OFL.txt`, `FONTLOG.txt`, `AUTHORS.txt`,
  `CONTRIBUTORS.txt` and `CITATION.cff` stay at the root with their conventional capitalised names,
  because font and citation tooling looks for them there. The project layout counts these as fixed
  by the toolchain, so nothing moves (skill-deck#286).
- Skills baseline divergence `committed-font-binaries`: `fonts/` is build output and is committed
  deliberately, so a reader needs no toolchain and `make validate` can prove the sources still
  produce the same fonts (skill-deck#286).

Treat these values as stable project decisions. Change an established identifier, license,
visibility, branch policy, versioning model, landing-page contract, agent-automation decision, or
release policy only through an explicit task that describes the migration and downstream effects.

## Skills

This repository owns no skills of its own. Every task follows normal skill triggering, and no
project skill claims a job here that a general one would otherwise do. Record a skill in this
section if one is ever added, naming what it owns and what it defers to.

## Agent skill paths

- Product definition: [`docs/product.md`](docs/product.md)
- Research notes: `docs/research/`
- Architecture decision records: `docs/adr/` (create only when a decision needs its rationale recorded)
- Handoffs: `.scratch/handoffs/`
- Prototypes: `.scratch/prototypes/`

Do not create empty artifact directories. A path becomes material only when its owning workflow
writes a real artifact.

## Instruction hierarchy and sources of truth

- Follow the direct task, the most specific applicable scoped instructions, this root file, and then
  general working agreements, in that order.
- Read applicable instructions before changing files.
- Code is evidence of current behavior. `AGENTS.md` is normative for process.
  [`docs/product.md`](docs/product.md) is normative for what the product is and is not.
  [`docs/catalogue.md`](docs/catalogue.md) is normative for what the Moon script contains and where
  each sign comes from. Expose divergence among them; do not silently resolve it.
- Keep one canonical source for each rule. Secondary documents link to it instead of restating it.
- Do not turn analysis, research, or a read-only audit into implementation without authorization.
- Be direct and evidence-based. State assumptions, uncertainty, risks, tradeoffs, and blockers.
- Ask only when a material decision cannot be discovered safely.
- Give concise progress updates during long-running work.

## Repository layout

| Path | Holds | Rule |
|---|---|---|
| `metadata.json` | Every fact the project states about itself: version, names, copyright, contact, licence | The only place those values are written; `sources/metadata.py` loads it and never restates it |
| `sources/` | Font sources: glyph generator, data tables, feature generator, metadata loader, generated `moon.fea` | `moon.fea` is generated; never edit it by hand |
| `tools/` | Proof sheet, boustrophedon page composer, specimen sheets, specimen-site assets | Read the fonts, write into `build/` |
| `tests/` | Regression suite, historical comparison, coverage check, fixtures | Every behaviour change adds a case with its expected glyph sequence |
| `fonts/otf`, `fonts/ttf`, `fonts/webfonts` | The compiled fonts, one folder per format | Build output, committed so a reader needs no toolchain and so CI can prove the sources still produce them; never hand-edited |
| `site/` | Specimen site: one Jinja template per page, `_base.html`, the shared macros in `partials/`, and `static/` | Built by `make site` into `build/site/`; `moon()` shapes every fixed specimen to SVG at build time, so the page never depends on the browser applying the features. Structure repeated on more than one page is a macro, not a copy. `static/images/` holds the only third-party images in the repository, and their licence and credit are in [`docs/sources.md`](docs/sources.md) |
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

## Before editing

1. Check applicable instructions, Git status, and the current branch.
2. Search for the behavior, callers, tests, contracts, and nearby patterns before adding anything.
3. Read only the files and chunks required to understand the affected behavior.
4. Distinguish verified facts, reasonable inferences, and unknowns.
5. Define the source of truth and ownership before changing data or state.
6. Make a short plan only for complex, risky, ambiguous, or multi-file work.

## Scope, reuse, and implementation

- Keep changes scoped to the requested result. Do not mix unrelated cleanup, redesign, dependency
  updates, broad refactors, or future work.
- Preserve behavior outside the task and preserve unrelated or uncommitted user changes.
- Search for existing helpers, tables, glyphs, lookups and tests before creating new ones.
- Prefer the smallest correct, readable, reversible solution.
- Maintain one owner and one source of truth for each mapping, rule and default.
- Derive values instead of storing synchronized copies. Model invalid states explicitly.
- Do not add dependencies without a current requirement and a clear owner.
- Implement relevant tests and documentation with the behavior, not as follow-up work.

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

## Data, security, and destructive operations

- Distinguish canonical sources (`sources/`, `tests/fixtures/`), committed build output (`fonts/`),
  disposable output (`build/`) and caches (`tests/.languages.json`, `.venv/`).
- Never treat build output as a source of truth: if it disagrees with the generator, rebuild.
- Keep credentials, tokens and personal data out of the repository and the logs.
- Resolve an exact target before deletion or overwrite. `docs/research/` holds received evidence:
  do not edit or delete it.
- Never force-push. Never publish a font built from a dirty tree.

## Code, comments, and documentation

- Follow the existing formatter, naming and layout conventions of each file.
- Put comments next to non-obvious constraints: a historical rule, a source citation, a workaround
  for an engine behaviour. Cite the source in the comment when a shape or rule depends on it.
- Durable documentation describes responsibilities, contracts, commands and decisions. Audits cite
  exact evidence.
- Update the smallest canonical documentation section when a durable contract changes.
- Keep the README easy to scan: benefit, behavior, requirements, setup, usage, validation,
  limitations, license.
- In documentation and interfaces: no rocket emoji; tables only for tabular reference; at most one alert
  per section; plain international English; check widths across the whole page, not one viewport.
- Use the recorded `Display name` as the README H1. Every fenced code block created or materially
  edited has an explicit language identifier.
- Maintain `CHANGELOG.md`, since the project intends public releases.
- Preserve third-party licenses, copyright and attribution. `docs/sources.md` is the
  canonical record of what may and may not be redistributed.

## Tests and validation

- Add or update focused tests for changed behavior, and state the expected result before running.
- Run the smallest relevant check while iterating; inspect the first useful failure before rerunning.
- Once stable, run `make test`, and `make coverage` when the cmap changed. Before a commit that
  touches the build, run `make validate`, the gate continuous integration runs.
- Never claim a check passed unless it ran. Report exact skips, blockers and residual risk.
- Tactile and cross-platform claims need evidence from the device or engine in question. An untested
  environment is reported as untested.

## Artifacts and processes

- Temporary is the default; retention is an explicit exception.
- Remove only temporary files created by the current task. Preserve deliverables, failure evidence
  and anything under `docs/research/`.
- Stop servers and processes started by the task; leave the user's own processes alone.

## Git and releases

- Follow the recorded branch, commit and push policies: work on `main`, commit and push at the end
  of every task.
- Use Conventional Commits in English, one commit per concern.
- Inspect the staged diff before committing and the outgoing range before pushing. Never commit
  caches, `.venv/`, generated SVGs or secrets.
- Stop before the mutation when the payload holds a credential; report the file and category without
  printing the value.
- Never force-push. If a commit or push fails, report the exact failure without claiming success.
- For a release: bump `VERSION`, update `CHANGELOG.md`, rebuild every binary from a clean tree, run
  the full validation, tag the commit, then publish. Do not change a version because a build ran.

## User attention cards

When the user must notice and respond to a proposed follow-up, a material choice, a permission
boundary, or a blocker, use exactly one card, surrounded by `---` rules, and end it with the exact
reply format. Never hide one inside a summary. Render the visible text in the language the user is
using; keep code, commands, paths and identifiers unchanged.

Raise the question through the client's structured-question facility in the same turn as the card:
the tool call is what holds the turn open, and the card is what carries the evidence.

- **🆕 Proposed issue** — an evidence-backed improvement outside the accepted scope. Fields: why it
  matters, current situation, proposed outcome, why it is separate, recommendation. Reply with
  `Approve issue`, `Reject issue`, or `Revise: ...`.
- **🧭 Decision needed** — a choice among materially different outcomes. Fields: why the decision is
  needed, an options table with advantages and disadvantages, a recommendation. Reply with
  `Option A`, `Option B`, or `Revise: ...`.
- **🔐 Approval needed** — one exact action crossing a permission, publication, cost or destructive
  boundary. Fields: proposed action, why it is needed, target, expected change, risk, reversibility,
  recovery, recommendation. Reply with `Approve`, `Decline`, or `Revise: ...`.
- **⛔ Action needed** — work blocked by one specific external action. Fields: what is blocked, why
  the agent cannot continue, how to unblock it, the observable condition for resumption.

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

## Durable project learning

At wrap-up, assess whether the work produced a learning that should outlive the session: a
reproducible command that was actually run, an ownership boundary the code establishes, a recurring
failure with a verified cause, or a versioned external constraint whose source must stay visible.
Hypotheses, one-off debugging steps and machine-specific paths do not qualify.

If the learning is already recorded, do nothing. If it is absent or contradictory, present one
compact proposal naming `Evidence`, `Canonical owner`, `Smallest change`, `Draft`, and
`Decision requested: Approve, reject, or revise.` Documentation required by the accepted work needs
no extra approval; an adjacent learning waits for it.

## Completion report

Lead with the outcome and include what changed and why, files touched, validation commands and their
actual results, warnings and remaining risks, temporary artifacts kept or removed, commit and push
status, and the final worktree status with any unrelated dirty files left untouched.
