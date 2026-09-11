# Contributing to Moon Uniform

Everything is generated from three small files; edit them, rebuild, and run the tests.

## Add or change a contraction

1. `sources/tables.py`
   - one-letter word sign: add to `WORDSIGNS` (`'word': 'moonX'`);
   - multi-letter abbreviation: add to `ABBREVS` (`'necessary': 'nec'`) — the composite glyph is generated;
   - suffix: add to `SUFFIXES` (`'ing': 'g'`) and put it in the 1927 group or the RNIB group in `sources/gen_fea.py`
     (`SUFFIXES_1927` / `SUFFIXES_RNIB`).
2. Regenerate and rebuild: `make build`.
3. Add a case with its expected glyph sequence to `tests/regression.py`, then run
   `python3 tests/regression.py` and `python3 tests/compare_1927.py` (the 1927 page must stay at 0 mismatches).
4. Record the source of the new sign in `docs/catalogue.md` (section 5) — nothing goes into the font
   without a source; extensions that are not attested must be labelled as such.

## Add a glyph

Draw it in `sources/build_moon.py` with the primitives (`seg`, `poly`, `arc`, `ring`, `dot`, `disc`) inside the
700×700 body (x 150–850, y 0–700). Map it with `@glyph('name', 'chars')`, or add it to `COMPOSITES` in the same file, or to `PROPOSED`
in `sources/tables.py`. Run `make proof` and look at `build/proof-features.png`.

## Add a language

- Latin language without English contractions: add its OpenType tag to the `exclude_dflt` lists in `sources/gen_fea.py`
  and declare it in the `languagesystem` list.
- Language-specific spelling (like Swedish `:A`): add a `locl` lookup in `sources/gen_fea.py` and the composite in `sources/build_moon.py`.
- Other script: add a mapping dict to `sources/tables.py` (see `GREEK`), mark the attested letters in the `*_ATTESTED`
  set, and wire it in `build_cmap()`.

## Checks before a pull request

```bash
make build
make test
fontbakery check-opentype fonts/ttf/*.ttf && python3 -m ots fonts/otf/MoonUniform-Regular.otf
```

Code, comments and documentation in this folder are in English.
