# Sources

Every source behind this project: what it is, when it was consulted, how it was accessed, what it
established, and where to obtain it. **The sources are cited, not copied.** Charts, proposals,
photographs and third-party fonts are consulted at their own locations. Their content lives on
here as descriptions, tables and measurements, which is what a catalogue is for. Only material this
project produced, or material under a licence that clearly permits redistribution, is stored in the
repository.

Modes of access: **read** (opened and read), **downloaded** (obtained and analysed locally, not
retained), **search result** (seen only as a snippet; confirm before citing), **failed** (attempted,
with the reason).

Every source carries the link it was reached through, so it can be reopened without being
rediscovered. What is still **wanted**, and who holds it, is tracked separately in
[`materials.md`](materials.md). This file records what a source established once it had been read.

---

## Contents

- [1. The primary sources of the script](#1-the-primary-sources-of-the-script)
- [2. Standards and infrastructure](#2-standards-and-infrastructure)
- [2b. Modern research on Moon readers](#2b-modern-research-on-moon-readers)
- [2c. Historical catalogues and holdings](#2c-historical-catalogues-and-holdings)
- [3. Leads not yet obtained](#3-leads-not-yet-obtained)
- [4. Other sources consulted](#4-other-sources-consulted)
- [5. What this repository stores](#5-what-this-repository-stores)

## 1. The primary sources of the script

| Source | Where to obtain it | Access | What it established here | Rights |
|---|---|---|---|---|
| **RNIB alphabet sheet** — the 26 letters with the word each stands for, numerals, punctuation, eight suffixes, twelve abbreviations, £ and pence | `deafblind.com/moon.html`; the same charts survive in the Wayback Machine copy of `bsblind.co.uk/full/moon/` (2003-02-09) | 2026-09-04, read; a printed copy photographed | The Grade 2 tables in [`catalogue.md`](catalogue.md) §5 and the default decisions in §14 | © RNIB and the page authors. Not redistributed |
| **Everson, Michael.** *Preliminary proposal for encoding the Moon script in the SMP of the UCS*, WG2 N4128 / L2/11-280 (2011-06-29) and its revision N4128R | `unicode.org/wg2/docs/n4128.pdf` and the UTC document register | 2026-09-04, downloaded, every page rendered at 110–400 dpi | Character names and proposed code points; the three numeral systems; the conjectured punctuation; the language extensions; **the transcription of page 42 of the 1927 magazine**, which is this project's historical test; the K‑LEDGE compound | © Michael Everson. Publicly available, not openly licensed. Not redistributed |
| **The Moon Magazine**, vol. 86 no. 5, May 1927 (Moon Society / National Institute for the Blind) | Reproduced as Figures 3 and 4 of N4128R | 2026-09-04, read at 400 dpi | The 1927 key: four suffix signs, the old-style numerals, the punctuation names. The embossed page 42 is the text [`../tests/compare_1927.py`](../tests/compare_1927.py) reproduces | Historical; the reproduction is Everson's |
| **Moon, William.** *Light for the Blind*, London: Longmans, 1st ed. 1873, 3rd ed. 1877 | archive.org `lightforblindah00moongoog` and `b2487727x`; Wellcome Collection `works/kvqj6gvn` (198 images, public domain) | 2026-09-04, OCR downloaded and searched | "Only nine characters of the simplest formation placed in various positions" (1873, p. 7); 80 languages by 1872; the 1877 alphabet chart and the language specimens, via Everson's Figures 1 and 2; the catalogue that lists a **Portuguese John 3** and an **Armenian primer** | Public domain |
| **Moon, William.** *A Simplified Alphabet for the use of the Blind* — the embossed sheet published at 104 Queen's Road, Brighton, with its printed instructions and "Classified Alphabet" | Original at the [Library Company of Philadelphia](https://librarycompany.org/); photographed as Figure 4.19 of Fulas 2021 | 2026-09-06, read from the reproduction at native resolution | Moon's own statement of boustrophedon and the guide brackets, the suffix rule, the full stop and short stop, the verse divider, the TH/THE sign, the eight-group classification with AND in the N/Z group, and that **the initials of Lord, God, Jesus and Christ stood for those names** ([`catalogue.md`](catalogue.md) §4, §5b, §5c) | Historical sheet; the photograph is Fulas's. Not redistributed |
| ***The Moon System***, Regency Press, Brighton, 1962 — the RNIB manual page naming the eight base signs, and the numeral plate on p. 8 | Photographed as Figures 4.21 and 4.22 of Fulas 2021; the complete book is not located | 2026-09-06, read from the reproductions | The RNIB names for the eight base signs, and the dated numeral history: **star numerals adopted 1847, Arabic figures adopted 1880, and in 1937 "a numeral sign, which is an inverted TH character"** ([`catalogue.md`](catalogue.md) §2, §3) | © RNIB / Regency Press. Not redistributed |
| **Chiu, Tasing.** "The tactile reading systems in East Asia: missionaries, colonialism, and unintended consequences", *Paedagogica Historica*, 2023 | [doi:10.1080/00309230.2023.2269860](https://doi.org/10.1080/00309230.2023.2269860) | 2026-09-06, read | **Campbell's Revised Moon type for romanised Taiwanese (1888)** and its divergences; that a survey in 1880 found nearly half the blind readers in Glasgow used Moon ([`catalogue.md`](catalogue.md) §8b). Its Figure 1 reproduces a page held by University of Glasgow Special Collections | © the author and Taylor & Francis. Not redistributed |
| **fakoo.de** — German alphabet chart, verbal description of every sign, and the Moonwriter writing-square guide | `fakoo.de/moon.html` and the pages it links | 2026-09-04, read; the text version printed | A second reading of every shape; `;` written as the comma; the triangles doubling as quotation marks; the first reconstruction of the `ss05` Moonwriter forms | © Alexander Fakoó. Not redistributed |
| **Hill, Eileen and Tobin, Michael J.** Possum Moon-Writer *User's Handbook*, draft copy, Possum Controls Limited with the RNIB, c. 1986 | Courtesy of The Dot Experience at the American Printing House for the Blind, accession 1992.359; a scan received under the museum's permission form | 2026-12-08, every page read | The stroke order of each letter in words and the letters on its embossed sheets, which `ss05` follows ([`catalogue.md`](catalogue.md) §2b, [#119](https://github.com/martonpaulo/moon-uniform/issues/119)); 20 characters to a line, left to right only | © the authors and the museum. The scan and every crop of it stay outside the repository |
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
| **Dotty-Moon** and **Moon 9** fonts (Alexander Fakoó, 2014) | fakoo.de | 2026-09-05, downloaded and inspected | That a dot variant and a 3×3 braille encoding exist, and how they are licensed | CC BY-SA 3.0 and CC BY-NC-SA. **Consulted, not copied**: the braille transport here is this project's own code table |

## 2. Standards and infrastructure

| Source | Access | What it established |
|---|---|---|
| Unicode Pipeline (updated 2026-08-04) and the SMP roadmap | 2026-09-04 read; roadmap re-checked 2026-09-05 | Moon is **not encoded**. The 2011 proposal's range U+1BEA0–1BEFF was never approved, and the roadmap placeholder has since moved to **U+161A0–161FF**. The font maps the 2011 range for compatibility with the proposal, not as an encoding to store text in |
| ISO 15924 `Moon` (218); Wikidata Q918391 | 2026-09-04, read | The registered script code and the authority identifiers |
| fontvs.com — its language-support scripts and `data/languages.msgpack` | 2026-09-05, downloaded and read | That coverage is counted as CLDR `exemplar_chars.all` code points present in the cmap, reproduced in [`../tests/coverage_fontvs.py`](../tests/coverage_fontvs.py) |
| SIL Open Font License 1.1; CC BY 4.0 | 2026-09-04 and 2026-09-06, downloaded | [`../OFL.txt`](../OFL.txt) and [`../documentation-license-CC-BY-4.0.txt`](../documentation-license-CC-BY-4.0.txt) |

## 2b. Modern research on Moon readers

Read in full on 2026-09-06. None of it is redistributed. Each row links to where it was obtained.

| Source | Where | What it established here |
|---|---|---|
| **Cryer, Gunn, Home & Morley Wilkins.** *Identifying Areas of Research into an Alternative Tactile Reading Code*, RNIB Centre for Accessible Information, 2008 | [DOCX](https://www.rnib.org.uk/documents/1938/Identifying_areas_for_research_into_an_alternative_tactile_reading_code.docx), from RNIB's [reading and braille research index](https://www.rnib.org.uk/professionals/research-and-data/reports-and-insight/reading-and-braille-research/) | That Moon is produced at **8 × 8 mm** against braille's 4 × 6 mm ([`font-reference.md`](font-reference.md)); the **eight characters** count (§2); ~400 UK readers, sourced to Bundock's 2002 survey of 100 readers; that dotted and lined Moon show no measured difference; that the Moonwriter required freehand drawing; that "Moon has already been through many changes", which is why this project keeps profiles apart. Its Appendix 1 figure is an unresolved placeholder, not a chart |
| **Cryer, Gunn, Home & Morley Wilkins.** *International Survey of Tactile Reading Codes*, RNIB, 2009 | [DOCX](https://www.rnib.org.uk/documents/1940/International_survey_of_tactile_reading_codes.docx) | That by 2009 **RNIB no longer produced Moon** but held ~1,750 titles with ~240 active borrowers, a quarter of them organisations; that the Queensland Braille Writers Association was producing it on Everest embossers with an "**Enterprise Moon translator**" and Duxbury, for 14 readers; that its library holds both boustrophedon and left-to-right Moon; that New Zealand's collection went to Queensland in 1991; that ClearVision still produced for children |
| **Douglas, McLinden & McCall.** *An investigation into the potential of embossed 'dotted' Moon as a production method for children using Moon as a route to literacy*, VICTAR, University of Birmingham, DfES SEN Small Grants Programme TO45, 2003 | The published URL 404s; read from the [Wayback copy](https://web.archive.org/web/20250915070421/https://www.birmingham.ac.uk/documents/college-social-sciences/education/victar/dotted-moon.pdf) · [research record](https://research.birmingham.ac.uk/en/publications/an-investigation-into-the-potential-of-embossed-dotted-moon-as-a-/) | That dotted Moon is a **five-by-five matrix**, about **point 28** in size; the reading-error taxonomy and the characters teachers doubted; that Enabling Technologies and Index embossers produce **two different standards**; that Duxbury's software "does not make use of a Moon font and translated text is presented as Braille", and could not produce StaffsMaths symbols — which is the gap this project exists in. All of it is in [`font-reference.md`](font-reference.md). The report's two photographs of embossed dotted Moon are absent from the archived file |

## 2c. Historical catalogues and holdings

Read in full on 2026-09-06. All of it is public domain.

| Source | Where | What it established here |
|---|---|---|
| **Rutherfurd, John.** *William Moon, LL.D., F.R.G.S., F.S.A., and His Work for the Blind*, London: Hodder and Stoughton, 1898 | [Internet Archive](https://archive.org/details/williammoonandh00ruthgoog) | Appendix D, the publisher's own list: the **Armenian** Psalms 34 and 86, John chap. 3 and Primer, the **Portuguese** John chap. 3, and Armeno-Turkish and Azerbijan-Turkish titles the 1877 plate does not cover; the **476 languages and dialects** figure, printed in Moon's own list; that the Armenian John 3 was circulating in Anatolia by January 1865 through Dr Riggs in Constantinople; the 8 + 14 + 5 composition claim; and the Brighton committee's argument *against* systems of contractions, which is the context for Grade 2 being a later addition |
| **Fulas, Tatiana de Andrade.** *A produção e a circulação transnacional de livros em relevo para a educação de cegos (séculos XVIII-XIX)*, PhD thesis, PUC-SP, 2021 | [Repository record](https://repositorio.pucsp.br/jspui/handle/handle/24546). The PDF host presents a human-verification wall; the owner supplied the file | An inventory of the Moon Foreign List: **191 titles across 40 languages** (§8a). Its Figures 4.19, 4.21 and 4.22 are the photographs of Moon's own alphabet sheet and of *The Moon System* (1962) that this catalogue now rests on |
| **Perkins Institution and Massachusetts School for the Blind.** *List of Moon Type Books in the Circulating Library*, Boston, 1910 | [Internet Archive](https://archive.org/details/listofmoontypebo00perk) · [HathiTrust](https://catalog.hathitrust.org/Record/102144160) | That the Perkins Moon collection was **English only**, and how bulky Moon is: *Ivanhoe* in 8 volumes, *Kenilworth* in 9, Moon's own *History of England* in 22. No foreign-language Moon and no letterform evidence |
| **Library of Congress, Division for the Blind.** *Books in Moon Placed in the Distributing Libraries, July 1940 – June 1941*, Washington: GPO, 1941 | [Internet Archive](https://archive.org/details/booksinmoonplace1940libr) · [HathiTrust](https://catalog.hathitrust.org/Record/102604622) | The **24 US distributing libraries** that held Moon; that Moon books were produced by both the Moon Society in London and the **Braille Institute of America**; and that *Moon Magazine* was still monthly and reaching US libraries in 1940–41 — a route to the complete May 1927 issue |
| **Pennsylvania Home Teaching Society.** *Catalogue of Books in the "Moon" Type for the Blind*, 1914 and 1924 | [1914](https://archive.org/details/catalogueofbooks00penn_0) · [1924](https://archive.org/details/catalogueofbooks00penn_1) | That American Moon was uncontracted: the society adopted Moon's type "**with its full orthography**, as being the simplest and best suited to the requirements of those who have hardened fingers". A fully spelled level is historical practice, not only a Duxbury code |
| **Wait, William B.** *New Aspects of the Uniform Type Folly*, New York: Bradstreet Press, 1916 | [Internet Archive PDF](https://archive.org/download/newaspectsofunif00wait/newaspectsofunif00wait.pdf) | **Nothing.** "Moon type" appears in the title and nowhere else in the 27 pages. Recorded so the lead is not chased again |
| ***Historio de la Esperanto-movado inter la blinduloj***, 334 pp. | [Bitoteko PDF](https://bitoteko.esperanto.es/xmlui/bitstream/handle/11013/5231/Historio_de_la_Esperanto-movado_inter_la_blinduloj_2p.pdf?isAllowed=y&sequence=1) | **Nothing, and that is the finding.** A complete-text search of the main history of the blind Esperanto movement returns **zero** occurrences of "Moon". Strong negative evidence for issue [#21](https://github.com/martonpaulo/moon-uniform/issues/21); it does not prove no adaptation ever existed |
| Web searches for Esperanto in Moon, in English and Esperanto, 2026-11-29 | General web search: "Moon type" with Esperanto; Esperanto terms for embossed writing with *Ligilo* | **Nothing.** Esperanto appears only in braille: *Esperanta Ligilo*, a braille magazine since 1904. With the *Historio* above, the search for [#21](https://github.com/martonpaulo/moon-uniform/issues/21) is **exhausted** for what can be reached online. The RNIB, British Library and Esperanto Museum (Vienna) holdings were not searched in person; a Moon Esperanto title found there would replace the extension in [`catalogue.md`](catalogue.md) §8c |

## 3. Leads not yet obtained

Recorded so the next attempt starts from a location rather than a memory.

| Document | Status | What it would settle |
|---|---|---|
| RNIB *Moon Transcribers Instruction Manual*, April 1996 | **Full text not obtained.** Public excerpts and an RNIB-assisted implementation derived from it exist in Duxbury's documentation; that is not the same as establishing that no copy is online | The complete Grade 2 exceptions, the capital indicator, numerals and page grids |
| The Armenian Moon books — Psalms 34 and 86, John chap. 3, the Primer, and Armeno-Turkish Matthew | Listed in Rutherfurd 1898 and in Fulas's Foreign List; John 3 dated to 1865 through Dr Riggs; no copy located | A complete Armenian alphabet, instead of the twelve attested letters |
| The Portuguese John 3 listed in the same catalogue | Entry found; the book not located. Not in Cambridge (archive or Bible Society Library), the Wellcome Collection, the British Library or the Biblioteca Nacional de Portugal, searched 2026-12-01; the queries are in [`materials.md`](materials.md#negative-results-worth-keeping) | Real Portuguese conventions for accents and punctuation |
| Cryer, Home and Wilkins, *User requirements for Moon* (2011) | Known from a citation only | What teachers and specialists reported needing |
| *The Moon System*, Regency Press, 1962 — the complete book | Two pages read from photographs in Fulas 2021; the book not located | Whatever else an RNIB manual of that date states about the rules |
| Physical embossing of this font | Not tested | Whether the stroke weights and cell sizes work by touch |

The full queue, with priorities, holders and the searches that failed, is in
[`materials.md`](materials.md).

## 4. Other sources consulted

Read: `code-knacker.de` (a German table), `github.com/letterly/letterly.github.io` (a converter using
the RNIB font, which maps `-ment` wrongly), the Wellcome record for the 1877 edition, the Commons file
pages for the chart images.

Read from photographs: Letterform Archive's *Moon Type* booklet,
[Online Archive record `lfa_uk_0040`](https://oa.letterformarchive.org/item?workID=lfa_uk_0040),
a Moon retelling of Trollope's *The Warden*. The photographs are © Letterform Archive and are not
redistributed. Only this project's transcription is kept: the corrected text in
[`letterform-archive-moon-type.md`](letterform-archive-moon-type.md), and the first reading in
[`research/letterform-archive-moon-type.md`](research/letterform-archive-moon-type.md).

Seen only as search results, and used only where the snippet was enough:

- Britannica, Atlas Obscura, TES Magazine and Second Sense (2018).
- A State Library of New South Wales blog (2026), the University of Illinois RBML and ClearVision.
- The University of Birmingham's Moon Project (1996–1997) and McCall & McLinden (2001).
- The Perkins Archive plate showing that the initials of Lord, God, Jesus and Christ stood for those
  names in one edition.
- `github.com/bloo-berries/Moon-Type-Generator`.
- The German, Spanish, French, Polish, Russian, Ukrainian, Japanese, Korean, Chinese and Basque
  Wikipedias.
- FontSpace and Identifont licence statements, and two USPTO patents citing Moon.

Failed: `scriptsource.org/scr/Moon` (403), LSU Libraries (certificate), `zgmx.org.cn` (connection
refused), the guessed Dutch and Swedish Wikipedia titles (404).

Historical works listed but **still** not read in full:

- Allen, *Finger Reading* (1929).
- The AFB *Manuals for Instruction in Braille and Moon Type* (1958).
- The Moon Society teaching manual (1943).

Rutherfurd (1898), Wait (1916), the Perkins list (1910) and the Pennsylvania catalogues (1914, 1924)
have since been read. What each established is in §2c, and Wait established nothing.

Linked from the History page as a place to see real Moon, not read for the catalogue: the
Letterform Archive's [*Moon Type* by William Moon](https://oa.letterformarchive.org/item?workID=lfa_uk_0040),
a staple-bound booklet of 12 embossed pages on brown paper, 28 × 36 cm, undated, with 15
photographs. Its curator asked for the listing on 2026-12-03. The photographs are © Letterform
Archive and are not redistributed ([#115](https://github.com/martonpaulo/moon-uniform/issues/115)).

### Received material-priority report

The owner supplied `moon-uniform-source-material-priorities.md` on 2026-09-06. It is archived
byte-for-byte as [`research/material-priorities.md`](research/material-priorities.md): 50,182 bytes,
SHA-256 `2e6c7db1b638f855644cb02eb3fe7fa7d8dba90ee3f0e769dd7fa9b34459a9c3`.
Its acquisition priorities, source-availability claims and issue references are received research,
not independently revalidated facts or accepted instructions.

It is the **input** to [`materials.md`](materials.md). That file is the living answer to it and is
where acquisition state is now kept. The archived snapshot is never edited. The supplied
Markdown hard line breaks are preserved with the original content. Referenced third-party source
documents are cited, not copied into the repository.

## 5. What this repository stores

| Kind | Where | Licence |
|---|---|---|
| Fonts and build sources | [`../fonts/`](../fonts/), [`../sources/`](../sources/), [`../tools/`](../tools/), [`../tests/`](../tests/) | SIL OFL 1.1 |
| Documentation and the catalogue | [`.`](.) | CC BY 4.0 |
| Figures | [`figures/`](figures/) | Rendered from this project's own fonts, CC BY 4.0 |
| The received audit's evidence | [`research/`](research/) | Produced for the project owner; see [`research/README.md`](research/README.md) |
| The Jost typeface, the text face of the social card and the home page | [`../design/social-card/fonts/`](../design/social-card/fonts/), served by the site build at `/fonts/jost/` | SIL OFL 1.1, © 2020 The Jost Project Authors; its licence, `Jost-OFL.txt`, is stored and served beside it |
| Two historical photographs | [`../site/static/images/`](../site/static/images/) | **Public Domain Mark**, digitised by the Wellcome Collection — the only third-party images stored here, and the exception the rule below allows |

**The two photographs, in full.** Both come from the Wellcome Collection's digitisation of
[*Light for the Blind*, 1873](https://wellcomecollection.org/works/kvqj6gvn), which the Wellcome
catalogue marks **Public Domain Mark**. They are stored rather than linked for two reasons. A
history page without a face is a worse page, and their licence plainly allows it. That licence is
the test this file has always set, not an exception to it.

| File | What it shows | Source |
|---|---|---|
| `william-moon-1873.jpg` | The frontispiece photograph of William Moon, with his signature | [Wellcome Collection b2487727x](https://wellcomecollection.org/works/kvqj6gvn), image 0006 |
| `light-for-the-blind-1873.jpg` | The title page of *Light for the Blind*, London: Longmans, 1873 | The same volume, image 0009 |

The attribution travels with the picture. `PHOTOS` in
[`../tools/site_assets.py`](../tools/site_assets.py) holds the file, its description and its
attribution together. So a page cannot show one without the others. No Moon **chart** is stored:
those were removed from this repository on purpose, and citing them remains the rule.

Nothing else is stored. Reference material consulted during the work was removed from the working
tree once the catalogue recorded what it established.

> **Before publishing:** files removed from the working tree remain in this repository's Git history.
> A repository that becomes public needs either a history rewrite (`git filter-repo`) or a fresh
> history. Without one, the third-party charts, proposals and the RNIB font are distributed with it.
