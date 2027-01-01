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
TEMPLATES = os.path.join(ROOT, 'site')

# A result listing shows roughly this much before it truncates. Longer is not penalised, it is
# simply not read; shorter than the lower bound is a description that says too little to click.
TITLE_MAX = 60
DESCRIPTION_MIN, DESCRIPTION_MAX = 70, 160

# The title pattern every martonpaulo.com site shares: the page first and the brand last, joined by
# a spaced vertical bar. The front page turns it round, brand first and then what the site does.
# A not-found page is "Page not found" under the same brand.
SEPARATOR = ' | '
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
               if name.endswith('.html') and not name.startswith('_') and name not in site.ERROR_PAGES}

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
        if re.search(r' [·—–:] ', page['title']):
            fail(f'{page["file"]}: title "{page["title"]}" uses a separator other than "{SEPARATOR}"')
        length = len(page['description'])
        if not DESCRIPTION_MIN <= length <= DESCRIPTION_MAX:
            fail(f'{page["file"]}: description is {length} characters, outside '
                 f'{DESCRIPTION_MIN}-{DESCRIPTION_MAX}')
        url = site.page_url(page['file'])
        if not url.startswith(md.SITE_URL):
            fail(f'{page["file"]}: canonical {url} is not under {md.SITE_URL}')

    card = os.path.join(TEMPLATES, 'social-card.jpg')
    if not os.path.exists(card):
        fail('site/social-card.jpg is missing; run `make social-card`')


def check_built(fail):
    """The rendered HTML, the sitemap and robots.txt, when a build is there to read."""
    for page in site.PAGES:
        path = os.path.join(BUILD, site.built_path(page['file']))
        if not os.path.exists(path):
            fail(f'{page["file"]} is in PAGES and was not built at {site.built_path(page["file"])}')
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

    check_addresses(fail)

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

    check_security_txt(fail)
    check_downloads(fail)
    check_product(fail)
    check_template_pages(fail)


def read_built(rel):
    path = os.path.join(BUILD, rel)
    if not os.path.exists(path):
        return None
    with open(path, encoding='utf-8') as f:
        return f.read()


def shared_markup(text):
    """The site bar and the footer of a built page, with the current-page state and the relative or
    root-absolute form of each address taken out, so two pages compare by their markup alone."""
    parts = [re.search(r'<header class="bar">.*?</header>', text, re.S),
             re.search(r'<footer>.*?</footer>', text, re.S)]
    if not all(parts):
        return None
    joined = '\n'.join(part.group(0) for part in parts).replace(' aria-current="page"', '')
    return re.sub(r'(href|src)="(?:(?:\.\./)+|/|\./)?', r'\1="', joined)


def check_template_pages(fail):
    """One generator builds the whole site (#125): the template pages extend the specimen site's
    shell, so they carry its site bar, footer and style sheets; the error pages carry noindex and no
    canonical; and the privacy page shows each text of the record in product.json."""
    home = read_built('index.html')
    reference = shared_markup(home) if home else None
    for rel in TEMPLATE_PAGES:
        text = read_built(rel)
        if text is None:
            fail(f'{rel} was not built')
            continue
        if reference is None or shared_markup(text) != reference:
            fail(f'{rel}: its site bar or footer differs from the home page')
        if 'static/site.css' not in text:
            fail(f'{rel} does not link static/site.css')
    for root, _dirs, files in os.walk(BUILD):
        for name in files:
            if name.endswith('.html'):
                rel = os.path.relpath(os.path.join(root, name), BUILD)
                if re.search(r'/styles/(?:main|accent)\.css', read_built(rel)):
                    fail(f'{rel} links the template kit\'s style sheets')
    for rel in site.ERROR_PAGES:
        text = read_built(rel) or ''
        if 'noindex' not in text or 'rel="canonical"' in text:
            fail(f'{rel} must carry noindex and no canonical')
    check_privacy_text(fail, read_built(site.built_path('privacy.html')) or '')
    check_release_notes(fail)


