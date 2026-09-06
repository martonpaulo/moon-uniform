#!/usr/bin/env python3
"""Proves that every place the project states its own identity still agrees with sources/metadata.py.

The version, the family names, the copyright line and the contact address are written once, in
sources/metadata.py. Everything else — the compiled name tables, CITATION.cff, FONTLOG.txt,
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


def check_binaries():
    for path in sorted(glob.glob(os.path.join(ROOT, 'fonts', 'otf', '*.otf'))):
        font = TTFont(path)
        n = names(font)
        base = os.path.basename(path)
        family = md.DOTTY_FAMILY if 'Dotty' in base else md.FAMILY
        style = base.rsplit('-', 1)[1].replace('.otf', '')

        check(n.get(0) == md.COPYRIGHT, f'{base}: copyright is {n.get(0)!r}')
        check(n.get(4) == f'{family} {style}', f'{base}: full name is {n.get(4)!r}')
        check(n.get(5) == f'Version {md.VERSION}', f'{base}: version string is {n.get(5)!r}')
        check(n.get(6) == md.psname(style, family), f'{base}: PostScript name is {n.get(6)!r}')
        check(n.get(11) == md.VENDOR_URL, f'{base}: vendor URL is {n.get(11)!r}')
        check(n.get(14) == md.LICENSE_URL, f'{base}: licence URL is {n.get(14)!r}')
        check(all(r.platformID == 3 for r in font['name'].names),
              f'{base}: carries Macintosh name records, which fontbakery rejects')
        # The typographic family rejoins the weights that RIBBI naming had to separate.
        if family == md.FAMILY:
            check(n.get(16, md.FAMILY) == md.FAMILY, f'{base}: typographic family is {n.get(16)!r}')
        # head.fontRevision is a 16.16 fixed-point number, so 0.7 stores as 0.69999...
        check(abs(font['head'].fontRevision - float(md.VERSION)) < 1 / 65536,
              f'{base}: head.fontRevision is {font["head"].fontRevision}')


def check_files():
    # metadata.json states some values twice: once as a field the build uses, once as a row of the
    # information table the site publishes. They have to say the same thing.
    info = dict(md.INFO)
    for label, expected in (('Version', md.VERSION), ('Contact', md.EMAIL),
                            ('Repository', md.REPOSITORY), ('Designer', md.AUTHOR)):
        if label in info and str(info[label]).strip():
            check(info[label] == expected,
                  f'metadata.json: info row {label!r} is {info[label]!r}, not {expected!r}')

    citation = read('CITATION.cff')
    check(f'version: "{md.VERSION}"' in citation, 'CITATION.cff: version does not match')
    check(md.EMAIL in citation, 'CITATION.cff: contact address does not match')
    check(f'license: {md.LICENSE_ID}' in citation, 'CITATION.cff: licence does not match')
    check(md.REPOSITORY in citation, 'CITATION.cff: repository does not match')

    for path in ('AUTHORS.txt', 'CONTRIBUTORS.txt', 'FONTLOG.txt', 'AGENTS.md'):
        text = read(path)
        check(md.EMAIL in text, f'{path}: does not carry the contact address')
        check('martonpss' not in text, f'{path}: still carries the personal address')

    check(f'## {md.VERSION} ' in read('CHANGELOG.md'),
          f'CHANGELOG.md: has no section for the current version {md.VERSION}')


if __name__ == '__main__':
    check_binaries()
    check_files()
    for message in failures:
        print('FAIL:', message)
    print(f'{"FAIL" if failures else "PASS"}: metadata is consistent ({len(failures)} failures)')
    sys.exit(1 if failures else 0)
