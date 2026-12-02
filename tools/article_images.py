#!/usr/bin/env python3
"""The pictures of the Google Fonts article and request, drawn from the fonts in fonts/ (#54).

Every Moon sign is the font's own outline, shaped with HarfBuzz as an application would shape it.
The Latin labels are plain text in the system's sans-serif. The pictures are rendered by
rsvg-convert, as the README banner is, and are this project's own work under CC BY-SA 4.0
(documentation/article/image-license.txt).

  documentation/article/alphabet.png   the 26 Moon signs, each with its Latin letter below
  documentation/article/weights.png    the same words in Light, Regular and Bold
  documentation/article/short-forms.png
                                       one phrase letter by letter, then with the short forms
  documentation/request-image.png      the picture for the google/fonts request

Usage: article_images.py   (run `make build` first)
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, 'sources'))
sys.path.insert(0, HERE)
import metadata  # noqa: E402
from banner import INK, PAPER, LABEL, paths, shape, svg_open  # noqa: E402
from build_moon import UPM, Y1, font_path  # noqa: E402
from shaping import open_font  # noqa: E402

ARTICLE = os.path.join(ROOT, 'documentation', 'article')
REQUEST = os.path.join(ROOT, 'documentation', 'request-image.png')
# Google Fonts asks for article images at least 1000 px wide and at most 2048 x 1024 (gf-guide,
# article.html); 2000 leaves the browser room to scale down for a narrow screen.
WIDTH = 2000
PAD = 100
SANS = 'Helvetica, Arial, sans-serif'
ALPHABET = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
# Every lexical feature off: one sign per letter, no short form.
PLAIN = {'liga': False, 'clig': False, 'calt': False}
WEIGHT_TEXT = 'MOON TYPE'
# The phrase the site's specimen cards compare, short enough to read at article size.
PHRASE = 'the thing'


def fit(width, largest):
    """The size, in pixels per em, that sets a line `width` font units wide across the page."""
    return min(largest, (WIDTH - 2 * PAD) / width * UPM)


def text(x, y, value, size, colour=LABEL, anchor='middle', spacing=0):
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-family="{SANS}" '
            f'font-size="{size}" fill="{colour}" letter-spacing="{spacing}">{value}</text>')


def page(height, parts):
    return '\n'.join([svg_open(WIDTH, height),
                      f'<rect width="{WIDTH}" height="{height}" fill="{PAPER}"/>', *parts, '</svg>'])


def write(svg, height, out):
    os.makedirs(os.path.dirname(out), exist_ok=True)
    subprocess.run(['rsvg-convert', '-w', str(WIDTH), '-h', str(height), '-o', out],
                   input=svg.encode('utf-8'), check=True)
    print('wrote', os.path.relpath(out, ROOT))


# Sizes in pixels, and distances as fractions of the Moon size (pixels per em) they follow.
ALPHABET_LAYOUT = dict(columns=13, sign=130, request_sign=110, letter=44, letter_gap=1.25, row=1.75)
WEIGHT_LAYOUT = dict(sign=170, label=34, label_drop=0.45, indent=330, row=1.3)
SHORT_FORM_LAYOUT = dict(sign=150, phrase=52, phrase_y=0.9, top=1.6, label=30, label_gap=60, row=1.35)
REQUEST_LAYOUT = dict(sign=190, name=40, name_gap=1.15, alphabet_gap=1.45)
TRACKING = dict(label=4, name=10)      # letter spacing of the Latin labels
FOOT = dict(short=0.2, tall=0.4)       # the space under the last row, as a fraction of PAD
SIGN_TOP = Y1 / UPM                    # a Moon sign's body ends at the cap height, 700 of 1000


def alphabet_rows(font, hbfont, top, cell=ALPHABET_LAYOUT['sign']):
    """The alphabet in rows, each sign above its Latin letter; returns the parts and the bottom."""
    columns = ALPHABET_LAYOUT['columns']
    glyphs = font.getGlyphSet()
    parts = []
    pitch = (WIDTH - 2 * PAD) / columns
    rows = [ALPHABET[i:i + columns] for i in range(0, len(ALPHABET), columns)]
    y = top
    for row in rows:
        for i, letter in enumerate(row):
            placed, width = shape(font, hbfont, letter, PLAIN)
            centre = PAD + pitch * (i + 1 / 2)
            parts += paths(glyphs, placed, cell, centre - width * cell / UPM / 2, y + cell * SIGN_TOP)
            parts.append(text(centre, y + cell * ALPHABET_LAYOUT['letter_gap'], letter,
                              ALPHABET_LAYOUT['letter'], INK))
        y += cell * ALPHABET_LAYOUT['row']
    return parts, y


def alphabet(font, hbfont):
    parts, bottom = alphabet_rows(font, hbfont, PAD)
    height = int(bottom + PAD * FOOT['tall'])
    return page(height, parts), height


def weights():
    parts = []
    size = WEIGHT_LAYOUT['sign']
    y = PAD
    for style in metadata.STYLES:
        font, hbfont = open_font(font_path(style))
        placed, width = shape(font, hbfont, WEIGHT_TEXT, PLAIN)
        parts.append(text(PAD, y + size * WEIGHT_LAYOUT['label_drop'], style.upper(), WEIGHT_LAYOUT['label'],
                          LABEL, 'start', TRACKING['label']))
        parts += paths(font.getGlyphSet(), placed, size, PAD + WEIGHT_LAYOUT['indent'], y + size * SIGN_TOP)
        y += size * WEIGHT_LAYOUT['row']
    height = int(y + PAD * FOOT['tall'])
    return page(height, parts), height


def short_forms(font, hbfont):
    glyphs = font.getGlyphSet()
    layout = SHORT_FORM_LAYOUT
    size = fit(shape(font, hbfont, PHRASE, PLAIN)[1], layout['sign'])
    parts = [text(WIDTH / 2, PAD * layout['phrase_y'], f'“{PHRASE}”', layout['phrase'], INK)]
    y = PAD * layout['top']
    for label, features in (('LETTER BY LETTER', PLAIN), ('WITH THE SHORT FORMS', {})):
        placed, width = shape(font, hbfont, PHRASE, features)
        cells = width // UPM
        parts.append(text(WIDTH / 2, y + layout['label'], f'{label} · {cells} CELLS', layout['label'], LABEL,
                          'middle', TRACKING['label']))
        parts += paths(glyphs, placed, size, (WIDTH - width * size / UPM) / 2,
                       y + layout['label_gap'] + size * SIGN_TOP)
        y += layout['label_gap'] + size * layout['row']
    height = int(y + PAD * FOOT['short'])
    return page(height, parts), height


def request(font, hbfont):
    """The family name set in Moon, its Latin name, and the alphabet with its letters."""
    glyphs = font.getGlyphSet()
    layout = REQUEST_LAYOUT
    placed, width = shape(font, hbfont, metadata.FAMILY.upper(), PLAIN)
    size = fit(width, layout['sign'])
    parts = paths(glyphs, placed, size, (WIDTH - width * size / UPM) / 2, PAD + size * SIGN_TOP)
    parts.append(text(WIDTH / 2, PAD + size * layout['name_gap'], metadata.FAMILY.upper(), layout['name'],
                      INK, 'middle', TRACKING['name']))
    rows, bottom = alphabet_rows(font, hbfont, PAD + size * layout['alphabet_gap'],
                                 cell=ALPHABET_LAYOUT['request_sign'])
    parts += rows
    height = int(bottom + PAD * FOOT['tall'])
    return page(height, parts), height



def main():
    font, hbfont = open_font(font_path('Regular'))
    for (svg, height), name in ((alphabet(font, hbfont), 'alphabet.png'), (weights(), 'weights.png'),
                                (short_forms(font, hbfont), 'short-forms.png')):
        write(svg, height, os.path.join(ARTICLE, name))
    svg, height = request(font, hbfont)
    write(svg, height, REQUEST)


if __name__ == '__main__':
    main()
