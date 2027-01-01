#!/usr/bin/env python3
"""Builds the specimen site: Jinja templates in site/, shaped Moon specimens, into build/site/.

The published page cannot rely on the browser to draw Moon. The contractions are chained contextual
substitutions registered under one language system, and how much of that an engine applies — and
whether it hands the shaper the document language at all — varies between Blink, WebKit and Gecko
and between the platforms each of them runs on. A specimen that renders as plain Latin letters on
someone's phone is worse than no specimen.

So every fixed specimen is shaped here, with the same HarfBuzz the tests use, and written into the
page twice: as live text in the webfont, which is what a reader sees, and as outlines, hidden. A
probe in site.js shows the outlines instead where the browser does not apply the rules (#81).
The two drawings that cannot be text, the boustrophedon figure and the browser check's reference
rows, are PNGs drawn here at 1x, 2x and 3x (tools/raster.py), since an SVG path steps on a 1x
screen.

Templates get these functions and values:

    moon(text, lang='en', features='', weight='Regular')   the specimen: live text and its drawing
    drawn(text, lang='en', features='', weight='Regular')  the specimen as a picture alone, at 1x-3x
    cells(text, ...)                                       how many Moon cells it occupies
    grid(chars, ...)                                       one labelled cell per character
    spec()                                                 the specification table from metadata.json
    font_set()                                             the OTF set as a zip, until a release exists
    figure(name, label)                                    a figure from build/, as a picture
    code(source, language)                                 a code sample, highlighted at build time
    meta                                                   sources/metadata.py itself
    font_facts                                             counts read from the compiled font

Usage: site_assets.py <template-dir> <output-dir>
"""
import os, re, shutil, sys, html, hashlib, json, datetime, urllib.parse
from fontTools.pens.recordingPen import RecordingPen
from fontTools.pens.transformPen import TransformPen
from jinja2 import Environment, FileSystemLoader, StrictUndefined, pass_context
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import get_lexer_by_name
from markupsafe import Markup

import raster

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
ASCENT, DESCENT = 780, 220        # the SVG window, in font units above and below the baseline

sys.path.insert(0, os.path.join(ROOT, 'sources'))
import metadata as md   # noqa: E402
import tables as tb     # noqa: E402  the short forms, so the page cannot disagree with the font
import materials        # noqa: E402  the wanted list, read from docs/materials.md
import build_moon as bm  # noqa: E402  the weight table, so the site cannot invent a weight
from build_moon import UPM  # noqa: E402
from shaping import open_font, parse_features, shape as shape_glyphs  # noqa: E402

_fonts = {}


def load(weight):
    """One TTFont and one HarfBuzz font per weight, kept for the whole run."""
    if weight not in _fonts:
        _fonts[weight] = open_font(bm.font_path(weight))
    return _fonts[weight]


def shape(text, lang, features, weight):
    font, hbfont = load(weight)
    glyphs = shape_glyphs(font, hbfont, text, lang, parse_features(features))
    return font, [name for name, _ in glyphs], [pos.x_advance for _, pos in glyphs]


def number(value):
    """A coordinate as SVG text: a whole number plainly, anything else to a thousandth."""
    return str(int(value)) if value == int(value) else f'{value:.3f}'.rstrip('0')


def outline(names, advances, glyphset):
    """The glyphs as one SVG path, in a window ASCENT above and DESCENT below the baseline.

    The coordinates are flipped and offset as the path is drawn, rather than by a transform on the
    element. Font space runs upwards and SVG space downwards, and a rasteriser that has to apply a
    negative scale before antialiasing gives visibly rougher edges than one handed final numbers.

    One path for the whole line, not one per glyph. Each edge is then antialiased once, in a single
    pass over one compound shape, which is the standard remedy for the artefacts that appear where
    a renderer antialiases many adjacent shapes independently.

    Every command after the first is relative, so a glyph that recurs is the same run of text
    wherever it stands and the page compresses it once: the drawings stay in every page as the
    hidden fallback (#81), and this keeps them from costing what they did when they were shown.
    The outlines are on whole font units, so the relative numbers are exact.
    """
    pen = RecordingPen()
    x = 0
    for name, advance in zip(names, advances):
        glyphset[name].draw(TransformPen(pen, (1, 0, 0, -1, x, 0)))
        x += advance
    commands, (cx, cy), start = [], (0, 0), (0, 0)
    for op, points in pen.value:
        if op in ('closePath', 'endPath'):
            commands.append('z')
            cx, cy = start
            continue
        if op not in ('moveTo', 'lineTo', 'curveTo'):
            raise SystemExit(f'outline: {op} in {names}; the fonts are cubic CFF')
        moves = ' '.join(f'{number(px - cx)} {number(py - cy)}' for px, py in points)
        if op == 'moveTo':
            commands.append(f'M{moves}' if not commands else f'm{moves}')
            start = points[-1]
        elif op == 'lineTo' and points[0][1] == cy:
            commands.append(f'h{number(points[0][0] - cx)}')
        elif op == 'lineTo' and points[0][0] == cx:
            commands.append(f'v{number(points[0][1] - cy)}')
        else:
            commands.append(('l' if op == 'lineTo' else 'c') + moves)
        cx, cy = points[-1]
    return ''.join(commands).replace(' -', '-')


# The CSS weight of each style, from the builder's own table, so live text asks for the face the
# drawing was made from.
CSS_WEIGHTS = {style: css_weight for style, (_stroke, _dot, css_weight) in bm.WEIGHTS.items()}


def feature_markup(features):
    """The class or the style that asks the browser for the features the build shaped with.

    A level the site already names (LEVELS) is its class; anything else, a stylistic set, is the
    same features written out as font-feature-settings.
    """
    if features in LIVE_CLASSES:
        return f' {LIVE_CLASSES[features]}', ''
    settings = ','.join(f"'{tag}' {int(on)}" for tag, on in parse_features(features).items())
    return '', (f'font-feature-settings:{settings};' if settings else '')


def moon(text, lang='en', features='', weight='Regular'):
    """One specimen: the text in the webfont, and beside it the same text shaped here and drawn.

    The live text is what a reader sees (#81). A system font rasteriser draws it, which on a 1x
    screen is visibly smoother than an SVG path of the same outline. It carries the language, the
    features and the weight this build shaped the drawing with, so a browser that applies the
    font's rules sets exactly the drawing's glyphs; tests/specimen_text.py proves that for every
    specimen. The drawing stays in the page, hidden, and site.js shows it instead of the text on a
    browser that does not apply the rules (the browser check's probe, run once per page). With
    scripts off the text shows.

    The wrapper carries the one accessible name; the text and the drawing are hidden from the
    accessibility tree, so a screen reader announces the specimen once. The bar's mark is text too:
    the owner's 1x monitor steps its drawing, so every page fetches the bold face for it (#81).
    """
    font, names, advances = shape(text, lang, features, weight)
    width = int(sum(advances)) or UPM
    path = outline(names, advances, font.getGlyphSet())
    # --w is the aspect ratio, so the stylesheet can size a specimen by height in running text or by
    # width in the masthead without knowing anything about the string.
    aspect = width / (ASCENT + DESCENT)
    svg = (f'<svg viewBox="0 -{ASCENT} {width} {ASCENT + DESCENT}" '
           f'preserveAspectRatio="xMinYMid meet" focusable="false" aria-hidden="true">'
           f'<path fill="currentColor" d="{path}"/></svg>')
    css, style = feature_markup(features)
    if weight != 'Regular':
        style += f'font-weight:{CSS_WEIGHTS[weight]};'
    live = (f'<span class="mn__text{css}" lang="{html.escape(lang)}" aria-hidden="true"'
            + (f' style="{style}"' if style else '') + f'>{html.escape(text)}</span>')
    return Markup(
        f'<span class="mn" role="img" '
        f'aria-label="{html.escape(text)}" data-cells="{round(width / UPM, 2):g}" '
        f'style="--w:{aspect:.4f}">{live}{svg}</span>')


# ---------------------------------------------------------------------- pictures
# The two drawings that cannot be live text are PNGs drawn here (#81): see tools/raster.py for why
# and how. Each is written under drawings/ in the built site at every size a screen may ask for,
# and named in the page through srcset, so a screen gets its own device pixels and the stroke is
# STROKE_PX of them. render_pages() sets OUTPUT before any page is rendered.
OUTPUT = {'dir': None}
DRAWINGS = 'drawings'
DENSITIES = (1, 2, 3)
# The figure's widths in device pixels, besides the widest column at 1x and at 2x, which figure()
# derives: a phone's column at 1x, and at 2x and 3x (a 390 px phone's column is about 1000 device
# pixels at 3x).
FIGURE_WIDTHS = (400, 640, 1280)
# The share of the window the content column takes, from site.css: two gutters of 4vw, and from
# 64rem up also the rail's 11vw and the gap's 3.5vw.
COLUMN_SHARE_WIDE = 1 - (2 * 4 + 11 + 3.5) / 100
COLUMN_SHARE_NARROW = 1 - 2 * 4 / 100
NAME_HEX = 12                  # hex digits of a reference row's file name: its text, level, weight
SVG_NS = 'http://www.w3.org/2000/svg'


def css_token(name):
    """A custom property of site/static/site.css, as written there, so a size or a colour the
    stylesheet owns is not restated here."""
    with open(os.path.join(ROOT, 'site', 'static', 'site.css'), encoding='utf-8') as f:
        found = re.search(rf'{re.escape(name)}:\s*([^;]+);', f.read())
    if not found:
        raise SystemExit(f'site.css defines no {name}')
    return found.group(1).split('/*')[0].strip()


