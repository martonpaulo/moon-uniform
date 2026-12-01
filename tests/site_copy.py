#!/usr/bin/env python3
"""The site's copy keeps the house style the owner set on 2026-12-01 (#83).

Reads what a reader sees on every built page: the visible text, the title and the meta
description. It fails on

- an em dash anywhere, or an en dash used as punctuation. An en dash between two numbers is a
  range (1850–1873) and stays;
- the word "ship", which reads as product jargon on a page about a typeface;
- two names for one page: every link to a page of the site carries that page's navigation name, or
  the History page's full name, "History of Moon type".

Run it after `make site`; `make validate` does.

Usage: site_copy.py   -> exit 1 listing every hit
"""
import html
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BUILD = os.path.join(ROOT, 'build', 'site')
sys.path.insert(0, os.path.join(ROOT, 'tools'))

import site_assets as sa  # noqa: E402

DASH = re.compile(r'—|(?<!\d)–|–(?!\d)')
SHIP = re.compile(r'\bship(s|ped|ping)?\b', re.I)
# Parts of a page that are not copy: code samples show code, the masthead and the specimens are
# drawn, and the Browser check prints the reader's own user agent.
NOT_COPY = re.compile(r'<(script|style|svg|pre|code)\b.*?</\1>', re.S)
# A page's other accepted name, besides its navigation name.
FULL_NAMES = {'history.html': ['History of Moon type']}


def visible(page):
    body = NOT_COPY.sub(' ', page)
    meta = re.findall(r'name="description" content="([^"]*)"', body)
    text = re.sub(r'<[^>]+>', ' ', body)
    return html.unescape(text + ' ' + ' '.join(meta))


def built_pages():
    for page in sa.PAGES:
        path = os.path.join(BUILD, sa.built_path(page['file']))
        with open(path, encoding='utf-8') as f:
            yield page, f.read()


def link_names(page_html):
    """(target file, link text) for each link from this page to another page of the site."""
    by_folder = {sa.page_folder(p['file']).strip('/'): p['file'] for p in sa.PAGES}
    for href, text in re.findall(r'<a [^>]*href="([^"#]*)(?:#[^"]*)?"[^>]*>(.*?)</a>', page_html, re.S):
        if not href or '://' in href or href.startswith('mailto:'):
            continue
        name = href.rstrip('/').split('/')[-1]
        target = by_folder.get(name) or ('index.html' if name in ('', '.', '..') else None)
        if target:
            yield target, re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', text)).strip()


def main():
    if not os.path.isdir(BUILD):
        raise SystemExit('site_copy.py: no build/site; run make site first')
    failures = []
    for page, page_html in built_pages():
        text = visible(page_html)
        for match in DASH.finditer(text):
            around = re.sub(r'\s+', ' ', text[max(0, match.start() - 40):match.end() + 40])
            failures.append(f'{page["file"]}: dash as punctuation: …{around}…')
        for match in SHIP.finditer(text):
            failures.append(f'{page["file"]}: "{match.group(0)}"')
        main_html = page_html.split('<main', 1)[-1].split('</main>', 1)[0]
        for target, name in link_names(main_html):
            target_page = sa.PAGE_BY_FILE[target]
            allowed = [target_page['nav']] + FULL_NAMES.get(target, [])
            if name and name not in allowed and target != 'index.html':
                failures.append(f'{page["file"]}: link to {target} reads "{name}", '
                                f'not {" or ".join(repr(a) for a in allowed)}')
    for line in failures:
        print(line)
    if failures:
        raise SystemExit(f'{len(failures)} copy problem(s)')
    print(f'copy: {len(sa.PAGES)} pages, no dash as punctuation, one name per page')


if __name__ == '__main__':
    main()
