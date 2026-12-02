#!/usr/bin/env python3
"""Builds the "Moon Uniform" font from geometric primitives.

Design grid: 1000 UPM, monospaced cell of 1000 units, body 700x700 (x 150..850, y 0..700).
Single stroke of width STROKE with round caps. Every glyph is a list of primitives:
  seg(p1, p2)              straight line
  poly([p1, p2, ...])      polyline (round joints)
  arc(c, r, a0, a1)        circular arc (degrees, counter-clockwise)
  ring(c, r)               stroked circle
  dot(c)                   filled dot
  disc(c, r, a0, a1)       filled disc or sector
  joint(p)                 round joint disc
Primitives are merged with skia-pathops so the final outlines have no overlaps.

Usage: build_moon.py [style ...]   Writes the UFO sources and the designspace beside this file (reads
                                   moon.fea from this folder); gftools builds ../fonts/ from them.
"""
import math, sys, os, unicodedata
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.t2CharStringPen import T2CharStringPen
from fontTools.misc.timeTools import timestampSinceEpoch
import pathops
import ufo
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTS_DIR = os.path.join(ROOT, 'fonts')   # per-format subfolders: otf, ttf, webfonts, built by gftools
WORK_DIR = os.path.join(ROOT, 'build', 'ufo-source')   # the CFF fonts the UFOs are read back from
from tables import (ABBREVS, SUFFIXES, WORDSIGNS, COMPOUNDABLE, L as LETTER,
                    GREEK, GREEK_LOWER, CYRILLIC, ARMENIAN, ARABIC)

from metadata import VERSION, FAMILY, BUILD_EPOCH, VENDOR_ID, psname as ps_name, name_table   # the project's own metadata
PSNAME = ps_name('Regular')


def font_path(style='Regular', fmt='otf', family=FAMILY):
    """Where gftools writes one binary: fonts/<otf|ttf|webfonts>/<PostScript name>.<fmt>."""
    folder = 'webfonts' if fmt == 'woff2' else fmt
    return os.path.join(FONTS_DIR, folder, f'{ps_name(style, family)}.{fmt}')

# static weights: style -> (stroke width, dot radius, usWeightClass)
WEIGHTS = {'Light': (70, 50, 300), 'Regular': (95, 66, 400), 'Bold': (130, 85, 700)}

UPM = 1000
ADV = 1000
X0, X1 = 150, 850          # body, horizontal
Y0, Y1 = 0, 700            # baseline and cap height
XM, YM = 500, 350          # body centre
STROKE = 95
H = STROKE / 2
DOT_R = 66                 # dot radius
Y_LOW, Y_HIGH = 66, 634    # centres of the low / high dots
DOTPOS = (170, 680)        # position of the StaffsMaths marker dot


QUARTER = math.pi / 2
ANGLE_EPSILON = 1e-9
MIN_PIECE = math.radians(10)
ROUND_END_DIGITS = 6           # decimals two stroke ends must share to be the same point   # the shortest arc piece arc_breaks cuts off at an extreme


def arc_breaks(a0, a1):
    """The angles an arc a0->a1 (radians) is cut at: its ends, and every multiple of 90 degrees
    between them, where the circle has a horizontal or vertical tangent. A curve needs an on-curve
    point at each such extreme (Google Fonts' outline review, #54); the pieces stay <= 90 degrees."""
    step = 1 if a1 >= a0 else -1
    first = (math.floor if step > 0 else math.ceil)(a0 / QUARTER + step * ANGLE_EPSILON) + (step > 0) - (step < 0)
    cuts = [a0]
    k = first
    while (k * QUARTER - a1) * step < -ANGLE_EPSILON:
        # an extreme a few degrees from an end would leave a sliver of a curve, which fontbakery's
        # outline_short_segments flags; the end point is then the extreme, near enough
        if min(abs(k * QUARTER - a0), abs(k * QUARTER - a1)) > MIN_PIECE:
            cuts.append(k * QUARTER)
        k += step
    cuts.append(a1)
    return cuts


def arc_cubics(c, r, a0, a1):
    """Cubic segments (p1, p2, p3) approximating the arc a0->a1 (radians), cut at its ends and at
    every horizontal and vertical extreme (arc_breaks)."""
    segs = []
    cuts = arc_breaks(a0, a1)
    for b0, b1 in zip(cuts, cuts[1:]):
        k = 4 / 3 * math.tan((b1 - b0) / 4)
        p0 = (c[0] + r * math.cos(b0), c[1] + r * math.sin(b0))
        p3 = (c[0] + r * math.cos(b1), c[1] + r * math.sin(b1))
        t0 = (-math.sin(b0), math.cos(b0)); t1 = (-math.sin(b1), math.cos(b1))
        p1 = (p0[0] + k * r * t0[0], p0[1] + k * r * t0[1])
        p2 = (p3[0] - k * r * t1[0], p3[1] - k * r * t1[1])
        segs.append((p1, p2, p3))
    return segs


class Shape:
    """Accumulates primitives into one pathops.Path (union, winding normalised)."""
    def __init__(self, ox=0, stroke=STROKE, dot_r=DOT_R):
        self.path = pathops.Path()
        self.ox = ox            # horizontal offset (used for composite glyphs)
        self.h = stroke / 2     # half stroke width
        self.dot_r = dot_r
        # Stroke ends already covered by a full disc of a given half width: a round-capped segment at
        # least that long, or a joint. A second round cap there adds nothing to the shape, but its
        # arc lies on the first one's circle, and the union cuts the two into slivers of curve that
        # fontbakery's outline_short_segments flags (#54), so seg() leaves that cap off.
        self.round_ends = set()

    def _end(self, p, h):
        return (round(p[0] + self.ox, ROUND_END_DIGITS), round(p[1], ROUND_END_DIGITS), h)

    def _emit(self, ops):
        prim = pathops.Path(); pen = prim.getPen()
        for op, pts in ops:
            getattr(pen, op)(*[(x + self.ox, y) for (x, y) in pts])
        prim.simplify(fix_winding=True)
        self.path = pathops.op(self.path, prim, pathops.PathOp.UNION, fix_winding=True)

    def seg(self, p1, p2, h=None, cap1=True, cap2=True):
        """Stroked line with round caps; cap=False leaves a butt end (use joint() there)."""
        h = self.h if h is None else h
        dx, dy = p2[0] - p1[0], p2[1] - p1[1]
        length = math.hypot(dx, dy)
        d = (dx / length, dy / length); n = (-d[1], d[0]); an = math.atan2(n[1], n[0])
        covered1, covered2 = self._end(p1, h) in self.round_ends, self._end(p2, h) in self.round_ends
        round1, round2 = cap1 or covered1, cap2 or covered2
        cap1, cap2 = cap1 and not covered1, cap2 and not covered2
        ops = [('moveTo', [(p1[0] + n[0] * h, p1[1] + n[1] * h)]),
               ('lineTo', [(p2[0] + n[0] * h, p2[1] + n[1] * h)])]
        if cap2:
            for cp in arc_cubics(p2, h, an, an - math.pi):
                ops.append(('curveTo', cp))
        ops.append(('lineTo', [(p2[0] - n[0] * h, p2[1] - n[1] * h)]))
        ops.append(('lineTo', [(p1[0] - n[0] * h, p1[1] - n[1] * h)]))
        if cap1:
            for cp in arc_cubics(p1, h, an - math.pi, an - 2 * math.pi):
                ops.append(('curveTo', cp))
        ops.append(('closePath', []))
        self._emit(ops)
        # a round end with at least a disc's radius of stroke behind it covers the whole disc
        if length >= h:
            for point, is_round in ((p1, round1), (p2, round2)):
                if is_round:
                    self.round_ends.add(self._end(point, h))

    def poly(self, pts):
        n = len(pts) - 1
        for i, (a, b) in enumerate(zip(pts, pts[1:])):
            self.seg(a, b, cap1=(i == 0), cap2=(i == n - 1))
        for p in pts[1:-1]:
            self.joint(p)

    def arc(self, c, r, a0d, a1d, h=None, cap0=True, cap1=True):
        h = self.h if h is None else h
        a0, a1 = math.radians(a0d), math.radians(a1d)
        ops = [('moveTo', [(c[0] + (r + h) * math.cos(a0), c[1] + (r + h) * math.sin(a0))])]
        for cp in arc_cubics(c, r + h, a0, a1):
            ops.append(('curveTo', cp))
        end = (c[0] + r * math.cos(a1), c[1] + r * math.sin(a1))
        if cap1:
            for cp in arc_cubics(end, h, a1, a1 + math.pi):
                ops.append(('curveTo', cp))
        else:
            ops.append(('lineTo', [(c[0] + (r - h) * math.cos(a1), c[1] + (r - h) * math.sin(a1))]))
        for cp in arc_cubics(c, r - h, a1, a0):
            ops.append(('curveTo', cp))
        start = (c[0] + r * math.cos(a0), c[1] + r * math.sin(a0))
        if cap0:
            for cp in arc_cubics(start, h, a0 + math.pi, a0 + 2 * math.pi):
                ops.append(('curveTo', cp))
        ops.append(('closePath', []))
        self._emit(ops)

    def disc(self, c, r, a0d=0, a1d=360):
        a0, a1 = math.radians(a0d), math.radians(a1d)
        ops = [('moveTo', [(c[0] + r * math.cos(a0), c[1] + r * math.sin(a0))])]
        for cp in arc_cubics(c, r, a0, a1):
            ops.append(('curveTo', cp))
        ops.append(('closePath', []))
        self._emit(ops)

    def dot(self, c, r=None):
        self.disc(c, self.dot_r if r is None else r)

    def ring(self, c, r, h=None):
        h = self.h if h is None else h
        cx = (c[0] + self.ox, c[1])
        outer = pathops.Path(); pen = outer.getPen()
        pen.moveTo((cx[0] + r + h, cx[1]))
        for cp in arc_cubics(cx, r + h, 0, 2 * math.pi): pen.curveTo(*cp)
        pen.closePath()
        inner = pathops.Path(); pen = inner.getPen()
        pen.moveTo((cx[0] + r - h, cx[1]))
        for cp in arc_cubics(cx, r - h, 0, 2 * math.pi): pen.curveTo(*cp)
        pen.closePath()
        ring = pathops.op(outer, inner, pathops.PathOp.DIFFERENCE, fix_winding=True)
        self.path = pathops.op(self.path, ring, pathops.PathOp.UNION, fix_winding=True)

    def joint(self, p, h=None):
        """Round disc at a joint between two butt ends."""
        h = self.h if h is None else h
        self.disc(p, h)
        self.round_ends.add(self._end(p, h))

    def build(self):
        out = pathops.Path(self.path)
        out.simplify(fix_winding=True)
        return tidy(out)


