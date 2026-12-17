"""Generate AkkadFast data.js from content.py: syllabic spelling, cuneiform, Russian reading, audio map (see akk.py)."""
import json, re, sys
import content as C
import akk
from akk import sign as sign_of, sumero
SIGNS, INDEX = akk.SL, akk.INDEX

AUDIO = {'m': {}, 'f': {}}           # key -> text for the TTS voice
NARR = 'm'

def cun(tr): return akk.spelled(tr)[1]
def cyr(tr): return akk.cyr(tr)
def reading(tr): return akk.tts(tr)
def item(tr, voice=NARR, sg='', **kw):
    """standard item: th = cuneiform, lat = normalized Akkadian (what is said), tl = sign-by-sign spelling; audio keyed by both.
    sg = a logographic spelling given as sign values, used instead of the syllabic one"""
    tl, th = akk.spelled(tr)
    if sg: th, tl = sumero(sg), sg
    audio(th, tr, voice); audio(tr, tr, voice)
    d = {'th': th, 'lat': tr, 'tl': tl, 'cyr': cyr(tr), 'say': tr, 'np': 1}
    d.update(kw)
    return d
def logo(sg, rd, **kw):
    """a sign (or signs) read as an Akkadian word"""
    th = sumero(sg); audio(th, rd); audio(rd, rd)
    return dict({'th': th, 'lat': rd, 'tl': sg, 'cyr': cyr(rd), 'say': rd, 'np': 1}, **kw)
def audio(key, tr, voice=NARR):
    if key: AUDIO[voice][key] = reading(tr)

out = {}
# ---------- phrases ----------
PH = []
for c_, tr, ru, en, tru, ten in C.PH:
    d = item(tr, c=c_, ru=ru, en=en, hero=c_ in C.HERO_FROM)
    d['tip'] = [f"{tru} Знаками: {d['tl']}".strip(), f"{ten} Signs: {d['tl']}".strip()]
    PH.append(d)
for icon, tr, ru, en, tru, ten in C.BILL:
    PH.append(item(tr, c='letter', bill=icon, ru=ru, en=en, tip=[tru, ten]))
out['CATS'] = [list(x) for x in C.CATS]
out['PH'] = PH
out['PARTICLE'] = {'m': {'th': '', 'lat': '', 'cyr': ''}, 'f': {'th': '', 'lat': '', 'cyr': ''}}

# ---------- sounds / conventions / homophones ----------
out['SOUNDS'] = [dict(item(ex), sym=sym, ru={'t': rt, 'd': rd_, 'w': rw}, en={'t': et, 'd': ed, 'w': ew}) for sym, ex, rt, rd_, rw, et, ed, ew in C.SOUNDS]
CONV = []
for m, ex, rt, rd_, et, ed in C.CONV:
    x = item(ex.replace('-', '')); x['lat'] = ex
    CONV.append(dict(x, mark=m, ru={'n': rt, 'd': rd_}, en={'n': et, 'd': ed}))
out['CONV'] = CONV
ftr, fru, fen = C.FAMOUS
out['FAMOUS'] = dict(item(ftr), ru=fru, en=fen)
out['HOMO'] = [dict(logo(sg, rd), lat=sg, ru=f'{rd} — {ru}', en=f'{rd} — {en}') for sg, rd, ru, en in C.HOMO]

# ---------- signs ----------
def name_of(sg): return akk.INDEX.get(sg.replace('ḫ', 'h').replace('ĝ', 'ŋ'), sg.upper())
GRID = []
for sg, cls, rd, ru, en, also in C.GRID:
    reads = []
    for a in also.split():
        if sign_of(a) == sign_of(sg): reads.append(a); audio(a, a)
    GRID.append(dict(logo(sg, rd), cls=cls, name=name_of(sg), ru=ru or rd, en=en or rd, reads=reads, word=bool(ru)))
out['GRID'] = GRID
out['CLS_COLOR'] = {'v': 'bg-accent', 'c': 'bg-zinc-500', 'l': 'bg-sky-400'}
SYL = []
for c_ in C.SYL_ROWS:
    SYL.append({'c': c_ or '∅', 'cells': [item(c_ + vw) if sign_of(c_ + vw) else None for vw in 'aeiu']})
