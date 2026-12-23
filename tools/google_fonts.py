#!/usr/bin/env python3
"""Writes the METADATA.pb a Google Fonts submission carries, from metadata.json and the built TTFs (#54).

    google_fonts.py              write googlefonts/moonuniform/METADATA.pb
    google_fonts.py --stage DIR  also copy it, the TTFs, OFL.txt and the article into DIR, laid out
                                 as a family folder of google/fonts (ofl/moonuniform/), for
                                 fontbakery's googlefonts profile, which reads METADATA.pb beside
                                 the fonts
    google_fonts.py --stage DIR --check
                                 then run that profile on the staged family, failing on a FAIL,
                                 with each check of docs/publishing.md's findings table excluded

The family's About text is documentation/article/ARTICLE.en_us.html with its images, written by
hand; METADATA.pb maps them into the family's article/ folder, as gf-guide's metadata page shows.

METADATA.pb is generated, never edited: `make validate` rebuilds it and fails when the committed
copy differs, so it cannot drift from metadata.json. Every value comes from metadata.json through
sources/metadata.py, except each style's weight, which is read from the binary's OS/2 table so the
file states what the font says.

The format is the text form of Google Fonts' FamilyProto (google/fonts, `fonts_public.proto`), in
the field order their own tooling writes. `date_added` is the date the request was prepared, from
metadata.json; Google Fonts sets its own when the family is added.
"""
import argparse
import os
import re
import shutil
import subprocess
import sys

from fontTools.ttLib import TTFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, 'sources'))
import metadata as meta  # noqa: E402