def css_px(name):
    """A length token of site.css in CSS pixels, at the browser's default 16 px root."""
    value = css_token(name)
    for unit, factor in (('rem', 16), ('px', 1)):
        if value.endswith(unit):
            return float(value[:-len(unit)]) * factor
    raise SystemExit(f'site.css: {name} is {value}, not a length in rem or px')


def picture_file(context, stem, svg, width, height, units_per_px):
    """Draws one size of a picture and returns its address relative to the page, versioned."""
    name = f'{DRAWINGS}/{stem}.png'
    path = os.path.join(OUTPUT['dir'], name)
    if not os.path.exists(path):
        raster.render(svg, width, height, units_per_px, css_token('--ink'), path)
    with open(path, 'rb') as f:
        digest = hashlib.sha256(f.read()).hexdigest()[:8]
    return f'{context.get("TO_ROOT", "")}{name}?v={digest}'


@pass_context
def drawn(context, text, lang='en', features='', weight='Regular'):
    """The specimen as a picture alone, for the browser check's reference rows: what the font
    produces, which must not depend on the browser that is being checked.

    Its height is the rows' --sign-lg, so the picture's 1x, 2x and 3x files are exactly that many
    device pixels tall on a screen of that density. The img carries the accessible name the
    specimen had as a drawing, and the wrapper keeps the cells the browser check compares.
    """
    font, names, advances = shape(text, lang, features, weight)
    width = int(sum(advances)) or UPM
    path = outline(names, advances, font.getGlyphSet())
    em = ASCENT + DESCENT
    svg = (f'<svg xmlns="{SVG_NS}" viewBox="0 -{ASCENT} {width} {em}" '
           'fill="#000" stroke="#000" stroke-width="{stroke}" stroke-linejoin="round">'
           f'<path d="{path}"/></svg>')
    height = round(css_px('--sign-lg'))
    stem = hashlib.sha256(f'{text}|{lang}|{features}|{weight}'.encode('utf-8')).hexdigest()[:NAME_HEX]
    files = {k: picture_file(context, f'{stem}-{k}x', svg, round(width * height * k / em),
                             height * k, em / (height * k)) for k in DENSITIES}
    srcset = ', '.join(f'{files[k]} {k}x' for k in DENSITIES)
    return Markup(
        f'<span class="mn mn--drawn" data-cells="{round(width / UPM, 2):g}" '
        f'style="--w:{width / em:.4f}"><img src="{files[1]}" srcset="{srcset}" '
        f'width="{round(width * height / em)}" height="{height}" alt="{html.escape(text)}" '
        'decoding="async"></span>')


def cells(text, lang='en', features='', weight='Regular'):
    _, _, advances = shape(text, lang, features, weight)
    return int(round(sum(advances) / UPM))


def grid(chars, lang='en', features='', weight='Regular'):
    """One cell per character: the sign, and under it the character it stands for.

    A cell is not a control. Copying a Moon sign would put a Latin letter on the clipboard, which is
    not what the person clicking it wanted, so there is nothing here to click.
    """
    return Markup(''.join(
        f'<div class="ch hoverable">{moon(ch, lang, features, weight)}'
        f'<span class="ch__key">{html.escape(ch)}</span></div>'
        for ch in chars if not ch.isspace()))


def linkify(value):
    if value.startswith('http'):
        label = value.split('://')[-1]
        if value.startswith(md.REPOSITORY):
            return repo_link(value, label)
        return f'<a href="{html.escape(value)}">{html.escape(label)}</a>'
    if '@' in value and ' ' not in value:
        return f'<a href="mailto:{html.escape(value)}">{html.escape(value)}</a>'
    return html.escape(value)


@pass_context
def figure(context, name, label):
    """A figure from build/ as a picture in the ink, on no ground, at every width the column takes.

    tools/boustrophedon.py writes a standalone SVG with a white ground and black marks, which is
    right for a file on its own and wrong on a warm sheet: a pure white rectangle in the middle of
    the page reads as a hole. The ground goes and the marks are drawn in --ink (tools/raster.py),
    since the same figure inlined as SVG steps on a 1x screen (#81).

    The figure fills the content column less its padding and border (.figure in site.css), so
    `sizes` follows the column: --column at its widest, and below that the share of the window the
    column takes between the gutters, the rail and the gap (COLUMN_SHARE_*). Where that estimate is
    off it errs a little wide, which only picks the next larger file.
    """
    path = os.path.join(ROOT, 'build', name)
    with open(path, encoding='utf-8') as f:
        svg = f.read()
    box = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', svg)
    scale = re.search(r'scale\(([\d.]+),', svg)
    if not box or not scale:
        raise SystemExit(f'figure({name!r}): no viewBox or glyph scale to draw it at')
    view_w, view_h, scale = float(box.group(1)), float(box.group(2)), float(scale.group(1))
    svg = re.sub(r'<rect[^>]*fill="white"[^>]*/>', '', svg, count=1)
    svg = svg.replace(' fill="black"', '')
    svg = svg.replace('<svg ', '<svg fill="#000" stroke="#000" stroke-width="{stroke}" '
                               'stroke-linejoin="round" ', 1)
    inset = 2 * (css_px('--space-2') + css_px('--hairline'))
    widest = round(css_px('--column') - inset)
    stem = os.path.splitext(name)[0]
    files = []
    for width in sorted({*FIGURE_WIDTHS, widest, 2 * widest}):
        # the glyphs are drawn in font units scaled by `scale`: one final pixel spans this many
        units_per_px = view_w / width / scale
        files.append((width, picture_file(context, f'{stem}-{width}w', svg, width,
                                          round(width * view_h / view_w), units_per_px)))
    one_x = next(address for width, address in files if width == widest)
    srcset = ', '.join(f'{address} {width}w' for width, address in files)
    sizes = (f'(min-width: {(widest + inset) / COLUMN_SHARE_WIDE / 16:.1f}rem) {widest}px, '
             f'(min-width: 64rem) calc({COLUMN_SHARE_WIDE * 100:g}vw - {inset:g}px), '
             f'calc({COLUMN_SHARE_NARROW * 100:g}vw - {inset:g}px)')
    return Markup(
        f'<img class="figure" src="{one_x}" srcset="{srcset}" sizes="{sizes}" '
        f'width="{widest}" height="{round(widest * view_h / view_w)}" '
        f'alt="{html.escape(label)}" loading="lazy" decoding="async">')


def code(source, language):
    """A code sample, highlighted at build time and labelled with what it is.

    The highlighting is done here rather than in the browser: it is the same text on every visit, so
    colouring it costs a reader nothing and needs no script. Pygments does the lexing, because a
    hand-written one gets `url(...)` in CSS and attribute values in HTML subtly wrong, and a specimen
    page showing malformed code would be a poor advertisement.
    """
    lexer = get_lexer_by_name(language)
    formatter = HtmlFormatter(nowrap=True)
    body = highlight(source.strip(), lexer, formatter)
    return Markup(f'<div class="code" data-language="{html.escape(language, quote=True)}">'
                  f'<pre><code>{body.strip()}</code></pre></div>')


def font_facts():
    """Counts read from the binary. A number in a specimen has to be the font's own."""
    font, _ = load('Regular')
    return {'codepoints': len(font.getBestCmap()), 'glyphs': len(font.getGlyphOrder())}


def spec():
    """The specification table.

    The labels and the order live here, in the page's own code, and the values come from
    metadata.json. A field left empty there is simply not shown, so the table never has a blank row
    and metadata.json never repeats itself to feed it.

    What the colophon already says is not repeated here: the author, the repository, the issues and
    the address are in the footer on every page (#86). The grid and the strokes come from the
    builder's own constants, so the table cannot describe a font that was not built.
    """
    facts = font_facts()
    strokes = ', '.join(str(stroke) for stroke, _dot, _css in bm.WEIGHTS.values())
    rows = [
        # the pre-release is said once, under the downloads (#86)
        ('Version', md.VERSION + (f', released {md.RELEASED}' if md.RELEASED else '')),
        ('Foundry', md.FOUNDRY),
        ('Styles', ', '.join(md.STYLES)),
        ('Formats', ', '.join(md.FORMATS)),
        ('Character set', f'{facts["codepoints"]} code points, {facts["glyphs"]} glyphs'),
        ('Scripts', ', '.join(md.SCRIPTS)),
        ('Languages', ', '.join(md.LANGUAGES)),
        ('OpenType features', ', '.join(md.FEATURES)),
        ('Grid', f'A {UPM}-unit cell around a {bm.X1 - bm.X0}-unit body, every sign a whole '
                 f'number of cells wide, with strokes of {strokes} units'),
        # docs/font-reference.md: the size RNIB states Moon is produced at
        ('Reading size', 'An 8 mm cell, the size RNIB states Moon is produced at'),
        ('Licence', md.LICENSE_NAME),
        ('Trademark', md.TRADEMARK),
        ('Funding', md.FUNDING),
        ('Credits', ', '.join(md.CREDITS)),
    ]
    return Markup(''.join(
        f'<div class="hoverable"><dt>{html.escape(label)}</dt>'
        f'<dd>{linkify(str(value))}</dd></div>'
        for label, value in rows if str(value).strip()))


