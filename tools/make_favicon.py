#!/usr/bin/env python3
"""Draws the favicon from the font, so the mark and the typeface can never drift apart.

The mark is the Moon D, a half circle that also reads as a crescent moon: one sign that names the
project and shows the script (owner's choice, 2026-12-02, #89). Three things decide how it is drawn:

* It carries its own ground. The first version was transparent, with a `prefers-color-scheme` rule
  to swap the ink, and that fails: a browser may resolve that query against the page, against the
  system, or not at all, and several surfaces — the bookmark bar, the address bar, a history list —
  composite an icon onto a plate of their own choosing. Tested against a light strip, a dark strip,
  mid grey and a coloured tab, only a self-contained tile is right on all four. So this is a piece
  of type: the sign in paper, pressed into a block of the site's accent green.
* It fills the tile, and it is drawn heavier than the Bold weight it comes from. A tab is sixteen
  pixels across, and a line that is right at reading size disappears at that one, so the mark is
  thickened the way a rasteriser thickens a stem, and for the same reason.
* Its corner radius is the site's own, so the tile belongs to the same drawing as the page.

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
sys.path.insert(0, os.path.join(ROOT, 'sources'))
from build_moon import font_path  # noqa: E402

GLYPH = 'moonD'
SOURCE = font_path('Bold')
CANVAS = 100          # the viewBox, square
MARGIN = 20           # inside the tile, in the same units
WEIGHT = 7            # added to the stroke, in the same units
RADIUS = 22           # the tile's corner, matching the site's own

INK = '#1c5a49'       # the block: the site's --accent
PAPER = '#fbf7ef'     # the sign pressed into it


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

    # The stroke rides on the outline, so half of it lands outside: the mark grows by WEIGHT in
    # total, and the round join keeps the corner the shape the letter has.
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {CANVAS} {CANVAS}">'
        f'<rect width="{CANVAS}" height="{CANVAS}" rx="{RADIUS}" fill="{INK}"/>'
        f'<path d="{pen.getCommands()}" fill="{PAPER}" stroke="{PAPER}" '
        f'stroke-width="{WEIGHT}" stroke-linejoin="round"/>'
        f'</svg>\n'
    )
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(svg)
    print(f'wrote {out_path} ({len(svg)} bytes)')


if __name__ == '__main__':
    build(sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'site', 'favicon.svg'))
