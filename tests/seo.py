#!/usr/bin/env python3
"""What every page has to say about itself before a search engine reads it.

None of this makes a page rank. What it does is stop the ordinary faults that keep a good page out
of a result listing: two pages claiming the same title, a description that is cut off mid-sentence,
a page reachable at two addresses so its own ranking is split between them, or a page that exists
and is in no sitemap.

Run after `make site` and it also checks the built HTML. Run without one and it checks the page
table and the files it names, which is where every one of those facts comes from.

Usage: seo.py   -> exit 1 on the first disagreement
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, 'tools'))
sys.path.insert(0, os.path.join(ROOT, 'sources'))

import site_assets as site   # noqa: E402
import metadata as md        # noqa: E402

BUILD = os.path.join(ROOT, 'build', 'site')
TEMPLATES = os.path.join(ROOT, 'web')

# A result listing shows roughly this much before it truncates. Longer is not penalised, it is
# simply not read; shorter than the lower bound is a description that says too little to click.
TITLE_MAX = 60
DESCRIPTION_MIN, DESCRIPTION_MAX = 70, 160

# The title pattern every martonpaulo.com site shares: the page first and the brand last, joined by
# a spaced middle dot. The front page turns it round, brand first and then what the site does.
# A not-found page is "Page not found" under the same brand.
SEPARATOR = ' · '
NOT_FOUND_TITLE = f'Page not found{SEPARATOR}{md.FAMILY}'

# Every page's head has to carry these, or the page is describing itself to nobody.
REQUIRED_META = [
    ('canonical', r'<link rel="canonical" href="([^"]+)"'),
    ('description', r'<meta name="description" content="([^"]+)"'),
    ('og:title', r'<meta property="og:title" content="([^"]+)"'),
    ('og:description', r'<meta property="og:description" content="([^"]+)"'),
    ('og:url', r'<meta property="og:url" content="([^"]+)"'),
    ('og:image', r'<meta property="og:image" content="([^"]+)"'),
    ('twitter:card', r'<meta name="twitter:card" content="([^"]+)"'),
    ('structured data', r'<script type="application/ld\+json">'),
]


def check_table(fail):
    """The page table against the templates it names, and against itself."""
    named = {page['file'] for page in site.PAGES}
    on_disk = {name for name in os.listdir(TEMPLATES)
               if name.endswith('.html') and not name.startswith('_') and name != '404.html'}

    for missing in sorted(named - on_disk):
        fail(f'PAGES names {missing}, which has no template')
    for stray in sorted(on_disk - named):
        fail(f'{stray} is a page template and is not in PAGES, so it has no title and no sitemap entry')

    for field in ('title', 'description'):
        seen = {}
        for page in site.PAGES:
            value = page[field]
            if value in seen:
                fail(f'{page["file"]} and {seen[value]} share a {field}')
            seen[value] = page['file']

    for page in site.PAGES:
        if len(page['title']) > TITLE_MAX:
            fail(f'{page["file"]}: title is {len(page["title"])} characters, over {TITLE_MAX}')
        parts = page['title'].split(SEPARATOR)
        brand, rest = (parts[0], parts[1:]) if page['id'] == 'home' else (parts[-1], parts[:-1])
        if len(parts) != 2 or brand != md.FAMILY or not rest[0] or md.FAMILY in rest[0]:
            where = 'first' if page['id'] == 'home' else 'last'
            fail(f'{page["file"]}: title "{page["title"]}" must be two parts joined by '
                 f'"{SEPARATOR}", with {md.FAMILY} {where}')
        if re.search(r' [|—–:] ', page['title']):
            fail(f'{page["file"]}: title "{page["title"]}" uses a separator other than "{SEPARATOR}"')
        length = len(page['description'])
        if not DESCRIPTION_MIN <= length <= DESCRIPTION_MAX:
            fail(f'{page["file"]}: description is {length} characters, outside '
                 f'{DESCRIPTION_MIN}-{DESCRIPTION_MAX}')
        url = site.page_url(page['file'])
        if not url.startswith(md.SITE_URL):
            fail(f'{page["file"]}: canonical {url} is not under {md.SITE_URL}')

    card = os.path.join(TEMPLATES, 'static', 'images', 'social-card.png')
    if not os.path.exists(card):
        fail('web/static/images/social-card.png is missing; run `make banner`')


def check_built(fail):
    """The rendered HTML, the sitemap and robots.txt, when a build is there to read."""
    for page in site.PAGES:
        path = os.path.join(BUILD, page['file'])
        if not os.path.exists(path):
            fail(f'{page["file"]} is in PAGES and was not built')
            continue
        with open(path, encoding='utf-8') as f:
            head = f.read().split('</head>', 1)[0]

        for label, pattern in REQUIRED_META:
            match = re.search(pattern, head)
            if not match:
                fail(f'{page["file"]}: no {label}')
            elif label == 'canonical' and match.group(1) != site.page_url(page['file']):
                fail(f'{page["file"]}: canonical is {match.group(1)}, '
                     f'expected {site.page_url(page["file"])}')

        title = re.search(r'<title>([^<]+)</title>', head)
        if not title or title.group(1) != page['title']:
            fail(f'{page["file"]}: the title tag does not match the page table')

        # A shared link shows the same words as the tab.
        for label, pattern in (('og:title', r'<meta property="og:title" content="([^"]+)"'),
                               ('twitter:title', r'<meta name="twitter:title" content="([^"]+)"')):
            match = re.search(pattern, head)
            if match and match.group(1) != page['title']:
                fail(f'{page["file"]}: {label} is "{match.group(1)}", expected "{page["title"]}"')

    # A page nobody should index must say so, and must not be advertised.
    not_found = os.path.join(BUILD, '404.html')
    if os.path.exists(not_found):
        with open(not_found, encoding='utf-8') as f:
            html = f.read()
        if 'noindex' not in html:
            fail('404.html does not carry noindex')
        title = re.search(r'<title>([^<]+)</title>', html)
        if not title or title.group(1) != NOT_FOUND_TITLE:
            fail(f'404.html: title is "{title.group(1) if title else ""}", '
                 f'expected "{NOT_FOUND_TITLE}"')

    sitemap_path = os.path.join(BUILD, 'sitemap.xml')
    if not os.path.exists(sitemap_path):
        fail('no sitemap.xml')
    else:
        with open(sitemap_path, encoding='utf-8') as f:
            sitemap = f.read()
        for page in site.PAGES:
            if f'<loc>{site.page_url(page["file"])}</loc>' not in sitemap:
                fail(f'{page["file"]} is not in the sitemap')
        if '404' in sitemap:
            fail('the sitemap lists the not-found page')

    robots_path = os.path.join(BUILD, 'robots.txt')
    if not os.path.exists(robots_path):
        fail('no robots.txt')
    else:
        with open(robots_path, encoding='utf-8') as f:
            robots = f.read()
        if f'Sitemap: {md.SITE_URL}sitemap.xml' not in robots:
            fail('robots.txt does not point at the sitemap')


def main():
    failures = []
    fail = failures.append

    check_table(fail)
    built = os.path.isdir(BUILD)
    if built:
        check_built(fail)

    for failure in failures:
        print('FAIL:', failure)
    if failures:
        return 1
    where = 'the page table and the built site' if built else 'the page table (no build to read)'
    print(f'PASS: {len(site.PAGES)} pages describe themselves correctly — checked {where}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