# The sources the page cites, so a reader can go and read the document rather than take the claim.
# docs/sources.md stays the canonical record of every source this project consulted; these are the
# few it links to, and tests/metadata.py checks that each one is still listed there.
SOURCES = {
    'proposal':  ('https://www.unicode.org/wg2/docs/n4128.pdf',
                  'Everson, Preliminary proposal for encoding the Moon script, WG2 N4128, 2011'),
    'roadmap':   ('https://www.unicode.org/roadmaps/smp/',
                  'The Unicode roadmap to the Supplementary Multilingual Plane'),
    'light':     ('https://archive.org/details/lightforblindah00moongoog',
                  'Moon, Light for the Blind, London: Longmans, 1873'),
    'rnib':      ('https://www.deafblind.com/moon.html',
                  'The RNIB alphabet sheet, with the Grade 2 tables'),
    'rutherfurd': ('https://archive.org/details/williammoonandh00ruthgoog',
                   "Rutherfurd, William Moon and His Work for the Blind, 1898"),
    'rnib2008':  ('https://www.rnib.org.uk/documents/1938/'
                  'Identifying_areas_for_research_into_an_alternative_tactile_reading_code.docx',
                  'RNIB, Identifying Areas of Research into an Alternative Tactile Reading Code, 2008'),
    'rnib2009':  ('https://www.rnib.org.uk/documents/1940/'
                  'International_survey_of_tactile_reading_codes.docx',
                  'RNIB, International Survey of Tactile Reading Codes, 2009'),
    'dotted':    ('https://web.archive.org/web/20250915070421/'
                  'https://www.birmingham.ac.uk/documents/college-social-sciences/education/victar/'
                  'dotted-moon.pdf',
                  "Douglas, McLinden and McCall, Dotted Moon, University of Birmingham, 2003"),
    'formosa':   ('https://doi.org/10.1080/00309230.2023.2269860',
                  'Chiu, The tactile reading systems in East Asia, Paedagogica Historica, 2023'),
    'perkins':   ('https://archive.org/details/listofmoontypebo00perk',
                  'Perkins Institution, List of Moon Type Books in the Circulating Library, 1910'),
    'loc':       ('https://archive.org/details/booksinmoonplace1940libr',
                  'Library of Congress, Books in Moon Placed in the Distributing Libraries, 1941'),
}

# ------------------------------------------------------------------------------ pages
# Every page, once. The navigation, the <title>, the description, the canonical URL, the sitemap
# and the structured data all read this, so a page is described in one place and cannot say one
# thing in the tab and another in a search result.
#
# The titles follow the pattern every martonpaulo.com site shares, which tests/seo.py checks: the
# page first and the family name last, joined by " | ". The page part leads with what someone would
# search for — "Moon type", "the Moon alphabet" — because a stranger looking for this subject does
# not know the name yet. The front page is the exception: it is the one page where the name is the
# thing being looked for, so the name comes first and then what the site offers. Titles stay under
# about 60 characters and descriptions under about 160, which is roughly what a result listing
# shows before it truncates.
with open(os.path.join(ROOT, 'product.json'), encoding='utf-8') as _f:
    PRODUCT = json.load(_f)   # the record of the shared address standard (#121)

PAGES = [
    {
        'id': 'home',
        'file': 'index.html',
        'nav': 'Home',
        'title': f'{md.FAMILY} | Free font for Moon type, the tactile alphabet',
        'description': 'Moon Uniform sets Moon type, the raised alphabet blind people read by '
                       'touch, from plain English. Three weights, and a source for every sign.',
        'priority': '1.0',
    },
    {
        'id': 'try',
        'file': 'try.html',
        'nav': 'Try it',
        'title': f'Try Moon type | {md.FAMILY}',
        'description': 'Type any English text and read it in Moon type. Change how much it is '
                       'shortened, the size and the weight, and see what your browser does with '
                       'the rules.',
        'priority': '0.9',
    },
    {
        'id': 'alphabet',
        'file': 'alphabet.html',
        'nav': 'Alphabet',
        'title': f'The Moon alphabet | {md.FAMILY}',
        'description': 'The complete Moon alphabet: 26 letters built from eight base shapes turned '
                       'around, with the numbers, the punctuation and the scripts Moon was adapted '
                       'for.',
        'priority': '0.9',
    },
    {
        'id': 'shortforms',
        'file': 'short-forms.html',
        'nav': 'Short forms',
        'title': f'Moon type short forms | {md.FAMILY}',
        'description': 'Every short form in Moon type: two logograms, 23 one-letter word signs, 12 '
                       'abbreviations and 8 endings, each shown in Moon with its rule.',
        'priority': '0.9',
    },
    {
        'id': 'history',
        'file': 'history.html',
        'nav': 'History',
        'title': f'History of Moon type | {md.FAMILY}',
        'description': 'Moon type in plain English. Who William Moon was, why the letters '
                       'look as they do, how the books were printed and read, and who reads Moon '
                       'today.',
        'priority': '0.9',
    },
    {
        'id': 'research',
        'file': 'research.html',
        'nav': 'Research',
        'title': f'Moon type research | {md.FAMILY}',
        'description': 'What this project knows about Moon type, and how. It shows the document behind '
                       'each sign, the 1927 page the rules are tested on, and which signs are '
                       'guesses.',
        'priority': '0.8',
    },
    {
        'id': 'check',
        'file': 'browser-check.html',
        'nav': 'Browser check',
        'title': f'Moon type browser check | {md.FAMILY}',
        'description': 'Does your browser apply the rules for Moon type short forms? Each case is '
                       'set twice, by your browser and drawn from the font, and compared rule by '
                       'rule.',
        'priority': '0.5',
    },
    # The template page of the shared address standard (#121). Its text is product.json's, so the
    # record and the page cannot differ; it has no place in the bar and no old address (#125).
    {
        'id': 'privacy',
        'file': 'privacy.html',
        'nav': 'Privacy policy',
        'bar': False,
        'title': f'Privacy policy | {md.FAMILY}',
        'description': PRODUCT['privacy']['summary'],
        'priority': '0.1',
    },
    # The release notes of the address standard (#121), read from CHANGELOG.md. Each version also
    # has a page of its own (RELEASES below), which is not in PAGES, so not in the sitemap.
    {
        'id': 'release-notes',
        'file': 'release-notes.html',
        'nav': 'Release notes',
        'bar': False,
        'title': f'Release notes | {md.FAMILY}',
        'description': f'What changed in each version of {md.FAMILY}, newest first, with the '
                       f'date and the download of each release.',
        'priority': '0.3',
    },
]

PAGE_BY_ID = {page['id']: page for page in PAGES}
PAGE_BY_FILE = {page['file']: page for page in PAGES}

# The bar's links: every page but the front page, which the mark links, and the home page's
# download section after Short forms (#86). Download is a place on the front page, not a page, so it
# is here and not in PAGES: it has no title, no description and no sitemap entry of its own.
# (label, page id it belongs to, file, fragment)
NAV = []
for _page in PAGES:
    if _page['id'] != 'home' and _page.get('bar', True):
        NAV.append((_page['nav'], _page['id'], _page['file'], ''))
    if _page['id'] == 'shortforms':
        NAV.append(('Download', 'download', 'index.html', 'download'))


def json_ld(page):
    """The structured data for one page, as a JSON-LD graph.

    Search engines read the page's own text first; this only states plainly what the text already
    says, so that a machine does not have to infer it. Nothing here is a claim the page does not
    make: the licence, the author and the subject are the ones recorded in metadata.json.
    """
    author = {'@type': 'Person', 'name': md.AUTHOR, 'email': md.SITE_EMAIL}
    site = {
        '@type': 'WebSite',
        '@id': md.SITE_URL + '#website',
        'url': md.SITE_URL,
        'name': md.FAMILY,
        'description': PAGE_BY_ID['home']['description'],
        'inLanguage': 'en',
        'publisher': author,
    }
    graph = [site, {
        '@type': 'WebPage',
        '@id': page_url(page['file']) + '#page',
        'url': page_url(page['file']),
        'name': page['title'],
        'description': page['description'],
        'inLanguage': 'en',
        'isPartOf': {'@id': md.SITE_URL + '#website'},
        'about': {'@id': md.SITE_URL + '#moon-type'},
    }]

    # The subject of the whole site, defined once and referred to from every page.
    graph.append({
        '@type': 'Thing',
        '@id': md.SITE_URL + '#moon-type',
        'name': 'Moon type',
        'alternateName': ['Moon alphabet', 'Moon writing', 'Moon System of Embossed Reading'],
        'description': 'A raised alphabet for reading by touch, published by William Moon in 1845 '
                       'for people who lose their sight later in life and find braille hard to learn.',
        'sameAs': [
            'https://en.wikipedia.org/wiki/Moon_type',
            'https://www.wikidata.org/wiki/Q918391',
        ],
    })

    if page['id'] != 'home':
        graph.append({
            '@type': 'BreadcrumbList',
            'itemListElement': [
                {'@type': 'ListItem', 'position': 1, 'name': 'Moon Uniform', 'item': md.SITE_URL},
                {'@type': 'ListItem', 'position': 2, 'name': page['nav'],
                 'item': page_url(page['file'])},
            ],
        })

    if page['id'] == 'home':
        graph.append({
            '@type': 'CreativeWork',
            '@id': md.SITE_URL + '#font',
            'name': md.FAMILY,
            'url': md.SITE_URL,
            'description': md.DESCRIPTION,
            'author': author,
            'creator': author,
            'license': md.LICENSE_URL,
            'copyrightYear': md.COPYRIGHT_YEAR,
            # the holder the fonts and OFL.txt name (#54); AUTHORS.txt lists who they are
            'copyrightHolder': {'@type': 'Organization', 'name': md.COPYRIGHT_HOLDER, 'url': md.REPOSITORY},
            'inLanguage': 'en',
            'isAccessibleForFree': True,
            'version': md.VERSION,
            'codeRepository': md.REPOSITORY,
            'about': {'@id': md.SITE_URL + '#moon-type'},
            'keywords': ', '.join(KEYWORDS),
        })

    if page['id'] == 'history':
        graph.append({
            '@type': 'Article',
            'headline': page['title'],
            'description': page['description'],
            'author': author,
            'publisher': author,
            'inLanguage': 'en',
            'mainEntityOfPage': {'@id': page_url(page['file']) + '#page'},
            'about': {'@id': md.SITE_URL + '#moon-type'},
        })

    return Markup(json.dumps({'@context': 'https://schema.org', '@graph': graph},
                             indent=2, ensure_ascii=False))


