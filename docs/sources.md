# Sources

Every source behind this project: what it is, when it was consulted, how it was accessed, what it
established, and where to obtain it. **The sources are cited, not copied.** Charts, proposals,
photographs and third-party fonts are consulted at their own locations and their content lives on
here as descriptions, tables and measurements, which is what a catalogue is for. Only material this
project produced, or material under a licence that clearly permits redistribution, is stored in the
repository.

Modes of access: **read** (opened and read), **downloaded** (obtained and analysed locally, not
retained), **search result** (seen only as a snippet; confirm before citing), **failed** (attempted,
with the reason).

---

## 1. The primary sources of the script

| Source | Where to obtain it | Access | What it established here | Rights |
|---|---|---|---|---|
| **RNIB alphabet sheet** — the 26 letters with the word each stands for, numerals, punctuation, eight suffixes, twelve abbreviations, £ and pence | `deafblind.com/moon.html`; the same charts survive in the Wayback Machine copy of `bsblind.co.uk/full/moon/` (2003-02-09) | 2026-09-04, read; a printed copy photographed | The Grade 2 tables in [`catalogue.md`](catalogue.md) §5 and the default decisions in §14 | © RNIB and the page authors. Not redistributed |
| **Everson, Michael.** *Preliminary proposal for encoding the Moon script in the SMP of the UCS*, WG2 N4128 / L2/11-280 (2011-06-29) and its revision N4128R | `unicode.org/wg2/docs/n4128.pdf` and the UTC document register | 2026-09-04, downloaded, every page rendered at 110–400 dpi | Character names and proposed code points; the three numeral systems; the conjectured punctuation; the language extensions; **the transcription of page 42 of the 1927 magazine**, which is this project's historical test; the K‑LEDGE compound | © Michael Everson. Publicly available, not openly licensed. Not redistributed |
| **The Moon Magazine**, vol. 86 no. 5, May 1927 (Moon Society / National Institute for the Blind) | Reproduced as Figures 3 and 4 of N4128R | 2026-09-04, read at 400 dpi | The 1927 key: four suffix signs, the old-style numerals, the punctuation names. The embossed page 42 is the text [`../tests/compare_1927.py`](../tests/compare_1927.py) reproduces | Historical; the reproduction is Everson's |
| **Moon, William.** *Light for the Blind*, London: Longmans, 1st ed. 1873, 3rd ed. 1877 | archive.org `lightforblindah00moongoog` and `b2487727x`; Wellcome Collection `works/kvqj6gvn` (198 images, public domain) | 2026-09-04, OCR downloaded and searched | "Only nine characters of the simplest formation placed in various positions" (1873, p. 7); 80 languages by 1872; the 1877 alphabet chart and the language specimens, via Everson's Figures 1 and 2; the catalogue that lists a **Portuguese John 3** and an **Armenian primer** | Public domain |
| **fakoo.de** — German alphabet chart, verbal description of every sign, and the Moonwriter writing-square guide | `fakoo.de/moon.html` and the pages it links | 2026-09-04, read; the text version printed | A second reading of every shape; `;` written as the comma; the triangles doubling as quotation marks; the `ss05` Moonwriter forms | © Alexander Fakoó. Not redistributed |
| **Wikimedia Commons**, `Category:Moon alphabet` and its subcategories | `commons.wikimedia.org` | 2026-09-04, read | A vector reading of the letters; the variant punctuation drawings that disagree with the RNIB sheet, recorded in [`catalogue.md`](catalogue.md) §11b | Public domain or CC BY-SA, per file |
| **Wikipedia**, `Moon type` (English) and the numeral tables in the English and Basque articles | `en.wikipedia.org/wiki/Moon_type` | 2026-09-04, read | Framing; the numeral system, transcribed into §3 | CC BY-SA 4.0 |
| **Omniglot**, `omniglot.com/writing/moon.htm` | — | 2026-09-04, search result | The count of languages the Moon Printing Works reached | © Omniglot |
| **Newcastle Vision Support**, "Dr Moon Page" (PDF) | `newcastlevisionsupport.org.uk` | 2026-09-04, downloaded and read | "14 characters used at various angles"; printing from type since 1923 (14 types plus 12 for contractions and punctuation); about 400 readers in the UK | © the organisation |
| **Cooper, Holly L.** "A Brief History of Tactile Writing Systems for Readers with Blindness and Visual Impairments", TSBVI, 2006 | `tsbvi.edu` | 2026-09-04, downloaded and read | Production methods: Duxbury's Moon table, "dotty Moon" on an embosser, Moon Writers, thermoform, swell paper, the RNIB "Moon Cats" curriculum | © TSBVI |
| **Duxbury Systems**, "What is Moon" and "English Moon Translation Table Details" (DBT 12.7) | `duxburysystems.com` | 2026-09-04, read | That the commercial table derives from the RNIB *Moon Transcribers Instruction Manual* (April 1996); the grade codes; the capital indicator; that output for characters without a Moon equivalent is "arbitrary" | © Duxbury Systems |
| **Duxbury Systems**, DBT 15.1 SR1 and Shared License Server 1.00.0000 installers | User-supplied `dbt-1501sr1.msi` and `duxsls-0100.msi`, from the [official download page](https://www.duxburysystems.com/product2.asp?action=up&level=major&product=DBT+Win) | 2026-09-06, statically extracted and inspected; products not executed | Full findings, exact fingerprints, candidate contractions, documentation conflicts, proposals and reproducible research context in [`duxbury-inspection.md`](duxbury-inspection.md); proposals remain unapplied | © Duxbury Systems and the respective bundled authors. Installer contents and the third-party alphabet image are not redistributed in this repository; only the project's English analysis is archived |
| **Duxbury Systems**, DBT for Mac 15.1 SR1, installed app and `dbt-1501sr1.dmg` | User-supplied app/image; [Mac product page](https://www.duxburysystems.com/dbt_mac.asp) and [demo-mode explanation](https://www.duxburysystems.com/faq2.asp?faq=17) | 2026-09-06, static inspection plus normal GUI/CLI experiments in demo mode | Identical Moon assets, marked runtime observations, differences from the font's profiles, transport hazards and an observed Insert File crash. Full analysis and measured data: [`duxbury-mac-inspection.md`](duxbury-mac-inspection.md), [`duxbury-mac-observations.json`](duxbury-mac-observations.json) | Vendor assets and private screenshots are not redistributed. Repository data contains this project's synthetic inputs, observed outputs with demo characters intact, selected measurements and analysis |
| **Maartman, Jack** (via Rick McGowan). "In Regard to Moon", L2/02-067, 2002-02-08 | `unicode.org/L2/L2002/02067-moon.htm` | 2026-09-05, via the received audit | A Moon reader's account of alternating lines without mirrored characters, nine years before Everson | © the authors |
| **RNIB MOON font**, Fontographer 1998, published by Moon Literacy 2008 | mirrored on fakoo.de and FontSpace; the original site `moonliteracy.org.uk` is **hijacked by casino spam** as of 2026-09 and must not be used | 2026-09-04, downloaded and analysed with fontTools and FreeType | The keyboard convention this font follows (`&` `>` `#` `%` `$` `:`), documented in [`font-reference.md`](font-reference.md) | **Freeware, non-commercial. Never redistributed, and never a source of outlines** |
| **Dotty-Moon** and **Moon 9** fonts (Alexander Fakoó, 2014) | fakoo.de | 2026-09-05, downloaded and inspected | That a dot variant and a 3×3 braille encoding exist, and how they are licensed | CC BY-SA 3.0 and CC BY-NC-SA. **Consulted, not copied**: the dot-matrix outputs here are derived from this project's own outlines |

## 2. Standards and infrastructure

| Source | Access | What it established |
|---|---|---|
| Unicode Pipeline (updated 2026-08-04) and the SMP roadmap | 2026-09-04 read; roadmap re-checked 2026-09-05 | Moon is **not encoded**. The 2011 proposal's range U+1BEA0–1BEFF was never approved, and the roadmap placeholder has since moved to **U+161A0–161FF**. The font maps the 2011 range for compatibility with the proposal, not as an encoding to store text in |
| ISO 15924 `Moon` (218); Wikidata Q918391 | 2026-09-04, read | The registered script code and the authority identifiers |
| fontvs.com — its language-support scripts and `data/languages.msgpack` | 2026-09-05, downloaded and read | That coverage is counted as CLDR `exemplar_chars.all` code points present in the cmap, reproduced in [`../tests/coverage_fontvs.py`](../tests/coverage_fontvs.py) |
| SIL Open Font License 1.1; CC BY 4.0 | 2026-09-04 and 2026-09-06, downloaded | [`../OFL.txt`](../OFL.txt) and [`../documentation-license-CC-BY-4.0.txt`](../documentation-license-CC-BY-4.0.txt) |

## 3. Leads not yet obtained

Recorded so the next attempt starts from a location rather than a memory.

| Document | Status | What it would settle |
|---|---|---|
| RNIB *Moon Transcribers Instruction Manual*, April 1996 | Not available online; its authority is confirmed by Duxbury's documentation | The complete Grade 2 exceptions, the capital indicator, numerals and page grids |
| The Armenian primer listed in the 1877 catalogue | Entry found in the catalogue's own OCR; the book not located | A complete Armenian alphabet, instead of the twelve attested letters |
| The Portuguese John 3 listed in the same catalogue | Entry found; the book not located | Real Portuguese conventions for accents and punctuation |
| Possum Moonwriter *User's Handbook* | Existence confirmed in the APH Museum record (accession 1992.359, c. 1986); text not obtained | The traced letter forms and the stroke order behind `ss05` |
| Cryer, Home and Wilkins, *User requirements for Moon* (2011) | Known from a citation only | What teachers and specialists reported needing |
| Physical embossing of this font | Not tested | Whether the stroke weights and cell sizes work by touch |

## 4. Other sources consulted

Read: `code-knacker.de` (a German table), `github.com/letterly/letterly.github.io` (a converter using
the RNIB font, which maps `-ment` wrongly), the Wellcome record for the 1877 edition, the Commons file
pages for the chart images.

Seen only as search results, and used only where the snippet was enough: Britannica; Atlas Obscura;
TES Magazine; Second Sense (2018); a State Library of New South Wales blog (2026); the University of
Illinois RBML; ClearVision; the University of Birmingham's Moon Project (1996–1997) and McCall &
McLinden (2001); the Perkins Archive plate showing that the initials of Lord, God, Jesus and Christ
stood for those names in one edition; `github.com/bloo-berries/Moon-Type-Generator`; the German,
Spanish, French, Polish, Russian, Ukrainian, Japanese, Korean, Chinese and Basque Wikipedias;
FontSpace and Identifont licence statements; two USPTO patents citing Moon.

Failed: `scriptsource.org/scr/Moon` (403), LSU Libraries (certificate), `zgmx.org.cn` (connection
refused), the guessed Dutch and Swedish Wikipedia titles (404).

Historical works listed but not read in full: Wait, *New Aspects of the Uniform Type Folly* (1916);
Perkins, *List of Moon type books* (1910); the Pennsylvania Home Teaching Society catalogue (1924);
Allen, *Finger Reading* (1929); Rutherfurd, *William Moon and His Work for the Blind* (1898); the AFB
*Manuals for Instruction in Braille and Moon Type* (1958); Moon Society teaching manual (1943).

### Received material-priority report

The owner supplied `moon-uniform-source-material-priorities.md` on 2026-09-06. It is archived
byte-for-byte as [`research/material-priorities.md`](research/material-priorities.md): 50,182 bytes,
SHA-256 `2e6c7db1b638f855644cb02eb3fe7fa7d8dba90ee3f0e769dd7fa9b34459a9c3`.
Its acquisition priorities, source-availability claims and issue references are received research,
not independently revalidated facts or accepted instructions. No acquisition request, issue update
or proposed research pass was performed merely because the document recommends one. The supplied
Markdown hard line breaks are preserved with the original content. Referenced third-party source
documents are cited, not copied into the repository.

## 5. What this repository stores

| Kind | Where | Licence |
|---|---|---|
| Fonts and build sources | [`../fonts/`](../fonts/), [`../sources/`](../sources/), [`../tools/`](../tools/), [`../tests/`](../tests/) | SIL OFL 1.1 |
| Documentation and the catalogue | [`.`](.) | CC BY 4.0 |
| Figures | [`figures/`](figures/) | Rendered from this project's own fonts, CC BY 4.0 |
| The received audit's evidence | [`research/`](research/) | Produced for the project owner; see [`research/README.md`](research/README.md) |

Nothing else is stored. Reference material consulted during the work was removed from the working
tree once the catalogue recorded what it established.

> **Before publishing:** files removed from the working tree remain in this repository's Git history.
> A repository that becomes public needs either a history rewrite (`git filter-repo`) or a fresh
> history, so that the third-party charts, proposals and the RNIB font are not distributed with it.
