"""Writes the UFO and designspace sources from the Python build (#85).

The Python builders stay the source of truth: they draw every outline and compile the fonts. This
module only writes what they drew into the source formats font tooling expects, so `gftools builder
sources/config.yaml` (fontmake underneath) can build the families without running this repository's
code. Google Fonts accepts no other source format without them (gf-guide, onboarding).

Everything is read back from the CFF font the builder has just compiled, not restated here, so the
UFO cannot drift from the binary it describes. The outlines are that font's charstrings, cubic and
in whole units; quadratic UFO outlines are flagged in Google Fonts review (google/fonts#10635), and
fontmake converts them itself for TrueType.

The files are rewritten whole on every build and committed; `make validate` proves the committed
copies are what the builders write.
"""
import datetime
import os
import shutil

from fontTools.designspaceLib import AxisDescriptor, DesignSpaceDocument, InstanceDescriptor, SourceDescriptor
from fontTools.pens.pointPen import SegmentToPointPen
from fontTools.ttLib import TTFont
from fontTools.ufoLib import UFOWriter

# The glyph names are the ones the committed fonts carry; fontmake would otherwise rename them to
# production names and the gftools build would not compare with the Python one.
KEEP_NAMES = 'com.github.googlei18n.ufo2ft.useProductionNames'

WINDOWS = 3                          # the name records the builders write: Windows only
UFO_VERSION = 3
TRUETYPE_EPOCH = datetime.datetime(1904, 1, 1)   # head.created counts seconds from it
# fsSelection bits 0 (italic), 5 (bold) and 6 (regular) follow styleMapStyleName; the UFO stores the rest
STYLE_MAP_BITS = (0, 5, 6)
FLAG_BITS = 16                       # fsSelection and fsType are 16-bit fields
MINOR_DIGITS = 3
CODE_PAGE_BITS = 32                  # ulCodePageRange1
# name ID of each fontinfo field that copies one record (OpenType name table, section "Name IDs")
COPYRIGHT = 0
FAMILY = 1
SUBFAMILY = 2
UNIQUE_ID = 3
FULL_NAME = 4
VERSION = 5
PS_NAME = 6
TYPO_FAMILY = 16
TYPO_SUBFAMILY = 17
NAME_FIELDS = {
    'openTypeNameManufacturer': 8, 'openTypeNameDesigner': 9, 'openTypeNameDescription': 10,
    'openTypeNameManufacturerURL': 11, 'openTypeNameDesignerURL': 12, 'openTypeNameLicense': 13,
    'openTypeNameLicenseURL': 14, 'openTypeNamePreferredFamilyName': TYPO_FAMILY,
    'openTypeNamePreferredSubfamilyName': TYPO_SUBFAMILY,
}


class _Glyph:
    def __init__(self, width, unicodes):
        self.width = width
        self.unicodes = unicodes


class _Info:
    pass


def _names(font):
    return {r.nameID: str(r) for r in font['name'].names if r.platformID == WINDOWS}


