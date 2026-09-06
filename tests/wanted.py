#!/usr/bin/env python3
"""The wanted list is written in one place. This proves the copies agree with it.

`docs/materials.md` owns the ten materials the project is still looking for. The README carries a
generated copy and the specimen site reads the same rows, so a material described in two voices is
a defect rather than a matter of taste. Run `make wanted` to bring the README back into line.

Usage: wanted.py   -> exit 1 on the first disagreement
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, 'tools'))

import materials  # noqa: E402


def main():
    failures = []

    rows = materials.wanted()
    for row in rows:
        for field in ('material', 'holder', 'settles'):
            if not row[field]:
                failures.append(f'material {row["number"]}: {field} is empty')

    with open(materials.README, encoding='utf-8') as f:
        readme = f.read()

    if materials.BEGIN not in readme or materials.END not in readme:
        failures.append('README.md has no wanted:begin … wanted:end region')
    else:
        current = materials.BEGIN + readme.split(materials.BEGIN, 1)[1].split(materials.END, 1)[0] \
            + materials.END
        if current != materials.readme_block(rows):
            failures.append("README.md's wanted list is out of date; run `make wanted`")

    for failure in failures:
        print('FAIL:', failure)
    if failures:
        return 1
    print(f'PASS: the wanted list agrees everywhere ({len(rows)} materials)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
