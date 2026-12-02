#!/usr/bin/env python3
"""Contracts of the 3x3 braille transport (review F02). Exit 1 on any failure.

The code table must be unique and cover every letter, a character with no code is reported rather
than dropped, line breaks survive, and every Moon cell of a composite is carried.
"""
import collections, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, 'sources'))

import braille_transport as bt

failures = []

codes = collections.defaultdict(list)
for name, pattern, _ in bt.transport_table():
    codes[pattern].append(name)
for pattern, group in codes.items():
    if len(group) > 1:
        failures.append(f'3x3 transport code {pattern} is used by {sorted(group)}')

letters = [f'moon{c}' for c in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ']
missing = [name for name in letters if name not in bt.TRANSPORT]
if missing:
    failures.append(f'3x3 transport is missing letters: {missing}')

# a character with no code is reported, never dropped
try:
    bt.text_to_braille('2', features={'ss01': True})   # an old-style digit has no transport code
    failures.append('3x3 transport silently accepted a glyph with no code')
except bt.Untransportable:
    pass

# line breaks survive, and every Moon cell of a composite is carried
carried = bt.text_to_braille('a\nb')
if '\n' not in carried:
    failures.append('3x3 transport dropped a line break')
if len(bt.text_to_braille('about').replace('\n', '')) != 4:      # two cells, two braille chars each
    failures.append('3x3 transport did not carry both cells of a composite')

print(f'{"FAIL" if failures else "PASS"}: braille transport ({len(failures)} failures)')
for message in failures:
    print('  -', message)
sys.exit(1 if failures else 0)
