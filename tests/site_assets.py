#!/usr/bin/env python3
"""Checks the built specimen site against the frame parts of the 2026-09-26 site standard (#39).

- Every local file a built page names (src, href, srcset) carries ?v=<first 8 hex of its sha256>,
  and so does every font address inside a built stylesheet, so a changed file always has a new
  address and a cached copy is never the wrong copy.
- No template in site/ commits a version: tools/site_assets.py's asset() writes it at build time.
- The external-link arrow is the one CSS rule, not an SVG in each link; the bar stacks with the
  --z-header token; the hover rules sit in one pointer-only Interaction section.
- The home page's findings of the 2026-12-01 audit stay fixed: the copy button shows on a touch
  screen (#61), the hero's action is a link that works (#62), the History page has one name (#63), a code sample wraps on a phone (#64), each
  destination is linked once and the footer links out only (#65), and a list in the column keeps
  its rules on the column's edges (#66).
- The home page keeps what the owner approved on 2026-12-02 (#86): each download row says what
  its format is for, the web sample is highlighted, pre-release is said once, the bar links
  #download and the sitemap lists no fragment.
- The home page is the drawing the owner approved on 2026-12-23 (#132): the title, the main piece,
  the price line and the demonstration come in that order; the demonstration's first state is in
  the page, every sign read and named, so it reads with scripts off; a page that links a release
  does not say no release is published; the text face is served with its licence.
- Live Moon text sits on the baseline the site was tuned for, whatever the fonts' line (#100).

Usage: site_assets.py [built-site-dir]    (default build/site; run after `make site`)
"""
import glob, hashlib, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ATTRIBUTE = re.compile(r'\b(src|href|srcset)="([^"]*)"')
CSS_URL = re.compile(r'url\("([^"]+)"\)')
POINTER = '@media (hover: hover) and (pointer: fine)'


def local(address):
    """A file of this site, as opposed to a page, a fragment, a scheme or a data address."""
    path = address.split('#')[0].split('?')[0]
    return bool(path) and not re.match(r'^[a-zA-Z][a-zA-Z0-9+.-]*:|^//', path) \
        and not path.endswith(('.html', '/'))


def check_version(base, address, where, problems):
    path, _, query = address.partition('?')
    file = os.path.normpath(os.path.join(base, path))
    if not os.path.isfile(file):
        problems.append(f'{where}: {address} names no file')
        return
    with open(file, 'rb') as f:
        want = hashlib.sha256(f.read()).hexdigest()[:8]
    if query != f'v={want}':
        problems.append(f'{where}: {address} should end ?v={want}')


def main():
    site = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'build', 'site')
    if not os.path.isdir(site):
        sys.exit(f'site_assets: {site} is not built; run make site first')
    problems = []
    checked = 0
    for page in sorted(glob.glob(os.path.join(site, '**', '*.html'), recursive=True)):
        name = os.path.relpath(page, site)
        text = open(page, encoding='utf-8').read()
        if 'class="external-icon"' in text:
            problems.append(f'{name}: carries an external-link SVG; the arrow is the CSS rule')
        for attr, value in ATTRIBUTE.findall(text):
            addresses = [c.strip().split(' ')[0] for c in value.split(',')] if attr == 'srcset' \
                else [value]
            for address in filter(local, addresses):
                # a root-absolute address, as an error page writes (#125), starts at the site root
                base = site if address.startswith('/') else os.path.dirname(page)
                check_version(base, address.lstrip('/'), name, problems)
                checked += 1
    for sheet in sorted(glob.glob(os.path.join(site, 'static', '*.css'))):
        text = open(sheet, encoding='utf-8').read()
        for address in filter(local, CSS_URL.findall(text)):
            check_version(os.path.dirname(sheet), address,
                          os.path.relpath(sheet, site), problems)
            checked += 1

    for template in sorted(glob.glob(os.path.join(ROOT, 'site', '**', '*.html'), recursive=True)):
        if re.search(r'\?v=', open(template, encoding='utf-8').read()):
            problems.append(f'{os.path.relpath(template, ROOT)}: commits a ?v=; asset() adds it')

    css = open(os.path.join(ROOT, 'site', 'static', 'site.css'), encoding='utf-8').read()
    if 'a[href^="http"]::after' not in css:
        problems.append('site.css: no a[href^="http"]::after external-link rule')
    # A line may break before an inline-block, and the arrow then falls alone on the next line (#134).
    rule = re.search(r'a\[href\^="http"\]::after\s*\{([^}]*)\}', re.sub(r'/\*.*?\*/', '', css, flags=re.S))
    if rule and ('inline-block' in rule.group(1) or 'content: "\\200d"' not in rule.group(1)):
        problems.append('site.css: the external-link arrow can fall on a line of its own')
    # Forced colours repaint the arrow's currentColor background as Canvas, and `none` paints it
    # in the author's colour; only preserve-parent-color keeps the link's forced colour (#53).
    arrow = re.search(r'a\[href\^="http"\]::after\s*\{([^}]*)\}', re.sub(r'/\*.*?\*/', '', css, flags=re.S))
    if not arrow or not re.search(r'forced-color-adjust:\s*preserve-parent-color', arrow.group(1)):
        problems.append('site.css: the external-link arrow lacks forced-color-adjust: preserve-parent-color')
    if not re.search(r'\.bar \{[^}]*z-index: var\(--z-header\)', css):
        problems.append('site.css: .bar does not stack with var(--z-header)')
    if re.search(r'z-index:\s*\d', css):
        problems.append('site.css: a literal z-index; use a --z- token')
    # Every :hover outside the Interaction section is a scrollbar thumb, or the copy button's
    # reveal, which a tap has to trigger too.
    head, _, interaction = css.partition(POINTER)
    if not interaction:
        problems.append(f'site.css: no Interaction section under {POINTER}')
    for rule in re.findall(r'[^{}]*:hover[^{]*\{', head):
        if '::-webkit-scrollbar-thumb:hover' not in rule and '.code:hover .copy' not in rule:
            problems.append(f'site.css: a hover outside the Interaction section: {rule.strip()}')

    check_home(site, css, problems)
    check_moon_baseline(css, problems)

    for problem in problems:
        print(problem)
    if problems:
        sys.exit(f'site_assets: {len(problems)} problems')
    print(f'site_assets: {checked} local addresses versioned; frame rules present')