# The subjects this site is actually about, written once. They belong in the titles, the
# descriptions and the prose, which is where a search engine reads them; the keywords meta tag has
# been ignored for twenty years and is not emitted.
KEYWORDS = [
    'Moon type', 'Moon alphabet', 'Moon writing', 'William Moon', 'tactile reading',
    'raised alphabet', 'blind', 'font', 'typeface', 'OpenType', 'braille alternative',
    'Grade 2 contractions', 'dotted Moon', 'embossed reading',
]


def page_url(file):
    """The canonical address of a page. The front page is the site root, not /index.html: two
    addresses for one page is the oldest way to split a page's own ranking in half."""
    return md.SITE_URL + page_folder(file)


def page_folder(file):
    """The folder a page is served from: try.html is served at try/, the front page at the root.
    One rule, so the canonical address, the links, the sitemap and the output path cannot differ."""
    return '' if file == 'index.html' else file[:-len('.html')] + '/'


def built_path(file):
    """Where a page is written under the output directory."""
    return os.path.join(page_folder(file), 'index.html')


def root_of(file):
    """The path from a page back to the site root, for relative links to shared files: one step
    per folder, so a version's release notes at release-notes/2.0/ climb two (#121)."""
    return '../' * page_folder(file).count('/')


@pass_context
def page_href(context, file):
    """What a link inside the site points at: the folder address, relative to the page asking, so
    the site also works opened from disk. The front page is the directory, so an internal link and
    the canonical address agree; linking to index.html instead names the same page twice."""
    return (context.get('TO_ROOT', '') + page_folder(file)) or './'


# ---------------------------------------------------------------------- photographs
# The only third-party images this repository stores. Each is here because its licence plainly
# allows it and its provenance is known; everything else is linked at the institution that holds
# it, as docs/sources.md requires. The credit line lives with the file, so a page cannot show the
# picture without the attribution its licence asks for.
PHOTOS = {
    'moon': {
        'file': 'static/images/william-moon-1873.jpg',
        'alt': 'A photograph of William Moon in middle age, standing at a table with one hand '
               'resting on an open embossed book. Below it his signature, "W. Moon, LL.D."',
        'caption': 'William Moon, from the frontispiece of his own <em>Light for the Blind</em>, 1873.',
        'holder': 'Wellcome Collection',
        'holder_url': 'https://wellcomecollection.org/works/kvqj6gvn',
        'licence': 'Public Domain Mark',
        'licence_url': 'https://creativecommons.org/publicdomain/mark/1.0/',
    },
    'book': {
        'file': 'static/images/light-for-the-blind-1873.jpg',
        'alt': 'The title page of a book, reading "Light for the Blind: a history of the origin '
               "and success of Moon's system of reading (embossed in various languages) for the "
               'blind, by William Moon, LL.D., F.R.G.S. London: Longmans & Co., 1873."',
        'caption': "<em>Light for the Blind</em>, 1873: Moon's own account of the alphabet, and "
                   'the book this project quotes most often.',
        'holder': 'Wellcome Collection',
        'holder_url': 'https://wellcomecollection.org/works/kvqj6gvn',
        'licence': 'Public Domain Mark',
        'licence_url': 'https://creativecommons.org/publicdomain/mark/1.0/',
    },
}


@pass_context
def photo(context, key):
    """One stored photograph, with the credit its licence asks for. Raises on an unknown key so a
    typo in a template fails the build rather than shipping a broken image."""
    if key not in PHOTOS:
        raise SystemExit(f'photo({key!r}): no such photograph; have {sorted(PHOTOS)}')
    item = dict(PHOTOS[key])
    item['src'] = asset(context, item['file'])
    return item


# Where the fonts can be downloaded, and whether they can be at all.
#
# metadata.json's downloadUrl wins when it is set. Next comes the latest release the code host
# reported to the build, but only for a public repository: the workflow asks with its own token,
# which can see a private repository's releases, and a reader without one would get a 404. Then a
# project that has a release date points at the code host's own "latest release" address, which is
# stable and exists as soon as the first release is published. A project with none of these has no
# download, and the page says so rather than offering a dead link.
DOWNLOAD_URL = (md.DOWNLOAD_URL
                or (md.LATEST_RELEASE_URL if md.REPOSITORY_PUBLIC else '')
                or (f'{md.REPOSITORY.rstrip("/")}/releases/latest' if md.RELEASED else ''))

# A document in the repository, read on the code host rather than downloaded.
DOC_BASE = f'{md.REPOSITORY.rstrip("/")}/blob/main/'


# What a refused pointer says. Written once: the same sentence explains the held links and
# the download button, because it is the same reason in both places.
TIP_PRIVATE = 'The repository is still private, so this page cannot be opened yet.'


def src(key, text):
    """Links a phrase to the source that establishes it.

    Markup.format rather than an f-string: it escapes a plain string and lets Markup through, so a
    caller can pass a title in italics without the tags arriving on the page as text.
    """
    url, title = SOURCES[key]
    return Markup('<a href="{}" title="{}">{}</a>').format(url, title, text)


def repo_link(url, text):
    """An address into the repository, written as whatever the build was told the repository is.

    A public repository gets an ordinary link. A private one gets a held-back link instead of an
    anchor: the address is carried in data-href and the page says plainly that it is not public,
    rather than sending the reader to a 404. The decision is made once, at build time, from
    metadata.REPOSITORY_PUBLIC, so the page makes no request to the code host to find out. Every
    address into the repository goes through here — the prose links, the colophon and the
    specification table alike — so there is one state, not three.
    """
    if md.REPOSITORY_PUBLIC:
        return Markup('<a href="{}">{}</a>').format(url, text)
    return Markup('<span class="held" data-href="{}" data-tip="{}">{}</span>').format(
        url, TIP_PRIVATE, text)


def doc(path, text):
    """Points a phrase at a file in the repository."""
    return repo_link(DOC_BASE + path if path else md.REPOSITORY, text)


# ------------------------------------------------------------------------------ release notes
# CHANGELOG.md is the one record of what changed; the GitHub Releases only point at it, so the
# release notes pages read it (#121). A section "## X.Y — YYYY-MM-DD" is a version; Unreleased is not.
# The address standard names the groups New, Improved and Fixed; the changelog's Removed keeps its
# own name, because a removal is what raises the major version and folding it into Improved would
# hide it. Any other heading, such as 1.0's Research, keeps its text.
RELEASE_GROUPS = {'Added': 'New', 'Changed': 'Improved', 'Fixed': 'Fixed', 'Removed': 'Removed'}
RELEASE_HEADING = re.compile(r'^## (\d+\.\d+) — (\d{4}-\d{2}-\d{2})\s*$')


def changelog_html(text):
    """One changelog fragment as HTML. A relative link names a file of the repository, so it points
    at the code host, as the site is not the repository."""
    from markdown_it import MarkdownIt
    rendered = MarkdownIt('commonmark').render(text)
    rendered = re.sub(r'href="(?![a-z]+:|#)', f'href="{DOC_BASE}', rendered)
    # an address into the repository is held back while it is private, as every other one is
    into_repo = re.compile(r'<a href="(' + re.escape(md.REPOSITORY.rstrip('/')) + r'[^"]*)">(.*?)</a>', re.S)
    return Markup(into_repo.sub(lambda m: repo_link(m.group(1), Markup(m.group(2))), rendered))


def parse_changelog(text):
    """The versions of a changelog, newest first as it writes them: version, date, the text before
    the first group, and the groups as (name, HTML)."""
    releases, current, group = [], None, None
    for line in text.splitlines():
        heading = RELEASE_HEADING.match(line)
        if heading or line.startswith('## '):
            current = None
            if heading:
                current = {'version': heading.group(1), 'date': heading.group(2),
                           'intro': [], 'groups': []}
                releases.append(current)
            group = None
        elif current is None:
            continue
        elif line.startswith('### '):
            name = line[len('### '):].strip()
            group = [RELEASE_GROUPS.get(name, name), []]
            current['groups'].append(group)
        else:
            (group[1] if group else current['intro']).append(line)
    for release in releases:
        release['intro'] = changelog_html('\n'.join(release['intro']).strip())
        release['groups'] = [(name, changelog_html('\n'.join(lines).strip()))
                             for name, lines in release['groups']]
        major = int(release['version'].split('.')[0])
        # 1.0 was the first public release; 0.x existed only in the repository, with no download.
        release['badge'] = 'Pre-release' if major == 0 else ''
        release['download'] = (f'{md.REPOSITORY.rstrip("/")}/releases/tag/v{release["version"]}'
                               if major >= 1 and md.REPOSITORY_PUBLIC else '')
        release['file'] = f'release-notes/{release["version"]}.html'
    if releases:
        releases[0]['badge'] = 'Latest'
    return releases


with open(os.path.join(ROOT, 'CHANGELOG.md'), encoding='utf-8') as _f:
    RELEASES = parse_changelog(_f.read())

# Each version's page describes itself like any page, so the shell can find its title and address.
for _release in RELEASES:
    PAGE_BY_ID[_release['file']] = {
        'id': _release['file'], 'file': _release['file'], 'nav': 'Release notes', 'bar': False,
        'title': f'Release notes for {_release["version"]} | {md.FAMILY}',
        'description': f'What changed in {md.FAMILY} {_release["version"]}, released on '
                       f'{_release["date"]}.',
    }


