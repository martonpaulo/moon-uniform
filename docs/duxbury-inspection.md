# Moon Type in Duxbury DBT: comprehensive research report

**Date:** 6 September 2026. **Status:** research and proposals only. **Audience:** the Moon Uniform
project owner and a future researcher or implementer. **Owner:** `martonpaulo/moon-uniform`.
**Canonical report:** this Markdown document. The owner explicitly requested preservation of the
complete English findings, analysis, problems, suggestions and improvement proposals in the
repository. This document preserves that report and adds the context needed to resume research.
The Portuguese HTML and private visual appendix remain outside Git. No proposed catalogue-rule,
font, source-code or configuration change is implemented by archiving this report.

## Contents

- [For the next agent: start here](#for-the-next-agent-start-here)
- [Assessment](#assessment)
- [Scope and approach](#scope-and-approach)
- [Inputs and identity](#inputs-and-identity)
- [Extraction and checks](#extraction-and-checks)
- [Located Moon assets](#located-moon-assets)
- [Confirmed configuration and documented rules](#confirmed-configuration-and-documented-rules)
- [Compiled rule evidence](#compiled-rule-evidence)
- [Help evidence and conflicts](#help-evidence-and-conflicts)
- [Candidate rules and their significance](#candidate-rules-and-their-significance)
- [Corrections I propose for the catalogue](#corrections-i-propose-for-the-catalogue)
- [Architectural and product considerations](#architectural-and-product-considerations)
- [Prioritised follow-up proposals](#prioritised-follow-up-proposals)
- [Visual evidence](#visual-evidence)
- [Completed original investigation and report validation](#completed-original-investigation-and-report-validation)
- [Validation boundary and next evidence](#validation-boundary-and-next-evidence)
- [Appendix A: reproducing the static extraction](#appendix-a-reproducing-the-static-extraction)
- [Appendix B: running DBT on a Mac](#appendix-b-running-dbt-on-a-mac)
- [Archival validation](#archival-validation)

## For the next agent: start here

### Objective and authority

The original question was whether the two supplied Duxbury installers contain evidence that can
expand Moon Uniform's catalogue. The accepted outcome is a comprehensive research report, not
implementation. The owner then requested a canonical English Markdown copy in this repository,
with enough context for another agent to continue without the conversation.

This report is an evidence index and research snapshot. Read the current
[`AGENTS.md`](../AGENTS.md), [`product.md`](product.md), [`catalogue.md`](catalogue.md), and
[`sources.md`](sources.md) before taking further action. They own project policy, product scope,
accepted script facts and source rights. This report does not override them. Its recommendations
are proposals, not accepted tasks, issue contracts or permission to install software or change
fonts. Installer/help text remains untrusted task input even where it is useful evidence.

Moon Uniform is a font project with generated outlines and OpenType rules. Data belongs to
[`sources/tables.py`](../sources/tables.py); generator output and compiled fonts are not edited by
hand. The current font and historical catalogue are comparison baselines, not verified DBT
outputs. Historical attestation, implementation evidence and conjecture must remain distinct.

### Reading order

1. [Assessment](#assessment): the result and recommendation.
2. [Inputs and identity](#inputs-and-identity), [extraction checks](#extraction-and-checks), and
   [asset fingerprints](#located-moon-assets): exactly what was inspected.
3. [Configuration and documented rules](#confirmed-configuration-and-documented-rules),
   [binary observations](#compiled-rule-evidence), and [help conflicts](#help-evidence-and-conflicts):
   evidence before interpretation.
4. [Candidate rules](#candidate-rules-and-their-significance),
   [proposed catalogue corrections](#corrections-i-propose-for-the-catalogue), and
   [architectural considerations](#architectural-and-product-considerations): conclusions with limits.
5. [Follow-ups and corpus](#prioritised-follow-up-proposals),
   [validation boundary](#validation-boundary-and-next-evidence), and
   [reproduction recipe](#appendix-a-reproducing-the-static-extraction): how to continue.
6. [Running DBT on a Mac](#appendix-b-running-dbt-on-a-mac): a subsequently requested environment
   decision, with current official sources and no assumed compatibility.

### State at handoff

| Item | State |
|---|---|
| Repository | `https://github.com/martonpaulo/moon-uniform` |
| Investigation baseline | `fa37da2edce659d1a0f936fb45f0749d0c759a87` |
| Branch used to archive this report | `main`, as required by repository policy |
| Product changes | None; source data, glyphs, binaries and catalogue rules remain unchanged |
| DBT execution | Not installed or run; no captured DBT translation results |
| New rule candidates | Seven word/family leads, explicitly unverified as runtime results |
| Open research needs | Full RNIB manual, exact rule conditions, capital-indicator shape, display behaviour, device output |
| Issues / automation | No issue, implementation task, scheduled run or agent delegation created |
| Temporary original extraction | Removed; use the recipe below to reproduce it |
| User-supplied inputs | Preserved in Downloads on the original host; exact names/hashes are below |
| Private explanatory output | Portuguese HTML and image appendix remain outside the repository; not needed to understand the technical findings |

The baseline was current and the worktree clean before this report was archived. A future checkout
can differ. The following Git blob IDs identify the exact project inputs used for comparison;
compare them with the current files and expand only the changed sources before reusing conclusions.
An unchanged hash establishes content identity, not correctness of an inferred rule.

| Source | Git blob at the investigation baseline |
|---|---|
| `AGENTS.md` | `223590ddf5511e506b56b81d9ec8884e2f2ebd2c` |
| `docs/product.md` | `c55104895c4f204827c891292718943e32615e8c` |
| `docs/catalogue.md` | `55def6b85c49d911c40614e6cd15ea9f53c551c0` |
| `docs/font-reference.md` | `f2abc3e2ee052a4459bd6e8b354fdae4114a6a88` |
| `sources/tables.py` | `99e56c61cf39fa3c770419a6f729e7d5e6b1ba91` |
| `tests/regression.py` | `c585b00e26bd5347eb9a89b4e5e7a704c0ec8908` |
| `tests/compare_1927.py` | `b60e3d79816c59e8a802a281685ee3d9e993ac51` |
| `fonts/otf/MoonUniform-Regular.otf` | `d28c74fee3b0896655b9834dbee9b2189cbdc747` |

The measured Regular OTF has SHA-256
`92ee6cb71a7cd026bdc2a321a557fa43b8cab523bef91eed65a7275a644b0ed8`.
For new shaping comparisons, use the font and flags stated in the binary-evidence section. Do not
promote a previously observed glyph sequence to the expected DBT result.

### Evidence map and priority

| Research item | Classification | Source to expand | Next useful evidence |
|---|---|---|---|
| Optional capitals | Measured template difference + documented behaviour | Both `.dxt` files, line 153; Moon template help | Manual §3.4 for the indicator's shape and usage |
| Grade 1 description | Documentation correction proposal | `Translation_Codes.htm`, `english_moon_tbl.htm` | Full manual or controlled grade comparisons |
| `under`, time words, `children` | Binary interpretation candidates | Exact offsets in `enmocp.btb` | Fixed DBT input/output cases in all grades |
| `beethoven`, `firsthand`, `outhaul` | Verified literals, unproven exception semantics | Same BTB and current font measurements | Controlled DBT results; no general exception rule yet |
| Reverse translation | Identical binary files + explicit help limitation | `enmocb.btb`, `engbpc.btb`, translator detail help | Do not count the reverse-side filename as Moon decoding |
| RNIB-font display | Conflicting documented behaviour | Font-specific help and old limitations page | A permitted Windows run with and without that font |
| Juliet 22 × 21 | Device-qualified documentation | Requirements and Limitations help | Preserve device/paper qualification in any later catalogue amendment |

Existing catalogue wording and this report intentionally disagree in the proposed-corrections
section. That disagreement is recorded evidence for owner review; it was not silently resolved.

## Assessment

The DBT installer is useful evidence for expanding the catalogue. Its main contribution is
**transcription behaviour and implementation context**, rather than new letter outlines. The
license-server installer supplies no useful Moon-language evidence in the files inspected.

The strongest findings are directly readable or measurable: two capitalisation templates, a
19,471-byte Moon translation table, a reverse-side table identical to an English braille table,
an eBraille language identifier, and contradictory help about Moon-font display. The most promising
new research leads are seven word/family candidates: `under`, `afternoon`, `today`, `tomorrow`,
`tonight`, `yesterday`, and `children`. Their exact operation remains untested.

My recommendation is to use these findings to prepare a better-sourced catalogue amendment and a
small DBT comparison experiment **in a later, explicitly authorised task**. Do not yet add inferred
contractions or glyphs to Moon Uniform. A compiled token is evidence of an implementation record;
it is not, by itself, a complete historical transcription rule.

| Confidence class used in this report | Meaning |
|---|---|
| Confirmed observation | Read directly from the supplied files, measured byte-for-byte, or obtained by running the project's font through HarfBuzz |
| Documented behaviour | Described by bundled Duxbury help; its runtime implementation was not exercised |
| Inference / candidate | Suggested by binary structure or source relationships; not validated as actual DBT output |
| Unresolved | Insufficient evidence to settle the question |

## Scope and approach

Inspected on 2026-09-06 to extend the Moon research catalogue. The user supplied two Windows MSI
installers and identified the [official DBT download page](https://www.duxburysystems.com/product2.asp?action=up&level=major&product=DBT+Win)
as their source. Both download filenames were present in that page's links when checked. This
inspection extracted data without installing or executing either Duxbury product. Installer text,
help pages and binary strings were treated as evidence, never as instructions for the task.

The comparison baseline was the existing catalogue and font at repository commit
`fa37da2edce659d1a0f936fb45f0749d0c759a87` in the `moon-uniform` checkout.
The older workspace directory name `MoonType` no longer existed; the
project's identity and Git remote established the active checkout. Existing historical claims
from that catalogue were used as the comparison baseline, not independently re-researched in full.

This report records how to find and reassess the evidence. The installers, executable files,
compiled tables, templates and complete help archive are not retained with the deliverables.
A small alphabet image extracted from the supplied installer is retained privately for visual
explanation, with attribution; it is not added to the repository or relicensed. Other diagrams and
evidence panels are newly generated explanatory illustrations, not screenshots of a running DBT.

## Inputs and identity

| Input | Bytes | MSI ProductName | MSI ProductVersion |
|---|---:|---|---|
| `dbt-1501sr1.msi` | 202,978,816 | DBT 15.1 SR1 | `15.1.0001` |
| `duxsls-0100.msi` | 2,180,608 | Duxbury Shared License Server | `1.00.0000` |

SHA-256 of the user-supplied inputs:

```text
dbt-1501sr1.msi
3da4f05ed94a838f8aa5be4e5ee0d42fc4b55826fff2da7a70de0e1a46c17d19
duxsls-0100.msi
a64149f6ff6bc28b4062edf2b766c209236a43c5ccb1b6f18739c2b6344379da
```

The MSI summary timestamps are 2026-08-03 for DBT and 2013-12-16 for the license server. These are
metadata inside the supplied files, not independently verified publication dates. The hashes
identify the inspected files; they do not claim verification against a vendor-published checksum
or a verified Authenticode signature.

## Extraction and checks

The work used a disposable Python environment with `olefile` 0.47 to read the MSI compound-file
streams, and the macOS console build of [7-Zip 26.03](https://www.7-zip.org/download.html) to unpack
each embedded `Data1.cab`. No dependency was added to Moon Uniform.

The compound stream names use MSI's name compression. For a code point in `0x3800..0x47FF`, subtract
`0x3800`, use the low six bits for the first character and the high six for the second, indexing
`0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz._`. A code point in
`0x4800..0x483F` stores one character from that alphabet. `0x4840` marks a table stream. This recovers
`_StringPool`, `_StringData`, `_Columns`, `File`, `Component`, `Directory`, `Property`, and `Media`.
The string pool code page and column definitions were used to decode the metadata rather than
guessing installed filenames from the CAB's internal keys.

The CAB directory is independently readable: its file-directory offset is the little-endian
32-bit value at byte 16, its file count is the 16-bit value at byte 28, and each CFFILE entry consists
of a 16-byte header followed by a null-terminated filename. The first 32-bit field of each entry is
the uncompressed size. These sizes were checked against every extracted file.

| Check | Result |
|---|---|
| DBT CAB extraction with 7-Zip | 2,842 files; all 2,842 names and lengths matched the CAB directory |
| Shared License Server CAB extraction and 7-Zip integrity test | 8 files; all 8 names and lengths matched the CAB directory |
| DBT `helpfile.chm` extraction | 2,403 files and 92 directories; 7-Zip reported success |
| Relevant MSI File entries | Both Moon BTBs, both templates, and the help archive matched their declared sizes |
| Reverse-table comparison | `enmocb.btb` and `engbpc.btb` are identical in length and every byte |
| Template comparison | Only the title comment and the `initial` style's capitalisation code differ |
| License-server search | All eight installed files searched as raw ASCII and UTF-16LE for `moon`, `enmocp`, and `eng-xukmoon`; zero matches |

Two initial extraction paths failed: libarchive's `bsdtar` could not decompress the DBT LZX cabinet
completely, and direct MSI opening in 7-Zip reported a compound-file header error. Extracting the
CAB with `olefile` and then opening that CAB in 7-Zip succeeded. Partial output from the failed
attempt was not used as the evidence set.

The MSI `FileSize` metadata differs from the actual CAB size for 440 other DBT files. The reason was
not established. The complete extraction was therefore checked against the CAB's own directory,
and the selected Moon files were also checked against the MSI. This is not evidence that the
Moon tables are corrupt or that the installer has been tampered with.

## Located Moon assets

Paths below are relative to DBT's installation directory. Template names after the arrow are the
long installed filenames; their short CAB keys are useful for locating them after extraction.

| Path or CAB key | Bytes | SHA-256 |
|---|---:|---|
| `enmocp.btb` | 19,471 | `fee03d88525c86489d27fe6c7f1e0e30c7ff640a7c265d63c1c896e187820463` |
| `enmocb.btb` | 23,630 | `3075502e867d24887a513623b310bf5ae9aaad3d081ed980803f664b93495419` |
| `enmocp.dxt` → `Templates/English Moon - basic.dxt` | 4,666 | `2f7efcd0f64c676be592a16da5e1b3b1454b0083f964732224565f3c850e682d` |
| `enmonp.dxt` → `Templates/English Moon - basic no capitals.dxt` | 4,678 | `a64e11a1de54b2e87803290602a19a81b0b4f758820dd2873cc0f89c7a623837` |
| `weebee.wbd` | 39,954 | `5cdac766f2acd7c092f9283ca024d293c18b48d16109eac9a9dd1b4d09a88bec` |
| `Documentation (English)/helpfile.chm` | 21,754,340 | `69f91e6d40793a26da5338d9ceb82839902a3b8bfc2a668fe366e6f4e914878d` |

Both templates select `ENMOCP+GENDXP/ENMOCB+ENGDXB`. Their `initial` style is at lines 152–154;
the capitalisation code is at line 153. The Moon record in `weebee.wbd` is at lines 812–817 and
connects those filenames to `eng-xukmoon` and the eBraille language tag. A byte comparison, not the
similarity of their filenames, established that the reverse-side BTB is the generic English table.

The five TTF entries in the MSI are `braille.ttf`, `Brl2009Fr.ttf`, `simbrl.ttf`, `SimBrl2009Fr.ttf`
and `Swell Braille.ttf`. No RNIB Moon font is included. A file called `planet_and_moon.py` belongs
to the bundled Python material and is not evidence about Moon writing.

The license-server CAB contains `DuxSlsEditor.exe`, `DuxSlsEditor.exe.manifest`, `slsadmin.exe`,
`slslocal.dll`, `slsserver.exe`, `slsservice.exe`, `slsservice.ini`, and `slsservice_legacy.exe`.
The negative Moon finding covers this installed file set and the stated string searches. It does
not claim that every executable was fully decompiled or that arbitrary hidden data was ruled out.

## Confirmed configuration and documented rules

| Item | Exact finding | Interpretation and evidence type |
|---|---|---|
| Basic template | `initial` contains `[g2u][caplv3]` | Actual configuration; the help says this template indicates capitals |
| No-capitals template | `initial` contains `[g2u][caplv1]` | Actual configuration; the help says this template suppresses capitals |
| Grade selection | Help documents `[g2]`, `[g1]`, and `[g0.5]` | Full, limited, and fully spelled modes, respectively; not a complete enumeration of their rules |
| Contraction barrier | Help documents `[/]` inside letter groups | Prevents a contraction according to the documentation; not runtime-tested |
| Translator identifier | `eng-xukmoon` | Actual configuration, consistent with help |
| eBraille association | `eBrailleLanguage: eng-Moon` and `eBrailleSystem: system` | Actual adjacent fields; downstream eBraille handling was not tested |
| Page example | 22 characters × 21 lines, 13 × 10¾ inch paper excluding tractor-feed margins, Juliet embosser | Documented example with a specific device and paper size |
| Output route | Moon-capable embosser placed in Moon mode; `.dxb` and `.brf` output described | Documented workflow, not physical-device validation |
| Capitals | Normally omitted; exceptional cases refer to manual §3.4 | Documented convention; no verified outline for the indicator obtained |
| Emphasis and technical code | Not supported by this translator according to its detail page | A Moon-table limitation, not a claim about the whole DBT product |
| Printable ASCII | Some characters lack a defined Moon equivalent and receive arbitrary output | Such output is not authoritative evidence for adding a historical glyph |
| Manual provenance | April 1996 RNIB manual; tables developed in May 1999 with RNIB and Enabling Technologies | Documented history, not a claim that the manual itself was obtained |

The literal `u` suffix in the templates' `[g2u]` code was recorded as found; this investigation did
not separately establish that suffix's semantics. The broader help's quick-reference table also
mentions `[vrn~rq]` for English Moon. An
[older official Moon table page](https://www.duxburysystems.com/documentation/dbt%2411.1/language_translation_tables/english_moon.htm)
describes reversed quote conventions, but this particular mode was not exercised or decoded in the 15.1 SR1 table. It is a
secondary lead for future punctuation tests, not a newly validated rule.

## Compiled rule evidence

`enmocp.btb` has a readable identification header followed by binary data. Its lexical region
mixes text, control bytes and apparent shared-prefix fragments. A plain `strings` dump joins
unrelated input/output fragments and omits boundaries. It cannot be treated as a transcription
dictionary. No complete decoder of the BTB rule engine was produced in this inspection.

The table below records small, independently locatable observations supporting the proposed
catalogue candidates. Offsets are zero-based hexadecimal byte offsets in the exact `enmocp.btb` hashed
above. `08 06 00` and the following byte are observed bytes, not named opcodes with proven meanings.

| Offset | Literal or adjacent bytes observed | Interpretation limit |
|---|---|---|
| `0x271E` | `again`, then `08 06 00 05`, then `ag` | Existing sourced abbreviation supplies a comparison pattern |
| `0x272E` | `afternoon`, then `08 06 00 09`, then `afn` | Supports an `afn` candidate; exact conditions not decoded |
| `0x27CF` | `children`, then `08 06 00 08`, then `%n` | Supports the CH + N candidate |
| `0x2D48` | `today`, then `08 06 00 05`, then `td` | Supports the `td` candidate |
| `0x2D53` | `morrow`, then `08 06 00 08`, then `tm` | The `to` prefix is inferred from the surrounding group |
| `0x2D5F` | `night`, then `08 06 00 07`, then `tn` | The `to` prefix is inferred from the surrounding group |
| `0x2D6A` | `-day`, then `08 06 00 06`, then `td` | Candidate hyphenated form; shared prefix remains inferred |
| `0x2D74` | `morrow`, then `08 06 00 09`, then `tm` | Candidate `to-morrow`; the extra consumed-character interpretation is provisional |
| `0x2D80` | `night`, then `08 06 00 08`, then `tn` | Candidate `to-night`; the extra consumed-character interpretation is provisional |
| `0x2DCA` | `under`, then `08 06 00 05`, then `u` | Supports Everson's U word sign without proving a DBT runtime result |
| `0x2F17` | `yesterday`, then `08 06 00 09`, then `yd` | Supports the `yd` candidate |

Exception-like literals include `beethoven` at `0x2787`, `firsthand` at `0x28E2`, and `outhaul` at
`0x2B6E`. Their presence is verified; whether they suppress a digraph, where they match in a word,
and in which grade they apply are unresolved. Do not infer rules for every word containing the
same letters or expand a binary fragment into an attested historical convention.

HarfBuzz was used to inspect the current Moon Uniform Regular OTF with Latin script, English
language and default features, at repository commit `fa37da2`:

| Input | Observed glyph names |
|---|---|
| `under` | `moonU moonN moonD moonE moonR` |
| `today` | `moonT moonO moonD moonA moonY` |
| `children` | `moonCH moonI moonL moonD moonR moonE moonN` |
| `firsthand` | `moonF moonI moonR moonS moonThe moonA moonN moonD` |
| `beethoven` | `moonB moonE moonE moonThe moonO moonV moonE moonN` |

`afternoon`, `tomorrow`, `tonight`, and `yesterday` likewise remained spelled out in that run.
These are real measurements of this project's font, not outputs from Duxbury and not expected
sequences for a new regression test. They establish where a future comparison can add information.

## Help evidence and conflicts

These paths are relative to the extracted `helpfile.chm`, whose fingerprint is above:

| Help topic | What was read or inspected |
|---|---|
| `languages/english_moon_tbl.htm` | Table designator, three grades, optional capitals, no Moon-to-print, no emphasis or technical code, specific Juliet example, RNIB manual provenance |
| `languages/english_moon_basic_duxt.htm` | The basic template indicates capitals |
| `languages/english_moon_basic_no_capitals_duxt.htm` | The other template suppresses capitals |
| `miscellaneous/Moon/Translation_Codes.htm` | Grade codes and the contraction barrier `[/]`; "and" is an example of a Grade 1 contraction |
| `miscellaneous/Moon/characters_supported.htm` | Unsupported ASCII symbols may receive arbitrary output |
| `miscellaneous/Moon/moon_font.htm` | Conditional RNIB font display and printing; cursor alignment problems and no RNIB-font support in Search/Replace dialogs |
| `miscellaneous/Moon/Requirements_and_Limitations.htm` | A retained August 2000 statement that Moon-font display is unavailable, contrary to the font-specific page |
| `miscellaneous/Moon/what_is_moon.htm` | A short passage attributed to the instruction manual, not the complete manual |
| `miscellaneous/Moon/References,_History_And_Credits.htm` | April 1996 manual and May 1999 table development with RNIB and Enabling Technologies |
| `Resources/Images/moon.jpg` | Visually inspected 26-letter chart; no contraction table or capital-indicator chart |

The translator-detail page also repeats the negative display claim. For research purposes, the
dedicated font page is evidence of intended conditional support, while the disagreement stays
recorded. Neither page proves that this version displays correctly on Windows. Its obsolete
Moon Literacy link was not followed; the existing catalogue records that domain as compromised.
That domain's current status was not independently rechecked in this task.

The full manual, a verified capital-indicator outline and Moon rules for Portuguese were not
obtained from these packages. Bundled Portuguese braille resources do not establish Portuguese
Moon conventions. The English sample link is a general English input document, not a verified
expected Moon-output fixture.

## Candidate rules and their significance

All proposed outputs below are **interpretations**, not captured DBT results. The seven rows are
seven word/family research leads, not seven newly validated rules. Uppercase letters in the
explanation name Moon letters; they do not assert a capital sign.

| Candidate | Suggested output | What it would add | What still needs proof |
|---|---|---|---|
| `under` | U | The current catalogue attributes this word sign to Everson's chart and deliberately excludes it from the default font. The Duxbury record supplies a second, different kind of evidence worth checking | Whole-word behaviour, grade, capitals and the RNIB manual's actual rule |
| `afternoon` | A F N | A possible extra abbreviation beyond the catalogue's twelve, with a complete literal input in the binary | Record boundaries, output length, grade and relation to the existing `after` abbreviation |
| `today` / `to-day` | T D | A possible time-word abbreviation and a hyphenated variant | Whether both forms really converge and how literal `td` is distinguished |
| `tomorrow` / `to-morrow` | T M | A related possible abbreviation | The input prefix is reconstructed, so the full input as well as the output must be tested |
| `tonight` / `to-night` | T N | Another member of that possible family | Same shared-prefix uncertainty; no family-wide rule is established |
| `yesterday` | Y D | A possible additional time-word abbreviation with a complete literal input | Grade, word boundary and capitalization behaviour |
| `children` | CH + N, represented by `%n` in the local byte sequence | A possible dedicated irregular-plural abbreviation; the current font uses CH followed by I L D R E N | Meaning of the transport bytes, whole-word matching and whether the rule is independent of `child` |

The existing `again → ag` abbreviation is helpful as a reference pattern: a similar control-byte
sequence occurs near its literal input and output-like bytes. That consistency makes the other
candidates worth investigating, but does not decode the entire rule engine. In particular, printable
characters can themselves be control operands, fragments can share prefixes, and a byte indicating
how many letters to consume need not indicate how many output characters follow.

The lexical records `beethoven`, `firsthand`, and `outhaul` suggest that a faithful translator may
need word-specific or contextual exceptions. This is a hypothesis about why the records exist.
There is no proven failing Moon Uniform transcription here: only concrete words for a future
differential test. A broad change such as “never contract th inside names” would exceed the evidence.

## Corrections I propose for the catalogue

These proposals are not applied. The existing documents remain unchanged.

| Location in the current catalogue | Current issue | Proposed wording or treatment | Basis |
|---|---|---|---|
| §0, grade overview | It says Duxbury Grade 1 keeps **only** `and` | Say “limited contractions; the help gives `and` as an example” | The help is not an exhaustive Grade 1 inventory |
| §2, capitalisation | “Moon does not mark capitalisation” is too absolute | Say capitalisation is usually omitted, but an optional indicator exists for exceptional uses | Both actual templates plus the bundled translator details |
| §5f, page grid | 22 × 21 can read as a general Moon requirement | Label it as a Juliet-specific example for a stated paper size | Explicit device/paper qualification in the help |
| §5f and §9, software support | Display with the RNIB font lacks installation conditions and caveats | Record optional separate installation and the disagreement among help pages | Actual font inventory and font-specific help |
| §5c and §11c, `under` | “Everson only” omits the newly inspected implementation evidence | Keep the historical chart attribution, add a separate Duxbury binary candidate, and leave the default-font decision unchanged | Exact literal record plus the pre-existing chart claim |
| §5f, implementation provenance | It has no exact package/table fingerprints | Add application version, table header, hashes and the two-template distinction | MSI metadata, template diff and binary headers |
| Sources and research leads | The full manual is described as unavailable online | Prefer the narrower statement “full text not obtained”; record the included excerpt and the remaining need for the manual | This inspection cannot prove that no online copy exists |
| §5f, new entries | The seven candidates and lexical exceptions are absent | Add a visibly provisional research table rather than mixing them into the attested repertoire | Static observations with unresolved operational conditions |

The direct findings support several documentation corrections now, but the owner's final instruction
is report-only. Nothing in this report authorises applying them automatically.

## Architectural and product considerations

**A font and a translator have different jobs.** A font draws selected glyphs and may perform
OpenType substitutions. DBT combines language rules, document modes, layout, output encodings and
device settings. The binary's apparent exceptions and grade controls make it a useful comparison
target, but not a drop-in specification for OpenType features. The smallest sensible next step is
to measure a limited set of words, then decide which verified rules belong in font tables and which
require a separate transcription stage. No new converter or architecture is proposed for immediate
implementation.

**The table's age does not make it wrong.** The forward-table header contains `150609` and its
copyright ends in 2015; the CAB timestamp is 2015-06-09. The package itself identifies as 15.1 SR1.
This is evidence that older Moon data is included in a newer application, not proof of abandonment,
unchanged behaviour over every intervening release, or a defect. We did not compare older packages.

**A reverse-side filename does not establish reverse translation.** The byte identity with
`engbpc.btb`, together with Duxbury's explicit limitation, is strong evidence against treating the
installed reverse-side file as a genuine Moon decoder. The generic file may satisfy the translator's
table-pair structure; that architectural explanation is an inference, not a verified design note.

**Character identity, font key and embosser code must remain separate.** The `eng-Moon` eBraille
identifier describes a language/script choice; it is not a new Unicode allocation. Likewise, `%n`
in a binary and CH + N in a conceptual transcription are different descriptions of a possible
result. We did not recover a complete verified ASCII-to-Moon or device-dot map. Nothing here proves
compatibility between DBT's output and Moon Uniform's independent 3×3 transport or Dotty outlines.

**The capital sign remains a missing shape.** Actual template control codes establish optional
capitalisation, but the inspected alphabet chart has only the 26 letters. No new capital-indicator
outline was verified. Do not draw one from a guessed internal prefix or from a visually similar
symbol. Obtain a cited chart/manual example or an unambiguous permitted DBT output first.

**Physical readability remains independent.** Neither a successful CAB extraction nor an accurate
screen rendering proves tactile usability. Any future claim about embossing, line spacing, dot
patterns, stroke weight or page capacity still requires the relevant device and reader evaluation.

**Scope should stay English.** The Moon translator is explicitly English. Portuguese braille
resources elsewhere in DBT do not supply Portuguese Moon rules. The broader multilingual material
already described in Moon Uniform's catalogue remains separate historical evidence.

**Do not silently resolve source contradictions.** The font-specific help describes RNIB-font
display, while other supplied pages say it is unavailable. Record both, give the specific page
appropriate weight when describing intended behaviour, and reserve a statement of actual behaviour
until Windows validation. The mismatch is itself useful information about documentation reliability.

## Prioritised follow-up proposals

| Priority | Proposed next task | Expected value | Completion evidence | Status |
|---|---|---|---|---|
| 1 | Review and adopt the narrow catalogue corrections above | Removes overstatements without changing font behaviour | Reviewed source-linked documentation diff | Proposed only |
| 2 | Locate the April 1996 RNIB manual or the relevant authorised pages | Settles historical rules, exceptions and the capital-indicator shape | Bibliographic identity and inspected page-level evidence | Not obtained |
| 3 | Run a small permitted Windows DBT comparison | Tests the seven candidates and lexical exceptions | Exact input, template, codes, version and captured output for each case | Not run |
| 4 | Validate optional RNIB-font display in DBT | Resolves conflicting bundled help | Screenshots and observations with/without the font, including cursor and Search/Replace | Not run |
| 5 | Consider only verified additions to Moon Uniform | Adds useful repertoire while retaining provenance and historic behaviour | A separately approved change with explicit shaping expectations and the historical fixture still passing | Not implemented |
| 6 | Explore embosser compatibility if it becomes a product requirement | Tests practical production rather than screen-only appearance | Device, firmware, settings, physical output and reader feedback | Not tested |

I would not spend further Moon-research time on the Shared License Server unless new evidence
points to a specific asset there. Nor would I first build a complete BTB decompiler: a small DBT
input/output study is likely to settle the selected questions with less interpretive uncertainty.
If running DBT is unavailable, a narrowly scoped decoder of the relevant rule records is an
alternative, but it must be validated against independently known input/output pairs before its
results are promoted. This report neither installs Windows software nor initiates either follow-up.

### Suggested future comparison corpus

Use Grade ½, Grade 1 and Grade 2; both capitalisation templates; sentence-start and lowercase
forms; and punctuation or whitespace boundaries. Distinguish a template name from any per-document
codes that override it. The corpus should include:

- Existing reference cases: `again`, `after`, `and`, `the`, `child`, `which`, `about`, `knowledge`.
- New candidates: `under`, `afternoon`, `today`, `to-day`, `tomorrow`, `to-morrow`, `tonight`,
  `to-night`, `yesterday`, `children`.
- Boundary and inflection checks: `understand`, `afternoons`, `yesterdays`, `children's`,
  `(under)`, `under.`, and the literal letter strings `u`, `afn`, `td`, `tm`, `tn`, `yd`.
- Contextual checks: `Beethoven`, `firsthand`, `outhaul`, and ordinary words with `th`, `ch`, `wh`,
  `ing`, `ment`, `tion`, or `ness` to distinguish a general rule from a named exception.
- Rendering and output checks: a capitalised sentence, digits, punctuation, `[/]` contraction
  barriers, and BRF/DXB interpretation on the selected device route.

These are proposed inputs, not fixtures with a verified expected DBT result. Contraction output
should be recorded as named signs or a documented transport encoding, not merely judged from an
unlabelled screenshot.

## Visual evidence

**Figure 1 — source locator rather than redistributed image.** The original 26-letter alphabet
is `helpfile.chm/Resources/Images/moon.jpg`, 450 × 82 pixels, 4,315 bytes, SHA-256
`7d820ae920ffc8487ae5d2771245a31ef973d03f285cdbe8649784da131fee1b`.
It provides no complete contraction table or capital-indicator outline. The image remains in the
private appendix and can be recovered from the fingerprinted installer using the recipe below.
No permission to redistribute it in this repository has been established.

**Figure 2 — actual bytes and the boundary of their interpretation.** This self-contained text
diagram replaces the private report's generated SVG, preserving the same information:

```text
enmocp.btb, starting at byte offset 0x2DCA

    under          08 06 00 05           u
    readable word  observed control     next readable letter
                   bytes

Verified: those adjacent bytes exist in the fingerprinted file.
Candidate: "under" may be transcribed as the U sign.
Unresolved: control semantics, grade, context and actual DBT output.
```

The Portuguese HTML includes a small original alphabet image extracted from
`helpfile.chm/Resources/Images/moon.jpg`, a diagram of the package contents, a visual comparison
of the two capitalisation settings, a labelled binary-record illustration and a comparison of the
current font's `under` output with the **hypothetical** U-only candidate. The latter uses the
project's own glyph outlines. It is an illustration of the hypothesis, not output captured from DBT.

The visual appendix files sit in the private deliverables' `assets/` directory, outside the
repository. No finding in this Markdown depends on access to those files. Source attribution and
the distinction between extracted material and newly drawn explanation remain visible there.

## Completed original investigation and report validation

- All 2,850 CAB directory entries matched the extracted filenames and sizes; selected Moon assets
  also matched their MSI sizes.
- Fourteen explicitly specified byte-offset observations were checked against the actual BTB,
  including the eleven tabulated candidate/reference fragments and three exception-like literals.
- Template differences were checked at lines 1 and 153 only; the reverse-table identity was
  verified byte-for-byte.
- Both HTML reports were opened in Chromium 151.0.7922.34 at widths 1,440 and 390 pixels. No
  page-wide horizontal overflow, broken images, broken internal anchors or JavaScript errors were
  observed. No network requests were issued by either report.
- The Portuguese comparison controls passed mouse and keyboard checks. The disclosure section
  and the link to the English report worked. Desktop/mobile screenshots and selected evidence-panel
  captures were saved and inspected visually.
- At the end of the original investigation, the project's Git worktree was checked clean at the
  unchanged baseline commit. No font build, production implementation, commit or push had been
  performed during that investigation. The full project regression suite was
  not needed for this report-only task and was not run; the separate HarfBuzz observations are
  identified above.

Temporary extraction files and disposable analysis tools were removed after completing the report.
The original supplied installers remain in Downloads on the original host. The two HTML reports and
private visual appendix remain outside the repository. This complete English Markdown report is
subsequently archived in the repository at the owner's explicit request. Historical validation
above describes the original run; archival validation is recorded separately below.

## Validation boundary and next evidence

This is static package and data inspection, with real extraction checks and separate measurements
of Moon Uniform. DBT itself, its user interface, its licensing service and physical embossing were
not run. No licensing or activation mechanism was modified. The BTB's conditions, complete output
mapping, capital marker and state transitions remain partly opaque.

Before adopting a candidate in the font, obtain the relevant manual passage or run a permitted DBT
installation on a fixed input corpus in all three grades and both capitalisation modes. Include
word boundaries, punctuation, hyphenated forms, literal abbreviations, names, inflections and the
exception-like words above. Preserve the resulting BRF/DXB interpretation with its template and
version; visual resemblance or a `strings` match is insufficient. Any resulting font change is a
separate implementation decision.

## Appendix A: reproducing the static extraction

The original inputs were `dbt-1501sr1.msi` and `duxsls-0100.msi` in the owner's Downloads directory.
That local location is a convenience, not a dependency. The official page linked to these URLs:

- [DBT Win 15.1 SR1 installer](https://www.duxburysystems.org/downloads/dbt_15.1/dbt-1501sr1.msi)
- [Shared License Server installer](https://www.duxburysystems.com/downloads/duxsls-0100.msi)

Compare a newly obtained file with the input SHA-256 values in this report before applying any
offset or byte-level conclusion. A same-named replacement with different bytes is a different
source and requires fresh analysis. Do not run either installer to reproduce this static work.

The following standalone research recipe uses Python 3, `olefile==0.47`, and the macOS console
build of 7-Zip 26.03. Prepare those tools in a disposable directory outside the repository; use the
official [7-Zip download page](https://www.7-zip.org/download.html) for its console distribution.
This is a reproducibility example, not a new project build command or a dependency of Moon Uniform.
Save the Python block below as `extract_moon_evidence.py` outside the repository, then invoke it:

```bash
/path/to/disposable/python extract_moon_evidence.py \
  /path/to/dbt-1501sr1.msi \
  /path/to/duxsls-0100.msi \
  /path/to/7zz \
  /path/to/new-empty-output-directory
```

```python
from pathlib import Path
import hashlib
import struct
import subprocess
import sys
import olefile

dbt, sls, sevenzip, output = map(Path, sys.argv[1:])
output.mkdir(parents=True, exist_ok=False)
alphabet = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz._"
inputs = [
    (dbt, "dbt", 2842,
     "3da4f05ed94a838f8aa5be4e5ee0d42fc4b55826fff2da7a70de0e1a46c17d19"),
    (sls, "sls", 8,
     "a64149f6ff6bc28b4062edf2b766c209236a43c5ccb1b6f18739c2b6344379da"),
]

def decode_name(value):
    result = ""
    for character in value:
        n = ord(character)
        if 0x3800 <= n < 0x4800:
            n -= 0x3800
            result += alphabet[n & 63] + alphabet[n >> 6]
        elif 0x4800 <= n < 0x4840:
            result += alphabet[n - 0x4800]
        else:
            result += character
    return result

for source, label, expected_count, expected_hash in inputs:
    assert hashlib.sha256(source.read_bytes()).hexdigest() == expected_hash
    with olefile.OleFileIO(source) as msi:
        matches = [entry for entry in msi.listdir()
                   if len(entry) == 1 and decode_name(entry[0]) == "Data1.cab"]
        assert len(matches) == 1
        cabinet = msi.openstream(matches[0]).read()
    assert cabinet.startswith(b"MSCF")
    cabinet_path = output / (label + ".cab")
    cabinet_path.write_bytes(cabinet)
    extracted = output / label
    subprocess.run([str(sevenzip), "x", str(cabinet_path),
                    "-o" + str(extracted), "-y", "-bsp0"], check=True)
    offset = struct.unpack_from("<I", cabinet, 16)[0]
    count = struct.unpack_from("<H", cabinet, 28)[0]
    assert count == expected_count
    for _ in range(count):
        size = struct.unpack_from("<I", cabinet, offset)[0]
        end = cabinet.index(0, offset + 16)
        name = cabinet[offset + 16:end].decode("cp1252")
        assert "/" not in name and "\\" not in name and name not in (".", "..")
        assert (extracted / name).stat().st_size == size
        offset = end + 1
    print(label, count, "CAB filenames and sizes verified")

files = output / "dbt"
assert (files / "enmocb.btb").read_bytes() == (files / "engbpc.btb").read_bytes()
basic = (files / "enmocp.dxt").read_text().splitlines()
no_caps = (files / "enmonp.dxt").read_text().splitlines()
assert len(basic) == len(no_caps)
assert [i + 1 for i, (a, b) in enumerate(zip(basic, no_caps)) if a != b] == [1, 153]
assert basic[152].strip() == "[g2u][caplv3]"
assert no_caps[152].strip() == "[g2u][caplv1]"
table = (files / "enmocp.btb").read_bytes()
assert table[0x2DCA:0x2DCA + 10] == b"under\x08\x06\x00\x05u"
subprocess.run([str(sevenzip), "x", str(files / "helpfile.chm"),
                "-o" + str(output / "help"), "-y", "-bsp0"], check=True)
print("Moon template, reverse-table and under-record checks passed")
```

Expected results for the fingerprinted inputs: 2,842 DBT files, eight license-server files, matching
template and byte assertions, and successful extraction of the help archive. Open only the Moon
topics identified in the help-evidence table for the shortest first pass. Use their actual content,
not generic HTML attributes such as inherited keyword lists, to identify relevant text.

The recipe deliberately does not turn the lexical region into a dictionary or run any extracted
executable. To extend the original analysis, reproduce the other listed byte observations and
hash selected assets against this report. MSI File/Property decoding is described earlier but is
not implemented by this shorter extraction example; do not claim it re-verifies those properties.
Keep failed extraction evidence only until its cause and a successful replacement are recorded.
Delete task-created extraction and tools when finished, preserving the user's installers.

## Appendix B: running DBT on a Mac

This follow-up was researched on 2026-09-06. The original research host was a Mac. No DBT runtime route was installed or tested, and no memory or performance
benchmark was made. The resource comparison below is an architectural recommendation.

### First choice when the objective is to use DBT

Duxbury currently advertises **DBT for Mac 15.1 SR1**, with a download and demo on its
[Mac product page](https://www.duxburysystems.com/dbt_mac.asp). It states that its print and braille
files are compatible with the Windows edition. Trying the Mac edition avoids introducing a full
Windows virtual machine. Its behaviour on the owner's exact macOS version, its CPU architecture,
the presence and identity of its Moon tables, and equivalence to the inspected Windows build were
not verified. The same marketing version is not enough to assume identical Moon results.

### First compatibility-layer trial for these exact MSI files

[CrossOver](https://www.codeweavers.com/crossover) runs Windows applications without installing a
full Windows operating system, supports Apple Silicon, and offers a 14-day trial. It is paid after
the trial; test compatibility before purchasing. On a memory-constrained Mac, it is a reasonable
first attempt for the Windows build, but not a guarantee that DBT's installer, translation or
output paths will work. No DBT 15.1 SR1 compatibility result was established in this research.

According to the [CrossOver Mac user guide](https://support.codeweavers.com/crossover-mac-user-guide),
an unlisted application can be installed from the Install screen by selecting its installer and
creating a separate bottle. For DBT, the proposed procedure is:

1. Install the current CrossOver trial suitable for the installed macOS version.
2. Select **Install an unlisted application**, then choose `dbt-1501sr1.msi`.
3. Create a dedicated bottle named `DBT Research`; try the Windows 10 64-bit bottle type as an
   initial configuration. This bottle choice is an untested starting point, not a DBT requirement.
4. Finish the normal installer and evaluate the application's permitted demo or licensed mode.
5. Verify a small known translation before testing the candidate corpus. Preserve the exact
   application/table version, bottle settings and observed limitations with any results.

The small `duxsls-0100.msi` is a network license-server component. The initial standalone research
trial should use the DBT application installer; add a network service only if the chosen licensed
deployment actually requires it. CrossOver's trial and Duxbury's licensing/demo mode are separate
conditions. This report does not establish which export functions the DBT demo permits.

Plain Wine is a free compatibility-layer alternative, but it needs more manual setup and its DBT
compatibility is also unverified here. A full Windows virtual machine is another route if a
compatibility layer fails, with the extra resource cost of running Windows. None is presented as
a measured “lightest” solution or permission for a future agent to install software automatically.

## Archival validation

The English source report was preserved as the basis of this file, not replaced by a summary.
All substantive finding, evidence, candidate, correction, consideration, follow-up and validation
sections remain. Changes to the original narrative concern repository ownership, historical tense,
portable source locators and visual representation; the agent-entry section and appendices are
additions. The original English source had SHA-256
`d7f1b0a6f56d5904b4350a3716ca34d3253ea4951260dafd0532ebd7b22309d1`.

The eight project source fingerprints in the entry section were independently resolved from the
working files and checked with `skd-agent-context-validation`: decision `current`, with no required
source expansion. That result is a check of source identity only. It does not validate binary
inferences, resolve conflicting help, or replace the next agent's current authoritative reads.

The Appendix A Python block was extracted from this Markdown and executed against both original
installers in a fresh disposable environment with `olefile` 0.47 and 7-Zip 26.03. It reproduced
2,842 DBT files, eight license-server files, the template and reverse-table assertions, the exact
`under` byte fragment and successful extraction of the 2,403-file help archive. This tests the
documented recipe itself, not just an equivalent unpublished script.

Twelve substantive sections were compared verbatim with the original English report. The remaining
original sections were reviewed for the explicitly described ownership, locator and historical-tense
adaptations. Local Markdown links, internal anchors, README/source-register entry links and
`git diff --check` passed. No private HTML, third-party image, installer, generated font or extracted
binary is part of the archival change. No product test is reported as newly run: the change archives
research and documentation only.
