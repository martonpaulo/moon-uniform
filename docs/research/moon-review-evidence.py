#!/usr/bin/env python3
"""Read-only Moon Uniform review probes. Run from any directory; JSON goes to stdout.

Dependencies: fonttools==4.64.0, uharfbuzz==0.56.1, skia-pathops==0.9.2,
brotli==1.2.0, pypdf==6.17.0. No font is rebuilt or edited.
This is an evidence collector, not the project's regression suite.
"""
import collections
import hashlib
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unicodedata

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'font'))
import build_moon as bm
import build_dotty as bd
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import RecordingPen
from pypdf import PdfReader

FONT = ROOT / 'font/MoonUniform-Regular.otf'
font = TTFont(FONT)
hbfont = hb.Font(hb.Face(FONT.read_bytes()))
OFF = {'liga': False, 'clig': False, 'calt': False}


def shape(text, lang='en', features=None, direction=None):
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    buf.language = lang
    if direction:
        buf.direction = direction
    hb.shape(hbfont, buf, features or {})
    return [(font.getGlyphName(i.codepoint), p.x_advance)
            for i, p in zip(buf.glyph_infos, buf.glyph_positions)]


def record(glyph_set, name):
    pen = RecordingPen()
    glyph_set[name].draw(pen)
    return repr(pen.value)


def main():
    out = {'scope': 'Moon Uniform review, 2026-09-05',
           'head': subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip(),
           'font_sha256': hashlib.sha256(FONT.read_bytes()).hexdigest(),
           'harfbuzz_binding_version': hb.__version__,
           'harfbuzz_engine_version': hb.version_string()}
    out['punctuation'] = {t: shape(t) for t in [';', ',', '·', '?', '50%', '$5', '5p', '#5', '1/2', '/2', '1,000', '£5.67']}
    out['invisible'] = {t: shape(t, 'pt') for t in ['a^b', 'a~b', 'a`b', 'a\u0301b', 'a\u0323b', 'a\u200db']}
    out['languages'] = {l: shape('do it come', l) for l in ['en', 'pt', 'it', 'id', 'pl', 'cs', 'tr', 'vi', 'fi', 'sv']}
    out['cross_script'] = {t: {'lang': l, 'default': shape(t, l), 'uncontracted': shape(t, l, OFF)}
                           for t, l in [('اب', 'ar'), ('λικε', 'el'), ('do domu', 'pl')]}
    out['normalization'] = {s: {n: shape(unicodedata.normalize(n, s)) for n in ['NFC', 'NFD']}
                            for s in ['ã', 'ä', 'å', 'İ', 'ỏ', 'ṣ', 'é']}
    out['vietnamese_tones'] = shape('ma má mà mả mã mạ', 'vi')
    out['boundaries'] = {t: shape(t) for t in ['aboutæ', 'æabout', 'about1', '1about', 'aboutå', 'abouté', 'éabout', 'knowledge', 'littleness']}
    out['stylistics'] = {tag: {t: shape(t, features={tag: True}) for t in ['A', '1', 'about', 'could', 'H', '8', 'knowing']}
                         for tag in ['ss05', 'ss06']}
    out['arabic_direction'] = {d: shape('اب', 'ar', OFF, d) for d in ['rtl', 'ltr']}
    out['metrics'] = {'nothing': font['hmtx']['nothing'], 'glyphs': len(font.getGlyphOrder()), 'codepoints': len(font.getBestCmap())}
    paths = {n: (p, a) for n, p, a in bm.all_paths(*bm.WEIGHTS['Bold'][:2])}
    names = ['moon' + c for c in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'] + ['moonCH', 'moonWH', 'moonThe', 'moonNumSign', 'moonComma', 'moonFullStop', 'moonColon', 'moonApostrophe', 'moonPlus', 'moonEquals', 'moonHyphen']
    for grid, threshold in [(3, .2), (5, .18)]:
        groups = collections.defaultdict(list)
        for n in names:
            pattern = ''.join('1' if v else '0' for row in bd.sample(paths[n][0], grid, threshold=threshold) for v in row)
            groups[pattern].append(n)
        alphabet_patterns = {''.join('1' if v else '0' for row in bd.sample(paths['moon' + c][0], grid, threshold=threshold) for v in row) for c in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'}
        out[f'grid{grid}'] = {'collisions': {k: v for k, v in groups.items() if len(v) > 1}, 'unique_letters': len(alphabet_patterns)}
    dotty = TTFont(ROOT / 'font/MoonUniformDotty-Regular.otf')
    groups = collections.defaultdict(list)
    for n in list(bm.G) + list(bm.DOTTED):
        groups[record(dotty.getGlyphSet(), n)].append(n)
    out['dotty_exact_outline_collisions'] = [v for v in groups.values() if len(v) > 1]
    out['braille_transport'] = {t: bd.text_to_braille(t) for t in ['B', 'L', 'E', 'F', 'U', '.', '-', 'cat', 'cat😀', 'a\nb', 'a b']}
    out['boustrophedon_compound'] = {'input': 'XYZ about', 'line_width_cells': 3,
        'line_2_shaped': shape('about'), 'component_order_left_to_right': bm.COMPOSITES['about'],
        'required_component_order_left_to_right_on_rtl_line': list(reversed(bm.COMPOSITES['about'])),
        'reason': 'Reversing the one-item glyph list cannot reverse the two cells baked inside that glyph.'}
    out['specimen_pages'] = {}
    for i in (1, 2, 3):
        page = PdfReader(ROOT / f'_renders/specimen_tactile_p{i}.pdf').pages[0]
        out['specimen_pages'][str(i)] = {'mediabox': [float(x) for x in page.mediabox], 'labels_present': page.extract_text()}
    out['binaries'] = {}
    with tempfile.TemporaryDirectory(prefix='moon-review-') as tmp:
        for p in sorted((ROOT / 'font').glob('MoonUniform*.*')):
            if p.suffix not in ['.otf', '.ttf', '.woff2']:
                continue
            f = TTFont(p)
            target = p
            if p.suffix == '.woff2':
                f.flavor = None
                target = Path(tmp) / (p.stem + '-decoded.otf')
                f.save(target)
            result = subprocess.run([sys.executable, str(ROOT / 'font/tests/regression.py'), str(target)], capture_output=True, text=True)
            out['binaries'][p.name] = {'sha256': hashlib.sha256(p.read_bytes()).hexdigest(),
                'version': f['name'].getDebugName(5), 'codepoints': len(f.getBestCmap()),
                'semicolon': f.getBestCmap().get(59), 'nothing': f['hmtx']['nothing'],
                'regression_exit': result.returncode, 'regression_output': result.stdout.strip()}
    result = subprocess.run([sys.executable, str(ROOT / 'font/tests/compare_1927.py')], capture_output=True, text=True)
    out['historical_regression'] = {'exit': result.returncode, 'output': result.stdout.strip()}
    print(json.dumps(out, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
