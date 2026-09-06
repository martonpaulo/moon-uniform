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
    code(source, language)                                 a code sample, highlighted at build time
    meta                                                   sources/metadata.py itself
    font_facts                                             counts read from the compiled font

Usage: site_assets.py <template-dir> <output-dir>
"""
import os, re, shutil, sys, html, hashlib
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from jinja2 import Environment, FileSystemLoader, StrictUndefined
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import get_lexer_by_name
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

    # One path for the whole line, not one per glyph. Each edge is then antialiased once, in a
    # single pass over one compound shape, which is the standard remedy for the artefacts that
    # appear where a renderer antialiases many adjacent shapes independently.
    pen = SVGPathPen(glyphset)
    x = 0
    for name, advance in zip(names, advances):
        glyphset[name].draw(TransformPen(pen, (1, 0, 0, -1, x, 0)))
        x += advance
    outline = pen.getCommands()
    # --w is the aspect ratio, so the stylesheet can size a specimen by height in running text or by
    # width in the masthead without knowing anything about the string.
    aspect = width / (ASCENT + DESCENT)
    return Markup(
        f'<svg class="mn" role="img" aria-label="{html.escape(text)}" '
        f'data-cells="{round(width / UPM, 2):g}" viewBox="0 -{ASCENT} {width} {ASCENT + DESCENT}" '
        f'style="--w:{aspect:.4f}" preserveAspectRatio="xMinYMid meet" focusable="false">'
        f'<path fill="currentColor" d="{outline}"/></svg>')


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
            return held_link(value, label)
        return f'<a href="{html.escape(value)}">{html.escape(label)}</a>'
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
    """
    facts = font_facts()
    rows = [
        ('Author', md.AUTHOR),
        ('Author site', md.AUTHOR_SITE),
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
        f'<div class="hoverable"><dt>{html.escape(label)}</dt><dd>{linkify(str(value))}</dd></div>'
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
}

# A document in the repository, read on the code host rather than downloaded.
DOC_BASE = f'{md.REPOSITORY.rstrip("/")}/blob/main/'
REPO_SLUG = md.REPOSITORY.rstrip('/').split('github.com/')[-1]

# What a refused pointer says. Written once: the same sentence explains the held links and
# the download button, because it is the same reason in both places.
TIP_PRIVATE = 'The repository is still private, so this page cannot be opened yet.'
TIP_UNRELEASED = 'No public release yet. The fonts are published once a Moon reader has tested them on paper.'


def src(key, text):
    """Links a phrase to the source that establishes it."""
    url, title = SOURCES[key]
    return Markup(f'<a href="{html.escape(url)}" title="{html.escape(title)}">'
                  f'{html.escape(text)}</a>')


def held_link(url, text):
    """An address into the repository, which nobody outside can open yet.

    The repository is private, so an address into it is written as a held-back link rather than an
    anchor: the address is carried in data-href and the page says plainly that it is not public.
    site.js asks the code host once whether the repository has become readable and turns these into
    real links if it has, so the day the repository is made public the site follows on its own,
    without being rebuilt. Every address into the repository goes through here — the prose links,
    the colophon and the specification table alike — so there is one state, not three.
    """
    return Markup(f'<span class="held" data-href="{html.escape(url)}" '
                  f'data-tip="{html.escape(TIP_PRIVATE)}">{html.escape(text)}</span>')


def doc(path, text):
    """Points a phrase at a file in the repository."""
    return held_link(DOC_BASE + path if path else md.REPOSITORY, text)


def asset(path):
    """A static file, addressed by what is in it.

    Without this the browser keeps whatever copy of the stylesheet it already has, and a fix that
    is deployed is a fix the reader does not see. The name changes when the bytes change, so a
    cached copy is never the wrong copy.
    """
    with open(os.path.join(ROOT, 'web', path), 'rb') as f:
        digest = hashlib.sha256(f.read()).hexdigest()[:8]
    return Markup(f'{html.escape(path)}?v={digest}')


def open_external(page):
    """Sends every link that leaves the site to a new tab.

    Written here rather than on each anchor: a rule that has to be remembered in markup is a rule
    that will be forgotten the next time a link is added. Only links with a scheme leave the site,
    so the masthead's own navigation and the page fragments stay in the tab the reader is in, and
    a mail address is left to open the reader's mail program rather than a blank tab.
    """
    return re.sub(r'<a (?![^>]*\btarget=)(?=[^>]*href="https?://)',
                  '<a target="_blank" rel="noopener noreferrer" ', page)


# Values the templates share, named once here rather than repeated as literals in the markup.
PLAIN = 'calt=0,clig=0,liga=0'      # every short form off: the letters as they are

