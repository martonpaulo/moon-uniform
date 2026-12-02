#!/usr/bin/env python3
"""Draws an SVG of Moon outlines into a PNG that steps no curve on a 1x screen (#81).

An SVG path in the page is drawn by the browser's vector rasteriser, which on the owner's 1x monitor
(3440 x 1440, about 110 ppi) steps every curve and diagonal; live webfont text beside it is smooth.
Two surfaces cannot be live text: the boustrophedon page figure, whose reverse lines use guide
glyphs with no code point, and the browser check's reference rows, which must not depend on the
browser. They are drawn here instead, the way the owner chose by eye on that monitor among five
renderings of the same signs at 32 px:

- rendered by rsvg-convert at SUPERSAMPLE times the final size, then reduced with Pillow's Lanczos
  filter, so every edge pixel is a filtered average rather than one rasteriser's coverage guess;
- with the outline thickened by a stroke of STROKE_PX device pixels at the final size, as a font
  rasteriser darkens stems. 18 font units at a 32 px line is 0.576 px; the stroke is kept at that
  many device pixels at every output size, never at that many font units.

The marks are a single colour, so the PNG is a palette of that colour at OPACITIES even opacities:
the alpha channel alone, which sits on any background. 32 steps of 8 in 255 are below what an edge
pixel shows, and against all 256 they halve the file (the boustrophedon figure at its widest 1x
size: 126 kB at 256, 67 kB at 32, 58 kB at 16).
"""
import io, os, subprocess
from PIL import Image

SUPERSAMPLE = 4
STROKE_PX = 18 * 32 / 1000     # the owner's pick: 18 units of a 1000-unit cell drawn 32 px tall
OPACITIES = 32
SOLID = 255                    # an 8-bit channel's full opacity


def render(svg, width, height, units_per_px, colour, path):
    """Writes `svg` as a width x height PNG at `path`.

    `svg` is a whole SVG document whose marks are black, with `{stroke}` where the root element's
    stroke width goes; `units_per_px` is how many of the marks' own user units one pixel of the
    final image spans, so the stroke comes out at STROKE_PX device pixels whatever the size.
    `colour` is the ink, as #rrggbb.
    """
    source = svg.replace('{stroke}', f'{STROKE_PX * units_per_px:.4f}')
    try:
        big = subprocess.run(
            ['rsvg-convert', '-w', str(width * SUPERSAMPLE), '-h', str(height * SUPERSAMPLE)],
            input=source.encode('utf-8'), capture_output=True, check=True).stdout
    except FileNotFoundError:
        raise SystemExit('raster: rsvg-convert is not installed (librsvg2-bin; brew install librsvg)')
    alpha = Image.open(io.BytesIO(big)).getchannel('A')
    alpha = alpha.resize((width, height), Image.Resampling.LANCZOS)
    ink = bytes.fromhex(colour.lstrip('#'))
    # Palette entry n is the ink at the nth of OPACITIES even steps from clear to solid.
    step = SOLID / (OPACITIES - 1)
    image = alpha.point([round(v / step) for v in range(SOLID + 1)])
    image = Image.frombytes('P', image.size, image.tobytes())
    image.putpalette(ink * OPACITIES)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    image.save(path, optimize=True,
               transparency=bytes(round(n * step) for n in range(OPACITIES)))
