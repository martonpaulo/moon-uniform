#!/usr/bin/env python3
"""Checks the one reading measure of running text (#70).

- One token, `--width-prose`, holds the measure, 34em, in site/static/site.css.
- Paragraphs and prose lists of the text flow, notes and the home lead take it.
- scripts/text_width_check.py accepts that token on text and still refuses any other cap.

Usage: measure.py
"""
import os, re, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE_CSS = os.path.join(ROOT, 'site', 'static', 'site.css')
CHECK = os.path.join(ROOT, 'scripts', 'text_width_check.py')
MEASURED = ('.flow p', '.flow ul', '.flow ol', '.note', '.sub')


def width_check(css):
    """The width check's exit code over one stylesheet."""
    with tempfile.TemporaryDirectory() as folder:
        with open(os.path.join(folder, 'page.css'), 'w', encoding='utf-8') as handle:
            handle.write('html { scrollbar-gutter: stable; }\n' + css + '\n')
        return subprocess.run([sys.executable, CHECK, folder], capture_output=True).returncode


def main():
    failures = []
    css = re.sub(r'/\*.*?\*/', '', open(SITE_CSS, encoding='utf-8').read(), flags=re.S)
    values = re.findall(r'--width-prose:\s*([^;]+);', css)
    if values != ['34em']:
        failures.append(f'site.css defines --width-prose as {values}, not once as 34em')
    rule = re.search(r'([^{}]+)\{\s*max-width:\s*var\(--width-prose\);\s*\}', css)
    selectors = {s.strip() for s in rule.group(1).split(',')} if rule else set()
    failures += [f'{s} is not on the reading measure' for s in MEASURED if s not in selectors]
    cases = [('.flow p { max-width: var(--width-prose); }', 0), ('p { max-width: 40rem; }', 1),
             ('.note { max-width: 60ch; }', 1), (':root { --measure: 34em; }', 1)]
    failures += [f'text_width_check.py exits {code} on {css!r}, not {want}'
                 for css, want in cases if (code := width_check(css)) != want]
    for failure in failures:
        print(f'FAIL  {failure}')
    print(f'measure: {"fail" if failures else "pass"}')
    return 1 if failures else 0


if __name__ == '__main__':
    sys.exit(main())
