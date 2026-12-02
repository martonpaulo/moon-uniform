#!/usr/bin/env python3
"""Reproduces the language-support figures of fontvs.com for a font.

fontvs counts, for every language, how many code points of the ranges `exemplar_chars.all` (from its
`languages.msgpack`) are present in the font's cmap. The data file is fetched at run time and cached next
to this script; it is not part of the repository.

Usage: coverage_fontvs.py [font] [--all]   (default: the Regular OTF; --all shows every language)
Exit 1 if any language of the target list is below 100 %.
"""
import os, sys, json, urllib.request, unicodedata
from fontTools.ttLib import TTFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, 'sources'))
from build_moon import font_path  # noqa: E402
URL = 'https://fontvs.com/data/languages.msgpack'
CACHE = os.path.join(HERE, '.languages.json')
TARGET = ['ar', 'cs', 'de', 'el', 'en', 'es', 'fr', 'id', 'it', 'nl', 'pl', 'pt', 'ru', 'tr', 'vi-Latn']

# Code points deliberately absent from the cmap, with the reason. They are reported, never counted as
# support, and they do not fail the run. Anything else missing does.
EXCLUDED = {
    0x0640: 'ARABIC TATWEEL: an elongation of the joining line, which a non-joining script has no use '
            'for. Unicode calls it a letter, so mapping it to the zero-width glyph would make the font '
            'claim a letter it does not draw (fontbakery empty_letters).',
}


def load():
    if not os.path.exists(CACHE):
        import msgpack
        request = urllib.request.Request(URL, headers={'User-Agent': 'moon-uniform-coverage/1.0'})
        raw = urllib.request.urlopen(request, timeout=30).read()
        json.dump(msgpack.unpackb(raw, raw=False), open(CACHE, 'w'), ensure_ascii=False)
    return json.load(open(CACHE))


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    font = args[0] if args else font_path()
    cmap = TTFont(font).getBestCmap()
    data = load()
    langs = data.keys() if '--all' in sys.argv else TARGET
    bad = 0
    for lang in langs:
        cps = []
        for r in data[lang]['exemplar_chars'].get('all', []):
            if r:
                cps += range(r[0], r[-1] + 1)
        cps = [c for c in cps if c not in EXCLUDED]
        miss = [c for c in cps if c not in cmap]
        pct = 100 * (len(cps) - len(miss)) / len(cps) if cps else 100
        flag = '' if not miss else '  missing: ' + ' '.join(f'U+{c:04X} {unicodedata.name(chr(c), "?")}' for c in miss[:12])
        print(f'{data[lang]["name"]:22s} {pct:6.2f}%  {len(cps) - len(miss)}/{len(cps)}{flag}')
        if miss and lang in TARGET:
            bad += 1
    print('\nExcluded from the count, by decision:')
    for cp, why in sorted(EXCLUDED.items()):
        stale = ' [STALE: the font now maps it, so the exclusion must go]' if cp in cmap else ''
        bad += 1 if stale else 0
        print(f'  U+{cp:04X} {unicodedata.name(chr(cp), "?")}{stale} — {why}')
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
