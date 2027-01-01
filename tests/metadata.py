#!/usr/bin/env python3
"""Proves that every place the project states its own identity still agrees with metadata.json.

The version, the family names, the copyright line and the contact address are written once, in
metadata.json at the repository root. Everything else — the compiled name tables, CITATION.cff, FONTLOG.txt,
AUTHORS.txt, CONTRIBUTORS.txt, AGENTS.md and the CHANGELOG heading — is a copy, and a copy that
drifts is exactly the failure this test exists to catch.

Usage: metadata.py        Exit 1 on the first disagreement.
"""
import os, sys, glob
from fontTools.ttLib import TTFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, 'sources'))
import metadata as md   # noqa: E402

DESCRIPTION_MAX = 200   # characters of name ID 10 that googlefonts/name/description_max_length allows

failures = []


def check(condition, message):
    if not condition:
        failures.append(message)


def read(path):
    with open(os.path.join(ROOT, path), encoding='utf-8') as f:
        return f.read()


def names(font):
    """name ID -> string, Windows records."""
    return {r.nameID: str(r) for r in font['name'].names if r.platformID == 3}


def check_vendor():
    # OS/2 achVendID in every binary is metadata.json's vendor ID (#54).
    for path in sorted(glob.glob(os.path.join(ROOT, 'fonts', '*', '*.*'))):
        vendor = TTFont(path)['OS/2'].achVendID
        check(vendor == md.VENDOR_ID, f'{os.path.basename(path)}: vendor ID is {vendor!r}')


def check_binaries():
    for path in sorted(glob.glob(os.path.join(ROOT, 'fonts', 'otf', '*.otf'))):
        font = TTFont(path)
        n = names(font)
        base = os.path.basename(path)
        family = md.FAMILY
        style = base.rsplit('-', 1)[1].replace('.otf', '')

        check(n.get(0) == md.COPYRIGHT, f'{base}: copyright is {n.get(0)!r}')
        check(n.get(4) == f'{family} {style}', f'{base}: full name is {n.get(4)!r}')
        check(n.get(5) == f'Version {md.VERSION}', f'{base}: version string is {n.get(5)!r}')
        check(n.get(6) == md.psname(style, family), f'{base}: PostScript name is {n.get(6)!r}')
        check(n.get(11) == md.VENDOR_URL, f'{base}: vendor URL is {n.get(11)!r}')
        # name ID 12 is present exactly when metadata.json has an author site, and absent otherwise:
        # an empty record is a blank field in a font manager, which is worse than no field.
        check(n.get(12) == (md.AUTHOR_SITE or None), f'{base}: designer URL is {n.get(12)!r}')
        check(n.get(14) == md.LICENSE_URL, f'{base}: licence URL is {n.get(14)!r}')
        check(all(r.platformID == 3 for r in font['name'].names),
              f'{base}: carries Macintosh name records, which fontbakery rejects')
        # The typographic family rejoins the weights that RIBBI naming had to separate.
        # Regular and Bold carry none: name IDs 1 and 2 already name them (googlefonts/font_names, #54).
        if style in ('Regular', 'Bold'):
            check(16 not in n and 17 not in n, f'{base}: carries name ID 16 or 17')
        else:
            check(n.get(16) == md.FAMILY and n.get(17) == style,
                  f'{base}: typographic names are {n.get(16)!r}, {n.get(17)!r}')
        # name ID 10 is metadata.json's description, within the 200 characters Google Fonts allows
        # (googlefonts/name/description_max_length, #54).
        check(n.get(10) == md.DESCRIPTION, f'{base}: description is {n.get(10)!r}')
        check(len(n.get(10) or '') <= DESCRIPTION_MAX, f'{base}: description is over {DESCRIPTION_MAX} characters')
        # PANOSE Latin Pictorial, monospaced (#54): the font draws signs, not Latin text.
        panose = font['OS/2'].panose
        check((panose.bFamilyType, panose.bProportion) == (5, 3),
              f'{base}: PANOSE family {panose.bFamilyType}, spacing {panose.bProportion}')
        # head.fontRevision is a 16.16 fixed-point number, so 0.7 stores as 0.69999...
        check(abs(font['head'].fontRevision - float(md.VERSION)) < 1 / 65536,
              f'{base}: head.fontRevision is {font["head"].fontRevision}')


