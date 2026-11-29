#!/usr/bin/env python3
"""Checks the built specimen site against the frame parts of the 2026-09-26 site standard (#39).

- Every local file a built page names (src, href, srcset) carries ?v=<first 8 hex of its sha256>,
  and so does every font address inside a built stylesheet, so a changed file always has a new
  address and a cached copy is never the wrong copy.
- No template in site/ commits a version: tools/site_assets.py's asset() writes it at build time.
- The external-link arrow is the one CSS rule, not an SVG in each link; the bar stacks with the
  --z-header token; the hover rules sit in one pointer-only Interaction section.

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
                check_version(os.path.dirname(page), address, name, problems)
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

    for problem in problems:
        print(problem)
    if problems:
        sys.exit(f'site_assets: {len(problems)} problems')
    print(f'site_assets: {checked} local addresses versioned; frame rules present')


if __name__ == '__main__':
    main()
