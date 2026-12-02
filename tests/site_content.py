#!/usr/bin/env python3
"""The site's pages show what the repository already documents, and nothing it does not (#94).

Two kinds of check. The page tables in tools/site_assets.py that restate a table of
docs/font-reference.md must name the same characters as that table, so the page cannot drift from
the manual. And the built pages must carry each item their issue asked for, read from build/site.

- the keyboard map: KEY_MAP names exactly the keys of the document's keyboard map;
- the extensions: EXTENSIONS holds exactly the print signs of the document's Extensions table;
- the Alphabet page: the keyboard map, every extension and every script letter as a cell, every
  stylistic set set with and without itself, Dotty among the weights, an Arabic sample, and a link
  to every printable sheet, each of which exists in the built site.

Run it after `make site`; `make validate` does.

Usage: site_content.py   -> exit 1 listing every problem
"""
import html
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BUILD = os.path.join(ROOT, 'build', 'site')
REFERENCE = os.path.join(ROOT, 'docs', 'font-reference.md')
sys.path.insert(0, os.path.join(ROOT, 'tools'))

import site_assets as sa  # noqa: E402


def section(text, heading):
    """The lines of one section of a Markdown document, up to the next heading of any level."""
    start = text.index(heading + '\n')
    rest = text[start + len(heading) + 1:]
    end = re.search(r'^#{2,3} ', rest, re.M)
    return rest[:end.start()] if end else rest


def table_rows(block):
    """Each body row of the first Markdown table in a block, as its cells. An escaped pipe is a
    character of a cell, not a column."""
    rows = []
    for line in block.splitlines():
        if not line.startswith('|') or set(line) <= set('|-: '):
            continue
        cells = [c.strip().replace('\0', '|') for c in line.replace('\\|', '\0').strip('|').split('|')]
        rows.append(cells)
    return rows[1:]   # the header


def expand(first, last):
    return {chr(c) for c in range(ord(first), ord(last) + 1)}


def reference_keys(text):
    """The keys of the keyboard map: every character in a backticked key, ranges expanded."""
    keys = set()
    for cells in table_rows(section(text, '## Keyboard map (compatible with the RNIB MOON font)')):
        cell = cells[0]
        for first, last in re.findall(r'`(.)`–`(.)`', cell):
            keys |= expand(first, last)
        cell = re.sub(r'`(.)`–`(.)`', '', cell)
        for token in re.findall(r'`([^`]+)`', cell):
            keys |= set(token.split())
    return keys


def page_keys():
    """The keys KEY_MAP names: "A to Z" is a range, anything else one key per word."""
    keys = set()
    for label, _text, _what, _features in sa.KEY_MAP:
        for first, last in re.findall(r'(\S) to (\S)', label):
            keys |= expand(first, last)
        rest = re.sub(r'(\S) to (\S),?', '', label)
        keys |= set(rest.split())
    return keys


def reference_extensions(text):
    """The print signs of the Extensions table, but the row the font writes as nothing."""
    block = section(text, '### Extensions (not attested in any Moon source; chosen for full print coverage)')
    signs = set()
    for cells in table_rows(block):
        if cells[1].startswith('nothing'):
            continue
        signs |= set(re.sub(r'\(\w+\)', '', cells[0]).split())   # '− (minus)' names its sign
    return signs


def built(file):
    with open(os.path.join(BUILD, sa.built_path(file)), encoding='utf-8') as f:
        return f.read()


def labels(page):
    """The accessible name of every specimen on a page, which is the text it sets."""
    return [html.unescape(v) for v in re.findall(r'<span class="mn" role="img" aria-label="([^"]*)"', page)]


def alphabet_problems(page):
    problems = []
    names = labels(page)
    if page.count('<kbd>') != len(sa.KEY_MAP):
        problems.append(f'alphabet: {page.count("<kbd>")} keys shown, KEY_MAP has {len(sa.KEY_MAP)}')
    for sign in sa.EXTENSIONS:
        if sign not in names:
            problems.append(f'alphabet: the extension {sign!r} has no cell')
    for name, _lang, letters, _attested in sa.SCRIPTS:
        missing = [c for c in letters if c not in names]
        if missing:
            problems.append(f'alphabet: {name} letters without a cell: {"".join(missing)}')
    for tag, _what, sample, _source in sa.STYLISTIC_SETS:
        row = re.search(rf'<li class="hoverable" id="{tag}">(.*?)</li>', page, re.S)
        if not row:
            problems.append(f'alphabet: no row for {tag}')
        elif f"'{tag}' 1" not in row.group(1) or labels(row.group(1)).count(sample) != 2:
            problems.append(f'alphabet: the {tag} row does not set "{sample}" with and without the set')
    if f"font-family:'{sa.md.DOTTY_FAMILY}'" not in page:
        problems.append(f'alphabet: no specimen set in {sa.md.DOTTY_FAMILY}')
    if not re.search(r'class="mn__text[^"]*" lang="ar"', page):
        problems.append('alphabet: no Arabic sample')
    sheets = re.findall(r'href="((?:\.\./)*sheets/([^"?]+\.pdf))\?v=', page)
    if not sheets:
        problems.append('alphabet: no link to a printable sheet')
    for _href, name in sheets:
        if not os.path.exists(os.path.join(BUILD, sa.SHEETS, name)):
            problems.append(f'alphabet: links {name}, which the build did not publish')
    expected = {name for name in os.listdir(os.path.join(ROOT, 'build')) if sa.SHEET_NAME.match(name)}
    linked = {name for _href, name in sheets}
    if expected - linked:
        problems.append(f'alphabet: sheets not linked: {", ".join(sorted(expected - linked))}')
    return problems


def main():
    with open(REFERENCE, encoding='utf-8') as f:
        text = f.read()
    problems = []
    doc_keys, keys = reference_keys(text), page_keys()
    if doc_keys != keys:
        problems.append(f'KEY_MAP: missing {sorted(doc_keys - keys)}, not in the document {sorted(keys - doc_keys)}')
    doc_signs, signs = reference_extensions(text), set(sa.EXTENSIONS)
    if doc_signs != signs:
        problems.append(f'EXTENSIONS: missing {sorted(doc_signs - signs)}, '
                        f'not in the document {sorted(signs - doc_signs)}')
    if not os.path.isdir(BUILD):
        raise SystemExit('site_content.py: no build/site; run make site first')
    problems += alphabet_problems(built('alphabet.html'))
    for line in problems:
        print(line)
    if problems:
        raise SystemExit(f'{len(problems)} content problem(s)')
    print(f'site content: {len(keys)} keys, {len(signs)} extensions, '
          f'{len(sa.STYLISTIC_SETS)} stylistic sets, pass')


if __name__ == '__main__':
    main()
