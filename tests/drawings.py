#!/usr/bin/env python3
"""The two Moon drawings that cannot be live text are build-time pictures with every size (#81).

An SVG path steps on the owner's 1x monitor, so the History page's boustrophedon figure and the
browser check's «Font» reference rows are PNGs drawn by tools/raster.py. This fails when:

- either surface carries an inline SVG drawing again: the History page's figure, or any SVG in a
  browser check case;
- a picture under drawings/ is missing a size: a reference row without its 1x, 2x and 3x files, the
  figure without width candidates from its 1x width to twice it, or without `sizes`;
- a candidate's file is missing or is not the pixel size its descriptor promises, so a screen would
  scale it after all;
- a picture has no alt text.

Run it after `make site`; `make validate` does.

Usage: drawings.py [built-site-dir]   -> exit 1 listing every problem
"""
import glob, html, os, re, sys
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = re.compile(r'<img\b[^>]*>')
ATTR = re.compile(r'([\w-]+)="([^"]*)"')


def candidates(srcset):
    """(address, descriptor) pairs of a srcset; a candidate with no descriptor is 1x."""
    return [tuple((part.strip().rsplit(' ', 1) + ['1x'])[:2])
            for part in srcset.split(',') if part.strip()]


def pixels(page, address):
    path = os.path.normpath(os.path.join(os.path.dirname(page), address.split('?')[0]))
    if not os.path.isfile(path):
        return None
    with Image.open(path) as image:
        return image.size


def check_picture(page, name, tag, problems):
    attrs = {k: html.unescape(v) for k, v in ATTR.findall(tag)}
    where = f'{name}: {attrs.get("src", tag[:60])}'
    if not attrs.get('alt'):
        problems.append(f'{where}: no alt text')
    width, height = int(attrs.get('width', 0)), int(attrs.get('height', 0))
    pairs = candidates(attrs.get('srcset', ''))
    if not width or not height or not pairs:
        problems.append(f'{where}: no width, height or srcset')
        return
    descriptors = [d for _, d in pairs]
    if descriptors[0].endswith('x'):
        if descriptors != ['1x', '2x', '3x']:
            problems.append(f'{where}: srcset has {descriptors}, not 1x, 2x and 3x')
        for address, d in pairs:
            k = int(d[:-1])
            if pixels(page, address) != (width * k, height * k):
                problems.append(f'{where}: {d} file {address} is {pixels(page, address)}, '
                                f'not {(width * k, height * k)}')
    else:
        widths = sorted(int(d[:-1]) for d in descriptors)
        if not attrs.get('sizes'):
            problems.append(f'{where}: width candidates without sizes')
        if width not in widths or 2 * width not in widths or widths[0] >= width:
            problems.append(f'{where}: widths {widths} do not run from below {width} to {2 * width}')
        for address, d in pairs:
            size = pixels(page, address)
            if not size or size[0] != int(d[:-1]):
                problems.append(f'{where}: {d} file {address} is {size}')


def main():
    site = (sys.argv[1:] or [os.path.join(ROOT, 'build', 'site')])[0]
    if not os.path.isdir(site):
        sys.exit(f'drawings: {site} is not built; run make site first')
    problems = []

    history = os.path.join(site, 'history', 'index.html')
    text = open(history, encoding='utf-8').read()
    figures = re.findall(r'<figure class="stack-top">(.*?)</figure>', text, flags=re.S)
    if not figures or '<svg' in ''.join(figures) or '<img class="figure"' not in ''.join(figures):
        problems.append('history/index.html: the page figure is not a picture, or is drawn as SVG')

    check = os.path.join(site, 'browser-check', 'index.html')
    text = open(check, encoding='utf-8').read()
    cases = re.findall(r'<article class="case">(.*?)</article>', text, flags=re.S)
    if not cases:
        problems.append('browser-check/index.html: no case found')
    for case in cases:
        if '<svg' in case or not re.search(r'class="mn mn--drawn"[^>]*><img ', case):
            problems.append(f'browser-check/index.html: a case\'s reference row is not a picture '
                            f'({re.sub(r"<[^>]+>", "", case).split()[0:4]})')

    pictures = 0
    for page in sorted(glob.glob(os.path.join(site, '**', '*.html'), recursive=True)):
        name = os.path.relpath(page, site)
        for tag in IMG.findall(open(page, encoding='utf-8').read()):
            if 'drawings/' in tag:
                check_picture(page, name, tag, problems)
                pictures += 1
    if pictures < len(cases) + 1:
        problems.append(f'only {pictures} pictures under drawings/ for {len(cases)} cases and '
                        'the figure')

    for problem in problems:
        print(f'FAIL  {problem}')
    print(f'drawings: {pictures} pictures, {"fail" if problems else "pass"}')
    return 1 if problems else 0


if __name__ == '__main__':
    sys.exit(main())
