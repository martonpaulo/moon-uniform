#!/usr/bin/env python3
"""Shapes the reconstructed 1927 text with the font in "1927 style" (calt off: no word signs or
abbreviations, but digraphs, THE, AND and suffix signs on) and compares it word by word with
Everson's decoded transcription. Exit status 1 on any mismatch."""
import os, sys
import uharfbuzz as hb
from fontTools.ttLib import TTFont
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'sources'))
from tables import SUFFIXES

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FONT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'fonts', 'otf', 'MoonUniform-Regular.otf')
FEATURES = {"calt": False}

SYMBOL = {'moonThe': 'Þ', 'moonAnd': '&', 'moonCH': 'CH', 'moonWH': 'WH', 'moonComma': ',', 'moonFullStop': '.',
          'moonExclam': '!', 'moonQuestion': '?', 'moonApostrophe': "'", 'moonHyphen': '-', 'space': ' ',
          'moonColon': ':', 'moonNumSign': '#'}

def read(path):
    return ' '.join(l.strip() for l in open(path, encoding='utf-8') if l.strip() and not l.startswith('#'))

def to_symbols(names):
    out = []
    for n in names:
        if n in SYMBOL: out.append(SYMBOL[n])
        elif n.startswith('suf_'): out.append(':' + SUFFIXES[n[4:]].upper())
        elif n.startswith('moon') and len(n) == 5: out.append(n[4])
        elif n.endswith('.hy'): out.append(n[:-3].upper() + '-')
        else: out.append(f'<{n}>')
    return ''.join(out)

font = TTFont(FONT)
face = hb.Face(hb.Blob.from_file_path(FONT)); hbfont = hb.Font(face)
text = read(os.path.join(HERE, 'fixtures', 'moon_magazine_1927_p42.txt'))
expected = read(os.path.join(HERE, 'fixtures', 'expected_1927_p42.txt'))
buf = hb.Buffer(); buf.add_str(text); buf.guess_segment_properties(); buf.language = 'en'
hb.shape(hbfont, buf, FEATURES)
got = to_symbols([font.getGlyphName(i.codepoint) for i in buf.glyph_infos])
gw, ew = got.split(' '), expected.split(' ')
bad = [(i, e, g) for i, (e, g) in enumerate(zip(ew, gw)) if e != g]
print(f'words: {len(ew)} expected, {len(gw)} produced, {len(bad)} mismatches')
for i, e, g in bad:
    print(f'  #{i:3d} expected {e!r:20s} got {g!r}')
if len(gw) != len(ew): print('  word count differs')
sys.exit(1 if bad or len(gw) != len(ew) else 0)