out['SYL'] = SYL
POLY = []
for sg, reads in C.POLY:
    for r, *_ in reads: audio(r, r)
    POLY.append({'th': sumero(sg), 'name': name_of(sg), 'reads': [{'lat': r, 'ru': ru, 'en': en} for r, ru, en in reads]})
out['POLY'] = POLY

# ---------- numbers ----------
NN = C.NUM_NAMES
def num_sign(n):  # cuneiform for 1..59 within one sexagesimal place
    t, o = divmod(n, 10)
    s = ''
    if t: s += SIGNS[INDEX[f'{t}(u)']]['utf8']
    if o: s += SIGNS[INDEX[f'{o}(diš)']]['utf8']
    return s
def num_name_parts(n):
    t, o = divmod(n, 10); p = []
    if t: p.append(NN[t * 10])
    if o: p.append(NN[o])
    return p
for w in dict.fromkeys(NN.values()): audio(w, w)
out['NUM'] = [dict(item(NN[k]), th=(num_sign(k) if k < 60 else SIGNS[INDEX['1(geš₂)']]['utf8']), ru=str(k), en=str(k)) for k in [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 20, 30, 40, 50, 60]]
for x in out['NUM']: audio(x['th'], x['lat'])
out['NUM_SIGN'] = {str(n): num_sign(n) for n in range(1, 60)}
out['NUM_PARTS'] = {str(n): num_name_parts(n) for n in range(1, 60)}
out['GESH'] = NN[60]

# ---------- body ----------
out['BODY'] = [dict(item(w, ru=ru, en=en), my=item(my)) for w, my, ru, en in C.BODY]

# ---------- verbs ----------
VERB = []
for inf, ru, en, past, pres, may, imp, rpast, rpres, rmay, rimp, enp, enb in C.VERB:
    fl = {'none': past, 'pres': pres, 'not': 'ul ' + past, 'may': may, 'imp': imp}
    tr = {'none': [f'Он {rpast}', f'He {enp}'], 'pres': [f'Он {rpres}', f'He will {enb} / is going to {enb}'], 'not': [f'Он не {rpast}', f'He did not {enb}'],
          'may': [rmay.capitalize(), f'May he {enb}'], 'imp': [rimp.capitalize() + '!', enb.capitalize() + '!']}
    VERB.append(dict(item(inf), ru=ru, en=en, forms={k: item(v) for k, v in fl.items()}, tr=tr))
out['VERB'] = VERB
out['MODALS'] = [{'k': k, 'pre': pre, 'ru': ru, 'en': en, 'note': [nr, ne]} for k, pre, ru, en, nr, ne in C.MODALS]

# ---------- questions & cases ----------
out['QWORDS'] = [item(tr, ru=ru, en=en) for tr, ru, en in C.QWORDS]
QP = []
for suf, ru, en, ex, xru, xen in C.CASES:
    d = item(suf.strip('-'), ru=ru, en=en); d['lat'] = suf
    x = item(ex); d.update(xth=x['th'], xlat=ex, xru=xru, xen=xen)
    QP.append(d)
out['QPARTS'] = QP

# ---------- measures & ration builder ----------
out['CLS'] = [item(u, ru=ru, en=en) for u, ru, en in C.MEASURES]
out['ORDER'] = [item(tr, ru=ru, en=en, cls=u) for tr, ru, en, u in C.ORDER]
ORDER_PH = {}
for tr, ru, en, u in C.ORDER:
    for n in range(1, 6):
        lat = f'{n} {u} {tr}'
        th = num_sign(n) + ' ' + cun(u) + ' ' + cun(tr)
        speak = f'{NN[n]} {u} {tr}'
        AUDIO[NARR][th] = reading(speak)
        ORDER_PH[f'{tr}|{n}'] = {'th': th, 'lat': lat, 'cyr': cyr(speak)}
out['ORDER_PH'] = ORDER_PH
out['ORDER_N'] = [[n] for n in range(1, 6)]

# ---------- economy ----------
out['FOOD'] = [{'g': g, 'ru': ru, 'en': en, 'items': [item(tr, ru=r, en=e) for tr, r, e in items]} for g, ru, en, items in C.ECON]

