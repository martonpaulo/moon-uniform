#!/usr/bin/env python3
"""Typesets Moon text the historical way: boustrophedon lines with guide brackets.

Line 1 runs left to right, line 2 right to left, and a guide bracket at each line end leads the
finger to the next line, as on the 1927 page. Glyphs are never mirrored.

The unit of reversal is the Moon **cell**, not the OpenType glyph. A composite glyph such as
`about` (A+B) or `five.num` (numeral sign + E) carries several cells inside one outline, so
reversing the glyph list alone would leave those cells in reading order while the finger travels the
other way (review F04). Every glyph is therefore expanded into its component cells before a reverse
line is laid out, and each cell is drawn from its own single-cell glyph.

Reverse lines are also aligned to the edge the finger comes from, so a short line still starts under
the guide bracket that leads into it.

Usage: boustrophedon.py [--font F] [--cells N] [--ltr] [--features calt=0,...] [--out page.svg] [text file]
Output: SVG (and a PNG next to it when rsvg-convert is available).
"""
import argparse, os, sys, subprocess
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, 'sources'))
import build_moon as bm   # noqa: E402  (path set above)


def cell_glyphs(name, advance, upm):
    """The single-cell glyph names a shaped glyph occupies, left to right."""
    cells = max(1, round(advance / upm))
    if cells == 1:
        return [name]
    parts = bm.COMPOSITES.get(name)
    if parts and len(parts) == cells:
        return list(parts)
    return [name] + ['space'] * (cells - 1)   # unknown composite: keep its width, draw it once


def parse_features(text):
    feats = {}
    for item in filter(None, (text or '').split(',')):
        k, _, v = item.partition('=')
        feats[k] = v.strip() not in ('0', 'off', 'false')
    return feats


def shape_cells(hbfont, font, text, feats, upm, lang='en'):
    """Shape the text and return one entry per Moon cell: (glyph name, is_space)."""
    buf = hb.Buffer(); buf.add_str(text); buf.guess_segment_properties(); buf.language = lang
    hb.shape(hbfont, buf, feats)
    out = []
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        name = font.getGlyphName(info.codepoint)
        if pos.x_advance == 0:          # ignorable glyph: no cell at all
            continue
        for cell in cell_glyphs(name, pos.x_advance, upm):
            out.append((cell, cell == 'space'))
    return out


def wrap(cells, width):
    """Greedy line breaking on spaces; a word never splits across lines."""
    words, current = [], []
    for name, is_space in cells:
        if is_space:
            if current:
                words.append(current); current = []
        else:
            current.append(name)
    if current:
        words.append(current)
    lines, line = [], []
    for word in words:
        need = len(word) + (1 if line else 0)
        if line and len(line) + need > width:
            lines.append(line); line = []
            need = len(word)
        if line:
            line.append('space')
        line.extend(word)
    if line:
        lines.append(line)
    return lines


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('textfile', nargs='?')
    ap.add_argument('--font', default=os.path.join(ROOT, 'fonts', 'otf', 'MoonUniform-Regular.otf'))
    ap.add_argument('--cells', type=int, default=30, help='cells per line')
    ap.add_argument('--ltr', action='store_true', help='every line left to right (modern RNIB layout)')
    ap.add_argument('--features', default='', help="e.g. calt=0 for the 1927 level")
    ap.add_argument('--lang', default='en')
    ap.add_argument('--cell', type=float, default=24, help='cell size in px')
    ap.add_argument('--out', default=os.path.join(ROOT, 'build', 'boustrophedon.svg'))
    a = ap.parse_args()
    text = open(a.textfile, encoding='utf-8').read() if a.textfile else sys.stdin.read()
    text = ' '.join(l.strip() for l in text.splitlines() if l.strip() and not l.startswith('#'))

    font = TTFont(a.font); upm = font['head'].unitsPerEm; glyphs = font.getGlyphSet()
    hbfont = hb.Font(hb.Face(hb.Blob.from_file_path(a.font)))
    lines = wrap(shape_cells(hbfont, font, text, parse_features(a.features), upm, a.lang), a.cells)

    scale = a.cell / upm
    margin = a.cell
    line_height = a.cell * 1.6
    width = (a.cells + 2) * a.cell + 2 * margin
    height = len(lines) * line_height + 2 * margin
    parts = ['<rect width="100%" height="100%" fill="white"/>']

    def put(name, x, base):
        pen = SVGPathPen(glyphs); glyphs[name].draw(pen); d = pen.getCommands()
        if d:
            parts.append(f'<path transform="translate({x:.1f},{base:.1f}) scale({scale},{-scale})" d="{d}" fill="black"/>')

    text_left = margin + a.cell                    # one cell reserved on each side for the brackets
    text_right = margin + (a.cells + 1) * a.cell
    for i, line in enumerate(lines):
        base = margin + (i + 1) * line_height - a.cell * 0.4
        reverse = (not a.ltr) and (i % 2 == 1)
        cells = list(reversed(line)) if reverse else line
        # A reverse line is read from the right, so it starts at the right edge even when short.
        x = (text_right - len(cells) * a.cell) if reverse else text_left
        for name in cells:
            put(name, x, base); x += a.cell
        if not a.ltr and i < len(lines) - 1:
            if reverse:      # this line ended on the left; the next one starts on the left
                put('moonGuideBottomLeft', margin, base)
                put('moonGuideTopLeft', margin, base + line_height)
            else:            # this line ended on the right; the next one starts on the right
                put('moonGuideBottomRight', text_right, base)
                put('moonGuideTopRight', text_right, base + line_height)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width:.0f}" height="{height:.0f}" '
           f'viewBox="0 0 {width:.0f} {height:.0f}">' + ''.join(parts) + '</svg>')
    os.makedirs(os.path.dirname(a.out) or '.', exist_ok=True)   # build/ is gitignored: a clean checkout has none
    open(a.out, 'w').write(svg)
    print('wrote', a.out, f'({len(lines)} lines)')
    png = a.out[:-4] + '.png'
    try:
        subprocess.run(['rsvg-convert', '-o', png, a.out], check=True); print('wrote', png)
    except (OSError, subprocess.CalledProcessError):
        pass


if __name__ == '__main__':
    main()