# ---------------------------------------------------------------- outline tidying
# The union of round strokes leaves what Google Fonts' outline review flags (fontbakery and
# fontspector outline checks, #54): curves that are straight lines, slivers of a line or a curve,
# two lines in a row on one direction, and on-curve points a unit or two off the baseline or the cap
# height where a stroke edge meets another. tidy() removes them. It moves no point by more than
# SNAP units and changes no sign: tests/outlines.py holds the contract.
FLAT = 0.5          # a curve whose handles lie this close to its chord is a line
TINY = 1.0          # a segment this short is a sliver: its end point goes
SHORT = 20          # a smooth curve shorter than this merges with its smooth neighbour
SMOOTH = math.radians(2)   # tangents within this angle make a smooth joint
COLLINEAR = math.radians(0.5)
NEAR_COLLINEAR = math.radians(8)   # a line shorter than SHORT this close to its neighbour's direction joins it
SNAP = 2.5          # an on-curve point this close to a guide line moves onto it
GUIDES = (Y0, Y1)


def _contours(path):
    """[[(op, points)], ...] with every contour closed by an explicit segment back to its start."""
    from fontTools.pens.recordingPen import RecordingPen
    pen = RecordingPen()
    path.draw(pen)
    contours, current, start = [], [], None
    for op, args in pen.value:
        if op == 'moveTo':
            current, start = [], args[0]
        elif op in ('lineTo', 'curveTo'):
            current.append((op, list(args)))
        elif op in ('closePath', 'endPath'):
            if current and current[-1][1][-1] != start:
                current.append(('lineTo', [start]))
            contours.append(current)
    return contours


def _dist(a, b):
    return math.hypot(b[0] - a[0], b[1] - a[1])


def _angle(a, b):
    return math.atan2(b[1] - a[1], b[0] - a[0])


def _turn(u, v):
    """The absolute angle between two directions, in radians."""
    return abs((v - u + math.pi) % (2 * math.pi) - math.pi)


def _off_chord(point, a, b):
    length = _dist(a, b)
    if length == 0:
        return _dist(point, a)
    return abs((b[0] - a[0]) * (a[1] - point[1]) - (a[0] - point[0]) * (b[1] - a[1])) / length


def _tidy_contour(segs):
    changed = True
    while changed and len(segs) > 2:
        changed = False
        n = len(segs)
        for i in range(n):
            prev_end = segs[i - 1][1][-1]
            op, pts = segs[i]
            end = pts[-1]
            if op == 'curveTo' and all(_off_chord(p, prev_end, end) <= FLAT for p in pts[:2]):
                segs[i] = ('lineTo', [end]); changed = True; break
            if _dist(prev_end, end) < TINY:
                # the sliver's end point goes; the previous segment now ends here instead
                p_op, p_pts = segs[i - 1]
                segs[i - 1] = (p_op, p_pts[:-1] + [end])
                del segs[i]; changed = True; break
            nxt_op, nxt_pts = segs[(i + 1) % n]
            if op == 'lineTo' and nxt_op == 'lineTo':
                turn = _turn(_angle(prev_end, end), _angle(end, nxt_pts[-1]))
                shortest = min(_dist(prev_end, end), _dist(end, nxt_pts[-1]))
                if turn < COLLINEAR or (shortest < SHORT and turn < NEAR_COLLINEAR):
                    del segs[i]; changed = True; break
            if op == 'curveTo' and nxt_op == 'curveTo':
                a_len, b_len = _dist(prev_end, end), _dist(end, nxt_pts[-1])
                smooth = _turn(_angle(pts[1], end), _angle(end, nxt_pts[0])) < SMOOTH
                if smooth and min(a_len, b_len) < SHORT:
                    total = a_len + b_len
                    p1, p6 = pts[0], nxt_pts[1]
                    h1 = (prev_end[0] + (p1[0] - prev_end[0]) * total / a_len,
                          prev_end[1] + (p1[1] - prev_end[1]) * total / a_len)
                    last = nxt_pts[2]
                    h2 = (last[0] + (p6[0] - last[0]) * total / b_len, last[1] + (p6[1] - last[1]) * total / b_len)
                    segs[i] = ('curveTo', [h1, h2, last])
                    del segs[(i + 1) % n]; changed = True; break
    # on-curve points just off the baseline or the cap height move onto it, with their handles
    for i, (op, pts) in enumerate(segs):
        x, y = pts[-1]
        guide = next((g for g in GUIDES if 0 < abs(y - g) <= SNAP), None)
        if guide is None:
            continue
        dy = guide - y
        moved = [(px, py + dy) for px, py in pts[1:]] if op == 'curveTo' else []
        segs[i] = (op, ([pts[0]] + moved) if op == 'curveTo' else [(x, guide)])
        n_op, n_pts = segs[(i + 1) % len(segs)]
        if n_op == 'curveTo':
            segs[(i + 1) % len(segs)] = (n_op, [(n_pts[0][0], n_pts[0][1] + dy)] + n_pts[1:])
    return segs


