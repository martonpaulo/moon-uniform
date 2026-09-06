"""Reads `metadata.json` and hands it to the builders and the site.

Edit `metadata.json` at the repository root, never this file. That file holds every fact the project
states about itself — the version, the names, the copyright line, the contact address, the licence,
and the optional fields the specimen page prints when they are filled in — with no code in it. Here
there is only loading, and the few strings the OpenType name table wants that are derived from it.
`tests/metadata.py` proves the compiled binaries and the repository files still agree with it.

An empty string or an empty list means "not stated"; nothing that reads this file will mention it.
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATH = os.path.join(ROOT, 'metadata.json')

with open(PATH, encoding='utf-8') as _f:
    DATA = json.load(_f)

VERSION = DATA['version']

FAMILY = DATA['family']
DOTTY_FAMILY = DATA['dottyFamily']
STYLES = tuple(DATA['styles'])
FORMATS = tuple(DATA['formats'])
FEATURES = tuple(DATA['features'])
SCRIPTS = tuple(DATA['scripts'])
LANGUAGES = tuple(DATA['languages'])
SAMPLE_TEXT = DATA['sampleText']
STATUS = DATA['status']
RELEASED = DATA['released']

AUTHOR = DATA['author']
EMAIL = DATA['email']
AUTHOR_SITE = DATA['authorSite']
FOUNDRY = DATA['foundry']
CREDITS = tuple(DATA['credits'])
FUNDING = DATA['funding']

COPYRIGHT_YEAR = DATA['copyrightYear']
LICENSE_ID = DATA['license']
LICENSE_NAME = DATA['licenseName']
LICENSE_URL = DATA['licenseUrl']
LICENSE_DESCRIPTION = DATA['licenseDescription']
TRADEMARK = DATA['trademark']

VENDOR_URL = DATA['vendorUrl']
REPOSITORY = DATA['repository']
SITE_URL = DATA['siteUrl']          # where the specimen site is published, with a trailing slash
DOWNLOAD_URL = DATA['downloadUrl']

DESCRIPTION = DATA['description']
DOTTY_DESCRIPTION = DATA['dottyDescription']

COPYRIGHT = f'Copyright {COPYRIGHT_YEAR} {AUTHOR} ({VENDOR_URL})'

# A font carries its build time in head.created and head.modified, which would make every build
# differ from the last and turn CI's "the committed fonts still match the sources" check into noise.
# A fixed date makes the build reproducible; SOURCE_DATE_EPOCH overrides it, as reproducible-builds
# specifies. 2026-01-01T00:00:00Z.
BUILD_EPOCH = int(os.environ.get('SOURCE_DATE_EPOCH') or 1767225600)


def psname(style, family=FAMILY):
    """PostScript name: the family without spaces, a hyphen, the style."""
    return f"{family.replace(' ', '')}-{style}"


def name_table(style, family=FAMILY, description=DESCRIPTION):
    """The name records shared by every binary. RIBBI style linking is applied by the caller."""
    return {
        'uniqueFontIdentifier': f'{family} {style} {VERSION}',
        'fullName': f'{family} {style}',
        'psName': psname(style, family),
        'version': f'Version {VERSION}',
        'copyright': COPYRIGHT,
        'manufacturer': AUTHOR,
        'designer': AUTHOR,
        'vendorURL': VENDOR_URL,
        'description': description,
        'licenseDescription': LICENSE_DESCRIPTION,
        'licenseInfoURL': LICENSE_URL,
    }
