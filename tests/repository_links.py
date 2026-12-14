#!/usr/bin/env python3
"""Every address into the repository is decided when the site is built, never by the reader's browser.

The Deploy workflow tells the build whether the repository is public and where its latest release is
(REPOSITORY_VISIBILITY and LATEST_RELEASE_URL, read by sources/metadata.py). This checks the four
states that answer can take, with the markup each one must produce written out below before the
build is asked. A private repository holds every link back, a public one links it, and a release is
offered for download only when a stranger could open it.

Run after `make site` and it also checks the built pages: they carry the state this environment
decides, and no script on the site asks api.github.com.

Usage: repository_links.py   -> exit 1 on the first disagreement
"""
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, 'sources'))

import metadata as md   # noqa: E402

BUILD = os.path.join(ROOT, 'build', 'site')
SITE_JS = os.path.join(ROOT, 'site', 'static', 'site.js')

RELEASE = 'https://github.com/martonpaulo/moon-uniform/releases/tag/v9.9'
DOC = 'https://github.com/martonpaulo/moon-uniform/blob/main/docs/catalogue.md'

HELD = ('<span class="held" data-href="' + DOC + '" data-tip="The repository is still private, '
        'so this page cannot be opened yet.">catalogue</span>')
LINKED = '<a href="' + DOC + '">catalogue</a>'

# What metadata.json alone would offer for download, with nothing learnt from the code host. Every
# case below that must not use the host's release expects exactly this.
FALLBACK = md.DOWNLOAD_URL or (
    f'{md.REPOSITORY.rstrip("/")}/releases/latest' if md.RELEASED else '')

# (visibility, latest release) -> (the catalogue link, the download address)
CASES = [
    # A local build: no token, no answer. The safe state.
    (None, None, HELD, FALLBACK),
    # The workflow's token sees a private repository's release; a reader could not open it.
    ('private', RELEASE, HELD, FALLBACK),
    ('public', '', LINKED, FALLBACK),
    # metadata.json's own downloadUrl still wins over the host's answer when it is set.
    ('public', RELEASE, LINKED, md.DOWNLOAD_URL or RELEASE),
]

PROBE = ("import json, sys; sys.path.insert(0, 'tools'); import site_assets as s; "
         "print(json.dumps({'doc': str(s.doc('docs/catalogue.md', 'catalogue')), "
         "'download': s.DOWNLOAD_URL}))")


def build_answer(visibility, release):
    """What site_assets decides when the build environment carries this answer."""
    env = {k: v for k, v in os.environ.items()
           if k not in ('REPOSITORY_VISIBILITY', 'LATEST_RELEASE_URL')}
    if visibility is not None:
        env['REPOSITORY_VISIBILITY'] = visibility
    if release is not None:
        env['LATEST_RELEASE_URL'] = release
    out = subprocess.run([sys.executable, '-c', PROBE], cwd=ROOT, env=env,
                         capture_output=True, text=True, check=True)
    return json.loads(out.stdout.strip().splitlines()[-1])


def check_states(fail):
    for visibility, release, doc, download in CASES:
        got = build_answer(visibility, release)
        label = f'visibility={visibility!r} release={release!r}'
        if got['doc'] != doc:
            fail(f'{label}: repository link is {got["doc"]}, expected {doc}')
        if got['download'] != download:
            fail(f'{label}: download is {got["download"]!r}, expected {download!r}')


def check_script(fail):
    with open(SITE_JS, encoding='utf-8') as f:
        script = f.read()
    for word in ('api.github.com', 'sessionStorage', 'data-repo'):
        if word in script:
            fail(f'site/static/site.js still mentions {word}; the repository state is a build decision')


# The report shortcut (#60): the prefilled bug form, every value a field id of the shared form.
REPORT_PROBE = "import sys; sys.path.insert(0, 'tools'); import site_assets as s; print(s.REPORT_BUG_URL)"
BUG_FORM = os.path.join(ROOT, '.github', 'ISSUE_TEMPLATE', 'bug_report.yml')


def check_report_link(fail):
    out = subprocess.run([sys.executable, '-c', REPORT_PROBE], cwd=ROOT,
                         capture_output=True, text=True, check=True)
    url = out.stdout.strip().splitlines()[-1]
    expected = (f'{md.REPOSITORY.rstrip("/")}/issues/new?template=bug_report.yml'
                f'&title=Moon%20Uniform%3A%20&version={md.VERSION}')
    if url != expected:
        fail(f'the report link is {url}, expected {expected}')
    with open(BUG_FORM, encoding='utf-8') as f:
        ids = set(re.findall(r'^\s+id: (\S+)$', f.read(), re.MULTILINE))
    for field in ('what-happened', 'expected', 'steps', 'version', 'system'):
        if field not in ids:
            fail(f'.github/ISSUE_TEMPLATE/bug_report.yml lacks the shared field id {field}')


def check_built(fail):
    """The pages carry the state this environment decides, and nothing on the site asks at runtime."""
    repository_anchor = re.compile(r'<a [^>]*href="' + re.escape(md.REPOSITORY))
    held = linked = reports = 0
    # The kit's template pages (#121) link the repository from site-source/site.json and product.json,
    # not through this environment's held state, so they are left out here; tests/seo.py checks them.
    kit = os.path.join(ROOT, 'build', 'kit')
    pages = sorted(rel for root, _dirs, files in os.walk(BUILD) for name in files
                   if name.endswith('.html')
                   for rel in [os.path.relpath(os.path.join(root, name), BUILD)]
                   if not os.path.exists(os.path.join(kit, rel)))
    for name in pages:
        with open(os.path.join(BUILD, name), encoding='utf-8') as f:
            page = f.read()
        held += page.count('class="held"')
        linked += len(repository_anchor.findall(page))
        reports += 'issues/new?template=bug_report.yml' in page
        if 'data-repo=' in page:
            fail(f'{name} still carries data-repo, which only the removed runtime check read')
    if md.REPOSITORY_PUBLIC and held:
        fail(f'the repository is public and the built site holds back {held} links')
    if not md.REPOSITORY_PUBLIC and linked:
        fail(f'the repository is private and the built site links into it {linked} times')
    if not reports:
        fail('no built page links the prefilled bug form')
    if not held and not linked:
        fail('the built site has no address into the repository at all')

    for root, _dirs, files in os.walk(os.path.join(BUILD, 'static')):
        for name in files:
            if name.endswith('.js'):
                with open(os.path.join(root, name), encoding='utf-8') as f:
                    if 'api.github.com' in f.read():
                        fail(f'{name} in the built site asks api.github.com')


def main():
    failures = []
    fail = failures.append

    check_states(fail)
    check_script(fail)
    check_report_link(fail)
    built = os.path.isdir(BUILD)
    if built:
        check_built(fail)

    for failure in failures:
        print('FAIL:', failure)
    if failures:
        return 1
    state = 'public' if md.REPOSITORY_PUBLIC else 'private'
    where = f'and the built site ({state})' if built else '(no build to read)'
    print(f'PASS: {len(CASES)} repository states render as expected, {where}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
