#!/usr/bin/env python3
"""Regression test: every case has its expected glyph sequence written down before running.
Exit status 1 on any mismatch. Usage: regression.py [font.otf|font.ttf]"""
import os, sys, unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, 'sources'))
from build_moon import font_path  # noqa: E402
from shaping import open_font, shape  # noqa: E402
from fontTools.pens.recordingPen import RecordingPen  # noqa: E402
FONT = sys.argv[1] if len(sys.argv) > 1 else font_path()

G2, S1927, G1, G05 = {}, {"calt": False}, {"calt": False, "clig": False}, {"calt": False, "clig": False, "liga": False}

# (text, language, features, expected glyph names)
CASES = [
    # --- grades
    ("the thing that counts", "en", G2, "moonThe space moonThe suf_ing space moonT space moonC moonO moonU moonN moonT moonS"),
    ("the thing that counts", "en", S1927, "moonThe space moonThe suf_ing space moonThe moonA moonT space moonC moonO moonU moonN moonT moonS"),
    ("the thing that counts", "en", G1, "moonThe space moonThe moonI moonN moonG space moonThe moonA moonT space moonC moonO moonU moonN moonT moonS"),
    ("the thing and 12", "en", G05, "moonT moonH moonE space moonT moonH moonI moonN moonG space moonA moonN moonD space one.num two"),
    # --- word boundaries with punctuation and hyphens
    ("(and) and, 'the' -and- and.", "en", G2, "moonParenLeft moonAnd moonParenRight space moonAnd moonComma space moonApostrophe moonThe moonApostrophe space moonHyphen moonAnd moonHyphen space moonAnd moonFullStop"),
    ("band handy sandy island", "en", G2, "moonB moonA moonN moonD space moonH moonA moonN moonD moonY space moonS moonA moonN moonD moonY space moonI moonS moonL moonA moonN moonD"),
    ("god good goods little", "en", G2, "moonG moonO moonD space good space moonG moonO moonO moonD moonS space little"),
    ("but butter About ABOUT abouts", "en", G2, "moonB space moonB moonU moonT moonT moonE moonR space about space about space moonA moonB moonO moonU moonT moonS"),
    ("it its itself", "en", G2, "moonX space moonI moonT moonS space moonI moonT moonS moonE moonL moonF"),
    ("you your yours", "en", G2, "moonY space your space moonY moonO moonU moonR moonS"),
    # --- suffixes: word-final, before plural s, before another suffix sign, not mid-word
    ("king kings kingdom singer", "en", G2, "moonK suf_ing space moonK suf_ing moonS space moonK moonI moonN moonG moonD moonO moonM space moonS moonI moonN moonG moonE moonR"),
    ("ornaments commenting nation national", "en", G2, "moonO moonR moonN moonA suf_ment moonS space moonC moonO moonM suf_ment suf_ing space moonN moonA suf_tion space moonN moonA moonT moonI moonO moonN moonA moonL"),
    ("round sound hound rounded", "en", G2, "moonR suf_ound space moonS suf_ound space moonH suf_ound space moonR moonO moonU moonN moonD moonE moonD"),
    ("round sound", "en", S1927, "moonR moonO moonU moonN moonD space moonS moonO moonU moonN moonD"),
    ("knowing likeness doing going", "en", G2, "know.hy suf_ing space like.hy suf_ness space do.hy suf_ing space go.hy suf_ing"),
    ("knowing likeness", "en", S1927, "moonK moonN moonO moonW suf_ing space moonL moonI moonK moonE suf_ness"),
    # --- digraphs across syllables (th, ch, wh always contract; documented behaviour)
    ("hothouse pothole thin bathe", "en", G2, "moonH moonO moonThe moonO moonU moonS moonE space moonP moonO moonThe moonO moonL moonE space moonThe moonI moonN space moonB moonA moonThe moonE"),
    ("which whichever child children", "en", G2, "moonWH space moonWH moonI moonCH moonE moonV moonE moonR space moonCH space moonCH moonI moonL moonD moonR moonE moonN"),
    # --- digits, decimal, pound, thousands separator
    ("1234 56 0.5 1,000 £5.67 £12", "en", G2, "one.num two three four space five.num six space zero.num moonDecimal five space one.num moonComma zero.num zero zero space sterling five moonDecimal six seven space sterling one two"),
    ("2nd 3rd 10th", "en", G2, "two.num moonN moonD space three.num moonR moonD space one.num zero moonThe"),
    # --- punctuation map (F06), numeral sign contexts and pence (F07)
    ("a;b a·b", "en", G2, "moonA moonComma moonB space moonA moonMiddleDot moonB"),
    ("#5 #12 l#5", "en", G2, "moonNumSign five space moonNumSign one two space moonL moonNumSign five"),
    ("1/2 a/b /2", "en", G2, "one.num moonSolidus two space moonA moonSolidus moonB space moonSolidus two.num"),
    ("5p 50p 150p 5px", "en", G2, "five.pence nothing space five.pence zero nothing space one.pence five zero nothing space five.num moonP moonX"),
    # --- quotation marks
    ("\"a\" \"b\", \"c\".", "en", G2, "quotedbl moonA quotedbl.close space quotedbl moonB quotedbl.close moonComma space quotedbl moonC quotedbl.close moonFullStop"),
    # --- case insensitivity
    ("The THE tHe and AND And", "en", G2, "moonThe space moonThe space moonThe space moonAnd space moonAnd space moonAnd"),
    # --- F01: English contractions never reach another language or script
    ("do domu", "pl", G2, "moonD moonO space moonD moonO moonM moonU"),
    ("do", "cs", G2, "moonD moonO"),
    ("it", "tr", G2, "moonI moonT"),
    ("ma", "vi", G2, "moonM moonA"),
    ("go good", "id", G2, "moonG moonO space moonG moonO moonO moonD"),
    ("λικε", "el", G2, "moonL moonI moonK moonE"),
    ("اب", "ar", G2, "moonT moonI"),
    # Arabic positional forms (#54): each is its isolated sign, and the digraph signs still form
    ("بتب", "ar", G2, "moonT.fina moonS.medi moonT.init"),
    ("به", "ar", G2, "moonThe"),
    ("جه خه", "ar", G2, "moonWH space moonCH"),
    ("ببه", "ar", G2, "moonThe moonT.init"),
    # Base-letter fallbacks (#54): African Latin letters, the modifier apostrophe, Urdu retroflexes
    ("ɛɔɲɓɗƙƴ ƐƆƝƁƊƘƳ", "ha", G1, "moonE moonO moonN moonB moonD moonK moonY space moonE moonO moonN moonB moonD moonK moonY"),
    ("ʼthe", "en", G2, "moonApostrophe moonThe"),
    ("ٹڈڑ", "ar", G2, "moonL moonE.fina moonS.init"),
    # the tatweel draws the neutral mark and still joins its neighbours (#54)
    ("بـب", "ar", G2, "moonT.fina accentMark moonT.init"),
    # --- F09: word boundaries follow the whole repertoire, not a hand-written letter list
    ("aboutæ æabout aboutå abouté about1 1about", "en", G2,
     "moonA moonB moonO moonU moonT ae space ae moonA moonB moonO moonU moonT space "
     "moonA moonB moonO moonU moonT moonAstroke space moonA moonB moonO moonU moonT moonE space "
     "moonA moonB moonO moonU moonT one.num space one.num moonA moonB moonO moonU moonT"),
    # --- other languages: no English contractions, digraphs kept
    ("and the thing", "de", G2, "moonA moonN moonD space moonThe moonE space moonThe moonI moonN moonG"),
    ("ärt över", "sv", G2, "a_colon moonR moonT space oe moonV moonE moonR"),
    # Esperanto (#21): the six letters keep their own signs, and no English contraction applies
    ("ĉu ŝi ĝi ĥoro ĵus aŭ", "eo", G2, "moonCH moonU space moonScircumflex moonI space moonGcircumflex moonI space moonHcircumflex moonO moonR moonO space moonJcircumflex moonU moonS space moonA moonUbreve"),
    ("ĈU Ŝ and the knowing", "eo", G2, "moonCH moonU space moonScircumflex space moonA moonN moonD space moonThe moonE space moonK moonN moonO moonW moonI moonN moonG"),
    # --- other scripts
    ("ΛΟΓΟΣ", "el", G2, "moonL moonH moonG moonH moonS"),
    ("НАШЪ", "ru", G2, "moonThe moonA moonWH moonP"),
    ("ՀԱՅՐ", "hy", G2, "moonK moonT moonJ moonF"),
    # --- F11: attested word sign + hyphen + spelled remainder
    ("knowledge knowing know knowledgeable", "en", G2,
     "know.hy moonL moonE moonD moonG moonE space know.hy suf_ing space moonK space "
     "moonK moonN moonO moonW moonL moonE moonD moonG moonE moonA moonB moonL moonE"),
    # --- F10: a stylistic set reaches the letters inside a composite, not only isolated ones
    ("about A", "en", {"ss05": True}, "about.mw space moonA.mw"),
    # --- #119: the Possum handbook's forms: P and Q gain one, B J F G keep the default glyph
    ("PQ BJFG", "en", {"ss05": True}, "moonP.mw moonQ.mw space moonB moonJ moonF moonG"),
    ("8 have", "en", {"ss06": True}, "eight.num.h1877 space moonH.dot1877"),
    # --- stylistic sets
    ("8 hats", "en", {"ss03": True}, "eight.num.ring space moonH.ring moonA moonT moonS"),
    ("19", "en", {"ss01": True}, "one.old nine.old"),
    ("19", "en", {"ss02": True}, "one.sm nine.sm"),
    # ss07 keeps the numeral sign on the first digit: its 0 is the letter O and its 1 the letter I
    ("1880 47 0.5", "en", {"ss07": True}, "one.num.fig eight.fig eight.fig zero.fig space four.num.fig seven.fig space zero.num.fig moonDecimal five.fig"),
    ("1234567890", "en", {"ss07": True}, "one.num.fig two.fig three.fig four.fig five.fig six.fig seven.fig eight.fig nine.fig zero.fig"),
    ("\"q\"", "en", {"ss04": True}, "moonQuotation moonQ moonQuotation"),
    # --- GF Latin Core (#54): a spacing accent keeps an empty cell, the dotless j is the J
    ("a\u00b4b \u0237", "en", G1, "moonA space moonB space moonJ"),
]