def check_files():
    citation = read('CITATION.cff')
    check(f'version: "{md.VERSION}"' in citation, 'CITATION.cff: version does not match')
    check(md.EMAIL in citation, 'CITATION.cff: contact address does not match')
    check(f'mailto:{md.SITE_EMAIL}' in read('README.md') and f'mailto:{md.EMAIL}' not in read('README.md'),
          'README.md: prints another address than the site\'s own')
    check(f'license: {md.LICENSE_ID}' in citation, 'CITATION.cff: licence does not match')
    check(md.REPOSITORY in citation, 'CITATION.cff: repository does not match')

    # The OFL's notice and name ID 0 have to be the same string, or the font claims one copyright
    # holder and the licence beside it claims another. It is the one line of OFL.txt this project
    # writes; everything below it is the licence text, unchanged.
    ofl_notice = read('OFL.txt').split('This Font Software is licensed', 1)[0]
    # Google Fonts' form (googlefonts/font_copyright): the project authors and the repository (#54).
    check(md.COPYRIGHT == f'Copyright {md.COPYRIGHT_YEAR} The {md.FAMILY} Project Authors ({md.REPOSITORY})',
          f'metadata.json: the copyright line {md.COPYRIGHT!r} is not in the Google Fonts form')
    check(ofl_notice.strip() == md.COPYRIGHT,
          f'OFL.txt: does not open with {md.COPYRIGHT!r} alone')
    # Google Fonts admits no Reserved Font Name, and the owner gave it up for that channel (#54).
    check(md.COPYRIGHT in read('README.md'), 'README.md: does not state the copyright line')
    check('Reserved Font Name' not in ofl_notice, 'OFL.txt: the notice reserves a font name')
    # The FONTLOG's author record carries the same address the fonts do, in its W: field.
    check(f'W: {md.VENDOR_URL}' in read('FONTLOG.txt'),
          f'FONTLOG.txt: the author record does not carry {md.VENDOR_URL}')

    for path in ('AUTHORS.txt', 'CONTRIBUTORS.txt', 'FONTLOG.txt', 'AGENTS.md'):
        text = read(path)
        check(md.EMAIL in text, f'{path}: does not carry the contact address')
        check('martonpss' not in text, f'{path}: still carries the personal address')

    check(f'## {md.VERSION} ' in read('CHANGELOG.md'),
          f'CHANGELOG.md: has no section for the current version {md.VERSION}')


def check_site_sources():
    """The site cites a few sources by URL; docs/sources.md is the record of all of them.

    A site that links somewhere the catalogue of sources does not know about is a source that
    entered the project without being written down, which is the one thing docs/sources.md exists
    to prevent. The comparison is by host: sources.md cites some documents by their register rather
    than by a deep link, so a path match would fail on entries that are correctly recorded.
    """
    sys.path.insert(0, os.path.join(ROOT, 'tools'))
    import site_assets   # noqa: E402

    sources = read('docs/sources.md')
    for key, (url, _) in site_assets.SOURCES.items():
        host = url.split('://')[-1].split('/')[0].removeprefix('www.')
        check(host in sources, f'site source "{key}": {host} is not recorded in docs/sources.md')


if __name__ == '__main__':
    check_binaries()
    check_vendor()
    check_files()
    check_site_sources()
    for message in failures:
        print('FAIL:', message)
    print(f'{"FAIL" if failures else "PASS"}: metadata is consistent ({len(failures)} failures)')
    sys.exit(1 if failures else 0)
