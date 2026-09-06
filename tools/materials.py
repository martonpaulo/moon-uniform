#!/usr/bin/env python3
"""Reads the wanted list out of `docs/materials.md`, which owns it.

The same ten materials appear in the README and on the specimen site. Rather than keeping three
copies in step by hand, both read them from here, and `make wanted` writes the README's copy.
`tests/wanted.py` fails the build if that copy has fallen behind, so the tracker stays the one
place a material is described.

Usage: materials.py            print the README block
       materials.py --write    write it into README.md, between its markers
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
TRACKER = os.path.join(ROOT, 'docs', 'materials.md')
README = os.path.join(ROOT, 'README.md')

# The region of the README this file owns. Everything between the two markers is generated.
BEGIN = '<!-- wanted:begin -->'
END = '<!-- wanted:end -->'

# How much a material would change if it were read, shown as filled circles so the order is
# visible at a glance and readable to a screen reader through the label beside it.
PRIORITY = {
    'M0': ('●●●●', 'foundational'),
    'M1': ('●●●○', 'very high'),
    'M2': ('●●○○', 'high'),
    'M3': ('●○○○', 'useful'),
}

COLUMNS = 6          # | # | Material | Priority | State | Where it is | What it would settle |
EXPECTED_ROWS = 10   # "the ten that would change the most"


def _plain(cell):
    """Markdown to text: a link becomes its label, emphasis and code markers go, and an issue
    number in brackets goes with them — it means nothing outside the tracker."""
    cell = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', cell)
    cell = re.sub(r'\s*\((?:issue\s*)?#\d+\)', '', cell)
    cell = re.sub(r'\s*\((?:catalogue\s*)?§[^)]*\)', '', cell)
    return re.sub(r'[*`]', '', cell).strip()


def _first_link(cell):
    """The first URL in the cell, or an empty string. Used to point a reader at the holder."""
    match = re.search(r'\[[^\]]*\]\((https?://[^)]+)\)', cell)
    return match.group(1) if match else ''


def wanted():
    """The wanted list: one dict per material, in the tracker's own order."""
    with open(TRACKER, encoding='utf-8') as f:
        lines = f.read().split('\n')

    try:
        start = next(i for i, line in enumerate(lines) if line.startswith('## 1. Wanted'))
    except StopIteration:
        raise SystemExit(f'{TRACKER}: no "## 1. Wanted" section to read the wanted list from')

    rows = []
    for line in lines[start:]:
        if line.startswith('## ') and rows:
            break
        cells = line.split('|')[1:-1]
        if len(cells) != COLUMNS or not cells[0].strip().isdigit():
            continue
        priority = _plain(cells[2])
        if priority not in PRIORITY:
            raise SystemExit(f'{TRACKER}: unknown priority {priority!r} in row {cells[0].strip()}')
        marks, weight = PRIORITY[priority]
        rows.append({
            'number': int(cells[0].strip()),
            'material': _plain(cells[1]),
            'priority': priority,
            'marks': marks,
            'weight': weight,
            'state': _plain(cells[3]),
            'holder': _plain(cells[4]),
            'holder_url': _first_link(cells[4]),
            'settles': _plain(cells[5]),
        })

    if len(rows) != EXPECTED_ROWS:
        raise SystemExit(f'{TRACKER}: expected {EXPECTED_ROWS} wanted materials, read {len(rows)}')
    return rows


def readme_block(rows=None):
    """The generated README table, marker to marker."""
    rows = rows or wanted()
    out = [BEGIN,
           '',
           '| Want | What | Who is likely to hold it | What it would settle |',
           '| :--- | :--- | :--- | :--- |']
    for row in rows:
        out.append(f'| {row["marks"]} | {row["material"]} | {row["holder"]} | {row["settles"]} |')
    out += ['',
            '●●●● foundational · ●●●○ very high · ●●○○ high. The full queue, what has already been '
            'read, and which searches came back empty are in [`docs/materials.md`](docs/materials.md).',
            '',
            END]
    return '\n'.join(out)


def write_readme():
    """Replaces the marked region of the README. Everything outside it is left alone."""
    with open(README, encoding='utf-8') as f:
        text = f.read()
    if BEGIN not in text or END not in text:
        raise SystemExit(f'{README}: no {BEGIN} … {END} region to write into')
    head, rest = text.split(BEGIN, 1)
    _, tail = rest.split(END, 1)
    with open(README, 'w', encoding='utf-8') as f:
        f.write(head + readme_block() + tail)
    print(f'wrote the wanted list into {os.path.relpath(README, ROOT)}')


if __name__ == '__main__':
    if '--write' in sys.argv[1:]:
        write_readme()
    else:
        print(readme_block())
