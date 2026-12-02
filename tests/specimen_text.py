#!/usr/bin/env python3
"""Every specimen's live text sets the glyphs of its drawing (#81).

A fixed specimen on the site is live text in the webfont with the build's drawing of it hidden
beside it. The text is what a reader sees, so it must ask the browser for exactly what the drawing
shows. For each specimen on every built page this reads what a browser reads, as the page states it:

- the text and its `lang`;
- the features: the level class's font-feature-settings, read from site/static/site.css, or the
  inline font-feature-settings;
- the weight: the inline font-weight, else the 400 of `.mn__text`; an inline font-family of Moon
  Uniform Dotty sets the dotted family;

shapes it with HarfBuzz, the script left for HarfBuzz to infer from the text as a browser does,
and expects that glyph sequence, drawn, to be the drawing's path, and its advance to be the
data-cells the page carries. It also expects one accessible name per specimen: the wrapper's
aria-label, the text, with the live text and the drawing both hidden from the accessibility tree.

Run it after `make site`; `make validate` does.

Usage: specimen_text.py [built-site-dir]   -> exit 1 listing every specimen that differs
"""
import glob, html, os, re, sys
import uharfbuzz as hb

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import site_assets as sa  # noqa: E402  its outline() draws the glyphs this test shaped

SPECIMEN = re.compile(
    r'<span class="mn" role="img" aria-label="([^"]*)" data-cells="([^"]*)" '
    r'style="--w:[^"]*"><span class="mn__text([^"]*)" lang="([^"]*)" aria-hidden="true"'
    r'(?: style="([^"]*)")?>([^<]*)</span><svg [^>]*aria-hidden="true"><path fill="currentColor" '
    r'd="([^"]*)"/></svg></span>')
SETTING = re.compile(r'["\'](\w{4})["\']\s*(\d)')


def css_levels():
    """Each level class's features, as site.css hands them to the browser."""
    css = re.sub(r'/\*.*?\*/', '', open(os.path.join(ROOT, 'site', 'static', 'site.css'),
                                         encoding='utf-8').read(), flags=re.S)
    levels = {}
    for name, body in re.findall(r'^\.([\w-]+)\s*\{([^}]*)\}', css, flags=re.M):
        rule = re.search(r'(?<![-\w])font-feature-settings:\s*([^;]+);', body)
        if rule:
            levels[name] = {tag: bool(int(on)) for tag, on in SETTING.findall(rule.group(1))}
    return levels


def features_of(classes, style, levels):
    features = {}
    for name in classes.split():
        if name not in levels:
            return None
        features.update(levels[name])
    rule = re.search(r'font-feature-settings:([^;]+);', style)
    if rule:
        features.update({tag: bool(int(on)) for tag, on in SETTING.findall(rule.group(1))})
    return features


def weight_of(style):
    if re.search(r"font-family:'" + re.escape(sa.md.DOTTY_FAMILY) + "';", style):
        return sa.DOTTY   # the dotted family, one style (#86)
    rule = re.search(r'font-weight:(\d+);', style)
    value = int(rule.group(1)) if rule else 400
    return next((name for name, css in sa.CSS_WEIGHTS.items() if css == value), None)


def shaped(text, lang, features, weight):
    """What a browser that applies the font's rules sets: the names and the advances."""
    font, hbfont = sa.load(weight)
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    buf.language = lang
    hb.shape(hbfont, buf, features)
    return (font, [font.getGlyphName(i.codepoint) for i in buf.glyph_infos],
            [p.x_advance for p in buf.glyph_positions])


def main():
    site = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'build', 'site')
    if not os.path.isdir(site):
        sys.exit(f'specimen_text: {site} is not built; run make site first')
    levels = css_levels()
    problems, checked = [], 0
    for page in sorted(glob.glob(os.path.join(site, '**', 'index.html'), recursive=True)):
        name = os.path.relpath(page, site)
        source = open(page, encoding='utf-8').read()
        found = SPECIMEN.findall(source)
        # the browser check's reference rows are pictures, checked by tests/drawings.py
        boxes = len(re.findall(r'<span class="mn"', source))
        if len(found) != boxes:
            problems.append(f'{name}: {boxes - len(found)} specimens do not have the shape '
                            'moon() writes')
        for label, cells, classes, lang, style, text, path in found:
            text, label = html.unescape(text), html.unescape(label)
            where = f'{name}: {text!r}'
            if label != text:
                problems.append(f'{where}: accessible name {label!r} is not the text')
            features = features_of(classes, html.unescape(style), levels)
            weight = weight_of(style)
            if features is None or weight is None:
                problems.append(f'{where}: class {classes!r} or style {style!r} names no level '
                                'or weight site.css defines')
                continue
            font, names, advances = shaped(text, lang, features, weight)
            if sa.outline(names, advances, font.getGlyphSet()) != path:
                problems.append(f'{where} ({lang}, {features or "default"}, {weight}): the text '
                                f'sets {" ".join(names)}, which is not the drawing')
            if f'{round(sum(advances) / sa.UPM, 2):g}' != cells:
                problems.append(f'{where}: the text sets {sum(advances) / sa.UPM:g} cells, '
                                f'the page says {cells}')
            checked += 1
    if not checked:
        problems.append('no specimen with live text found')
    # The owner's 1x monitor steps every sign that `antialiased` thins (#81): Moon text takes the
    # system's smoothing, and the bar's mark is text, not a drawing.
    css = re.sub(r'/\*.*?\*/', '', open(os.path.join(ROOT, 'site', 'static', 'site.css'), encoding='utf-8').read(), flags=re.S)
    for selector in ('.mn__text', '.live'):
        rule = re.search(re.escape(selector) + r'\s*\{([^}]*)\}', css)
        if not rule or not re.search(r'-webkit-font-smoothing:\s*auto', rule.group(1)):
            problems.append(f'site.css: {selector} does not set -webkit-font-smoothing: auto')
    bar = open(os.path.join(ROOT, 'site', 'partials', 'bar.html'), encoding='utf-8').read()
    if 'drawn=True' in bar:
        problems.append('site/partials/bar.html draws the mark instead of setting it as text')
    for problem in problems:
        print(f'FAIL  {problem}')
    print(f'specimen text: {checked} specimens, {"fail" if problems else "pass"}')
    return 1 if problems else 0


if __name__ == '__main__':
    sys.exit(main())