# ---------- sentences ----------
out['SENT_TYPES'] = [{'k': k, 'ru': ru, 'en': en, 'note': [nr, ne]} for k, ru, en, nr, ne in C.SENT_TYPES]
out['ROLE_RU'] = {k: list(v) for k, v in C.ROLE.items()}
def slot(r, tr): return {'r': r, 'th': cun(tr), 'lat': tr, 'cyr': cyr(tr)}
SB = []
for ru, en, doer, doers, obj, past, pres, may, plpast, tr in C.SENT_BASES:
    slots = {'st': [('S', doer), ('O', obj), ('V', past)], 'neg': [('S', doer), ('O', obj), ('NEG', 'ul'), ('V', past)],
             'may': [('S', doer), ('O', obj), ('V', may)], 'impf': [('S', doer), ('O', obj), ('V', pres)],
             'pl': [('S', doers), ('O', obj), ('V', plpast)], 'wh': [('QW', 'mannum'), ('O', obj), ('V', past)]}
    texts = {}
    for k, ss in slots.items():
        lat = ' '.join(w for _, w in ss); th = cun(lat)
        audio(th, lat); audio(lat, lat)
        texts[k] = {'th': th, 'lat': lat, 'cyr': cyr(lat)}
    SB.append({'ru': ru, 'en': en, 'v': [cun(past)], 'slots': {k: [slot(r, w) for r, w in ss] for k, ss in slots.items()}, 'texts': texts, 'tr': {k: list(v) for k, v in tr.items()}})
out['SENT_BASES'] = SB
out['SENT_RULES'] = [[ic, list(t), list(b)] for ic, t, b in C.SENT_RULES]

# ---------- names ----------
out['ANS_CATS'] = [list(x) for x in C.NAME_CATS]
out['ANS'] = [item(tr, v, sg, c=c_, v=v, ru=ru, en=en, tip=[tr_, te]) for c_, v, tr, sg, ru, en, tr_, te in C.NAMES]

# ---------- dialogues ----------
SC = []
for k, icon, ru, en, src, steps in C.SCENES:
    st = []
    for line, v, lru, len_, opts in steps:
        you = [dict(item(a), ru=aru, en=aen, **({'ok': 1} if ok else {'why': [wr, we]})) for a, aru, aen, ok, wr, we in opts]
        st.append({'them': dict(item(line, v), v=v, ru=lru, en=len_), 'you': you})
    SC.append({'k': k, 'icon': icon, 'ru': ru, 'en': en, 'src': src, 'steps': st})
out['SCENES'] = SC

# ---------- world ----------
out['ADDR'] = [dict(item(w), ru=ru, en=en, call=call) for w, ru, en, call in C.ROLES]
for r in C.ROLES: audio(r[3], r[3]); audio(cun(r[3]), r[3])
eg, eru, een, pairs = C.GENDER
out['EMESAL'] = dict(item(eg), ru=eru, en=een, pairs=[{'eg': item(a), 'es': item(b), 'ru': ru, 'en': en} for a, b, ru, en in pairs])
out['SCHOOL'] = [[ic, ru, en, item(ex)] for ic, ru, en, ex in C.SCHOOL]
out['MYTHS'] = [list(x) for x in C.MYTHS]
out['WISDOM'] = [item(tr, ru=ru, en=en, tip=[src, src]) for tr, ru, en, src in C.WISDOM]

# ---------- determinatives & numerals ----------
SG = []
for det, look, ru, en, sg, rd, xru, xen in C.DETS:
    x = logo(sg, rd)
    SG.append({'k': 'sign', 's': look, 'th': sumero(det), 'lat': '{' + det + '}', 'cyr': '', 'ru': ru, 'en': en, 'say': rd, 'ex': x, 'xru': xru, 'xen': xen, 'np': 1})
for name, val in C.NUMERALS:
    w = NN[val] if val in NN else ''
    th = SIGNS[akk.INDEX[name.lower()]]['utf8']; audio(w, w)
    SG.append({'k': 'tag', 's': 'yellow', 'th': th, 'lat': name.lower(), 'cyr': cyr(w), 'ru': f'{val} — {w}', 'en': f'{val} — {w}', 'say': w, 'np': 1})