# The report shortcut (#60): the bug form, prefilled with what the build knows, as bench-setup's
# references/project-layout.md › The report shortcut defines. The field ids are the shared form's,
# in .github/ISSUE_TEMPLATE/bug_report.yml. The reader's system is left for them to fill in, since
# the build cannot know it and the page asks nothing of the browser.
REPORT_BUG_URL = (f'{md.REPOSITORY.rstrip("/")}/issues/new?'
                  + urllib.parse.urlencode({'template': 'bug_report.yml',
                                            'title': f'{md.FAMILY}: ', 'version': md.VERSION},
                                           quote_via=urllib.parse.quote))


def report_bug(text):
    """Points a phrase at the prefilled bug form."""
    return repo_link(REPORT_BUG_URL, text)


# A relative font address inside a stylesheet, such as url("../fonts/webfonts/X.woff2").
CSS_FONT_URL = re.compile(r'url\("\.\./(fonts/[^"?#]+)"\)')


# The home page's text face, Jost (#132), and its licence, served from the files the social card
# is set in, so the card and the page cannot drift into two faces and the repository keeps one copy.
# Jost is third party: docs/sources.md records it. (site path: repository path)
TEXT_FONT = {
    'fonts/jost/jost-latin-wght-normal.woff2': 'design/social-card/fonts/jost-latin-wght-normal.woff2',
    'fonts/jost/OFL.txt': 'design/social-card/fonts/Jost-OFL.txt',
}


def published_bytes(path):
    """The bytes the deploy publishes at a site path: a file of site/, a font of fonts/, or the
    text face of TEXT_FONT.

    A stylesheet is published with its font addresses versioned (versioned_css), so its own
    version follows the fonts it names as well as its own text.
    """
    if path in TEXT_FONT:
        with open(os.path.join(ROOT, TEXT_FONT[path]), 'rb') as f:
            return f.read()
    if path.startswith('fonts/'):
        with open(os.path.join(ROOT, path), 'rb') as f:
            return f.read()
    with open(os.path.join(ROOT, 'site', path), 'rb') as f:
        data = f.read()
    if path.endswith('.css'):
        data = versioned_css(data.decode('utf-8')).encode('utf-8')
    return data


def versioned(path):
    """A site path with the version of what is published there: <path>?v=<8 hex of its sha256>."""
    return f'{path}?v={hashlib.sha256(published_bytes(path)).hexdigest()[:8]}'


@pass_context
def asset(context, path):
    """A static file, relative to the page asking, addressed by what is in it.

    Without this the browser keeps whatever copy of the stylesheet it already has, and a fix that
    is deployed is a fix the reader does not see. The name changes when the bytes change, so a
    cached copy is never the wrong copy. Every local file a page names goes through here: the
    stylesheets, scripts, images, icons and the fonts it preloads (site standard of 2026-09-26).
    """
    return Markup(html.escape(context.get('TO_ROOT', '') + versioned(path)))


def versioned_css(text):
    """A stylesheet with each font it loads addressed by the font's content, as asset() does.

    The address must match the page's preload of the same font, or the browser fetches it twice.
    """
    return CSS_FONT_URL.sub(lambda m: f'url("../{versioned(m.group(1))}")', text)


def open_external(page):
    """Sends every link that leaves the site to a new tab, and marks it as leaving.

    Written here rather than on each anchor: a rule that has to be remembered in markup is a rule
    that will be forgotten the next time a link is added. Only links with a scheme leave the site,
    so the masthead's own navigation and the page fragments stay in the tab the reader is in, and
    a mail address is left to open the reader's mail program rather than a blank tab.

    What it looks like is site.css's a[href^="http"]::after, drawn once in CSS on the same test,
    a scheme in the address, so the two halves of "this link leaves the site" cannot disagree.
    """
    page = re.sub(r'<a (?![^>]*\btarget=)(?=[^>]*href="https?://)',
                  '<a target="_blank" rel="noopener noreferrer" ', page)
    return re.sub(r'(<a target="_blank"[^>]*>)(.*?)</a>', name_new_tab, page, flags=re.S)


NEW_TAB = ' (opens in a new tab)'


def name_new_tab(link):
    """A link that opens a new tab says so in its name. A label replaces the link's text as its
    name, so a labelled link says it there (the shared site library's rule, #134)."""
    opening, text = link.groups()
    labelled = re.sub(r'(\baria-label="[^"]*)"', rf'\1{NEW_TAB}"', opening)
    if labelled != opening:
        return f'{labelled}{text}</a>'
    return f'{opening}{text}<span class="sr-only">{NEW_TAB}</span></a>'


# Values the templates share, named once here rather than repeated as literals in the markup.
PLAIN = 'calt=0,clig=0,liga=0'      # every short form off: the letters as they are

# The four levels, once: what to call each one, which features it turns off, and the class that
# sets the live webfont to the same level. The comparison table, the type tester's radio buttons and
# the browser check all read this, so a level cannot exist in one of them and not the others.
LEVELS = [
    ('Grade 2', '', ''),
    ('1927 books', 'calt=0', 'g1927'),
    ('Grade 1', 'calt=0,clig=0', 'g1'),
    ('Full spelling', PLAIN, 'ghalf'),
]

# The waterfall steps down the specimen scale. The label names the size at the browser's default
# text size; the value is the token, so the whole ladder grows when a reader enlarges their text.
WATERFALL = [
    ('48 px', 'var(--sign-xl)', 'the moon'),
    ('40 px', 'var(--sign-lg)', 'reading by hand'),
    ('32 px', 'var(--sign-md)', md.SAMPLE_TEXT),
    ('24 px', 'var(--sign-sm)', 'commenting knowing likeness'),
]

# A stepped specimen is (label, class, inline style, text, weight). The style carries the size
# token so the whole ladder grows when a reader enlarges their text.
WATERFALL_ROWS = [(label, 'mn--fixed', '--sign: ' + token, text, 'Regular')
                  for label, token, text in WATERFALL]
# The CSS weight class of each style is the third value in the builder's own WEIGHTS table, so the
# page cannot label a specimen with a weight the font was not built at.
WEIGHT_ROWS = [(f'{style}, weight {css_weight}', 'mn--2xl', '', 'reading by hand', style)
               for style, (_stroke, _dot, css_weight) in bm.WEIGHTS.items()]

WANTED = materials.wanted()   # docs/materials.md owns the list; tools/materials.py reads it


def historical_words():
    """How many words the 1927 comparison covers, counted from the fixture it compares against.

    The number belongs to tests/fixtures/expected_1927_p42.txt. Reading it means the page cannot
    quote a figure the test no longer produces, and a longer fixture updates the page by itself.
    """
    path = os.path.join(ROOT, 'tests', 'fixtures', 'expected_1927_p42.txt')
    with open(path, encoding='utf-8') as f:
        lines = [line.strip() for line in f if line.strip() and not line.startswith('#')]
    return len(' '.join(lines).split(' '))


HISTORICAL_WORDS = historical_words()


def excerpt_1927(sentences=2):
    """The opening sentences of the 1927 page, from the fixture the comparison reads, as words.

    The Research page sets each word as its own specimen, so the excerpt wraps like text; the rules
    stop at word boundaries, so a word set alone is set as it is inside the page (#97).
    """
    path = os.path.join(ROOT, 'tests', 'fixtures', 'moon_magazine_1927_p42.txt')
    with open(path, encoding='utf-8') as f:
        text = ' '.join(line.strip() for line in f if line.strip() and not line.startswith('#'))
    ends = [m.end() for m in re.finditer(r'[.!?](?= )', text)]
    return text[:ends[sentences - 1]].split(' ')


EXCERPT_1927 = excerpt_1927()
LEVEL_1927 = 'calt=0'   # the level the 1927 magazine used: LEVELS' "1927 books"


def citation():
    """How to cite the project, in the APA form, from CITATION.cff, which owns every value (#97)."""
    import yaml
    with open(os.path.join(ROOT, 'CITATION.cff'), encoding='utf-8') as f:
        cff = yaml.safe_load(f)
    authors = ', '.join(f"{a['family-names']}, {a['given-names'][0]}." for a in cff['authors'])
    year = datetime.date.fromisoformat(str(cff['date-released'])).year
    return (f"{authors} ({year}). {cff['title']} (Version {cff['version']}) [Computer software]. "
            f"{cff['repository-code']}")


# The braille transport of a short text, as tools and embossers receive it: two braille cells for
# each Moon cell, from sources/braille_transport.py's own table (#97).
TRANSPORT_TEXT = 'the moon'


def transport_sample():
    import braille_transport
    return braille_transport.text_to_braille(TRANSPORT_TEXT)


# The eight base shapes, with the names the RNIB teaching manual gives them: five that make four
# letters each when turned, then three pairs. Catalogue section 2 carries the source.
BASE_SIGNS = [
    ('Sharp angle', 'AVKX'),
    ('Half circle', 'CDUW'),
    ('Rounded hook', 'BJFG'),
    ('Right angle', 'EMLY'),
    ('Line', 'ITRS'),
    ('N on its side', 'NZ'),
    ('Circles', 'OH'),
    ('Hooks', 'PQ'),
]

SAMPLES = [
    ('el', 'ΕΝ ΑΡΧΗ ΗΝ Ο ΛΟΓΟΣ'),
    ('ru', 'ОТЧЕ НАШЪ'),
    ('hy', 'ՀԱՅՐ ՄԵՐ'),
    ('de', 'Ärger über Straße'),
    # The 1877 Specimens sheet's Arabic, as tools/proof.py sets it. The browser runs Arabic right to
    # left, as HarfBuzz does for the drawing; Moon's own books ran left to right (#94).
    ('ar', 'ابانا الذي في السموات'),
]

