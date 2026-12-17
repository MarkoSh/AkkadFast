"""Akkadian (Old Babylonian) in normalized transcription (šarrum, iparras, rabûm) ->
syllabic spelling, cuneiform (OGSL), Russian reading with stress, and a string for the TTS voice."""
import json, os, re, unicodedata
SL = json.load(open(os.path.join(os.path.dirname(__file__), 'ogsl/ogsl-sl.json')))['signs']
INDEX = {}
for name, s in SL.items():
    if isinstance(s, dict) and s.get('utf8'):
        for v in s.get('values', []): INDEX.setdefault(v, name)

def sign(v):
    """cuneiform of one sign value written with OGSL subscripts, or None"""
    v = v.replace('ḫ', 'h').replace('ĝ', 'ŋ')
    name = 'PI' if v in ('wa', 'we', 'wi', 'wu') else INDEX.get(v) or INDEX.get(v.lower())
    if not name and v.isupper(): name = v
    return SL.get(name, {}).get('utf8') if name else None

def sumero(word):
    """logographic spelling given as sign values: '{d}amar-utu' -> signs"""
    out = ''
    for p in re.split(r'[-{}.]+', word):
        if not p: continue
        u = sign(p)
        if not u: raise ValueError(f'no sign for {p!r} in {word!r}')
        out += u
    return out

VOWELS = 'aeiuāēīūâêîû'
SHORT = str.maketrans('āēīūâêîû', 'aeiuaeiu')
# a syllable -> preferred Old Babylonian sign values (first one that exists wins)
SPECIAL = {'qa': ['qa'], 'qe': ['qi₂'], 'qi': ['qi₂'], 'qu': ['qu₂'], 'ṣa': ['za'], 'ṣe': ['ze₂', 'zi'], 'ṣi': ['zi'], 'ṣu': ['zu'],
           'ṭa': ['da'], 'ṭe': ['de₄', 'ne'], 'ṭi': ['di'], 'ṭu': ['tu'], 'pe': ['pe', 'pi'], 'pi': ['pi'],
           'ya': ['ia'], 'yu': ['iu', 'ia']}
# the closing consonant of a VC sign does not distinguish voicing or emphasis
CODA = {'p': 'b', 'k': 'g', 'q': 'g', 't': 'd', 'ṭ': 'd', 's': 'z', 'ṣ': 'z'}

def values(syl):
    """syllable (CV, VC, V) -> OGSL value(s) as a list of signs"""
    if syl in SPECIAL:
        for v in SPECIAL[syl]:
            if sign(v): return [v]
    if len(syl) == 2 and syl[0] in VOWELS:                       # VC
        v, c = syl
        for cand in (v + CODA.get(c, c), v + c, ('i' if v == 'e' else v) + CODA.get(c, c)):
            if sign(cand): return [cand]
        return [v] + values(c + v)
    if sign(syl): return [syl]
    if len(syl) == 2:
        c, v = syl
        for cand in ((c + 'i') if v == 'e' else syl, {'p': 'b', 'q': 'k', 'ṭ': 't', 'ṣ': 's'}.get(c, c) + v):
            if sign(cand): return [cand]
    raise ValueError(f'no sign for syllable {syl!r}')

def split(word):
    """word -> syllabic signs as an Old Babylonian scribe would cut it: CV, VC, V (CVC = CV-VC)"""
    w = word.lower().replace('ʾ', '').replace("'", '')
    out, i, n = [], 0, len(w)
    isv = lambda k: k < n and w[k] in VOWELS
    while i < n:
        if not isv(i):                                           # consonant
            if isv(i + 1):
                v = w[i + 1]
                out.append(w[i] + v.translate(SHORT))
                if v in 'âêîû': out.append(v.translate(SHORT))   # contracted vowel: written twice
                i += 2
                if i < n and not isv(i) and not isv(i + 1):      # closed syllable
                    out.append(v.translate(SHORT) + w[i]); i += 1
            else:                                                # lone consonant
                out.append((out[-1][-1] if out else 'i') + w[i]); i += 1
        else:
            v = w[i].translate(SHORT)
            if i + 1 < n and not isv(i + 1) and not isv(i + 2): out.append(v + w[i + 1]); i += 2
            else:
                out.append(v); i += 1
    return out

def spelled(text):
    """'ana šarrim' -> (transliteration 'a-na šar-ri-im' style, cuneiform)"""
    tr, cun = [], []
    for word in re.findall(r'[^\s,.!?…—«»“”]+', text):
        if word.isdigit():
            d = int(word); t, o = divmod(d, 10)
            cun.append((sign(f'{t}(u)') if t else '') + (sign(f'{o}(diš)') if o else '')); tr.append(word); continue
        vals = [v for part in word.split('-') for s in split(part) for v in values(s)]
        tr.append('-'.join(vals)); cun.append(''.join(sign(v) for v in vals))
    return ' '.join(tr), ' '.join(cun)