out['SIGNS'] = SG
out['DET_OPTS'] = [{'k': k, 'th': sumero(k), 'lat': '{' + k + '}', 'ru': v[0], 'en': v[1]} for k, v in C.DET_OPT.items()]
out['DET_DRILL'] = [dict(logo(sg, rd), lat=f"{sg} · {rd}", k=re.search(r'\{([^}]+)\}', sg).group(1)) for sg, rd in C.DET_DRILL]

# ---------- core verbs ----------
TOPV = []
for i, (inf, ru, en, past, pres, imp) in enumerate(C.TOPV):
    forms = list(dict.fromkeys(f for f in (past, pres, imp) if f))
    for f in forms: audio(f, f); audio(cun(f), f)
    d = item(inf, ru=ru, en=en)
    d.update(rank=i + 1, forms=forms, gw='', n=len(C.TOPV) - i, xth='', xlat='', xru='', xen='')
    TOPV.append(d)
out['TOPV'] = TOPV

# ---------- trace sets & alphabet pool ----------
out['TR_SYL'] = [{'g': g['th'], 'say': g['say'], 'lat': g['lat'], 'ru': g['ru'], 'en': g['en']} for g in GRID if g['cls'] in ('v', 'c')]
out['TR_LOG'] = [{'g': g['th'], 'say': g['say'], 'lat': g['lat'], 'ru': g['ru'], 'en': g['en']} for g in GRID if g['cls'] == 'l']
out['TR_NUM'] = [{'g': x['th'], 'say': x['say'], 'lat': x['lat'], 'ru': x['ru'], 'en': x['en']} for x in out['NUM']]

# ---------- the scribal drill (babylonian pupils learned it too) ----------
out['TWISTERS'] = [
    dict(logo('tu-ta-ti', 'tu ta ti'), ru='Строка 1 школьного упражнения TU-TA-TI', en='Line 1 of the TU-TA-TI school drill',
         tip=['С этих трёх знаков начинали учиться писцы, и вавилонские тоже.', 'Scribes, Babylonian ones too, began with these three signs.']),
    dict(logo('nu-na-ni', 'nu na ni'), ru='Строка 2: та же схема с согласной n', en='Line 2: the same pattern with n',
         tip=['Дальше так же по другим согласным.', 'Then the same through other consonants.']),
]

# ---------- Akkadian words with long vowels inside Russian notes: tappable on the page ----------
def ru_strings(v):
    if isinstance(v, str):
        if re.search('[а-яё]', v, re.I): yield v
    elif isinstance(v, dict): yield from (x for w in v.values() for x in ru_strings(w))
    elif isinstance(v, (list, tuple)): yield from (x for w in v for x in ru_strings(w))
ui = re.findall(r"'((?:[^'\\\n]|\\.)*)'", open('t.js', encoding='utf8').read())
for txt in list(ru_strings(out)) + [q for q in ui if re.search('[а-яё]', q, re.I)]:
    for tok in re.findall(r'(?<![A-Za-z{-])[a-zšḫṣṭāēīūâêîû]*[šḫṣṭāēīūâêîû][a-zšḫṣṭāēīūâêîû]*(?![A-Za-z}-])', re.sub(r'<[^>]*>', ' ', txt)):
        if len(tok) > 1 and tok not in AUDIO[NARR]: audio(tok, tok)

# ---------- write ----------
js = ['// GENERATED by gen.py from content.py — edit the content, not this file.']
js.append(open('t.js', encoding='utf8').read())
for k, v in out.items():
    js.append(f'const {k} = {json.dumps(v, ensure_ascii=False)};')
# word -> cuneiform for the keyboard block
KB_CUN = {}
for k in AUDIO[NARR]:
    if re.fullmatch(r'[a-zA-ZšḫṣṭŠṢṬḪāēīūâêîûĀĒĪŪ\' -]+', k):
        try: KB_CUN[k] = cun(k)
        except ValueError: pass
js.append(f'const KB_CUN = {json.dumps(KB_CUN, ensure_ascii=False)};')

