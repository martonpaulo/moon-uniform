#!/usr/bin/env python3
"""The README picture of the font: the name over the alphabet.

Everything here is drawn from Moon Uniform's own outlines, shaped with HarfBuzz, so the picture is
the font rather than a drawing of it. The background is opaque and light, because a transparent PNG
with dark strokes disappears in a dark-themed README and behind a social preview.

  banner        docs/figures/banner.png, for the README.

The social card is design/social-card/social-card.html, rendered by `make social-card`.

Usage: banner.py [font.otf] [out.png]
"""
import os
import subprocess
import sys

from fontTools.pens.svgPathPen import SVGPathPen

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, 'sources'))
import metadata  # noqa: E402
from build_moon import UPM, font_path  # noqa: E402
from shaping import open_font, shape as shape_glyphs  # noqa: E402

FONT = sys.argv[1] if len(sys.argv) > 1 else font_path('Bold')
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(ROOT, 'docs', 'figures', 'banner.png')

INK = '#1C5A49'        # the project's green, the same one the README badges use
PAPER = '#F5F3EE'
LABEL = '#6B7C74'
WIDTH = 1600


def shape(font, hbfont, text, features):
    """Glyph names and pen positions for one line, with the font's real features applied."""
    x = 0
    out = []
    for name, pos in shape_glyphs(font, hbfont, text, 'en', features):
        out.append((name, x + pos.x_offset, pos.y_offset))
        x += pos.x_advance
    return out, x


def paths(glyphs, placed, size, x0, y0):
    """SVG paths for one shaped line, scaled to `size` units per em and placed at (x0, y0)."""
    k = size / UPM
    parts = []
    for name, x, y in placed:
        pen = SVGPathPen(glyphs)
        glyphs[name].draw(pen)
        d = pen.getCommands()
        if not d:
            continue
        parts.append(f'<g transform="translate({x0 + x * k:.2f} {y0 - y * k:.2f}) scale({k:.5f} {-k:.5f})">'
                     f'<path d="{d}" fill="{INK}"/></g>')
    return parts


def svg_open(width, height):
    """The opening tag of an SVG document of width x height pixels."""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
            f'viewBox="0 0 {width} {height}">')


def render(parts, width, height, png_path):
    """Writes the SVG beside the PNG, and rasterises it at its natural size."""
    svg_path = os.path.splitext(png_path)[0] + '.svg'
    os.makedirs(os.path.dirname(png_path), exist_ok=True)
    with open(svg_path, 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(parts))
    subprocess.run(['rsvg-convert', '-w', str(width), '-h', str(height), '-o', png_path, svg_path],
                   check=True)
    print(f'wrote {os.path.relpath(png_path, ROOT)} and {os.path.relpath(svg_path, ROOT)}')



def main():
    font, hbfont = open_font(FONT)
    glyphs = font.getGlyphSet()

    # The name, set the way the font sets it: default features, English.
    name_placed, name_width = shape(font, hbfont, metadata.FAMILY.upper(), {})
    # The alphabet, with every lexical feature off, so it is 26 letters and not a contraction.
    plain = {'liga': False, 'clig': False, 'calt': False}
    abc_placed, abc_width = shape(font, hbfont, 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', plain)

    pad = 90
    name_size = min(150, (WIDTH - 2 * pad) / name_width * UPM)
    abc_size = min(74, (WIDTH - 2 * pad) / abc_width * UPM)
    name_w = name_width * name_size / UPM
    abc_w = abc_width * abc_size / UPM

    y_name = pad + name_size * 0.72
    y_abc = y_name + name_size * 0.62 + abc_size * 0.80
    height = int(y_abc + abc_size * 0.35 + pad)

    parts = [svg_open(WIDTH, height),
             f'<rect width="{WIDTH}" height="{height}" fill="{PAPER}"/>']
    parts += paths(glyphs, name_placed, name_size, (WIDTH - name_w) / 2, y_name)
    parts += paths(glyphs, abc_placed, abc_size, (WIDTH - abc_w) / 2, y_abc)
    parts.append(f'<text x="{WIDTH / 2:.0f}" y="{height - pad * 0.45:.0f}" text-anchor="middle" '
                 f'font-family="Helvetica, Arial, sans-serif" font-size="26" fill="{LABEL}" '
                 f'letter-spacing="6">MOON UNIFORM &#183; A&#8211;Z</text>')
    parts.append('</svg>')

    render(parts, WIDTH, height, OUT)


if __name__ == '__main__':
    main()
