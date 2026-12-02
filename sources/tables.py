"""Data tables for the Moon Uniform font (see ../docs/catalogue.md for the sources).

Grade 2 contractions follow the RNIB "Moon Alphabet" sheet; the other-script mappings follow
Michael Everson's N4128 (2011), page 3, and William Moon's 1877 "Specimens" sheet.
"""

# The OpenType script each non-Latin sample language is shaped under; every other language is
# Latin. The feature file registers its non-Latin language systems from the same table.
LANGUAGE_SCRIPTS = {'el': 'Grek', 'ru': 'Cyrl', 'hy': 'Armn', 'ar': 'Arab'}

# glyph name of each Latin letter
L = {c: 'moon' + c.upper() for c in 'abcdefghijklmnopqrstuvwxyz'}


def letters(word):
    """Glyph sequence of a word with the th/ch/wh digraphs already applied (as the DIGRAPHS lookup does)."""
    out = []
    i = 0
    while i < len(word):
        two = word[i:i + 2]
        if two == 'th': out.append('moonThe'); i += 2
        elif two == 'ch': out.append('moonCH'); i += 2
        elif two == 'wh': out.append('moonWH'); i += 2
        else: out.append(L[word[i]]); i += 1
    return out


# One-letter word signs (23, RNIB sheet): word -> glyph of the sign
WORDSIGNS = {
    'but': 'moonB', 'can': 'moonC', 'do': 'moonD', 'every': 'moonE', 'from': 'moonF', 'go': 'moonG',
    'have': 'moonH', 'just': 'moonJ', 'know': 'moonK', 'like': 'moonL', 'more': 'moonM', 'not': 'moonN',
    'people': 'moonP', 'quite': 'moonQ', 'rather': 'moonR', 'some': 'moonS', 'that': 'moonT',
    'the': 'moonThe', 'very': 'moonV', 'was': 'moonW', 'it': 'moonX', 'you': 'moonY',
    'which': 'moonWH', 'child': 'moonCH',
}

# Multi-letter abbreviations (12, RNIB sheet): word -> letters actually written
ABBREVS = {
    'about': 'ab', 'after': 'af', 'again': 'ag', 'could': 'cd', 'good': 'gd', 'necessary': 'nec',
    'little': 'll', 'letter': 'lr', 'said': 'sd', 'should': 'shd', 'would': 'wd', 'your': 'yr',
}

# Suffixes (8, RNIB sheet): ending -> letter written after the abbreviation sign
SUFFIXES = {'ing': 'g', 'ment': 't', 'tion': 'n', 'ness': 's', 'ound': 'd', 'ence': 'e', 'ful': 'l', 'ity': 'y'}

# word sign + suffix => sign + hyphen + suffix (Everson: K-:G knowing, L-:S likeness); 'the' excluded (Þ:G thing)
COMPOUNDABLE = [w for w in WORDSIGNS if w != 'the']

# Word sign + hyphen + the rest of the word spelled out. Everson N4128R p. 2 shows K-LEDGE for
# "knowledge" alongside K-:G for "knowing", so the pattern is attested but it is not a licence to
# contract every word that happens to start with a word-sign word: each entry needs its own source.
# word -> (word sign to use, the letters written after the hyphen)
SPELLED_COMPOUNDS = {
    'knowledge': ('know', 'ledge'),     # Everson N4128R p. 2
}