def _info(font):
    """fontinfo.plist values, read from the compiled font's tables."""
    head, hhea, os2, post = font['head'], font['hhea'], font['OS/2'], font['post']
    names = _names(font)
    version = names[VERSION].removeprefix('Version ')
    major, minor = version.split('.')
    # ufo2ft reads versionMinor as thousandths (head.fontRevision = major + minor / 1000), so 0.7 is 700
    minor = minor.ljust(MINOR_DIGITS, '0')
    info = _Info()
    values = {
        'familyName': names.get(TYPO_FAMILY, names[FAMILY]),
        'styleName': names.get(TYPO_SUBFAMILY, names[SUBFAMILY]),
        'styleMapFamilyName': names[FAMILY],
        'styleMapStyleName': names[SUBFAMILY].lower(),
        'versionMajor': int(major),
        'versionMinor': int(minor),
        'copyright': names[COPYRIGHT],
        'unitsPerEm': head.unitsPerEm,
        'ascender': os2.sTypoAscender,
        'descender': os2.sTypoDescender,
        'xHeight': os2.sxHeight,
        'capHeight': os2.sCapHeight,
        'italicAngle': post.italicAngle,
        'openTypeHeadCreated': (TRUETYPE_EPOCH + datetime.timedelta(seconds=head.created)
                                ).strftime('%Y/%m/%d %H:%M:%S'),
        'openTypeHheaAscender': hhea.ascent,
        'openTypeHheaDescender': hhea.descent,
        'openTypeHheaLineGap': hhea.lineGap,
        'openTypeNameVersion': names[VERSION],
        'openTypeNameUniqueID': names[UNIQUE_ID],
        'openTypeOS2WeightClass': os2.usWeightClass,
        'openTypeOS2WidthClass': os2.usWidthClass,
        'openTypeOS2Selection': [bit for bit in range(FLAG_BITS)
                                 if os2.fsSelection >> bit & 1 and bit not in STYLE_MAP_BITS],
        'openTypeOS2VendorID': os2.achVendID,
        'openTypeOS2Panose': [getattr(os2.panose, field) for field in (
            'bFamilyType', 'bSerifStyle', 'bWeight', 'bProportion', 'bContrast', 'bStrokeVariation',
            'bArmStyle', 'bLetterForm', 'bMidline', 'bXHeight')],
        'openTypeOS2UnicodeRanges': sorted(os2.getUnicodeRanges()),
        'openTypeOS2CodePageRanges': [bit for bit in range(CODE_PAGE_BITS) if os2.ulCodePageRange1 >> bit & 1],
        'openTypeOS2TypoAscender': os2.sTypoAscender,
        'openTypeOS2TypoDescender': os2.sTypoDescender,
        'openTypeOS2TypoLineGap': os2.sTypoLineGap,
        'openTypeOS2WinAscent': os2.usWinAscent,
        'openTypeOS2WinDescent': os2.usWinDescent,
        'openTypeOS2Type': [bit for bit in range(FLAG_BITS) if os2.fsType >> bit & 1],
        'openTypeOS2SubscriptXSize': os2.ySubscriptXSize,
        'openTypeOS2SubscriptYSize': os2.ySubscriptYSize,
        'openTypeOS2SubscriptXOffset': os2.ySubscriptXOffset,
        'openTypeOS2SubscriptYOffset': os2.ySubscriptYOffset,
        'openTypeOS2SuperscriptXSize': os2.ySuperscriptXSize,
        'openTypeOS2SuperscriptYSize': os2.ySuperscriptYSize,
        'openTypeOS2SuperscriptXOffset': os2.ySuperscriptXOffset,
        'openTypeOS2SuperscriptYOffset': os2.ySuperscriptYOffset,
        'openTypeOS2StrikeoutSize': os2.yStrikeoutSize,
        'openTypeOS2StrikeoutPosition': os2.yStrikeoutPosition,
        'postscriptFontName': names[PS_NAME],
        'postscriptFullName': names[FULL_NAME],
        'postscriptIsFixedPitch': bool(post.isFixedPitch),
        'postscriptUnderlinePosition': post.underlinePosition,
        'postscriptUnderlineThickness': post.underlineThickness,
    }
    values.update({field: names.get(name_id) for field, name_id in NAME_FIELDS.items()})
    for key, value in values.items():
        if value is not None:
            setattr(info, key, value)
    return info


def write_ufo(path, font_path, features):
    """Writes one UFO 3 at `path`, replacing whatever is there.

    font_path the CFF font the builder has just saved: its tables give fontinfo, the characters,
              the advances and the outlines, drawn from its charstrings, so they are cubic and
              land on the font's own points
    features  the OpenType feature source, written whole into features.fea
    """
    font = TTFont(font_path)
    if os.path.exists(path):
        shutil.rmtree(path)
    unicodes = {}
    for codepoint, name in sorted(font.getBestCmap().items()):
        unicodes.setdefault(name, []).append(codepoint)
    hmtx = font['hmtx']
    writer = UFOWriter(path, formatVersion=UFO_VERSION)
    writer.writeInfo(_info(font))
    glyph_set = writer.getGlyphSet()
    outlines = font.getGlyphSet()
    for name in font.getGlyphOrder():
        def draw(point_pen, name=name):
            outlines[name].draw(SegmentToPointPen(point_pen))
        glyph_set.writeGlyph(name, _Glyph(hmtx[name][0], unicodes.get(name, [])), draw)
    glyph_set.writeContents()
    writer.writeLayerContents()
    writer.writeFeatures(features)
    writer.writeLib({'public.glyphOrder': font.getGlyphOrder(), KEEP_NAMES: False})
    writer.close()


def write_designspace(path, family, masters):
    """Writes the designspace of the static weights.

    masters  [(UFO file name, style name, weight class)], lightest first. Each weight is a master
             and an instance at its own location: the weights are drawn separately, with stroke
             widths that do not interpolate point for point, so the family is static, not variable.
    """
    doc = DesignSpaceDocument()
    weights = [weight for _, _, weight in masters]
    doc.addAxis(AxisDescriptor(tag='wght', name='Weight', minimum=min(weights), maximum=max(weights),
                               default=next(w for _, s, w in masters if s == 'Regular')))
    for filename, style, weight in masters:
        doc.addSource(SourceDescriptor(filename=filename, familyName=family, styleName=style,
                                       location={'Weight': weight}))
        psname = f"{family.replace(' ', '')}-{style}"
        doc.addInstance(InstanceDescriptor(familyName=family, styleName=style, location={'Weight': weight},
                                           postScriptFontName=psname, filename=f'instances/{psname}.ufo'))
    doc.write(path)