font, hbfont = open_font(FONT)
fails = 0
# metrics contract (F08): the ignorable glyph takes no cell; every other glyph is a whole number of cells
hmtx = font['hmtx']
if hmtx['nothing'][0] != 0:
    fails += 1; print("FAIL metrics: 'nothing' must have zero advance, got", hmtx['nothing'][0])
# the line and paragraph separators draw nothing (googlefonts/separator_glyphs, #54)
if any(font.getBestCmap().get(cp) != 'nothing' for cp in (0x2028, 0x2029)):
    fails += 1; print('FAIL cmap: U+2028 and U+2029 must map to nothing')
bad_adv = [g for g in font.getGlyphOrder() if g != 'nothing' and hmtx[g][0] % 1000]
if bad_adv:
    fails += 1; print('FAIL metrics: advance not a whole number of cells:', bad_adv[:10])
# GF Latin Core (#54): the dotless j draws the Moon J, and each legacy spacing accent is an empty
# cell of the standard advance (the space glyph's), never the zero-width glyph and never missing.
cmap = font.getBestCmap()
glyphset = font.getGlyphSet()
if cmap.get(0x237) != 'moonJ':
    fails += 1; print('FAIL cmap: U+0237 must map to moonJ, got', cmap.get(0x237))
LEGACY_ACCENTS = [0x60, 0xA8, 0xAF, 0xB4, 0xB8, 0x2D8, 0x2D9, 0x2DA, 0x2DB, 0x2DC, 0x2DD]
for cp in LEGACY_ACCENTS:
    name = cmap.get(cp)
    if name is None or hmtx[name][0] != 1000:
        fails += 1; print(f'FAIL cmap: U+{cp:04X} must be a one-cell glyph, got {name}')
        continue
    pen = RecordingPen(); glyphset[name].draw(pen)
    if pen.value:
        fails += 1; print(f'FAIL cmap: U+{cp:04X} must be an empty cell, but {name} has ink')
