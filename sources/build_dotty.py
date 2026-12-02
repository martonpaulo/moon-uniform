#!/usr/bin/env python3
"""Dot-matrix outputs derived from the Moon Uniform outlines. No third-party glyph data is used.

Two independent things live here, and they answer to different criteria:

1. **Moon Uniform Dotty** — every glyph resampled on a 5x5 grid and drawn as dots, the way braille
   embossers print Moon ("Dotty Moon"). It is a *rendering* of the same repertoire, so it keeps the
   cmap and the OpenType features of the main family. A reduction can only be shipped if it does not
   merge two signs that mean different things; `tests/dot_matrix.py` enforces that, with an explicit
   list of the equivalences that are intentional (a bare digit really is its letter shape).

2. **The 3x3 braille transport** — a way to carry Moon through braille displays and embossers, two
   8-dot cells per Moon cell. This is *not* a resampling: at 3x3 a geometric sample merges B with L
   and E with F, so the transport uses an explicit code table that is unique by construction
   (review F02). It is this project's own encoding, close in spirit to Alexander Fakoó's Moon-9 but
   not derived from it, and a character it cannot represent raises instead of vanishing.

Usage: build_dotty.py               build the Dotty font into ../fonts/ and write the transport table
       build_dotty.py --text "..."  print the 3x3 braille transport of a text
"""
import os, sys
import pathops
from fontTools.fontBuilder import FontBuilder
import build_moon as bm
import ufo

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DOCS = os.path.join(ROOT, 'docs')
from fontTools.misc.timeTools import timestampSinceEpoch
from metadata import DOTTY_FAMILY as FAMILY, DOTTY_DESCRIPTION, BUILD_EPOCH, name_table, psname as ps_name
PSNAME = ps_name('Regular', FAMILY)

GRID = 5                      # the documented Dotty grid
BODY = (bm.X0, bm.Y0, bm.X1, bm.Y1)
THRESHOLD = 0.30              # ink fraction that turns a grid cell into a dot
DOT_RADIUS = 62
# A glyph that draws outside the body — a guide bracket, the tick of a letter with stroke, the tick
# of an old-style digit — is sampled over its own extent, so the part that distinguishes it is not
# cropped away by the body window. Round stroke caps overshoot by half a stroke, which is not a
# reason to move the window, hence the tolerance.
OVERSHOOT = 90


def sample(path, n, window=BODY, ox=0, sub=6, threshold=THRESHOLD):
    """Boolean n x n grid: True where the outline covers at least `threshold` of the grid cell."""
    x0, y0, x1, y1 = window
    cw, ch = (x1 - x0) / n, (y1 - y0) / n
    grid = []
    for row in range(n):                       # rows from the top
        line = []
        for column in range(n):
            hits = 0
            for a in range(sub):
                for b in range(sub):
                    px = ox + x0 + (column + (a + 0.5) / sub) * cw
                    py = y1 - (row + (b + 0.5) / sub) * ch
                    if path.contains((px, py)):
                        hits += 1
            line.append(hits / (sub * sub) >= threshold)
        grid.append(line)
    return grid


def dotty_path(name, path, cells, n=GRID):
    """Dot glyph: one dot per inked grid cell, for each cell of a composite."""
    shape = bm.Shape()
    window = BODY
    bounds = path.bounds if cells == 1 else None   # a composite is sampled cell by cell in the body
    if bounds:
        first_cell = bounds
        if (BODY[0] - first_cell[0] > OVERSHOOT or BODY[1] - first_cell[1] > OVERSHOOT
                or first_cell[2] - BODY[2] > OVERSHOOT or first_cell[3] - BODY[3] > OVERSHOOT):
            window = (min(BODY[0], first_cell[0]), min(BODY[1], first_cell[1]),
                      max(BODY[2], first_cell[2]), max(BODY[3], first_cell[3]))
    x0, y0, x1, y1 = window
    cw, ch = (x1 - x0) / n, (y1 - y0) / n
    grids = []
    for cell in range(cells):
        grid = sample(path, n, window=window, ox=cell * bm.ADV)
        grids.append(grid)
        for row in range(n):
            for column in range(n):
                if grid[row][column]:
                    shape.dot((cell * bm.ADV + x0 + (column + 0.5) * cw, y1 - (row + 0.5) * ch), DOT_RADIUS)
    # A dotted mathematical letter must stay distinct from its plain letter: when the marker cell is
    # already inked by the stroke, put the marker in the nearest free cell of the top row instead.
    if name.endswith('.dot'):
        grid = grids[0]
        if grid[0][0]:
            free = next((c for c in range(n) if not grid[0][c]), None)
            if free is not None:
                shape.dot((x0 + (free + 0.5) * cw, y1 - 0.5 * ch), DOT_RADIUS)
            else:
                shape.dot((x0 + 0.5 * cw, y1 + 0.5 * ch), DOT_RADIUS)   # above the body
    return shape.build()


