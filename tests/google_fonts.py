#!/usr/bin/env python3
"""Proves the Google Fonts check excludes exactly the findings docs/publishing.md records (#54).

`tools/google_fonts.py --check` runs fontbakery's googlefonts profile with every check of the
findings table excluded. fontbakery excludes each check whose id merely contains the value given,
so a short or misspelt id would silently drop more checks than the table names, or none. This test
lists the profile's checks and requires the excluded set to be exactly the table's.

It also checks the one rule the profile cannot: googlefonts/description/min_length is in the table
because fontbakery 1.1 measures the label of its METADATA.pb type instead of the file, so the 200-byte
floor that check states is asserted here on the real DESCRIPTION.en_us.html.

Usage: google_fonts.py   -> exit 1 on the first disagreement
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, 'tools'))

import google_fonts  # noqa: E402

# googlefonts/description/min_length: "DESCRIPTION.en_us.html must have more than 200 bytes."
DESCRIPTION_MIN_BYTES = 200
SOFT_HYPHEN = 0xAD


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

    # The subsets of the one font (#54): one per script, the menu, and the extended subsets.
    subsets = [l.split('"')[1] for l in pb if l.startswith('subsets: ')]
    expected = sorted(['menu', 'latin', 'latin-ext', 'vietnamese', 'greek', 'greek-ext', 'cyrillic',
                       'cyrillic-ext', 'armenian', 'arabic'])
    if subsets != expected:
        failures.append(f'METADATA.pb: subsets {subsets}, expected {expected}')
    # Google Fonts asks that the soft hyphen stay out of the cmap (fontbakery soft_hyphen, #54).
    for style in google_fonts.meta.STYLES:
        path = os.path.join(google_fonts.TTF, f'{google_fonts.meta.psname(style)}.ttf')
        if SOFT_HYPHEN in google_fonts.TTFont(path).getBestCmap():
            failures.append(f'{os.path.basename(path)}: maps the soft hyphen U+00AD')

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

    description = os.path.join(google_fonts.OUT, 'DESCRIPTION.en_us.html')
    size = os.path.getsize(description)
    if size <= DESCRIPTION_MIN_BYTES:
        failures.append(f'DESCRIPTION.en_us.html is {size} bytes; Google Fonts asks for more than {DESCRIPTION_MIN_BYTES}')

    for message in failures:
        print('FAIL:', message)
    print(f'{"FAIL" if failures else "PASS"}: google fonts files, {len(table)} recorded findings '
          f'({len(failures)} failures)')
    sys.exit(1 if failures else 0)


if __name__ == '__main__':
    main()