def check_home(site, css, problems):
    """The home page's fixes of the 2026-12-01 audit (#61 to #66)."""
    bare = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
    if not re.search(r'@media \(hover: none\) \{\s*\.code \.copy \{\s*opacity: 1;', bare):
        problems.append('site.css: the copy button stays hidden on a touch screen (#61)')
    if not re.search(r'\.code pre \{[^}]*white-space: pre-wrap', bare):
        problems.append('site.css: a code sample does not wrap on a phone (#64)')
    if re.search(r'\.(claims|spec|steps)[^{]*\{[^}]*margin-inline: calc\(var\(--row-bleed\) \* -1\)', bare):
        problems.append('site.css: a list in the column is widened past it (#66)')
    home = open(os.path.join(site, 'index.html'), encoding='utf-8').read()
    history = open(os.path.join(site, 'history', 'index.html'), encoding='utf-8').read()
    name = 'History of Moon type'
    if not re.search(r'<h1>' + name + '</h1>', history) or f'>{name}</a>' not in home:
        problems.append(f'history.html and the home page\'s link to it are not both named «{name}» (#63)')
    # A format that comes only with the release is said so, never a disabled control (#62).
    if 'aria-disabled="true"' in home:
        problems.append('index.html: a disabled control (#62)')
    if not re.search(r'class="piece" href="(?:downloads/[^"]+\.zip\?v=[0-9a-f]{8}|https?://[^"]+)"', home):
        problems.append('index.html: the main piece is no link to the font set or a release (#62, #132)')
    footer = re.search(r'<footer>(.*?)</footer>', home, flags=re.S)
    for address in re.findall(r'href="([^"]*)"', footer.group(1) if footer else ''):
        if not re.match(r'^(https?:|mailto:)', address):
            problems.append(f'index.html: the footer links {address}, a page of this site (#65)')
    # Every link of the bar and the footer is as tall as a finger, each footer link on a line of its own (#132).
    for rule in ('footer :is(a, .held)', '.bar .mark', '.bar nav a'):
        block = re.search(r'^' + re.escape(rule) + r' \{([^}]*)\}', bare, flags=re.M)
        if not block or 'min-height: var(--touch-target)' not in block.group(1):
            problems.append(f'site.css: {rule} is not --touch-target high (#132)')
    lines = re.split(r'<br>|</?p>', re.sub(r'<span class="sr-only">.*?</span>', '', footer.group(1), flags=re.S)) if footer else []
    for line in lines:
        if '<a ' in line and re.sub(r'<[^>]+>', '', re.sub(r'<a .*?</a>', '', line, flags=re.S)).strip():
            problems.append(f'index.html: a footer link shares its line with other text: {" ".join(line.split())[:80]} (#132)')
    spec = re.search(r'<dl class="spec">(.*?)</dl>', home, flags=re.S)
    if spec and re.search(r'href="mailto:|href="https://github\.com/[^/"]+/[^/"]+"', spec.group(1)):
        problems.append('index.html: the specification links the repository or the address (#65)')
    check_home_layout(site, home, problems)


# Where the baseline of a line-height 1 Moon line sat when the site's offsets were tuned: 800 units
# below the top of a 1000-unit em, the fonts' ascent before 1.100 (#100).
TUNED_BASELINE = 800


