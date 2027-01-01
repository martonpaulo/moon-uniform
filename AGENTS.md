# Project Working Agreements

## Project identity and policy

- Display name: `Moon Uniform`
- Code name: `MoonUniform`
- Slug: `moon-uniform`
- Identifier name: `moonuniform`
- Icon: `site/favicon.svg`
- Benefit-first description: Free font for Moon type, the raised alphabet read with a fingertip. Type English and get Moon with RNIB Grade 2 short forms, every sign traced to its source.
- Repository: `martonpaulo/moon-uniform`, public by the owner's decision of 2026-11-25 ([#8](https://github.com/martonpaulo/moon-uniform/issues/8)): the sources, the catalogue and the issue tracker match the public Pages site. Every workflow runs on GitHub-hosted runners, never a self-hosted one, because a public repository runs pull-request code.
- Public identifiers: font family `Moon Uniform`. PostScript names `MoonUniform-Light`,
  `MoonUniform-Regular`, `MoonUniform-Bold`. Dotty removed, owner 2026-12-02, [#54](https://github.com/martonpaulo/moon-uniform/issues/54).
- Landing page: `https://moonuniform.martonpaulo.com/`, live since 2026-09-06. The specimen
  site lives in `site/`, is assembled by `make site` and is deployed by `.github/workflows/deploy.yml`.
  The site is public, and the repository matches it once its visibility is public ([#8](https://github.com/martonpaulo/moon-uniform/issues/8)).
- Secret scanning and push protection: enabled on the public repository, at no cost. The
  pre-publication check in the publishing conventions stays the gate as well.
- License: `OFL-1.1` for the fonts and the build sources, in `OFL.txt` with `LICENSE` pointing at
  it. It reserves no font name, given up for Google Fonts (owner, 2026-11-29, [#54](https://github.com/martonpaulo/moon-uniform/issues/54)).
  `CC-BY-4.0` for the documentation and the research catalogue, in `documentation-license-CC-BY-4.0.txt`,
  and `CC-BY-SA-4.0` for the article images, in `documentation/article/image-license.txt` ([#54](https://github.com/martonpaulo/moon-uniform/issues/54)).
  Authorship in `AUTHORS.txt` and `CONTRIBUTORS.txt`. Third-party reference material keeps its own status, recorded in
  [`docs/sources.md`](docs/sources.md), and is never redistributed by default.
- Copyright: 2026 Marton Paulo
- Contact address: `info@martonpaulo.com` in `AUTHORS.txt`, `CONTRIBUTORS.txt`, `CITATION.cff`, `FONTLOG.txt`,
  `.mailmap` and commit authorship, because those are records that are already published. The site, the
  README and `product.json` print the site's own address, `info+moonuniform@martonpaulo.com`
  ([martonpaulo/workbench#3136](https://github.com/martonpaulo/workbench/issues/3136)). No other address is allowed. The personal
  address of the account belongs nowhere else: `.mailmap` maps the older commits that carry it to the
  contact address, and `tests/commit_addresses.py` refuses a new one ([#112](https://github.com/martonpaulo/moon-uniform/issues/112)).
- Development language: English. Code, comments, commits, filenames, tests, configuration and
  documentation are written in English, including the research catalogue.
- Product copy: English only. The font has no user interface and no localizable strings. The
  specimen sheets and the proof page are English. Non-English text appears solely as language
  samples, in the language being sampled.
- Asset folders: `site/social-card.jpg`, the picture a shared link shows.
- Branch policy: work on `main`.
- Commit policy: commit at the end of every task, one commit per concern.
- Push policy: push at the end of every task, to `main`, once a remote exists. A cloud session pushes `main` too, only for a `runs: cloud` issue whose gates all ran there (owner, 2026-11-27). Cloud setup command: `bash scripts/cloud-setup.sh`.
- Cloud hand-off: on (owner, 2026-11-28): a cloud session also delivers the `[cloud]` Tasks of a split issue, on `cloud/<issue>` when it cannot push `main`.
- Rule questions: on
- Product versioning: `MAJOR.MINOR`, the two-part form a font's version string carries, with
  its canonical source in `version` in
  [`metadata.json`](metadata.json). That file also holds every other fact the project states about
  itself: family names, copyright, contact, the specimen page's information table.
  [`sources/metadata.py`](sources/metadata.py) only loads that file for the builders and the site.
  The version is mirrored into the font `name` and `head` tables and checked by `tests/metadata.py`.
  Versions increment only during an explicitly requested release, which updates `metadata.json`, adds
  a `CHANGELOG.md` entry, rebuilds every binary and tags the commit `vMAJOR.MINOR`. A release that
  removes a family, a style or code points a user relied on raises MAJOR; any other release raises
  MINOR (owner, 2026-12-04: 2.0, not 1.1, for the release that removed Dotty, the proposed
  Unicode block and the soft hyphen). No version waits for a
  tactile evaluation, which will not take place (owner, 2026-12-02, [#54](https://github.com/martonpaulo/moon-uniform/issues/54)).
- Merge policy: merge commits only, every commit of the branch preserved. Never squash.
- Commit subject: a commit made for an issue ends with `(#<issue number>)`.
- Delete branches after merge: enabled
- Release, signing, and secret-storage policy: GitHub Releases carrying the OTF, TTF and WOFF2 files,
  unsigned (fonts need no code signature). No secrets are stored. The family will go to Google Fonts,
  which is why it reserves no font name (owner, 2026-11-29, [#7](https://github.com/martonpaulo/moon-uniform/issues/7); work in [#54](https://github.com/martonpaulo/moon-uniform/issues/54)).
  Publication requires explicit authorisation. [`docs/publishing.md`](docs/publishing.md) says what publishing a typeface requires.
- Browser engine families: **Chromium (Blink/HarfBuzz) and WebKit (CoreText)** are acceptance
  targets and are verified, but **Gecko is not a target** and is untested. Windows and DirectWrite are
  untested on any engine. The specimen site is built so this matters as little as possible. Every
  fixed specimen is live webfont text, with its build-time SVG image hidden beside it. The image shows
  instead wherever a probe finds the browser does not apply the rules ([#81](https://github.com/martonpaulo/moon-uniform/issues/81)). The browser check
  measures what a given browser actually does, so a reader on an untested engine finds out rather than being told.
- Skills baseline revision: `892941919aa85a8db78f7f8553905f680a7b65f3`
- Skills baseline applied: `2026-12-02`
- Skills baseline divergence `font-convention-root-files`: `OFL.txt`, `FONTLOG.txt`, `AUTHORS.txt`,
  `CONTRIBUTORS.txt` and `CITATION.cff` stay at the root with their conventional capitalised names.
  Font and citation tooling looks for them there. The project layout counts these as fixed
  by the toolchain, so nothing moves (skill-deck#286).
- Skills baseline divergence `committed-font-binaries`: `fonts/` is build output, committed
  deliberately. A reader then needs no toolchain, and `make validate` can prove the sources still
  produce the same fonts (skill-deck#286).
- Skills baseline divergence `documentation-standard` at `630988bd2dc5cbb23d9d94670556e2782c38d085`: no `docs/rules/`. The rules stay in this file and `docs/`, as in Workbench (owner, 2026-11-28, [#37](https://github.com/martonpaulo/moon-uniform/issues/37)).
- Skills baseline divergence `generated-check` at `630988bd2dc5cbb23d9d94670556e2782c38d085`: `make validate` already regenerates the
  committed output, the fonts compared table by table, since their bytes differ by machine ([#37](https://github.com/martonpaulo/moon-uniform/issues/37)).

Treat these values as stable project decisions. Change an established identifier, license,
visibility, branch policy, versioning model, landing-page contract, agent-automation decision, or
release policy only through an explicit task. That task describes the migration and its downstream effects.

## Route map

Before editing under a path, read the file its row names. A module with rules of its own keeps them in its own `AGENTS.md` of at most 150 lines, beside a `CLAUDE.md` symlink. That module has a row here. This file stays at most 200 lines.

| Path | Read first |
| :--- | :--- |
| `sources/`, `tools/`, `tests/`, `site/`, `fonts/`, `docs/` | `docs/patterns.md` |

## Skills

This repository owns no skills of its own. Every task follows normal skill triggering. If a skill
is ever added, record it here, naming what it owns and defers.

## Agent skill paths

- Product definition: [`docs/product.md`](docs/product.md)
- Research notes: `docs/research/`
- Architecture decision records: `docs/adr/` (create only when a decision needs its rationale recorded)
- Handoffs: `.scratch/handoffs/`
- Prototypes: `.scratch/prototypes/`

Create no empty artifact directories.

## Instruction hierarchy and sources of truth

- Follow the direct task, the most specific applicable scoped instructions, this root file, and then
  general working agreements, in that order.
- Read applicable instructions before changing files.
- Code is evidence of current behavior. `AGENTS.md` is normative for process.
  [`docs/product.md`](docs/product.md) is normative for what the product is and is not.
  [`docs/catalogue.md`](docs/catalogue.md) is normative for what the Moon script contains and where
  each sign comes from. Expose divergence among them. Do not silently resolve it.
- Keep one canonical source for each rule. Secondary documents link to it instead of restating it.
- Do not turn analysis, research, or a read-only audit into implementation without authorization.
- Be direct and evidence-based. State assumptions, uncertainty, risks, tradeoffs, and blockers.
- Ask only when a material decision cannot be discovered safely.
- Give concise progress updates during long-running work.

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
- In documentation and interfaces, use no rocket emoji, tables only for tabular reference and at most
  one alert per section. Write plain international English. Check widths across the whole page, not one viewport.
- Use the recorded `Display name` as the README H1. Every fenced code block created or materially
  edited has an explicit language identifier.
- Maintain `CHANGELOG.md`, since the project intends public releases.
- Preserve third-party licenses, copyright and attribution. `docs/sources.md` is the
  canonical record of what may and may not be redistributed.

## Artifacts and processes

- Temporary is the default. Retention is an explicit exception.
- Remove only temporary files created by the current task. Preserve deliverables, failure evidence
  and anything under `docs/research/`.
- Stop servers and processes started by the task. Leave the user's own processes alone.

## Git and releases

- Follow the recorded branch, commit and push policies: work on `main`, commit and push at the end
  of every task.
- Use Conventional Commits in English, one commit per concern.
- Inspect the staged diff before committing and the outgoing range before pushing. Never commit
  caches, `.venv/`, generated SVGs or secrets.
- Stop before the mutation when the payload holds a credential. Report the file and category without
  printing the value.
- Never force-push. If a commit or push fails, report the exact failure without claiming success.
- For a release: bump `VERSION`, update `CHANGELOG.md`, rebuild every binary from a clean tree, run
  the full validation, tag the commit, then publish. Do not change a version because a build ran.

## Output shape and asking the owner

Shape every message and ask the owner as Workbench's global rules define (`global/AGENTS.md`). The four kinds of request are in the `bench-owner-questions` skill's `references/attention-cards.md`. Do every action your tools allow instead of handing it to the owner. Hand over only what the owner alone can do, as those rules list.

## Durable project learning

At wrap-up, propose recording a learning only when it is verified, specific to this project, likely
to recur, and not already recorded. The `bench-project-standards` skill's `references/durable-learning.md` defines this.

## Completion report

Lead with the outcome. Include what changed and why, files touched, and validation commands with their
actual results. Include warnings, remaining risks, temporary artifacts kept or removed, and commit and
push status. End with the final worktree status, with any unrelated dirty files left untouched.
