"""HarfBuzz shaping, the one way the tools and the tests apply the font's OpenType features.

    open_font(path)                                  (TTFont, HarfBuzz font) for one binary
    shape(font, hbfont, text, lang, features)        [(glyph name, HarfBuzz glyph position)]
    parse_features('calt=0,ss01')                    {'calt': False, 'ss01': True}

Every caller tags the buffer with a language and the script that language is written in, so a
sample shapes the way a document tagged with that language would.
"""
import uharfbuzz as hb
from fontTools.ttLib import TTFont

from tables import LANGUAGE_SCRIPTS


def open_font(path):
    """The fontTools font, for glyph names, and the HarfBuzz font, for shaping, of one binary."""
    return TTFont(path), hb.Font(hb.Face(hb.Blob.from_file_path(path)))


def shape(font, hbfont, text, lang='en', features=None):
    """One (glyph name, position) pair per shaped glyph, in buffer order."""
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    buf.language = lang
    buf.script = LANGUAGE_SCRIPTS.get(lang, 'Latn')
    hb.shape(hbfont, buf, features or {})
    return [(font.getGlyphName(info.codepoint), position)
            for info, position in zip(buf.glyph_infos, buf.glyph_positions)]


def parse_features(spec):
    """A feature list as written on a command line or in a template: 'calt=0,ss01' -> {'calt': False, 'ss01': True}."""
    out = {}
    for part in filter(None, (p.strip() for p in str(spec or '').split(','))):
        tag, _, value = part.partition('=')
        out[tag.strip()] = value.strip().lower() not in ('0', 'off', 'false')
    return out
