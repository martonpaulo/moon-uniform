#!/usr/bin/env python3
"""The two pictures of the font that are not specimens on the site.

Everything here is drawn from Moon Uniform's own outlines, shaped with HarfBuzz, so the picture is
the font rather than a drawing of it. The background is opaque and light, because a transparent PNG
with dark strokes disappears in a dark-themed README and behind a social preview.

  banner        docs/figures/banner.png, for the README: the name over the alphabet.
  social card   web/static/images/social-card.png, at the 1200x630 every social and search preview
                crops from. It is committed because it has to be fetchable at a URL before anyone
                has run a build.

Usage: banner.py                    writes both
       banner.py [font.otf] [out.png]   writes only the banner, to that path
"""
import os
import subprocess
import sys

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, 'sources'))
import metadata  # noqa: E402

FONT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'fonts', 'otf', 'MoonUniform-Bold.otf')
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(ROOT, 'docs', 'figures', 'banner.png')

UPM = 1000
INK = '#1C5A49'        # the project's green, the same one the README badges use
PAPER = '#F5F3EE'
LABEL = '#6B7C74'
WIDTH = 1600


def shape(text, features):
    """Glyph names and pen positions for one line, with the font's real features applied."""
    with open(FONT, 'rb') as fh:
        face = hb.Face(fh.read())
    font = hb.Font(face)
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    buf.language = 'en'
    hb.shape(font, buf, features)
    order = TTFont(FONT).getGlyphOrder()
    x = 0
    out = []
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        out.append((order[info.codepoint], x + pos.x_offset, pos.y_offset))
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


def render(parts, width, height, png_path):
    """Writes the SVG beside the PNG, and rasterises it at its natural size."""
    svg_path = os.path.splitext(png_path)[0] + '.svg'
    os.makedirs(os.path.dirname(png_path), exist_ok=True)
    with open(svg_path, 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(parts))
    subprocess.run(['rsvg-convert', '-w', str(width), '-h', str(height), '-o', png_path, svg_path],
                   check=True)
    print(f'wrote {os.path.relpath(png_path, ROOT)} and {os.path.relpath(svg_path, ROOT)}')


def social_card(glyphs, path):
    """The picture a link to this site shows when it is shared.

    1200 x 630 is what every service crops to, and the safe area is the middle: a name near the
    edges is the first thing a thumbnail loses. The card says what the site is in words as well as
    in Moon, because a preview is often the only thing a person reads before deciding to click.
    """
    width, height = 1200, 630
    name_placed, name_width = shape(metadata.FAMILY.upper(), {})
    plain = {'liga': False, 'clig': False, 'calt': False}
    abc_placed, abc_width = shape('ABCDEFGHIJKLMNOPQRSTUVWXYZ', plain)

    pad = 110
    name_size = min(190, (width - 2 * pad) / name_width * UPM)
    abc_size = min(58, (width - 2 * pad) / abc_width * UPM)
    name_w = name_width * name_size / UPM
    abc_w = abc_width * abc_size / UPM

    y_name = 300
    y_abc = 420

    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
             f'viewBox="0 0 {width} {height}">',
             f'<rect width="{width}" height="{height}" fill="{PAPER}"/>',
             f'<rect x="0" y="0" width="{width}" height="10" fill="{INK}"/>']
    parts += paths(glyphs, name_placed, name_size, (width - name_w) / 2, y_name)
    parts += paths(glyphs, abc_placed, abc_size, (width - abc_w) / 2, y_abc)
    parts.append(f'<text x="{width / 2:.0f}" y="150" text-anchor="middle" '
                 f'font-family="Helvetica, Arial, sans-serif" font-size="34" font-weight="700" '
                 f'fill="{INK}">Moon Uniform</text>')
    parts.append(f'<text x="{width / 2:.0f}" y="200" text-anchor="middle" '
                 f'font-family="Helvetica, Arial, sans-serif" font-size="26" fill="{LABEL}">'
                 f'A free font for Moon type, the raised alphabet read by touch</text>')
    parts.append(f'<text x="{width / 2:.0f}" y="{height - 70}" text-anchor="middle" '
                 f'font-family="Helvetica, Arial, sans-serif" font-size="22" fill="{LABEL}" '
                 f'letter-spacing="5">MOON UNIFORM &#183; A&#8211;Z</text>')
    parts.append('</svg>')
    render(parts, width, height, path)


def main():
    glyphs = TTFont(FONT).getGlyphSet()

    # The name, set the way the font sets it: default features, English.
    name_placed, name_width = shape(metadata.FAMILY.upper(), {})
    # The alphabet, with every lexical feature off, so it is 26 letters and not a contraction.
    plain = {'liga': False, 'clig': False, 'calt': False}
    abc_placed, abc_width = shape('ABCDEFGHIJKLMNOPQRSTUVWXYZ', plain)

    pad = 90
    name_size = min(150, (WIDTH - 2 * pad) / name_width * UPM)
    abc_size = min(74, (WIDTH - 2 * pad) / abc_width * UPM)
    name_w = name_width * name_size / UPM
    abc_w = abc_width * abc_size / UPM

    y_name = pad + name_size * 0.72
    y_abc = y_name + name_size * 0.62 + abc_size * 0.80
    height = int(y_abc + abc_size * 0.35 + pad)

    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{height}" '
             f'viewBox="0 0 {WIDTH} {height}">',
             f'<rect width="{WIDTH}" height="{height}" fill="{PAPER}"/>']
    parts += paths(glyphs, name_placed, name_size, (WIDTH - name_w) / 2, y_name)
    parts += paths(glyphs, abc_placed, abc_size, (WIDTH - abc_w) / 2, y_abc)
    parts.append(f'<text x="{WIDTH / 2:.0f}" y="{height - pad * 0.45:.0f}" text-anchor="middle" '
                 f'font-family="Helvetica, Arial, sans-serif" font-size="26" fill="{LABEL}" '
                 f'letter-spacing="6">MOON UNIFORM &#183; A&#8211;Z</text>')
    parts.append('</svg>')

    render(parts, WIDTH, height, OUT)

    # Only when writing to the default place: a caller that asked for one banner gets one banner.
    if len(sys.argv) <= 2:
        social_card(glyphs, os.path.join(ROOT, 'web', 'static', 'images', 'social-card.png'))


if __name__ == '__main__':
    main()
