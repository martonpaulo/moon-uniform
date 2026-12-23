#!/usr/bin/env python3
"""Proves the Google Fonts check excludes exactly the findings docs/publishing.md records (#54).

`tools/google_fonts.py --check` runs fontbakery's googlefonts profile with every check of the
findings table excluded. fontbakery excludes each check whose id merely contains the value given,
so a short or misspelt id would silently drop more checks than the table names, or none. This test
lists the profile's checks and requires the excluded set to be exactly the table's.

It also checks the article Google Fonts shows as the family's About text (gf-guide, article.html):
about 500 words, a link to the repository in the first paragraph, every image it shows mapped by
METADATA.pb and within the guide's size limits, and the CC BY-SA 4.0 notice of the images.

Usage: google_fonts.py   -> exit 1 on the first disagreement
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, 'tools'))

import google_fonts  # noqa: E402

SOFT_HYPHEN = 0xAD
# gf-guide, article.html: "around 500 words"; images at least 1000 px wide, at most 2048 x 1024 px
# and 1.75 MB.
ARTICLE_WORDS = (400, 650)
IMAGE_MIN_WIDTH = 1000
IMAGE_MAX = (2048, 1024)
IMAGE_MAX_BYTES = 1.75 * 1024 * 1024


def article_problems():
    """What the article and its images lack, as messages."""
    import html
    import re
    from PIL import Image
    problems = []
    folder = os.path.join(ROOT, google_fonts.ARTICLE_DIR)
    with open(os.path.join(folder, 'ARTICLE.en_us.html'), encoding='utf-8') as handle:
        article = handle.read()
    words = len(html.unescape(re.sub(r'<[^>]+>', ' ', article)).split())
    if not ARTICLE_WORDS[0] <= words <= ARTICLE_WORDS[1]:
        problems.append(f'ARTICLE.en_us.html has {words} words, not about 500')
    first = re.search(r'<p>(.*?)</p>', article, re.S)
    if not first or f'href="{google_fonts.meta.REPOSITORY}"' not in first.group(1):
        problems.append('ARTICLE.en_us.html: the first paragraph does not link the repository')
    images = re.findall(r'<img src="([^"]+)" alt="[^"]+">', article)
    if not 2 <= len(images) <= 3 or len(images) != article.count('<img'):
        problems.append(f'ARTICLE.en_us.html shows {len(images)} images with alt text; 2 or 3 asked')
    for name in images:
        if name not in google_fonts.ARTICLE_FILES:
            problems.append(f'ARTICLE.en_us.html shows {name}, which METADATA.pb does not map')
            continue
        path = os.path.join(folder, name)
        width, height = Image.open(path).size
        if width < IMAGE_MIN_WIDTH or width > IMAGE_MAX[0] or height > IMAGE_MAX[1]:
            problems.append(f'{name} is {width} x {height} px')
        if os.path.getsize(path) > IMAGE_MAX_BYTES:
            problems.append(f'{name} is over 1.75 MB')
    with open(os.path.join(folder, 'image-license.txt'), encoding='utf-8') as handle:
        if 'creativecommons.org/licenses/by-sa/4.0' not in handle.read():
            problems.append('image-license.txt does not state CC BY-SA 4.0')
    return problems


def profile_checks():
    listed = subprocess.run([sys.executable, '-m', 'fontbakery', 'check-googlefonts', '--list-checks'],
                            capture_output=True, text=True, check=True)
    # Every check id is one token; ids without a profile prefix (fontdata_namecheck) count too.
    return {line.strip() for line in listed.stdout.splitlines() if line.strip() and ' ' not in line.strip()}


def main():
    failures = []
    table = google_fonts.excluded_checks()
    if len(set(table)) != len(table):
        failures.append('the findings table names a check twice')
    checks = profile_checks()
    excluded = {checkid for checkid in checks if any(value in checkid for value in table)}
    for checkid in sorted(set(table) - checks):
        failures.append(f'{checkid}: in the findings table, not in the googlefonts profile')
    for checkid in sorted(excluded - set(table)):
        failures.append(f'{checkid}: excluded by a shorter id of the findings table, but not named in it')

    # The owner's classification (#54): category MONOSPACE, classifications MONOSPACE and SYMBOLS.
    with open(os.path.join(google_fonts.OUT, 'METADATA.pb'), encoding='utf-8') as handle:
        pb = handle.read().splitlines()
    if [l for l in pb if l.startswith('category: ')] != ['category: "MONOSPACE"']:
        failures.append('METADATA.pb: the category is not MONOSPACE alone')
    if [l for l in pb if l.startswith('classifications: ')] != ['classifications: "MONOSPACE"',
                                                                 'classifications: "SYMBOLS"']:
        failures.append('METADATA.pb: the classifications are not MONOSPACE and SYMBOLS')

    # English is the primary language, and no language list is given: fontspector fails one on a
    # family that is not Noto (#54).
    if any(l.startswith('languages: ') for l in pb):
        failures.append('METADATA.pb: lists languages, which only a Noto family may')
    if 'primary_language: "en_Latn"' not in pb:
        failures.append('METADATA.pb: the primary language is not en_Latn')

    # The subsets of the one font (#54): one per script, the menu, and the extended subsets.
    subsets = [l.split('"')[1] for l in pb if l.startswith('subsets: ')]
    expected = sorted(['menu', 'latin', 'latin-ext', 'vietnamese', 'greek', 'greek-ext', 'cyrillic',
                       'cyrillic-ext', 'armenian', 'arabic'])
    if subsets != expected:
        failures.append(f'METADATA.pb: subsets {subsets}, expected {expected}')
    # The family page's glyph groups (#54): Letters, Figures and Punctuation, in that order.
    groups = [l.split('"')[1] for l in pb if l.startswith('  name: ') and 'ordered_sample_glyphs {' in
              pb[pb.index(l) - 1]]
    if groups != ['Letters', 'Figures', 'Punctuation']:
        failures.append(f'METADATA.pb: sample glyph groups {groups}, expected Letters, Figures, Punctuation')
    # Google Fonts asks that the soft hyphen stay out of the cmap (fontbakery soft_hyphen, #54).
    for style in google_fonts.meta.STYLES:
        path = os.path.join(google_fonts.TTF, f'{google_fonts.meta.psname(style)}.ttf')
        cmap = google_fonts.TTFont(path).getBestCmap()
        if SOFT_HYPHEN in cmap:
            failures.append(f'{os.path.basename(path)}: maps the soft hyphen U+00AD')
        # A sample glyph the font does not draw shows as tofu on the family page.
        for name, glyphs in google_fonts.ORDERED_SAMPLE_GLYPHS:
            for glyph in glyphs:
                if ord(glyph) not in cmap:
                    failures.append(f'{os.path.basename(path)}: sample group {name} shows {glyph!r}, not mapped')

    # One truth (#54): Google Fonts builds with the recipe that builds fonts/, and takes from fonts/
    # the files it lists, so what it receives is what the repository holds.
    if f'  config_yaml: "{google_fonts.CONFIG_YAML}"' not in pb:
        failures.append(f'METADATA.pb: the source does not name {google_fonts.CONFIG_YAML}')
    with open(os.path.join(ROOT, google_fonts.CONFIG_YAML), encoding='utf-8') as handle:
        output = [l.split(':', 1)[1].strip() for l in handle if l.startswith('outputDir:')]
    if output != ['../fonts']:
        failures.append(f'{google_fonts.CONFIG_YAML}: gftools does not write fonts/ ({output})')
    for line in pb:
        if line.strip().startswith('source_file: '):
            path = line.split('"')[1]
            if not os.path.exists(os.path.join(ROOT, path)):
                failures.append(f'METADATA.pb: source file {path} is not in the repository')

    failures += article_problems()

    # fontbakery's threads share caches: run in parallel, a random check ends in an ERROR (#132).
    for path in ('Makefile', os.path.relpath(google_fonts.__file__, ROOT)):
        with open(os.path.join(ROOT, path), encoding='utf-8') as handle:
            for number, line in enumerate(handle, 1):
                if not line.lstrip().startswith('#') and ('--auto-jobs' in line or '--jobs' in line):
                    failures.append(f'{path}:{number}: runs fontbakery in parallel')

    for message in failures:
        print('FAIL:', message)
    print(f'{"FAIL" if failures else "PASS"}: google fonts files, {len(table)} recorded findings '
          f'({len(failures)} failures)')
    sys.exit(1 if failures else 0)


if __name__ == '__main__':
    main()
