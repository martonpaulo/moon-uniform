#!/usr/bin/env python3
"""Proof sheet: shapes text with HarfBuzz (real OpenType features), prints the glyph names and renders a PNG.

Usage: proof.py [font.otf] [output.png]
"""
import sys, os, subprocess, html
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FONT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'fonts', 'otf', 'MoonUniform-Regular.otf')
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(ROOT, 'build', 'proof-features.png')

# (text, language, features, expected / note)
CASES = [
    ("GOD IS LOVE", "en", {}, "1877 chart"),
    ("the thing that counts is heather", "en", {}, "Everson p. 2: Þ Þ:G ÞAT COUNTS IS HEAÞER"),
    ("commenting knowledge knowing likeness", "en", {}, "Everson: COM:T:G, K-:G, L-:S (knowledge stays spelled out)"),
    ("1234 and 56, £5.67 and 0.5", "en", {}, "numeral sign on the first digit only; decimal = hyphen; pound = L + sign"),
    ("but can do every from go have just know like more not people", "en", {}, "one-letter word signs (RNIB)"),
    ("quite rather some that very was it you which child", "en", {}, "one-letter word signs (RNIB), with th/wh/ch"),
    ("about after again could good necessary little letter said should would your", "en", {}, "abbreviations (RNIB)"),
    ("singing payment nation kindness sound silence careful city", "en", {}, "suffixes :G :T :N :S :D :E :L :Y"),
    ("band handy sandy thin bathe whether chapel", "en", {}, "'and' inside a word does NOT contract; th/wh/ch do"),
    ("he said \"hello\" and left.", "en", {}, "opening / closing quotation marks = triangles"),
    ("the thing that counts round", "en", {"calt": False}, "1927 style (calt off): th, THE, AND and the four 1927 suffixes; no word signs"),
    ("the thing that counts", "en", {"calt": False, "clig": False}, "Grade 1 (calt + clig off): th, THE and AND only"),
    ("the thing that counts and 12", "en", {"calt": False, "clig": False, "liga": False}, "Grade 1/2 (liga + clig + calt off): everything spelled out, digits kept"),
    ("das ist ein singing test und", "de", {}, "lang=de: no English contractions (neither 'and' nor suffixes)"),
    # phase 2 -------------------------------------------------------------
    ("1234567890 and 0.5", "en", {"ss01": True}, "ss01 old-style digits (System 1): 0=O 1=I, 2-9 diagonals with a tick, no numeral sign"),
    ("1234567890", "en", {"ss02": True}, "ss02 StaffsMaths (System 3): one glyph per digit, marker dot top left"),
    ("1234567890", "en", {"ss07": True}, "ss07 Arabic figures (1880-1937): embossed line forms, numeral sign kept"),
    ("have 8 hats", "en", {"ss03": True}, "ss03 H as a ring (also in digit 8)"),
    ("FADER VÅR, SOM ÄRT I HIMLOM", "sv", {}, "Swedish (Everson): Å = A with stroke, Ä = :A via locl"),
    ("Ärger über Straße", "de", {}, "German (fakoo): ä ö ü ß = AE OE UE SS"),
    ("ΕΝ ΑΡΧΗ ΗΝ Ο ΛΟΓΟΣ", "el", {}, "Greek (Everson/1877): Η = E with stroke, Ο = H (small circle), Ω = O"),
    ("ОТЧЕ НАШЪ СУЩІЙ НА НЕБЕСАХЪ", "ru", {}, "Russian (Everson/1877): Ч = U with stroke, Н = the, Щ = W with stroke, Ъ = P"),
    ("ՀԱՅՐ ՄԵՐ ՈՐ ԵՐԿԻՆ ԵՍ", "hy", {}, "Armenian (Everson/1877): the 12 attested letters only"),
    ("ابانا الذي في السموات", "ar", {}, "Arabic (Everson/1877): visual RTL order in the buffer; historical Moon is LTR"),
    ("\U0001BEA0\U0001BEA1\U0001BEA2 \U0001BEBA \U0001BEBB \U0001BEBC\U0001BEA4 \U0001BED5 \U0001BEE5 \U0001BEC9\U0001BECA\U0001BECB\U0001BECC\U0001BECD", "en", {}, "layer 2: Everson's proposed code points (1BEA0..) in the cmap"),
    # phase 3 -------------------------------------------------------------
    ("he said \"hello\" and left.", "en", {"ss04": True}, "ss04: quotation marks as two high dots (Everson 1BEEA)"),
    ("a/b = c", "en", {}, "conjectured punctuation: solidus (four dots) and equals (three dots)"),
    ("⎛⎝ GOD IS LOVE ⎞⎠", "en", {}, "guide brackets (1BEFC-1BEFF) via U+239B/239D/239E/23A0"),
    ("\U0001BEF0 \U0001BEF1 \U0001BEF2 \U0001BEF3 \U0001BEF4 \U0001BEF5 \U0001BEF6 \U0001BEF7 \U0001BEF8 \U0001BEF9", "en", {}, "dotted letters for mathematics (1BEF0-1BEF9): A E G K L M N P S &"),
]

font = TTFont(FONT)
glyphset = font.getGlyphSet()
blob = hb.Blob.from_file_path(FONT); face = hb.Face(blob); hbfont = hb.Font(face)


def shape(text, lang, features):
    buf = hb.Buffer(); buf.add_str(text); buf.guess_segment_properties()
    buf.language = lang
    buf.script = {"el": "Grek", "ru": "Cyrl", "hy": "Armn", "ar": "Arab"}.get(lang, "Latn")
    hb.shape(hbfont, buf, features)
    names = [font.getGlyphName(i.codepoint) for i in buf.glyph_infos]
    advs = [p.x_advance for p in buf.glyph_positions]
    return names, advs


SCALE = 0.05     # font units -> px
LINE_H = 70
svg_parts = []
y = 10
width = 1400
for text, lang, feats, note in CASES:
    names, advs = shape(text, lang, feats)
    opts = ' ' + ' '.join(k + '=' + str(int(v)) for k, v in feats.items()) if feats else ''
    label = f"{html.escape(text)}   [{lang}{opts}]  - {html.escape(note)}"
    svg_parts.append(f'<text x="10" y="{y+14}" font-family="Helvetica, Arial" font-size="13" fill="#555">{label}</text>')
    svg_parts.append(f'<text x="10" y="{y+30}" font-family="Menlo, monospace" font-size="11" fill="#0a5">{html.escape(" ".join(names))}</text>')
    x = 10
    base = y + 36 + 700 * SCALE
    for n, adv in zip(names, advs):
        pen = SVGPathPen(glyphset)
        glyphset[n].draw(pen)
        d = pen.getCommands()
        if d:
            svg_parts.append(f'<path transform="translate({x},{base}) scale({SCALE},{-SCALE})" d="{d}" fill="#000"/>')
        x += adv * SCALE
    y += LINE_H + 700 * SCALE
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{y+10}" viewBox="0 0 {width} {y+10}">'
       f'<rect width="100%" height="100%" fill="white"/>' + ''.join(svg_parts) + '</svg>')
os.makedirs(os.path.dirname(OUT) or '.', exist_ok=True)   # build/ is gitignored: a clean checkout has none
svg_path = OUT.replace('.png', '.svg')
open(svg_path, 'w').write(svg)
subprocess.run(['rsvg-convert', '-o', OUT, svg_path], check=True)
print('wrote', OUT)
for text, lang, feats, note in CASES:
    names, _ = shape(text, lang, feats)
    print(f'{text!r:70s} {lang} {feats or ""} -> {" ".join(names)}')
