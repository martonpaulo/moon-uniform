#!/usr/bin/env python3
"""Printable specimen sheets for tactile testing, in the Bold weight (thickest stroke).

Every requested cell size gets the complete repertoire: sections continue onto further pages
instead of being dropped, and no row is drawn outside the printable area (review F05). Each page
carries the font version, the cell size and a calibration ruler, so a reader can verify that the
sheet was printed at 100 % before judging any dimension.

Usage: specimen.py [--font F] [--sizes 8,12,16,20] [--out specimen.svg]  -> SVG + PDF + PNG per page
"""
import argparse, os, sys, subprocess
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
MM = 72 / 25.4                      # PostScript points per millimetre
A4 = (210 * MM, 297 * MM)
MARGIN = 15 * MM
FOOTER = 12 * MM                    # reserved for the ruler and the caption

SPELLED = {"liga": False, "clig": False, "calt": False}
ROWS = [
    ("Letters A-M", "A B C D E F G H I J K L M", SPELLED),
    ("Letters N-Z", "N O P Q R S T U V W X Y Z", SPELLED),
    ("and, the, CH, WH, numeral sign", "& > % $ #", {}),
    ("Digits (numeral sign + A-J)", "1 2 3 4 5 6 7 8 9 0", {}),
    ("Punctuation , . : ' ! ? - ( ) +", ", . : ' ! ? - ( ) +", {}),
    ("Suffixes -ing -ment -tion -ness", "king payment nation kindness", {}),
    ("Suffixes -ound -ence -ful -ity", "sound silence careful city", {}),
    ("Word signs", "but can do from go have know like", {}),
    ("Abbreviations", "about after could good little would", {}),
    ("Text (Grade 2)", "the thing that counts is heather", {}),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--font', default=os.path.join(ROOT, 'fonts', 'otf', 'MoonUniform-Bold.otf'))
    ap.add_argument('--sizes', default='8,12,16,20', help='cell sizes in mm')
    ap.add_argument('--out', default=os.path.join(ROOT, 'build', 'specimen.svg'))
    a = ap.parse_args()
    font = TTFont(a.font); upm = font['head'].unitsPerEm; glyphs = font.getGlyphSet()
    version = next((r.toUnicode() for r in font['name'].names if r.nameID == 5), 'unknown')
    hbfont = hb.Font(hb.Face(hb.Blob.from_file_path(a.font)))

    def shaped(text, feats):
        buf = hb.Buffer(); buf.add_str(text); buf.guess_segment_properties(); buf.language = 'en'
        hb.shape(hbfont, buf, feats)
        return [(font.getGlyphName(i.codepoint), p.x_advance)
                for i, p in zip(buf.glyph_infos, buf.glyph_positions) if p.x_advance]

    outputs = []
    base_path = a.out[:-4]
    for cell_mm in [float(v) for v in a.sizes.split(',')]:
        cell = cell_mm * MM
        scale = cell / upm
        pages, parts, y = [], [], 0.0

        def start_page():
            nonlocal parts, y
            parts = ['<rect width="100%" height="100%" fill="white"/>']
            y = MARGIN + 4 * MM

        def finish_page():
            page_no = len(pages) + 1
            footer_y = A4[1] - MARGIN + 4 * MM
            # 50 mm calibration ruler with 10 mm ticks: if it does not measure 50 mm, the print scaled.
            ruler_x, ruler_y = MARGIN, footer_y - 6 * MM
            parts.append(f'<line x1="{ruler_x}" y1="{ruler_y}" x2="{ruler_x + 50 * MM}" y2="{ruler_y}" stroke="black" stroke-width="1"/>')
            for tick in range(6):
                tx = ruler_x + tick * 10 * MM
                parts.append(f'<line x1="{tx}" y1="{ruler_y - 2 * MM}" x2="{tx}" y2="{ruler_y}" stroke="black" stroke-width="1"/>')
            parts.append(f'<text x="{ruler_x + 52 * MM}" y="{ruler_y}" font-family="Helvetica" font-size="8">50 mm calibration ruler — measure before use</text>')
            parts.append(f'<text x="{MARGIN}" y="{footer_y}" font-family="Helvetica" font-size="8">'
                         f'Moon Uniform Bold {version} — tactile specimen, cell {cell_mm:g} mm — page {page_no}. '
                         f'Print at 100 % on swell (microcapsule) paper or emboss; do not scale.</text>')
            pages.append(''.join(parts))

        start_page()
        for label, text, feats in ROWS:
            row = shaped(text, feats)
            # lay the row out first, so a section that does not fit moves to the next page whole
            lines, line, used = [], [], 0.0
            usable = A4[0] - 2 * MARGIN
            for name, advance in row:
                w = advance * scale
                if used + w > usable and line:
                    lines.append(line); line, used = [], 0.0
                line.append((name, w)); used += w
            if line:
                lines.append(line)
            needed = 4 * MM + len(lines) * cell * 1.25
            if y + needed > A4[1] - MARGIN - FOOTER:
                finish_page(); start_page()
            parts.append(f'<text x="{MARGIN}" y="{y:.1f}" font-family="Helvetica" font-size="8" fill="#555">{label}</text>')
            y += cell * 0.95
            for line in lines:
                x = MARGIN
                for name, w in line:
                    pen = SVGPathPen(glyphs); glyphs[name].draw(pen); d = pen.getCommands()
                    if d:
                        parts.append(f'<path transform="translate({x:.1f},{y:.1f}) scale({scale},{-scale})" d="{d}" fill="black"/>')
                    x += w
                y += cell * 1.25
            y += cell * 0.35
        finish_page()

        os.makedirs(os.path.dirname(base_path) or '.', exist_ok=True)   # build/ is gitignored
        for index, body in enumerate(pages, start=1):
            path = f'{base_path}-{cell_mm:g}mm-p{index}.svg'
            open(path, 'w').write(
                f'<svg xmlns="http://www.w3.org/2000/svg" width="{A4[0]:.1f}pt" height="{A4[1]:.1f}pt" '
                f'viewBox="0 0 {A4[0]:.1f} {A4[1]:.1f}">{body}</svg>')
            outputs.append(path)
            for fmt in ('pdf', 'png'):
                try:
                    subprocess.run(['rsvg-convert', '-f', fmt, '-o', f'{path[:-4]}.{fmt}', path], check=True)
                except (OSError, subprocess.CalledProcessError):
                    pass
    print('wrote', len(outputs), 'pages:', ', '.join(os.path.basename(p) for p in outputs))


if __name__ == '__main__':
    main()
