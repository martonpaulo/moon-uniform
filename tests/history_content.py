#!/usr/bin/env python3
"""The History page shows Moon's numeral systems, its languages and the dotted Moon evidence, as
docs/catalogue.md and docs/font-reference.md record them (#96).

- NUMERAL_SYSTEMS gives each dated system the year the catalogue's section 3 table gives it;
- BOOK_LANGUAGES gives each language the count of titles the catalogue's section 8a gives it;
- the built History page sets the ten digits in every numeral system, with its set, lists every
  language, and has the Taiwanese adaptation of 1888 and the dotted Moon section;
- the home page no longer says that eight letters are Roman letters.

Run it after `make site`; `make validate` does.

Usage: history_content.py   -> exit 1 listing every problem
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BUILD = os.path.join(ROOT, 'build', 'site')
sys.path.insert(0, os.path.join(ROOT, 'tools'))

import site_assets as sa  # noqa: E402


def read(*parts):
    with open(os.path.join(*parts), encoding='utf-8') as f:
        return f.read()


def main():
    catalogue = read(ROOT, 'docs', 'catalogue.md')
    problems = []
    digits = catalogue[catalogue.index('## 3. Digits'):catalogue.index('### 3a.')]
    for name, adopted, _features, _what in sa.NUMERAL_SYSTEMS:
        if adopted.isdigit() and not re.search(rf'\*\*{adopted}\*\*', digits):
            problems.append(f'NUMERAL_SYSTEMS: {name} adopted {adopted}, not in catalogue section 3')
    books = catalogue[catalogue.index('### 8a.'):catalogue.index('### 8b.')]
    for titles, language in sa.BOOK_LANGUAGES:
        if not re.search(rf'{language}[^.;]*?\({titles}\b', books):
            problems.append(f'BOOK_LANGUAGES: {language} with {titles} titles, not in catalogue section 8a')

    if not os.path.isdir(BUILD):
        raise SystemExit('history_content.py: no build/site; run make site first')
    page = read(BUILD, sa.built_path('history.html'))
    for name, _adopted, features, _what in sa.NUMERAL_SYSTEMS:
        row = re.search(rf'<tr>\s*<th scope="row" class="numsys">{re.escape(name)}(.*?)</tr>', page, re.S)
        if not row or f'aria-label="{sa.NUMERAL_TEXT}"' not in row.group(1):
            problems.append(f'history: no row setting the digits in {name}')
        elif features and f"'{features}' 1" not in row.group(1):
            problems.append(f'history: the {name} row is not set with {features}')
    for _titles, language in sa.BOOK_LANGUAGES:
        if f'<dt>{language}</dt>' not in page:
            problems.append(f'history: {language} is not listed')
    for phrase in ('Moon in Taiwan, 1888', 'William Campbell', 'id="dotted"'):
        if phrase not in page:
            problems.append(f'history: missing "{phrase}"')
    home = read(BUILD, 'index.html')
    if re.search(r'Roman\s+letters', home):
        problems.append('home: still says that eight letters are Roman letters')
    for line in problems:
        print(line)
    if problems:
        raise SystemExit(f'{len(problems)} history problem(s)')
    print(f'history content: {len(sa.NUMERAL_SYSTEMS)} numeral systems, '
          f'{len(sa.BOOK_LANGUAGES)} languages, pass')


if __name__ == '__main__':
    main()
