#!/usr/bin/env python3
"""Draws the favicon from the font, so the mark and the typeface can never drift apart.

The mark is the Moon M, which is what "Moon Uniform" starts with and one of the signs a reader
learns first. Three things decide how it is drawn:

* No background. A favicon sits on whatever colour the browser puts behind a tab, and a plate of
  one colour is wrong on half of them.
* The sign therefore has to be visible on both a light and a dark chrome, so the SVG carries its own
  `prefers-color-scheme` rule. A browser too old to read that gets the dark ink, which is what the
  older browsers show on their light tab strips anyway.
* It fills the canvas. At sixteen pixels there is no room for a margin.

Usage: make_favicon.py [output.svg]
"""
import os
import sys

from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

GLYPH = 'moonM'
SOURCE = os.path.join(ROOT, 'fonts', 'otf', 'MoonUniform-Bold.otf')
CANVAS = 100          # the viewBox, square
MARGIN = 8            # inside it, in the same units

INK_LIGHT = '#17130d'   # on a light tab strip
INK_DARK = '#f7f1e4'    # on a dark one


def glyph_bounds(glyphset, name):
    """The drawn extent of one glyph, in font units."""
    pen = DecomposingRecordingPen(glyphset)
    glyphset[name].draw(pen)
    points = [point for _, arguments in pen.value for point in arguments if isinstance(point, tuple)]
    xs = [x for x, _ in points]
    ys = [y for _, y in points]
    return min(xs), min(ys), max(xs), max(ys)


def build(out_path):
    font = TTFont(SOURCE)
    glyphset = font.getGlyphSet()
    x0, y0, x1, y1 = glyph_bounds(glyphset, GLYPH)

    # Fit the drawn extent into the canvas, and flip: font space runs up, SVG space runs down.
    room = CANVAS - MARGIN * 2
    scale = room / max(x1 - x0, y1 - y0)
    offset_x = MARGIN + (room - (x1 - x0) * scale) / 2 - x0 * scale
    offset_y = MARGIN + (room - (y1 - y0) * scale) / 2 + y1 * scale

    # Two decimals is finer than any screen this will be drawn on, and keeps the file readable.
    pen = SVGPathPen(glyphset, ntos=lambda value: f'{value:.2f}'.rstrip('0').rstrip('.'))
    glyphset[GLYPH].draw(TransformPen(pen, (scale, 0, 0, -scale, offset_x, offset_y)))

    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {CANVAS} {CANVAS}">'
        f'<style>'
        f'path{{fill:{INK_LIGHT}}}'
        f'@media(prefers-color-scheme:dark){{path{{fill:{INK_DARK}}}}}'
        f'</style>'
        f'<path d="{pen.getCommands()}"/>'
        f'</svg>\n'
    )
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(svg)
    print(f'wrote {out_path} ({len(svg)} bytes)')


if __name__ == '__main__':
    build(sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'web', 'favicon.svg'))
