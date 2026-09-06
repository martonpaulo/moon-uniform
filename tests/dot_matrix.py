#!/usr/bin/env python3
"""Distinctness contracts for the dot-matrix outputs (review F02, F03). Exit 1 on any failure.

A reduction that merges two signs meaning different things is an information loss, not a style. Two
kinds of sameness are allowed, and only these:

* a bare digit is drawn with its letter's shape (Moon writes 1 as A, 2 as B, ...), so `one` and
  `moonA` sharing a pattern is the script, not a defect;
* a glyph that is defined as another glyph's alias (the decimal point is the hyphen, the closing
  quotation mark is the closing parenthesis) is the same drawing by definition.

Everything else must stay distinct.
"""
import collections, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, 'sources'))

from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import RecordingPen
import build_moon as bm
import build_dotty as bd

failures = []

# Two glyphs may legitimately share a drawing when they are built from the same base cells: a bare
# digit is composed of its letter's glyph (Moon writes 1 as A), the decimal point is composed of the
# hyphen, and a stylistic variant of a composite resolves to the same variant cells. Resolving each
# glyph through the composite table states that structurally instead of listing pairs by hand.
EXPLAINED = {
    # The 1877 H is a solid dot, and at 5x5 a solid dot and the middle dot are the same inked cell:
    # no dot grid can express "larger dot". ss06 is an opt-in historical alternate, so this
    # equivalence is accepted and recorded in docs/font-reference.md.
    frozenset({'moonH.dot1877', 'moonMiddleDot'}),
    frozenset({'.notdef', 'space', 'nothing'}),
}


def resolve(name, seen=()):
    """The base cells a glyph is composed of, so equivalent compositions compare equal."""
    if name in seen:
        return [name]
    parts = bm.COMPOSITES.get(name)
    if not parts:
        return [name]
    resolved = []
    for part in parts:
        resolved.extend(resolve(part, seen + (name,)))
    return resolved


def allowed(group):
    """True when a shared drawing is explained by composition or by a recorded equivalence."""
    if len({tuple(resolve(name)) for name in group}) == 1:
        return True
    remaining = set(group)
    for explained in EXPLAINED:
        if remaining <= explained or remaining & explained == remaining:
            return True
        remaining -= explained
    return len({tuple(resolve(name)) for name in remaining}) <= 1


# --- F03: the 5x5 Dotty font must not merge distinct signs ------------------------------------
font = TTFont(os.path.join(ROOT, 'fonts', 'otf', 'MoonUniformDotty-Regular.otf'))
glyphs = font.getGlyphSet()
drawings = collections.defaultdict(list)
for name in font.getGlyphOrder():
    pen = RecordingPen(); glyphs[name].draw(pen)
    drawings[repr(pen.value)].append(name)
for group in drawings.values():
    if len(group) > 1 and not allowed(group):
        failures.append(f'Dotty 5x5 merges distinct signs: {sorted(group)}')

# --- F02: the 3x3 transport code table must be unique and complete ----------------------------
codes = collections.defaultdict(list)
for name, pattern, _ in bd.transport_table():
    codes[pattern].append(name)
for pattern, group in codes.items():
    if len(group) > 1:
        failures.append(f'3x3 transport code {pattern} is used by {sorted(group)}')

letters = [f'moon{c}' for c in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ']
missing = [name for name in letters if name not in bd.TRANSPORT]
if missing:
    failures.append(f'3x3 transport is missing letters: {missing}')

# a character with no code is reported, never dropped
try:
    bd.text_to_braille('a\U0001BEF0b')   # a dotted mathematical letter has no transport code
    failures.append('3x3 transport silently accepted a glyph with no code')
except bd.Untransportable:
    pass

# line breaks survive, and every Moon cell of a composite is carried
carried = bd.text_to_braille('a\nb')
if '\n' not in carried:
    failures.append('3x3 transport dropped a line break')
if len(bd.text_to_braille('about').replace('\n', '')) != 4:      # two cells, two braille chars each
    failures.append('3x3 transport did not carry both cells of a composite')

print(f'{"FAIL" if failures else "PASS"}: dot-matrix distinctness ({len(failures)} failures)')
for message in failures:
    print('  -', message)
sys.exit(1 if failures else 0)
