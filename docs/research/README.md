# Received research and audits

Material produced **outside this project's own work**, kept as evidence.

An independent audit of version 0.7 was commissioned by the project owner from another AI system and
delivered on 2026-09-05, in Portuguese. Its narrative was not kept: this project's documentation is
English, and everything the audit established is recorded below, in the catalogue and in the commits
that fixed it. What is kept is the machine-readable evidence, which is language-neutral and lets any
finding be re-measured against the version it was made on.

| File | What it is | Received | Language |
|---|---|---|---|
| `moon-review-evidence.json` | The audit's measurements of version 0.7 as it stood on 2026-09-05: shaping outputs, collision pairs, metrics, binary hashes | 2026-09-05 | — |
| `moon-review-evidence.py` | The audit's read-only evidence collector | 2026-09-05 | — |

These files are **not** kept in step with the code, and must not be. They record what was true of
version 0.7 on the day it was audited, which is what makes them an audit trail rather than
documentation. Re-running the collector against a later build will disagree with the JSON, and that
disagreement is the record of what changed. The commit they were taken at no longer exists: the
history was replaced with a single commit before publication, because it carried third-party
reference material and a personal address.

## What was done about the findings

Every technical finding was reproduced, and all eleven were fixed. The commits carry the finding
codes:

| Finding | Outcome |
|---|---|
| F01 English contractions reaching other languages and scripts | Fixed: the lexical features are registered for `latn/ENG` only |
| F02 The 3×3 transport merging letters | Fixed: replaced the geometric sample with an explicit code table, unique by construction |
| F03 The 5×5 Dotty variant merging signs | Fixed: sampling window and composite handling corrected; 26 collision groups became none |
| F04 Boustrophedon reversing glyphs instead of cells | Fixed: lines are composed from Moon cells; reverse lines align to the guide bracket |
| F05 Specimen sheets cropping and omitting content | Fixed: real pagination, calibration ruler, version on every page |
| F06 `;` and `·` contradicting the documented map | Fixed: both follow the documentation; Greek punctuation got its own entries |
| F07 Numeral sign doubling or vanishing | Fixed: a typed numeral sign is not doubled; the fraction rule is bounded; pence implemented |
| F08 The "zero width" glyph occupying a cell | Fixed: zero advance, with a metrics contract in the regression suite |
| F09 Word boundaries not following the repertoire | Fixed: boundary classes are derived from the cmap |
| F10 Stylistic sets not reaching composites | Fixed: every affected composite has its variant |
| F11 `knowledge` not composing as K-LEDGE | Fixed: added as a sourced table entry, without generalising |

The scope limitations the audit asked the project to state plainly (coverage is not language
support, keyboard semantics, a font is not a transcription pipeline, tactile use is unvalidated) are
recorded in [`../../README.md`](../../README.md) and
[`../font-reference.md`](../font-reference.md). The historical leads are recorded in
[`../catalogue.md`](../catalogue.md) §15.5 and [`../sources.md`](../sources.md).
