#!/usr/bin/env python3
"""Compares two trees of built fonts table by table, and reports the first real difference.

The committed binaries have to keep matching the sources, or `fonts/` is decoration. Comparing bytes
is the obvious way and the wrong one: `ttfautohint` is a native library whose instruction output
differs between builds and between versions, and WOFF2 compression depends on the installed brotli.
Neither of those changes the font — the outlines, the metrics, the character map and the features are
identical — so a byte comparison fails for reasons that mean nothing and would train everyone to
ignore it.

This compares the decompiled tables instead, skipping the two that are allowed to differ:

  head  carries the build timestamp (fixed by metadata.BUILD_EPOCH, but harmless either way)
  fpgm, prep, cvt, glyf instructions   are ttfautohint's output, not the font's design

Usage: compare_fonts.py <reference-dir> <candidate-dir>
Exit 1 on the first font whose content differs, naming the table.
"""
import os
import sys
from io import StringIO

from fontTools.ttLib import TTFont

# Tables whose bytes may legitimately differ between two builds of the same sources.
SKIP = {'head', 'fpgm', 'prep', 'cvt ', 'gasp', 'DSIG', 'maxp'}


def dump(font, tag):
    """The table as TTX text: a normal form that ignores compression and byte layout."""
    out = StringIO()
    font.saveXML(out, tables=[tag])
    return out.getvalue()


def strip_instructions(text):
    """Drops the TrueType instruction blocks ttfautohint writes into each glyph."""
    lines, keep, skipping = text.splitlines(), [], False
    for line in lines:
        stripped = line.strip()
        if stripped.startswith('<instructions>'):
            skipping = True
        if not skipping:
            keep.append(line)
        if stripped.startswith('</instructions>') or stripped == '<instructions/>':
            skipping = False
    return '\n'.join(keep)


def compare(reference_path, candidate_path):
    """Returns a list of complaints; empty means the two fonts have the same content."""
    a, b = TTFont(reference_path), TTFont(candidate_path)
    problems = []

    tags_a, tags_b = set(a.keys()) - SKIP, set(b.keys()) - SKIP
    if tags_a != tags_b:
        problems.append(f'table set differs: only in reference {sorted(tags_a - tags_b)}, '
                        f'only in candidate {sorted(tags_b - tags_a)}')
        return problems

    for tag in sorted(tags_a):
        if tag == 'GlyphOrder':
            continue
        left, right = dump(a, tag), dump(b, tag)
        if tag == 'glyf':
            left, right = strip_instructions(left), strip_instructions(right)
        if left != right:
            problems.append(f'table {tag!r} differs')
    return problems


def main():
    reference_dir, candidate_dir = sys.argv[1], sys.argv[2]
    checked, failed = 0, 0
    for root, _, files in os.walk(reference_dir):
        for name in sorted(files):
            if not name.endswith(('.otf', '.ttf', '.woff2')):
                continue
            relative = os.path.relpath(os.path.join(root, name), reference_dir)
            candidate = os.path.join(candidate_dir, relative)
            if not os.path.exists(candidate):
                print(f'FAIL: {relative} is missing from {candidate_dir}')
                failed += 1
                continue
            problems = compare(os.path.join(root, name), candidate)
            checked += 1
            for problem in problems:
                print(f'FAIL: {relative}: {problem}')
            failed += bool(problems)
    print(f'{"FAIL" if failed else "PASS"}: {checked} fonts compared, {failed} differ in content')
    sys.exit(1 if failed else 0)


if __name__ == '__main__':
    main()