def check_release_notes(fail):
    """Every version of CHANGELOG.md is on the release notes page and has a page of its own, with its
    canonical address and the site bar, and no version page is in the sitemap (#121)."""
    if not site.RELEASES:
        fail('CHANGELOG.md has no released version')
    listing = read_built(site.built_path('release-notes.html')) or ''
    sitemap = read_built('sitemap.xml') or ''
    home = read_built('index.html')
    reference = shared_markup(home) if home else None
    for release in site.RELEASES:
        rel = site.built_path(release['file'])
        page = read_built(rel)
        if page is None:
            fail(f'{rel} was not built')
            continue
        if f'id="v{release["version"]}"' not in listing:
            fail(f'the release notes page lacks version {release["version"]}')
        if f'<link rel="canonical" href="{site.page_url(release["file"])}">' not in page:
            fail(f'{rel}: its canonical is not {site.page_url(release["file"])}')
        if reference is None or shared_markup(page) != reference:
            fail(f'{rel}: its site bar or footer differs from the home page')
        # the version page shows a version as the list does: its name an h2 under the one h1
        if page.count('<h1') != 1 or f'<h2 id="v{release["version"]}"' not in page:
            fail(f'{rel}: the version is not an h2 under one h1, as on the list')
        if site.page_url(release['file']) in sitemap:
            fail(f'the sitemap lists {rel}, a version page')


def check_privacy_text(fail, page):
    """Each sentence of the privacy record is on the privacy page, so the two cannot differ (#125)."""
    import html
    record = site.PRODUCT['privacy']
    texts = [record['summary'], record['kept'], record['retention'], record['rights'], record['contact'],
             site.changed_on(record['changed'])] + record['services'] + record['collected']
    shown = html.unescape(page)
    for text in texts:
        if text not in shown:
            fail(f'privacy page lacks the product.json text "{text[:60]}"')


# The template pages of the address standard, as the build writes them (#125).
TEMPLATE_PAGES = ('privacy/index.html', 'release-notes/index.html', '404.html', '410.html')


# The template paths (Workbench url-standard.md section 9) and the file each one is in the build.
PRODUCT_PATHS = {'/': 'index.html', '/privacy/': 'privacy/index.html', '/help/': 'help/index.html',
                 '/release-notes/': 'release-notes/index.html', '/404.html': '404.html',
                 '/robots.txt': 'robots.txt', '/sitemap.xml': 'sitemap.xml',
                 '/.well-known/security.txt': site.SECURITY_TXT, '/llms.txt': 'llms.txt',
                 '/manifest.webmanifest': 'manifest.webmanifest', '/build.txt': 'build.txt'}


def check_product(fail):
    """product.json lists exactly the template paths the build serves, so the record every address copy
    is generated from cannot claim a page the site lacks or miss one it has (#121)."""
    import json
    with open(os.path.join(ROOT, 'product.json'), encoding='utf-8') as f:
        product = json.load(f)
    listed = set(product.get('paths', []))
    for path, file in sorted(PRODUCT_PATHS.items()):
        served = os.path.exists(os.path.join(BUILD, file))
        if path in listed and not served:
            fail(f'product.json lists {path}, which the build does not serve')
        elif served and path not in listed:
            fail(f'the build serves {path}, which product.json does not list')
    for path in sorted(listed - set(PRODUCT_PATHS)):
        fail(f'product.json lists {path}, which this check does not know')
    # The privacy page's contact is the site's own address (AGENTS.md, #121, martonpaulo/workbench#3136).
    contact = product.get('privacy', {}).get('contact')
    if contact is not None and contact != md.SITE_EMAIL:
        fail(f'product.json privacy.contact is {contact}, not the site address in metadata.json')


def check_security_txt(fail):
    """/.well-known/security.txt names a contact, a policy and an expiry under a year away (RFC 9116),
    and the deploy uploads it: the Pages upload leaves out a folder whose name starts with a dot
    unless it is told otherwise (#121)."""
    import datetime
    path = os.path.join(BUILD, site.SECURITY_TXT)
    if not os.path.exists(path):
        fail(f'no {site.SECURITY_TXT}')
        return
    with open(path, encoding='utf-8') as f:
        fields = dict(line.split(': ', 1) for line in f.read().splitlines() if ': ' in line)
    for name in ('Contact', 'Expires', 'Policy'):
        if name not in fields:
            fail(f'{site.SECURITY_TXT} has no {name}')
    if fields.get('Contact') != f'mailto:{md.SITE_EMAIL}':
        fail(f'{site.SECURITY_TXT}: Contact is not the contact address')
    if 'Expires' in fields:
        expires = datetime.datetime.strptime(fields['Expires'], '%Y-%m-%dT%H:%M:%SZ').replace(
            tzinfo=datetime.timezone.utc)
        left = expires - datetime.datetime.now(datetime.timezone.utc)
        if not datetime.timedelta(0) < left < datetime.timedelta(days=365):
            fail(f'{site.SECURITY_TXT}: Expires {fields["Expires"]} is not within the next year')
    with open(os.path.join(ROOT, '.github', 'workflows', 'deploy.yml'), encoding='utf-8') as f:
        if 'include-hidden-files: true' not in f.read():
            fail(f'deploy.yml uploads the site without include-hidden-files, so {site.SECURITY_TXT} is left out')


