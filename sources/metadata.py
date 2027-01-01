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
STYLES = tuple(DATA['styles'])
FORMATS = tuple(DATA['formats'])
FEATURES = tuple(DATA['features'])
SCRIPTS = tuple(DATA['scripts'])
LANGUAGES = tuple(DATA['languages'])
SAMPLE_TEXT = DATA['sampleText']
STATUS = DATA['status']
RELEASED = DATA['released']

AUTHOR = DATA['author']
EMAIL = DATA['email']  # the authorship records and the commits; a published record does not change
SITE_EMAIL = DATA['siteEmail']  # what the site, the README and product.json print (martonpaulo/workbench#3136)
AUTHOR_SITE = DATA['authorSite']
FOUNDRY = DATA['foundry']
CREDITS = tuple(DATA['credits'])
FUNDING = DATA['funding']

COPYRIGHT_YEAR = DATA['copyrightYear']
# Google Fonts' form: the authors listed in AUTHORS.txt, and the repository (#54).
COPYRIGHT_HOLDER = DATA['copyrightHolder']
LICENSE_ID = DATA['license']
LICENSE_NAME = DATA['licenseName']
LICENSE_URL = DATA['licenseUrl']
LICENSE_DESCRIPTION = DATA['licenseDescription']
TRADEMARK = DATA['trademark']

# OS/2 achVendID, four characters; the owner is registering it with Microsoft (2026-12-02, #54).
VENDOR_ID = DATA['vendorId']
VENDOR_URL = DATA['vendorUrl']
REPOSITORY = DATA['repository']
SITE_URL = DATA['siteUrl']          # where the specimen site is published, with a trailing slash
DOWNLOAD_URL = DATA['downloadUrl']
# METADATA.pb's date_added for the Google Fonts request (#54); Google Fonts sets its own when it adds the family.
GOOGLE_FONTS_DATE_ADDED = DATA['googleFontsDateAdded']

DESCRIPTION = DATA['description']

COPYRIGHT = f'Copyright {COPYRIGHT_YEAR} {COPYRIGHT_HOLDER} ({REPOSITORY})'

# A font carries its build time in head.created and head.modified, which would make every build
# differ from the last and turn CI's "the committed fonts still match the sources" check into noise.
# A fixed date makes the build reproducible; SOURCE_DATE_EPOCH overrides it, as reproducible-builds
# specifies. 2026-01-01T00:00:00Z.
BUILD_EPOCH = int(os.environ.get('SOURCE_DATE_EPOCH') or 1767225600)

# Two facts about the code host rather than about the project, so metadata.json cannot hold them:
# whether a stranger can read the repository, and the address of its latest release. The Pages
# workflow asks GitHub for both with its own token and passes them in the environment, and the site
# is built with the answer written into its links. A local build has no token and no network to
# ask, so it takes the safe answer — private, no release — and every address into the repository is
# held back: the wrong way to be wrong here is to send a reader to a page that is not there.
# The published site reflects a change on its next deploy. A finished Release run starts one; a
# change of visibility has no event, so it waits for the next push or a manual run of the workflow.
REPOSITORY_PUBLIC = os.environ.get('REPOSITORY_VISIBILITY') == 'public'
LATEST_RELEASE_URL = os.environ.get('LATEST_RELEASE_URL', '')


def psname(style, family=FAMILY):
    """PostScript name: the family without spaces, a hyphen, the style."""
    return f"{family.replace(' ', '')}-{style}"


def name_table(style, family=FAMILY, description=DESCRIPTION):
    """The name records shared by every binary. RIBBI style linking is applied by the caller.

    A field left empty in metadata.json is left out of the table rather than written as an empty
    string: a font manager showing a blank designer URL is worse than one showing none, and the
    specimen site's specification table already works this way. name ID 12 is the one such field
    today; trademark, if it is ever filled, joins the same rule.
    """
    names = {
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
    # name ID 12, the designer's own address, as distinct from name ID 11, which is where the font
    # is made and published. They differ here: the work is published from a GitHub account and the
    # person who did it has a site of their own.
    if AUTHOR_SITE:
        names['designerURL'] = AUTHOR_SITE
    return names