# ---------------------------------------------------------------- other scripts
# value = Moon glyph; *_ATTESTED = letters printed in red in Everson's chart (the rest is conjectured by shape)
GREEK = {
    'Α': 'moonA', 'Β': 'moonB', 'Γ': 'moonG', 'Δ': 'moonD', 'Ε': 'moonE', 'Ζ': 'moonZ', 'Η': 'moonEstroke',
    'Θ': 'moonThe', 'Ι': 'moonI', 'Κ': 'moonK', 'Λ': 'moonL', 'Μ': 'moonM', 'Ν': 'moonN', 'Ξ': 'moonX',
    'Ο': 'moonH', 'Π': 'moonP', 'Ρ': 'moonR', 'Σ': 'moonS', 'Τ': 'moonT', 'Υ': 'moonU', 'Φ': 'moonF',
    'Χ': 'moonC', 'Ψ': 'moonY', 'Ω': 'moonO',
}
GREEK_ATTESTED = set('ΑΓΕΗΛΝΟΡΣΧ')
GREEK_LOWER = {'α': 'Α', 'β': 'Β', 'γ': 'Γ', 'δ': 'Δ', 'ε': 'Ε', 'ζ': 'Ζ', 'η': 'Η', 'θ': 'Θ', 'ι': 'Ι', 'κ': 'Κ',
               'λ': 'Λ', 'μ': 'Μ', 'ν': 'Ν', 'ξ': 'Ξ', 'ο': 'Ο', 'π': 'Π', 'ρ': 'Ρ', 'σ': 'Σ', 'ς': 'Σ', 'τ': 'Τ',
               'υ': 'Υ', 'φ': 'Φ', 'χ': 'Χ', 'ψ': 'Ψ', 'ω': 'Ω'}

CYRILLIC = {
    'А': 'moonA', 'Б': 'moonB', 'В': 'moonG', 'Г': 'moonE', 'Д': 'moonD', 'Е': 'moonL', 'Ж': 'moonN', 'З': 'moonZ',
    'И': 'moonI', 'Й': 'moonAstroke', 'К': 'moonK', 'Л': 'moonJ', 'М': 'moonM', 'Н': 'moonThe', 'О': 'moonO',
    'П': 'moonT', 'Р': 'moonR', 'С': 'moonC', 'Т': 'moonW', 'У': 'moonS', 'Ф': 'moonF', 'Х': 'moonX', 'Ц': 'moonU',
    'Ч': 'moonUstroke', 'Ш': 'moonWH', 'Щ': 'moonWstroke', 'Ъ': 'moonP', 'Ы': 'moonAnd', 'Ь': 'moonQ',
    'Э': 'moonY', 'Ю': 'moonH', 'Я': 'moonV', 'Ё': 'moonL',
    'І': 'moonI',   # pre-reform decimal i (1877 specimen)
}
CYRILLIC_ATTESTED = set('АБЕИЙНОСТУХЦЧШЩЪ')

ARMENIAN = {  # only the letters attested in the 1877 specimen (HAYR MER OR ERKIN ES) + Օ (conjectured)
    'Ա': 'moonT', 'Ե': 'moonS', 'Ի': 'moonI', 'Կ': 'moonAstroke', 'Հ': 'moonK', 'Մ': 'moonV', 'Յ': 'moonJ',
    'Ն': 'moonN', 'Ո': 'moonW', 'Ս': 'moonU', 'Ր': 'moonF', 'Օ': 'moonO',
}
ARMENIAN_ATTESTED = set('ԱԵԻԿՀՄՅՆՈՍՐ')

ARABIC = {  # Everson's alif..ya order; غ and ي share the Q glyph in the original
    'ا': 'moonI', 'ب': 'moonT', 'ت': 'moonS', 'ث': 'moonR', 'ج': 'moonC', 'ح': 'moonD', 'خ': 'moonW', 'د': 'moonE',
    'ذ': 'moonM', 'ر': 'moonL', 'ز': 'moonY', 'س': 'moonA', 'ش': 'moonV', 'ص': 'moonK', 'ض': 'moonX', 'ط': 'moonB',
    'ظ': 'moonG', 'ع': 'moonP', 'غ': 'moonQ', 'ف': 'moonN', 'ق': 'moonZ', 'ك': 'moonAnd', 'ل': 'moonJ', 'م': 'moonF',
    'ن': 'moonU', 'ه': 'moonH', 'و': 'moonO', 'ي': 'moonQ',
    # Hamza forms. Everson's plate has no sign for the hamza; the three alif carriers and the bare hamza
    # follow their carrier, as ؤ and ئ already do. Conjecture, so none of them enters ARABIC_ATTESTED.
    'أ': 'moonI', 'إ': 'moonI', 'آ': 'moonI', 'ء': 'moonI', 'ة': 'moonH', 'ى': 'moonQ',
}
ARABIC_ATTESTED = set('ابتدذسفقكلمنوي')

