# Moon Uniform — Source Acquisition, Review, and Material Priority Report

**Repository:** `martonpaulo/moon-uniform`  
**Research date:** 2026-09-06  
**Purpose:** persistent research handoff and active material-priority tracker  
**Suggested repository path:** `docs/research/material-priorities.md`

---

## 1. Purpose

This document consolidates the current state of external source research for Moon Uniform and is intended to serve two purposes:

1. **Agent handoff:** give a future research agent enough context to review the material already found without repeating the discovery work.
2. **Active material priority list:** maintain a ranked queue of books, manuals, software, archival objects, research reports, catalogues, and other evidence that could materially improve the project.

The central question is not merely whether a source exists. For each source, this report distinguishes:

- whether the complete source has been located;
- whether it is accessible online;
- whether access is free;
- whether Moon Uniform has actually reviewed the complete source;
- whether the source is primary, normative, implementation-derived, scholarly, or merely bibliographic;
- what project questions it can settle;
- which GitHub issues it can affect;
- what the next concrete action should be.

This report should be kept current as sources are acquired, read, rejected, superseded, or exhausted.

---

## 2. Critical conclusion

The single most important missing source remains:

> **Royal National Institute for the Blind (RNIB), _Moon Transcribers Instruction Manual_, April 1996.**

As of 2026-09-06, **no complete publicly accessible copy has been located**.

This statement is deliberately narrower than “the manual is not online.” Parts of the manual's content survive publicly through Duxbury documentation, and Duxbury's English/Moon translation implementation was explicitly derived from the manual with RNIB assistance. However, those materials are **partial witnesses and implementation evidence**, not a substitute for the complete normative document.

Duxbury states that:

- its English/Moon tables are based on the April 1996 manual;
- the manual was written and used by RNIB;
- the Duxbury Moon tables were originally developed in May 1999;
- RNIB and Enabling Technologies assisted that development;
- Grade 1 still contains limited contractions, including `and`;
- Grade ½ fully spells words;
- capital indication is exceptional and refers specifically to manual §3.4.

Official Duxbury references:

- https://www.duxburysystems.org/dbtwebhelp/content/languages/english_moon_tbl.htm
- https://www.duxburysystems.com/documentation/dbtmac12.7/Content/miscellaneous/Moon/Translation_Codes.htm
- https://www.duxburysystems.com/documentation/dbtmac12.3/Content/language_translation_tables/english_moon.htm

Until the complete manual is obtained, Moon Uniform cannot honestly claim that every Grade 2 rule has been checked against the authoritative RNIB source.

---

## 3. Status vocabulary

Use these states consistently.

| State | Meaning |
|---|---|
| `FULL-REVIEWED` | Complete material was obtained and reviewed by Moon Uniform |
| `FULL-UNREVIEWED` | Complete material is accessible, but Moon Uniform has not yet reviewed it in full |
| `PARTIAL` | Only excerpts, photographs, preview pages, derived text, or selected reproductions are available |
| `CATALOGUED` | Existence is bibliographically or archivally confirmed, but the source contents are not available |
| `IMPLEMENTATION` | Software/table/binary behavior derived from a source is available, but is not equivalent to the source itself |
| `MISSING` | The target source is known but a complete usable copy has not been located |
| `EXHAUSTED` | A sufficiently documented search has found no source and the project has chosen to stop searching |
| `NEEDS-RUNTIME` | Software was obtained or statically inspected but the relevant behavior has not been executed cleanly |
| `NEEDS-TACTILE` | The evidence requires a physical device or Moon reader rather than further document research |

### Material priority

These priorities are **material/research priorities**, not GitHub issue priorities.

| Priority | Meaning |
|---|---|
| `M0` | Foundational blocker or uniquely authoritative evidence |
| `M1` | Very high expected information gain; review/acquire next |
| `M2` | Important targeted evidence for a specific issue or subsystem |
| `M3` | Supporting historical/contextual evidence |
| `M4` | Nice-to-have / low expected implementation impact |

---

## 4. Active priority queue

This is the primary table to keep updated.

