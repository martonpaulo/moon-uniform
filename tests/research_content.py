#!/usr/bin/env python3
"""The Research page shows the 1927 test, the braille transport and how to cite, from the files
that own them (#97).

- the excerpt is the opening of tests/fixtures/moon_magazine_1927_p42.txt, word for word, and
  every word is set in Moon at the level of the 1927 books;
- the braille transport sample is what sources/braille_transport.py encodes for the text it names;
- the citation names the title, the version and the repository of CITATION.cff;
- the page points at CITATION.cff, CHANGELOG.md and the transport table.

Run it after `make site`; `make validate` does.

Usage: research_content.py   -> exit 1 listing every problem
"""
import html
import os
import re
import sys

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BUILD = os.path.join(ROOT, 'build', 'site')
sys.path.insert(0, os.path.join(ROOT, 'tools'))
sys.path.insert(0, os.path.join(ROOT, 'sources'))

import site_assets as sa  # noqa: E402
import braille_transport  # noqa: E402


def main():
    if not os.path.isdir(BUILD):
        raise SystemExit('research_content.py: no build/site; run make site first')
    with open(os.path.join(BUILD, sa.built_path('research.html')), encoding='utf-8') as f:
        page = f.read()
    with open(os.path.join(ROOT, 'tests', 'fixtures', 'moon_magazine_1927_p42.txt'), encoding='utf-8') as f:
        fixture = ' '.join(line.strip() for line in f if line.strip() and not line.startswith('#'))
    with open(os.path.join(ROOT, 'CITATION.cff'), encoding='utf-8') as f:
        cff = yaml.safe_load(f)
    problems = []

    english = re.search(r'<p class="excerpt__english">(.*?)</p>', page, re.S)
    moon = re.search(r'<p class="excerpt__moon"[^>]*>(.*?)</p>', page, re.S)
    if not english or not moon:
        problems.append('research: no 1927 excerpt')
    else:
        text = html.unescape(english.group(1)).strip()
        if not text or not fixture.startswith(text):
            problems.append(f'research: the excerpt is not the opening of the 1927 page: {text[:60]!r}')
        words = [html.unescape(w) for w in re.findall(r'aria-label="([^"]*)"', moon.group(1))]
        if words != text.split(' '):
            problems.append('research: the Moon excerpt does not set the English word for word')
        levels = re.findall(r'class="mn__text ?([^"]*)"', moon.group(1))
        if not levels or any(level != sa.LIVE_CLASSES[sa.LEVEL_1927] for level in levels):
            problems.append('research: the Moon excerpt is not set at the level of the 1927 books')

    sample = braille_transport.text_to_braille(sa.TRANSPORT_TEXT)
    if f'<span class="braille" lang="en-Brai">{sample}</span>' not in page:
        problems.append(f'research: no braille transport of "{sa.TRANSPORT_TEXT}" as braille_transport.py encodes it')

    cite = re.search(r'<p class="cite[^"]*">(.*?)</p>', page, re.S)
    cite = html.unescape(cite.group(1)) if cite else ''
    for key in ('title', 'version', 'repository-code'):
        if str(cff[key]) not in cite:
            problems.append(f'research: the citation lacks CITATION.cff\'s {key}: {cff[key]}')

    for path in ('CITATION.cff', 'CHANGELOG.md', 'docs/braille-transport-table.md'):
        if not re.search(rf'(href|data-href)="[^"]*/blob/main/{re.escape(path)}"', page):
            problems.append(f'research: no link to {path}')

    for line in problems:
        print(line)
    if problems:
        raise SystemExit(f'{len(problems)} research problem(s)')
    print('research content: the 1927 excerpt, the braille transport and the citation, pass')


if __name__ == '__main__':
    main()