FOLDER = meta.FAMILY.replace(' ', '').lower()
OUT = os.path.join(ROOT, 'googlefonts', FOLDER)
TTF = os.path.join(ROOT, 'fonts', 'ttf')
# The article and its images (gf-guide, article.html): in documentation/article/ upstream, in the
# family's article/ folder on Google Fonts. The licence file stays upstream, as the guide asks.
ARTICLE_DIR = 'documentation/article'
ARTICLE_DEST = 'article'
ARTICLE_FILES = ('ARTICLE.en_us.html', 'alphabet.png', 'weights.png', 'short-forms.png')
# Google Fonts' licence folder for OFL families, and the licence id METADATA.pb uses for them.
LICENSE = {'OFL-1.1': 'OFL'}
# A monospaced font, whatever script it draws.
CATEGORY = 'MONOSPACE'
# The font draws signs on Latin code points, not Latin text: monospaced, and symbols (owner,
# 2026-12-02, #54). FamilyProto field 25, written after minisite_url (field 20) in field order.
CLASSIFICATIONS = ('MONOSPACE', 'SYMBOLS')
# Every Google Fonts family carries "menu", the subset that draws the family's own name in a menu.
MENU_SUBSET = 'menu'
# The extended subsets the font's code points also reach, beside one per script of metadata.json.
# One truth (owner, 2026-12-02, #54): the font Google Fonts receives is the font the repository
# holds, so its subsets name what that font covers instead of a trimmed build. What no subset holds
# (combining marks, some spaces, dashes and bracket pieces) stays in the downloaded file.
EXTENDED_SUBSETS = ('latin-ext', 'vietnamese', 'greek-ext', 'cyrillic-ext')
# The primary language, in gflanguages' form: English, since the short forms are registered for
# English only (#54). METADATA.pb lists no other language: fontspector's
# googlefonts/metadata/validate fails a family that is not Noto and has a `languages` field.
PRIMARY_LANGUAGE = 'en_Latn'
# The glyph groups the family page shows, in this order (owner-approved, 2026-12-02, #54). The
# punctuation is the RNIB sheet's (docs/catalogue.md section 4), not Everson's conjectured signs.
# FamilyProto field 19, written last and glyphs space-separated, as google/fonts' own files write
# them (ofl/allkin/METADATA.pb).
ORDERED_SAMPLE_GLYPHS = (
    ('Letters', 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'),
    ('Figures', '0123456789'),
    ('Punctuation', ".,:'!?-()"),
)
# The gftools recipe that builds fonts/ (#54). Google Fonts' packager runs it on the repository and
# then copies each source.files entry, so the font files it takes are the ones the repository holds.
CONFIG_YAML = 'sources/config.yaml'
# The one record of the profile's remaining findings, each with its reason: a table whose rows open
# with a check id in backticks, under this heading of docs/publishing.md.
FINDINGS_DOC = os.path.join(ROOT, 'docs', 'publishing.md')
FINDINGS_HEADING = '### The googlefonts profile findings'
# Most ids carry the profile's prefix; a few universal checks the profile runs have none (fontdata_namecheck).
FINDING_ROW = re.compile(r'^\| `((?:googlefonts/)?[A-Za-z0-9_/]+)` \|')


def quoted(value):
    return '"' + str(value).replace('\\', '\\\\').replace('"', '\\"') + '"'


def font_entry(style):
    filename = f'{meta.psname(style)}.ttf'
    weight = TTFont(os.path.join(TTF, filename))['OS/2'].usWeightClass
    return '\n'.join([
        'fonts {',
        f'  name: {quoted(meta.FAMILY)}',
        '  style: "normal"',
        f'  weight: {weight}',
        f'  filename: {quoted(filename)}',
        f'  post_script_name: {quoted(meta.psname(style))}',
        f'  full_name: {quoted(meta.FAMILY + " " + style)}',
        f'  copyright: {quoted(meta.COPYRIGHT)}',
        '}',
    ])


def metadata_pb():
    if meta.LICENSE_ID not in LICENSE:
        raise SystemExit(f'google_fonts: no Google Fonts licence id for {meta.LICENSE_ID}')
    subsets = sorted([MENU_SUBSET, *EXTENDED_SUBSETS] + [script.lower() for script in meta.SCRIPTS])
    files = [f'{meta.psname(style)}.ttf' for style in meta.STYLES]
    lines = [
        f'name: {quoted(meta.FAMILY)}',
        f'designer: {quoted(meta.AUTHOR)}',
        f'license: {quoted(LICENSE[meta.LICENSE_ID])}',
        f'category: {quoted(CATEGORY)}',
        f'date_added: {quoted(meta.GOOGLE_FONTS_DATE_ADDED)}',
        *[font_entry(style) for style in meta.STYLES],
        *[f'subsets: {quoted(subset)}' for subset in subsets],
        # SourceProto in field-number order: repository_url 1, files 4, branch 5, config_yaml 6
        'source {',
        f'  repository_url: {quoted(meta.REPOSITORY)}',
        *[f'  files {{\n    source_file: {quoted("fonts/ttf/" + name)}\n    dest_file: {quoted(name)}\n  }}'
          for name in files],
        '  files {\n    source_file: "OFL.txt"\n    dest_file: "OFL.txt"\n  }',
        *[f'  files {{\n    source_file: {quoted(ARTICLE_DIR + "/" + name)}\n'
          f'    dest_file: {quoted(ARTICLE_DEST + "/" + name)}\n  }}' for name in ARTICLE_FILES],
        '  branch: "main"',
        f'  config_yaml: {quoted(CONFIG_YAML)}',
        '}',
        # Without the trailing slash, as googlefonts/metadata/minisite_url asks.
        f'minisite_url: {quoted(meta.SITE_URL.rstrip("/"))}',
        f'primary_language: {quoted(PRIMARY_LANGUAGE)}',
        *[f'classifications: {quoted(value)}' for value in CLASSIFICATIONS],
        *[f'ordered_sample_glyphs {{\n  name: {quoted(name)}\n  glyphs: {quoted(" ".join(glyphs))}\n}}'
          for name, glyphs in ORDERED_SAMPLE_GLYPHS],
    ]
    return '\n'.join(lines) + '\n'


def excluded_checks():
    """The check ids of the findings table in docs/publishing.md, in its order."""
    with open(FINDINGS_DOC, encoding='utf-8') as handle:
        lines = handle.read().splitlines()
    if FINDINGS_HEADING not in lines:
        raise SystemExit(f'google_fonts: no "{FINDINGS_HEADING}" in {os.path.relpath(FINDINGS_DOC, ROOT)}')
    ids = []
    for line in lines[lines.index(FINDINGS_HEADING) + 1:]:
        if line.startswith('#'):
            break
        found = FINDING_ROW.match(line)
        if found:
            ids.append(found.group(1))
        elif line.startswith('| `'):
            # A row the pattern cannot read would drop its check from the exclusions without a word.
            raise SystemExit(f'google_fonts: unreadable findings row: {line}')
    return ids


def check(stage):
    """fontbakery's googlefonts profile on the staged family; its exit status is the gate's."""
    # One check at a time: with --auto-jobs the threads share caches, and a random check ends in an
    # ERROR that fails the gate.
    command = [sys.executable, '-m', 'fontbakery', 'check-googlefonts', '--no-progress', '--succinct',
               '--error-code-on', 'FAIL']
    # fontbakery excludes every check whose id contains the value; tests/google_fonts.py proves these
    # ids exclude exactly the checks the table names.
    command += [f'--exclude-checkid={checkid}' for checkid in excluded_checks()]
    command += sorted(os.path.join(stage, name) for name in os.listdir(stage)
                      if os.path.isfile(os.path.join(stage, name)))
    return subprocess.run(command).returncode


def write(path, text):
    with open(path, 'w', encoding='utf-8', newline='\n') as handle:
        handle.write(text)


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('--stage', help='also lay the family out in this folder for fontbakery')
    parser.add_argument('--check', action='store_true', help='run the googlefonts profile on the staged family')
    args = parser.parse_args()
    if args.check and not args.stage:
        parser.error('--check needs --stage')
    os.makedirs(OUT, exist_ok=True)
    write(os.path.join(OUT, 'METADATA.pb'), metadata_pb())
    print(f'google-fonts: {os.path.relpath(OUT, ROOT)}/METADATA.pb')
    if args.stage:
        stage = os.path.join(args.stage, FOLDER)
        shutil.rmtree(stage, ignore_errors=True)
        os.makedirs(os.path.join(stage, ARTICLE_DEST))
        shutil.copy(os.path.join(OUT, 'METADATA.pb'), stage)
        for name in ARTICLE_FILES:
            shutil.copy(os.path.join(ROOT, ARTICLE_DIR, name), os.path.join(stage, ARTICLE_DEST))
        for style in meta.STYLES:
            shutil.copy(os.path.join(TTF, f'{meta.psname(style)}.ttf'), stage)
        shutil.copy(os.path.join(ROOT, 'OFL.txt'), stage)
        print(f'google-fonts: staged in {os.path.relpath(stage, ROOT)}')
        if args.check:
            sys.exit(check(stage))


if __name__ == '__main__':
    main()