| Rank | ID | Priority | Material | Current state | Full + free online? | Immediate action | Main project impact |
|---:|---|---|---|---|---|---|---|
| 1 | `MAT-RNIB-1996` | **M0** | RNIB, _Moon Transcribers Instruction Manual_ (Apr 1996) | `MISSING` + partial witnesses | **No complete copy located** | Request from RNIB Heritage / Cecil Rosen Research Library / Archive | Authoritative Grade 2 rules, exceptions, capitals, numerals, page layout |
| 2 | `MAT-RNIB-2008` | **M1** | _Identifying Areas of Research into an Alternative Tactile Reading Code_ | `FULL-UNREVIEWED` | **Yes, official RNIB DOCX** | Download, hash, read completely | Modern target users, tactile-code requirements, research gaps |
| 3 | `MAT-DOTTED-2003` | **M1** | Douglas, McLinden & McCall, _Dotted Moon_ report | `FULL-UNREVIEWED` | **Yes, official University of Birmingham PDF** | Download, hash, read completely | Direct evidence for dotted Moon, tactile use, embossers, Issues [#1](https://github.com/martonpaulo/moon-uniform/issues/1)/#10 |
| 4 | `MAT-RNIB-2009` | **M1** | _International Survey of Tactile Reading Codes_ | `FULL-UNREVIEWED` | **Yes, official RNIB DOCX** | Download, hash, read completely | International tactile-code context and user needs |
| 5 | `MAT-RNIB-2011` | **M1** | Cryer, Home & Wilkins, _User Requirements for Moon_ | `MISSING` | **No original located** | Request original from RNIB | Expert requirements for modern Moon users and teachers |
| 6 | `MAT-DBT-RUNTIME` | **M1** | Duxbury DBT clean English/Moon runtime | `NEEDS-RUNTIME` | Installer/demo free; **clean output not free in demo** | Obtain legitimate clean runtime or vendor-generated test output | Differential oracle for Grade ½/1/2, contractions, capitals, punctuation |
| 7 | `MAT-RUTHERFURD-1898` | **M1** | Rutherfurd, _William Moon and His Work for the Blind_ | `FULL-UNREVIEWED` | **Yes** | Read and mine entire book | Near-contemporary history, publishing, institutions, foreign-language leads |
| 8 | `MAT-FULAS-2021` | **M1** | Fulas PhD thesis on embossed books | `FULL-UNREVIEWED` | **Yes, open access** | Mine full thesis + appendices | Bibliographic map of foreign-language Moon material; Portuguese/Armenian leads |
| 9 | `MAT-PERKINS-1910` | **M1** | _List of Moon Type Books in the Circulating Library_ | `FULL-UNREVIEWED` | **Yes, HathiTrust Full View** | Read all 9 pages and extract titles/holdings | Discovery multiplier for surviving Moon books |
| 10 | `MAT-LOC-MOON-1941` | **M1** | LOC, _Books in Moon Placed in the Distributing Libraries_ | `FULL-UNREVIEWED` | **Yes, HathiTrust Full View** | Extract every title/library/edition | Discovery multiplier for 20th-century Moon holdings |
| 11 | `MAT-MAG-1927` | **M1** | _The Moon Magazine_, vol. 86 no. 5, May 1927 | `PARTIAL` | **No full issue located** | Locate complete fascicle / request scan | Larger historical corpus for contractions, punctuation, layout |
| 12 | `MAT-ARMENIAN-CORPUS` | **M1** | Armenian Moon books: Psalms 34/86, John 3, Primer | `CATALOGUED` | **No page scans located** | Trace copies through RNIB/Perkins/APH/BL/other tactile collections | Could resolve most/all missing Armenian mapping in Issue [#4](https://github.com/martonpaulo/moon-uniform/issues/4) |
| 13 | `MAT-PORTUGUESE-JOHN3` | **M1** | Portuguese _John, chap. 3_ in Moon | `CATALOGUED` | **No page scans located** | Trace surviving copy and obtain readable pages | Historical Portuguese accents, punctuation, possible abbreviations, Issue [#5](https://github.com/martonpaulo/moon-uniform/issues/5) |
| 14 | `MAT-MOONWRITER-1986` | **M2** | Possum Moon-Writer _User's Handbook_ | `CATALOGUED` / `MISSING` | **No handbook scan located** | Request scan from APH using accession 1992.359 | Verify `ss05` letterforms and stroke geometry, Issue [#6](https://github.com/martonpaulo/moon-uniform/issues/6) |
| 15 | `MAT-AFB-1958` | **M2** | AFB, _Manuals for Instruction in Braille and Moon Type_ | `CATALOGUED` | **No pamphlet scan located** | Request 11-page pamphlet from AFB/Migel holdings | Independent 1958 instructional snapshot |
| 16 | `MAT-MOONSOCIETY-1943` | **M2** | Moon Society teaching set / Hilda Bradfield | `PARTIAL` | Museum page/video, not page-complete | Request full page images | Teaching practice, alphabet/numbers/signs, finger-training material |
| 17 | `MAT-ESPERANTO-HISTORY` | **M2** | Blind Esperanto historical corpus | `FULL-UNREVIEWED` / partial subitems | **At least one major PDF is complete/free** | Mine for Moon references and alternative tactile-code evidence | Issue [#21](https://github.com/martonpaulo/moon-uniform/issues/21) historical search |
| 18 | `MAT-WAIT-1916` | **M3** | Wait, _New Aspects of the Uniform Type Folly_ | `FULL-UNREVIEWED` | **Yes, free PDF** | Read for Moon-specific claims and references | Historical context and citation leads |
| 19 | `MAT-NIB-CAT-1915` | **M3** | National Institute for the Blind supplementary catalogue | `CATALOGUED` / search-only | **No: HathiTrust is limited/search-only** | Seek another scan or library reproduction | Book-title and publication discovery |
| 20 | `MAT-PERKINS-VISUAL` | **M2** | Perkins Moon visual/archive holdings | `PARTIAL` | **Yes to online images; reuse restricted** | Systematically inspect all Moon images and finding aids | Primary visual evidence and archival leads |
| 21 | `MAT-LIGHT-1873-1877` | **M3** | William Moon, _Light for the Blind_ | `FULL-REVIEWED` for project needs, but further mining possible | **Yes** | Only re-open for targeted questions | Core historical description and foreign-language catalogue |
| 22 | `MAT-EVERSON-2011` | **M3** | Everson N4128/N4128R | `FULL-REVIEWED` | **Yes** | No acquisition work; use as comparison source | Existing repertoire, proposed encoding, 1877/1927 reproductions |

---

## 5. High-priority material profiles

## 5.1 `MAT-RNIB-1996` — RNIB _Moon Transcribers Instruction Manual_

### Reference

**Royal National Institute for the Blind (RNIB). _Moon Transcribers Instruction Manual_. April 1996.**

No ISBN, complete pagination, catalogue number, or trustworthy public bibliographic record has yet been established. Do not invent these fields.

### Online-access status

**Complete public copy not located as of 2026-09-06.**

Partial public witnesses:

- Duxbury English/Moon Translation Table Details  
  https://www.duxburysystems.org/dbtwebhelp/content/languages/english_moon_tbl.htm
- Duxbury Moon translation codes  
  https://www.duxburysystems.com/documentation/dbtmac12.7/Content/miscellaneous/Moon/Translation_Codes.htm
- Older Duxbury English/Moon documentation  
  https://www.duxburysystems.com/documentation/dbtmac12.3/Content/language_translation_tables/english_moon.htm

### Confirmed provenance

Duxbury says its tables are based on the April 1996 RNIB manual and were developed in May 1999 with guidance and assistance from RNIB and Enabling Technologies.

### Information likely missing from the project

- exact Grade 2 contraction conditions;
- complete exception inventory;
- Grade 1 limited-contraction rules;
- capitalization rules, especially §3.4;
- numeral and punctuation conventions not exposed by simplified charts;
- page/grid/transcription layout guidance;
- possibly cases no OpenType font can safely model.

### Related issues

- **[#3](https://github.com/martonpaulo/moon-uniform/issues/3)** Obtain the RNIB Grade 2 manual and check contraction rules.
- Indirectly affects any future claim of certified or normative transcription.

### Acquisition route

Primary targets:

1. RNIB Heritage Services;
2. Cecil Rosen Research Library;
3. RNIB Archive;
4. Duxbury Systems, asking whether they retain a reference copy;
5. Enabling Technologies archival/support contacts;
6. institutional inter-library or archival-copy requests.

Use the exact identifying phrase:

> `Moon Transcribers Instruction Manual, April 1996`

Also mention **section 3.4** to disambiguate the requested document.

### Acceptance condition

Do not mark as `FULL-REVIEWED` until the entire manual has been obtained and every relevant rule has been checked page-by-page.

---

## 5.2 `MAT-RNIB-2008` — Alternative tactile reading code research

### Reference

**Cryer, Heather; Gunn, David; Home, Sarah; Morley Wilkins, Sarah. _Identifying Areas of Research into an Alternative Tactile Reading Code_. Birmingham: RNIB Centre for Accessible Information, 2008.**

### Free complete access

Official RNIB research page:

https://www.rnib.org.uk/professionals/research-and-data/reports-and-insight/reading-and-braille-research/

Direct official DOCX:

https://www.rnib.org.uk/documents/1938/Identifying_areas_for_research_into_an_alternative_tactile_reading_code.docx

### Current Moon Uniform status

The current `docs/sources.md` does not record a complete review of this report.

### Why this is high priority

This is modern RNIB research directly concerned with demand for tactile codes other than braille. It can help distinguish historical design tradition from actual contemporary user requirements.

The reviewing agent should extract:

- target user groups;
- why braille is unsuitable for some readers;
- desired tactile-code characteristics;
- references to Moon or Moon-like systems;
- teaching constraints;
- production constraints;
- any dimension/spacing/tactility recommendations;
- referenced unpublished RNIB reports.

---

## 5.3 `MAT-DOTTED-2003` — Dotted Moon project

### Reference

**Douglas, Graeme; McLinden, Michael; McCall, Stephen. _An Investigation into the Potential of Embossed 'Dotted' Moon as a Production Method for Children Using Moon as a Route to Literacy_. VICTAR, University of Birmingham, 2003. DfES SEN Small Grants Programme TO45.**

### Free complete access

Official University of Birmingham PDF:

https://www.birmingham.ac.uk/documents/college-social-sciences/education/victar/dotted-moon.pdf

Research record:

https://research.birmingham.ac.uk/en/publications/an-investigation-into-the-potential-of-embossed-dotted-moon-as-a-/

### Why this is unusually important

This source directly involved Moon readers and real embossed dotted Moon.

Its executive summary reports that:

- participants could decode dotted Moon characters;
- participants could perform educational activities with dotted Moon;
- no conclusive evidence showed dotted Moon to be harder or easier than lined Moon;
- professionals expressed concerns about some character quality;
- the technical setup used an Enabling Technologies braille embosser and Duxbury software.

This is directly relevant to:

- **Issue [#1](https://github.com/martonpaulo/moon-uniform/issues/1)** tactile evaluation;
- **Issue [#10](https://github.com/martonpaulo/moon-uniform/issues/10)** dot-matrix/braille-device distinctions;
- design assumptions in `MoonUniformDotty`;
- future embosser testing.

### Agent review questions

1. What exact dot matrix / cell geometry was used?
2. What embossers and settings were used?
3. Which Moon glyphs were problematic?
4. What participant groups and reading levels were involved?
5. Were errors recorded per glyph?
6. What sizes/spacing were used?
7. What recommendations were made about Moon fonts?
8. Can the experiment be reproduced with Moon Uniform?

Do not treat the report as a substitute for testing Moon Uniform itself. It is prior empirical evidence, not validation of this font.

---

## 5.4 `MAT-RNIB-2009` — International tactile reading code survey

### Reference

**Cryer, Heather; Gunn, David; Home, Sarah; Morley Wilkins, Sarah. _International Survey of Tactile Reading Codes_. Birmingham: RNIB Centre for Accessible Information, 2009.**

### Free complete access

Official RNIB page:

https://www.rnib.org.uk/professionals/research-and-data/reports-and-insight/reading-and-braille-research/

Direct official DOCX:

https://www.rnib.org.uk/documents/1940/International_survey_of_tactile_reading_codes.docx

### Review goals

Extract:

- countries and tactile systems surveyed;
- reported use of Moon;
- perceived unmet needs;
- alternative systems and why they succeed/fail;
- implications for internationalization;
- references to regional Moon practice;
- any citations to unpublished RNIB material.

---

## 5.5 `MAT-RNIB-2011` — _User Requirements for Moon_

### Reference

**Cryer, Heather; Home, Sarah; Wilkins, Sarah M. _User Requirements for Moon: An Informal Investigation with Experts_. Birmingham, UK: RNIB Centre for Accessible Information, 2011.**

### Status

**Original full report not located online.**

Its existence and citation are independently preserved in later academic literature, including:

https://pmc.ncbi.nlm.nih.gov/articles/PMC6884670/

That later literature summarizes the report as being based on interviews with teachers and professionals working with Moon and says the report described advantages including tactile identifiability, similarity to print, ease of learning by sighted peers/parents/teachers, variable sizing, and embosser production.

Those summaries are **secondary evidence**. They must not be quoted as though they were direct access to the 2011 report.

### Next action

Request the original from RNIB together with the 1996 transcriber manual.

---

## 5.6 `MAT-DBT-RUNTIME` — Duxbury English/Moon runtime

### Reference

**Duxbury Systems, Inc. Duxbury Braille Translator (DBT), English/Moon translation system.**

Moon Uniform has already statically inspected DBT 15.1 SR1 installer material and archived the analysis in `docs/duxbury-inspection.md`.

### Important distinction

The installer and compiled tables are available, but Moon Uniform has **not captured clean controlled runtime translation results**.

### Demo limitation

Duxbury officially documents that unlicensed demo mode deliberately contaminates translation output by randomly inserting the characters `d`, `e`, `m`, and `o`, does not allow normal saving, and limits embossed/printed output.

Official reference:

https://www.duxburysystems.com/documentation/dbt14.1/Content/Registration_and_Activation/activation_45-days.htm

Therefore, a large differential corpus generated from demo-mode output must **not** be treated as a clean oracle.

### Best evidence routes

1. legitimate licensed execution;
2. a valid trial supplied under Duxbury's licensing rules;
3. vendor-assisted output for a fixed corpus;
4. an institutional user willing to run a fixed corpus;
5. static analysis retained only as implementation evidence.

### Desired differential corpus

Test:

- every one-letter word sign;
- every known abbreviation;
- every suffix;
- suffixes in final/non-final contexts;
- compounds;
- punctuation boundaries;
- apostrophes;
- hyphens;
- capitals;
- Grade ½;
- Grade 1;
- Grade 2;
- explicit contraction suppression;
- candidate words found in the compiled table.

Any discrepancy should first be recorded as **Duxbury behavior**, not promoted directly to an RNIB historical rule.

---

## 5.7 `MAT-RUTHERFURD-1898`

### Reference

**Rutherfurd, John M.A. _William Moon, LL.D., F.R.G.S., F.S.A., and His Work for the Blind_. London: Hodder and Stoughton, 1898. 280 pp.**

### Free complete access

Internet Archive:

https://archive.org/details/williammoonandh00ruthgoog

Open Library metadata:

https://openlibrary.org/books/OL19544697M/William_Moon_LL.D._F.R.G.S._F.S.A._and_his_work_for_the_blind

### Current repository state

`docs/sources.md` currently lists this among historical works **not read in full**.

### Review goals

Mine the complete text for:

- named Moon publications;
- foreign-language editions;
- institutional partners;
- printers;
- teachers and correspondents;
- descriptions of contractions;
- descriptions of production;
- dates and locations of Moon type use;
- holdings that may still survive;
- any references to instructional manuals or catalogues.

This is a high-value historical discovery source even if it adds no new glyph directly.

---

## 5.8 `MAT-FULAS-2021`

### Reference

**Fulas, Tatiana de Andrade. _A produção e a circulação transnacional de livros em relevo para a educação de cegos (séculos XVIII-XIX)_. 2021. PhD thesis, Programa de Estudos Pós-Graduados em Educação: História, Política, Sociedade, Pontifícia Universidade Católica de São Paulo, São Paulo. Advisor: Kazumi Munakata.**

### Free complete access

Repository record:

https://repositorio.pucsp.br/jspui/handle/handle/24546

Direct PDF:

https://tede.pucsp.br/bitstream/handle/24546/1/Tatiana%20de%20Andrade%20Fulas.pdf

The PUC-SP record identifies the item as **open access**.

### Confirmed important entries

The thesis's historical foreign-list data includes at least:

- Armenian — _Psalms, 34 and 86_ — 1 volume — Moon — c. 1850–1873;
- Armenian — _John, chap. 3_ — 1 volume — Moon — c. 1850–1873;
- Armenian — _Primer_ — 1 volume — Moon — c. 1850–1873;
- Portuguese — _John, chap. 3_ — Moon — historical foreign-list item.

### Review goals

Do not only keyword-search “Moon.” Review:

- appendices and tables;
- source bibliography;
- archive names;
- collection identifiers;
- provenance chains;
- references to catalogues;
- references to physical holdings;
- all language lists.

For every relevant Moon item, create a structured lead:

`language | title | date | volume count | source list | archive/custodian | digital status | project issue`

---

## 5.9 `MAT-PERKINS-1910`

### Reference

**Perkins Institution and Massachusetts School for the Blind. Library. _List of Moon Type Books in the Circulating Library_. Boston, 1910. 9 pp.**

### Free complete access

HathiTrust catalogue:

https://catalog.hathitrust.org/Record/102144160

HathiTrust marks the University of Illinois copy as **Full View**.

### Why this matters

This is not merely historical context. It is a discovery index for concrete Moon books.

The reviewing agent should extract **every title**, not just interesting examples.

Then cross-reference each title against:

- Internet Archive;
- HathiTrust;
- Google Books;
- WorldCat;
- Perkins;
- RNIB;
- APH;
- Library of Congress;
- British Library;
- Wellcome;
- university special collections.

### Related Perkins catalogues worth mining

HathiTrust also exposes related full-view embossed-book catalogues from 1908, 1909, 1910, and 1916. These may contain Moon entries not obvious from the Moon-only list.

---

## 5.10 `MAT-LOC-MOON-1941`

### Reference

**Library of Congress. Division for the Blind. _Books in Moon Placed in the Distributing Libraries_. Washington: Government Printing Office, 1941–.**

### Free complete access

HathiTrust:

https://catalog.hathitrust.org/Record/102604622

The 1940–1941 item is marked **Full View**, sourced from the University of Illinois.

### Review goals

Extract:

- every Moon title;
- distributing library;
- edition/date information;
- publisher;
- volume count;
- possible continuation issues/years.

This source can reveal where Moon material survived in the mid-20th century and may identify institutions worth contacting today.

---

## 5.11 `MAT-MAG-1927` — _The Moon Magazine_, May 1927

### Reference

**_The Moon Magazine_. Vol. 86, no. 5. Moon Society / National Institute for the Blind. May 1927.**

### Current access

Only selected historical material has been confirmed in public access through Michael Everson's N4128/N4128R reproductions, including the key and page 42 used by Moon Uniform's historical regression test.

Everson proposal:

https://unicode.org/wg2/docs/n4128.pdf

### Status

`PARTIAL`, not complete.

Do not say Moon Uniform has the May 1927 issue merely because it has the reproduced page.

### Why the complete issue matters

A full fascicle could increase the historical running-text corpus from one tested page to many pages, potentially exposing:

- contextual contraction restrictions;
- punctuation patterns;
- repeated exceptions;
- capitalization practice;
- headings;
- numerals;
- page/line conventions;
- editorial variation.

### Next acquisition targets

- RNIB Archive;
- British Library;
- Perkins;
- APH;
- Moon Society / National Institute for the Blind successor collections;
- serials catalogues.

---

## 5.12 `MAT-ARMENIAN-CORPUS`

### Confirmed historical titles

The strongest current bibliographic evidence shows at least:

1. **_Psalms 34 and 86_** — Armenian — Moon;
2. **_John, chap. 3_** — Armenian — Moon;
3. **_Primer_** — Armenian — Moon.

Fulas dates these entries broadly to c. 1850–1873 in the historical foreign list.

A later bibliographic record also identifies:

**William Moon. _Psalms 34 and 86 (in Armenian), in Dr. Moon's Type for the Blind_. 1875. 12 pp.**

### Current state

Existence is confirmed. **Readable page scans have not been located.**

### Issue impact

Directly relevant to **Issue [#4](https://github.com/martonpaulo/moon-uniform/issues/4)**, which currently has only a small set of Armenian letters attested.

A sufficiently complete Armenian Psalm text could exercise many more Armenian characters than the small known specimen.

### Research protocol when scans are found

1. identify exact Armenian orthography/edition;
2. obtain a corresponding print text;
3. align repeated words;
4. map each Armenian character to Moon shape;
5. record page/line evidence;
6. distinguish attested mappings from conjectured ones;
7. never infer a mapping from phonetics alone.

---

## 5.13 `MAT-PORTUGUESE-JOHN3`

### Best current reference

**_[John, chapter 3]_. Portuguese. Moon type. One historical volume/item, c. 1850–1873.**

The evidence currently supports the existence of the object, not a modern standardized bibliographic title page.

### Current state

`CATALOGUED`.

No verified scan of the Portuguese Moon pages has been located.

### What it could establish

- treatment of `á`, `à`, `â`, `ã`, `ç`, `é`, `ê`, `í`, `ó`, `ô`, `õ`, `ú`;
- whether diacritics were omitted or represented;
- punctuation practice;
- historical spelling;
- whether any Portuguese contractions/abbreviations were actually used.

### Important non-inference rule

Do **not** invent Portuguese contractions such as `-ção` or `-mente` by analogy with English `-tion` or `-ment`.

If historical Portuguese contractions are eventually found, their provenance and language scope must remain explicit.

---

## 5.14 `MAT-MOONWRITER-1986`

### Reference / archival identity

**Possum Moon-Writer. Possum Controls Ltd. and Royal National Institute for the Blind. England, ca. 1986. APH Museum accession 1992.359.**

APH record:

https://aphmuseum.org/record/possum-moon-writer/

The record explicitly says the object **includes a draft copy of the User's Handbook with tactile graphics**.

### Current state

The physical handbook is confirmed. No complete scan has been located.

### Issue impact

Directly relevant to **Issue [#6](https://github.com/martonpaulo/moon-uniform/issues/6)**.

### Request wording

Ask APH for:

> Possum Moon-Writer / Moon Writer, accession 1992.359, ca. 1986, specifically the draft User's Handbook with tactile graphics.

Request:

- page images;
- title/copyright page;
- writing-square diagram;
- every glyph/tracing diagram;
- stroke-order instructions;
- any manufacturer notes.

Until obtained, current `ss05` exact forms remain reconstructions based on secondary descriptions.

---

## 5.15 `MAT-AFB-1958`

### Reference

**American Foundation for the Blind. _Manuals for Instruction in Braille and Moon Type_. New York: American Foundation for the Blind, April 1958. 11 pp. Pamphlet.**

### Evidence

The item is explicitly catalogued in the digitized **Dictionary Catalog of the M. C. Migel Memorial Library**.

Catalogue text:

https://archive.org/stream/dictionarycatalo01mary/dictionarycatalo01mary_djvu.txt

### Current state

The catalogue is online. The 11-page pamphlet itself has not been located online.

### Next action

Request the pamphlet from AFB / Migel-related holdings or a library with the catalogue item.

---

## 5.16 `MAT-MOONSOCIETY-1943`

### Archival object

A 1943 English Moon teaching set is documented by the Museum of Social Technologies / inclusion-history collection.

Record:

https://museum.social-tech.ru/eksponat/423743/

Unique identifier: **423743**.

The museum describes the set as containing:

- Hilda Bradfield's _The Life of Dr Moon_;
- a memo/instructions for teachers;
- alphabet decoding with digits and signs;
- a finger-training table;
- teaching material.

The record includes images/video, but this does not establish that every page is available.

### Related visual evidence

Perkins Moon archive album:

https://www.flickr.com/photos/perkinsarchive/albums/72157639802928293/

The album includes Moon alphabet cards, Grade 1 Moon, finger exercises, Hilda Bradfield material, graduate exercises, historical embossed pages, and other Moon objects.

### Rights caution

Perkins states that its images are its property and reuse requires permission. Use them for research according to the institution's terms; do not copy them into the repository merely because they are publicly viewable.

---

## 5.17 `MAT-ESPERANTO-HISTORY`

### Main complete source

**_Historio de la Esperanto-movado inter la blinduloj_**, associated with LIBE and the historical blind Esperanto movement.

Complete PDF currently accessible through Bitoteko:

https://bitoteko.esperanto.es/xmlui/bitstream/handle/11013/5231/Historio_de_la_Esperanto-movado_inter_la_blinduloj_2p.pdf?isAllowed=y&sequence=1

The work documents the Esperanto movement among blind people, including early publication and braille activity.

### Additional historical source

**Adams, Alfred John. _Esperanto inter la blindularo_. Hastings: Alfred Jno. Adams, 1913. 16 pp.**

Catalogue evidence:

https://ccpbe.cultura.gob.es/CCPBOPAC/

Austrian National Library planned-languages digital collection lists the title:

https://www.onb.ac.at/eo/sammlungen/kolekto-por-planlingvoj/digitaj-dokumentoj/libroj

### Why this matters for Issue [#21](https://github.com/martonpaulo/moon-uniform/issues/21)

No historical Moon adaptation for Esperanto has yet been located.

The blind Esperanto historical record appears to contain strong evidence of **braille Esperanto activity**, which is important negative/contextual evidence. However, absence from these works alone does not prove that no Moon adaptation ever existed.

### Agent task

Search the complete blind-Esperanto history for:

- `Moon`;
- `Muna`, `Moon-tip`, transliterations/variants;
- tactile alphabets;
- raised type;
- UK/RNIB/NIB contacts;
- early blind Esperantists;
- printing institutions;
- `Esperanta Ligilo`;
- descriptions of non-braille systems.

Record negative evidence carefully:

> “No Moon adaptation was mentioned in source X after full-text review.”

Do not turn that into:

> “No Moon Esperanto adaptation ever existed.”

---

## 5.18 `MAT-WAIT-1916`

### Reference

**Wait, William B. _New Aspects of the Uniform Type Folly: An Analysis of the Scheme to Destroy New York Point, American Braille, Roman Line and Moon Type..._. New York: Bradstreet Press, 1916. 27 pp.**

### Free complete access

Wikimedia Commons scan:

https://commons.wikimedia.org/wiki/File:Books_from_the_Library_of_Congress_(IA_newaspectsofunif00wait).pdf

Direct Internet Archive PDF:

https://archive.org/download/newaspectsofunif00wait/newaspectsofunif00wait.pdf

Duxbury mirror:

https://www.duxburysystems.org/downloads/library/history/newaspectsofunif00will.pdf

Google Play also exposes it as a free ebook.

### Current repository state

Listed in `docs/sources.md` as a historical work not read in full.

### Review priority

Lower than RNIB/Dotted Moon/foreign-language primary material, but cheap to review because the entire pamphlet is only 27 pages.

Extract only Moon-relevant claims, references, institutional names, and bibliographic leads.

---

## 5.19 `MAT-NIB-CAT-1915`

### Reference

**The National Institute for the Blind. _The National Institute for the Blind: November, 1915: Supplementary Catalogue_. London, 1915? 4 pp.**

HathiTrust:

https://catalog.hathitrust.org/Record/102822946

### Important correction

HathiTrust currently marks the item as:

> **Limited (search only)**

not Full View.

Therefore it should **not** be recorded as a freely readable full online source.

### Next action

Search for:

- another digitization;
- Internet Archive;
- Google Books;
- British Library;
- RNIB archive;
- University of Illinois reproduction request.

---

## 5.20 `MAT-PERKINS-VISUAL`

### Main archive references

Perkins Moon Flickr album:

https://www.flickr.com/photos/perkinsarchive/albums/72157639802928293/

Perkins embossed writing systems finding aid:

https://www.perkins.org/finding-aid/embossed-writing-systems-and-printing-samples-collection/

The finding aid explicitly includes:

- Moon Type materials;
- embossed Moon pages;
- international materials in various languages;
- instructional guides;
- research material.

A particularly useful digitized object is:

**William Moon, _Embossed Specimens_, London, 1888**

https://www.flickr.com/photos/perkinsarchive/11874414645

Digital identifier: `SE-01-0032`.

### High-value follow-up lead

The Perkins finding aids also identify Moon-specific archival research items that are not necessarily digitized, including a **Lecture – Moon Type, 1949–1954** in the Nelson Coon papers.

These holdings may justify a targeted archives request.

---

## 6. Sources already substantially available to Moon Uniform

These should not dominate acquisition work unless a specific unresolved question requires reinspection.

| Source | Current status | Notes |
|---|---|---|
| Michael Everson, N4128/N4128R (2011) | `FULL-REVIEWED` | Repertoire, proposed codepoints, historical reproductions |
| William Moon, _Light for the Blind_ (1873/1877) | `FULL-REVIEWED` for major current use | Public-domain scans/OCR available; can still be mined more deeply |
| RNIB Moon alphabet sheet | `FULL-REVIEWED` for chart evidence | Important but not the complete Grade 2 manual |
| RNIB MOON font (1998) | `FULL-REVIEWED` as implementation/keyboard evidence | Not a source of outlines |
| Dotty-Moon / Moon 9 fonts | `FULL-REVIEWED` as comparative implementation evidence | Do not copy outlines |
| Newcastle Vision Support Moon PDF | reviewed | Production/history notes |
| fakoo.de Moon material | reviewed | Secondary shape descriptions and Moonwriter guide |
| Duxbury installer/help static contents | reviewed statically | Runtime behavior remains separate |

---

## 7. New discovery multipliers

The following are especially valuable because they can reveal **additional primary material**, even if they do not directly define glyphs.

### 7.1 Perkins catalogues

In addition to the 9-page Moon-only list, HathiTrust exposes multiple Perkins embossed-book catalogues from 1908, 1909, 1910, and 1916.

Search each for:

- `Moon`;
- foreign languages;
- exact titles that match William Moon's foreign list;
- call numbers or holdings identifiers.

### 7.2 Library of Congress Moon distribution lists

The 1941 series can reveal which libraries actually held Moon books in the mid-20th century.

Follow every named institution forward to:

- current archive successor;
- special collections;
- digitization projects;
- WorldCat holdings.

### 7.3 Perkins archival collection

Perkins' AG100 finding aid includes Moon materials and international embossed material that may never have been indexed by title online.

### 7.4 Fulas bibliography and archival references

Treat the thesis bibliography as a graph of archives and catalogues, not just a scholarly secondary source.

---

## 8. Issue-to-material map

| GitHub issue | Materials most likely to advance it |
|---|---|
| **[#1](https://github.com/martonpaulo/moon-uniform/issues/1) — tactile evaluation** | Dotted Moon 2003; RNIB 2008; RNIB 2009; RNIB 2011; actual Moon readers; physical embossing |
| **[#2](https://github.com/martonpaulo/moon-uniform/issues/2) — Windows/DirectWrite** | No major external historical source required; runtime/device testing |
| **[#3](https://github.com/martonpaulo/moon-uniform/issues/3) — RNIB Grade 2 manual** | RNIB 1996 manual; Duxbury clean runtime; Duxbury documentation |
| **[#4](https://github.com/martonpaulo/moon-uniform/issues/4) — Armenian mapping** | Armenian Psalms 34/86; Armenian John 3; Armenian Primer; Fulas; historical catalogues |
| **[#5](https://github.com/martonpaulo/moon-uniform/issues/5) — Portuguese Moon material** | Portuguese John 3; Fulas; foreign-language catalogues |
| **[#6](https://github.com/martonpaulo/moon-uniform/issues/6) — Possum Moonwriter** | APH accession 1992.359 handbook; Moonwriter archival literature |
| **[#7](https://github.com/martonpaulo/moon-uniform/issues/7) — Google Fonts** | Not primarily source-blocked |
| **[#8](https://github.com/martonpaulo/moon-uniform/issues/8) — repository public/private** | Not source-blocked |
| **[#9](https://github.com/martonpaulo/moon-uniform/issues/9) — 1.0 release** | Blocked mainly by Issue [#1](https://github.com/martonpaulo/moon-uniform/issues/1) |
| **[#10](https://github.com/martonpaulo/moon-uniform/issues/10) — dot-matrix/braille output** | Dotted Moon 2003; real embosser/refreshable device testing |
| **[#21](https://github.com/martonpaulo/moon-uniform/issues/21) — Esperanto** | Blind Esperanto history; Adams 1913; planned-language archives; RNIB/Perkins/APH catalogues |

---

## 9. Recommended work order for the reviewing agent

### Phase A — harvest the complete free sources first

These have the best cost/information ratio because the entire source is already accessible.

1. RNIB 2008.
2. Douglas/McLinden/McCall 2003 Dotted Moon report.
3. RNIB 2009.
4. Fulas 2021 thesis.
5. Rutherfurd 1898.
6. Perkins Moon book list 1910.
7. Library of Congress Moon distribution list 1940–1941.
8. Wait 1916.
9. Blind Esperanto historical PDF.
10. Perkins online Moon image set.

### Phase B — turn catalogues into acquisition leads

Build a deduplicated source inventory from:

- Fulas;
- Perkins 1910;
- Perkins related catalogues;
- LOC 1941;
- William Moon's 1877 foreign list;
- Rutherfurd;
- existing `docs/catalogue.md`.

For every historical Moon book, record:

```text
language
title
approximate date
publisher/printer
volume count
source catalogue
known historical holding
current institution
digital copy URL
access state
rights
project question
```

### Phase C — institutional requests

Send specific requests for:

1. RNIB 1996 transcriber manual;
2. RNIB 2011 User Requirements report;
3. complete May 1927 Moon Magazine issue;
4. Armenian Psalms / John 3 / Primer;
5. Portuguese John 3;
6. APH Possum Moon-Writer handbook;
7. AFB 1958 11-page pamphlet;
8. Moon Society 1943 teaching-set page images;
9. Perkins non-digitized Moon folders / Nelson Coon Moon lecture.

### Phase D — experiments

Once documentary review is complete:

- clean DBT differential corpus;
- tactile output with Moon readers;
- embosser/refreshable-display tests;
- Windows/DirectWrite tests.

---

## 10. Review protocol for every complete source

A future agent should not merely summarize a document. For every source, perform the following.

### Step 1 — establish identity

Record:

- exact title;
- author/corporate author;
- edition;
- publication place;
- publisher;
- date;
- pagination;
- archive/catalogue ID;
- stable URL;
- access date;
- rights/license;
- whether the file is complete.

### Step 2 — preserve reproducibility

For downloaded files:

- record filename;
- record byte size;
- compute SHA-256;
- record retrieval URL;
- record retrieval date.

Do **not** commit copyrighted source files unless redistribution rights clearly allow it.

### Step 3 — review complete source

Search and inspect at minimum:

- `Moon`;
- `Moon type`;
- `Moon system`;
- `Moonwriter`;
- `grade`;
- `contraction`;
- `abbreviation`;
- `suffix`;
- `capital`;
- `number`;
- `punctuation`;
- `emboss`;
- `dot`;
- `reader`;
- `tactile`;
- relevant language names.

Keyword search is only an index. Read surrounding sections and visually inspect tables/figures.

### Step 4 — classify evidence

Every extracted fact must be classified as one of:

- **primary historical attestation**;
- **normative rule**;
- **implementation behavior**;
- **modern empirical user evidence**;
- **scholarly secondary synthesis**;
- **bibliographic existence evidence**;
- **conjecture**;
- **Moon Uniform extension**.

Never collapse those categories.

### Step 5 — compare against repository

Compare findings against:

- `docs/sources.md`;
- `docs/catalogue.md`;
- `docs/font-reference.md`;
- `docs/product.md`;
- `docs/duxbury-inspection.md`;
- `sources/tables.py`;
- `sources/build_moon.py`;
- `sources/gen_fea.py`;
- regression tests;
- open research issues.

### Step 6 — report deltas, not generic summaries

For each source, produce:

```text
NEW FACTS
CONFIRMATIONS
CONTRADICTIONS
AMBIGUITIES
NEW SOURCE LEADS
POTENTIAL IMPLEMENTATION IMPACT
ISSUES AFFECTED
NO-CHANGE FINDINGS
RIGHTS / REDISTRIBUTION NOTES
```

### Step 7 — evidence before implementation

Do not change glyphs or contraction rules merely because a source suggests a possibility.

Implementation requires:

- exact provenance;
- owner decision where policy requires it;
- regression tests;
- preservation of attested/conjectured/extension distinctions.

---

## 11. Definition of “we have the full source”

A source must **not** be marked complete merely because:

- a catalogue entry exists;
- Google Books has a metadata page;
- a search-engine snippet quotes it;
- another author cites it;
- an excerpt is reproduced elsewhere;
- a museum photograph shows one page;
- software claims to be based on it;
- OCR from another book lists it.

Mark a source as `FULL-*` only when the complete intended object is accessible enough to inspect from beginning to end.

For serial material, one page from an issue is not the issue.

For a manual, software derived from the manual is not the manual.

For an embossed book, a catalogue title is not evidence of the embossed glyph mappings.

---

## 12. Rights and repository-storage policy

Moon Uniform's existing policy is correct: **cite third-party sources rather than automatically storing them**.

Recommended handling:

| Material type | Default treatment |
|---|---|
| Public-domain scan | May be legally reusable depending on repository policy, but prefer citation unless a project need exists |
| Official modern RNIB report | Download for analysis; do not redistribute unless license permits |
| Duxbury binaries/help | Analyze; do not commit proprietary software |
| Museum/archive images | Link/cite; obey institution reuse conditions |
| Academic open-access thesis | Link/cite; check repository license before redistribution |
| Historical catalogue metadata | Record bibliographic data and stable URL |
| Project-generated analysis | Commit under project documentation license |

For each newly reviewed source, add a rights note to `docs/sources.md`.

---

## 13. Known corrections to prior assumptions

The following points should be preserved because they prevent research regressions.

### 13.1 RNIB 2008 and 2009 are not “unobtainable”

Both are currently exposed by RNIB as complete DOCX downloads.

### 13.2 RNIB 2011 is different

The 2011 _User Requirements for Moon_ report is cited by later literature, but the original full report was not located during this search.

### 13.3 The 1915 NIB supplementary catalogue is not currently Full View on HathiTrust

Its HathiTrust record is **Limited (search only)**:

https://catalog.hathitrust.org/Record/102822946

### 13.4 Duxbury demo output is deliberately corrupted

Demo-mode translations contain randomly inserted `d`, `e`, `m`, `o` characters. Demo output cannot be treated as a clean differential oracle.

### 13.5 Armenian evidence is broader than one “primer”

At least three dedicated Armenian Moon titles are now bibliographically identified:

- Psalms 34 and 86;
- John chapter 3;
- Primer.

### 13.6 Portuguese evidence proves existence, not conventions

The Portuguese John 3 catalogue entry does not reveal accent mappings, punctuation, or contractions.

### 13.7 The Possum handbook physically exists

APH accession 1992.359 explicitly includes a draft User's Handbook with tactile graphics. The blocker is access to the pages, not uncertainty that the handbook existed.

---

## 14. Suggested repository maintenance model

Keep this document as the high-level queue and keep `docs/sources.md` as the canonical record of sources actually consulted.

Recommended lifecycle:

```text
DISCOVERED
  ↓
CATALOGUED
  ↓
ACQUIRED
  ↓
REVIEWED
  ↓
FINDINGS INTEGRATED
  ↓
CLOSED / PERIODIC RECHECK
```

A source row should never move to `REVIEWED` solely because an agent read search snippets.

### Suggested minimal material record

```yaml
id: MAT-RNIB-1996
priority: M0
title: Moon Transcribers Instruction Manual
author_or_body: RNIB
year: 1996
access_state: MISSING
complete: false
free_online: false
reviewed_in_full: false
related_issues: [3]
last_checked: 2026-09-06
next_action: Request scan/reference copy from RNIB Heritage and Archive
```

---

## 15. Agent acceptance checklist

A research pass over the currently available material is complete only when:

- [ ] RNIB 2008 has been downloaded and read in full.
- [ ] Dotted Moon 2003 has been downloaded and read in full.
- [ ] RNIB 2009 has been downloaded and read in full.
- [ ] Fulas 2021 has been mined beyond the already-known Portuguese/Armenian rows.
- [ ] Rutherfurd 1898 has been searched and read for Moon publication/source leads.
- [ ] Perkins 1910 Moon list has been fully transcribed into a research inventory.
- [ ] LOC 1940–1941 Moon list has been fully transcribed into a research inventory.
- [ ] Wait 1916 has been checked for Moon-specific factual claims and citations.
- [ ] Blind Esperanto history has been checked in full for Moon or non-braille tactile systems.
- [ ] Perkins online Moon holdings have been systematically reviewed.
- [ ] Every new claim is classified by evidence type.
- [ ] Every new historical source lead has a stable identifier and acquisition state.
- [ ] `docs/sources.md` is updated with sources actually reviewed.
- [ ] `docs/catalogue.md` is changed only where evidence establishes a catalogue fact.
- [ ] Relevant GitHub issues receive research findings or are updated.
- [ ] No copyrighted third-party source is committed without a clear redistribution right.
- [ ] No conjecture is silently converted into historical attestation.
- [ ] No implementation change is made without tests and provenance.

---

## 16. Primary URLs index

### RNIB

- Reading and braille research index  
  https://www.rnib.org.uk/professionals/research-and-data/reports-and-insight/reading-and-braille-research/
- RNIB 2008 DOCX  
  https://www.rnib.org.uk/documents/1938/Identifying_areas_for_research_into_an_alternative_tactile_reading_code.docx
- RNIB 2009 DOCX  
  https://www.rnib.org.uk/documents/1940/International_survey_of_tactile_reading_codes.docx

### Duxbury

- English/Moon table details  
  https://www.duxburysystems.org/dbtwebhelp/content/languages/english_moon_tbl.htm
- Moon translation codes  
  https://www.duxburysystems.com/documentation/dbtmac12.7/Content/miscellaneous/Moon/Translation_Codes.htm
- Demo-mode limitations  
  https://www.duxburysystems.com/documentation/dbt14.1/Content/Registration_and_Activation/activation_45-days.htm

### University of Birmingham

- Dotted Moon PDF  
  https://www.birmingham.ac.uk/documents/college-social-sciences/education/victar/dotted-moon.pdf
- Dotted Moon research record  
  https://research.birmingham.ac.uk/en/publications/an-investigation-into-the-potential-of-embossed-dotted-moon-as-a-/

### PUC-SP

- Fulas repository page  
  https://repositorio.pucsp.br/jspui/handle/handle/24546
- Fulas PDF  
  https://tede.pucsp.br/bitstream/handle/24546/1/Tatiana%20de%20Andrade%20Fulas.pdf

### Internet Archive / public-domain material

- Rutherfurd 1898  
  https://archive.org/details/williammoonandh00ruthgoog
- Wait 1916 direct PDF  
  https://archive.org/download/newaspectsofunif00wait/newaspectsofunif00wait.pdf
- AFB/Migel dictionary catalogue text  
  https://archive.org/stream/dictionarycatalo01mary/dictionarycatalo01mary_djvu.txt

### HathiTrust

- Perkins 1910 Moon-only list  
  https://catalog.hathitrust.org/Record/102144160
- Library of Congress _Books in Moon_  
  https://catalog.hathitrust.org/Record/102604622
- NIB November 1915 supplementary catalogue — limited/search-only  
  https://catalog.hathitrust.org/Record/102822946

### APH

- Possum Moon-Writer accession 1992.359  
  https://aphmuseum.org/record/possum-moon-writer/

### Perkins

- Moon Flickr album  
  https://www.flickr.com/photos/perkinsarchive/albums/72157639802928293/
- Embossed writing systems finding aid  
  https://www.perkins.org/finding-aid/embossed-writing-systems-and-printing-samples-collection/
- William Moon, _Embossed Specimens_, 1888  
  https://www.flickr.com/photos/perkinsarchive/11874414645

### Moon Society teaching material

- 1943 teaching-set museum record, ID 423743  
  https://museum.social-tech.ru/eksponat/423743/

### Esperanto

- _Historio de la Esperanto-movado inter la blinduloj_ PDF  
  https://bitoteko.esperanto.es/xmlui/bitstream/handle/11013/5231/Historio_de_la_Esperanto-movado_inter_la_blinduloj_2p.pdf?isAllowed=y&sequence=1
- Austrian National Library planned-language digital books  
  https://www.onb.ac.at/eo/sammlungen/kolekto-por-planlingvoj/digitaj-dokumentoj/libroj

### Unicode / historical reproduction

- Michael Everson N4128  
  https://unicode.org/wg2/docs/n4128.pdf

---

## 17. Final priority recommendation

If only one difficult acquisition effort can be pursued, pursue the **RNIB 1996 _Moon Transcribers Instruction Manual_**.

If the goal is maximum information gain **today without paying**, review the already available complete sources in this order:

1. **RNIB 2008**
2. **Dotted Moon 2003**
3. **RNIB 2009**
4. **Fulas 2021**
5. **Rutherfurd 1898**
6. **Perkins Moon list 1910**
7. **Library of Congress Books in Moon 1940–1941**
8. **blind Esperanto historical corpus**
9. **Wait 1916**
10. **Perkins Moon visual/archive materials**

In parallel, submit targeted acquisition requests for:

1. RNIB 1996 manual;
2. RNIB 2011 _User Requirements for Moon_;
3. complete May 1927 _Moon Magazine_;
4. Armenian Moon books;
5. Portuguese _John, chap. 3_;
6. Possum Moon-Writer handbook;
7. AFB 1958 pamphlet;
8. complete 1943 Moon Society teaching material.

The key research discipline is:

> **A catalogue proves existence. An excerpt proves only the excerpt. An implementation proves behavior. Only the complete source proves what the complete source actually says.**