def tidy(path):
    """The path with tidy contours (see above)."""
    out = pathops.Path()
    pen = out.getPen()
    for segs in _contours(path):
        segs = _tidy_contour(segs)
        pen.moveTo(segs[-1][1][-1])
        for op, pts in segs:
            getattr(pen, op)(*pts)
        pen.closePath()
    return out


# ---------------------------------------------------------------- base glyphs
G = {}   # glyph name -> (draw function, characters mapped to it)


def glyph(name, cps=()):
    def deco(fn):
        G[name] = (fn, tuple(cps))
        return fn
    return deco


# Letters (RNIB sheet / Everson 1BEA0-1BEB9) -----------------------------------
@glyph('moonA', 'Aa')
def _(s): s.poly([(X0, Y0), (XM, Y1), (X1, Y0)])
@glyph('moonB', 'Bb')
def _(s): s.seg((X0, Y1), (X0, YM), cap2=False); s.arc((XM, YM), 350, 180, 360, cap0=False); s.joint((X0, YM))
@glyph('moonC', 'Cc')
def _(s): s.arc((XM, YM), 350, 90, 270)
@glyph('moonD', 'Dd')
def _(s): s.arc((XM, YM), 350, -90, 90)
@glyph('moonE', 'Ee')
def _(s): s.poly([(X0, Y0), (X0, Y1), (X1, Y1)])
@glyph('moonF', 'Ff')
def _(s): s.seg((X0, Y0), (X0, YM), cap2=False); s.arc((XM, YM), 350, 0, 180, cap1=False); s.joint((X0, YM))
@glyph('moonG', 'Gg')
def _(s): s.seg((X1, Y0), (X1, YM), cap2=False); s.arc((XM, YM), 350, 0, 180, cap0=False); s.joint((X1, YM))
@glyph('moonH', 'Hh')                       # small circle, left half filled (RNIB / Everson form)
def _(s): s.ring((XM, YM), 190); s.disc((XM, YM), 190, 90, 270)
@glyph('moonI', 'Ii')
def _(s): s.seg((XM, Y0), (XM, Y1))
@glyph('moonJ', 'Jj')
def _(s): s.seg((X1, Y1), (X1, YM), cap2=False); s.arc((XM, YM), 350, 180, 360, cap1=False); s.joint((X1, YM))
@glyph('moonK', 'Kk')
def _(s): s.poly([(X1, Y1), (X0, YM), (X1, Y0)])
@glyph('moonL', 'Ll')
def _(s): s.poly([(X0, Y1), (X0, Y0), (X1, Y0)])
@glyph('moonM', 'Mm')
def _(s): s.poly([(X0, Y1), (X1, Y1), (X1, Y0)])
@glyph('moonN', 'Nn')
def _(s): s.poly([(X0, Y0), (X0, Y1), (X1, Y0), (X1, Y1)])
@glyph('moonO', 'Oo')
def _(s): s.ring((XM, YM), 350)
@glyph('moonP', 'Pp')                       # bar with a short hook at the left end, pointing up
def _(s): s.poly([(400, 420), (X0, 140), (X1, 140)])
@glyph('moonQ', 'Qq')                       # bar with a short hook at the right end, pointing up
def _(s): s.poly([(600, 420), (X1, 140), (X0, 140)])
@glyph('moonR', 'Rr')
def _(s): s.seg((X0, Y1), (X1, Y0))
@glyph('moonS', 'Ss')
def _(s): s.seg((X0, Y0), (X1, Y1))
@glyph('moonT', 'Tt')
def _(s): s.seg((X0, YM), (X1, YM))
@glyph('moonU', 'Uu')
def _(s): s.arc((XM, YM), 350, 180, 360)
@glyph('moonV', 'Vv')
def _(s): s.poly([(X0, Y1), (XM, Y0), (X1, Y1)])
@glyph('moonW', 'Ww')
def _(s): s.arc((XM, YM), 350, 0, 180)
@glyph('moonX', 'Xx')
def _(s): s.poly([(X0, Y1), (X1, YM), (X0, Y0)])
@glyph('moonY', 'Yy')
def _(s): s.poly([(X0, Y0), (X1, Y0), (X1, Y1)])
@glyph('moonZ', 'Zz')
def _(s): s.poly([(X0, Y1), (X1, Y1), (X0, Y0), (X1, Y0)])

# Logograms and digraphs ---------------------------------------------------------
@glyph('moonAnd', '&')                      # AND: mirror image of Z
def _(s): s.poly([(X1, Y1), (X0, Y1), (X1, Y0), (X0, Y0)])
@glyph('moonThe', '>')                      # THE / th: dot above a bar
def _(s): s.seg((250, 230), (750, 230)); s.dot((XM, 470))
@glyph('moonNumSign', '#')                  # numeral sign: bar with a dot below
def _(s): s.seg((250, 470), (750, 470)); s.dot((XM, 230))
@glyph('moonCH', '%')                       # CH: C with a dot
def _(s): s.arc((XM, YM), 350, 90, 270); s.dot((720, YM))
@glyph('moonWH', '$')                       # WH: W with a dot
def _(s): s.arc((XM, YM), 350, 0, 180); s.dot((XM, 150))

# Punctuation --------------------------------------------------------------------
@glyph('moonComma', ',;')                   # one low dot (also used for semicolon)
def _(s): s.dot((XM, Y_LOW))
@glyph('moonFullStop', '.')                 # two low dots
def _(s): s.dot((340, Y_LOW)); s.dot((660, Y_LOW))
@glyph('moonColon', ':')                    # colon = abbreviation sign (two stacked dots)
def _(s): s.dot((XM, 150)); s.dot((XM, 550))
@glyph('moonApostrophe', "'")               # one high dot
def _(s): s.dot((XM, Y_HIGH))
@glyph('moonExclam', '!')
def _(s): s.seg((XM, 300), (XM, Y1)); s.dot((XM, Y_LOW))
@glyph('moonQuestion', '?')                 # bar with a hook going down at the right end
def _(s): s.poly([(X0, 490), (X1, 490), (600, 210)])
@glyph('moonHyphen', '-')                   # short bar on the baseline (Everson)
def _(s): s.seg((350, 58), (650, 58))
@glyph('moonParenLeft', '(')                # three dots, apex up
def _(s): s.dot((XM, 600)); s.dot((300, 150)); s.dot((700, 150))
@glyph('moonParenRight', ')')               # three dots, apex down
def _(s): s.dot((300, 600)); s.dot((700, 600)); s.dot((XM, 150))
@glyph('moonPlus', '+')                     # five dots in a cross
def _(s):
    s.dot((XM, YM)); s.dot((XM, 600)); s.dot((XM, 100)); s.dot((250, YM)); s.dot((750, YM))
@glyph('moonVerse', '_')                    # verse divider: two bars
def _(s): s.seg((250, 450), (750, 450)); s.seg((250, 250), (750, 250))
@glyph('moonMiddleDot', '·')                # Everson 1BEEC (conjectured)
def _(s): s.dot((XM, YM))
@glyph('moonQuotation')                     # Everson 1BEEA (conjectured): two high dots; ss04
def _(s): s.dot((340, Y_HIGH)); s.dot((660, Y_HIGH))
@glyph('moonSolidus', '/')                  # Everson 1BEED (conjectured): four dots on a rising diagonal
def _(s): s.dot((300, 110)); s.dot((433, 270)); s.dot((567, 430)); s.dot((700, 590))
@glyph('moonEquals', '=')                   # Everson 1BEEE (conjectured): two dots above, one below right
def _(s): s.dot((330, 600)); s.dot((670, 600)); s.dot((600, 150))
@glyph('moonEllipsis', '…')                 # extension (not attested): three low dots, after the two-dot full stop
def _(s): s.dot((250, Y_LOW)); s.dot((XM, Y_LOW)); s.dot((750, Y_LOW))
@glyph('nothing')                           # zero-width empty glyph: diacritics and format characters not written in Moon
def _(s): pass
# ˆ and ˇ have no Moon sign, and Unicode calls them letters, which must not be blank (fontbakery
# empty_letters). The owner chose one small neutral stroke for both (2026-12-02, #54): the short
# bar of the hyphen, moved to the height of the high dot, so the two cannot be confused.
# The Arabic tatweel ـ U+0640 is a letter to Unicode too, and lengthens a joining line Moon does
# not have; it draws the same mark (owner, 2026-12-02, #54).
@glyph('accentMark', 'ˆˇ\u0640')
def _(s): s.seg((350, Y_HIGH), (650, Y_HIGH))