# The keyboard map of docs/font-reference.md, which keeps the RNIB MOON font's keys: (the keys, what
# to set, what they give, the features). The letters are set plain, so a lone letter is not read as
# its word sign. tests/site_content.py checks that the keys are the document's (#94).
KEY_MAP = [
    ('A to Z, a to z', 'a', 'The letters; small and capital letters give the same sign', PLAIN),
    ('0 to 9', '1', 'The digits; the number sign is added before the first digit', ''),
    ('£', '£', 'L and the number sign', ''),
    ('#', '#', 'The number sign on its own', ''),
    ('>', '>', 'The sign for the word “the”', ''),
    ('&', '&', 'The sign for the word “and”', ''),
    ('%', '%', 'CH', ''),
    ('$', '$', 'WH', ''),
    (':', ':', 'The abbreviation sign, which is also the colon', ''),
    (', ;', ',', 'The comma, one low dot', ''),
    ('.', '.', 'The full stop, two low dots; between digits, the decimal point', ''),
    ("'", "'", 'The apostrophe, one high dot', ''),
    ('! ?', '!?', 'The exclamation and question marks', ''),
    ('-', '-', 'The hyphen, a short bar on the baseline', ''),
    ('( ) "', '()', 'Brackets and quotation marks, two triangles of three dots', ''),
    ('+', '+', 'Plus, five dots in a cross', ''),
    ('_', '_', 'The verse divider', ''),
    ('/', '/', 'The solidus, four dots on a diagonal; a guess', ''),
    ('=', '=', 'Equals, three dots; a guess', ''),
    ('·', '·', 'The middle dot', ''),
    ('⎛ ⎝ ⎞ ⎠', '⎛⎝⎞⎠', 'Guide brackets, which mark where a line turns back', ''),
]

# The print signs docs/font-reference.md lists under Extensions: no Moon source has them, so each
# follows a pattern Moon already has. tests/site_content.py checks the list against that table.
EXTENSIONS = '−×÷\\±¼½¾€¥¢₫₺©®™@<|¶…§°*'

# The other scripts of the font, from sources/tables.py: (name, language, letters, how many of them
# Everson's chart prints as attested). The rest follow his shape rule and are guesses.
SCRIPTS = [
    ('Greek', 'el', ''.join(tb.GREEK), len(tb.GREEK_ATTESTED)),
    ('Cyrillic', 'ru', ''.join(tb.CYRILLIC), len(tb.CYRILLIC_ATTESTED)),
    ('Armenian', 'hy', ''.join(tb.ARMENIAN), len(tb.ARMENIAN_ATTESTED)),
    ('Arabic', 'ar', ''.join(tb.ARABIC), len(tb.ARABIC_ATTESTED)),
]

# Moon's numeral systems, with the year each was adopted, from docs/catalogue.md section 3, which
# takes the dates from The Moon System, 1962: (name, adopted, features, what it is). The History
# page sets the ten digits in each (#96).
NUMERAL_SYSTEMS = [
    ('Star numerals', '1847', 'ss01', 'Hooked signs: 1 a line, 0 a circle, 2 to 9 diagonals with a tick'),
    ('Arabic figures', '1880', 'ss07', 'Raised line forms of the print figures'),
    ('Number sign and A to J', '1937', '', 'The sign that says a number follows, then the letters A to J'),
    ('StaffsMaths', 'Modern', 'ss02', 'One sign per digit, for learners, each with a dot at the top left'),
]
NUMERAL_TEXT = '1234567890'

# The largest groups of the 191 books printed in Moon, from docs/catalogue.md section 8a (Fulas
# 2021, which agrees with Rutherfurd 1898): (titles, languages).
BOOK_LANGUAGES = [
    (23, 'Arabic'), (23, 'Swedish'), (20, 'German'), (19, 'Tamil'),
    (11, 'Welsh'), (11, 'Italian'), (10, 'French'), (9, 'Dutch'),
]

# The sizes the type tester offers. A short list of steps rather than a slider: a slider asks the
# reader to hunt for a value they cannot name, and every size here is one worth looking at.
SIZES = [24, 32, 48, 64, 96, 120]
SIZE_DEFAULT = 48

# The sample the "use on the web" section shows. Here rather than in the template, because the
# template is markup and this is content the highlighter has to receive exactly as written. One
# @font-face per weight from the builder's table, then the rule that uses them: the
# sample it replaced declared a face and never set any text in it (#86).
def font_face(family, file, css_weight):
    return (f'@font-face {{\n  font-family: "{family}";\n'
            f'  src: url("{file}.woff2") format("woff2");\n'
            f'  font-weight: {css_weight};\n}}')


CSS_SAMPLE = '\n'.join(
    [font_face(md.FAMILY, md.psname(style), css_weight)
     for style, (_stroke, _dot, css_weight) in bm.WEIGHTS.items()]
    + ['', f'.moon {{ font-family: "{md.FAMILY}"; }}'])
HTML_SAMPLE = f'<p class="moon" lang="en">{md.SAMPLE_TEXT}</p>'


def feature_css(features):
    """A feature string of LEVELS as the font-feature-settings value a stylesheet writes."""
    return ', '.join(f'"{tag}" {int(on)}' for tag, on in parse_features(features).items())


# The stylistic sets, in the words docs/font-reference.md uses for them: (tag, what it does, a text
# that shows it, and the source of the shapes, from the same document's Features table and
# catalogue.md section 3). The Alphabet page sets each sample with and without the set (#94).
STYLISTIC_SETS = [
    ('ss01', 'Star numerals, adopted in 1847', '1847',
     'Checked shape by shape against the plate in The Moon System, 1962 (Everson\'s System 1)'),
    ('ss02', 'StaffsMaths digits', '1847',
     'StaffsMaths, a modern system for learners (Everson\'s System 3)'),
    ('ss03', 'H as a plain ring', 'have 8 hats',
     'The 1927 key, fakoo and an old poster draw H as a ring'),
    ('ss04', 'Quotation marks as two high dots', 'he said "hello"',
     'Everson\'s proposed sign, a guess that no printed page confirms'),
    ('ss05', 'Moonwriter letter forms', 'ACDKPQ',
     'Drawn from the Possum Moon-Writer User\'s Handbook, which shows each letter as the machine '
     'writes it in its square'),
    ('ss06', 'H as a solid dot, from the 1877 sheet', 'HEAVEN',
     'From the 1877 Specimens sheet. For historical use only: a solid dot is hard to tell from the comma'),
    ('ss07', 'Arabic figures, used 1880–1937', '1847',
     'Rebuilt from the photographed plate in The Moon System, 1962, page 8'),
]

# The web section's feature table: what to write, and what it does. The levels come from LEVELS, so
# the table cannot name a level the type tester does not offer.
FEATURE_ROWS = (
    [('lang="en"', 'Turns on the Grade 2 short forms. Text in another language, or with no '
                   'language, keeps every letter.')]
    + [(feature_css(features), f'Sets the {name} level') for name, features, _css in LEVELS if features]
    + [(f'"{tag}" 1', what) for tag, what, _sample, _source in STYLISTIC_SETS])

# The specimen cards, two by two: the same phrase letter by letter and in Grade 2, then two
# stylistic sets. The phrase is short, so a card on a phone still sets it large. (label, text,
# features)
COMPARE_TEXT = 'the thing'
SPECIMEN_CARDS = [
    ('Letter by letter', COMPARE_TEXT, PLAIN),
    ('Grade 2 short forms', COMPARE_TEXT, ''),
    ('ss01: star numerals', '1847', 'ss01'),
    ('ss05: Moonwriter forms', 'ACDKPQ', 'ss05'),
]


def widest(cards):
    """The most cells any of these cards sets. Two cards in a row share one sign size, the largest
    at which the wider still fits its card, so the short forms' saving is seen at one scale (#86)."""
    return max(cells(text, features=features) for _label, text, features in cards)

# Every file a reader downloads lives under /downloads/, the site path template's one folder for
# them (workbench url-standard.md section 2, #121). The addresses they had before still answer: GitHub
# Pages cannot send a 301, so the same bytes are also written there, unlinked (OLD_DOWNLOADS).
DOWNLOADS = 'downloads'

# The printable A4 sheets tools/specimen.py draws into build/ (make specimen), in the Bold weight
# with a ruler for the print scale, published beside the pages (#94).
SHEETS = DOWNLOADS
SHEET_NAME = re.compile(r'specimen-(\d+(?:\.\d+)?)mm-p(\d+)\.pdf$')


@pass_context
def sheets(context):
    """[(cell size in mm, [(page, address)])], each PDF copied into the built site and versioned."""
    source = os.path.join(ROOT, 'build')
    found = {}
    for name in sorted(os.listdir(source)) if os.path.isdir(source) else []:
        match = SHEET_NAME.match(name)
        if match:
            found.setdefault(float(match[1]), []).append((int(match[2]), name))
    if not found:
        raise SystemExit('sheets: no build/specimen-*.pdf; run make specimen first')
    target = os.path.join(OUTPUT['dir'], SHEETS)
    os.makedirs(target, exist_ok=True)
    listed = []
    for size in sorted(found):
        pages = []
        for page, name in sorted(found[size]):
            shutil.copyfile(os.path.join(source, name), os.path.join(target, name))
            with open(os.path.join(target, name), 'rb') as f:
                digest = hashlib.sha256(f.read()).hexdigest()[:8]
            pages.append((page, f'{context.get("TO_ROOT", "")}{SHEETS}/{name}?v={digest}'))
        listed.append((f'{size:g}', pages))
    return listed


