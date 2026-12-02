#!/usr/bin/env python3
"""The Short forms page names each level's feature tags, and the Browser check covers every
stylistic set and says where it has been checked (#98).

- every stylistic set of STYLISTIC_SETS has a Browser check case, and the built page sets it;
- the built Short forms page names the tags each level turns off and links the home page's web
  section;
- the built Browser check names the browsers checked and says Windows is not.

Run it after `make site`; `make validate` does.

Usage: feature_notes.py   -> exit 1 listing every problem
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BUILD = os.path.join(ROOT, 'build', 'site')
sys.path.insert(0, os.path.join(ROOT, 'tools'))

import site_assets as sa  # noqa: E402


def built(file):
    with open(os.path.join(BUILD, sa.built_path(file)), encoding='utf-8') as f:
        return f.read()


def main():
    if not os.path.isdir(BUILD):
        raise SystemExit('feature_notes.py: no build/site; run make site first')
    problems = []
    check = built('browser-check.html')
    levels = {level for _title, _text, _lang, level in sa.CASES}
    for tag, *_rest in sa.STYLISTIC_SETS:
        if tag not in levels:
            problems.append(f'CASES: no case for {tag}')
        elif f"font-feature-settings:'{tag}'" not in check:
            problems.append(f'browser check: the {tag} case is not set with {tag}')
    text = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', check))
    for name in ('Chrome', 'Safari', 'Windows'):
        if name not in text:
            problems.append(f'browser check: the platform note does not name {name}')

    page = built('short-forms.html')
    note = re.search(r'In an application, each level.*?</p>', page, re.S)
    if not note:
        problems.append('short forms: no line on the levels\' feature tags')
    else:
        for name, tags in sa.LEVEL_TAGS:
            if name not in note.group(0):
                problems.append(f'short forms: the level {name} is not named')
            for tag in tags:
                if f'<code>{tag}</code>' not in note.group(0):
                    problems.append(f'short forms: the tag {tag} is not named')
        if not re.search(r'href="[^"]*#web"', note.group(0)):
            problems.append('short forms: no link to the home page\'s web section')
    for line in problems:
        print(line)
    if problems:
        raise SystemExit(f'{len(problems)} feature note problem(s)')
    print(f'feature notes: {len(sa.LEVEL_TAGS)} levels, {len(sa.STYLISTIC_SETS)} sets checked, pass')


if __name__ == '__main__':
    main()