LEVELS = [
    ('Grade 2', ''),
    ('1927 books', 'calt=0'),
    ('Grade 1', 'calt=0,clig=0'),
    ('Full spelling', PLAIN),
]

# The waterfall steps down the specimen scale. The label names the size at the browser's default
# text size; the value is the token, so the whole ladder grows when a reader enlarges their text.
WATERFALL = [
    ('48 px', 'var(--sign-xl)', 'the moon'),
    ('40 px', 'var(--sign-lg)', 'reading by hand'),
    ('32 px', 'var(--sign-md)', md.SAMPLE_TEXT),
    ('24 px', 'var(--sign-sm)', 'commenting knowing likeness'),
]

SAMPLES = [
    ('el', 'ΕΝ ΑΡΧΗ ΗΝ Ο ΛΟΓΟΣ'),
    ('ru', 'ОТЧЕ НАШЪ'),
    ('hy', 'ՀԱՅՐ ՄԵՐ'),
    ('de', 'Ärger über Straße'),
]

# The sample the "get it" section shows. Here rather than in the template, because the template is
# markup and this is content the highlighter has to receive exactly as written.
CSS_SAMPLE = """@font-face {
  font-family: "Moon Uniform";
  src: url("MoonUniform-Regular.woff2") format("woff2"),
       url("MoonUniform-Regular.otf")   format("opentype");
  font-weight: 400;
}

/* Grade 2 is what you get by default. Shorten less with these: */
.grade-1 { font-feature-settings: "calt" 0, "clig" 0; }
.full    { font-feature-settings: "calt" 0, "clig" 0, "liga" 0; }"""


# Every rule the browser check compares: a title, the text, its language, and the features to set.
CASES = [
    ('Grade 2, the default', 'the thing that counts is heather', 'en', ''),
    ('1927 style', 'the thing that counts round', 'en', 'calt=0'),
    ('Grade 1', 'the thing that counts', 'en', 'calt=0,clig=0'),
    ('Full spelling', 'the thing that counts', 'en', PLAIN),
    ('One-letter word signs', 'but can do every from go have just know like more not people', 'en', ''),
    ('More word signs', 'quite rather some that very was it you which child', 'en', ''),
    ('Abbreviations', 'about after again could good necessary little letter said should would your', 'en', ''),
    ('Suffixes', 'singing payment nation kindness sound silence careful city', 'en', ''),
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
    ('ss06 H as the 1877 dot', 'HEAVEN heather', 'en', 'ss06'),
]

# The CSS class that turns the same features off in the live webfont, so the browser is asked to do
# what the drawn outline was given. One mapping, in one place.
LIVE_CLASSES = {
    PLAIN: 'ghalf',
    'calt=0,clig=0': 'g1',
    'calt=0': 'g1927',
}


def live_class(features):
    """The class that sets a live sample to the same level as the outline beside it."""
    return LIVE_CLASSES.get(features, '')


def copy_assets(template_dir, out_dir):
    """Copies web/static verbatim. Stylesheets and scripts are files, not strings in a template."""
    source = os.path.join(template_dir, 'static')
    if not os.path.isdir(source):
        return
    target = os.path.join(out_dir, 'static')
    shutil.rmtree(target, ignore_errors=True)
    shutil.copytree(source, target)
    print(f'copied {source} -> {target}')


def render_pages(env, template_dir, out_dir):
    """Renders every page template. A name starting with _ is a shell, and partials/ is not a page."""
    written = 0
    for name in sorted(os.listdir(template_dir)):
        if not name.endswith('.html') or name.startswith('_'):
            continue
        page = open_external(env.get_template(name).render())
        with open(os.path.join(out_dir, name), 'w', encoding='utf-8') as f:
            f.write(page)
        written += 1
        print(f'wrote {os.path.join(out_dir, name)}')
    if not written:
        raise SystemExit(f'no page templates found in {template_dir}')


def main():
    template_dir, out_dir = sys.argv[1], sys.argv[2]
    env = Environment(loader=FileSystemLoader(template_dir), undefined=StrictUndefined,
                      autoescape=True, trim_blocks=False)
    env.globals.update(moon=moon, cells=cells, grid=grid, spec=spec, figure=figure, code=code,
                       src=src, doc=doc, asset=asset, meta=md, font_facts=font_facts(),
                       REPO_SLUG=REPO_SLUG, TIP_UNRELEASED=TIP_UNRELEASED,
                       PLAIN=PLAIN, LEVELS=LEVELS, WATERFALL=WATERFALL, SAMPLES=SAMPLES,
                       CSS_SAMPLE=CSS_SAMPLE,
                       CASES=CASES)
    env.filters['live_class'] = live_class

    os.makedirs(out_dir, exist_ok=True)
    render_pages(env, template_dir, out_dir)
    copy_assets(template_dir, out_dir)


if __name__ == '__main__':
    main()
