# Moon Uniform build: features -> UFO sources -> fonts (gftools) -> braille transport -> tests -> proofs
PY ?= $(shell test -x .venv/bin/python && echo .venv/bin/python || echo python3)
# gftools pins versions fontbakery cannot share, so it lives in an environment of its own, built from
# requirements-gftools.txt; its folder goes first on PATH, since gftools calls fontmake by name.
GFTOOLS_ENV ?= .venv-gftools

.PHONY: kit-pages all validate check-generated font-checks google-fonts build features ufos fonts transport test proof coverage specimen boustrophedon banner article social-card wanted site selection specimens try-page overflow clean

all: build test

# The one task entry point, and exactly what continuous integration runs. The fonts in fonts/ are
# committed, so a build that changes them means the sources and the binaries disagree: that is a
# failure, not a diff to accept. The generated text files are compared byte for byte; the fonts are
# compared table by table, because ttfautohint's instructions and brotli's compression differ
# between machines without the font differing. seo.py and repository_links.py run again at the
# end: make test ran them against the page table alone, and with a built site they also check the
# rendered head, the sitemap and robots.txt; site_assets.py checks the built site's asset versions;
# site_copy.py checks the built pages' copy: no dash as punctuation, one name per page (#83);
# specimen_text.py checks that each specimen's live text sets the glyphs of its drawing (#81);
# drawings.py that the two drawings that cannot be text are pictures with every size (#81).
# site_content.py that the pages show what docs/font-reference.md documents, and link every sheet (#94).
# history_content.py that the History page shows the numerals and languages the catalogue dates (#96).
# research_content.py that the Research page's excerpt, transport and citation match their files (#97).
# feature_notes.py that Short forms names the levels' tags and Browser check covers every set (#98).
# commit_addresses.py that new commits carry only the contact or a no-reply address (#112).
# workflow_proof.py that each dispatched proof run of Validate gets its own concurrency group (#122).
COMMITTED_FONTS := build/committed-fonts

validate:
	rm -rf $(COMMITTED_FONTS)
	mkdir -p build
	cp -R fonts $(COMMITTED_FONTS)
	$(MAKE) build
	$(MAKE) google-fonts
	$(MAKE) check-generated
	$(PY) tools/compare_fonts.py $(COMMITTED_FONTS) fonts
	rm -rf $(COMMITTED_FONTS)
	$(MAKE) test
	$(MAKE) font-checks
	$(MAKE) proof site
	$(PY) tests/seo.py
	$(PY) tests/repository_links.py
	$(PY) tests/site_assets.py
	$(PY) tests/site_copy.py
	$(PY) tests/specimen_text.py
	$(PY) tests/drawings.py
	$(PY) tests/site_content.py
	$(PY) tests/history_content.py
	$(PY) tests/research_content.py
	$(PY) tests/feature_notes.py
	$(PY) tests/commit_addresses.py
	$(PY) tests/workflow_proof.py
	$(MAKE) baseline-checks

