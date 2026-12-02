# Product definition — Moon Uniform

## What it is

Moon Uniform is an open font family and research toolkit for the Moon tactile alphabet. It draws the
script and contracts English text into it the way Moon publications did. It keeps every shape traceable
to a documented source.

## Who it is for

1. **Teachers, transcribers and volunteers** at organisations that still produce Moon (RNIB,
   ClearVision and equivalents). They need to set a label, a worksheet or a short book, and today they
   have one 1998 freeware font with no contraction support.
2. **Researchers, archivists and typographers** working on tactile writing who need a font whose
   every glyph, contraction and variant cites the source it came from.
3. **The project's own owner**, who needs the catalogue and the font to stay consistent with each
   other as both grow.

Not for: sighted readers who want a decorative "moon" typeface. Several already exist and this is
not one of them.

## The job

Setting Moon text today means a choice between two tools. The RNIB freeware font draws letters but
knows nothing about Grade 2 contractions. Commercial transcription software (Duxbury) knows the rules,
but it is licensed per seat and aimed at embosser output. Anyone outside those two paths types Moon
letter by letter and applies contractions by hand from a printed chart. That person has no way to
check the result. The workaround works and is slow, and its errors are invisible to a sighted transcriber.

## What it does

- Sets Moon text from ordinary English, applying the contraction level the reader expects, with the
  numerals, punctuation and word signs the RNIB sheet defines.
- Reproduces a documented historical page exactly, so the contraction rules can be checked against
  real Moon rather than against an interpretation of a chart.
- Offers the historical variants (old-style and StaffsMaths digits, the 1877 and Moonwriter letter
  forms) as switchable alternates instead of separate fonts.
- Carries the other-script adaptations Moon actually had (Greek, Cyrillic, Armenian, Arabic),
  separating what is attested from what is conjectured.
- Produces the artefacts a transcriber needs: three weights, printable specimen sheets sized for
  swell paper, and a page composer for the historical boustrophedon layout.
- Keeps a catalogue that records, for every sign, where its shape and its meaning come from.

## What it will never do

- **Replace a certified transcription workflow.** The complete RNIB Grade 2 has exceptions no font
  can express, because OpenType sees glyph runs and not word meanings. Reason: promising certified
  output would put an unverifiable claim in front of a reader who cannot check it.
- **Invent signs to fill gaps.** Where no source attests a sign, the font either leaves the code point
  unmapped or labels the mapping an extension. Reason: an invented sign that looks documented
  corrupts the research the project exists to preserve.
- **Claim tactile validation it does not have.** Dimensions and stroke weights are typographic
  decisions. No Moon reader has tested them, and no such test is planned. Reason: braille norms
  are not Moon norms, and a confident number would be repeated by people who cannot verify it.
- **Support scripts Moon never had.** No Devanagari, Thai, Han or Kana. Reason: the historical record
  has romanised adaptations, not a mapping for those writing systems, and a generated one would be
  fabrication.
- **Become a general-purpose text font.** No decorative weights, italics or display cuts. Reason: the
  uniform monospaced cell is what makes the letters distinguishable by touch.
- **Publish or distribute on its own initiative.** Reason: publication is the owner's decision, and
  the reference material in this repository is not all redistributable.

## How you know it worked

- The documented historical page (page 42 of *The Moon Magazine*, May 1927) is reproduced with zero
  mismatches against the published transcription. Baseline when this was first measured: 179 of 179
  words. Target: it stays at zero as rules are added.
- Every sign in the font resolves to a source in the catalogue, or is explicitly marked as an
  extension or a conjecture.
- A transcriber can set a page without editing glyph by glyph, and a second person can check the
  result against the catalogue.
- Distinctions survive every output path: no two different signs collapse into one shape in any
  variant the project releases.

## Constraints

- **Moon is not encoded in Unicode.** The 2011 proposal (U+1BEA0–1BEFF) was never approved, and the
  roadmap placeholder has since moved. So interchange depends on ordinary Latin text plus this font,
  not on Moon code points.
- **The normative Grade 2 reference is offline.** The RNIB transcribers' manual of 1996 is not
  publicly available. Rules come from the RNIB chart, Everson's proposal and historical pages.
- **Reference material is not all redistributable.** The RNIB font and the source charts are
  consulted, not redistributed. The licences are recorded per file.
- **No tactile testing capability in-house.** No embosser, swell-paper printer or Moon reader is
  available to the project, so tactile claims stay out of the product. No release, version or page
  waits for a tactile test. No embossed or swell-paper output has been made and checked.
- **Checked on macOS only.** Windows, DirectWrite and its applications are not validated.
- **Everything is released as a font plus scripts.** No service, no account, no runtime dependency beyond
  the font file itself.

## Limits the owner set

| Limit | Set by | Recorded with |
| :--- | :--- | :--- |
| The specimen site has one light colour scheme: no dark palette and no appearance control. The page takes its colours from the material, warm stock and black type, and a dark page would no longer show what the printed sheet looks like. | Owner, 2026-12-01, on proposal 6 of the 2026-12-01 UI and UX audit | [#61](https://github.com/martonpaulo/moon-uniform/issues/61) |
| No release step, version number or page text waits for a tactile test by a Moon reader: that test will not take place. The site and the documents say the fonts are untested by touch. | Owner, 2026-12-02, with decision D14 A | [#54](https://github.com/martonpaulo/moon-uniform/issues/54) |
