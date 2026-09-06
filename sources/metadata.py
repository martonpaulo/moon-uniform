"""Reads `metadata.json` and hands it to the builders and the site.

Edit `metadata.json` at the repository root, never this file: it holds the version, the names, the
copyright line, the contact address and the information table the specimen page publishes, in a
format with no code in it. This module only loads that file and derives the few strings the OpenType
name table wants. `tests/metadata.py` proves the compiled binaries and the repository files still
agree with it.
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

AUTHOR = DATA['author']
EMAIL = DATA['email']
COPYRIGHT_YEAR = DATA['copyrightYear']
VENDOR_URL = DATA['vendorUrl']
REPOSITORY = DATA['repository']

COPYRIGHT = f'Copyright {COPYRIGHT_YEAR} {AUTHOR} ({VENDOR_URL})'

LICENSE_ID = DATA['license']['id']
LICENSE_URL = DATA['license']['url']
LICENSE_DESCRIPTION = DATA['license']['description']

DESCRIPTION = DATA['description']
DOTTY_DESCRIPTION = DATA['dottyDescription']

INFO = [(row['label'], row['value']) for row in DATA['info']]

# A font carries its build time in head.created and head.modified, which would make every build
# differ from the last and turn CI's "the committed fonts still match the sources" check into noise.
# A fixed date makes the build reproducible; SOURCE_DATE_EPOCH overrides it, as reproducible-builds
# specifies. 2026-01-01T00:00:00Z.
BUILD_EPOCH = int(os.environ.get('SOURCE_DATE_EPOCH') or 1767225600)


def info_pairs():
    """The information table with every empty value dropped. What the specimen page renders."""
    return [(label, value) for label, value in INFO if str(value).strip()]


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