# EME: a cuneiform keyboard layout made up for this project (no standard one exists).
# Consonant on the key, vowel by modifier: plain a, Shift u, AltGr i, AltGr+Shift e.
EME_LAT = ['`1234567890-=\\', 'qwertyuiop[]', "asdfghjkl;'", 'zxcvbnm,./']
EME_VOW = ['a', 'u', 'i', 'e']
EME_CONS = {'b': 'b', 'd': 'd', 'g': 'g', 'j': 'ĝ', 'h': 'ḫ', 'k': 'k', 'l': 'l', 'm': 'm', 'n': 'n', 'p': 'p', 'r': 'r', 's': 's', 'c': 'š', 't': 't', 'z': 'z'}
EME_VC = {'[': 'n', ']': 'm', ';': 'r', "'": 'š', ',': 'b', '.': 'l', '/': 'k', '\\': 'd'}    # vowel + consonant
EME_WORDS = {'`': ['ĝiš', 'lu₂'], 'q': ['lugal', 'dumu', 'ama', 'nin'], 'w': ['e₂', 'uru', 'kur'],
             'y': ['dub', 'eme', 'nam', 'inana'], 'f': ['ninda', 'gud'], 'v': ['sila₃', 'gur', 'ma₂', 'sar'],
             'o': ['du₃', 'šum₂', 'gu₇', 'naĝ'], 'a': ['a'], 'u': ['u'], 'i': ['i'], 'e': ['e']}
SUBD = '₀₁₂₃₄₅₆₇₈₉'
def eme_value(v):
    """the lowest-numbered reading of v that is one sign: v, v₂, v₃ …"""
    for n in range(1, 30):
        r = v if n == 1 else v + ''.join(SUBD[int(d)] for d in str(n))
        u = sign_of(r)
        if u and len(u) == 1: return r, u
    return None, ''
EME_READ, EME_MISS, EME_AT = {}, [], {}
def eme_vals(ch):
    if ch in EME_CONS: return [EME_CONS[ch] + v for v in EME_VOW]
    if ch in EME_VC: return [v + EME_VC[ch] for v in EME_VOW]
    return (EME_WORDS.get(ch, []) + ['', '', '', ''])[:4]
# a sign has many readings: the key label and the reading under a typed sign come from the first placement,
# so plain syllables go first (b before p, m before ĝ: they share signs), then vowel+consonant, then words
ORDER = 'aiuebdgklmnrsczhpj' + ''.join(EME_VC) + ''.join(EME_WORDS)
KEYS = {ch: ['', '', '', ''] for lat in EME_LAT for ch in lat}
for ch in sorted(KEYS, key=lambda c: ORDER.index(c) if c in ORDER else 99):
    if ch.isdigit():
        n = int(ch) or 10
        KEYS[ch] = [num_sign(n), num_sign(n * 10) if 2 <= n <= 5 else '', '', '']
        for v, r in zip(KEYS[ch][:2], [n, n * 10]):
            if v: EME_READ.setdefault(v, str(r))
        continue
    for m, v in enumerate(eme_vals(ch)):
        if not v: continue
        r, u = eme_value(v)
        if not u: EME_MISS.append(v); continue
        if EME_AT.setdefault(u, ch) != ch: continue      # the sign already sits on another key
        EME_READ.setdefault(u, r); KEYS[ch][m] = u
eme_rows = [[lat] + [[KEYS[ch][m] for ch in lat] for m in range(4)] for lat in EME_LAT]
EME_EX = [KB_CUN[w] for w in ['šarrum', 'bītum', 'ilum', 'mārum', 'šulmum', 'awīlum', 'ālum', 'kalbum'] if w in KB_CUN and all(c in EME_READ for c in KB_CUN[w])]
if EME_MISS: print('EME: no single sign for', EME_MISS)
EME_NUM = {num_sign(n): n for n in list(range(1, 11)) + [20, 30, 40, 50]}   # numeral sign -> value within one place
js.append(f'const KB_EME = {json.dumps({"rows": eme_rows, "read": EME_READ, "ex": EME_EX, "num": EME_NUM}, ensure_ascii=False)};')
js.append('// audio keys -> reconstructed reading (for tools/texts.js)')
js.append(f'const AUDIO = {json.dumps(AUDIO, ensure_ascii=False)};')
open('data.js', 'w', encoding='utf8').write('\n'.join(js) + '\n')
print('data.js written:', sum(len(v) for v in AUDIO.values()), 'audio keys,', len(PH), 'phrases,', len(GRID), 'grid signs,', len(TOPV), 'top verbs')
