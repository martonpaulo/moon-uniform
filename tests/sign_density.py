#!/usr/bin/env python3
"""Checks that displayed specimens grow on 1x screens (#81).

On a 1x screen a stroke of 3 or 4 pixels steps on every curve, in the drawn specimens and in the
live font alike. site/static/site.css scales the displayed specimen heights by --sign-density, 1
by default and at least 1.5 below 1.5 dppx; running-text signs (--sign-sm) keep their size.

Usage: sign_density.py
"""
import os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE_CSS = os.path.join(ROOT, 'site', 'static', 'site.css')
SCALED = ('--sign-md', '--sign-lg', '--sign-xl', '--sign-2xl')


def main():
    failures = []
    css = re.sub(r'/\*.*?\*/', '', open(SITE_CSS, encoding='utf-8').read(), flags=re.S)
    tokens = dict(re.findall(r'(--sign-[\w-]+):\s*([^;]+);', css))
    failures += [f'{name} does not scale with --sign-density' for name in SCALED
                 if 'var(--sign-density)' not in tokens.get(name, '')]
    if 'var(--sign-density)' in tokens.get('--sign-sm', ''):
        failures.append('--sign-sm, the running-text size, scales with --sign-density')
    default = re.search(r':root\s*\{[^}]*--sign-density:\s*([\d.]+);', css)
    if not default or float(default.group(1)) != 1:
        failures.append('--sign-density is not 1 by default')
    low = re.search(r'@media\s*\(resolution\s*<\s*1\.5dppx\)\s*\{\s*:root\s*\{\s*--sign-density:\s*([\d.]+);', css)
    if not low or float(low.group(1)) < 1.5:
        failures.append('no rule raises --sign-density to 1.5 or more below 1.5 dppx')
    for failure in failures:
        print(f'FAIL  {failure}')
    print(f'sign density: {"fail" if failures else "pass"}')
    return 1 if failures else 0


if __name__ == '__main__':
    sys.exit(main())
