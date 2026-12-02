#!/usr/bin/env python3
"""The 3x3 braille transport: Moon carried through braille displays and embossers.

Each Moon cell becomes two 8-dot braille cells. This is *not* a resampling of the outlines: at 3x3
a geometric sample merges B with L and E with F, so the transport uses an explicit code table that
is unique by construction (review F02). It is this project's own encoding, close in spirit to
Alexander Fakoó's Moon-9 but not derived from it, and a character it cannot represent raises
instead of vanishing. `tests/braille_transport.py` holds its contracts.

Usage: braille_transport.py               write docs/braille-transport-table.md
       braille_transport.py --text "..."  print the 3x3 braille transport of a text
"""
import os
import sys

import build_moon as bm

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
TABLE = os.path.join(ROOT, 'docs', 'braille-transport-table.md')
GRID = 3                      # rows and columns of a transport pattern
BRAILLE_BLANK = 0x2800        # U+2800, the braille cell with no dot; dots are bits above it

# Rows top to bottom, columns left to right. Shape-suggestive but chosen for uniqueness: a 3x3
# geometric sample cannot separate B from L or E from F, so the code is explicit (review F02).
TRANSPORT = {
    'moonA': '010/101/101', 'moonB': '100/100/110', 'moonC': '111/100/111', 'moonD': '111/001/111',
    'moonE': '111/100/100', 'moonF': '110/101/100', 'moonG': '011/101/001', 'moonH': '010/111/010',
    'moonI': '010/010/010', 'moonJ': '001/001/110', 'moonK': '001/110/001', 'moonL': '100/100/111',
    'moonM': '111/001/001', 'moonN': '101/111/101', 'moonO': '111/101/111', 'moonP': '000/100/111',
    'moonQ': '000/001/111', 'moonR': '100/010/001', 'moonS': '001/010/100', 'moonT': '000/111/000',
    'moonU': '101/101/111', 'moonV': '101/101/010', 'moonW': '111/101/101', 'moonX': '100/011/100',
    'moonY': '001/001/111', 'moonZ': '111/010/111',
    # logograms, digraphs and the numeral sign
    'moonAnd': '111/011/111', 'moonThe': '010/111/000', 'moonNumSign': '111/010/000',
    'moonCH': '111/110/111', 'moonWH': '111/111/101',
    # punctuation
    'moonComma': '000/000/010', 'moonFullStop': '000/000/101', 'moonColon': '010/000/010',
    'moonApostrophe': '010/000/000', 'moonExclam': '110/010/010', 'moonQuestion': '111/001/010',
    'moonHyphen': '000/000/110', 'moonParenLeft': '010/000/101', 'moonParenRight': '101/000/010',
    'moonPlus': '011/111/110', 'moonVerse': '111/000/111', 'moonMiddleDot': '000/010/000',
    'moonSolidus': '011/010/110', 'moonEquals': '101/000/101', 'moonQuotation': '110/000/011',
    'moonEllipsis': '000/000/111',
    # letters with stroke
    'moonAstroke': '010/101/111', 'moonEstroke': '111/110/100', 'moonUstroke': '101/111/111',
    'moonWstroke': '111/111/001', 'moonQturned': '000/100/111'.replace('100', '110'),
    'space': '000/000/000',
}


def pattern_bits(pattern):
    return [[c == '1' for c in row] for row in pattern.split('/')]


def grid_to_braille(grid):
    """3x3 grid -> two 8-dot braille cells. Cell 1 carries columns 1-2, cell 2 carries column 3.
    Dot bits: 1=0x01 2=0x02 3=0x04 4=0x08 5=0x10 6=0x20."""
    first = second = 0
    for row in range(GRID):
        if grid[row][0]: first |= 1 << row
        if grid[row][1]: first |= 1 << (row + GRID)
        if grid[row][2]: second |= 1 << row
    return chr(BRAILLE_BLANK + first) + chr(BRAILLE_BLANK + second)


def transport_table():
    """(glyph name, 3x3 pattern, braille pair) for every transportable glyph."""
    return [(name, pattern, grid_to_braille(pattern_bits(pattern))) for name, pattern in TRANSPORT.items()]


class Untransportable(KeyError):
    """Raised for a glyph the 3x3 transport has no code for."""


def text_to_braille(text, font_path=None, lang='en', features=None, strict=True):
    """Shape text with the main font, then encode every Moon cell as two braille characters.

    Line breaks are preserved. A glyph with no code raises `Untransportable` unless `strict` is
    False, in which case it becomes the braille error cell U+28FF and the caller can count them.
    """
    from shaping import open_font, shape
    font, hbfont = open_font(font_path or bm.font_path('Bold'))
    codes = {name: braille for name, _, braille in transport_table()}
    out = []
    for index, line in enumerate(text.split('\n')):
        if index:
            out.append('\n')
        for name, position in shape(font, hbfont, line, lang, features):
            if position.x_advance == 0:
                continue                                  # ignorable character: nothing to carry
            cells = position.x_advance // bm.ADV
            parts = bm.COMPOSITES.get(name) if cells > 1 else None
            for part in (parts if parts and len(parts) == cells else [name] * cells):
                if part in codes:
                    out.append(codes[part])
                elif strict:
                    raise Untransportable(f'no 3x3 transport code for glyph {part!r}')
                else:
                    out.append('⣿')
    return ''.join(out)


def write_table():
    rows = transport_table()
    lines = ['# Moon Uniform 3x3 braille transport', '',
             'Two 8-dot braille cells per Moon cell. This is an explicit code table, unique by',
             'construction: a geometric 3x3 sample of the outlines merges different signs, so it is not',
             'used. The table is this project\'s own encoding and is not Alexander Fakoó\'s Moon-9.', '',
             '| Glyph | 3x3 pattern | Braille |', '|---|---|---|']
    lines += [f'| {name} | `{pattern}` | {braille} |' for name, pattern, braille in rows]
    with open(TABLE, 'w', encoding='utf-8') as handle:
        handle.write('\n'.join(lines) + '\n')
    print('wrote', TABLE, f'({len(rows)} codes)')


if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[1] == '--text':
        print(text_to_braille(sys.argv[2]))
        sys.exit()
    write_table()
