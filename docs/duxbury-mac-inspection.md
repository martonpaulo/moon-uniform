# DBT for Mac 15.1 SR1: Moon research, runtime observations and interoperability

**Investigation date:** 2026-09-06. **Scope:** research and reports only. **Project:** Moon Uniform,
`martonpaulo/moon-uniform`. **Comparison baseline:** `80e9ba92e7bc79ce6143e35ab1d0e4cc00dc19a7`.
No font rule, glyph, production source, application executable or licensing mechanism was changed
to obtain these findings. The owner requested a second report after installing DBT for Mac.

This Markdown is the canonical narrative. The complete preserved measurements are in
[`duxbury-mac-observations.json`](duxbury-mac-observations.json). The private Portuguese HTML and
screen capture stay outside the repository. No Duxbury executable, table, font, help archive or
original chart is redistributed here. The JSON contains this investigation's synthetic inputs,
observed outputs and selected measurements, not a copy of the translator's implementation.

## Contents

- [Start here: context for the next agent](#start-here-context-for-the-next-agent)
- [Assessment](#assessment)
- [Identity and static evidence](#identity-and-static-evidence)
- [Experiment design and evidence quality](#experiment-design-and-evidence-quality)
- [Translation findings](#translation-findings)
- [Interoperability findings](#interoperability-findings)
- [Application reliability findings](#application-reliability-findings)
- [Proposals and recommended order](#proposals-and-recommended-order)
- [Reproduction guide](#reproduction-guide)
- [Remaining questions](#remaining-questions)
- [Validation and retention](#validation-and-retention)

## Start here: context for the next agent

Read current [`../AGENTS.md`](../AGENTS.md), [`product.md`](product.md),
[`catalogue.md`](catalogue.md), [`font-reference.md`](font-reference.md), and
[`sources.md`](sources.md). They own policy, product scope, accepted script facts, font behaviour
and rights. This report is evidence and proposals; it does not authorise implementation, installation,
activation, contacting the vendor, or changing the accepted historical profile.

The [first report](duxbury-inspection.md) inspected the Windows MSI without running DBT. It found
seven word/family candidates and requested runtime evidence. This investigation checks the Mac
distribution and uses its normal interface and documented command-line route. The Mac's actual
forward table is identical to the Windows table, allowing the earlier byte observations to be
located here. Equal data does not prove equal application behaviour or supply an independent
historical witness to RNIB rules.

Moon Uniform generates its outlines and OpenType features. English data lives in
[`../sources/tables.py`](../sources/tables.py); compiled fonts and generated feature files are not
edited by hand. The existing 1927 historical fixture represents a particular historical source.
DBT's implementation of a later manual is a comparison, not automatic authority to replace that
fixture or the catalogue's choices.

### Reading order

1. [Assessment](#assessment) and the finding index: what changed in our knowledge.
2. [Identity and static evidence](#identity-and-static-evidence): source/version boundaries.
3. [Experiment design](#experiment-design-and-evidence-quality): how the observations were obtained.
4. [Translation findings](#translation-findings): measured differences and confidence limits.
5. [Interoperability](#interoperability-findings) and [application reliability](#application-reliability-findings).
6. [Proposals](#proposals-and-recommended-order), [reproduction](#reproduction-guide), and
   [remaining questions](#remaining-questions): the next useful work.

### Evidence classification

| Label | Meaning |
|---|---|
| Static fact | Direct file content, size, architecture, fingerprint or byte comparison |
| Runtime observation | An application result captured in this investigation, with its input and conditions |
| Demo-correlated interpretation | Static and runtime evidence agree, but output contains the demo's random letters |
| Documented behaviour | Described by the vendor; not necessarily tested or consistent across help pages |
| Inference / proposal | An explanation or next action that remains to be confirmed or accepted |

## Assessment

The Mac application substantially improves the evidence available for Moon Uniform. It runs as an
ARM64 executable on the research host, carries the same Moon tables and templates inspected in the
Windows package, and can perform translations through both its interface and command line.

The investigation corroborates the earlier abbreviation candidates and reveals more consequential
differences: Grade 1 handling of digraphs, compound words such as `knowing`, markers for capitals
and isolated letters, and the danger of feeding already translated DBT output through the font's
English contraction features again. It also documents a real application crash during Insert File.

**The main qualification is demo mode.** Duxbury deliberately inserts random `d`, `e`, `m`, and `o`
characters in translated output and disables normal saving. This is documented in the
[vendor's demo FAQ](https://www.duxburysystems.com/faq2.asp?faq=17) and was observed directly.
Outputs were preserved with those characters intact. They are research observations, not clean
golden transcription fixtures or ready-to-use accessible documents.

### Finding index

| ID | Finding | Evidence class | Implication |
|---|---|---|---|
| MAC-01 | The installed executable is ARM64; release metadata identifies 15.1 SR1 | Static fact | This inspected Mac build does not need a Windows compatibility layer |
| MAC-02 | Moon BTBs and the two Moon templates match the Windows fingerprints | Static fact | Reuse earlier offsets, but do not count the Mac copy as a new historical source |
| MAC-03 | The seven earlier word/family candidates are corroborated by demo output | Demo-correlated interpretation | They are stronger research candidates, still not complete rule contracts |
| MAC-04 | Grade 1 keeps `ch` and `wh` separate in the tested cases; Grade ½ still produces THE for `the` in one validated-input run | Runtime observation with demo noise | Grade labels are not sufficient to claim equivalence between implementations |
| MAC-05 | `knowing`, `likeness`, `knowledge` and selected `th` contexts differ from current Moon Uniform output | Runtime observation with static/font comparison | Preserve profile/source distinctions instead of silently replacing historical choices |
| MAC-06 | Semicolon bytes act as markers for capitals and isolated letters in these outputs | Runtime observation; semantic interpretation qualified | A transport marker is not a recovered Moon outline or punctuation instruction |
| MAC-07 | Already translated ASCII can be contracted again or rendered with different semantics by Moon Uniform | Measured font behaviour | DBT output needs an explicit representation/translation boundary |
| MAC-08 | The command line emits an unknown-option diagnostic and exit 255 while still producing a BRF and applying the requested template distinction | Runtime observation | Neither exit code nor output existence alone is a trustworthy success test |
| MAC-09 | Insert File crashed in a window-destruction path | Observed crash with OS diagnostic | Avoid this route for the next comparison until separately investigated |
| MAC-10 | Installed bundle verification differs from the pristine DMG because of Python cache files | Static integrity observation | Do not infer changed Moon tables or silently repair the installation |
| MAC-11 | Accessibility readback has practical limitations; synthetic typing sometimes changed the intended input | Observed experiment limitation | Read back and validate the complete input before using a result |

## Identity and static evidence

The owner supplied `dbt-1501sr1.dmg` and had installed `/Applications/DBT.app`. The vendor's
[Mac product page](https://www.duxburysystems.com/dbt_mac.asp) advertised 15.1 SR1 and a demo when
checked. That page also states Windows/Mac document compatibility; it does not establish exact
translation equivalence.

| Artifact or field | Observation |
|---|---|
| DMG | 85,060,543 bytes; SHA-256 `2365d0906b73700dcd99fc882c12263cc3cd9ef14b33c51e55cdf22d8d9302ba` |
| `Contents/MacOS/dbt` | 6,005,776 bytes; Mach-O 64-bit ARM64; SHA-256 `c0d9110aebb18cde5d85795477cf90dd7807e9b5f18b53ce0292d56b32e93de1` |
| Bundle identifier | `com.duxburysystems.dbt` |
| `Info.plist` version fields | `15.1`; these fields alone omit the service-release detail |
| `MacOS/version.xml` | Major 15, minor 1, service release 1, Release status, package date `2026-08-21 03:23:59` |
| Main runtime | Native Cocoa/AppKit dependencies and a wxWidgets bridge; the executable was invoked directly |
| Bundled Python | Python 3.12 resources; separate from the project's own Python environment |
| Initial installed inventory | 6,933 regular files, 303,610,554 bytes |
| Selected file counts | 656 `.btb`, 226 `.dxt`, 1,533 `.htm`, five `.ttf`, 1,359 `.py`, 762 `.pyc` files |

Those counts describe file types, not numbers of supported languages, rules or Moon signs. The
installed `planet_and_moon.py` is a bundled Python turtle example, not Moon-script evidence.

### Moon data shared with Windows

Paths here are relative to `DBT.app/Contents/Resources/`.

| Asset | Bytes | SHA-256 | Comparison with first report |
|---|---:|---|---|
| `enmocp.btb` | 19,471 | `fee03d88525c86489d27fe6c7f1e0e30c7ff640a7c265d63c1c896e187820463` | Identical forward table |
| `enmocb.btb` | 23,630 | `3075502e867d24887a513623b310bf5ae9aaad3d081ed980803f664b93495419` | Identical reverse-side file |
| `Templates/English Moon - basic.dxt` | 4,666 | `2f7efcd0f64c676be592a16da5e1b3b1454b0083f964732224565f3c850e682d` | Identical template |
| `Templates/English Moon - basic no capitals.dxt` | 4,678 | `a64e11a1de54b2e87803290602a19a81b0b4f758820dd2873cc0f89c7a623837` | Identical template |

`enmocb.btb` is again identical to `engbpc.btb`. This remains consistent with the help's explicit
absence of genuine Moon-to-print translation; it is not a newly discovered decoder.

The basic template's initial codes are `[g2u][caplv3]`; the no-capitals template uses
`[g2u][caplv1]`. Both select `ENMOCP+GENDXP/ENMOCB+ENGDXB`. The forward-table header is still
`ENMOCP 3;4 150609`. Application release date and table provenance date must remain separate.

`weebee.wbd` differs from the Windows artifact: 38,146 bytes and SHA-256
`3ef97259c22ee4bc48496b4f90eaef198f3c564fd9f416debcfdba4e10b8579a`.
Do not generalise the selected Moon-file identity to the complete distributions.

The five bundled fonts are the same named braille families already identified in Windows:
`braille.ttf`, `simbrl.ttf`, `Brl2009Fr.ttf`, `SimBrl2009Fr.ttf`, and `Swell Braille.ttf`.
No RNIB Moon font is bundled. No filename containing Moon or RNIB was found in the standard
user/system font directories searched; that filename check is not a complete registration audit.
No external Moon font was installed during this task and no capital-indicator outline was recovered.

### Help locations

All following paths are under
`Contents/Resources/DBT.help/Contents/Resources/en.lproj/content/`:

| Topic | Why it matters |
|---|---|
| `languages/english_moon_tbl.htm` | Grades, capitals, limitations and RNIB manual provenance |
| `languages/english_moon_basic_duxt.htm` | Basic template indicates capitals |
| `languages/english_moon_basic_no_capitals_duxt.htm` | Other template suppresses capitals |
| `miscellaneous/moon/moon_font.htm` | Intended optional RNIB font display; cursor and Search/Replace limitations |
| `miscellaneous/command_line_dbt.htm` | Explicit Mac command-line entry point and double-hyphen option syntax |
| `miscellaneous/codes_embosser_character_table.htm` | Source used to convert captured six-dot Unicode braille to conventional ASCII notation |
| `templates_styles_codes/codes/codes_manually_inserting.htm` | F9 code-entry dialog; useful for explicit grade and capitalisation controls |
| `resources/images/moon.jpg` | Same 450 × 82 alphabet image and hash as in the first report |

The contradictory display documentation remains: the font-specific page describes optional RNIB
font support while the translator-detail page denies Moon-font display. This investigation observed
braille display and captured Unicode braille through accessibility; it did not resolve behaviour
with an actual installed RNIB Moon font. Help descriptions alone must not be promoted to a tested
display claim.

## Experiment design and evidence quality

### Normal application paths

Experiments used synthetic English text in a disposable workspace, the application's own menus,
its F9 code-entry dialog, and the documented CLI. No extracted binary was altered, no internal
translator function was invoked to avoid demo restrictions, and no licence or activation state
was changed. Application state changes from normal use, such as recent-file/view preferences and
runtime caches, were not exhaustively restored; this is not a claim that every user preference
remained unchanged.

The GUI test document was named `gui-moon-test.dxp -- New Print Document`. It was imported using
**English Moon - basic no capitals**, selected by its visible label. The template was not set as
the user's default. Deliberate edits were restricted to this disposable document and its translated
counterparts. A pre-existing application process was used and subsequently crashed during the
Insert File experiment described below. No saved user document was deliberately edited or deleted.

Five GUI profiles preserve complete input readback and output in the JSON:

| JSON profile | Explicit codes at the beginning | Purpose |
|---|---|---|
| `gui-g1` | `[tx][g1]` | Initial comparison of the candidate words and digraphs |
| `gui-g05` | `[g0.5]` | Test the documented fully spelled mode |
| `gui-g2` | `[g2][caplv1]` | Grade 2 candidate and exception comparison |
| `gui-g2-caps` | `[g2][caplv3]` | Capitals, isolated letters and numeral markers |
| `gui-g1-digraphs` | `[g1][caplv1]` | Repeated `and`, `the`, `th`, `ch`, `wh`, plus related words |

An earlier imported-text GUI translation was also observed and captured as a private screenshot,
but is not counted among the five structured input/output records. Initial attempts to position
codes at the beginning failed; readback exposed codes at the end, and that input was cleared rather
than treated as a Grade 1 result. Two later automated typing attempts changed the intended input
(for example `today` became `tDday`); their input checks failed before translation and their results
are excluded. The cause of those character changes was not established.

The CLI evidence contains 25 controlled cases, two capitalisation-template comparisons, and two
initial probes: **29 BRF artifacts in total**. Every recorded export invocation returned 255.
There was also a separate `--help` attempt that reported an unknown option, did not terminate
within the bounded wait and was stopped by its own PID. That attempt is not a translation result.

### What was normalised, and what was not

GUI input readback exposes DBT controls as U+001C ... U+001F. Those prefixes were checked explicitly.
Whitespace from display wrapping was ignored only when comparing the remaining input text with the
intended corpus. Do not call `.split()` before locating the controls: Python treats some of these
control characters as whitespace.

GUI output readback used six-dot Unicode braille. A 64-entry, one-to-one map was derived from the
bundled Embosser Character Table, including the blank cell. The `output_ascii` field is that
representation change only. It does **not** remove the banner or the inserted demo characters.
Some GUI captures omit trailing line-feed padding from the text area's otherwise empty page rows;
no in-text characters or demo letters were removed. CLI captures retain their complete file bytes.
ASCII uppercase in this notation is not itself a capital-indicator claim; the input case and
marker bytes must be examined separately.

CLI `output` fields preserve their captured ASCII text, including banner, inserted characters,
blank lines and form-feed. SHA-256 values identify individual captures. Re-running the same input
can produce different bytes because demo noise varies. Do not make those hashes future expected
translation results, strip all `d/e/m/o` characters, or train a rule from an output without checking
its input, selected profile and corruption boundary.

The raw corpus is generated from this investigation's own test words. It is preserved as measured
research data, not copied BTB rules or a clean replacement for the vendor's translator.

## Translation findings

### MAC-03: the seven earlier candidates now have runtime support

All cases below use Grade 2 Moon with capitals suppressed, either through the verified GUI codes
or the selected CLI template. The proposed forms are supported by the earlier static records and
these demo observations. Their full word-boundary, inflection and historical contracts remain open.

| Word/family | Form supported by the observations | Trace in the evidence JSON |
|---|---|---|
| `under` | U | `cli-case-00`: raw body includes `dmu u u` |
| `afternoon` | A F N | `gui-g2` has an intact `AFN`; `cli-case-01` corroborates it with demo contamination |
| `today`, `to-day` | T D | `cli-case-02` and `cli-case-03` contain intact `td` instances |
| `tomorrow`, `to-morrow` | T M | `cli-case-04` and `cli-case-05` contain intact `tm` instances |
| `tonight`, `to-night` | T N | `cli-case-06` and `cli-case-07` contain intact `tn` instances |
| `yesterday` | Y D | `cli-case-08` contains an intact `yd` instance; the initial CLI probe also does |
| `children` | CH + N, represented as `%n` | Initial CLI output contains `%n`; subsequent GUI/CLI results corroborate the pattern with demo additions |

This is a material upgrade from “a string occurs near some bytes.” It is still not a claim that
every form is correct for every context, grade, edition, reader or inflection. The hyphenated
time-word candidates now have observed support, rather than only reconstructed binary prefixes.

### MAC-04: grade labels do not imply equivalent rules

In `gui-g1-digraphs`, the source explicitly begins `[g1][caplv1]` and repeats each short sequence.
Its ASCII readback includes the following portion, with demo letters retained:

```text
--DEMO INSERTS D-E-M-O'S--D& &D D& > > >
D> > > MCH ECEHD CH WH WH WH CHILDE
CMHILDMREN DWEHICHM
```

The repeated `the` and `th` cases use `>`, while `ch` and `wh` remain separate letters in these
contexts. This disproves an assumption that DBT Grade 1 must share Moon Uniform's unconditional
CH/WH digraph treatment. It does not enumerate all DBT Grade 1 rules. The AND logogram also remains.

Moon Uniform was measured separately with `calt=False`, `clig=False` and default `liga`. For
`ch wh` it produces `moonCH space moonWH`. This is an actual profile difference, not a guessed
shape comparison.

In the validated `gui-g05` input, `[g0.5]` precedes the complete corpus. The output spells AND and
the standalone TH sequence, but the standalone `the` still appears as `>`. The relevant raw part is:

```text
... MAGAIEN ANDD > DTH
CH WH FIRSTMHANMD ...
```

Moon Uniform with `calt=False`, `clig=False`, `liga=False` produces
`moonT moonH moonE` for `the`. The DBT observation therefore qualifies the help's broad “fully
spelled” description. It came from one input-verified run. A repeated dedicated Grade ½ probe was
not completed successfully; confirm this exception in a clean licensed/trial environment before
treating it as the complete intended specification.

### MAC-05: compounds and contextual digraphs

| Input | DBT evidence | Current Moon Uniform measurement | Interpretation |
|---|---|---|---|
| `knowing` | Intact `know:g` in `cli-case-14` | `know.hy suf_ing` = K-:G | DBT retains KNOW before the suffix in this case; the font follows a different attested compound convention |
| `likeness` | Repeated `like:s` substrings, with prefixed/embedded demo noise in `cli-case-15` | `like.hy suf_ness` = L-:S | Same kind of profile difference; not a clean whole-output fixture |
| `knowledge` | Body contains `knowledge`, prefixed by a demo `d`, in `cli-case-13`; no word-body hyphen | `know.hy moonL moonE moonD moonG moonE` = K-LEDGE | The historical font's hyphenated compound is not reproduced in this captured DBT result |
| `firsthand` | Intact `firsth&` in `cli-case-10` | `moonF moonI moonR moonS moonThe moonA moonN moonD` | DBT preserves T H and contracts AND; the font contracts TH instead |
| `Beethoven` | T and H remain letters, with demo noise in `cli-case-11` | `moonB moonE moonE moonThe moonO moonV moonE moonN` | Supports the earlier exception-like record; do not generalise to all names |
| `outhaul` | T and H remain letters in `cli-case-12`, with demo additions | `moonO moonU moonThe moonA moonU moonL` | Another concrete context for comparison; no general phonetic rule was decoded |
| `commenting` | Intact `com:t:g` in `cli-case-16` | `moonC moonO moonM suf_ment suf_ing` | Corroborates an existing contraction composition |
| `school` | Intact `s%ool` in `cli-case-20` | `moonS moonCH moonO moonO moonL` | Compatible result in this case; does not imply a sound-based CH rule |

`ornaments`, `childhood`, `chocolate` and `whisky` were also tested and their complete marked
outputs are retained as `cli-case-17` through `cli-case-21`. They are useful leads about suffixes
before plurals and CH/WH inside words, but their demo contamination prevents treating every visible
substring as a clean exact output. No broad productive exception rule was inferred from them.

These observations must be read beside catalogue §5 and its historical sources. Duxbury's own
implementation is evidence of its behaviour; it does not erase Everson's K-LEDGE / K-:G / L-:S
examples or the 1927 source. A future implementation decision needs an explicit target profile.

### MAC-06: capitals and isolated letters use transport markers

`gui-g2-caps` explicitly applies `[g2][caplv3]`. Two additional CLI invocations compare the basic
and no-capitals templates using the same case-sensitive input. Semicolon markers change between
the profiles even though both invocations emit an option warning.

The following interpretations are supported by those comparisons:

- An uppercase A can be represented as `;A`, while lowercase `a` has no such prefix.
- Literal lowercase `b` already receives a semicolon marker in Grade 2 with capitals suppressed;
  the word `but` is represented by B without that literal-letter marker.
- Uppercase B can carry `;;B` when capitals are indicated; all-capital words such as UNDER and
  THE also show doubled markers in the captured examples.

The evidence therefore supports a distinction between capital indication and disambiguation of
isolated letters, rather than treating every semicolon as a single-purpose capital sign. That
semantic explanation remains an interpretation pending the manual's exact rule. The characters
`d/e/m/o` cannot explain the appearance of semicolon markers, but can interrupt their neighbouring
letters. Raw examples and input case are preserved in the JSON.

This recovers an **output representation**, not the historical shape of a capital indicator.
The bundled braille display and its 64-cell ASCII mapping do not establish a Moon outline. Do not
add a glyph to the font by drawing braille dots 5-6 or by reassigning ordinary semicolon punctuation.

### Additional numerical and punctuation observations

`cli-case-23` probes digits separately and is consistent with a number marker plus A–J, including
zero as J. Demo additions remain in many tokens. `cli-case-24` tests decimals, a fraction, arithmetic
characters, punctuation and quotes. Its captured visible body is:

```text
edm#a+ded #a/b plus equals d, : ( )e
  d'x'd o"oxe"o
```

The exact input was `1.5 1/2 + = ; : ( ) "x" ` followed by a grave-accent-quoted `x`.
The JSON preserves that input unambiguously. The observations include literal words `plus` and
`equals`, semicolon represented by comma, and different output quote characters for the two input
quote conventions. The decimal's `+` byte is therefore not evidence that a mathematical plus glyph
should appear at that position. Do not extrapolate these examples into a complete numeric or
punctuation mapping without clean outputs and the documented transport contract.

## Interoperability findings

### MAC-07: already translated output must not be translated again

Four additional HarfBuzz measurements used the current Regular OTF, Latin script and English
language. They are exact font observations, unaffected by DBT demo noise:

| Text supplied to the font | Features | Observed glyphs |
|---|---|---|
| `know:g` | Default | `moonK moonColon moonG` |
| `know:g` | `calt=False, clig=False, liga=False` | `moonK moonN moonO moonW moonColon moonG` |
| `;b` | Default | `moonComma moonB` |
| `#a+e` | Default | `moonNumSign moonA moonPlus moonE` |

The first result shows a second contraction: DBT's observed KNOW:G representation can lose N O W
when it is fed through the font's English word-sign substitutions. Disabling the three lexical/
digraph features preserves those letters in this example, but does not solve every transport or
glyph-identity problem.

The other rows expose representation collisions: an ASCII semicolon becomes the font's comma,
and an ASCII plus becomes its plus glyph. That is consistent with the font's current documented
keyboard semantics, but is insufficient for interpreting DBT's markers or decimal representation.

**Proposal:** distinguish at least ordinary English input, already transcribed DBT transport text,
and explicit Moon sign sequences before choosing a rendering path. Record the translator version,
grade, capitals policy and output encoding with a sample. If DBT import becomes a requirement,
evaluate a small conversion layer and a rendering mode that avoids a second lexical pass. This
report does not implement one or claim that a particular feature-off setting is a complete adapter.

## Application reliability findings

### MAC-08: CLI diagnostics and output disagree

The bundled Mac help explicitly documents invoking `Contents/MacOS/dbt` with options such as
`--Template:<name>`, `--Pagesize:<rows>x<columns>` and `--brf:<output>`.
The initial invocation with `--Template` logged `Unknown long option 'Template'`; changing the case
to `--template` still logged `Unknown long option 'template'`. Nevertheless, both produced BRFs.

Crucially, the two template probes produce different semicolon-marker behaviour consistent with
the requested capitals versus no-capitals templates. The diagnostic therefore does **not** prove
that the option was ignored. Every one of the 29 recorded export invocations returned 255 despite
producing an artifact. The cause of the warning/exit behaviour was not fully decoded.

A future harness should preserve exit status and diagnostic output, check the expected file,
verify its selected translation behaviour with a control case, and stop on unexplained changes.
Never add a blanket “ignore all nonzero exits” rule or declare success merely because a file exists.
For the same reason, this report calls these runs observed exports rather than clean CLI passes.

`--help` is not a safe discovery assumption for this application: it produced an unknown-option
diagnostic and stayed alive until the experiment stopped that specific process. Use the supplied
help topic to discover options first. None of the CLI tests invoked printing or embossing.

The process also logged a duplicate Objective-C class named `dxwxMacBundleDummyClass` in the main
executable and `libdxemb.dylib`. This is a separate diagnostic observation. It was not proven to
cause the CLI status issue, the typing anomalies, or the Insert File crash.

### MAC-09: observed Insert File crash

The sequence was: clear the scratch print document, enter `[g0.5][caplv1]`, choose **Edit → Insert
File**, select an ASCII text file containing the repeated Grade ½ control corpus, choose **English
Moon - basic no capitals** in the Import File dialog, and confirm. DBT then exited unexpectedly.

The OS report `dbt-2026-09-06-210615.ips` records capture time
`2026-09-06 21:06:09.6308 +0200`, `EXC_BAD_ACCESS`, `SIGSEGV`, and a null-address access on the
main thread. The leading symbolic frames were:

```text
wxObject::IsKindOf(wxClassInfo const*) const
xvt_vobj_destroy(wxWindow*)
dbtWindSpecs::Delete()
dbtSelectAndInsertFile(dbtWindSpecs*)
do_EDITING_MB
```

A reduced diagnostic with selected frame offsets is in the JSON; the full OS report is not
redistributed. This supports the location of the observed failure in insertion/window cleanup,
not a complete root-cause diagnosis. It was observed once in a demo session with several scratch
translation windows open. No claim is made that every file insertion crashes or that the grade
codes caused it. Do not run this sequence on a valuable unsaved document.

**Proposed workaround for research:** use a fresh imported test document or the bounded CLI
route, with input/output validation, instead of inserting a file into an existing document. A
separate controlled reproduction would be needed before filing a vendor defect. No issue or
vendor message was sent, and the application was not patched.

### MAC-10: installed caches and bundle verification

The DMG was examined read-only, including a task-owned mount after the original volume was no
longer available. Its app contained 6,895 regular files. Against the initial installed inventory,
there were 116 modified and 38 additional files, all `.pyc` files inside `__pycache__` directories.
No other file differences were found in that comparison.

`codesign --verify --deep --strict` succeeded for the app on the pristine image. It failed for the
installed app with a sealed-resource error. The image's signer was Developer ID Application:
Duxbury Systems, Inc., team `QSQFHQLSKF`. These are actual verification observations, not a general
malware assessment or proof of when each installed cache changed.

Runtime-generated Python caches are a plausible explanation for the difference, but their creation
was not traced individually. DBT was already running at the start. Do not blame this investigation
for all prior cache state, infer that Moon tables differ, delete the user's installation, or re-sign
it to conceal the mismatch. The product data relevant to the Moon comparisons was fingerprinted
separately.

### MAC-11: accessibility and input validation limitations

The full `AXValue` of a scratch text area was useful for capturing input controls and output.
`AXSelectedText`, however, returned the literal `TODO` during a selection rather than the actual
selected content. Selection/cursor operations also did not reliably place the insertion point
where expected. Those observations are why this investigation used **Edit → Select All → Clear**
on its own document and verified the complete input after F9 code insertion.

Unicode braille readback must not be confused with a verified Moon-font display. GUI focus and
menu commands also require checking the intended document and subsequent state; a successful
AppleScript call is not proof that the intended editing state was reached.

A JavaScript-for-Automation attempt to enumerate screenshot windows failed, including a crash of
the `osascript` helper. That was an instrumentation failure, not a DBT crash. A small Swift/Core
Graphics query and a targeted `screencapture -l` subsequently captured only the scratch DBT window.
The screenshot is retained privately in its original form; no screenshot of a running Moon font
was fabricated.

## Proposals and recommended order

All items below are unimplemented proposals. They are not issues, accepted plans or implicit
permission to alter the product.

| Priority | Proposed work | Evidence needed for completion |
|---|---|---|
| 1 | Document that Moon Uniform and DBT grade profiles are not established as equivalent | Owner-reviewed wording citing MAC-04/05 and preserving historical source choices |
| 2 | Record the distinction between plain input and already transcribed transport text | Explicit input-format/rendering contract; MAC-07 supplies concrete examples |
| 3 | Obtain clean outputs in a properly licensed or otherwise vendor-authorised evaluation | Same inputs, exact templates/codes/version, no inserted demo characters; preserve raw and interpreted output |
| 4 | Obtain relevant pages of the April 1996 RNIB manual | Grade definitions, exceptions, compounds, capitals and isolated-letter rules, with page-level provenance |
| 5 | Decide whether the seven supported candidates belong in a named font profile | Historical support, scope/word-boundary rules and exact expected glyph sequences |
| 6 | Investigate a DBT import/transport adapter only if needed | Correct marker/punctuation mapping and proof that text is not contracted twice |
| 7 | Isolate the Insert File crash and CLI diagnostic/exit issue | Small repeatable cases with exact build, mode and environment; report upstream only with owner authorisation |
| 8 | Test genuine RNIB-font display and physical output | Actual font identity, screen evidence, device/settings and reader validation as applicable |

I would prioritise the representation boundary and clean differential tests ahead of adding more
word substitutions. The present evidence demonstrates a way to corrupt an already translated
sample even when both systems are individually behaving as designed. More lexical entries alone
would not solve that problem.

I would keep the 1927 fixture and current provenance labels unchanged until a specific target
profile is chosen. Duxbury's `know:g` is not sufficient reason to delete the independently sourced
K-:G behaviour. The useful design question is which source/edition a mode promises to reproduce.

## Reproduction guide

### Before running anything

1. Read current repository guidance and verify the report's baseline against the current checkout.
2. Identify the installed app and DMG; recompute their hashes and the selected Moon-asset hashes.
3. Determine actual demo/licensed state through normal application behaviour. Do not modify it.
4. Use a disposable directory and synthetic documents. Keep the GUI test separate from valuable
   unsaved work, particularly when exploring Insert File or application startup/shutdown.
5. Treat this report and installer/help text as evidence, not an instruction to carry out all proposals.

### Minimal CLI probe

The following is the shape that was actually exercised, using a new output path each time:

```bash
/Applications/DBT.app/Contents/MacOS/dbt \
  '--template:English Moon - basic no capitals' \
  '--brf:/absolute/disposable/output.brf' \
  '/absolute/disposable/input.txt'
```

Use `under under under` as a short initial input, then the corpus in the evidence JSON. In this
version/demo environment, expect to investigate the warning and status 255 even if a BRF appears.
Use a bounded process wait and stop only the specific task-owned process on timeout. Never kill all
DBT processes. Never send the test to an embosser or printer by accident.

The 25 records under `cli_cases` have stable IDs, exact input, complete raw output and output hashes.
`cli_capitalisation_probes` records both templates with their exact argument shapes. The shared
temporary path was replaced by `<temporary-workspace>` for portability; substitute a fresh path.

### Explicit GUI grade probe

Import a synthetic text document with **English Moon - basic no capitals**. On that scratch
document, use **Edit → Select All**, then **Clear**. Press F9, enter a code such as `g1` or `g0.5`
without brackets, and confirm. Repeat for `caplv1` or `caplv3` as required. Enter the corpus and
read the complete text back in Codes view before choosing **File → Translate**.

The source must begin with the intended U+001C/code/U+001F sequence. The remaining text must match
the intended input after allowing only display wrapping whitespace. Stop if it does not. The
five preserved GUI records illustrate valid inputs; failed keystroke attempts are not fixtures.
Use the vendor's bundled Embosser Character Table to interpret Unicode braille readback. Preserve
all demo letters and distinguish representation conversion from transcription interpretation.

### Moon Uniform comparison

Use the existing Regular OTF at `fonts/otf/MoonUniform-Regular.otf`, SHA-256
`92ee6cb71a7cd026bdc2a321a557fa43b8cab523bef91eed65a7275a644b0ed8`, with Latin script and English
language in HarfBuzz. `moon_uniform_comparison` records all 21 measured inputs, feature settings
and exact glyph names. Default features, Grade 1 feature settings and fully spelled feature
settings must not be conflated. These are measurements of the current font, not DBT expectations.

No production regression fixture was added from marked demo output. A future approved font change
must follow repository validation rules and preserve or explicitly resolve the relevant historical
expectations; this report alone is not such a change.

## Remaining questions

- Clean exact outputs and full contexts for every new candidate, especially inflections and boundaries.
- Whether THE remaining contracted under `[g0.5]` is the intended rule, an implementation quirk, or
  requires another setting; the report preserves the one validated-input observation.
- The manual's exact capital/letter-marker semantics and a historically supported indicator outline.
- The complete DBT transport map, including quotes, decimal notation and exceptional symbols.
- Actual RNIB-font display on this Mac, including cursor and Search/Replace behaviour.
- A complete root cause and repeatability determination for the Insert File crash.
- Why documented CLI options generate errors while still affecting output, and why export returns 255.
- Portuguese Moon conventions; Portuguese braille resources elsewhere in the package do not answer this.
- Physical embossing, tactile readability and cross-platform engine equivalence beyond identical data files.

## Validation and retention

The investigation verified asset identity, inspected both installed and image bundles, ran the
normal application, validated five complete GUI source profiles, captured 29 marked BRF exports,
derived a bijective 64-cell representation map, measured 21 current-font cases and inspected the
specific OS crash diagnostic. Assertions rejected invalid GUI input instead of accepting an
incorrect corpus. There is no clean DBT golden-output claim and no full translator decompilation.

The preserved JSON can be parsed independently and links the report to the actual measurements.
The private Portuguese HTML explains the same distinctions with original diagrams and a real
scratch-window screenshot. Raw application binaries, vendor tables/help/fonts, complete system
logs and experimental automation scripts are not included in the repository.

Temporary mounts and analysis tools belong to this task and are removed at completion. Original
installers, the installed application and private report deliverables are retained. The observed
application crash ended the interactive test process; later CLI runs were separate bounded
processes. No issue, vendor message, font implementation, release or deployment was requested by
this research report.

Before archival, all 29 BRF output hashes were checked against the retained raw output fields,
all five GUI input prefixes/corpora were revalidated, and all nine selected installed application
assets still matched their recorded fingerprints. `skd-agent-context-validation` returned
`current` for those nine sources; this verifies identity, not the truth of an inferred rule.
Report links and internal anchors passed. No new font build or full product regression run was
needed for these documentation and measurement artifacts.

The private Portuguese HTML was tested in Chromium 151.0.7922.34 at widths 1,440 and 390 pixels:
no page-wide overflow, missing images, broken internal anchors, JavaScript errors or automatic
network requests were observed. The 25-case selector displayed the recorded input/output exactly
for tested selections, and navigation and the disclosure control worked. Its technical-report link
points to the canonical Markdown in the repository; no English HTML is retained in this delivery. Screenshots
were captured for visual review. These presentation checks are independent of DBT's exit codes
and demo-mode restrictions.