# What the font does not do, from the README's Limitations, which stays the full list. The home
# page asks each as the question a reader has, as the approved drawing does (#132). (question, answer)
LIMITS = [
    ('Has anyone read it on paper?', 'Not yet. Nobody has read the fonts in relief, and no raised '
     'print has been made. They were checked on a screen, on macOS only, not on Windows.'),
    ('Is it an official transcription?', 'No. The complete RNIB Grade 2 has exceptions that a font '
     'cannot follow. For official transcription, use dedicated software.'),
    ('Can I copy the signs as text?', 'They are copied as Latin letters. Moon is not in Unicode: '
     'the 2011 proposal was never approved.'),
    ('Does it support each language it has letters for?', 'No. Having the letters is not language '
     'support: Vietnamese tone marks, for example, fall back to the base letter.'),
    ('Is there a capital sign?', 'No. RNIB gives one for exceptional cases, but its shape is in no '
     'source this project has.'),
    ('Can I change it and share it?', f'Yes. The licence is the {md.LICENSE_NAME}.'),
]

# Until a release exists, the primary download is the OTF set the site already serves, packed
# with the licence. The file is written into the built site with fixed dates, so the same fonts
# give the same bytes and the same ?v= on every build.
FONT_SET = f'{DOWNLOADS}/moon-uniform-otf.zip'

# The address each download had before #121, and the file now served at the new one.
OLD_DOWNLOADS = {'fonts/MoonUniform-OTF.zip': FONT_SET}
OLD_SHEETS = 'sheets'


@pass_context
def font_set(context):
    """The address of the OTF set, relative to the page, versioned as asset() does."""
    import zipfile
    path = os.path.join(OUTPUT['dir'], FONT_SET)
    if not os.path.exists(path):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        files = sorted(os.listdir(os.path.join(ROOT, 'fonts', 'otf')))
        with zipfile.ZipFile(path, 'w', zipfile.ZIP_DEFLATED) as archive:
            for name, source in ([(f'otf/{n}', os.path.join(ROOT, 'fonts', 'otf', n)) for n in files]
                                 + [('OFL.txt', os.path.join(ROOT, 'OFL.txt'))]):
                # the fonts' own fixed build date, so the zip is as reproducible as they are
                stamp = datetime.datetime.fromtimestamp(md.BUILD_EPOCH, datetime.timezone.utc)
                info = zipfile.ZipInfo(f'MoonUniform/{name}', date_time=(
                    stamp.year, stamp.month, stamp.day, stamp.hour, stamp.minute, stamp.second))
                info.compress_type = zipfile.ZIP_DEFLATED
                with open(source, 'rb') as f:
                    archive.writestr(info, f.read())
    with open(path, 'rb') as f:
        digest = hashlib.sha256(f.read()).hexdigest()[:8]
    return f'{context.get("TO_ROOT", "")}{FONT_SET}?v={digest}'


# ---------------------------------------------------------------- the short forms
# Built from sources/tables.py, never typed out again: the page lists what the font actually does,
# and a table entry added there appears here without anyone remembering to update a template.

# One example word per suffix, so a reader sees the ending in a real word rather than on its own.
SUFFIX_EXAMPLES = {'ing': 'singing', 'ment': 'payment', 'tion': 'nation', 'ness': 'kindness',
                   'ound': 'sound', 'ence': 'silence', 'ful': 'careful', 'ity': 'city'}

LOGOGRAMS = ['and', 'the']
WORDSIGNS = sorted(w for w in tb.WORDSIGNS if w not in LOGOGRAMS)
ABBREVIATIONS = sorted(tb.ABBREVS)
# A word sign carries straight into a suffix: know + ing is the K sign, a hyphen, then the ing sign.
COMPOUND_EXAMPLES = ['knowing', 'likeness', 'commenting', 'thing']

# The templates receive rows, not words: a table's markup is the macro's business and building its
# rows is Python's, so no page has to know that a row is (label, text to set, features).
def rows(words, label=None, features=''):
    """One table row per word: what to call it, what to set, and at which level."""
    return [((label(w) if label else w), w, features) for w in words]


LOGOGRAM_ROWS = rows(LOGOGRAMS)
WORDSIGN_ROWS = rows(WORDSIGNS)
ABBREVIATION_ROWS = rows(ABBREVIATIONS)
SUFFIX_ROWS = [('-' + ending, SUFFIX_EXAMPLES[ending], '') for ending in tb.SUFFIXES]
COMPOUND_ROWS = rows(COMPOUND_EXAMPLES)
SPELLED_COMPOUND_ROWS = rows(sorted(tb.SPELLED_COMPOUNDS))
# The same letters as a word and inside a word, so the boundary rule can be seen rather than
# stated. The words carry it on their own; a label saying which is which would be longer than the
# entry it labels.
BOUNDARY_ROWS = [('but', 'but', ''), ('button', 'button', ''),
                 ('can', 'can', ''), ('candle', 'candle', '')]

# "the" is counted with the logograms, not with the one-letter word signs, which is how the RNIB
# sheet presents it: 23 letters that stand for a word, plus the two whole-word signs.
SHORTFORM_COUNTS = {
    'logograms': len(LOGOGRAMS),
    'wordsigns': len(WORDSIGNS),
    'abbreviations': len(ABBREVIATIONS),
    'suffixes': len(SUFFIX_ROWS),
}


# Every rule the browser check compares: a title, the text, its language, and the features to set.
CASES = [
    ('Grade 2, the default', 'the thing that counts is heather', 'en', ''),
    ('1927 books', 'the thing that counts round', 'en', 'calt=0'),
    ('Grade 1', 'the thing that counts', 'en', 'calt=0,clig=0'),
    ('Full spelling', 'the thing that counts', 'en', PLAIN),
    # These four came from sources/tables.py, so the check exercises the repertoire the font
    # actually has rather than a list of words somebody typed out once and stopped updating.
    ('One-letter word signs', ' '.join(WORDSIGNS[:12]), 'en', ''),
    ('More word signs', ' '.join(WORDSIGNS[12:]), 'en', ''),
    ('Abbreviations', ' '.join(ABBREVIATIONS), 'en', ''),
    ('Suffixes', ' '.join(SUFFIX_EXAMPLES[ending] for ending in tb.SUFFIXES), 'en', ''),
    ('Not inside a word', 'band handy sandy thin bathe whether chapel', 'en', ''),
    ('Numbers and money', '1234 and 56, £5.67 and 0.5', 'en', ''),
    ('Quotation marks', 'he said "hello" and left.', 'en', ''),
    ('German, no English rules', 'das ist ein singing test und', 'de', ''),
    ('German umlauts', 'Ärger über Straße', 'de', ''),
    ('Swedish locl', 'FADER VÅR, SOM ÄRT I HIMLOM', 'sv', ''),
    ('Greek', 'ΕΝ ΑΡΧΗ ΗΝ Ο ΛΟΓΟΣ', 'el', ''),
    ('Cyrillic', 'ОТЧЕ НАШЪ СУЩІЙ НА НЕБЕСАХЪ', 'ru', ''),
    ('Armenian', 'ՀԱՅՐ ՄԵՐ ՈՐ ԵՐԿԻՆ ԵՍ', 'hy', ''),
    ('ss01 old-style digits', '1234567890', 'en', 'ss01'),
    ('ss02 StaffsMaths digits', '1234567890', 'en', 'ss02'),
    ('ss03 H as a ring', 'have 8 hats', 'en', 'ss03'),
    ('ss04 quotes as high dots', 'he said "hello"', 'en', 'ss04'),
    # Moonwriter forms reach the letters inside a short form too: the A of "about" (#98).
    ('ss05 Moonwriter forms', 'ACDKPQ about', 'en', 'ss05'),
    ('ss06 H as the 1877 dot', 'HEAVEN heather', 'en', 'ss06'),
    ('ss07 Arabic figures, 1880-1937', '1234567890', 'en', 'ss07'),
]

# Derived from LEVELS: the features a sample was drawn with, to the class that asks the browser for
# the same thing in the live webfont.
LIVE_CLASSES = {features: css for _, features, css in LEVELS if features}


# Each level's class, to the features it sets as font-feature-settings: the type tester writes a
# level and the chosen stylistic sets as one value, since an inline value replaces the class's (#95).
LEVEL_FEATURES = {css: feature_css(features) for _, features, css in LEVELS if features}
# The levels as the feature tags an application turns off, for the Short forms page (#98).
LEVEL_TAGS = [(name, [tag for tag, on in parse_features(features).items() if not on])
              for name, features, _css in LEVELS]


def live_class(features):
    """The class that sets a live sample to the same level as the outline beside it."""
    return LIVE_CLASSES.get(features, '')


def switch_options(levels):
    """Levels as the switch macro's options: the name, the class, and the default checked."""
    return [(name, css, not css) for name, _features, css in levels]


# The front page's weight switch, from the builder's weight table; Bold is the one to emboss and
# the one the masthead sets (#86).
WEIGHT_OPTIONS = [(style, str(css_weight), style == 'Bold')
                  for style, (_stroke, _dot, css_weight) in bm.WEIGHTS.items()]


def write_sitemap(out_dir):
    """A sitemap listing every page, so a crawler does not have to discover them by following links.

    lastmod is the day the site was built rather than a per-page date: the pages are generated from
    the fonts and the tables in this repository, so any of them can change on any build, and a
    per-page date that never moves is worse than none.
    """
    day = datetime.date.today().isoformat()
    lines = ['<?xml version="1.0" encoding="UTF-8"?>',
             '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for page in PAGES:
        lines += ['  <url>',
                  f'    <loc>{html.escape(page_url(page["file"]))}</loc>',
                  f'    <lastmod>{day}</lastmod>',
                  f'    <priority>{page["priority"]}</priority>',
                  '  </url>']
    lines.append('</urlset>')
    path = os.path.join(out_dir, 'sitemap.xml')
    with open(path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines) + '\n')
    print(f'wrote {path} ({len(PAGES)} pages)')