def dotty_glyphs():
    """{glyph name: (dot outline, advance)} in glyph order, sampled from the Bold outlines."""
    stroke, dot_radius, _ = bm.WEIGHTS['Bold']
    glyphs = {}
    for name, path, advance in ([('.notdef', bm.notdef_path(), bm.ADV), ('space', pathops.Path(), bm.ADV)]
                                + bm.all_paths(stroke, dot_radius)):
        drawn = path if name in ('.notdef', 'space') else dotty_path(name, path, advance // bm.ADV)
        glyphs[name] = (drawn, advance)
    return glyphs


def build_dotty(fea_path=None, glyphs=None, ttf=False):
    """Compiles Dotty as CFF (ttf=False) or as hinted TrueType, like the main family's weights."""
    glyphs = glyphs or dotty_glyphs()
    fb = FontBuilder(bm.UPM, isTTF=ttf)
    fb.setupGlyphOrder(list(glyphs))
    fb.setupCharacterMap(bm.build_cmap())
    outlines, metrics = {}, {}
    for name, (drawn, advance) in glyphs.items():
        outlines[name] = bm.compile_outline(drawn, advance, ttf)
        metrics[name] = (0 if name == 'nothing' else advance, 0)   # bearings: set_left_bearings below
    if ttf:
        fb.setupGlyf(outlines)
    else:
        fb.setupCFF(PSNAME, {'FullName': f'{FAMILY} Regular', 'FamilyName': FAMILY, 'Weight': 'Regular',
                             'version': bm.VERSION}, outlines, {})
    bm.set_left_bearings(fb.font, metrics)
    fb.setupHorizontalMetrics(metrics)
    # Dotty's own ink extent, widened to the line Google Fonts asks for, as in build_moon.py
    ink = [drawn.bounds for drawn, _ in glyphs.values() if drawn.bounds]
    ascender, descender = bm.vertical_metrics(max(b[3] for b in ink), min(b[1] for b in ink))
    fb.setupHorizontalHeader(ascent=ascender, descent=descender, lineGap=0)
    # Windows records only; Macintosh records are obsolete.
    fb.setupNameTable(mac=False, nameStrings=dict(
        name_table('Regular', FAMILY, DOTTY_DESCRIPTION), familyName=FAMILY, styleName='Regular'))
    fb.setupOS2(sTypoAscender=ascender, sTypoDescender=descender, sTypoLineGap=0,
                usWinAscent=ascender, usWinDescent=-descender,
                sxHeight=350, sCapHeight=700, fsType=0, fsSelection=0x40 | 0x80, version=4,
                usWeightClass=400, ulCodePageRange1=(1 << 0) | (1 << 2) | (1 << 3) | (1 << 6),
                panose=dict(bFamilyType=2, bSerifStyle=11, bWeight=6, bProportion=9, bContrast=1,
                            bStrokeVariation=1, bArmStyle=2, bLetterForm=1, bMidline=1, bXHeight=3))
    # Derived from hmtx, as in build_moon.py; the reasoning is written there.
    fb.font['OS/2'].recalcAvgCharWidth(fb.font)
    fb.font['head'].fontRevision = float(bm.VERSION)
    fb.font['head'].created = fb.font['head'].modified = timestampSinceEpoch(BUILD_EPOCH)
    fb.setupPost(isFixedPitch=1)
    if ttf:
        fb.setupDummyDSIG()
    if fea_path and os.path.exists(fea_path):
        from fontTools.feaLib.builder import addOpenTypeFeatures
        addOpenTypeFeatures(fb.font, fea_path)
    if ttf and 'DSIG' in fb.font:
        del fb.font['DSIG']
    out = bm.font_path(fmt='ttf' if ttf else 'otf', family=FAMILY)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    fb.save(out)
    if ttf:
        bm.autohint(out)
    print('wrote', out)
    return out


# ---------------------------------------------------------------- 3x3 braille transport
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
    for row in range(3):
        if grid[row][0]: first |= 1 << row
        if grid[row][1]: first |= 1 << (row + 3)
        if grid[row][2]: second |= 1 << row
    return chr(0x2800 + first) + chr(0x2800 + second)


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


if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[1] == '--text':
        print(text_to_braille(sys.argv[2])); sys.exit()
    fea = os.path.join(HERE, 'moon.fea')
    glyphs = dotty_glyphs()
    otf = build_dotty(fea, glyphs)
    build_dotty(fea, glyphs, ttf=True)
    # The webfont, from the CFF font as for the main family: the home page sets its Dotty row as
    # live text (#86).
    from fontTools.ttLib import TTFont
    webfont = bm.font_path(fmt='woff2', family=FAMILY)
    w = TTFont(otf, recalcTimestamp=False); w.flavor = 'woff2'; w.save(webfont)
    print('wrote', webfont)
    # Dotty's UFO source, read back from the CFF font just compiled (#85)
    ufo.write_ufo(os.path.join(HERE, PSNAME + '.ufo'), otf, open(fea, encoding='utf-8').read())
    print('wrote', PSNAME + '.ufo')
    rows = transport_table()
    lines = ['# Moon Uniform 3x3 braille transport', '',
             'Two 8-dot braille cells per Moon cell. This is an explicit code table, unique by',
             'construction: a geometric 3x3 sample of the outlines merges different signs, so it is not',
             'used. The table is this project\'s own encoding and is not Alexander Fakoó\'s Moon-9.', '',
             '| Glyph | 3x3 pattern | Braille |', '|---|---|---|']
    lines += [f'| {name} | `{pattern}` | {braille} |' for name, pattern, braille in rows]
    os.makedirs(DOCS, exist_ok=True)
    out = os.path.join(DOCS, 'braille-transport-table.md')
    open(out, 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
    print('wrote', out, f'({len(rows)} codes)')