# Letters with stroke (Everson 1BEC9-1BECD) --------------------------------------
@glyph('moonAstroke')      # A with stroke: Swedish aa/å, Cyrillic Й, Armenian Կ
def _(s): s.poly([(130, Y0), (460, Y1), (790, Y0)]); s.seg((790, Y0), (900, Y0))
@glyph('moonEstroke')      # E with stroke: Greek Η
def _(s): s.poly([(X0, Y0), (X0, 640), (X1, 640)]); s.seg((X1, 640), (X1, 770))
@glyph('moonUstroke')      # U with stroke: Cyrillic Ч
def _(s): s.arc((540, YM), 300, 180, 360); s.seg((240, YM), (120, YM))
@glyph('moonWstroke')      # W with stroke: Cyrillic Щ
def _(s): s.arc((460, YM), 300, 0, 180); s.seg((760, YM), (880, YM))
# Esperanto (extension, owner decision D5 A, issue #21): no Moon adaptation for Esperanto is
# attested (docs/sources.md), so the five letters without a sign follow the rule of CH and WH, the
# base letter with a dot in its open side. ĉ is CH itself (COMPOSITE_CMAP). H has no open side, so
# its ring moves left and the dot sits on the right, where the C of CH is open; a dot inside the
# unfilled half would nearly touch the ring. The S dot sits low right, because the dotted S of the
# mathematics set of the catalogue carries one top left.
ESPERANTO = {   # glyph -> (characters, base glyph, dot centre)
    'moonGcircumflex': ('Ĝĝ', 'moonG', (XM, 150)),
    'moonJcircumflex': ('Ĵĵ', 'moonJ', (XM, 550)),
    'moonScircumflex': ('Ŝŝ', 'moonS', (680, 160)),
    'moonUbreve': ('Ŭŭ', 'moonU', (XM, 550)),
}
H_CIRCUMFLEX_CENTRE = (400, YM)
H_CIRCUMFLEX_DOT = (800, YM)
H_RADIUS = 190
H_FILLED_HALF = (90, 270)     # degrees: the left half of H is filled


def _dotted_letter(base, centre):
    def draw(s):
        G[base][0](s); s.dot(centre)
    return draw


for _name, (_chars, _base, _centre) in ESPERANTO.items():
    glyph(_name, _chars)(_dotted_letter(_base, _centre))
@glyph('moonHcircumflex', 'Ĥĥ')
def _(s):
    s.ring(H_CIRCUMFLEX_CENTRE, H_RADIUS); s.disc(H_CIRCUMFLEX_CENTRE, H_RADIUS, *H_FILLED_HALF); s.dot(H_CIRCUMFLEX_DOT)
@glyph('moonH.ring')       # ss03: H as a plain ring (fakoo, 1927 key, old poster)
def _(s): s.ring((XM, YM), 190)

# Old-style digits, "System 1" (Everson 1BED2-1BED9; 0 = O, 1 = I) --------------
def _diag_up(s): s.seg((200, 60), (800, 560))      # "/"
def _diag_dn(s): s.seg((200, 560), (800, 60))      # "\"
@glyph('two.old')
def _(s): _diag_dn(s); s.seg((200, 560), (380, 560))   # \ + horizontal tick, top left
@glyph('three.old')
def _(s): _diag_dn(s); s.seg((200, 560), (200, 740))   # \ + vertical tick, top left
@glyph('four.old')
def _(s): _diag_up(s); s.seg((200, 60), (200, 240))    # / + vertical tick, bottom left
@glyph('five.old')
def _(s): _diag_up(s); s.seg((200, 60), (380, 60))     # / + horizontal tick, bottom left
@glyph('six.old')
def _(s): _diag_up(s); s.seg((800, 560), (620, 560))   # / + horizontal tick, top right
@glyph('seven.old')
def _(s): _diag_up(s); s.seg((800, 560), (800, 380))   # / + vertical tick, top right
@glyph('eight.old')
def _(s): _diag_dn(s); s.seg((800, 60), (800, 240))    # \ + vertical tick, bottom right
@glyph('nine.old')
def _(s): _diag_dn(s); s.seg((800, 60), (620, 60))     # \ + horizontal tick, bottom right

# StaffsMaths digits, "System 3" (Everson 1BEE0-1BEE9): shape + marker dot top left
@glyph('zero.sm')
def _(s): s.ring((590, 320), 270); s.dot((330, 560))
@glyph('one.sm')
def _(s): s.seg((560, Y0), (560, 640)); s.dot((450, 640))
@glyph('two.sm')
def _(s): s.seg((320, 640), (850, 640)); s.seg((430, 640), (430, Y0)); s.seg((740, 640), (740, Y0)); s.dot(DOTPOS)
@glyph('three.sm')
def _(s): s.seg((380, 640), (850, 640)); s.seg((380, 320), (850, 320)); s.poly([(380, Y0), (850, Y0), (850, 640)]); s.dot(DOTPOS)
@glyph('four.sm')
def _(s): s.poly([(340, Y0), (340, 640), (850, 640), (850, Y0), (340, Y0)]); s.dot(DOTPOS)
@glyph('five.sm')
def _(s): s.poly([(340, Y0), (340, 640), (850, 640), (850, Y0), (340, Y0)]); s.seg((340, 640), (850, Y0)); s.dot(DOTPOS)
@glyph('six.sm')
def _(s): s.poly([(400, 640), (400, Y0), (850, Y0)]); s.dot((760, 40), s.dot_r * 1.45); s.dot(DOTPOS)
@glyph('seven.sm')
def _(s): s.poly([(340, 640), (850, Y0), (340, Y0)]); s.dot(DOTPOS)
@glyph('eight.sm')
def _(s): s.poly([(340, 640), (850, 640), (340, Y0), (850, Y0), (340, 640)]); s.dot(DOTPOS)
@glyph('nine.sm')
def _(s): s.poly([(850, Y0), (850, 640), (340, 640), (340, 360), (850, 360)]); s.dot(DOTPOS)

# ss07: Arabic figures, used 1880-1937 (The Moon System, Regency Press, 1962, p. 8; the plate is
# Figure 4.22 of Fulas 2021). Simplified embossed line forms, not a Latin font's print digits: the 4
# is open-topped, the 7 has no crossbar, the 0 is a plain circle (composed of moonO, as the 1 is of
# moonI; see COMPOSITES). Reconstructed from the description and the photographed plate, not traced
# from a measured chart: the repository holds no image of the plate.
# Each figure is a list of Shape calls: (method, *arguments, optional keyword dict).
FIGURES_1880 = {
    'two': [('arc', (500, 520), 180, -40, 160, {'cap0': False}),      # top bowl, diagonal, base bar
            ('poly', [(638, 404), (250, Y0), (750, Y0)]), ('joint', (638, 404))],
    'three': [('arc', (500, 530), 170, -90, 150, {'cap0': False}),    # two bowls open to the left
              ('arc', (500, 180), 180, -150, 90, {'cap1': False}), ('joint', (500, 360))],
    'four': [('poly', [(280, Y1), (280, 250), (760, 250)]),            # open top: the arm stops short
             ('seg', (620, Y1), (620, Y0))],
    'five': [('poly', [(730, Y1), (320, Y1), (310, 380)]),             # top bar, short stem, lower bowl
             ('arc', (480, 235), 225, -145, 140, {'cap1': False}), ('joint', (310, 380))],
    'six': [('ring', (500, 220), 220), ('arc', (720, 220), 440, 95, 180)],     # curve into a lower loop
    'seven': [('poly', [(250, Y1), (750, Y1), (400, Y0)])],                    # no crossbar
    'eight': [('ring', (500, 535), 165), ('ring', (500, 185), 185)],           # lower loop larger
    'nine': [('ring', (500, 480), 220), ('arc', (280, 480), 440, -85, 0)],     # the 6 turned half a turn
}