def stress_index(word):
    """conventional stress (Huehnergard): a final â; else the last non-final heavy syllable; else the first.
    Returns the position of the stressed vowel in the word."""
    w = word.lower()
    pos = [i for i, c in enumerate(w) if c in VOWELS]
    if not pos: return None
    if w[pos[-1]] in 'âêîû': return pos[-1]
    for k in range(len(pos) - 2, -1, -1):
        i = pos[k]
        if w[i] not in 'aeiu' or pos[k + 1] - i > 2: return i
    return pos[0]

CYR = {'a': 'а', 'b': 'б', 'd': 'д', 'e': 'э', 'g': 'г', 'ḫ': 'х', 'i': 'и', 'k': 'к', 'l': 'л', 'm': 'м', 'n': 'н', 'p': 'п',
       'q': 'къ', 'r': 'р', 's': 'с', 'ṣ': 'ць', 'š': 'ш', 't': 'т', 'ṭ': 'ть', 'u': 'у', 'w': 'ў', 'y': 'й', 'z': 'з', 'ʾ': 'ъ'}
def cyr(text):
    def one(m):
        w = m.group().lower(); s = stress_index(w) if sum(c in VOWELS for c in w) > 1 else None
        out = ''
        for i, c in enumerate(w):
            b = CYR.get(c.translate(SHORT), c)
            if c in 'āēīū': b += ':'
            if c in 'âêîû': b += '::'
            if i == s: b = b[0] + '\u0301' + b[1:]
            out += b
        return out
    return re.sub(r'[a-zāēīūâêîûšḫṣṭʾ]+', one, text, flags=re.I)

# Arabic spelling for the voice: q, ṣ, ṭ, ḫ, š and vowel length are native. Arabic has no e, p, g: e is written with kasra (as i),
# p as ب, g as ك (the Iraqi spelling of Gilgamesh). Do not use Persian پ گ: the voices cannot say them and drop them silently
AR = {'b': 'ب', 'd': 'د', 'g': 'ك', 'ḫ': 'خ', 'k': 'ك', 'l': 'ل', 'm': 'م', 'n': 'ن', 'p': 'ب', 'q': 'ق', 'r': 'ر', 's': 'س', 'ṣ': 'ص',
      'š': 'ش', 't': 'ت', 'ṭ': 'ط', 'w': 'و', 'y': 'ي', 'z': 'ز'}
HARAKA = {'a': '\u064e', 'e': '\u0650', 'i': '\u0650', 'u': '\u064f'}
LENGTH = {'a': 'ا', 'e': 'ي', 'i': 'ي', 'u': 'و'}
SUKUN, SHADDA = '\u0652', '\u0651'

def arabic_word(w):
    out, i = '', 0
    while i < len(w):
        c = w[i]
        if c in VOWELS:
            v, long = c.translate(SHORT), c not in 'aeiu'
            if i == 0 or w[i - 1] in VOWELS:                      # a vowel without a consonant sits on a hamza
                if v == 'a' and long: out += 'آ'
                else: out += ('إ' if v in 'ei' else 'أ') + HARAKA[v] + (LENGTH[v] if long else '')
            else:
                out += HARAKA[v] + (LENGTH[v] if long else '')
            i += 1
        else:
            out += AR.get(c, '')
            if i + 1 < len(w) and w[i + 1] == c: out += SHADDA; i += 1
            if i + 1 >= len(w) or w[i + 1] not in VOWELS: out += SUKUN
            i += 1
    return out

def tts(text):
    """what the Arabic voice is given"""
    t = text.lower().replace('ʾ', '').replace("'", '').replace('-', ' ')
    return ' '.join(filter(None, (arabic_word(w) for w in t.split())))

if __name__ == '__main__':
    for w in ['šarrum', 'awīlum', 'iparras', 'rabûm', 'ṭupšarrum', 'qibīma', 'Šamaš u Marduk liballiṭūka']:
        print(w, spelled(w), cyr(w), tts(w))
    assert split('šarrum') == ['ša', 'ar', 'ru', 'um'] and split('ilū') == ['i', 'lu']
    n = lambda x: unicodedata.normalize('NFC', x)
    assert n(tts('šarrum')) == n('\u0634\u064e\u0631\u0651\u064f\u0645\u0652')
    assert cyr('iparras').startswith('ипа́р') and cyr('rabûm').count('\u0301') == 1
