#!/usr/bin/env python3
"""Each proof run of a dispatched Validate gets its own concurrency group (#122).

Validate cancels an older run in its concurrency group. Several runs dispatched on one ref to prove
a fix would cancel each other, so the workflow takes a `proof` dispatch input and ends its group
with it; a push or a plain dispatch leaves the input empty and keeps the shared group.

Usage: workflow_proof.py [--root DIR]   -> exit 1 when the input or the group suffix is missing
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
WORKFLOWS = ('.github/workflows/validate.yml',)


def problems(text):
    found = []
    if not re.search(r'^  workflow_dispatch:\n    inputs:\n(?:      .*\n|\s*\n)*?      proof:\n', text, re.M):
        found.append('no workflow_dispatch input `proof`')
    group = re.search(r'^concurrency:\n  group: (.+)$', text, re.M)
    if not group or not group.group(1).rstrip().endswith('${{ inputs.proof }}'):
        found.append('concurrency group does not end with ${{ inputs.proof }}')
    return found


def main(argv):
    root = argv[argv.index('--root') + 1] if '--root' in argv else os.path.dirname(HERE)
    failed = False
    for name in WORKFLOWS:
        with open(os.path.join(root, name), encoding='utf-8') as handle:
            for problem in problems(handle.read()):
                print(f'{name}: {problem}')
                failed = True
    if not failed:
        print(f'workflow proof groups: {len(WORKFLOWS)} workflow(s) ok')
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