def write_old_downloads(out_dir):
    """Writes each download again at the address it had before #121, so an old link still works.
    GitHub Pages cannot answer a 301, and a PDF or a zip cannot carry a refresh as a page can."""
    for old, new in OLD_DOWNLOADS.items():
        os.makedirs(os.path.dirname(os.path.join(out_dir, old)), exist_ok=True)
        shutil.copyfile(os.path.join(out_dir, new), os.path.join(out_dir, old))
    sheets_dir = os.path.join(out_dir, SHEETS)
    names = [n for n in sorted(os.listdir(sheets_dir)) if SHEET_NAME.match(n)]
    os.makedirs(os.path.join(out_dir, OLD_SHEETS), exist_ok=True)
    for name in names:
        shutil.copyfile(os.path.join(sheets_dir, name), os.path.join(out_dir, OLD_SHEETS, name))
    print(f'wrote {len(OLD_DOWNLOADS) + len(names)} downloads at their old addresses')


# RFC 9116: how to report a security problem, at the path the site path template names (#121).
# Expires stays under the RFC's one year, and every deploy writes it again.
SECURITY_TXT = '.well-known/security.txt'
SECURITY_DAYS = 364


def security_txt(now):
    expires = (now + datetime.timedelta(days=SECURITY_DAYS)).replace(microsecond=0)
    return (f'Contact: mailto:{md.SITE_EMAIL}\n'
            f'Expires: {expires.strftime("%Y-%m-%dT%H:%M:%SZ")}\n'
            f'Policy: {md.REPOSITORY}/security/policy\n'
            'Preferred-Languages: en\n'
            f'Canonical: {md.SITE_URL}{SECURITY_TXT}\n')


def write_security_txt(out_dir):
    path = os.path.join(out_dir, SECURITY_TXT)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(security_txt(datetime.datetime.now(datetime.timezone.utc)))
    print(f'wrote {path}')


def write_robots(out_dir):
    """Everything is public and indexable; the file exists to point at the sitemap and to stop a
    crawler guessing that something here is off limits."""
    path = os.path.join(out_dir, 'robots.txt')
    with open(path, 'w', encoding='utf-8') as f:
        f.write('User-agent: *\nAllow: /\n\n'
                f'Sitemap: {md.SITE_URL}sitemap.xml\n')
    print(f'wrote {path}')


def copy_assets(template_dir, out_dir):
    """Copies site/static. Stylesheets and scripts are files, not strings in a template.

    A stylesheet is the one file changed on the way: its font addresses are versioned, so it is
    written exactly as published_bytes() hashed it.
    """
    source = os.path.join(template_dir, 'static')
    if not os.path.isdir(source):
        return
    target = os.path.join(out_dir, 'static')
    shutil.rmtree(target, ignore_errors=True)
    shutil.copytree(source, target)
    for name in sorted(os.listdir(target)):
        if name.endswith('.css'):
            with open(os.path.join(target, name), 'wb') as f:
                f.write(published_bytes(f'static/{name}'))
    print(f'copied {source} -> {target}')
    for path in TEXT_FONT:
        os.makedirs(os.path.dirname(os.path.join(out_dir, path)), exist_ok=True)
        with open(os.path.join(out_dir, path), 'wb') as f:
            f.write(published_bytes(path))
    print(f'wrote the text face and its licence into {out_dir}/fonts/jost')


# The old address of every page. GitHub Pages cannot send a 301, so each old /<name>.html answers
# with a small page that sends the reader on and tells search engines where the page lives now.
def redirect_page(file):
    target = page_url(file)
    return ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
            '<title>Moved</title>\n'
            f'<link rel="canonical" href="{html.escape(target)}">\n'
            '<meta name="robots" content="noindex">\n'
            f'<meta http-equiv="refresh" content="0; url={html.escape(page_folder(file))}">\n'
            '</head>\n<body>\n'
            f'<p>This page moved to <a href="{html.escape(page_folder(file))}">'
            f'{html.escape(target)}</a>.</p>\n</body>\n</html>\n')


def changed_on(day):
    """An ISO date as the privacy page writes it: December 14, 2026."""
    date = datetime.date.fromisoformat(day)
    return f'{date:%B} {date.day}, {date.year}'


# The pages GitHub Pages serves for an address it has no page for: not in PAGES, never indexed.
ERROR_PAGES = {'404.html': 'Page not found', '410.html': 'This page was removed'}


def render_pages(env, template_dir, out_dir):
    """Renders every page template into its folder, and one redirect page per old address. A name
    starting with _ is a shell and partials/ is not a page. An error page stays at the root, where
    GitHub Pages looks for it, and links from the site root, as it is served at any depth (#125)."""
    written = 0
    for name in sorted(os.listdir(template_dir)):
        if not name.endswith('.html') or name.startswith('_'):
            continue
        if name in ERROR_PAGES:
            target, root = name, '/'
        else:
            target, root = built_path(name), root_of(name)
        page = open_external(env.get_template(name).render(TO_ROOT=root))
        os.makedirs(os.path.dirname(os.path.join(out_dir, target)), exist_ok=True)
        with open(os.path.join(out_dir, target), 'w', encoding='utf-8') as f:
            f.write(page)
        written += 1
        print(f'wrote {os.path.join(out_dir, target)}')
    # one page per version, from the shell _release.html, at release-notes/<version>/ (#121)
    for release in RELEASES:
        target = built_path(release['file'])
        os.makedirs(os.path.join(out_dir, os.path.dirname(target)), exist_ok=True)
        with open(os.path.join(out_dir, target), 'w', encoding='utf-8') as f:
            f.write(open_external(env.get_template('_release.html').render(
                TO_ROOT=root_of(release['file']), PAGE=release['file'], release=release)))
        print(f'wrote {os.path.join(out_dir, target)}')
    for page in PAGES:
        if page['file'] != 'index.html' and page.get('bar', True):
            with open(os.path.join(out_dir, page['file']), 'w', encoding='utf-8') as f:
                f.write(redirect_page(page['file']))
    if not written:
        raise SystemExit(f'no page templates found in {template_dir}')


def main():
    template_dir, out_dir = sys.argv[1], sys.argv[2]
    env = Environment(loader=FileSystemLoader(template_dir), undefined=StrictUndefined,
                      autoescape=True, trim_blocks=False)
    env.globals.update(moon=moon, drawn=drawn, cells=cells, grid=grid, spec=spec, figure=figure, code=code,
                       src=src, doc=doc, report_bug=report_bug, asset=asset, photo=photo, meta=md, font_facts=font_facts(),
                       PAGES=PAGES, PAGE_BY_ID=PAGE_BY_ID, page_url=page_url, PRODUCT=PRODUCT,
                       ERROR_PAGES=ERROR_PAGES, changed_on=changed_on, RELEASES=RELEASES,
                       page_href=page_href, json_ld=json_ld,
                       PLAIN=PLAIN, LEVELS=LEVELS, SAMPLES=SAMPLES,
                       WATERFALL_ROWS=WATERFALL_ROWS, WEIGHT_ROWS=WEIGHT_ROWS,
                       BASE_SIGNS=BASE_SIGNS, WANTED=WANTED, HISTORICAL_WORDS=HISTORICAL_WORDS,
                       CSS_SAMPLE=CSS_SAMPLE, HTML_SAMPLE=HTML_SAMPLE, FEATURE_ROWS=FEATURE_ROWS,
                       SPECIMEN_CARDS=SPECIMEN_CARDS,
                       LIMITS=LIMITS, font_set=font_set, sheets=sheets, KEY_MAP=KEY_MAP,
                       EXTENSIONS=EXTENSIONS, SCRIPTS=SCRIPTS, STYLISTIC_SETS=STYLISTIC_SETS,
                       NAV=NAV, widest=widest,
                       PAGE='', DOWNLOAD_URL=DOWNLOAD_URL,
                       SIZES=SIZES, SIZE_DEFAULT=SIZE_DEFAULT,
                       LOGOGRAM_ROWS=LOGOGRAM_ROWS, WORDSIGN_ROWS=WORDSIGN_ROWS,
                       ABBREVIATION_ROWS=ABBREVIATION_ROWS, SUFFIX_ROWS=SUFFIX_ROWS,
                       COMPOUND_ROWS=COMPOUND_ROWS, SPELLED_COMPOUND_ROWS=SPELLED_COMPOUND_ROWS,
                       BOUNDARY_ROWS=BOUNDARY_ROWS, SHORTFORM_COUNTS=SHORTFORM_COUNTS,
                       CASES=CASES)
    env.filters['live_class'] = live_class
    env.filters['switch_options'] = switch_options
    env.globals['WEIGHT_OPTIONS'] = WEIGHT_OPTIONS
    # the type tester's alternates and the levels it writes with them (#95)
    env.globals['STYLISTIC_SETS'] = STYLISTIC_SETS
    env.globals['LEVEL_FEATURES'] = LEVEL_FEATURES
    # the History page's numeral systems and languages (#96)
    env.globals.update(NUMERAL_SYSTEMS=NUMERAL_SYSTEMS, NUMERAL_TEXT=NUMERAL_TEXT,
                       BOOK_LANGUAGES=BOOK_LANGUAGES)
    # the Research page's 1927 excerpt, braille transport and citation (#97)
    env.globals.update(EXCERPT_1927=EXCERPT_1927, LEVEL_1927=LEVEL_1927, CITATION=citation(),
                       TRANSPORT_TEXT=TRANSPORT_TEXT, TRANSPORT_SAMPLE=transport_sample())
    env.globals['LEVEL_TAGS'] = LEVEL_TAGS   # the Short forms page's feature tags (#98)

    os.makedirs(out_dir, exist_ok=True)
    OUTPUT['dir'] = out_dir
    render_pages(env, template_dir, out_dir)
    copy_assets(template_dir, out_dir)
    write_sitemap(out_dir)
    write_robots(out_dir)
    write_security_txt(out_dir)
    write_old_downloads(out_dir)


if __name__ == '__main__':
    main()