# The UFO and designspace sources are written by make build (#85). A glyph added since the last
# commit is a new, untracked file, which git diff does not see, so git ls-files lists those.
GENERATED := sources/moon.fea docs/braille-transport-table.md googlefonts/ sources/*.ufo sources/*.designspace

check-generated:
	git diff --exit-code --stat -- $(GENERATED)
	@untracked="$$(git ls-files --others --exclude-standard -- $(GENERATED))"; \
		if [ -n "$$untracked" ]; then echo "$$untracked"; echo "generated files not tracked"; exit 1; fi

# opentype/monospace crashes on CFF fonts (fontbakery issue 4829: KeyError 'glyf'), and an ERROR
# fails the run; the TTFs cover the same check, so the OTF runs exclude it. ots takes one file per
# run: given several it checks the first and ignores the rest, or refuses outright, depending on
# the version. A loop is the only form that checks all. runs the checks on every CPU:
# the same results in less than half the time (#91).
# fontdata_namecheck asks an online service that rate-limits busy machines; the name is checked by
# hand before sending (docs/publishing.md, findings table).
UNIVERSAL := $(PY) -m fontbakery check-universal --no-progress --error-code-on FAIL --exclude-checkid=fontdata_namecheck
font-checks:
	$(PY) tools/google_fonts.py --stage build/google-fonts --check
	$(UNIVERSAL) fonts/ttf/MoonUniform-*.ttf
	$(UNIVERSAL) --exclude-checkid=opentype/monospace fonts/otf/MoonUniform-*.otf
	for font in fonts/otf/*.otf fonts/ttf/*.ttf fonts/webfonts/*.woff2; do \
		$(PY) -m ots "$$font" || exit 1; \
	done

# METADATA.pb for the Google Fonts request, from metadata.json and the TTFs (#54). font-checks
# stages it with the TTFs and the article and runs the googlefonts profile, excluding the findings
# docs/publishing.md records with their reasons.
google-fonts:
	$(PY) tools/google_fonts.py

# The article's images and the request's picture, drawn from fonts/ (#54); committed, like the
# banner, because rsvg-convert's output differs between machines.
article:
	$(PY) tools/article_images.py

# 'build' is the one-command build every font repository is expected to have. Python writes the
# UFO and designspace sources under sources/ (#85), and gftools builds fonts/ from them: the files in
# the repository are the files Google Fonts builds and receives, with no second build (#54).
build: features ufos fonts transport

features:
	$(PY) sources/gen_fea.py

ufos:
	$(PY) sources/build_moon.py

# fontTools stamps head.modified with the build time unless SOURCE_DATE_EPOCH is set; the fixed
# epoch of sources/metadata.py keeps a rebuild byte-identical (#54).
BUILD_EPOCH = $(shell $(PY) -c "import sys; sys.path.insert(0, 'sources'); import metadata; print(metadata.BUILD_EPOCH)")

fonts:
	SOURCE_DATE_EPOCH=$(BUILD_EPOCH) PATH="$(abspath $(GFTOOLS_ENV))/bin:$$PATH" gftools builder sources/config.yaml

transport:
	$(PY) sources/braille_transport.py

test:
	$(PY) tests/regression.py
	$(PY) tests/regression.py fonts/ttf/MoonUniform-Regular.ttf
	$(PY) tests/regression.py fonts/otf/MoonUniform-Bold.otf
	$(PY) tests/compare_1927.py
	$(PY) tests/layout.py
	$(PY) tests/braille_transport.py
	$(PY) tests/metadata.py
	$(PY) tests/ufo_sources.py
	$(PY) tests/outlines.py
	$(PY) tests/google_fonts.py
	$(PY) tests/wanted.py
	$(PY) tests/seo.py
	$(PY) tests/repository_links.py

coverage:
	$(PY) tests/coverage_fontvs.py

proof:
	$(PY) tools/proof.py

specimen:
	$(PY) tools/specimen.py

# The README illustration, drawn from the font's own outlines.
banner:
	$(PY) tools/banner.py

# The 1200x630 card a shared link shows, committed because it has to be fetchable before anyone
# has run a build. Rendered on a Mac (the drawn sheet uses the system font) from the webfonts.
social-card:
	npx --yes playwright@1.63.0 screenshot --viewport-size="1200,630" \
		"file://$(CURDIR)/design/social-card/social-card.html" $${TMPDIR:-/tmp}/moon-card.png
	magick $${TMPDIR:-/tmp}/moon-card.png -strip -quality 92 -sampling-factor 4:4:4 -interlace Plane site/social-card.jpg

# docs/materials.md owns the wanted list; this writes the README's copy of it. tests/wanted.py
# fails when the copy has fallen behind.
wanted:
	$(PY) tools/materials.py --write

boustrophedon:
	$(PY) tools/boustrophedon.py --features calt=0 --cells 33 --cell 22 --out build/boustrophedon-1927-page-42.svg tests/fixtures/moon_magazine_1927_p42.txt

# The published site. site/ holds the pages; the fonts and the figure are copied in, so the
# assembled tree is what is served and what is previewed locally (open build/site/index.html).
site: boustrophedon specimen
	rm -rf build/site
	mkdir -p build/site/fonts/webfonts build/site/fonts/otf
	cp site/favicon.svg site/favicon.ico site/apple-touch-icon.png site/social-card.jpg site/CNAME build/site/
	$(PY) tools/site_assets.py site build/site
	cp fonts/webfonts/*.woff2 build/site/fonts/webfonts/
	cp fonts/otf/*.otf build/site/fonts/otf/
	$(MAKE) kit-pages
	@echo "site assembled in build/site"

# The template pages (privacy, 404 and 410) come from Workbench's kit, vendored in tools/kit/ with
# its revision in tools/kit/SOURCE, built from site-source/site.json and product.json into
# build/kit and merged here; the kit's own placeholder home page and manifest are left out (owner D25 A, #121).

kit-pages:
	rm -rf build/kit
	node tools/kit/scripts/site.mjs build --source site-source --out build/kit --product product.json
	rm build/kit/index.html build/kit/.site-library.json
	cp -R build/kit/. build/site/

# A selection in the live tester never ends inside a Moon sign (#50). It drives a real browser, so
# it needs Node and Playwright with Chromium (WebKit too when Playwright has it), which the CI
# runner does not carry; it runs beside make validate rather than inside it.
selection: site
	node tests/selection.js build/site

# Each page shows its specimens as live text, and as drawings where the browser does not apply the
# rules (#81). A real browser again, so it runs beside make validate like selection.
specimens: site
	node tests/specimens.js build/site

# The Try it page sets every stylistic set with every level (#95). A real browser, so it
# runs beside make validate like selection.
try-page: site
	node tests/try_page.js build/site

# No page scrolls sideways on a phone, at 320, 375 and 390 px (#113). A real browser, so it runs
# beside make validate like selection.
overflow: site
	node tests/overflow.js build/site

# build/ is disposable output: proofs, sheets, the staged Google Fonts family and the site.
clean:
	rm -rf build sources/__pycache__ tests/__pycache__ tools/__pycache__ scripts/__pycache__

# The Workbench baseline's repository checks, unchanged copies under scripts/ (#44).
.PHONY: baseline-checks
baseline-checks:
	python3 scripts/text_check.py .
	python3 scripts/text_width_check.py site
	python3 scripts/issue_links.py . --repo martonpaulo/moon-uniform
	python3 scripts/dry_check.py
	python3 scripts/sleep_guard.py .
	python3 scripts/shortcut_check.py .