# Everson's proposed block (U+1BEA0..), used as the "layer 2" of the cmap
PROPOSED = {
    0x1BEA0: 'moonA', 0x1BEA1: 'moonB', 0x1BEA2: 'moonC', 0x1BEA3: 'moonD', 0x1BEA4: 'moonE', 0x1BEA5: 'moonF',
    0x1BEA6: 'moonG', 0x1BEA7: 'moonH', 0x1BEA8: 'moonI', 0x1BEA9: 'moonJ', 0x1BEAA: 'moonK', 0x1BEAB: 'moonL',
    0x1BEAC: 'moonM', 0x1BEAD: 'moonN', 0x1BEAE: 'moonO', 0x1BEAF: 'moonP', 0x1BEB0: 'moonQ', 0x1BEB1: 'moonR',
    0x1BEB2: 'moonS', 0x1BEB3: 'moonT', 0x1BEB4: 'moonU', 0x1BEB5: 'moonV', 0x1BEB6: 'moonW', 0x1BEB7: 'moonX',
    0x1BEB8: 'moonY', 0x1BEB9: 'moonZ', 0x1BEBA: 'moonAnd', 0x1BEBB: 'moonThe', 0x1BEBC: 'moonNumSign',
    0x1BEBD: 'moonComma', 0x1BEBE: 'moonFullStop', 0x1BEBF: 'moonApostrophe', 0x1BEC0: 'moonColon',
    0x1BEC1: 'moonParenLeft', 0x1BEC2: 'moonParenRight', 0x1BEC3: 'moonExclam', 0x1BEC4: 'moonQuestion',
    0x1BEC5: 'moonVerse', 0x1BEC6: 'moonHyphen', 0x1BEC7: 'moonCH', 0x1BEC8: 'moonWH', 0x1BEC9: 'moonAstroke',
    0x1BECA: 'moonEstroke', 0x1BECB: 'moonQturned', 0x1BECC: 'moonUstroke', 0x1BECD: 'moonWstroke',
    0x1BED2: 'two.old', 0x1BED3: 'three.old', 0x1BED4: 'four.old', 0x1BED5: 'five.old', 0x1BED6: 'six.old',
    0x1BED7: 'seven.old', 0x1BED8: 'eight.old', 0x1BED9: 'nine.old',
    0x1BEE0: 'zero.sm', 0x1BEE1: 'one.sm', 0x1BEE2: 'two.sm', 0x1BEE3: 'three.sm', 0x1BEE4: 'four.sm',
    0x1BEE5: 'five.sm', 0x1BEE6: 'six.sm', 0x1BEE7: 'seven.sm', 0x1BEE8: 'eight.sm', 0x1BEE9: 'nine.sm',
    0x1BEEA: 'moonQuotation', 0x1BEEB: 'moonPlus', 0x1BEEC: 'moonMiddleDot', 0x1BEED: 'moonSolidus',
    0x1BEEE: 'moonEquals',
    0x1BEF0: 'moonA.dot', 0x1BEF1: 'moonE.dot', 0x1BEF2: 'moonG.dot', 0x1BEF3: 'moonK.dot', 0x1BEF4: 'moonL.dot',
    0x1BEF5: 'moonM.dot', 0x1BEF6: 'moonN.dot', 0x1BEF7: 'moonP.dot', 0x1BEF8: 'moonS.dot', 0x1BEF9: 'moonAnd.dot',
    0x1BEFC: 'moonGuideTopLeft', 0x1BEFD: 'moonGuideBottomLeft', 0x1BEFE: 'moonGuideTopRight',
    0x1BEFF: 'moonGuideBottomRight',
}
