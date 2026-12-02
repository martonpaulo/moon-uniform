#!/usr/bin/env python3
"""Proves that each committed UFO describes the CFF font built beside it (#85).

`make validate` already proves the UFOs are what the builders write. This proves what they write is
right: the same glyphs in the same order, the same advances, the same characters, the same
features, and outlines that are cubic and land on the CFF font's points, so a gftools build from the
UFOs draws what the Python build draws.

Usage: ufo_sources.py        Exit 1 on the first disagreement.
"""
import glob
import os
import sys

from fontTools.pens.recordingPen import RecordingPen
from fontTools.ttLib import TTFont
from fontTools.ufoLib import UFOReader

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SOURCES = os.path.join(ROOT, 'sources')

failures = []


def check(condition, message):
    if not condition:
        failures.append(message)


class _Glyph:
    """The attributes UFOReader's readGlyph fills in."""


def points(draw):
    """The contours as lists of on- and off-curve points, with the segment kinds, ignoring where each
    contour starts and whether the closing line back to the start is written out."""
    pen = RecordingPen()
    draw(pen)
    contours, current = [], []
    for op, args in pen.value:
        if op == 'moveTo':
            current = [('lineTo', args[0])]   # a closed contour returns to its start by a line
        elif op in ('lineTo', 'curveTo', 'qCurveTo'):
            current += [(op, pt) for pt in args]
        elif op in ('closePath', 'endPath'):
            if len(current) > 1 and current[-1][1] == current[0][1]:
                current[0] = current.pop()
            contours.append(current)
    normal = []
    for contour in contours:
        rotations = [contour[i:] + contour[:i] for i in range(len(contour))]
        normal.append(min(rotations))
    return sorted(normal)


ufos = sorted(glob.glob(os.path.join(SOURCES, '*.ufo')))
check(len(ufos) == 4, f'expected four UFOs (three weights and Dotty), found {len(ufos)}')
for path in ufos:
    name = os.path.basename(path)[:-len('.ufo')]
    font = TTFont(os.path.join(ROOT, 'fonts', 'otf', name + '.otf'))
    reader = UFOReader(path)
    glyph_set = reader.getGlyphSet()
    lib = reader.readLib()
    check(lib.get('public.glyphOrder') == font.getGlyphOrder(), f'{name}: glyph order differs from the OTF')
    check(reader.readFeatures() == open(os.path.join(SOURCES, 'moon.fea'), encoding='utf-8').read(),
          f'{name}: features.fea is not moon.fea')
    cmap = font.getBestCmap()
    unicodes = {}
    otf_glyphs = font.getGlyphSet()
    for glyph_name in font.getGlyphOrder():
        if glyph_name not in glyph_set:
            check(False, f'{name}: {glyph_name} is missing')
            continue
        glyph = _Glyph()
        glyph_set.readGlyph(glyph_name, glyph)
        check(getattr(glyph, 'width', 0) == font['hmtx'][glyph_name][0], f'{name}: {glyph_name} advance differs')
        for codepoint in getattr(glyph, 'unicodes', []):
            unicodes[codepoint] = glyph_name
        ufo_points = points(lambda pen: glyph_set[glyph_name].draw(pen))
        check(all(op != 'qCurveTo' for contour in ufo_points for op, _ in contour),
              f'{name}: {glyph_name} has a quadratic outline')
        check(ufo_points == points(otf_glyphs[glyph_name].draw), f'{name}: {glyph_name} outline differs from the OTF')
    check(unicodes == cmap, f'{name}: the UFO maps {len(unicodes)} characters, the OTF {len(cmap)}, or maps them differently')
    info = _Glyph()
    reader.readInfo(info)
    check(info.postscriptFontName == name, f'{name}: postscriptFontName is {info.postscriptFontName!r}')
    # ufo2ft compiles head.fontRevision as versionMajor + versionMinor / 1000
    revision = info.versionMajor + info.versionMinor / 1000
    check(abs(revision - font['head'].fontRevision) < 1 / 65536,
          f'{name}: the UFO version {revision} compiles to another head.fontRevision than the OTF')

for message in failures[:20]:
    print('FAIL:', message)
if failures:
    sys.exit(1)
print(f'ufo sources: {len(ufos)} UFOs match their OTF glyph for glyph')