def _figure(calls):
    def draw(s):
        for method, *args in calls:
            kwargs = args.pop() if isinstance(args[-1], dict) else {}
            getattr(s, method)(*args, **kwargs)
    return draw


for _digit, _calls in FIGURES_1880.items():
    glyph(f'{_digit}.fig')(_figure(_calls))

# ss05: Moonwriter forms (fakoo Img04): letters traced in the writing square of the Possum Moonwriter,
# so angles become "diagonal + one straight side" and C/D become three-quarter circles.
@glyph('moonA.mw')
def _(s): s.poly([(X0, Y0), (X1, Y1), (X1, 450)])
@glyph('moonB.mw')
def _(s): s.seg((X0, Y1), (X0, YM), cap2=False); s.arc((XM, YM), 350, 180, 360, cap0=False, cap1=False); s.joint((X0, YM)); s.seg((X1, YM), (X1, 480), cap1=False); s.joint((X1, YM))
@glyph('moonC.mw')
def _(s): s.arc((XM, YM), 350, 45, 315)
@glyph('moonD.mw')
def _(s): s.arc((XM, YM), 350, -135, 135)
@glyph('moonF.mw')
def _(s): s.seg((X0, Y0), (X0, YM), cap2=False); s.arc((XM, YM), 350, 0, 180, cap0=False, cap1=False); s.joint((X0, YM)); s.seg((X1, YM), (X1, 250), cap1=False); s.joint((X1, YM))
@glyph('moonG.mw')
def _(s): s.seg((X1, Y0), (X1, YM), cap2=False); s.arc((XM, YM), 350, 0, 180, cap0=False, cap1=False); s.joint((X1, YM)); s.seg((X0, YM), (X0, 250), cap1=False); s.joint((X0, YM))
@glyph('moonJ.mw')
def _(s): s.seg((X1, Y1), (X1, YM), cap2=False); s.arc((XM, YM), 350, 180, 360, cap0=False, cap1=False); s.joint((X1, YM)); s.seg((X0, YM), (X0, 480), cap1=False); s.joint((X0, YM))
@glyph('moonK.mw')
def _(s): s.seg((X0, Y1), (X1, Y1), cap1=False); s.seg((X0, Y1), (X1, Y0), cap1=False); s.joint((X0, Y1))
@glyph('moonU.mw')
def _(s): s.seg((X0, Y1), (X0, YM), cap2=False); s.arc((XM, YM), 350, 180, 360, cap0=False, cap1=False); s.seg((X1, YM), (X1, Y1), cap1=False); s.joint((X0, YM)); s.joint((X1, YM))
@glyph('moonV.mw')
def _(s): s.poly([(X0, Y1), (X0, Y0), (X1, Y1)])
@glyph('moonW.mw')
def _(s): s.seg((X0, Y0), (X0, YM), cap2=False); s.arc((XM, YM), 350, 0, 180, cap0=False, cap1=False); s.seg((X1, YM), (X1, Y0), cap1=False); s.joint((X0, YM)); s.joint((X1, YM))
@glyph('moonX.mw')
def _(s): s.poly([(X0, Y1), (X1, Y0), (X0, Y0)])
# ss06: H as a solid dot, the form of the 1877 "Specimens" sheet (collides with comma/apostrophe; historical only)
@glyph('moonH.dot1877')
def _(s): s.dot((XM, YM), 115)

# Guide brackets for boustrophedon lines (Everson 1BEFC-1BEFF) ------------------
# Taller than the letters (they span the line gap) so they are not confused with F, G, B, J.
@glyph('moonGuideTopLeft', '⎛')        # like ⎛: joins the end of a line to the next, left side
def _(s): s.seg((X0, -200), (X0, 500), cap2=False); s.arc((450, 500), 300, 90, 180, cap1=False); s.joint((X0, 500))
@glyph('moonGuideBottomLeft', '⎝')     # like ⎝
def _(s): s.seg((X0, 900), (X0, 200), cap2=False); s.arc((450, 200), 300, 180, 270, cap0=False); s.joint((X0, 200))
@glyph('moonGuideTopRight', '⎞')       # like ⎞
def _(s): s.seg((X1, -200), (X1, 500), cap2=False); s.arc((550, 500), 300, 0, 90, cap0=False); s.joint((X1, 500))
@glyph('moonGuideBottomRight', '⎠')    # like ⎠
def _(s): s.seg((X1, 900), (X1, 200), cap2=False); s.arc((550, 200), 300, -90, 0, cap1=False); s.joint((X1, 200))

