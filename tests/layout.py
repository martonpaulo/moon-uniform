#!/usr/bin/env python3
"""Layout contracts for the page tools (review F04, F05). Exit 1 on any failure.

F04 — a boustrophedon reverse line must reverse Moon **cells**, not OpenType glyphs, so the cells
baked inside a composite (`about` = A+B, `five.num` = numeral sign + E) are read in the order the
finger travels.

F05 — every specimen size must carry the complete repertoire, and no page may draw outside A4.
"""
import os, re, subprocess, sys, glob

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, 'tools'))
sys.path.insert(0, os.path.join(ROOT, 'sources'))

from fontTools.ttLib import TTFont
import boustrophedon as bou
import specimen as spec

FONT = bou.bm.font_path()
failures = []


def check(condition, message):
    if not condition:
        failures.append(message)


# --- F04: cells, not glyphs -------------------------------------------------------------------
font, hbfont = bou.open_font(FONT)
upm = font['head'].unitsPerEm

cells = [name for name, is_space in bou.shape_cells(hbfont, font, 'about', {}, upm)]
check(cells == ['moonA', 'moonB'], f"'about' must expand to its two cells, got {cells}")

cells = [name for name, is_space in bou.shape_cells(hbfont, font, '5', {}, upm)]
check(cells == ['moonNumSign', 'moonE'], f"'5' must expand to numeral sign + E, got {cells}")

lines = bou.wrap(bou.shape_cells(hbfont, font, 'XYZ about', {}, upm), 3)
check(lines[0] == ['moonX', 'moonY', 'moonZ'], f'first line should hold XYZ, got {lines[0]}')
check(lines[1] == ['moonA', 'moonB'], f'second line should hold the two cells of about, got {lines[1]}')
check(list(reversed(lines[1])) == ['moonB', 'moonA'], 'a reverse line must present the cells right to left')

# an ignorable character occupies no cell at all
cells = [name for name, is_space in bou.shape_cells(hbfont, font, 'a\u200bb', {}, upm)]
check(cells == ['moonA', 'moonB'], f'zero-width characters must not take a cell, got {cells}')

# the feature lists the tools take on a command line or from a template
feats = bou.parse_features('calt=0, ss01,liga=off,clig=1')
check(feats == {'calt': False, 'ss01': True, 'liga': False, 'clig': True}, f'feature list misread: {feats}')

# --- F05: specimen completeness and page bounds -----------------------------------------------
out = os.path.join(ROOT, 'build', 'specimen.svg')
subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'specimen.py'), '--out', out],
               check=True, capture_output=True)
expected_sections = {label for label, _, _ in spec.ROWS}
for size in ('12', '16', '20'):
    pages = sorted(glob.glob(out[:-4] + f'-{size}mm-p*.svg'))
    check(bool(pages), f'no specimen page produced for {size} mm')
    found, overflow = set(), 0
    for path in pages:
        body = open(path).read()
        found |= {label for label in expected_sections if f'>{label}<' in body}
        for y in (float(v) for v in re.findall(r'translate\([\d.]+,([\d.]+)\)', body)):
            if not 0 <= y <= spec.A4[1]:
                overflow += 1
    check(found == expected_sections,
          f'{size} mm is missing sections: {sorted(expected_sections - found)}')
    check(overflow == 0, f'{size} mm draws {overflow} rows outside the A4 page')

# --- #50: ligature carets on every contraction ------------------------------------------------
# Every glyph a ligature rule produces carries a caret at each cell boundary inside it, so an
# application that reads GDEF puts the cursor between cells, never inside a stroke. The list is
# read from each built font's GSUB, not written here. A one-cell sign that is also a plain letter
# (the word signs: B for "but") has no inner boundary and one glyph for words of different
# lengths, so it carries none and is selected whole (site/static/site.js).
import gen_fea


def ligature_outputs(face):
    outputs = set()
    for lookup in face['GSUB'].table.LookupList.Lookup:
        for subtable in lookup.SubTable:
            if subtable.LookupType == 7:
                subtable = subtable.ExtSubTable
            if subtable.LookupType == 4:
                outputs |= {lig.LigGlyph for ligs in subtable.ligatures.values() for lig in ligs}
    return outputs