# The accents ˆ ˇ, which Unicode calls modifier letters, share one small mark of one cell (#54).
if not (cmap.get(0x2C6) == cmap.get(0x2C7) == cmap.get(0x640) == 'accentMark' and hmtx['accentMark'][0] == 1000):
    fails += 1; print('FAIL cmap: U+02C6, U+02C7 and the tatweel U+0640 must share the one-cell accentMark, got',
                      cmap.get(0x2C6), cmap.get(0x2C7), cmap.get(0x640))
# Everson's proposed block was never encoded, and the owner dropped it from the build (#54).
proposed = [cp for cp in cmap if 0x1BEA0 <= cp <= 0x1BEFF]
if proposed:
    fails += 1; print(f'FAIL cmap: maps {len(proposed)} code points of U+1BEA0..U+1BEFF')
# The glyphs only that block reached left the font with it (#54): the catalogue records the signs.
dropped = [g for g in font.getGlyphOrder() if g.endswith('.dot') or g == 'moonQturned']
if dropped:
    fails += 1; print('FAIL glyphs: still drawn without a code point:', dropped)
# A code point Unicode calls a letter draws ink (fontbakery empty_letters).
inked = {}
for cp, name in cmap.items():
    if not unicodedata.category(chr(cp)).startswith('L'):
        continue
    if name not in inked:
        pen = RecordingPen(); glyphset[name].draw(pen); inked[name] = bool(pen.value)
    if not inked[name]:
        fails += 1; print(f'FAIL cmap: the letter U+{cp:04X} maps to the empty glyph {name}')
# An Arabic positional form draws exactly its isolated sign (#54).
for name in font.getGlyphOrder():
    base, _, form = name.rpartition('.')
    if form in ('init', 'medi', 'fina'):
        drawn, isolated = RecordingPen(), RecordingPen()
        glyphset[name].draw(drawn); glyphset[base].draw(isolated)
        if drawn.value != isolated.value or hmtx[name][0] != hmtx[base][0]:
            fails += 1; print(f'FAIL Arabic: {name} differs from {base}')
for text, lang, feats, expected in CASES:
    got = ' '.join(name for name, _ in shape(font, hbfont, text, lang, feats))
    if got != expected:
        fails += 1
        print(f'FAIL {text!r} [{lang} {feats}]\n     expected: {expected}\n     got:      {got}')
print(f'{len(CASES) - fails}/{len(CASES)} cases pass ({os.path.basename(FONT)})')
sys.exit(1 if fails else 0)