# ---------------------------------------------------------------- composite glyphs
# name -> list of base glyphs drawn side by side (advance = n * ADV)
COMPOSITES = {
    # digits: letter shape (1 cell) and the version with the numeral sign (2 cells)
    'one': ['moonA'], 'two': ['moonB'], 'three': ['moonC'], 'four': ['moonD'], 'five': ['moonE'],
    'six': ['moonF'], 'seven': ['moonG'], 'eight': ['moonH'], 'nine': ['moonI'], 'zero': ['moonJ'],
    'one.num': ['moonNumSign', 'moonA'], 'two.num': ['moonNumSign', 'moonB'], 'three.num': ['moonNumSign', 'moonC'],
    'four.num': ['moonNumSign', 'moonD'], 'five.num': ['moonNumSign', 'moonE'], 'six.num': ['moonNumSign', 'moonF'],
    'seven.num': ['moonNumSign', 'moonG'], 'eight.num': ['moonNumSign', 'moonH'], 'nine.num': ['moonNumSign', 'moonI'],
    'zero.num': ['moonNumSign', 'moonJ'],
    'sterling': ['moonL', 'moonNumSign'],          # pound sign = L + numeral sign
    'moonDecimal': ['moonHyphen'],                 # decimal point = hyphen
    'quotedbl': ['moonParenLeft'],                 # quotation marks = the parenthesis triangles (decision C2)
    'quotedbl.close': ['moonParenRight'],
    'zero.old': ['moonO'], 'one.old': ['moonI'],   # System 1: 0 = O, 1 = I
    'eight.ring': ['moonH.ring'], 'eight.num.ring': ['moonNumSign', 'moonH.ring'],   # ss03
    # ss07: the 1880-1937 Arabic figures. 0 is the letter O and 1 the letter I, so the run keeps the
    # numeral sign before its first digit; the 1962 source does not say whether books of that period
    # used one, so this is the font's addition (docs/font-reference.md, ss07).
    'zero.fig': ['moonO'], 'one.fig': ['moonI'],
    **{f'{d}.num.fig': ['moonNumSign', {'zero': 'moonO', 'one': 'moonI'}.get(d, f'{d}.fig')]
       for d in ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine']},
    'ae': ['moonA', 'moonE'], 'oe': ['moonO', 'moonE'], 'ue': ['moonU', 'moonE'], 'ss': ['moonS', 'moonS'],  # umlauts (fakoo)
    'a_colon': ['moonColon', 'moonA'],             # Swedish: :A = ä (Everson)
    # pence: P + numeral sign + digit (RNIB sheet); produced by the PENCE lookup for '5p', '50p'
    **{f'{d}.pence': ['moonP', 'moonNumSign', l] for d, l in zip(['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine'], ['moonJ', 'moonA', 'moonB', 'moonC', 'moonD', 'moonE', 'moonF', 'moonG', 'moonH', 'moonI'])},
    'ng': ['moonN', 'moonG'], 'ij': ['moonI', 'moonJ'],   # ŋ, ĳ
    # extensions for print symbols with no attested Moon sign (see README "Extensions"):
    'plusminus': ['moonPlus', 'moonHyphen'],                                   # ± = plus, minus
    'onequarter': ['moonNumSign', 'moonA', 'moonSolidus', 'moonD'],            # ¼ = #1/4
    'onehalf': ['moonNumSign', 'moonA', 'moonSolidus', 'moonB'],               # ½ = #1/2
    'threequarters': ['moonNumSign', 'moonC', 'moonSolidus', 'moonD'],         # ¾ = #3/4
    'euro': ['moonE', 'moonNumSign'], 'yen': ['moonY', 'moonNumSign'],         # currency = letter + numeral sign, after £ = L#
    'cent': ['moonC', 'moonNumSign'], 'dong': ['moonD', 'moonNumSign'], 'lira': ['moonT', 'moonNumSign'],
    'copyright': ['moonParenLeft', 'moonC', 'moonParenRight'],                 # © = (C)
    'registered': ['moonParenLeft', 'moonR', 'moonParenRight'],                # ® = (R)
    'trademark': ['moonT', 'moonM'],                                           # ™ = TM
    'at': ['moonA', 'moonT'],                                                  # @ = AT
}
for _w, _abbr in ABBREVS.items():                                   # about -> AB etc.
    COMPOSITES[_w] = [LETTER[c] for c in _abbr]
for _s, _c in SUFFIXES.items():                                     # -ing -> :G etc.
    COMPOSITES['suf_' + _s] = ['moonColon', LETTER[_c]]
for _w in COMPOUNDABLE:                                             # know + suffix -> K- + suffix
    COMPOSITES[_w + '.hy'] = [WORDSIGNS[_w], 'moonHyphen']

# Stylistic-set variants of the composites. A stylistic set that only reached single letters would
# change "A" but not the A inside "about" (review F10), so every composite containing an affected
# letter gets its own variant and the feature substitutes the composite as a whole.
SS_VARIANTS = {
    '.mw': {f'moon{c}': f'moon{c}.mw' for c in 'ABCDFGJKUVWX'} | {'moonH': 'moonH.ring'},
    '.h1877': {'moonH': 'moonH.dot1877'},
}


def add_ss_variants(names):
    """Adds the stylistic-set variant of each named composite that contains an affected letter."""
    for suffix, mapping in SS_VARIANTS.items():
        for name in names:
            parts = COMPOSITES[name]
            if any(part in mapping for part in parts):
                COMPOSITES[name + suffix] = [mapping.get(part, part) for part in parts]


add_ss_variants(list(COMPOSITES))


COMPOSITE_CMAP = {'0': 'zero', '1': 'one', '2': 'two', '3': 'three', '4': 'four', '5': 'five', '6': 'six',
                  '7': 'seven', '8': 'eight', '9': 'nine', '£': 'sterling', '"': 'quotedbl',
                  'ä': 'ae', 'ö': 'oe', 'ü': 'ue', 'Ä': 'ae', 'Ö': 'oe', 'Ü': 'ue',
                  'ß': 'ss', 'å': 'moonAstroke', 'Å': 'moonAstroke',
                  # letters without a canonical decomposition
                  'æ': 'ae', 'Æ': 'ae', 'œ': 'oe', 'Œ': 'oe', 'ø': 'oe', 'Ø': 'oe', 'ð': 'moonThe', 'Ð': 'moonThe',
                  'þ': 'moonThe', 'Þ': 'moonThe', 'ł': 'moonL', 'Ł': 'moonL', 'đ': 'moonD', 'Đ': 'moonD',
                  'ħ': 'moonH', 'Ħ': 'moonH', 'ŋ': 'ng', 'Ŋ': 'ng', 'ı': 'moonI', 'İ': 'moonI', 'ȷ': 'moonJ', 'ſ': 'moonS',
                  'ĸ': 'moonK', 'ĉ': 'moonCH', 'Ĉ': 'moonCH', 'ĳ': 'ij', 'Ĳ': 'ij', 'ŧ': 'moonT', 'Ŧ': 'moonT',
                  # African Latin letters fall back to the letter they are drawn from, as accented
                  # letters fall back to their base (owner, 2026-12-02, #54); the modifier letter
                  # apostrophe is the apostrophe sign
                  'ɛ': 'moonE', 'Ɛ': 'moonE', 'ɔ': 'moonO', 'Ɔ': 'moonO', 'ɲ': 'moonN', 'Ɲ': 'moonN',
                  'ɓ': 'moonB', 'Ɓ': 'moonB', 'ɗ': 'moonD', 'Ɗ': 'moonD', 'ƙ': 'moonK', 'Ƙ': 'moonK',
                  'ƴ': 'moonY', 'Ƴ': 'moonY', 'ʼ': 'moonApostrophe',
                  # typographic punctuation -> the Moon signs
                  '‐': 'moonHyphen', '‑': 'moonHyphen', '‒': 'moonHyphen', '–': 'moonHyphen', '—': 'moonHyphen',
                  '―': 'moonHyphen', '‘': 'moonApostrophe', '’': 'moonApostrophe', '‚': 'moonApostrophe',
                  '‛': 'moonApostrophe', '“': 'quotedbl', '”': 'quotedbl.close', '„': 'quotedbl',
                  '«': 'quotedbl', '»': 'quotedbl.close', '‹': 'quotedbl', '›': 'quotedbl.close',
                  '¿': 'moonQuestion', '¡': 'moonExclam', '[': 'moonParenLeft', ']': 'moonParenRight',
                  '{': 'moonParenLeft', '}': 'moonParenRight', '•': 'moonMiddleDot', '‧': 'moonMiddleDot',
                  # Greek punctuation and tonos-less fallbacks are handled below; Arabic digits and punctuation too
                  '،': 'moonComma', '؛': 'moonComma', '؟': 'moonQuestion', '\u037e': 'moonQuestion', '\u0387': 'moonComma', '№': 'moonNumSign',   # Greek question mark, ano teleia
                  # print symbols (extensions, see README): minus = hyphen (fakoo pairs + and -), times = X, divide = solidus
                  '−': 'moonHyphen', '×': 'moonX', '÷': 'moonSolidus', '±': 'plusminus', '¼': 'onequarter', '½': 'onehalf',
                  '¾': 'threequarters', '<': 'moonParenLeft', '|': 'moonVerse', '\\': 'moonSolidus', '*': 'moonMiddleDot',
                  '€': 'euro', '¥': 'yen', '¢': 'cent', '₫': 'dong', '₺': 'lira', '©': 'copyright', '®': 'registered',
                  '™': 'trademark', '@': 'at', '§': 'ss', '¶': 'moonVerse', '°': 'moonApostrophe', 'µ': 'moonM',
                  'ẞ': 'ss', 'ª': 'moonA', 'º': 'moonO',                                   # capital sharp s, ordinal indicators
                  # Arabic punctuation and Persian/Urdu letters, mapped by shape like Everson's table (ب = T bar, ج = C ...)
                  '٪': 'moonSolidus', '؉': 'moonSolidus', '؍': 'moonSolidus', '٫': 'moonDecimal', '٬': 'moonComma',
                  '٭': 'moonMiddleDot', '۔': 'moonFullStop', '﴾': 'moonParenLeft', '﴿': 'moonParenRight',
                  'ٯ': 'moonZ', 'پ': 'moonT', 'چ': 'moonC', 'ژ': 'moonY',
                  # Urdu retroflex letters take the sign of the letter they are drawn from (#54)
                  'ٹ': 'moonS', 'ڈ': 'moonE', 'ڑ': 'moonL', 'ڜ': 'moonA', 'ڢ': 'moonN', 'ڤ': 'moonN',
                  'ڥ': 'moonN', 'ڧ': 'moonZ', 'ڨ': 'moonZ', 'گ': 'moonAnd',
                  # Greek letter symbols: ϐ β, ϑ θ, ϒ Υ, ϕ φ, ϖ π, ϗ kai (= and)
                  'ϐ': 'moonB', 'ϑ': 'moonThe', 'ϒ': 'moonU', 'ϓ': 'moonU', 'ϔ': 'moonU', 'ϕ': 'moonF', 'ϖ': 'moonP',
                  'ϗ': 'moonAnd', 'Ϗ': 'moonAnd',
                  'ؤ': 'moonO', 'ئ': 'moonQ', 'ک': 'moonAnd', 'ی': 'moonQ', 'ھ': 'moonH', 'ہ': 'moonH', 'ے': 'moonQ',
                  # Cyrillic beyond Russian (conjectured from Everson's shape rule: Е = L, Г = E, У = S)
                  'Є': 'moonL', 'є': 'moonL', 'Ї': 'moonI', 'ї': 'moonI', 'Ґ': 'moonE', 'ґ': 'moonE',
                  'Ў': 'moonS', 'ў': 'moonS', 'Ј': 'moonJ', 'ј': 'moonJ', 'Ѣ': 'moonL', 'ѣ': 'moonL',
                  'Ѳ': 'moonF', 'ѳ': 'moonF', 'Ѵ': 'moonI', 'ѵ': 'moonI'}
# Characters that are simply not written in Moon: zero-width 'nothing'. Combining marks, format
# controls and the ASCII circumflex and tilde, which no Moon source gives a sign to. The soft hyphen
# U+00AD is not mapped at all: a font that maps it is asked to draw it, and Google Fonts asks that
# it stay out of the cmap so applications handle it themselves (fontbakery soft_hyphen; owner,
# 2026-12-02, #54).
# The legacy spacing accents ` ´ ¨ ¯ ¸ ˜ ˘ ˙ ˚ ˛ ˝ of GF Latin Core are not among them: they have
# no Moon sign, and applications use them as ordinary punctuation, so each takes the empty cell of
# the space glyph rather than vanish (owner, 2026-12-02, #54), as an accented letter falls back to
# its base letter.
# The line and paragraph separators U+2028 and U+2029 break a line in an application and draw
# nothing, so they take 'nothing' too (fontspector googlefonts/separator_glyphs, #54).
NOTHING = [0x5E, 0x7E, 0x200B, 0x200C, 0x200D, 0x200E, 0x200F, 0x2028, 0x2029, 0x2060, 0xFEFF,
           0x653, 0x654, 0x655, 0x1FBD, 0x1FBF, 0x1FC0, 0x1FC1, 0x1FCD, 0x1FCE, 0x1FCF, 0x1FDD, 0x1FDE, 0x1FDF, 0x1FED, 0x1FEE, 0x1FEF, 0x1FFD, 0x1FFE] + \
          list(range(0x64B, 0x653)) + [0x670] + list(range(0x300, 0x370))
SPACES = list(range(0x2000, 0x200B)) + [0x202F, 0x205F, 0x3000]
# ˆ U+02C6 and ˇ U+02C7 are letters to Unicode, so they draw the 'accentMark' glyph instead, as the
# tatweel does.
LEGACY_ACCENTS = [0x60, 0xA8, 0xAF, 0xB4, 0xB8, 0x2D8, 0x2D9, 0x2DA, 0x2DB, 0x2DC, 0x2DD]

# Arabic positional forms (#54). Moon writes each Arabic letter as one sign that never joins (§8 of
# the catalogue), so the initial, medial and final forms are the isolated sign itself: one-part
# composites, reached by the init, medi and fina features. A shaper then finds the forms an Arabic
# font must have (googlefonts/glyphsets/shape_languages) and a reader feels no difference.
ARABIC_FORMS = ('init', 'medi', 'fina')
ARABIC_LETTER_GLYPHS = sorted({glyph for ch, glyph in [*ARABIC.items(), *COMPOSITE_CMAP.items()]
                               if 0x600 <= ord(ch) <= 0x6FF and unicodedata.category(ch) == 'Lo'})
for _glyph in ARABIC_LETTER_GLYPHS:
    for _form in ARABIC_FORMS:
        COMPOSITES[f'{_glyph}.{_form}'] = [_glyph]
add_ss_variants([f'{g}.{f}' for g in ARABIC_LETTER_GLYPHS for f in ARABIC_FORMS])


def build_cmap():
    cmap = {0x20: 'space', 0xA0: 'space'}
    for name, (fn, cps) in G.items():
        for c in cps:
            cmap[ord(c)] = name
    for c, name in COMPOSITE_CMAP.items():
        cmap[ord(c)] = name
    for cp in NOTHING: cmap[cp] = 'nothing'
    for cp in SPACES + LEGACY_ACCENTS: cmap[cp] = 'space'
    # Arabic-Indic and Eastern Arabic-Indic digits -> the same digit glyphs (numeral sign added by ccmp)
    for i, d in enumerate(['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine']):
        cmap[0x660 + i] = d; cmap[0x6F0 + i] = d
    # Latin letters with diacritics (Latin-1, Extended-A/B, Extended Additional) fall back to the base letter
    for cp in list(range(0xC0, 0x250)) + list(range(0x1E00, 0x1F00)):
        if cp in cmap:
            continue
        base = unicodedata.normalize('NFD', chr(cp))[0].lower()
        if 'a' <= base <= 'z':
            cmap[cp] = 'moon' + base.upper()
    # Other scripts (Everson N4128 p. 3 and the 1877 "Specimens" sheet)
    for ch, g in GREEK.items(): cmap[ord(ch)] = g
    for lo, up in GREEK_LOWER.items(): cmap[ord(lo)] = GREEK[up]
    for cp in list(range(0x386, 0x3D0)) + list(range(0x1F00, 0x2000)):   # tonos, dialytika and polytonic Greek -> base letter
        if cp in cmap: continue
        base = unicodedata.normalize('NFD', chr(cp))[0]
        if ord(base) in cmap: cmap[cp] = cmap[ord(base)]
        elif base == 'ι' or base == 'ͅ': cmap[cp] = 'moonI'   # prosgegrammeni / iota subscript
    for ch, g in CYRILLIC.items():
        cmap[ord(ch)] = g
        cmap[ord(ch.lower())] = g
    for ch, g in ARMENIAN.items():
        cmap[ord(ch)] = g
        cmap[ord(ch.lower())] = g
    for ch, g in ARABIC.items(): cmap[ord(ch)] = g
    return cmap


def all_paths(stroke=STROKE, dot_r=DOT_R):
    """(name, pathops.Path, advance) for every glyph, in glyph order (without .notdef and space)."""
    out = []
    for name, (fn, cps) in G.items():
        s = Shape(stroke=stroke, dot_r=dot_r); fn(s)
        out.append((name, s.build(), ADV))
    for name, parts in COMPOSITES.items():
        s = Shape(stroke=stroke, dot_r=dot_r)
        for i, part in enumerate(parts):
            s.ox = i * ADV
            G[part][0](s)
        out.append((name, s.build(), ADV * len(parts)))
    return out


_family_extent = None


def family_ink_extent():
    """The vertical extent of the heaviest weight, in font units.

    usWinAscent and usWinDescent have to be identical across a family and cover every member, or
    Windows clips one weight and fontbakery's family check fails. The heaviest stroke draws the
    largest box, so the family's box is Bold's box, and every weight is given it.
    """
    global _family_extent
    if _family_extent is None:
        stroke, dot_r, _ = WEIGHTS['Bold']
        bounds = [p.bounds for _, p, _ in all_paths(stroke, dot_r) if p.bounds]
        _family_extent = (max(b[3] for b in bounds), min(b[1] for b in bounds))
    return _family_extent


# googlefonts/vertical_metrics asks hhea ascender + |descender| + lineGap to be at least 1.2 UPM,
# with no line gap (#54).
LINE_MIN = 1.2 * UPM


def vertical_metrics(ink_top, ink_bottom):
    """(ascender, descender) for hhea, OS/2 typo and OS/2 win alike: the ink extent, widened
    evenly to a line of at least LINE_MIN. One set of values, so every application spaces lines the
    same, and the win values still contain every drawn pixel."""
    ascender, descender = int(math.ceil(ink_top)), int(math.ceil(-ink_bottom))
    short = max(0, int(math.ceil(LINE_MIN)) - ascender - descender)
    return ascender + short - short // 2, -(descender + short // 2)


def notdef_path():
    """The .notdef box. Every variant draws it, because a blank .notdef hides missing characters."""
    p = pathops.Path(); pen = p.getPen()
    # counter-clockwise, the PostScript direction every other outline has; TrueType reverses it
    pen.moveTo((X0, Y0)); pen.lineTo((X1, Y0)); pen.lineTo((X1, Y1)); pen.lineTo((X0, Y1)); pen.closePath()
    return p


def build(out_path, fea_path=None, style='Regular'):
    """Compiles one static instance with CFF outlines, the font ufo.write_ufo reads back.

    It is a working file in build/, never published: gftools builds the fonts in fonts/ from the
    UFO written from it, so the repository holds the files Google Fonts builds (#54).
    """
    stroke, dot_r, weight_class = WEIGHTS[style]
    psname = ps_name(style)
    order = ['.notdef', 'space'] + list(G.keys()) + list(COMPOSITES.keys())
    fb = FontBuilder(UPM, isTTF=False)
    fb.setupGlyphOrder(order)
    fb.setupCharacterMap(build_cmap())
    outlines, metrics = {}, {}

    def emit(name, path, adv):
        outlines[name] = compile_outline(path, adv)
        metrics[name] = (adv, 0)   # the bearing is set from the compiled outline below
        if name == 'nothing':
            metrics[name] = (0, 0)      # zero advance: ignorable characters take no cell

    emit('.notdef', notdef_path(), ADV)
    emit('space', pathops.Path(), ADV); metrics['space'] = (ADV, 0)
    paths = all_paths(stroke, dot_r)
    for name, path, adv in paths:
        emit(name, path, adv)

    fb.setupCFF(psname, {'FullName': f'{FAMILY} {style}', 'FamilyName': FAMILY, 'Weight': style,
                         'version': VERSION}, outlines, {})
    set_left_bearings(fb.font, metrics)
    fb.setupHorizontalMetrics(metrics)
    # usWin* must contain every drawn pixel, or clipping follows on Windows. The guide brackets of
    # the boustrophedon marks reach beyond the 700-unit body, so the values are measured rather than
    # assumed, and measured on the whole family, not on this weight, because they must be equal
    # across it. hhea and the typo metrics take the same values (vertical_metrics).
    ascender, descender = vertical_metrics(*family_ink_extent())
    fb.setupHorizontalHeader(ascent=ascender, descent=descender, lineGap=0)
    # RIBBI style linking: only Regular and Bold may sit in the family named by name ID 1, so Light
    # gets its own legacy family and the typographic names (16/17) rejoin the three weights. Regular
    # and Bold carry no 16/17, since IDs 1 and 2 already say the same (Google Fonts' naming rules,
    # googlefonts/font_names, #54).
    ribbi = style in ('Regular', 'Bold')
    names = dict(name_table(style),
                 familyName=FAMILY if ribbi else f'{FAMILY} {style}',
                 styleName=style if ribbi else 'Regular')
    if not ribbi:
        names.update(typographicFamily=FAMILY, typographicSubfamily=style)
    fb.setupNameTable(names, mac=False)   # Windows records only; Macintosh records are obsolete
    fb.setupOS2(sTypoAscender=ascender, sTypoDescender=descender, sTypoLineGap=0,
                usWinAscent=ascender, usWinDescent=-descender,
                sxHeight=350, sCapHeight=700, fsType=0, usWeightClass=weight_class, version=4,
                achVendID=VENDOR_ID,
                fsSelection=(0x20 if style == 'Bold' else 0x40) | 0x80,             # BOLD or REGULAR, + USE_TYPO_METRICS
                ulCodePageRange1=(1 << 0) | (1 << 2) | (1 << 3) | (1 << 6),        # Latin 1, Cyrillic, Greek, Arabic
                # PANOSE Latin Pictorial (5): the font draws signs, not Latin text, and in that
                # family the fourth digit is spacing, 3 = monospaced. The other digits describe
                # pictorial features no Moon sign has, so they say "any" (owner, 2026-12-02, #54).
                panose=dict(bFamilyType=5, bSerifStyle=0, bWeight=0, bProportion=3, bContrast=0,
                            bStrokeVariation=0, bArmStyle=0, bLetterForm=0, bMidline=0, bXHeight=0))
    # From OS/2 version 3 the spec defines this as the mean of every positive advance, so it is
    # derived from hmtx rather than declared. It used to be the cell width, on the reasoning that
    # Windows GDI reads it as the step of a monospaced font — but this family has never been tested
    # on Windows or DirectWrite, so that was an untested benefit paid for with a certain deviation
    # from the spec. The composites make the mean well above the 1000 a cell is; a consumer
    # that wants the step should read an advance, which is what the grid actually promises.
    fb.font['OS/2'].recalcAvgCharWidth(fb.font)
    fb.font['head'].fontRevision = float(VERSION)
    fb.font['head'].macStyle = 1 if style == 'Bold' else 0
    fb.font['head'].created = fb.font['head'].modified = timestampSinceEpoch(BUILD_EPOCH)
    # Fixed pitch: every advance is one cell, except the composites, which are a whole number of cells,
    # and the ignorable glyph, which is zero. The grid is the design, so the flag states it.
    fb.setupPost(isFixedPitch=1)
    if fea_path and os.path.exists(fea_path):
        from fontTools.feaLib.builder import addOpenTypeFeatures
        addOpenTypeFeatures(fb.font, fea_path)
    fb.save(out_path)
    print('wrote', out_path, 'glyphs:', len(order))


def compile_outline(path, adv):
    """A CFF charstring (cubic) of one path."""
    pen = T2CharStringPen(adv, None)
    path.draw(pen)
    return pen.getCharString()


def set_left_bearings(font, metrics):
    """Sets each left side bearing in `metrics` to the xMin of the outline the font stores.

    The charstrings' whole units round differently from the path, so the bearing is read from the
    compiled outline table, never from the path (#85). Call it after setupCFF.
    """
    charstrings = font['CFF '].cff.topDictIndex[0].CharStrings
    for name, (advance, _) in metrics.items():
        bounds = charstrings[name].calcBounds(charstrings)
        metrics[name] = (advance, bounds[0] if bounds else 0)


if __name__ == '__main__':
    # Python draws the outlines and writes the UFO sources; `make fonts` then builds every binary
    # in fonts/ from them with gftools, the build Google Fonts runs (#54). The CFF font compiled
    # here only carries the outlines and the tables into the UFO, so it stays in build/.
    here = os.path.dirname(os.path.abspath(__file__))
    fea = os.path.join(here, 'moon.fea')
    os.makedirs(WORK_DIR, exist_ok=True)
    styles = sys.argv[1:] or list(WEIGHTS)
    for style in styles:
        otf = os.path.join(WORK_DIR, f'{ps_name(style)}.otf')
        build(otf, fea, style=style)
        # The UFO source of this weight, read back from the font just compiled (#85)
        ufo.write_ufo(os.path.join(here, ps_name(style) + '.ufo'), otf, open(fea, encoding='utf-8').read())
        print('wrote', ps_name(style) + '.ufo')
    ufo.write_designspace(os.path.join(here, PSNAME.split('-')[0] + '.designspace'), FAMILY,
                          [(f'{ps_name(style)}.ufo', style, WEIGHTS[style][2]) for style in WEIGHTS])