for path in sorted(glob.glob(os.path.join(ROOT, 'fonts', 'otf', '*.otf')) +
                   glob.glob(os.path.join(ROOT, 'fonts', 'ttf', '*.ttf'))):
    face = TTFont(path)
    name = os.path.basename(path)
    cell = face['head'].unitsPerEm
    caret_list = face['GDEF'].table.LigCaretList
    carets = {glyph: [c.Coordinate for c in lig.CaretValue]
              for glyph, lig in zip(caret_list.Coverage.glyphs, caret_list.LigGlyph)}
    letters = set(face.getBestCmap().values())
    for glyph in sorted(ligature_outputs(face)):
        cells = face['hmtx'][glyph][0] // cell
        if glyph in gen_fea.ONE_CELL_LIGATURES:
            count = gen_fea.ONE_CELL_LIGATURES[glyph]
            expected = [round(i * cell / count) for i in range(1, count)]
        elif cells > 1 or glyph not in letters:
            expected = [i * cell for i in range(1, cells)]
        else:
            continue
        check(carets.get(glyph) == expected,
              f'{name}: {glyph} needs carets {expected}, has {carets.get(glyph)}')


# --- The horizontal metrics agree with the outlines (#85) -----------------------------------------
# TrueType places a glyph at its xMin minus the hmtx left side bearing, so a bearing that is not the
# xMin moves the glyph. And .notdef, like every outline, runs counter-clockwise, the PostScript
# direction: AreaPen gives such a contour a positive area.
from fontTools.pens.areaPen import AreaPen
for path in sorted(glob.glob(os.path.join(ROOT, 'fonts', 'ttf', '*.ttf'))):
    face = TTFont(path)
    name = os.path.basename(path)
    glyf, hmtx = face['glyf'], face['hmtx']
    moved = [glyph for glyph in face.getGlyphOrder()
             if glyf[glyph].numberOfContours and glyf[glyph].xMin != hmtx[glyph][1]]
    check(not moved, f'{name}: {len(moved)} glyphs have a left side bearing other than their xMin, e.g. {moved[:3]}')
from fontTools.pens.boundsPen import BoundsPen
# A CFF bearing is the outline's xMin rounded half up, as fontTools and ufo2ft round (otRound), so a
# box that starts at 102.5 has a bearing of 103, where Python's round() would give 102.
from fontTools.misc.roundTools import otRound
for path in sorted(glob.glob(os.path.join(ROOT, 'fonts', 'otf', '*.otf'))):
    face = TTFont(path)
    name = os.path.basename(path)
    glyphs = face.getGlyphSet()
    pen = AreaPen(glyphs)
    glyphs['.notdef'].draw(pen)
    check(pen.value > 0, f'{name}: .notdef runs clockwise')
    moved = []
    for glyph in face.getGlyphOrder():
        bounds = BoundsPen(glyphs)
        glyphs[glyph].draw(bounds)
        if bounds.bounds and otRound(bounds.bounds[0]) != face['hmtx'][glyph][1]:
            moved.append(glyph)
    check(not moved, f'{name}: {len(moved)} glyphs have a left side bearing other than their xMin, e.g. {moved[:3]}')

# --- Vertical metrics (#54) -------------------------------------------------------------------
# hhea, OS/2 typo and OS/2 win state one line: no line gap, at least 1.2 UPM as Google Fonts asks
# (googlefonts/vertical_metrics), and room for every drawn pixel. The three weights share it.
family_lines = set()
for path in sorted(glob.glob(os.path.join(ROOT, 'fonts', 'otf', '*.otf')) +
                   glob.glob(os.path.join(ROOT, 'fonts', 'ttf', '*.ttf'))):
    face = TTFont(path)
    name = os.path.basename(path)
    hhea, os2, head = face['hhea'], face['OS/2'], face['head']
    line = (hhea.ascent, hhea.descent)
    check(line == (os2.sTypoAscender, os2.sTypoDescender) == (os2.usWinAscent, -os2.usWinDescent),
          f'{name}: hhea {line}, typo {(os2.sTypoAscender, os2.sTypoDescender)} and win '
          f'{(os2.usWinAscent, -os2.usWinDescent)} differ')
    check(hhea.lineGap == 0 and os2.sTypoLineGap == 0, f'{name}: has a line gap')
    check(hhea.ascent - hhea.descent >= 1.2 * head.unitsPerEm,
          f'{name}: the line is {hhea.ascent - hhea.descent} units, under 1.2 UPM')
    check(os2.usWinAscent >= head.yMax and os2.usWinDescent >= -head.yMin,
          f'{name}: win metrics {os2.usWinAscent}/{os2.usWinDescent} clip the ink {head.yMax}/{head.yMin}')
    family_lines.add(line)
check(len(family_lines) == 1, f'the weights do not share one line: {sorted(family_lines)}')

print(f'{"FAIL" if failures else "PASS"}: layout contracts ({len(failures)} failures)')
for message in failures:
    print('  -', message)
sys.exit(1 if failures else 0)
