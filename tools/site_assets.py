#!/usr/bin/env python3
"""Builds the specimen site: Jinja templates in web/, shaped Moon specimens, into build/site/.

The published page cannot rely on the browser to draw Moon. The contractions are chained contextual
substitutions registered under one language system, and how much of that an engine applies — and
whether it hands the shaper the document language at all — varies between Blink, WebKit and Gecko
and between the platforms each of them runs on. A specimen that renders as plain Latin letters on
someone's phone is worse than no specimen.

So every fixed specimen is shaped here, with the same HarfBuzz the tests use, and written into the
page as outlines. Only the type tester and the browser check use the live webfont, and both say so.

Templates get these functions and values:

    moon(text, lang='en', features='', weight='Regular')   inline SVG of the shaped text
    cells(text, ...)                                       how many Moon cells it occupies
    grid(chars, ...)                                       one labelled cell per character
    spec()                                                 the specification table from metadata.json
    figure(name, label)                                    a figure from build/, inlined and recoloured
    meta                                                   sources/metadata.py itself
    font_facts                                             counts read from the compiled font

Usage: site_assets.py <template-dir> <output-dir>
"""
import os, re, sys, html
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from jinja2 import Environment, FileSystemLoader, StrictUndefined
from markupsafe import Markup

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
UPM = 1000
ASCENT, DESCENT = 780, 220        # the SVG window, in font units above and below the baseline
SCRIPTS = {'el': 'Grek', 'ru': 'Cyrl', 'hy': 'Armn', 'ar': 'Arab'}

sys.path.insert(0, os.path.join(ROOT, 'sources'))
import metadata as md   # noqa: E402

_fonts = {}


def load(weight):
    """One TTFont and one HarfBuzz font per weight, kept for the whole run."""
    if weight not in _fonts:
        path = os.path.join(ROOT, 'fonts', 'otf', f'MoonUniform-{weight}.otf')
        blob = hb.Blob.from_file_path(path)
        _fonts[weight] = (TTFont(path), hb.Font(hb.Face(blob)))
    return _fonts[weight]


def parse_features(spec):
    out = {}
    for part in filter(None, (p.strip() for p in str(spec).split(','))):
        tag, _, value = part.partition('=')
        out[tag.strip()] = bool(int(value or 1))
    return out


def shape(text, lang, features, weight):
    font, hbfont = load(weight)
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    buf.language = lang
    buf.script = SCRIPTS.get(lang, 'Latn')
    hb.shape(hbfont, buf, parse_features(features))
    names = [font.getGlyphName(i.codepoint) for i in buf.glyph_infos]
    advances = [p.x_advance for p in buf.glyph_positions]
    return font, names, advances


def moon(text, lang='en', features='', weight='Regular'):
    """The text, shaped and drawn as outlines. currentColor so the stylesheet still owns the colour.

    The coordinates are flipped and offset as the path is drawn, rather than by a transform on the
    element. Font space runs upwards and SVG space downwards, and a rasteriser that has to apply a
    negative scale before antialiasing gives visibly rougher edges than one handed final numbers.
    """
    font, names, advances = shape(text, lang, features, weight)
    glyphset = font.getGlyphSet()
    width = int(sum(advances)) or UPM
    paths, x = [], 0
    for name, advance in zip(names, advances):
        pen = SVGPathPen(glyphset)
        glyphset[name].draw(TransformPen(pen, (1, 0, 0, -1, x, 0)))
        d = pen.getCommands()
        if d:
            paths.append(f'<path d="{d}"/>')
        x += advance
    # --w is the aspect ratio, so the stylesheet can size a specimen by height in running text or by
    # width in the masthead without knowing anything about the string.
    aspect = width / (ASCENT + DESCENT)
    return Markup(
        f'<svg class="mn" role="img" aria-label="{html.escape(text)}" '
        f'data-cells="{round(width / UPM, 2):g}" viewBox="0 -{ASCENT} {width} {ASCENT + DESCENT}" '
        f'style="--w:{aspect:.4f}" preserveAspectRatio="xMinYMid meet" focusable="false">'
        f'<g fill="currentColor">{"".join(paths)}</g></svg>')


def cells(text, lang='en', features='', weight='Regular'):
    _, _, advances = shape(text, lang, features, weight)
    return int(round(sum(advances) / UPM))


