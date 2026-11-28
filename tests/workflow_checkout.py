#!/usr/bin/env python3
"""A sparse checkout never lands in the workspace root of the self-hosted runner (#51).

The runner reuses one workspace between runs. `actions/checkout` with `sparse-checkout` turns that
workspace into a blobless clone holding the sparse files only, and the next run's full checkout
cannot restore the rest, so `setup-python` finds no requirements.txt. A sparse checkout therefore needs its own
`path:`; this fails when a workflow step has `sparse-checkout:` and no `path:`.

Usage: workflow_checkout.py   -> exit 1 on the first workflow step that breaks it
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORKFLOWS = os.path.join(ROOT, '.github', 'workflows')


def steps(text):
    """Split a workflow into its steps: each starts at a `- ` list item of a `steps:` list."""
    parts = re.split(r'(?m)^(?=\s+- (?:name|uses|id|run):)', text)
    return parts


def main():
    bad = []
    for name in sorted(os.listdir(WORKFLOWS)):
        if not name.endswith('.yml'):
            continue
        with open(os.path.join(WORKFLOWS, name), encoding='utf-8') as handle:
            text = handle.read()
        for step in steps(text):
            code = '\n'.join(line for line in step.splitlines() if not line.lstrip().startswith('#'))
            if re.search(r'(?m)^\s+sparse-checkout:', code) and not re.search(r'(?m)^\s+path:', code):
                bad.append(name)
    if bad:
        print('a sparse checkout without its own path: in ' + ', '.join(sorted(set(bad))), file=sys.stderr)
        return 1
    print('ok: every sparse checkout has its own path')
    return 0


if __name__ == '__main__':
    sys.exit(main())