def check_moon_baseline(css, problems):
    """.mn__text's margins move its line back to TUNED_BASELINE from where the fonts put it (#100).

    With line-height 1, a line's baseline sits (em + ascent - descent) / 2 below its top, so a font
    whose line is taller than its em moves every live sign down against its drawing and its words.
    """
    from fontTools.ttLib import TTFont
    font = TTFont(os.path.join(ROOT, 'fonts', 'otf', 'MoonUniform-Regular.otf'))
    em, hhea = font['head'].unitsPerEm, font['hhea']
    shift = round(((em + hhea.ascent + hhea.descent) / 2 - TUNED_BASELINE) / em, 3)
    rule = re.search(r'\.mn__text \{([^}]*)\}', re.sub(r'/\*.*?\*/', '', css, flags=re.S))
    margins = re.search(r'margin-block:\s*(-?[\d.]+)(?:em)?\s+(-?[\d.]+)(?:em)?;', rule.group(1) if rule else '')
    found = (float(margins.group(1)), float(margins.group(2))) if margins else (0.0, 0.0)
    if found != (-shift, shift):
        problems.append(f'site.css: .mn__text margin-block is {found[0]}em {found[1]}em; the fonts\' line '
                        f'needs {-shift}em {shift}em to keep the baseline at {TUNED_BASELINE / em}em (#100)')


# What each download row must say its format is for, in plain words (#86): the row's piece or
# button, the mark of a format that comes only with the release, and the purpose.
DOWNLOAD_PURPOSES = {
    'Fonts</b>': (None, 'Mac or Windows'),
    '>OTF</a>': (None, 'desktop apps'),
    '>TTF</a>': ('class="format later"', 'Windows when the text is small'),
    '>WOFF2</a>': (None, 'websites only'),
}


def check_home_layout(site, home, problems):
    """The home page the owner approved on 2026-12-02 (#86)."""
    rows = re.search(r'<ul class="downloads[^"]*">(.*?)</ul>', home, flags=re.S)
    items = re.findall(r'<li>(.*?)</li>', rows.group(1), flags=re.S) if rows else []
    for button, (later, purpose) in DOWNLOAD_PURPOSES.items():
        if not any((button in item or (later and later in item)) and purpose in item for item in items):
            problems.append(f'index.html: no download row «{button}» saying «{purpose}» (#86)')
    if 'id="download"' not in home:
        problems.append('index.html: no #download section for the bar to link (#86)')
    check_first_screen(site, home, problems)
    web = home.split('id="web"', 1)[-1]
    if not re.search(r'<div class="code" data-language="css"><pre><code>.*?<span class="', web, re.S):
        problems.append('index.html: the web section\'s code is not highlighted (#86)')
    for gone, why in (('linked at the foot of this page', 'the wrong footer sentence'),
                      ('class="badge"', 'the pre-release badge'),
                      ('class="facts"', 'the facts row')):
        if gone in home:
            problems.append(f'index.html: {why} is back (#86)')
    if home.count('pre-release') != 1:
        problems.append(f'index.html: says pre-release {home.count("pre-release")} times, not once (#86)')
    if re.search(r'class="piece" href="https://[^"]*/releases/', home) and \
            re.search(r'No release is\s+published yet', home):
        problems.append('index.html: links a release and says no release is published yet (#132)')
    sitemap = open(os.path.join(site, 'sitemap.xml'), encoding='utf-8').read()
    if '#' in sitemap:
        problems.append('sitemap.xml: lists a fragment; Download is a place on the home page (#86)')
    if not re.search(r'<nav id="site-nav"[^>]*>.*?href="\./#download"[^>]*>Download</a>', home, re.S):
        problems.append('index.html: the bar has no Download link to #download (#86)')



# The demonstration's first state (#132): the word in the field, one cell per letter, each read
# and named, written into the page so that it reads with scripts off.
DEMO_ROW = re.compile(r'<div class="read" id="demo-row"[^>]*>(.*?)</div>', re.S)
DEMO_CELL = re.compile(r'<span class="on"><b lang="und" aria-hidden="true">([A-Z])</b><em>([a-z])</em></span>')


def check_first_screen(site, home, problems):
    """The first screen of the drawing approved on 2026-12-23 (#132, workbench#3127 L1, L4)."""
    order = [home.find(marker) for marker in
             ('<h1', 'class="piece"', '<p>Free font for Moon type</p>', 'id="demo-row"', 'id="demo-word"',
              'name="weight"')]
    if -1 in order or order != sorted(order):
        problems.append('index.html: the first screen is not the title, the main piece, the price '
                        'line, then the demonstration with its field and weight switch (#132)')
    row = DEMO_ROW.search(home)
    word = re.search(r'id="demo-word" type="text" value="([^"]*)"', home)
    cells = DEMO_CELL.findall(row.group(1)) if row else []
    if not row or not word or len(cells) != row.group(1).count('<span') \
            or ''.join(name for _sign, name in cells) != word.group(1) \
            or any(sign != name.upper() for sign, name in cells):
        problems.append('index.html: the demonstration\'s first state is not the field\'s word, '
                        'every sign read and named (#132)')
    css = open(os.path.join(ROOT, 'site', 'static', 'index.css'), encoding='utf-8').read()
    for face in sorted(set(re.findall(r'url\("\.\./(fonts/(?!webfonts/|otf/)[^"?]+)"\)', css))):
        licence = os.path.join(site, os.path.dirname(face), 'OFL.txt')
        if not os.path.isfile(os.path.join(site, face)) or not os.path.isfile(licence):
            problems.append(f'index.css: {face} is not served with its OFL.txt beside it (#132)')


if __name__ == '__main__':
    main()