def check_downloads(fail):
    """Each download sits under /downloads/, and its old address still serves the same bytes (#121)."""
    old = dict(site.OLD_DOWNLOADS)
    sheets = os.path.join(BUILD, site.SHEETS)
    for name in sorted(os.listdir(sheets)) if os.path.isdir(sheets) else []:
        if site.SHEET_NAME.match(name):
            old[f'{site.OLD_SHEETS}/{name}'] = f'{site.SHEETS}/{name}'
    for before, now in sorted(old.items()):
        if not now.startswith(f'{site.DOWNLOADS}/'):
            fail(f'{now} is a download outside /{site.DOWNLOADS}/')
        paths = [os.path.join(BUILD, before), os.path.join(BUILD, now)]
        if not all(os.path.exists(p) for p in paths):
            fail(f'{before} or {now} is missing from the build')
            continue
        with open(paths[0], 'rb') as a, open(paths[1], 'rb') as b:
            if a.read() != b.read():
                fail(f'the old address {before} does not serve the same file as {now}')


def check_addresses(fail):
    """Every page lives at a folder address. The old .html address survives only as a redirect page,
    and nothing else on the site, a sitemap entry included, names an address that ends in .html."""
    link = re.compile(r'(?:href|src)="([^"#?]*)')
    for page in site.PAGES:
        file = page['file']
        old = os.path.join(BUILD, file)
        if file == 'index.html' or not page.get('bar', True):
            continue   # the front page, and a page with no old address (#125)
        if not os.path.exists(old):
            fail(f'{file} has no redirect page')
        else:
            with open(old, encoding='utf-8') as f:
                text = f.read()
            for label, needle in (('a meta refresh to the folder', 'http-equiv="refresh"'),
                                  ('noindex', 'noindex'),
                                  (f'a canonical on {site.page_url(file)}',
                                   f'<link rel="canonical" href="{site.page_url(file)}">')):
                if needle not in text:
                    fail(f'the redirect page {file} lacks {label}')

    redirects = {page['file'] for page in site.PAGES}
    for root, _dirs, files in os.walk(BUILD):
        for name in sorted(files):
            if not name.endswith('.html'):
                continue
            path = os.path.join(root, name)
            shown = os.path.relpath(path, BUILD)
            if shown in redirects:
                continue
            with open(path, encoding='utf-8') as f:
                text = f.read()
            for target in link.findall(text):
                if target.startswith(('http:', 'https:', 'mailto:', '//')) or not target:
                    continue
                if target.endswith('.html'):
                    fail(f'{shown}: links to {target}, an address that ends in .html')
                # A root-absolute address, as the error pages write (#125), starts at the site root.
                base = BUILD if target.startswith('/') else root
                resolved = os.path.normpath(os.path.join(base, target.lstrip('/') if base == BUILD else target))
                if not resolved.startswith(BUILD):
                    fail(f'{shown}: {target} leaves the site')
                elif not os.path.exists(resolved):
                    fail(f'{shown}: {target} does not resolve from {os.path.dirname(shown) or "/"}')
            for url in re.findall(r'(?:canonical" href|og:url" content)="([^"]+)"', text):
                if url.endswith('.html'):
                    fail(f'{shown}: {url} ends in .html')
    if os.path.exists(os.path.join(BUILD, 'sitemap.xml')):
        with open(os.path.join(BUILD, 'sitemap.xml'), encoding='utf-8') as f:
            if '.html' in f.read():
                fail('the sitemap lists an address that ends in .html')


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
