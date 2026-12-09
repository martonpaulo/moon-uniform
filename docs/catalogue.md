# Catalogue of the Moon script

This catalogue sets every representation of William Moon's tactile writing system that this project
could locate against the Latin alphabet. It covers letters, digits, punctuation, word logograms,
suffix signs, word abbreviations and currency. It also covers the adaptations for other languages,
the Unicode proposal and the tools that exist. Finally, it records the decisions the Moon Uniform
font makes when the sources disagree.

The survey was carried out on 2026-09-04 and 2026-09-05. Shape descriptions come from direct visual
inspection. The inspection covered every chart, every page of the Unicode proposal rendered at
110-400 dpi, and the RNIB font rendered with FreeType. Those materials are cited in
[`sources.md`](sources.md) rather than stored here. Section 1 lists what each one established.

This document gives a sign one of three labels. A sign is **attested** when a source shows it, and
**conjectured** when Everson's proposal marks it so. It is an **extension** when this project added
it for coverage. The three are never merged, because that difference is what makes the catalogue
usable as evidence.

---

## Contents

- [0. Names and variants of the system](#0-names-and-variants-of-the-system)
- [1. The sources this catalogue rests on](#1-the-sources-this-catalogue-rests-on)
- [2. Letters A–Z (Grade 1)](#2-letters-az-grade-1)
- [3. Digits: four systems, three of them dated](#3-digits-four-systems-three-of-them-dated)
- [4. Punctuation and signs](#4-punctuation-and-signs)
- [5. Grade 2: logograms, suffixes, word abbreviations](#5-grade-2-logograms-suffixes-word-abbreviations)
- [6. The RNIB MOON font (1998)](#6-the-rnib-moon-font-1998)
- [7. The Unicode proposal and its status](#7-the-unicode-proposal-and-its-status)
- [8. Extensions for other languages (1877 specimens; N4128R pp. 2–3)](#8-extensions-for-other-languages-1877-specimens-n4128r-pp-23)
- [9. Tools, implementations and fonts found on the web](#9-tools-implementations-and-fonts-found-on-the-web)
- [10. Books, articles and documents](#10-books-articles-and-documents)
- [11. Source-to-source comparison: what differs](#11-source-to-source-comparison-what-differs)
- [12. Figures](#12-figures)
- [13. Rendering in Unicode: what is possible](#13-rendering-in-unicode-what-is-possible)
- [14. Decisions for the uniform font (2026‑09‑04)](#14-decisions-for-the-uniform-font-20260904)
- [15. The "Moon Uniform" font — state](#15-the-moon-uniform-font--state)

## 0. Names and variants of the system

| Name | Context |
|---|---|
| Moon type / Moon's type / Dr. Moon's Type for the Blind | Historical name (1845–1900s) |
| Moon alphabet, Moon script, Moon code, Moon writing | Current English usage |
| The Moon System of Embossed Reading | Formal name (Everson, Wikipedia) |
| Moonalphabet, Moon‑Schrift, Moon‑Alphabet, Moon‑Code | German (fakoo.de, de.wikipedia) |
| Escritura Moon / alfabeto Moon | Spanish / Portuguese |
| Écriture Moon | French |
| Moonschrift / Moon: schrift in reliëf | Dutch / Flemish |
| Moonskrift | Swedish (NE.se) |
| Шрифт Муна / азбука Муна / система Муна | Russian / Ukrainian |
| Alfabet Moona | Polish |
| 穆恩字母 / 穆恩文字 / 穆恩盲文 | Chinese |
| ムーン文字 / ムーンタイプ | Japanese |
| Moon alfabetoa | Basque (source of the Basque table) |
| "moon abeceda" | Czech/Slovak, used in Wikimedia Commons file names |
| Dotty Moon / Dotted Moon | Modern dot form (5×5 grid) for braille embossers |
| Moon‑9 | Alexander Fakoó's 3×3 dot variant (2014) |
| StaffsMaths Moon | Iconic digit variant (see §3) |
| ISO 15924 `Moon` (218) | Registered script code; Wikidata Q918391 |

Grades (as in braille): **Grade 1** (one Moon sign per Latin letter), **Grade 2** (contracted:
logograms, suffixes and word abbreviations, §5) and **Grade ½** ("everything spelled out"). Duxbury's
`[g1]` keeps *limited* contractions. Its help gives "and" as an example, not as an inventory, and a
run of its Mac build also kept the TH sign. So the grade names do not by themselves establish that
two implementations agree (§5f). The 1927 *Moon Magazine* uses an intermediate level (§15d).

---

## 1. The sources this catalogue rests on

The material below was consulted at its own location and is **not stored in this repository**. What
it established lives here as description and measurement. Where each source can be obtained, when it
was read and what it settled is recorded in [`sources.md`](sources.md).

| Source | What it carries | What this catalogue takes from it |
|---|---|---|
| **RNIB alphabet sheet** (two charts, and a photograph of a printed copy) | A–Z with the word each letter stands for; numerals; punctuation; eight suffixes; twelve abbreviations; £ and pence | The Grade 2 tables of §5 and most of the default decisions of §14 |
| **Everson, N4128 / N4128R** (2011) | The Unicode proposal: repertoire, character names, three numeral systems, conjectured punctuation, language extensions, and five historical figures reproduced from 1877 and 1927 | Code points (§7), the extensions (§8), the compounds of §5b, and the 1927 page that the font is tested against |
| **The Moon Magazine**, May 1927 (via Everson's figures 3 and 4) | The cover key and an embossed page | The 1927 contraction level (§15) and the historical test |
| **Moon, *Light for the Blind*** (1873, 1877; public domain) | The origin of the system, the 1877 chart and the language specimens | The count of basic shapes (§2), the language adaptations (§8) |
| **Moon, *A Simplified Alphabet for the use of the Blind*** (embossed sheet, 104 Queen's Road, Brighton; copy at the Library Company of Philadelphia, photographed in Fulas 2021) | The letters, the classified alphabet in eight groups, the even/odd numerals, and a block of printed instructions | The reading direction and guide brackets (§4), the suffix rule (§5b), the Holy-name initials (§5c), the full stop and short stop (§4) |
| ***The Moon System*** (Regency Press, Brighton, 1962; RNIB manual page and numeral plate, photographed in Fulas 2021) | The eight base signs with their names, and the three dated numeral systems | The base-sign names of §2 and the whole of §3 |
| **fakoo.de** (chart, verbal description, Moonwriter guide) | A German reading of every sign, and the letters as traced on a Moonwriter | The shape descriptions of §2, the first reconstruction of the Moonwriter forms of §2b, and the `;` decision (§11b) |
| **Hill and Tobin, Possum Moon-Writer *User's Handbook*** (draft, Possum Controls Limited with the RNIB, c. 1986; courtesy of The Dot Experience at the American Printing House for the Blind, accession 1992.359) | The stroke order of every letter in words, each letter enlarged in the writing square, and each letter as the machine produces it | The Moonwriter forms of §2b ([#119](https://github.com/martonpaulo/moon-uniform/issues/119)) |
| **Wikimedia Commons** and **Wikipedia** | A vector chart, the punctuation category, numeral tables | The variant punctuation of §11b and a second reading of the numerals (§3) |
| **RNIB MOON font** (1998, freeware non-commercial) | 84 glyphs and a keyboard convention | The key map of §6. Its outlines were never used |
| **Duxbury**, **TSBVI**, **Newcastle Vision Support** | How Moon is transcribed and produced today | §5f, §9 and the production notes |

## 2. Letters A–Z (Grade 1)

All sources in the folder agree on the 26 modern shapes. The third column gives an approximate Unicode
look-alike. The description is what counts.

| Latin | Shape (visual description) | ≈ | Proposed Unicode (Everson) | Base sign (RNIB names) |
|---|---|---|---|---|
| A | Two strokes forming an angle open downwards | Λ | U+1BEA0 MOON LETTER A | **Sharp angle**: A V K X |
| B | Vertical stem with a curve at the bottom turning right (U without its right side) | ᒐ | U+1BEA1 | **Rounded hook**: B J F G |
| C | Semicircle open to the right | C | U+1BEA2 | **Half circle**: C D U W |
| D | Semicircle open to the left | Ɔ | U+1BEA3 | |
| E | Vertical stem + horizontal bar at the top to the right (corner ┌) | Γ | U+1BEA4 | **Right angle**: E M L Y |
| F | Vertical stem with a curve at the top to the right ("walking stick") | ⌈ rounded | U+1BEA5 | |
| G | Vertical stem with a curve at the top to the left (mirrored F) | ⌉ rounded | U+1BEA6 | |
| H | Small circle, half filled (bold form) | ◐ / o | U+1BEA7 | **Circles**: O H (H is the small one) |
| I | One vertical stem | \| | U+1BEA8 | **Line**: I T R S |
| J | Vertical stem with a curve at the bottom to the left | J | U+1BEA9 | |
| K | Angle open to the right | < | U+1BEAA | |
| L | Stem + bar at the bottom to the right (corner └) | L | U+1BEAB | |
| M | Bar at the top + stem on the right (corner ┐) | ┐ | U+1BEAC | |
| N | Vertical zigzag (capital N) | N | U+1BEAD | **N on its side**: N Z |
| O | Circle | O | U+1BEAE | |
| P | Horizontal bar with a short acute hook at the **left** end, upwards | ∠ | U+1BEAF | **Hooks**: P Q |
| Q | Horizontal bar with a short acute hook at the **right** end, upwards | mirrored ∠ | U+1BEB0 | |
| R | Diagonal from top-left to bottom-right | \ | U+1BEB1 | |
| S | Diagonal from bottom-left to top-right | / | U+1BEB2 | |
| T | One horizontal bar | — | U+1BEB3 | |
| U | Semicircle open upwards | ∪ | U+1BEB4 | |
| V | Angle open upwards | V | U+1BEB5 | |
| W | Semicircle open downwards | ∩ | U+1BEB6 | |
| X | Angle open to the left | > | U+1BEB7 | |
| Y | Bar at the bottom + stem on the right (corner ┘) | ┘ | U+1BEB8 | |
| Z | Horizontal zigzag (capital Z) | Z | U+1BEB9 | |

**Eight base signs.** The names in the last column are the RNIB manual's own, from the page
reproduced as Figure 4.21 of Fulas 2021. The manual has five groups of four (Sharp angle, Half
circle, Rounded hook, Right angle, Line) and then "three pairs of letters": N Z ("N on its side"),
O H ("Circles") and P Q ("Hooks"). Five groups plus three pairs make the **eight signs** that RNIB's
2008 and 2009 research reports count. Moon's own *Simplified Alphabet* sheet arranges the letters
the same way under the heading "Classified Alphabet", with the AND sign inside the N Z group. The
manual notes one exception: in the Rounded hook column "two characters are used, viz., B and J".

RNIB's 2008 report describes the same grouping in prose but folds P and Q into the hook group. The
manual plate keeps them apart, and this catalogue follows the plate.

Two shapes were checked against the embossed chart at native resolution rather than taken from a
redrawing. **P and Q** carry the hook at the left and right end respectively, pointing upwards, as
described above. **H** is a small ring with a stroke thick enough to leave only a pinhole. That is
why the same sign is read as a ring, a half-filled circle and a solid dot across the sources
(§11b).

Counts of the basic shapes disagree, and each count belongs to its source:

- **eight** signs: the RNIB manual's classified alphabet, and RNIB 2008/2009.
- **nine** shapes "of the simplest formation placed in various positions" (Moon, 1873, *Light for
  the Blind*, p. 7).
- **fourteen** physical printing types for the alphabet, plus twelve for contractions and
  punctuation (Newcastle Vision Support).
- Moon's own composition claim, printed on the reading key and repeated by Rutherfurd (1898, p. 14):
  "eight of the Roman letters unaltered, fourteen others with parts left out, and five new and very
  simple forms". That makes twenty-seven, because the AND sign is counted with the letters. The
  claim adds that "five of the forms, each turned four different ways, make twenty letters".

**Shape variants across sources** (full matrix in §11):
- **H** has three forms:
  - (a) a **solid dot** in the 1877 foreign-language specimens (Fig. 2: "OU\ ΓΛ−•Γ\" = OUR FATHER).
  - (b) a **thick ring** in the 1877 embossed chart (Fig. 1), the 1927 cover, the poster, fakoo and
    the Newcastle chart.
  - (c) a **half-filled small circle** (◐) in the RNIB sheet, the RNIB font, the unattributed list
    and Everson's chart.
- **Lower case** does not exist. The RNIB font and the poster map Latin lower case to the same glyphs.
- **Capitals are normally not marked**, but an optional indicator exists for exceptional uses. Both
  Moon templates Duxbury ships differ in exactly one line: `[caplv1]` (suppress, recommended) against
  `[caplv3]` (indicate). The bundled help refers those exceptional cases to §3.4 of the RNIB
  manual. No source in this project shows the indicator's **shape**, so the font has no capital sign.

### 2b. The Moonwriter shapes (the Possum handbook) differ from the charts

On the Moonwriter (Possum machine, 1986) the user traces the letter with a finger inside a **writing
square**. Its four edges, two diagonals and inscribed circle are guides, so the Moonwriter shapes
depart from the printed charts. The source is the machine's draft *User's Handbook* (Eileen Hill and
Michael J. Tobin, Possum Controls Limited with the RNIB), which gives the stroke order of each letter
in words (pages 5 to 13) and the letter on embossed sheets. It replaces the first reconstruction
from the fakoo.de guide ([#119](https://github.com/martonpaulo/moon-uniform/issues/119)). The machine
writes left to right only, 20 characters to a line, and the handbook itself says its shapes differ
slightly from RNIB's printed Moon. Its four Grade 1 contractions (two dots, then G, T, N or S) agree
with §5.

| Letter | Printed charts | Moonwriter (the Possum handbook) |
|---|---|---|
| A | symmetric Λ | **diagonal** from bottom-left to top-right + the **right side** down to the bottom-right corner |
| V | symmetric V | **left side vertical** + diagonal from bottom-left to top-right |
| K | symmetric < | **top edge** + diagonal from top-left to bottom-right |
| X | symmetric > | diagonal from top-left to bottom-right + **bottom edge** |
| C, D | semicircles | **three-quarter circles** |
| P | bar with a short hook | from the **centre** down the diagonal to the bottom-left corner + the **bottom edge** |
| Q | bar with a short hook | the reverse of P: centre, bottom-right corner, bottom edge |
| U, W | semicircles | arc + **two straight legs** |
| H | ring / ◐ | small ring |
| B, J, F, G | curved hook | same: one side to the dot and a half circle (B straight side on the left, J on the right), or a half circle and a side (F, G) |
| E, L, M, Y, N, O, R, S, T, I, Z | same | same |

The identity of a Moon letter lies in its **topology** (how many strokes and where they meet), not in exact symmetry.

---

## 3. Digits: four systems, three of them dated

*The Moon System* (Regency Press, Brighton, 1962), p. 8 — reproduced as Figure 4.22 of Fulas 2021 —
dates the changes, and its names are used here:

| System | Adopted | Form | Where in this document |
|---|---|---|---|
| "Star" numerals | **1847** | Hooked signs: 1 a line, 0 a circle, 2–9 ticked diagonals | §3b |
| Arabic figures | **1880** | Embossed line forms of the print digits | §3d — `ss07` |
| Numeral sign + A–J | **1937** | An inverted TH character before the first ten letters | §3a |
| StaffsMaths | modern | One glyph per digit | §3c |

The 1962 source is explicit about the third: "In 1937 the style of Arabic numbers was discontinued
and a numeral sign, **which is an inverted TH character**, was adopted. When placed in front of any
of the first ten letters of the Alphabet it changes them to numbers."

That is the provenance of the resemblance §5a warns about. The numeral sign and the THE logogram are
the same sign, and only the dot's side distinguishes them. It is by design.

### 3a. Standard system, adopted 1937 (RNIB, Duxbury, the font, every modern chart)
**Numeral sign** (horizontal bar with a dot **below**) followed by the letters A–J:

| Digit | Moon | Shape |
|---|---|---|
| 1 | numeral sign + A | Λ |
| 2 | numeral sign + B | ᒐ |
| 3 | numeral sign + C | C |
| 4 | numeral sign + D | Ɔ |
| 5 | numeral sign + E | Γ |
| 6 | numeral sign + F | walking stick |
| 7 | numeral sign + G | mirrored stick |
| 8 | numeral sign + H | half-filled small circle |
| 9 | numeral sign + I | vertical stem |
| 0 | numeral sign + J | J |

Proposed U+1BEBC MOON NUMERAL SIGN. **Currency**: `L` + numeral sign = pounds, and `P` + numeral sign = pence.
Decimal point = hyphen (Everson: `L ⊤ E ‑ F G` = £5.67).

### 3b. "Star" numerals, adopted 1847 (Everson's "System 1")
The RNIB name is **star numerals**, "the original style of numbering … by means of hooked signs". The
1962 source adds that they "will therefore only be found in very old books". Moon's own alphabet
sheet lays them out under the headings "EVEN NUMERALS" and "ODD NUMERALS". This catalogue's earlier
name came from those headings.

The forms are **0 = O, 1 = I**, and 2–9 = **diagonal strokes with a short tick** at one end
(2, 3 top-left of "\"; 4, 5 bottom-left of "/"; 6, 7 top-right of "/"; 8, 9 bottom-right of "\"; horizontal tick for
2 5 6 9, vertical for 3 4 7 8). Proposed U+1BED2–1BED9. The eight shapes the font draws for `ss01`
were compared with the 1962 plate one by one, and they match it. The comparison checked which end
carries the tick, and whether the tick is horizontal or vertical.

**A date this catalogue cannot reconcile.** By the 1962 account the star numerals were replaced in
1880. Yet Everson's Figure 3 shows them on the cover key of the May 1927 magazine, inside the Arabic
period. Either the key was reproducing a historical system, or the change was not clean. Both
readings are recorded, and neither is adopted.

### 3c. StaffsMaths (modern, for learners with learning difficulties)
StaffsMaths has one glyph per digit, each with a marker dot at the top left. The shapes for 0–4 are
a circle, a stem, a π shape, an Ǝ and a square. The shapes for 5–9 are a square with a diagonal, an
L with a blob, an angular 7, an hourglass and a reversed P. Proposed U+1BEE0–1BEE9.

The 2003 *Dotted Moon* project records that "the production of maths symbols (following the 'Staff
Maths' conventions)" was wanted in schools. It also records that Duxbury's software could not
produce them. That is why this set is a real convention rather than a curiosity.

### 3d. Arabic figures, adopted 1880 (`ss07`)
Between 1880 and 1937 Moon numerals were **Arabic figures**, drawn as embossed line forms. They
include an open-topped 4, a 7 without a crossbar and a plain circle for 0. The 1962 plate shows all
ten. Most of the surviving Moon corpus in the Perkins (1910) and Library of Congress (1941) lists
was printed in that window. So a page reproduced from those books needs these figures to be set
with the numerals it actually used.

The font draws them as `ss07` (issue [#23](https://github.com/martonpaulo/moon-uniform/issues/23)). The shapes are
**reconstructed** from the 1962 description and the photographed plate, not traced from a measured
chart. The repository holds no image of the plate. The 0 is the same circle as the letter O, so the
font keeps the numeral sign before the first digit of a run. The source does not say whether books
of the period did ([`font-reference.md`](font-reference.md#features)).

---

## 4. Punctuation and signs

| Sign | Shape | Sources in the folder | Proposed Unicode | RNIB font key |
|---|---|---|---|---|
| Comma (and semicolon, per fakoo) | 1 dot on the baseline | RNIB, fakoo, Commons, Everson | U+1BEBD | `,` |
| Full stop | 2 dots side by side on the baseline | same; **Moon's own sheet**: "Two dots side by side are used for a FULL STOP" | U+1BEBE | `.` |
| "Short stop" (1927) | 1 dot (= comma) | Everson fig. 3, Commons; **Moon's own sheet**: "a single dot for any SHORTER STOP" | — | — |
| Colon | 2 stacked dots (**same shape** as the abbreviation sign) | RNIB, fakoo, Commons | — | `:` |
| Apostrophe | 1 high dot | same | U+1BEBF | `'` |
| Exclamation | vertical stem with a dot below | same | U+1BEC3 | `!` |
| Question | horizontal bar with a short hook going down at the right end | same | U+1BEC4 | `?` |
| Hyphen | short bar on the baseline (Everson: "baseline character, because — is LETTER T"); mid-height in the RNIB font | RNIB, fakoo, Commons | U+1BEC6 | `-`, `‐` |
| Open parenthesis / open quote | 3 dots, apex **up** (∴) | RNIB, fakoo, Commons | U+1BEC1 | `(` |
| Close parenthesis / close quote | 3 dots, apex **down** (∵) | same | U+1BEC2 | `)` |
| Plus | 5 dots in a cross | fakoo, Everson (conjectured) | U+1BEEB | `*` |
| Verse divider | two horizontal bars (=) | Everson p. 2 and fig. 3; **Moon's own sheet**: "Verses are divided by two short lines one above the other" | U+1BEC5 | `_` |
| Quotation (conjectured) | 2 high dots | Everson p. 7 | U+1BEEA | `"` |
| Middle dot (conjectured) | 1 dot at mid height | Everson p. 7 | U+1BEEC | (`+` gives 1 high dot) |
| Solidus (conjectured) | 4 dots on a diagonal | Everson p. 7 | U+1BEED | `/` |
| Equals (conjectured) | 3 dots (2 above, 1 below right) | Everson p. 7 | U+1BEEE | `=` |
| Guide brackets (boustrophedon) | top/bottom halves of large parentheses joining the end of a line to the next | Everson pp. 6–7 and fig. 4; **Moon's own sheet**: "the brackets guide the finger from line to line" | U+1BEFC–1BEFF | — |

Position of the question sign: the sources above give its shape only. In Letterform Archive's
*Moon Type* booklet ([its text](letterform-archive-moon-type.md)) the sign stands **before** the
question, and the sentence ends with a full stop. It does so four times, at the question's first
word: page 3, line 7 («What did it matter…»); page 6, line 8 («could he keep it on a point of
morals»); page 7, line 7 («How could John…»); page 8, line 9 («What had his public duty…»). Pages 9
to 12 hold no other question. This is the practice of one source, not a general rule, and the font
does not change ([#117](https://github.com/martonpaulo/moon-uniform/issues/117)).

Reading direction: until c. 1990 books were boustrophedon (line 1 left→right, line 2 right→left, glyphs not
mirrored, guide brackets at the ends). The RNIB standardised left→right in 1990. Moon states the rule
and its reason on his own alphabet sheet: "The first line of reading is read from left to right, and
the second from right to left, **to prevent the reader losing his place**; the brackets guide the
finger from line to line."

The objection that eventually ended the practice is just as old. William Campbell abandoned it for
his Taiwanese adaptation in 1888 because reversing the letter order "could make reading more
difficult and reduce the willingness of the sighted to help blind people read" (§8b).

---

## 5. Grade 2: logograms, suffixes, word abbreviations

### 5a. Logograms

| Word | Shape | Sources | Proposed Unicode | RNIB key |
|---|---|---|---|---|
| **and** (&) | three-stroke horizontal zigzag: bar on top, **diagonal from top-left to bottom-right**, bar below — the **mirror image of Z** (verified at 200 pt in the RNIB font and by zoom in Newcastle, 1877 and 1927) | the RNIB punctuation chart, the fakoo chart, the poster, the photographed RNIB sheet, the Commons punctuation category, Everson's proposal (Fig. 1 1877 "&", Fig. 3 1927 "AND", Fig. 5 RNIB board) | U+1BEBA | `&` |
| **the** / **th** | short bar with a dot **above** (∸); also "th" inside words, like a thorn: `ÞAT` = that, `HEAÞER` = heather, `Þ:G` = thing | the RNIB punctuation chart, the fakoo chart ("TH(E)"), the poster, the photographed RNIB sheet, Everson p. 2, Fig. 3 ("TH, THE") | U+1BEBB | `>` |

Caution: **the** (dot above the bar) and the **numeral sign** (dot below) differ only by the dot's position.
That is deliberate: the numeral sign adopted in 1937 *is* "an inverted TH character" (§3).

### 5b. Abbreviation sign + letter = suffix
The **abbreviation sign** (two stacked dots, U+1BEC0, key `:`) precedes a letter and shows that letters were omitted.
Moon states the rule on his own alphabet sheet: "Words ending in ING, MENT, TION, and NESS, have the
**last letter put for the whole syllable**, as G for ING, T for MENT, &c. Two dots one above the
other giving notice of the contraction."

That is the rule the font's `clig` feature implements, and it explains why the four signs are
`:G :T :N :S` rather than initials.

| Suffix | Moon | Sources |
|---|---|---|
| ‑ing | `:G` | the RNIB punctuation chart, the fakoo chart, the poster, the photographed RNIB sheet, Everson's proposal, 1927 key |
| ‑ment | `:T` | same |
| ‑tion | `:N` | same |
| ‑ness | `:S` | same |
| ‑ound | `:D` | RNIB, Everson |
| ‑ence | `:E` | RNIB, Everson |
| ‑ful | `:L` | RNIB, Everson |
| ‑ity | `:Y` | RNIB, Everson |

Old charts (1927) and the German ones (fakoo and the poster) have only the first four. The RNIB sheet
and Everson have eight. Compounding (Everson p. 2): `COM:T:G` = commenting, `K‑LEDGE` = knowledge,
`K‑:G` = knowing and `L‑:S` = likeness.
In Swedish `:A` = ä. The 1927 page (§15d) also shows the suffix before a plural: `ORNA:TS` = ornaments.

### 5c. One-letter words (word signs)

| Letter | Word | Sources |
|---|---|---|
| A | (none) | — |
| B | but | RNIB sheet, Everson, letterly |
| C | can | same |
| D | do | same |
| E | every | same |
| F | from | same |
| G | go | same |
| H | have | same |
| I | (none; Everson: "digit one") | — |
| J | just | RNIB sheet, Everson, letterly |
| K | know | same |
| L | like | same |
| M | more | same |
| N | not | same |
| O | (none; Everson: "digit zero") | — |
| P | people | RNIB sheet, Everson, letterly |
| Q | quite | same |
| R | rather | same |
| S | some | same |
| T | that | same |
| U | under | **Everson only**; the RNIB sheet gives no word for U. Duxbury's compiled table separately records `under` → U (§5f) — implementation evidence of a different kind, not a second chart |
| V | very | the RNIB letter chart, the photographed RNIB sheet, Everson (wrong glyph printed), letterly |
| W | was | RNIB sheet, Everson, letterly |
| X | it | same |
| Y | you | same |
| Z | (none) | — |
| WH | which | RNIB sheet, Everson, letterly |
| CH | child | same |

**A different set, in an earlier edition.** Moon's own *Simplified Alphabet* sheet states: "The first
letters of LORD, GOD, JESUS, and CHRIST always stand for those Holy names."

So in the editions that sheet accompanied, **L = Lord, G = God, J = Jesus, C = Christ**. These four
values collide with the modern *like*, *go*, *just* and *can*. It was recorded in §15.5 as a lead
from a Perkins Archive plate, but it is attested. There is no single expansion table for all historical
Moon, and a religious profile would belong to an edition rather than to the script. The font does
not offer one.

### 5d. Multi-letter abbreviations

| Moon | Word | Sources |
|---|---|---|
| ab | about | RNIB sheet, letterly |
| af | after | same |
| ag | again | same |
| cd | could | same |
| gd | good | same |
| nec | necessary | same |
| ll | little | same |
| lr | letter | same |
| sd | said | same |
| shd | should | same |
| wd | would | same |
| yr | your | same |

### 5e. Extra letters (digraphs and extensions)

| Sign | Shape | Use | Proposed Unicode | RNIB key |
|---|---|---|---|---|
| CH | C with a dot inside | child / ch | U+1BEC7 | `%` |
| WH | ∩ with a dot inside | which / wh | U+1BEC8 | `$` |
| Á (A with stroke) | Λ with a foot | Swedish å; Cyrillic Й | U+1BEC9 | — |
| É (E with stroke) | Γ with a tick | Greek η | U+1BECA | — |
| Turned Q | rotated ∠ | tone mark in the Ningbo transcription | U+1BECB | — |
| Ú (U with stroke) | ∪ with a tick | Cyrillic Ч | U+1BECC | — |
| Ẃ (W with stroke) | ∩ with a tick | Cyrillic Щ | U+1BECD | — |
| Ĝ Ĥ Ĵ Ŝ Ŭ (**extension**, not attested) | G, J, S, U with a dot in the open side; H with a dot on its right | Esperanto (§8c) | — | — |
| Dotted letters A E G K L M N P S & (conjectured) | letter + dot | A = addition, E = equals, S = subtraction | U+1BEF0–1BEF9 | — |

### 5f. Duxbury rules (RNIB "Moon Transcribers Instruction Manual", April 1996)
Duxbury DBT (table `eng-xukmoon`, May 1999, with RNIB and Enabling Technologies) offers `[g2]` Grade 2
(all contractions), `[g1]` Grade 1 (**limited** contractions; the help gives "and" as an example, not
an inventory) and `[g0.5]` fully spelled. `[caplv1]` suppresses capitals (recommended), `[caplv3]`
indicates them, and `[/]` prevents contraction inside a letter group. No Moon-to-print. The 1996
manual is the normative Grade 2 reference. Its **full text has not been obtained**, which is not the
same as saying no copy exists anywhere. Public excerpts exist, and so does an RNIB-assisted
implementation derived from the manual.

**Page grid.** The often-quoted "22 characters per line, 21 lines per page" is a *worked example in
Duxbury's help* for an Enabling Technologies Juliet embosser on 13 × 10¾ inch paper excluding
tractor-feed margins. It is not a property of Moon.

**Display with the RNIB font.** The bundled help contradicts itself. A font-specific page describes
optional display and printing with a separately installed RNIB Moon font, and lists cursor-alignment
problems and no support in Search/Replace. But a retained August 2000 limitations page and the
translator-detail page both say Moon-font display is unavailable. Neither has been tested on
Windows. Both are recorded, and neither is adopted.

**Which package was inspected.** DBT 15.1 SR1 for Windows and for Mac carry byte-identical Moon
data. The forward table is `enmocp.btb`, 19,471 bytes, with the header `ENMOCP 3;4 150609`. The
reverse-side table, `enmocb.btb`, has 23,630 bytes and is byte-for-byte identical to the generic
English braille table `engbpc.btb`. That is consistent with the documented absence of Moon-to-print.
The two bundled templates differ in exactly one line: `[g2u][caplv3]` against `[g2u][caplv1]`.

Full fingerprints and method: [`duxbury-inspection.md`](duxbury-inspection.md) and
[`duxbury-mac-inspection.md`](duxbury-mac-inspection.md).

#### 5f-i. Candidate contractions found in Duxbury's table — not adopted

These are **research candidates**, not repertoire. Each was read as a literal in the compiled table
and then seen in a runtime translation. But every runtime run was made in demo mode, which
deliberately inserts the random letters `d`, `e`, `m` and `o` into the output. Nothing here is in
`sources/tables.py` and nothing here is a rule until clean, licensed output confirms it.

| Candidate | Suggested output | What the font does today |
|---|---|---|
| `under` | U | spelled out (§5c keeps the RNIB sheet's 23 word signs) |
| `afternoon` | A F N | spelled out |
| `today`, `to-day` | T D | spelled out |
| `tomorrow`, `to-morrow` | T M | spelled out |
| `tonight`, `to-night` | T N | spelled out |
| `yesterday` | Y D | spelled out |
| `children` | CH + N | CH I L D R E N |

Three words appear in the same table as apparent exceptions: `beethoven`, `firsthand` and `outhaul`.
In them Duxbury keeps T and H as letters, and this font contracts them to the TH sign. Why the
records exist, and in which grade they apply, is unresolved.

#### 5f-ii. Duxbury's grades and this font's levels are not established as equivalent

Measured, not assumed. In a verified Duxbury Grade 1 run, `ch` and `wh` stayed as separate letters
while `the` and `th` used the TH sign. This font's Grade 1 produces the CH and WH digraphs. In a
verified Grade ½ run ("everything spelled out"), `the` still came out as the TH sign. This font
spells it T H E.

The words `knowing`, `likeness` and `knowledge` also differ. Duxbury kept `know` before the suffix
and did not hyphenate `knowledge`. This font instead follows Everson's K‑:G, L‑:S and K‑LEDGE.

The useful question is not which is right but **which source or edition a level promises to
reproduce**. This font's levels reproduce the RNIB sheet, Everson and the 1927 page, and
`tests/compare_1927.py` holds them to it.

---

## 6. The RNIB MOON font (1998)

Family "RNIB MOON" Regular, Fontographer 4.1.5, 31/3/1998. It has 409 named glyphs, **84 with outlines**, and Mac
Roman and Unicode BMP cmaps (with an empty PUA U+F001–F1C0). The `glyf` table is truncated for fontTools but FreeType renders it.
Published by Moon Literacy in 2008 (FontSpace: "freeware, non-commercial").

| Key(s) | Moon glyph |
|---|---|
| `A`–`Z`, `a`–`z` | letters (lower case = upper case) |
| `1`–`9`, `0` | shapes A–I and J (**without** the numeral sign) |
| `#` | numeral sign |
| `>` | the / th logogram |
| `&` | and |
| `$` | WH |
| `%` | CH |
| `:` | abbreviation sign / colon |
| `,` `.` `'` `!` `?` | comma, full stop, apostrophe, exclamation, question |
| `(` `)` | ∴ and ∵ |
| `"` | quotation (2 high dots) |
| `*` | plus (5 dots) |
| `+` | 1 high dot |
| `-` | mid-height hyphen; `‐` U+2010: short high bar |
| `/` | solidus (4 diagonal dots) |
| `=` | equals (3 dots) |
| `_` | verse divider |
| `;` `<` `@` `[` `]` `^` `` ` `` `{` `|` `}` `~`, Latin‑1 accented | **empty** |

Typing convention derived from it (used by the "letterly" converter): `#5` = digit 5, `:g` = ‑ing, `>` = the, `l#` = £.

---

## 7. The Unicode proposal and its status

- WG2 **N4128** / UTC **L2/11‑280** (2011‑06‑29), revision **N4128R** (corrects "1945" → 1845). The author is
  Michael Everson, and the community contact is Dave Pawson. Category B.1. "40 characters" declared, 79 positions
  in the chart.
- Proposed block **1BEA0–1BEFF**:
  - basic alphabet 1BEA0–1BEB9
  - punctuation 1BEBA–1BEC6
  - extensions 1BEC7–1BECD
  - old digits 1BED2–1BED9
  - StaffsMaths 1BEE0–1BEE9
  - conjectured punctuation 1BEEA–1BEEE
  - dotted letters 1BEF0–1BEF9
  - guide brackets 1BEFC–1BEFF
- Proposed collation: A < Á < B < C < CH < D < E < É < F < G < H < I < J < K < L < M < N < O < P < Q < Q̀ < R < S <
  T < U < Ú < V < W < WH < Ẃ < X < Y < Z.
- **Status (Sept 2026)**: still **not encoded**, and absent from the Unicode Pipeline (updated 2026‑08‑04). The
  SMP roadmap keeps only a placeholder. Only ISO 15924 `Moon` (218) exists.

---

## 8. Extensions for other languages (1877 specimens; N4128R pp. 2–3)

Specimens of the Lord's Prayer in 11 languages. Everson transcribes English, French, German, Dutch, Danish, Swedish
(`:A` = å/ä), Russian, Arabic (consonantal transliteration), Armenian, Greek, Hindustani, Ningbo (romanisation with
the turned Q as a tone mark). Page 3 gives Moon ↔ Greek, Arabic, Armenian and Cyrillic tables (attested letters in
red, conjectured in black). The same Moon glyph carries different values across scripts (e.g. the THE logogram is
Greek Θ and Cyrillic Н; the C glyph is Cyrillic С and Greek Χ). Moon (1873) claims 80 languages. The Moon Printing
Works reached 400–476.

### 8a. What was actually published, by language

Fulas 2021 inventories the Foreign List of Moon publications: **191 titles across 40 languages**.
The largest groups are Arabic and Swedish (23 titles each), German (20), Tamil (19), Welsh and
Italian (11), French (10) and Dutch (9). The smallest are single titles in Portuguese, Spanish,
Judeo-Spanish, Japanese, Latin, Luganda, Punjabi, Yoruba, Norse, Shanghai and Batta Mandailing.

Rutherfurd's Appendix D (1898) is the same list from the publisher's side, and it agrees with Fulas.
It includes the three Armenian titles (Psalms 34 and 86; John chap. 3; Primer) and the single
Portuguese one (John chap. 3). Issues [#4](https://github.com/martonpaulo/moon-uniform/issues/4) and [#5](https://github.com/martonpaulo/moon-uniform/issues/5) are trying to reach these titles. Two further scripts appear
there that the 1877 plate does not cover: **Armeno-Turkish** (Matthew in 2 volumes, and Matthew
5–7) and **Azerbijan-Turkish** (4 titles).

Published titles and adapted languages are different counts. The 476 of Moon's own 1898 list is the
number of languages and dialects in which "the Lord's Prayer and other small portions of Scripture
may be had in single sheets". The number in which books were printed is 40.

Rutherfurd also dates one of them: on 3 January 1865 Dr Riggs, resident in Constantinople, wrote
that "copies of the third chapter of St John's Gospel in Armenian had been sent for the instruction
of the blind in Marsovan, Tokat, Sivas, and Harpoot". The Armenian John 3 was therefore in
circulation by 1865, through the American mission network in Anatolia — a narrower acquisition trail
than "c. 1850–1873".

### 8b. Campbell's Revised Moon type for Taiwanese (1888), outside the 1877 plate

The 1877 specimens are not the boundary of the historical multilingual record. Tasing Chiu, "The
tactile reading systems in East Asia" (*Paedagogica Historica*, 2023), documents a separate
adaptation. The missionary **William Campbell** studied Moon in England in 1887 and adapted it for
**Pe̍h-ōe-jī**, the romanisation of Taiwanese. He published four titles with the British and Foreign
Bible Society in **April 1888**. They are *Primary Textbook*, *Reading Practice*, *St Matthew's
Gospel*, and *Conversations with a Temple-keeper*.

It is a Moon adaptation only in the loose sense, and the differences are the point:

| | Moon | Campbell's Revised Moon type |
|---|---|---|
| Repertoire | 26 letters | No d, f, q, r, v, w, x, y or z: romanised Taiwanese does not use them |
| Diacritics | none | **Seven tone marks**, set above the letter |
| Letterforms | Moon's simplified shapes | Redrawn "more similar to the Roman alphabet" — K, P, S and T noticeably so |
| Numerals | numeral sign, or star numerals | Ordinary Arabic figures |
| Direction | boustrophedon | Left to right on every line |
| Full stop | two dots side by side | unchanged |

Chiu reproduces a page of *The Gospel of Matthew Adapted for Blind Readers on the Island of Formosa*
(1888). The book is held by **University of Glasgow Special Collections**, and the page confirms each
row above.
Campbell's stated reason for dropping boustrophedon is the objection the RNIB acted on a century
later: reversing the letter order "could make reading more difficult and reduce the willingness of
the sighted to help blind people read".

Chiu also records that a survey in **1880 found nearly half of the blind people in Glasgow who could
read used Moon type**. That is the earliest readership figure in this catalogue.

The font does not implement this adaptation. Campbell redrew the letters, so it is a different
alphabet that shares a name, and one photographed page is not a chart.

---

### 8c. Esperanto — no adaptation located; an extension

No Moon edition or alphabet for Esperanto has been located, and the complete history of the blind
Esperanto movement names Moon nowhere. The online searches of 2026-11-29 found Esperanto only in
braille (*Esperanta Ligilo*, embossed since 1904). The record is in [`sources.md`](sources.md) §2c.
The font therefore draws the six letters as a labelled **extension** (owner decision D5 A, issue
[#21](https://github.com/martonpaulo/moon-uniform/issues/21)). It follows the one rule Moon already
has for an extra sound. That rule puts a dot inside the letter's open side, which turns C into CH
and W into WH.

| Letter | Sign | Glyph |
|---|---|---|
| Ĉ ĉ | CH itself, the same sound | `moonCH` |
| Ĝ ĝ | G with a dot under its arch | `moonGcircumflex` |
| Ĥ ĥ | H with a dot on its right; H has no open side, and a dot in its unfilled half nearly touches the ring | `moonHcircumflex` |
| Ĵ ĵ | J with a dot in its bowl | `moonJcircumflex` |
| Ŝ ŝ | S with a dot low right; top left is taken by the dotted S of the mathematics set | `moonScircumflex` |
| Ŭ ŭ | U with a dot in its bowl | `moonUbreve` |

## 9. Tools, implementations and fonts found on the web

### Code
- **letterly/letterly.github.io — `moon.html`**: the only code on GitHub using the RNIB font. It is a regex
  text→Moon converter. It handles digits (`#`), and (`&`), the/th (`>`), wh (`$`) and ch (`%`). It also handles
  8 suffixes, 23 word signs, 12 abbreviations and `£` → `l#`. Bug: ‑ment mapped to `:m` instead of `:t`.
- **Duxbury DBT** (commercial): English/Moon tables (`eng-xukmoon`), Grades 2/1/½ and the Enabling Technologies
  embosser "Moon mode". One bundled help page, against two others, describes optional display with a
  separately installed RNIB Moon font (§5f). Its own 2003 users reported that "the software does not make use of a
  Moon font and translated text is presented as Braille".
- **Enterprise Moon translator**: the Queensland Braille Writers Association named it in RNIB's 2009 survey.
  The association uses it alongside Duxbury to produce dotty Moon on Everest embossers. Not inspected here.
- **Online Moon Type Generator** (Byron Knoll): Grade 1, closed source. **dCode**, **CipherChronicle**: A–Z (dCode also
  digits). **fakoo.de**: `text2moon.html` (images in standard Moon, Dotty Moon and Moon‑9), `moon-decoder.html`,
  `moon-lesen.html`.
- **GitHub**: no dedicated Moon-alphabet repository found (`gh search repos/code`).
- Patents citing Moon: US 9,916,770 and US 11,625,105.

### Fonts
| Font | Author / year | Format | Where |
|---|---|---|---|
| RNIB MOON | Moon Literacy, 2008 (file 1998) | TTF | fakoo.de; FontSpace f4927; FFonts; Identifont 26JU |
| Moon 9 | Alexander Fakoó, 2014 (CC BY‑NC‑SA) | TTF | fakoo.de; FontSpace f30443 |
| Dotty‑Moon | Alexander Fakoó, 2014 (CC BY‑SA 3.0) | TTF | fakoo.de; FontSpace f30442 |
| Dotty Moon 5x5 / Moon 4x4 Thin | Crissov, 2014 (CC BY‑SA 3.0) | FontStruct | fontstruct.com/fontstructions/show/929225 |
| Staffs Maths | ? | TTF | wfonts.com |
| Everson's font for N4128 | Michael Everson, 2011 | unpublished | — |
| Fonts named "Moon Type"/"Moon Typeface" (Befonts, dafont…) | — | — | **unrelated** decorative fonts |

### Hardware / production
- Moon Writer (Possum, 1986, see §2b and its handbook)
- Moon Frame (stylus on plastic)
- lead type (from 1923; 14 + 12 types)
- braille embossers in "Dotty Moon": Enabling Technologies, ViewPlus Tiger, Index + Braille Maker
- thermoform
- swell paper
- 3D-printed tablets with Braille and Moon (PMC7076549, 2020)

### Image collections
- Wikimedia Commons `Category:Moon alphabet` (subcategories: charts 5, letters 57, punctuation 20 = the Commons
  punctuation category, writer 1)
- Wellcome Collection: *Light for the Blind*, 3rd ed., 1877, digitised (198 images, public domain)

---

## 10. Books, articles and documents

**Primary (19th–20th c.)**:
- Moon, *Light for the Blind* (1873, 1877, 1879; archive.org, Wellcome)
- Moon, *Reading for the Blind* (primer, UVic)
- Rutherfurd, *William Moon and his work for the blind* (1898)
- Robert C. Moon, "The Moon Type for the Blind" (1910, archive.org)
- Perkins, *List of Moon type books* (1910)
- Wait, *New Aspects of the Uniform Type Folly* (1916)
- Pennsylvania Home Teaching Society catalogue (1924)
- *The Moon Magazine* 86/5 (May 1927)
- Allen, *Finger Reading* (1929)
- Moon Society teaching manual (1943, museum.social-tech.ru)
- AFB, *Manuals for Instruction in Braille and Moon Type* (1958)
- RNIB *Moon Transcribers Instruction Manual* (1996)
- RNIB "Moon Cats" curriculum

**Secondary**:
- Farrell, *The Story of Blindness* (1956)
- Cooper, TSBVI (2006)
- Everson N4128/N4128R (2011)
- Newcastle Vision Support "Dr Moon Page"
- University of Illinois RBML (2010)
- LSU Libraries
- Britannica
- Atlas Obscura
- Geoff Barker (2026)
- TES Magazine
- Second Sense (2018)
- Wikipedias in 15 languages
- omniglot, deafblind.com, fakoo.de, code-knacker.de, obib.de, bergziege-owl.de, kimbols.be,
  clearvisionproject.org, mtm.se, rgbs.ru

⚠ **moonliteracy.org.uk** (official site since 2006, the source of the RNIB font) is hijacked by casino spam as of
Sept 2026. Use the Wayback Machine. bsblind.co.uk and scip.org.uk are dead.

---

## 11. Source-to-source comparison: what differs

### 11a. Coverage matrix (what each source contains)

| Element | 1877 Fig.1 | 1877 Fig.2 | 1927 cover | the poster | RNIB sheet | fakoo fakoo | Moonwriter guide | the unattributed list | Commons SVG | Wikipedia | Commons punctuation | RNIB font | Everson N4128 | Newcastle (web) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A–Z | ✔ | (text) | ✔ | ✔ | ✔ | ✔ | ✔ (stroke) | ✔ | ✔ | — | — | ✔ | ✔ | ✔ |
| and | ✔ (&) | — | ✔ | ✔ | ✔ | ✔ | — | — | — | — | ✔ | ✔ | ✔ | ✔ |
| the/th | — | — | ✔ | ✔ | ✔ | ✔ | — | — | — | — | ✔ | ✔ | ✔ | ✔ |
| Numeral sign | — | — | (old numerals) | — | ✔ | ✔ | — | ✔ | — | ✔ | ✔ | ✔ | ✔ | — |
| Digits A–J | — | — | — | — | ✔ | ✔ | — | ✔ | — | ✔ | — | ✔ | ✔ | — |
| Old digits (diagonals) | — | — | ✔ | — | — | — | — | — | — | — | — | — | ✔ | — |
| StaffsMaths | — | — | — | — | — | — | — | — | — | — | — | — | ✔ | — |
| Suffixes :G :T :N :S | — | — | ✔ | ✔ | ✔ | ✔ | — | — | — | — | — | (via `:`) | ✔ | — |
| Suffixes :D :E :L :Y | — | — | — | — | ✔ | — | — | — | — | — | — | (via `:`) | ✔ | — |
| One-letter words | — | — | — | — | ✔ (23) | — | — | — | — | — | — | — | ✔ (24, with U) | — |
| Abbreviations ab…yr | — | — | — | — | ✔ (12) | — | — | — | — | — | — | — | — | — |
| £ / pence | — | — | — | — | ✔ | — | — | — | — | — | — | — | ✔ | — |
| CH / WH | — | — | — | — | ✔ | — | — | — | — | — | — | ✔ | ✔ | — |
| , . : ' ! ? ‑ | — | (. ,) | ✔ | — | ✔ | ✔ | — | — | — | — | ✔ | ✔ | ✔ | ✔ (no ‑) |
| ( ) / quotes | — | — | ✔ | — | ✔ | ✔ | — | — | — | — | ✔ | ✔ | ✔ | ✔ |
| + | — | — | — | — | — | ✔ | — | — | — | — | — | ✔ (`*`) | ✔ (conj.) | — |
| Verse divider | — | — | ✔ | — | — | — | — | — | — | — | — | ✔ (`_`) | ✔ | — |
| Guide brackets | — | — | (note) | — | — | — | — | — | — | — | — | — | ✔ | — |
| Other languages | — | ✔ (11) | — | — | — | — | — | — | — | — | — | — | ✔ | — |

### 11b. Shape differences, element by element

| Element | Variant 1 | Variant 2 | Variant 3 |
|---|---|---|---|
| **H** | solid dot (1877 Fig. 2) | thick ring (1877 Fig. 1, 1927, the poster, fakoo, Newcastle) | half-filled circle ◐ (RNIB, font, the unattributed list, Everson) |
| **A V K X** | symmetric angles (all charts) | diagonal + one straight side (Moonwriter) | — |
| **P Q** | bar with a short hook (all charts) | centre to a bottom corner + bottom edge (Moonwriter) | — |
| **C D** | semicircles | three-quarter circles (Moonwriter) | — |
| **B J F G** | curved hook (all charts, and the Moonwriter) | — | shorter, more angular hook in the 1877 embossed types |
| **U W** | semicircles | arc + straight legs (Moonwriter) | — |
| **and** | angular Ƨ, long bars (RNIB font, Newcastle) | Ƨ with short bars / steep diagonal (1877, 1927) | pixelated Ƨ (Commons PNG) |
| **the** | ∸ dot above bar (all) | 1927 labelled "TH, THE"; fakoo "TH(E)" | — |
| **Numeral sign** | bar with round dot below (RNIB, font, Everson) | Commons PNG: **square** dot | not used in 1927 |
| **Exclamation** | stem + dot | Commons PNG: stem + **empty ring** | — |
| **Question** | bar with hook down at right (all) | Commons PNG: **extra dot above** | — |
| **Hyphen** | baseline short bar (Everson) | mid-height (`-` in the font) / high (U+2010 in the font) | Commons PNG: long mid bar, **identical to T** |
| **Comma / semicolon** | 1 low dot = comma (RNIB, Everson) | fakoo: same sign for `,` and `;` | 1927: "short stop" |
| **Colon vs abbreviation sign** | same shape everywhere; Everson encodes only the abbreviation sign | — | — |
| **Parentheses / quotes** | ∴ open, ∵ close (RNIB, font, Everson) | fakoo: same pair for `("` and `)"` | Everson conjectures separate quotes (2 high dots) |
| **Plus** | 5-dot cross (fakoo, Everson conj., font `*`) | RNIB font `+` = 1 high dot | absent in RNIB charts |
| **Digits** | numeral sign + A–J (standard) | ticked diagonals, 0=O, 1=I (1877–1927) | StaffsMaths |
| **Suffixes** | 4 (1927, the poster, fakoo) | 8 (RNIB, Everson) | — |
| **One-letter words** | 23 (RNIB, no U) | 24 (Everson, `U = under`; V printed with the B glyph) | — |
| **Direction** | boustrophedon with guide brackets (1877–1990) | left→right (RNIB since 1990; font; Duxbury) | — |

### 11c. Data differences
1. **U = under** only in Everson.
2. **V** printed with the B glyph in Everson's table.
3. Duxbury's Grade 1 keeps limited contractions. "and" is its documented example, and a verified run also
   kept the TH sign. Wikipedia describes Grade 1 as one-letter-per-letter (§5f-ii).
4. Dates: N4128 said 1945 (error), and N4128R says 1845. The other dates are 1843 (conception), 1845
   (publication) and 1847 (first book).
5. "40 characters" vs 79 chart positions.
6. Languages: 80 (Moon 1872), 346 (RNIB board), "more than four hundred" (*The Moon System*, 1962), 400+
   (Newcastle), 471 (Omniglot) and **476**. The 476 is the figure printed in Moon's own 1898 publication list
   ("in 476 languages and dialects", Rutherfurd 1898, Appendix D). It is footnoted there as the number he
   ultimately reached. Separately, Fulas 2021 inventories **191 published Moon titles across 40 languages** in
   the Foreign List. That is the count of books rather than of single-sheet adaptations.
7. Basic shapes: 8 (RNIB manual and RNIB 2008/2009) vs 9 (Moon 1873) vs 14 physical types vs "5 forms × 4
   rotations" (1877) vs 6 patterns (fakoo). See §2.
8. letterly maps ‑ment to `:m` (bug).
9. The RNIB font has no glyphs for `;` or accented letters. fakoo recommends AE OU UE SS for umlauts. Everson
   records `:A` = ä in Swedish.
10. Names of the 3-dot signs: "parenthesis" (RNIB, 1927), "Klammer/Anführung" (fakoo), "LEFT/RIGHT
    PARENTHESIS" (Everson).

---

## 12. Figures

[`figures/`](figures/) holds only images rendered from this project's own fonts: the weights and the
historical alternates, the dot-matrix variant, and the hinting comparison. Proof sheets, specimen
pages and composed pages are generated into `build/` by `make proof`, `make specimen` and
`make boustrophedon`. They are not committed. Figures that reproduced third-party charts or
photographs were removed when the sources were removed, and what they showed is stated in §11
instead.

## 13. Rendering in Unicode: what is possible

Moon is **not encoded**, and the proposed code points U+1BEA0–1BEFF remain unassigned (Sept 2026). There are three
routes:

1. approximation with existing Unicode look-alikes (table below, verified visually against the RNIB font)
2. faithful rendering with the RNIB font through its ASCII keys
3. a dedicated font mapping the proposed code points. Moon Uniform did so until 2026-12, and maps
   Latin and the other scripts' code points only since the owner dropped the block ([#54](https://github.com/martonpaulo/moon-uniform/issues/54))

The Moon‑9 variant is also representable in braille patterns (U+2800).

| Moon | Look-alike | Code point | Quality |
|---|---|---|---|
| A | Λ | U+039B | ✔ |
| B | ᒐ | U+1490 | ✔ (Canadian syllabics font) |
| C, D | C, Ɔ | U+0043, U+0186 | ✔ |
| E | Γ | U+0393 | ✔ |
| F, G | ᒋ, ᒉ | U+148B, U+1489 | ✔ |
| H | ◐ | U+25D0 | ✔ |
| I, J | ǀ, J | U+01C0, U+004A | ✔ |
| K, X | <, > | U+003C, U+003E | ✔ |
| L, M, Y | L, ┐, ┘ | U+004C, U+2510, U+2518 | ✔ |
| N, O, V, Z | N, O, V, Z | | ✔ |
| P, Q | ∠, ⦣ | U+2220, U+29A3 | ≈ (full diagonal instead of a short hook) |
| R, S, T | \, /, — | | ✔ |
| U, W | ∪, ∩ | U+222A, U+2229 | ✔ |
| and | Ƨ | U+01A7 | ≈ (curved; no angular mirrored Z exists) |
| the / th | ∸ | U+2238 | ✔ |
| numeral sign | ⨪ | U+2A2A | ✔ |
| digits | ⨪ + letter | | ✔ |
| abbreviation sign / suffixes | : + letter | U+003A | ✔ |
| comma, full stop, apostrophe | . ‥ ˙ | U+002E, U+2025, U+02D9 | ✔ |
| exclamation, question | !, ¬ | U+0021, U+00AC | ✔ / ≈ |
| hyphen | ˍ | U+02CD | ✔ |
| parentheses | ∴ ∵ | U+2234, U+2235 | ✔ |
| plus | ⸭ | U+2E2D | ≈ (rare in fonts) |
| verse divider | = | | ✔ |
| CH, WH | C·, ⩀ | —, U+2A40 | ✖ / ✔ |
| letters with stroke | Λ̶ Γ̶ ∪̶ ∩̶ | + U+0336 | ≈ |
| guide brackets | ⎛ ⎝ ⎞ ⎠ | U+239B/239D/239E/23A0 | ✔ |
| old digits 2–9, StaffsMaths 0 6 7 9 | — | — | ✖ |

---

## 14. Decisions for the uniform font (2026‑09‑04)

| # | Contradiction | Decision |
|---|---|---|
| C1 | Digit system | numeral sign + A–J by default; old system `ss01`, StaffsMaths `ss02` |
| C2 | Quotation marks | the parenthesis triangles ∴ ∵ (two high dots as `ss04`) |
| C6 | Shape of H | half-filled small circle (ring `ss03`, 1877 dot `ss06`) |
| C7 | One-letter words | the 23 of the RNIB sheet; no U |
| C3 | Hyphen | baseline |
| C4 | Plus | 5-dot cross on `+` |
| C5 | ? and ! | standard forms |
| C8 | Colon / abbreviation sign | one glyph; `;` = comma |
| C9 | Other scripts | English default; Greek, Cyrillic, Armenian, Arabic as separate mappings reusing the glyphs |
| — | Suffixes | the 8 of the RNIB sheet; ‑ment = `:T` |
| — | Levels | Grade 2 default; "1927 style"; Grade 1; Grade ½ (features) |
| — | Design | monospaced, square cell, single stroke with round caps; composites occupy whole cells |

---

## 15. The "Moon Uniform" font — state

The font is built from this catalogue: [`font-reference.md`](font-reference.md) is its manual,
[`../CHANGELOG.md`](../CHANGELOG.md) its history. What follows is what was built and, more usefully,
what was verified.

### 15.1 What the font contains

Three static weights, 403 glyphs, 1345 code points. The font holds the 26
letters, the two logograms, the digraph letters, three numeral systems and the letters with stroke.
Its punctuation is that of the RNIB sheet plus Everson's conjectured signs. It also has the guide
brackets. The dotted letters for mathematics and the turned Q are recorded here but not drawn: their
only code points were Everson's proposed block, which left the font ([#54](https://github.com/martonpaulo/moon-uniform/issues/54)). Grade 2 contraction, the 1927 level, Grade 1 and fully spelled text are feature
switches. Greek, Cyrillic, Armenian and Arabic are mapped by the shape rule of §8, with what is
attested separated from what is conjectured. The code points cover Google Fonts' Latin Core set.
Moon has no sign for its 13 spacing accents: 11 set an empty cell, and ˆ and ˇ, which Unicode calls
letters, set a short high bar that is not a Moon sign, as does the Arabic tatweel. The dotless ȷ is the J, the African Latin
letters ɛ ɔ ɲ ɓ ɗ ƙ ƴ fall back to E O N B D K Y, and the Urdu ٹ ڈ ڑ follow ت د ر, all conjectures ([`font-reference.md`](font-reference.md#characters-moon-does-not-write)).

### 15.2 What was verified, and how

| Claim | How it is checked | Result |
|---|---|---|
| The contraction rules reproduce real Moon | `tests/compare_1927.py` shapes the reconstructed text of page 42 of the May 1927 magazine and compares it with Everson's transcription | 179 words, zero mismatches |
| Behaviour does not regress | `tests/regression.py`: 46 cases, each with its expected glyph sequence written before the run, on the OTF, the TTF and the Bold | passes |
| The page tools preserve reading order and fit the page | `tests/layout.py` | passes |
| The braille transport gives each sign its own code | `tests/braille_transport.py` | passes |
| Character coverage | `tests/coverage_fontvs.py`, reproducing the fontvs.com calculation | 100 % for the fifteen languages of that set |
| Binary sanity | `fontbakery check-opentype`, `python -m ots` | no failures |

### 15.3 Findings the historical test produced

Reproducing the 1927 page changed the font rather than confirming it, which is the point of testing
against a real page:

- The 1927 text uses **no one-letter word signs and no abbreviations**, but does use the digraphs,
  THE, AND and four suffix signs. That is a level between Grade 1 and Grade 2, now available as its
  own switch.
- The word "the" is written as its logogram even at that level.
- A suffix sign survives before a plural s (`ORNA:TS` for ornaments).
- `-ound`, `-ence`, `-ful` and `-ity` do **not** appear in 1927. They are later RNIB additions, so
  they belong to the Grade 2 switch and not to the 1927 one.

### 15.4 What an independent audit found, and what changed

An audit of version 0.7, commissioned from another system and kept in
[`research/`](research/), reproduced eleven defects. All eleven were fixed. The summary and the
mapping to commits are in [`research/README.md`](research/README.md). The four that mattered most:

- English contractions were reaching **other languages and scripts**: Polish `do domu` lost a letter,
  Arabic and Greek text was mangled. The lexical features are now registered for English alone.
- The 3×3 braille transport **merged letters** (B with L, E with F). It is now an explicit code table,
  unique by construction. It raises an error on a code point it cannot carry instead of dropping it.
- The 5×5 dot variant **merged 26 groups of signs**, including I with the exclamation mark. Now none.
- The boustrophedon composer reversed **glyphs instead of cells**, so a composite was read backwards
  on a reverse line.

The audit also asked for four scope statements, which are now in the README and the font reference:

- code point coverage is not language support
- the RNIB keyboard convention and plain-text semantics differ
- a font is not a transcription pipeline
- tactile use is unvalidated

### 15.5 Historical leads the audit added

Recorded here so they are not lost, and marked for what they are: leads, not findings.

- The Unicode **roadmap placeholder for Moon has moved** to U+161A0–161FF. The 2011 range this font
  maps is a compatibility layer for the proposal, not an approved encoding. Neither range is a safe
  place to store text.
- A Unicode memorandum from **2002** (L2/02-067) predates Everson's proposal by nine years and
  describes alternating lines without mirrored characters, from a reader's own experience.
- ~~A Perkins Archive plate shows that in one edition the initials of Lord, God, Jesus and Christ
  stood for those names~~. **Settled, and no longer a lead.** Moon's own *Simplified Alphabet* sheet
  states the rule outright, so it is attested and recorded in §5c. The conclusion stands: there is no
  single expansion table for all historical Moon, and a religious profile would belong to an edition.
- The 1877 catalogue lists a **Portuguese John 3** and an **Armenian primer**. The second is a more
  direct route to a complete Armenian alphabet than inferring one from shapes.
- The 1877 specimens include **Ningbo and Hindustani**, so "no Moon source covers those scripts" is
  too broad a statement: there are romanised adaptations whose conventions would have to be studied.
- ~~The APH Museum holds a **Possum Moonwriter with a draft user handbook**, which would validate the
  `ss05` forms~~. **Obtained 2026-12-08 and read**: `ss05` follows it (§2b,
  [#119](https://github.com/martonpaulo/moon-uniform/issues/119)).
- A dedicated **Moon type generator** exists on GitHub (`bloo-berries/Moon-Type-Generator`), which
  corrects this catalogue's earlier claim that none did. It uses approximate Unicode characters
  rather than a font.