def grid(chars, lang='en', features='', weight='Regular'):
    """One cell per character: the sign, and under it the character it stands for."""
    return Markup(''.join(
        f'<div class="ch">{moon(ch, lang, features, weight)}<span>{html.escape(ch)}</span></div>'
        for ch in chars if not ch.isspace()))


def linkify(value):
    if value.startswith('http'):
        return f'<a href="{html.escape(value)}">{html.escape(value.split("://")[-1])}</a>'
    if '@' in value and ' ' not in value:
        return f'<a href="mailto:{html.escape(value)}">{html.escape(value)}</a>'
    return html.escape(value)


def figure(name, label):
    """Inlines a figure from build/ so it takes the page's colours instead of arriving as an image.

    tools/boustrophedon.py writes a standalone SVG with a white ground and black marks, which is
    right for a file on its own and wrong on a warm sheet: a pure white rectangle in the middle of
    the page reads as a hole. Inlined, the ground goes and the marks become currentColor.
    """
    path = os.path.join(ROOT, 'build', name)
    with open(path, encoding='utf-8') as f:
        svg = f.read()
    svg = re.sub(r'<rect[^>]*fill="white"[^>]*/>', '', svg, count=1)
    svg = svg.replace(' fill="black"', '')
    svg = svg.replace('<svg ', f'<svg class="figure" role="img" aria-label="{html.escape(label)}" '
                               'fill="currentColor" ', 1)
    return Markup(svg)


def font_facts():
    """Counts read from the binary. A number in a specimen has to be the font's own."""
    font, _ = load('Regular')
    return {'codepoints': len(font.getBestCmap()), 'glyphs': len(font.getGlyphOrder())}


def spec():
    """The specification table.

    The labels and the order live here, in the page's own code, and the values come from
    metadata.json. A field left empty there is simply not shown, so the table never has a blank row
    and metadata.json never repeats itself to feed it.
    """
    facts = font_facts()
    rows = [
        ('Designer', md.AUTHOR),
        ('Designer site', md.AUTHOR_SITE),
        ('Foundry', md.FOUNDRY),
        ('Version', md.VERSION),
        ('Released', md.RELEASED),
        ('Status', md.STATUS),
        ('Styles', ', '.join(md.STYLES) + f', and {md.DOTTY_FAMILY}'),
        ('Formats', ', '.join(md.FORMATS)),
        ('OpenType features', ', '.join(md.FEATURES)),
        ('Scripts', ', '.join(md.SCRIPTS)),
        ('Languages', ', '.join(md.LANGUAGES)),
        ('Character set', f'{facts["codepoints"]} code points, {facts["glyphs"]} glyphs'),
        ('Licence', md.LICENSE_NAME),
        ('Trademark', md.TRADEMARK),
        ('Sample text', md.SAMPLE_TEXT),
        ('Repository', md.REPOSITORY),
        ('Issues', f'{md.REPOSITORY}/issues' if md.REPOSITORY else ''),
        ('Contact', md.EMAIL),
        ('Funding', md.FUNDING),
        ('Credits', ', '.join(md.CREDITS)),
    ]
    return Markup(''.join(
        f'<div class="spec-row"><dt>{html.escape(label)}</dt><dd>{linkify(str(value))}</dd></div>'
        for label, value in rows if str(value).strip()))


def main():
    template_dir, out_dir = sys.argv[1], sys.argv[2]
    env = Environment(loader=FileSystemLoader(template_dir), undefined=StrictUndefined,
                      autoescape=True, trim_blocks=False)
    env.globals.update(moon=moon, cells=cells, grid=grid, spec=spec, figure=figure,
                       meta=md, font_facts=font_facts())

    os.makedirs(out_dir, exist_ok=True)
    written = 0
    for name in sorted(os.listdir(template_dir)):
        if not name.endswith('.html') or name.startswith('_'):   # _base.html is a template, not a page
            continue
        page = env.get_template(name).render()
        with open(os.path.join(out_dir, name), 'w', encoding='utf-8') as f:
            f.write(page)
        written += 1
        print(f'wrote {os.path.join(out_dir, name)}')
    if not written:
        raise SystemExit(f'no page templates found in {template_dir}')


if __name__ == '__main__':
    main()
