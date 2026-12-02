#!/usr/bin/env python3
"""The outline tidying of sources/build_moon.py changes no sign, and leaves what it promises (#54).

Google Fonts' outline review (fontbakery and fontspector outline checks) flags curves without an
on-curve point at their extremes, slivers, collinear lines and points a unit or two off the baseline
or the cap height. build_moon.py cuts every arc at its extremes and tidies the union of each glyph.
This proves, for every glyph of every weight:

- the tidied outline covers the same area as the raw union, within AREA_TOLERANCE, and its box
  moves by no more than the snap distance;
- in the committed UFOs, no on-curve point sits within MISS units of the baseline or the cap
  height without being on it, no line is shorter than build_moon.TINY, and no two lines in a row
  run the same way;
- an arc is cut at each horizontal and vertical extreme between its ends.

Usage: outlines.py   -> exit 1 listing every failure
"""
import glob
import math
import os
import sys

from fontTools.pens.areaPen import AreaPen
from fontTools.pens.recordingPen import RecordingPen
from fontTools.ufoLib import UFOReader

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, 'sources'))
import build_moon as bm  # noqa: E402
import pathops  # noqa: E402

# a glyph's area may change by this fraction: the snap of an arc's extreme by up to bm.SNAP units
# swells the arc a little (U and W with stroke, whose arcs end 2.5 units off the guide in Regular)
AREA_TOLERANCE = 0.015
MISS = 2                   # fontbakery's outline_alignment_miss looks this far from a guide

failures = []


def area(path):
    pen = AreaPen()
    path.draw(pen)
    return abs(pen.value)


def compare_tidy():
    for style, (stroke, dot_r, _) in bm.WEIGHTS.items():
        drawers = [(name, [name]) for name in bm.G] + list(bm.COMPOSITES.items())
        for name, parts in drawers:
            shape = bm.Shape(stroke=stroke, dot_r=dot_r)
            for i, part in enumerate(parts):
                shape.ox = i * bm.ADV
                bm.G[part][0](shape)
            raw = pathops.Path(shape.path)
            raw.simplify(fix_winding=True)
            tidy = shape.build()
            if not raw.bounds:
                continue
            before, after = area(raw), area(tidy)
            if abs(after - before) > AREA_TOLERANCE * before:
                failures.append(f'{style} {name}: tidying changes the area from {before:.0f} to {after:.0f}')
            if max(abs(a - b) for a, b in zip(raw.bounds, tidy.bounds)) > bm.SNAP + bm.FLAT:
                failures.append(f'{style} {name}: tidying moves the box from {raw.bounds} to {tidy.bounds}')


def check_ufos():
    for path in sorted(glob.glob(os.path.join(ROOT, 'sources', '*.ufo'))):
        style = os.path.basename(path)
        glyphs = UFOReader(path).getGlyphSet()
        for name in glyphs.keys():
            pen = RecordingPen()
            glyphs[name].draw(pen)
            start = previous = None
            last_line = None
            for op, args in pen.value:
                if op == 'moveTo':
                    start = previous = args[0]
                    last_line = None
                    continue
                if op in ('closePath', 'endPath'):
                    continue
                end = args[-1]
                if any(0 < abs(end[1] - guide) <= MISS for guide in bm.GUIDES):
                    failures.append(f'{style} {name}: on-curve point {end} is off a guide line')
                if op == 'lineTo':
                    if math.hypot(end[0] - previous[0], end[1] - previous[1]) < bm.TINY:
                        failures.append(f'{style} {name}: a line from {previous} to {end} is a sliver')
                    direction = math.atan2(end[1] - previous[1], end[0] - previous[0])
                    if last_line is not None and bm._turn(last_line, direction) < bm.COLLINEAR:
                        failures.append(f'{style} {name}: two lines in a row run the same way at {previous}')
                    last_line = direction
                else:
                    last_line = None
                previous = end


def check_arc_breaks():
    cuts = [round(math.degrees(a)) for a in bm.arc_breaks(math.radians(-145), math.radians(140))]
    if cuts != [-145, -90, 0, 90, 140]:
        failures.append(f'an arc from -145 to 140 degrees is cut at {cuts}')


compare_tidy()
check_ufos()
check_arc_breaks()
for message in failures[:40]:
    print('FAIL:', message)
print(f'{"FAIL" if failures else "PASS"}: outlines ({len(failures)} failures)')
sys.exit(1 if failures else 0)
