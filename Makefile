# Moon Uniform build: features -> fonts -> dotty variant -> tests -> proofs
PY ?= $(shell test -x .venv/bin/python && echo .venv/bin/python || echo python3)

.PHONY: all build features fonts dotty test proof coverage specimen boustrophedon banner social-card wanted site clean

all: build test

# 'build' is the one-command build every font repository is expected to have
build: features fonts dotty

features:
	$(PY) sources/gen_fea.py

fonts:
	$(PY) sources/build_moon.py

dotty:
	$(PY) sources/build_dotty.py

test:
	$(PY) tests/regression.py
	$(PY) tests/regression.py fonts/ttf/MoonUniform-Regular.ttf
	$(PY) tests/regression.py fonts/otf/MoonUniform-Bold.otf
	$(PY) tests/regression.py fonts/otf/MoonUniformDotty-Regular.otf
	$(PY) tests/compare_1927.py
	$(PY) tests/layout.py
	$(PY) tests/dot_matrix.py
	$(PY) tests/metadata.py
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
	magick $${TMPDIR:-/tmp}/moon-card.png -strip -quality 92 -sampling-factor 4:4:4 -interlace Plane web/social-card.jpg

# docs/materials.md owns the wanted list; this writes the README's copy of it. tests/wanted.py
# fails when the copy has fallen behind.
wanted:
	$(PY) tools/materials.py --write

boustrophedon:
	$(PY) tools/boustrophedon.py --features calt=0 --cells 33 --cell 22 --out build/boustrophedon-1927-page-42.svg tests/fixtures/moon_magazine_1927_p42.txt

# The published site. web/ holds the pages; the fonts and the figure are copied in, so the
# assembled tree is what is served and what is previewed locally (open build/site/index.html).
site: boustrophedon
	rm -rf build/site
	mkdir -p build/site/fonts/webfonts build/site/fonts/otf
	cp web/favicon.svg web/favicon.ico web/apple-touch-icon.png web/social-card.jpg web/CNAME build/site/
	$(PY) tools/site_assets.py web build/site
	cp fonts/webfonts/*.woff2 build/site/fonts/webfonts/
	cp fonts/otf/*.otf build/site/fonts/otf/
	@echo "site assembled in build/site"

clean:
	rm -rf sources/__pycache__ tests/__pycache__ tools/__pycache__ build/site
