"""Scenes for 'Why Doesn't America Use the Metric System?' (EN long, 16:9). Anchors are sentence numbers 0-91 of metric_en_script.json.
Run from the repo root after voice.py:  python3 examples/metric_scenes.py   (writes videos/metric_en/scenes.json)
Frame: Nori opens a detective case with four suspects (pirates, money, a relaxed law, America itself).
First second (rule 2026-12-02): the cold open is already moving on frame 0 (spacecraft diving at a red planet, whoosh at 0.0 s), no fade, no intro.
"""
import json
NIGHT, INK, SUN, CORAL, MINT, CREAM, NAVY, SAND, RED = '#0b0d1f', '#1b1712', '#ffbe0b', '#ff6b6b', '#06d6a0', '#fff1d6', '#14213d', '#e9c46a', '#e63946'

# The script grew after the first draft (92 -> 109 lines). Scenes below were written against the 92-line draft, so S()/Wd() map
# draft numbers to the final ones; scenes for the added lines use the line's opening words (SN/WN).
_SCRIPT = [x if isinstance(x, str) else x['text'] for x in json.load(open('examples/metric_en_script.json', encoding='utf8'))]
ADDED = ["He was also supposed to talk about grain", "And here's the thing: only six sets", "But wait. After the auction", "They landed with Secretary",
         "According to NIST, the U.S. government's own", "A whole new measurement system", "And there was never a good moment", "France switched",
         "In America, governments changed", "He says the closest", "The same historian", "Americans will accept", "But here's why nobody noticed",
         "Shopkeepers kept selling", "It launched from Cape", "The software on the ground", "That mismatch threw off"]
_OLD = [i for i, x in enumerate(_SCRIPT) if not any(x.startswith(a) for a in ADDED)]
assert len(_OLD) == 92, len(_OLD)
def _new(prefix): return next(i for i, x in enumerate(_SCRIPT) if x.startswith(prefix))
LANG = 'en'; _SPAN = {}
def _word(i, word, plus):
    """an English anchor word; for another language the same relative spot inside that sentence (lines are aligned 1:1)"""
    if LANG == 'en': return {'sent': i, 'word': word, 'plus': plus}
    import re
    if not _SPAN:
        for w in json.load(open(f'videos/metric_{LANG}/audio/vo.words.json', encoding='utf8')):
            a, b = _SPAN.get(w['sent'], (w['s'], w['e'])); _SPAN[w['sent']] = (min(a, w['s']), max(b, w['e']))
    norm = lambda x: re.sub(r"[^\w']", '', x.lower())
    toks = [norm(x) for x in _SCRIPT[i].split()]; k = norm(word)
    j = next((q for q, x in enumerate(toks) if x == k), None)
    if j is None: j = next(q for q, x in enumerate(toks) if x.startswith(k))
    a, b = _SPAN[i]
    return {'sent': i, 'plus': round((b - a) * j / len(toks) + plus, 3)}
def S(n, plus=0): return {'sent': _OLD[n], 'plus': plus}
def Wd(n, word, plus=0): return _word(_OLD[n], word, plus)
def SN(prefix, plus=0): return {'sent': _new(prefix), 'plus': plus}
def WN(prefix, word, plus=0): return _word(_new(prefix), word, plus)
# on-screen texts for the Slovak version
TR = {'NASA LOST IT': 'NASA JU STRATILA', 'FEET vs METERS': 'STOPY vs METRE', '4 SUSPECTS': '4 PODOZRIVÍ', 'SUSPECT #1': 'PODOZRIVÝ Č. 1',
      'SUSPECT #2': 'PODOZRIVÝ Č. 2', 'SUSPECT #3': 'PODOZRIVÝ Č. 3', 'SUSPECT #4': 'PODOZRIVÝ Č. 4', 'WAIT, WHAT?': 'POČKAŤ, ČO?',
      'NOT SO FAST': 'NIE TAK RÝCHLO', '≈ 100 YEARS': '≈ 100 ROKOV', 'TOO EXPENSIVE': 'PRÍLIŠ DRAHÉ', 'GUILTY': 'VINNÝ', 'VOLUNTARY': 'DOBROVOĽNE',
      'MYTH OR FACT?': 'MÝTUS ALEBO FAKT?', 'MYTH!': 'MÝTUS!', '1 in = 2.54 cm': '1 palec = 2,54 cm', '2 LITERS': '2 LITRE', 'HYBRID': 'HYBRID',
      'CASE REVIEW': 'ZHRNUTIE PRÍPADU', 'RISKY HYBRID': 'RISKANTNÝ HYBRID', 'IT DOES!': 'POUŽÍVA!', 'RENAME ONE UNIT': 'PREMENUJ JEDNOTKU',
      '1 / 10,000,000': '1 / 10 000 000', 'Pirates': 'Piráti', 'Money': 'Peniaze', 'No deadline': 'Bez termínu', '+ months': '+ mesiacov', ' m': ' m'}

def build(lang='en'):
    tr = (lambda s: s) if lang == 'en' else (lambda s: TR.get(s, s)); shirt = '#1fd5ff' if lang == 'en' else '#ffbe0b'
    M = lambda **k: dict(type='mascot', **{'x': 0.86, 'y': 0.98, 's': 0.17, **k})
    E = lambda e, x, y, s, **k: dict(type='emoji', e=e, x=x, y=y, s=s, **k)
    P = lambda text, x, y, size=0.06, **k: dict(type='punch', text=tr(text), x=x, y=y, size=size, **{'box': '#ffffff', **k})
    C = lambda x, y, w, col, **k: dict(type='shape', shape='circle', x=x, y=y, w=w, color=col, **k)
    Rr = lambda x, y, w, h, col, **k: dict(type='shape', shape='rect', x=x, y=y, w=w, h=h, r=0.01, color=col, **k)
    det = {'hat': 'cap', 'shirt': shirt, 'tie': '#e63946'}
    sc = [
     # 0-2 cold open: already moving on frame 0
     dict(bg=NIGHT, pattern='none', sparkles=True, zoom=0.08, items=[C(0.7, 0.5, 0.36, '#c1440e', instant=True, anim='fade'), C(0.64, 0.42, 0.08, '#9c2f0a', instant=True, anim='fade'),
          E('🛰️', 0.14, 0.3, 0.2, instant=True, spin=40, xs=[(-0.5, 0.12), (Wd(0, 'burned'), 0.6)], sound='whoosh'), P('NASA LOST IT', 0.72 if lang == 'en' else 0.66, 0.1, 0.06 if lang == 'en' else 0.05, instant=True, rot=-4, box=SUN),
          E('🔥', 0.6, 0.42, 0.16, at=Wd(0, 'burned'), wobble=10, wobble_hz=8, sound='steam'), E('🚀', 0.16, 0.7, 0.07, at=Wd(0, 'NASA'))]),
     dict(at=S(1), bg=NAVY, pattern='grid', transition='cut', items=[E('🦶', 0.22, 0.42, 0.14, at=Wd(1, 'feet'), sound='pop'), E('⚖️', 0.34, 0.6, 0.1, at=Wd(1, 'pounds'), sound='pop'),
          P('FEET vs METERS', 0.5, 0.15, 0.06, at=Wd(1, 'other'), rot=-3), E('📏', 0.66, 0.45, 0.16, at=Wd(1, 'metric'), sound='pop'), M(expr='wow', pose='up')]),
     dict(at=S(2), bg='#3d0b0b', pattern='none', sparkles=True, transition='cut', items=[E('🤷', 0.3, 0.45, 0.18, at=Wd(2, 'Nobody'), sound='record_scratch'),
          E('💥', 0.6, 0.42, 0.18, at=Wd(2, 'gone'), sound='thud'), M(expr='sad', pose='shrug')]),
     # 3-6 the case
     dict(at=S(3), bg='#ffd166', pattern='stripes', transition='zoom', items=[M(x=0.32, s=0.26, expr='grin', pose='wave', spec=det), E('📁', 0.66, 0.42, 0.2, at=Wd(3, 'case'), anim='bounce', sound='stamp'),
          E('🔍', 0.76, 0.3, 0.1, at=Wd(3, 'opening'), wobble=8, wobble_hz=2)]),
     dict(at=S(4), bg=CREAM, pattern='grid', transition='slice', items=[E('🇺🇸', 0.2, 0.3, 0.12), E('🦶', 0.14, 0.62, 0.08, at=Wd(4, 'feet')), E('⚖️', 0.26, 0.62, 0.08, at=Wd(4, 'pounds')),
          E('🥛', 0.38, 0.62, 0.08, at=Wd(4, 'gallons')), E('🌍', 0.62, 0.38, 0.18, at=Wd(4, 'every'), spin=10), E('📏', 0.62, 0.7, 0.08, at=Wd(4, 'meters'), sound='ding'),
          M(expr='think', pose='think')]),
     dict(at=S(5), bg='#2b2d42', pattern='none', sparkles=False, transition='cut', items=[P('4 SUSPECTS', 0.5, 0.15, 0.06, at=Wd(5, 'four'), rot=-2),
          *[E('👤', 0.16 + 0.17 * i, 0.5, 0.13, at=Wd(5, 'four', 0.15 * i), sound='tick') for i in range(4)], M(expr='smug', pose='hips', spec=det)]),
     dict(at=S(6), bg='#2b2d42', pattern='none', sparkles=False, transition='cut', items=[*[E('👤', 0.16 + 0.17 * i, 0.5, 0.13, anim='fade') for i in range(3)],
          E('❓', 0.67, 0.5, 0.18, at=Wd(6, 'fourth'), wobble=10, wobble_hz=3, sound='choir'), M(expr='wow', pose='up', spec=det)]),
     # 7-27 suspect 1: pirates
     dict(at=S(7), bg='#1d3557', pattern='stripes', transition='whip', items=[P('SUSPECT #1', 0.4, 0.15, 0.06, box=SUN, rot=-3), E('🏴‍☠️', 0.4, 0.5, 0.26, at=Wd(7, 'eye'), anim='bounce', sound='record_scratch'),
          M(expr='smug', pose='point', look=-1, spec=det)]),
     dict(at=S(8), bg=SUN, pattern='rays', transition='zoom', items=[P('WAIT, WHAT?', 0.42, 0.42, 0.09, rot=-6, sound='record_scratch'), M(expr='wow', pose='up')]),
     dict(at=S(9), bg='#00b4d8', pattern='none', sparkles=False, items=[dict(type='sky', anim='fade', float=False, sfx=False, horizon=0.62, sea=True, sun_x=0.8, sun_y=0.25, ground='#0077b6', top='#48cae4', mid='#90e0ef', bottom='#caf0f8'),
          P('1794', 0.2, 0.15, 0.06, box=SUN, at=Wd(9, '1794')), E('🇫🇷', 0.12, 0.55, 0.07, at=Wd(9, 'French')),
          E('⛵', 0.2, 0.56, 0.14, at=Wd(9, 'sail'), xs=[(Wd(9, 'sail'), 0.2), (S(10), 0.62)], wobble=5, wobble_hz=1.5, sound='whoosh_soft'), E('🏙️', 0.86, 0.55, 0.1, at=Wd(9, 'Philadelphia'))]),
     dict(at=S(10), bg='#cdb4db', pattern='dots', transition='cut', items=[E('🇫🇷', 0.3, 0.42, 0.18), E('🏗️', 0.55, 0.45, 0.14, at=Wd(10, 'brand'), sound='pop'), E('📐', 0.68, 0.3, 0.08, at=Wd(10, 'measurement')),
          M(expr='happy', pose='present')]),
     dict(at=S(11), bg='#ffafcc', pattern='dots', transition='cut', items=[*[E(e, x, y, 0.07, at=Wd(11, 'two', 0.12 * i), sound='tap' if i % 2 else None)
          for i, (e, x, y) in enumerate([('📏', 0.12, 0.25), ('⚖️', 0.3, 0.18), ('🥄', 0.5, 0.26), ('🧺', 0.2, 0.5), ('🪣', 0.42, 0.45), ('🫙', 0.62, 0.2), ('🧱', 0.6, 0.5), ('🥖', 0.34, 0.68)])],
          dict(type='counter', x=0.4, y=0.72, size=0.07, to=250000, dur=1.6, sep=',' if lang == 'en' else ' ', at=Wd(11, 'two'), box='#ffffff', color='#1b1712'), M(expr='wow', pose='up')]),
     dict(at=S(12), bg='#023e8a', pattern='none', sparkles=True, transition='zoom', items=[E('🌍', 0.42, 0.48, 0.32, spin=12, at=Wd(12, 'Earth'), sound='choir'), M(expr='grin', pose='present')]),
     dict(at=S(13), bg='#023e8a', pattern='none', sparkles=True, transition='cut', items=[E('🌍', 0.42, 0.48, 0.32), Rr(0.42, 0.33, 0.012, 0.15, SUN, at=Wd(13, 'distance'), sound='ding'),
          E('📍', 0.42, 0.22, 0.05, at=Wd(13, 'North')), P('1 / 10,000,000', 0.68, 0.2, 0.045, at=Wd(13, 'ten'), box=SUN), M(expr='happy', pose='point', look=-1)]),
     dict(at=S(14), bg='#5a189a', pattern='stripes', transition='slice', items=[E('🧳', 0.4, 0.5, 0.22, anim='bounce'), dict(type='halo', x=0.4, y=0.3, s=0.12, at=Wd(14, 'special'), sound='choir'),
          M(expr='smug', pose='present')]),
     dict(at=S(15), bg=CREAM, pattern='grid', transition='cut', items=[E('📏', 0.28, 0.45, 0.2, at=Wd(15, 'meter'), spin=0, sound='ding'), E('⚖️', 0.56, 0.45, 0.2, at=Wd(15, 'mass'), sound='ding'),
          dict(type='halo', x=0.56, y=0.25, s=0.1, at=Wd(15, 'kilogram')), M(expr='grin', pose='present')]),
     dict(at=S(16), bg='#e9edc9', pattern='dots', transition='cut', items=[E('🎩', 0.3, 0.3, 0.12, at=Wd(16, 'Jefferson'), sound='pop'), E('👴', 0.3, 0.5, 0.18, at=Wd(16, 'Jefferson')),
          E('🇺🇸', 0.55, 0.35, 0.1, at=Wd(16, 'America')), E('🇫🇷', 0.68, 0.35, 0.1, at=Wd(16, 'French'), sound='ding'), M(expr='happy', pose='point', look=-1)]),
     dict(at=SN("He was also supposed to talk about grain"), bg='#ffe8a3', pattern='dots', transition='cut', items=[E('🌾', 0.3, 0.45, 0.18, at=WN("He was also supposed to talk about grain", 'grain'), sound='pop'), E('🎬', 0.55, 0.4, 0.12, at=WN("He was also supposed to talk about grain", 'movie')),
          E('❌', 0.55, 0.4, 0.12, at=WN("He was also supposed to talk about grain", 'movie', 0.3), sound='thud'), M(expr='flat', pose='shrug')]),
     dict(at=SN("And here's the thing: only six sets"), bg='#5a189a', pattern='none', sparkles=True, transition='cut', items=[*[E('🧰', 0.12 + 0.12 * i, 0.4, 0.09, at=WN("And here's the thing: only six sets", 'six', 0.12 * i), sound='tick') for i in range(6)],
          E('⛵', 0.3, 0.62, 0.1, at=WN("And here's the thing: only six sets", 'Americas'), xs=[(WN("And here's the thing: only six sets", 'Americas'), 0.3), (S(17), 0.7)], sound='whoosh_soft'), dict(type='halo', x=0.72, y=0.28, s=0.08, at=WN("And here's the thing: only six sets", 'only')), M(expr='wow', pose='up')]),
     dict(at=S(17), bg='#343a40', pattern='none', sparkles=False, transition='whip', zoom=0.05, items=[dict(type='sky', anim='fade', float=False, sfx=False, horizon=0.62, sea=True, sun=False, top='#212529', mid='#495057', bottom='#6c757d', ground='#1d3557'),
          dict(type='cloud', x=0.45, y=0.22, s=0.35, color='#6c757d', at=Wd(17, 'storm'), sound='thud'), E('⛈️', 0.7, 0.25, 0.1, at=Wd(17, 'storm')),
          E('⛵', 0.3, 0.58, 0.14, wobble=25, wobble_hz=2.5, xs=[(Wd(17, 'pushed'), 0.3), (Wd(17, 'Caribbean'), 0.7)], sound='whoosh')]),
     dict(at=S(18), bg='#1d3557', pattern='none', sparkles=True, transition='cut', items=[dict(type='sky', anim='fade', float=False, sfx=False, horizon=0.62, sea=True, sun=False, top='#0b0d1f', mid='#1d3557', bottom='#457b9d', ground='#14213d'),
          E('🏴‍☠️', 0.62, 0.36, 0.2, at=Wd(18, 'pirate'), wobble=6, wobble_hz=2, sound='record_scratch'), E('⚔️', 0.42, 0.5, 0.1, at=Wd(18, 'Actual'), sound='glass_tinkle'),
          E('☠️', 0.25, 0.3, 0.1, at=Wd(18, 'Arr'), anim='bounce', sound='boing'), M(expr='wow', pose='up')]),
     dict(at=S(19), bg='#6c584c', pattern='stripes', transition='cut', items=[E('🏝️', 0.3, 0.5, 0.22), E('⛓️', 0.55, 0.45, 0.14, at=Wd(19, 'prison'), sound='thud'),
          P('MONTSERRAT', 0.4, 0.15, 0.05, at=Wd(19, 'Montserrat'), box=SAND), M(expr='sad', pose='down')]),
     dict(at=S(20), bg='#3d405b', pattern='none', sparkles=True, transition='fade', items=[E('🕯️', 0.42, 0.5, 0.18, anim='fade'), E('💰', 0.62, 0.4, 0.08, at=Wd(20, 'ransomed')), M(expr='sad', pose='down')]),
     dict(at=S(21), bg='#e9edc9', pattern='dots', transition='cut', items=[E('👴', 0.66, 0.5, 0.16), E('⌛', 0.78, 0.3, 0.07, wobble=10, wobble_hz=1),
          E('📏', 0.22, 0.4, 0.1), E('⚖️', 0.34, 0.4, 0.1), E('❌', 0.28, 0.42, 0.18, at=Wd(21, 'never'), sound='record_scratch')]),
     dict(at=S(22), bg='#f1faee', pattern='grid', transition='slice', items=[E('🔨', 0.35, 0.42, 0.18, at=Wd(22, 'auctioned'), wobble=20, wobble_hz=3, sound='knock'), M(expr='sad', pose='shrug')]),
     dict(at=SN('But wait. After the auction'), bg='#e9edc9', pattern='dots', transition='cut', items=[E('📏', 0.22, 0.45, 0.12, at=WN('But wait. After the auction', 'meter')),
          E('⚖️', 0.34, 0.45, 0.12, at=WN('But wait. After the auction', 'mass')), E('🇫🇷', 0.5, 0.3, 0.08, at=WN('But wait. After the auction', 'French')),
          E('🏛️', 0.66, 0.45, 0.16, at=WN('But wait. After the auction', 'government'), sound='ding'), M(expr='wow', pose='up')]),
     dict(at=SN('They landed with Secretary'), bg='#ffe8d6', pattern='grid', transition='cut', items=[E('🎩', 0.32, 0.3, 0.1), E('🧔', 0.32, 0.5, 0.18, at=WN('They landed with Secretary', 'Randolph'), sound='pop'),
          E('🗄️', 0.55, 0.5, 0.14, at=WN('They landed with Secretary', 'landed')), M(expr='happy', pose='point', look=-1)]),
     dict(at=SN('According to NIST, the U.S.'), bg='#adb5bd', pattern='stripes', transition='cut', items=[E('🧔', 0.32, 0.48, 0.18), E('❓', 0.45, 0.3, 0.08, at=WN('According to NIST, the U.S.', 'significance')),
          E('😴', 0.55, 0.42, 0.1, at=WN('According to NIST, the U.S.', 'action'), sound='boing'), M(expr='sad', pose='shrug')]),
     dict(at=SN('A whole new measurement system'), bg='#ffd6a5', pattern='dots', transition='cut', items=[E('🗄️', 0.38, 0.5, 0.2), E('🕸️', 0.38, 0.32, 0.1, at=WN('A whole new measurement system', 'sit'), sound='tick'),
          M(x=0.7, s=0.22, expr='angry', pose='rant')]),
     dict(at=S(23), bg='#2b2d42', pattern='none', sparkles=True, transition='cut', items=[E('🏛️', 0.22, 0.45, 0.14, at=Wd(23, 'museum')), E('⚖️', 0.4, 0.45, 0.16, at=Wd(23, 'mass')),
          E('🔍', 0.52, 0.38, 0.14, at=Wd(23, 'really'), xs=[(Wd(23, 'really'), 0.52), (Wd(23, 'mystery'), 0.4)]), E('❓', 0.62, 0.25, 0.1, at=Wd(23, 'mystery'), sound='choir'), M(expr='think', pose='think')]),
     dict(at=S(24), bg=SUN, pattern='stripes', transition='zoom', items=[E('📁', 0.35, 0.48, 0.2), P('NOT SO FAST', 0.42, 0.2, 0.07, at=Wd(24, 'Not'), rot=-4, sound='record_scratch'), M(expr='smug', pose='nono', spec=det)]),
     dict(at=S(25), bg='#e9edc9', pattern='dots', transition='cut', items=[E('🏛️', 0.3, 0.45, 0.18), E('❌', 0.3, 0.45, 0.14, at=Wd(25, 'never'), sound='thud'),
          E('🏴‍☠️', 0.6, 0.42, 0.14, at=Wd(25, 'pirates')), E('🤔', 0.7, 0.25, 0.08, at=Wd(25, 'change')), M(expr='think', pose='think')]),
     dict(at=S(26), bg='#bde0fe', pattern='grid', transition='cut', items=[E('⏳', 0.3, 0.45, 0.2, at=Wd(26, 'delayed'), spin=30, sound='tick'), P('≈ 100 YEARS', 0.55, 0.2, 0.06, at=Wd(26, 'century'), box=SUN),
          M(expr='wow', pose='up')]),
     dict(at=S(27), bg='#ffc8dd', pattern='dots', transition='cut', items=[M(x=0.4, s=0.24, expr='smug', pose='hips', spec=det), E('🤐', 0.68, 0.38, 0.12, at=Wd(27, 'quote'), sound='boing')]),
     dict(at=S(28), bg='#1d3557', pattern='stripes', transition='cut', items=[E('🏴‍☠️', 0.35, 0.45, 0.18), E('🧩', 0.58, 0.45, 0.12, at=Wd(28, 'whole'), wobble=10, wobble_hz=2, sound='pop'), M(expr='happy', pose='present', spec=det)]),
     # 29-37 suspect 2: money
     dict(at=S(29), bg='#2d6a4f', pattern='stripes', transition='whip', items=[P('SUSPECT #2', 0.4, 0.15, 0.06, box=SUN, rot=-3), E('💰', 0.4, 0.5, 0.26, at=Wd(29, 'money'), anim='bounce', sound='cash_register'),
          M(expr='smug', pose='point', look=-1, spec=det)]),
     dict(at=S(30), bg='#adb5bd', pattern='grid', transition='cut', items=[E('🏭', 0.3, 0.45, 0.22, at=Wd(30, 'factory')), E('⚙️', 0.55, 0.3, 0.09, at=Wd(30, 'machines'), spin=60), E('🔧', 0.55, 0.52, 0.08, at=Wd(30, 'tools')),
          E('🔩', 0.68, 0.42, 0.07, at=Wd(30, 'screws'), spin=30), M(expr='happy', pose='present')]),
     dict(at=S(31), bg='#ffb4a2', pattern='dots', transition='cut', items=[E('🏭', 0.25, 0.45, 0.16), E('😱', 0.47, 0.42, 0.16, at=Wd(31, 'millimeters'), sound='record_scratch'),
          E('🗑️', 0.66, 0.55, 0.1, at=Wd(31, 'replace'), sound='thud'), M(expr='grin', pose='present')]),
     dict(at=S(32), bg='#2d6a4f', pattern='none', sparkles=False, transition='cut', items=[E('🎩', 0.25, 0.32, 0.1, at=Wd(32, 'industrialists')), E('💸', 0.45, 0.45, 0.16, at=Wd(32, 'expensive'), wobble=12, wobble_hz=3, sound='cash_burst'),
          P('TOO EXPENSIVE', 0.42, 0.15, 0.06, at=Wd(32, 'expensive'), box=CORAL), M(expr='sad', pose='shrug')]),
     dict(at=S(33), bg=CREAM, pattern='grid', transition='cut', items=[*[E('🔧', 0.1 + 0.11 * (i % 6), 0.25 + 0.22 * (i // 6), 0.07, at=Wd(33, 'every', 0.08 * i), sound='tap' if i % 3 == 0 else None) for i in range(12)],
          M(expr='wow', pose='up')]),
     dict(at=S(34), bg='#ffd6a5', pattern='dots', transition='cut', items=[E('🏠', 0.3, 0.45, 0.18), E('🔍', 0.45, 0.38, 0.1, xs=[(S(34), 0.45), (S(35, -0.3), 0.2)]),
          E('❓', 0.6, 0.3, 0.08, at=Wd(34, 'own'), sound='boing'), M(expr='sad', pose='shrug')]),
     dict(at=S(35), bg='#e9edc9', pattern='stripes', transition='slice', items=[E('🏛️', 0.3, 0.45, 0.18), E('🤨', 0.55, 0.4, 0.14, at=Wd(35, 'suspicious'), sound='tick'), M(expr='think', pose='think')]),
     dict(at=S(36), bg='#a2d2ff', pattern='dots', transition='cut', items=[E('🇫🇷', 0.25, 0.35, 0.12, at=Wd(36, 'French')), E('🥖', 0.4, 0.55, 0.14, at=Wd(36, 'French', 0.2), spin=20),
          E('🕵️', 0.6, 0.4, 0.14, at=Wd(36, 'suspicious'), sound='record_scratch'), M(expr='smug', pose='nono')]),
     dict(at=SN("And there was never a good moment"), bg='#2d6a4f', pattern='grid', transition='slice', items=[E('💸', 0.3, 0.45, 0.16), E('⏰', 0.5, 0.45, 0.14, at=WN("And there was never a good moment", 'moment'), wobble=10, wobble_hz=3, sound='tick'),
          E('📚', 0.68, 0.4, 0.1, at=WN("And there was never a good moment", 'historian')), M(expr='think', pose='think')]),
     dict(at=SN("France switched"), bg='#3d0b0b', pattern='none', sparkles=True, transition='whip', items=[E('🇫🇷', 0.25, 0.4, 0.14), E('🔥', 0.45, 0.45, 0.16, at=WN("France switched", 'revolution'), wobble=10, wobble_hz=6, sound='steam'),
          E('🙃', 0.62, 0.35, 0.1, at=WN("France switched", 'upside')), M(expr='wow', pose='up')]),
     dict(at=SN("In America, governments changed"), bg='#3a86ff', pattern='stripes', transition='cut', items=[E('🇺🇸', 0.25, 0.4, 0.14), E('🗳️', 0.45, 0.45, 0.16, at=WN("In America, governments changed", 'elections'), sound='pop'),
          E('🔥', 0.62, 0.45, 0.1, at=WN("In America, governments changed", 'revolutions')), E('❌', 0.62, 0.45, 0.1, at=WN("In America, governments changed", 'revolutions', 0.3), sound='thud'), M(expr='happy', pose='present')]),
     dict(at=SN("He says the closest"), bg='#6c757d', pattern='grid', transition='cut', items=[E('⚔️', 0.35, 0.45, 0.18, at=WN("He says the closest", 'Civil'), sound='glass_tinkle'), E('🤏', 0.58, 0.4, 0.12, at=WN("He says the closest", 'enough'), sound='boing'),
          M(expr='sad', pose='shrug')]),
     dict(at=S(37), bg='#2d6a4f', pattern='rays', transition='zoom', items=[E('💰', 0.4, 0.5, 0.22), P('GUILTY', 0.4, 0.2, 0.08, at=Wd(37, 'guilty'), box=CORAL, rot=-8, sound='stamp'), M(expr='cool', pose='hips', spec=det)]),
     # 38-50 suspect 3: the relaxed law
     dict(at=S(38), bg='#5a189a', pattern='stripes', transition='whip', items=[P('SUSPECT #3', 0.4, 0.15, 0.06, box=SUN, rot=-3), E('📜', 0.4, 0.5, 0.26, at=Wd(38, 'law'), anim='bounce', sound='paper_flutter'),
          M(expr='grin', pose='point', look=-1, spec=det)]),
     dict(at=S(39), bg='#e9edc9', pattern='grid', transition='cut', items=[E('🏛️', 0.28, 0.45, 0.18), P('1975', 0.28, 0.15, 0.06, at=Wd(39, '1975'), box=SUN), E('📜', 0.55, 0.45, 0.14, at=Wd(39, 'Metric'), sound='stamp'),
          M(expr='happy', pose='present')]),
     dict(at=S(40), bg=MINT, pattern='dots', transition='cut', items=[E('📏', 0.35, 0.45, 0.2, anim='bounce'), E('🏅', 0.55, 0.3, 0.12, at=Wd(40, 'preferred'), sound='ding'), M(expr='grin', pose='cheer')]),
     dict(at=S(41), bg='#ffd166', pattern='grid', transition='cut', items=[M(x=0.4, s=0.24, expr='smug', pose='show'), E('🔎', 0.66, 0.4, 0.1, at=Wd(41, 'tiny'), sound='tick'), E('🐜', 0.66, 0.4, 0.03, at=Wd(41, 'detail'))]),
     dict(at=S(42), bg='#ff9f1c', pattern='rays', transition='zoom', items=[P('VOLUNTARY', 0.42, 0.22, 0.08, at=Wd(42, 'voluntary'), rot=-4, sound='record_scratch'),
          E('⏰', 0.42, 0.55, 0.16, at=Wd(42, 'deadline')), E('❌', 0.42, 0.55, 0.14, at=Wd(42, 'deadline', 0.3), sound='thud'), M(expr='wow', pose='up')]),
     dict(at=S(43), bg='#2b9348', pattern='none', sparkles=False, transition='cut', items=[Rr(0.42, 0.42, 0.6, 0.5, '#1b4332', anim='fade'), E('👩‍🏫', 0.2, 0.55, 0.16, at=Wd(43, 'teacher')),
          E('📚', 0.45, 0.4, 0.12, at=Wd(43, 'homework'), sound='pop'), E('🙌', 0.62, 0.45, 0.1, at=Wd(43, 'deadline'), sound='choir')]),
     dict(at=S(44), bg='#cdb4db', pattern='dots', transition='cut', items=[E('📝', 0.35, 0.45, 0.18), E('💤', 0.5, 0.28, 0.1, at=Wd(44, 'Nobody'), wobble=10, wobble_hz=1, sound='boing'), M(expr='cool', pose='hips')]),
     dict(at=S(45), bg='#f4a261', pattern='none', sparkles=False, transition='whip', items=[dict(type='sky', anim='fade', float=False, sfx=False, horizon=0.66, sun_x=0.8, sun_y=0.22, ground='#e76f51', top='#4cc9f0', mid='#90e0ef', bottom='#ffe8d6'),
          E('🌵', 0.15, 0.6, 0.14), E('🌵', 0.92, 0.62, 0.1), Rr(0.5, 0.8, 1.2, 0.12, '#495057', anim='fade'), E('🏛️', 0.5, 0.35, 0.1, at=Wd(45, 'Federal')),
          E('⭐', 0.5, 0.22, 0.07, at=Wd(45, 'poster'), sound='ding')]),
     dict(at=S(46), bg='#f4a261', pattern='none', sparkles=False, transition='cut', items=[dict(type='sky', anim='fade', float=False, sfx=False, horizon=0.66, sun_x=0.8, sun_y=0.22, ground='#e76f51', top='#4cc9f0', mid='#90e0ef', bottom='#ffe8d6'),
          Rr(0.42, 0.62, 0.012, 0.18, '#6c757d'), P('KM', 0.42, 0.42, 0.09, box='#2d6a4f', color='#ffffff', at=Wd(46, 'kilometer'), sound='stamp'), E('🌵', 0.15, 0.6, 0.14)]),
     dict(at=S(47), bg='#f4a261', pattern='none', sparkles=False, transition='cut', items=[dict(type='sky', anim='fade', float=False, sfx=False, horizon=0.66, sun_x=0.8, sun_y=0.22, ground='#e76f51', top='#4cc9f0', mid='#90e0ef', bottom='#ffe8d6'),
          Rr(0.5, 0.8, 1.2, 0.12, '#495057', anim='fade'), dict(type='car', x=0.5, y=0.72, s=0.3, xs=[(S(47), 0.9), (S(48), 0.25)], sound='engine_pass'),
          E('🧮', 0.5, 0.35, 0.1, at=Wd(47, 'math'), wobble=15, wobble_hz=4), E('😵‍💫', 0.68, 0.3, 0.08, at=Wd(47, 'highway'), sound='boing')]),
     dict(at=S(48), bg='#f4a261', pattern='none', sparkles=False, transition='cut', items=[dict(type='sky', anim='fade', float=False, sfx=False, horizon=0.66, sun_x=0.8, sun_y=0.22, ground='#e76f51', top='#4cc9f0', mid='#90e0ef', bottom='#ffe8d6'),
          dict(type='tumbleweed', x=0.5, y=0.7, s=0.1, xs=[(S(48), 0.0), (S(49), 1.0)]), E('🗺️', 0.45, 0.35, 0.14, at=Wd(48, 'rest')), E('❌', 0.45, 0.35, 0.1, at=Wd(48, 'never'), sound='thud')]),
     dict(at=SN("The same historian"), bg='#f4a261', pattern='none', sparkles=False, transition='cut', items=[dict(type='sky', anim='fade', float=False, sfx=False, horizon=0.66, sun_x=0.8, sun_y=0.22, ground='#e76f51', top='#4cc9f0', mid='#90e0ef', bottom='#ffe8d6'),
          Rr(0.3, 0.62, 0.012, 0.18, '#6c757d', at=WN("The same historian", 'road')), P('KM', 0.3, 0.42, 0.08, box='#2d6a4f', color='#ffffff', at=WN("The same historian", 'kilometers'), sound='stamp'),
          E('😡', 0.55, 0.45, 0.12, at=WN("The same historian", 'upset'), sound='horn'), E('😤', 0.7, 0.5, 0.1, at=WN("The same historian", 'upset', 0.3)), E('🗑️', 0.3, 0.6, 0.1, at=WN("The same historian", 'dropped'), sound='thud')]),
     dict(at=SN("Americans will accept"), bg='#ffc8dd', pattern='dots', transition='cut', items=[E('🤠', 0.35, 0.45, 0.2, anim='bounce'), E('😱', 0.55, 0.32, 0.1, at=WN("Americans will accept", 'surprise'), sound='record_scratch'),
          M(expr='grin', pose='point', look=-1)]),
     dict(at=S(49), bg='#bde0fe', pattern='grid', transition='cut', items=[E('🐢', 0.2, 0.55, 0.14, xs=[(S(49), 0.15), (S(50), 0.4)]), E('🏁', 0.7, 0.45, 0.12, at=Wd(49, 'switch')), M(expr='sad', pose='shrug')]),
     dict(at=S(50), bg='#ffd6a5', pattern='rays', transition='zoom', items=[E('🏖️', 0.38, 0.5, 0.2), P('GUILTY', 0.38, 0.2, 0.08, at=Wd(50, 'guilty'), box=CORAL, rot=-8, sound='stamp'), M(expr='cool', pose='hips', spec=det)]),
     # 51-74 suspect 4 + Myth or Fact
     dict(at=S(51), bg='#2b2d42', pattern='none', sparkles=True, transition='whip', items=[P('SUSPECT #4', 0.4, 0.15, 0.06, box=SUN, rot=-3), E('❓', 0.4, 0.5, 0.26, at=Wd(51, 'four'), wobble=8, wobble_hz=2, sound='choir'),
          M(expr='wow', pose='up', spec=det)]),
     dict(at=S(52), bg='#8338ec', pattern='rays', transition='zoom', items=[P('MYTH OR FACT?', 0.42, 0.42, 0.09, rot=-5, sound='record_scratch'), M(expr='grin', pose='point', look=-1)]),
     dict(at=S(53), bg='#8338ec', pattern='dots', transition='cut', items=[P('MYTH OR FACT?', 0.42, 0.13, 0.05), E('🇺🇸', 0.3, 0.48, 0.18), E('📏', 0.52, 0.48, 0.16, at=Wd(53, 'metric')),
          E('🚫', 0.52, 0.48, 0.16, at=Wd(53, 'not'), anim='fade'), M(expr='think', pose='think')]),
     dict(at=S(54), bg='#ffbe0b', pattern='dots', transition='cut', items=[E('🤔', 0.42, 0.45, 0.24, out=S(55, -3.5)),
          E('3️⃣', 0.42, 0.45, 0.26, at=S(55, -3.5), out=S(55, -2.4), sound='tap'), E('2️⃣', 0.42, 0.45, 0.26, at=S(55, -2.4), out=S(55, -1.3), sound='tap'),
          E('1️⃣', 0.42, 0.45, 0.26, at=S(55, -1.3), out=S(55, -0.15), sound='tap'), M(expr='think', pose='think')]),
     dict(at=S(55), bg=CORAL, pattern='rays', transition='cut', items=[P('MYTH!', 0.42, 0.22, 0.12, at=Wd(55, 'myth'), rot=-6), E('❌', 0.42, 0.55, 0.2, at=Wd(55, 'myth'), sound='record_scratch'), M(expr='cool', pose='hips')]),
     dict(at=S(56), bg='#ffc8dd', pattern='dots', transition='cut', items=[M(x=0.42, s=0.26, expr='sad', pose='shrug', kf={'red': [(None, 0), (Wd(56, 'admit'), 1)]}), E('😅', 0.68, 0.32, 0.1, at=Wd(56, 'fact'), sound='boing')]),
     dict(at=S(57), bg='#e9edc9', pattern='grid', transition='slice', items=[P('1866', 0.3, 0.15, 0.06, at=Wd(57, '1866'), box=SUN), E('📏', 0.3, 0.48, 0.16), E('✅', 0.45, 0.38, 0.1, at=Wd(57, 'legal'), sound='ding'),
          M(expr='happy', pose='present')]),
     dict(at=S(58), bg='#bde0fe', pattern='grid', transition='cut', items=[P('1875', 0.3, 0.15, 0.06, at=Wd(58, '1875'), box=SUN), E('🤝', 0.32, 0.48, 0.18, at=Wd(58, 'signed'), sound='stamp'), E('📜', 0.55, 0.45, 0.12, at=Wd(58, 'Treaty')),
          M(expr='happy', pose='point', look=-1)]),
     dict(at=S(59), bg='#e9edc9', pattern='grid', transition='cut', items=[P('1893', 0.3, 0.15, 0.06, at=Wd(59, '1893'), box=SUN), E('🇺🇸', 0.22, 0.48, 0.14), E('➡️', 0.38, 0.48, 0.08, at=Wd(59, 'switched')),
          E('📏', 0.52, 0.42, 0.12, at=Wd(59, 'meter'), sound='pop'), E('⚖️', 0.64, 0.55, 0.1, at=Wd(59, 'kilogram'), sound='pop'), M(expr='wow', pose='up')]),
     dict(at=S(60), bg=CREAM, pattern='grid', transition='cut', items=[E('📐', 0.25, 0.45, 0.14, at=Wd(60, 'yard')), E('🔗', 0.4, 0.45, 0.08, at=Wd(60, 'defined'), sound='ding'), E('📏', 0.55, 0.45, 0.14, at=Wd(60, 'metric')),
          M(expr='grin', pose='present')]),
     dict(at=SN("But here's why nobody noticed"), bg='#2b2d42', pattern='none', sparkles=True, transition='cut', items=[E('🏛️', 0.32, 0.45, 0.18), E('🔒', 0.45, 0.32, 0.08, at=WN("But here's why nobody noticed", 'office'), sound='tick'),
          E('🙈', 0.6, 0.45, 0.12, at=WN("But here's why nobody noticed", 'nobody')), M(expr='smug', pose='nono')]),
     dict(at=SN("Shopkeepers kept selling"), bg='#ffe8d6', pattern='grid', transition='cut', items=[E('🏪', 0.22, 0.45, 0.16), E('📏', 0.5, 0.62, 0.18, at=WN("Shopkeepers kept selling", 'metric'), sound='pop'),
          E('⚖️', 0.5, 0.38, 0.14, at=WN("Shopkeepers kept selling", 'pound'), ys=[(WN("Shopkeepers kept selling", 'pound'), 0.0), (WN("Shopkeepers kept selling", 'shoulders'), 0.03)]), M(expr='grin', pose='present')]),
     dict(at=S(61), bg='#1d3557', pattern='none', sparkles=True, transition='slice', items=[P('1959', 0.42, 0.13, 0.06, box=SUN),
          *[E(f, 0.14 + 0.12 * i, 0.45, 0.09, at=Wd(61, 'United' if i == 0 else 'five', 0.15 * i), sound='tick') for i, f in enumerate(['🇺🇸', '🇬🇧', '🇨🇦', '🇦🇺', '🇳🇿', '🇿🇦'])],
          (dict(type='counter', x=0.42, y=0.68, size=0.06, to=0.9144, decimals=4, dur=1.2, at=Wd(61, 'zero'), suffix=' m', box='#ffffff', color='#1b1712') if lang == 'en' else P('0,9144 m', 0.42, 0.68, 0.06, at=Wd(61, 'zero'), rot=0, sound='ding'))]),
     dict(at=S(62), bg=SUN, pattern='rays', transition='zoom', items=[P('1 in = 2.54 cm', 0.42, 0.42, 0.08 if lang == 'en' else 0.065, at=Wd(62, 'inch'), rot=-3, sound='ding'), M(expr='wow', pose='up')]),
     dict(at=S(63), bg='#2b2d42', pattern='none', sparkles=True, transition='cut', items=[E('📏', 0.35, 0.48, 0.2), E('🤫', 0.58, 0.35, 0.12, at=Wd(63, 'secretly'), sound='steam'), M(expr='smug', pose='nono')]),
     dict(at=S(64), bg='#f4a261', pattern='stripes', transition='cut', items=[E('📏', 0.42, 0.55, 0.22, anim='bounce'), E('🤠', 0.42, 0.28, 0.14, at=Wd(64, 'cowboy'), ys=[(Wd(64, 'cowboy'), -0.3), (Wd(64, 'hat'), 0.0)], sound='boing'),
          M(expr='grin', pose='cheer')]),
     dict(at=S(65), bg=MINT, pattern='dots', transition='whip', items=[E('➡️', 0.42, 0.45, 0.18, xs=[(S(65), 0.2), (S(66), 0.7)], sound='whoosh'), M(expr='grin', pose='point', look=-1)]),
     dict(at=S(66), bg='#caf0f8', pattern='grid', transition='cut', items=[E('🩺', 0.25, 0.42, 0.14, at=Wd(66, 'doctor')), E('🌡️', 0.45, 0.4, 0.1, at=Wd(66, 'metric'), sound='ding'), E('💊', 0.6, 0.55, 0.08, at=Wd(66, 'time')),
          M(expr='happy', pose='present')]),
     dict(at=S(67), bg='#ffe8d6', pattern='grid', transition='cut', items=[E('🛒', 0.2, 0.55, 0.16), E('🧃', 0.38, 0.4, 0.1, at=Wd(67, 'milliliters'), sound='pop'), E('🥫', 0.5, 0.4, 0.1, at=Wd(67, 'grams'), sound='pop'),
          E('🥛', 0.62, 0.4, 0.1, at=Wd(67, 'quarts'), sound='pop'), M(expr='happy', pose='point', look=-1)]),
     dict(at=S(68), bg='#ff006e', pattern='rays', transition='zoom', items=[E('🥤', 0.38, 0.5, 0.26, anim='bounce', at=Wd(68, 'soda'), sound='sip'), P('2 LITERS', 0.38, 0.17, 0.07, at=Wd(68, 'Two'), rot=-4),
          dict(type='confetti', at=Wd(68, 'party')), M(expr='cool', pose='hips')]),
     dict(at=S(69), bg='#3a86ff', pattern='stripes', transition='cut', items=[P('HYBRID', 0.42, 0.15, 0.07, at=Wd(69, 'hybrid'), box=SUN), E('📏', 0.3, 0.5, 0.14, at=Wd(69, 'both')), E('🦶', 0.55, 0.5, 0.14, at=Wd(69, 'both', 0.2)),
          E('🔀', 0.42, 0.5, 0.08, at=Wd(69, 'every'), sound='whoosh_soft'), M(expr='happy', pose='present')]),
     dict(at=S(70), bg=CREAM, pattern='dots', transition='slice', items=[E('🇺🇸', 0.22, 0.45, 0.14, at=Wd(70, 'United'), sound='tick'), E('🇱🇷', 0.42, 0.45, 0.14, at=Wd(70, 'Liberia'), sound='tick'),
          E('🇲🇲', 0.62, 0.45, 0.14, at=Wd(70, 'Myanmar'), sound='tick'), M(expr='think', pose='think')]),
     dict(at=S(71), bg='#cdb4db', pattern='dots', transition='cut', items=[E('🧶', 0.4, 0.45, 0.22, spin=20, at=Wd(71, 'complicated'), sound='boing'), M(expr='think', pose='shrug')]),
     dict(at=S(72), bg='#457b9d', pattern='grid', transition='cut', items=[E('🇬🇧', 0.2, 0.3, 0.12), Rr(0.38, 0.5, 0.2, 0.14, '#2d6a4f', at=Wd(72, 'road')), E('🛣️', 0.38, 0.5, 0.08, at=Wd(72, 'miles'), sound='pop'),
          E('🍺', 0.62, 0.48, 0.14, at=Wd(72, 'beer'), sound='sip'), M(expr='grin', pose='present')]),
     dict(at=S(73), bg='#f4a261', pattern='rays', transition='zoom', items=[E('🇺🇸', 0.4, 0.55, 0.2), E('🤠', 0.4, 0.28, 0.2, at=Wd(73, 'biggest'), anim='bounce', sound='boing'), M(expr='grin', pose='cheer')]),
     dict(at=S(74), bg='#2b2d42', pattern='none', sparkles=True, transition='cut', items=[E('🇺🇸', 0.38, 0.5, 0.2), P('GUILTY', 0.38, 0.2, 0.08, at=Wd(74, 'guilty'), box=CORAL, rot=-8, sound='stamp'),
          E('🫢', 0.6, 0.35, 0.1, at=Wd(74, 'telling')), M(expr='smug', pose='hips', spec=det)]),
     # 75-78 case review
     dict(at=S(75), bg='#ffd166', pattern='stripes', transition='whip', items=[P('CASE REVIEW', 0.4, 0.2, 0.07, rot=-3, sound='stamp'), E('📁', 0.4, 0.55, 0.2, anim='bounce'), M(expr='smug', pose='show', spec=det)]),
     dict(at=S(76), bg=CREAM, pattern='grid', transition='cut', items=[*[E(e, 0.16 + 0.17 * i, 0.48, 0.13, at=Wd(76, 'suspects', 0.15 * i), sound='tick') for i, e in enumerate(['🏴‍☠️', '💰', '📜', '🇺🇸'])],
          M(expr='happy', pose='present', spec=det)]),
     dict(at=S(77), bg=CREAM, pattern='grid', transition='cut', items=[dict(type='list', x=0.1, y=0.2, size=0.045, gap=2.2, items=[tr(x) for x in ['Pirates', 'Money', 'No deadline']], bullet=None,
          ats=[Wd(77, 'Pirates'), Wd(77, 'Money'), Wd(77, 'relaxed')]), E('🏴‍☠️', 0.5, 0.2, 0.08, at=Wd(77, 'Pirates')), E('💰', 0.5, 0.4, 0.08, at=Wd(77, 'Money')),
          E('📜', 0.5, 0.6, 0.08, at=Wd(77, 'relaxed')), M(expr='happy', pose='present', spec=det)]),
     dict(at=S(78), bg='#1d3557', pattern='none', sparkles=True, transition='cut', items=[E('📏', 0.4, 0.6, 0.2), E('🦶', 0.4, 0.3, 0.12, at=Wd(78, 'holding'), sound='ding'), M(expr='grin', pose='present')]),
     # 79-84 the risk: back to the spacecraft
     dict(at=S(79), bg='#ff9f1c', pattern='dots', transition='zoom', items=[E('⚠️', 0.4, 0.45, 0.2, at=Wd(79, 'problem'), sound='tick'), M(expr='think', pose='think')]),
     dict(at=S(80), bg=NIGHT, pattern='none', sparkles=True, transition='whip', items=[C(0.7, 0.5, 0.36, '#c1440e', anim='fade'), E('🛰️', 0.3, 0.3, 0.14, at=Wd(80, 'spacecraft'), spin=20, sound='whoosh'),
          M(x=0.14, expr='smug', pose='point', look=1)]),
     dict(at=SN("It launched from Cape"), bg=NIGHT, pattern='none', sparkles=True, transition='cut', items=[E('🌴', 0.15, 0.62, 0.12), E('🚀', 0.32, 0.62, 0.14, at=WN("It launched from Cape", 'launched'), ys=[(WN("It launched from Cape", 'launched'), 0.0), (S(81), -0.5)], sound='whoosh'),
          P('1998', 0.55, 0.2, 0.06, at=WN("It launched from Cape", 'December'), box=SUN), M(expr='wow', pose='up')]),
     dict(at=S(81), bg=NIGHT, pattern='none', sparkles=True, transition='cut', items=[C(0.78, 0.5, 0.24, '#c1440e', anim='fade'), C(0.12, 0.5, 0.14, '#3a86ff', anim='fade'),
          E('🛰️', 0.15, 0.4, 0.09, xs=[(S(81), 0.18), (S(82), 0.68)], spin=10), dict(type='counter', x=0.45, y=0.72, size=0.06, to=9, dur=1.4, at=Wd(81, 'nine'), suffix=tr('+ months'), box='#ffffff', color='#1b1712')]),
     dict(at=SN("The software on the ground"), bg='#1d3557', pattern='grid', transition='cut', items=[E('🖥️', 0.2, 0.55, 0.14, at=WN("The software on the ground", 'ground')), E('🦶', 0.2, 0.3, 0.08, at=WN("The software on the ground", 'English'), sound='pop'),
          E('🛰️', 0.6, 0.4, 0.14, at=WN("The software on the ground", 'spacecraft')), E('📏', 0.6, 0.62, 0.08, at=WN("The software on the ground", 'metric'), sound='pop'), M(expr='think', pose='think')]),
     dict(at=SN("That mismatch threw off"), bg=NIGHT, pattern='none', sparkles=True, transition='cut', items=[C(0.75, 0.5, 0.3, '#c1440e', anim='fade'),
          E('🛰️', 0.15, 0.4, 0.1, xs=[(SN("That mismatch threw off"), 0.15), (WN("That mismatch threw off", 'close'), 0.62)], spin=30, sound='whoosh'), E('🔥', 0.62, 0.42, 0.12, at=WN("That mismatch threw off", 'Mars'), sound='steam')]),
     dict(at=S(82), bg='#2b2d42', pattern='none', sparkles=False, transition='cut', items=[E('🐞', 0.3, 0.45, 0.14, at=Wd(82, 'error')), E('🔍', 0.5, 0.42, 0.12, at=Wd(82, 'catch')),
          E('❌', 0.5, 0.42, 0.14, at=Wd(82, 'failure'), sound='thud'), M(expr='sad', pose='shrug')]),
     dict(at=S(83), bg='#a2d2ff', pattern='dots', transition='cut', items=[E('🦶', 0.22, 0.42, 0.12, at=Wd(83, 'two')), E('📏', 0.6, 0.42, 0.12, at=Wd(83, 'two', 0.2)), E('💬', 0.41, 0.3, 0.1, at=Wd(83, 'translate'), sound='pop'),
          E('💥', 0.41, 0.5, 0.16, at=Wd(83, 'enough'), sound='thud'), M(expr='wow', pose='up')]),
     dict(at=S(84), bg=CORAL, pattern='stripes', transition='cut', items=[P('RISKY HYBRID', 0.42, 0.2, 0.07, at=Wd(84, 'risky'), rot=-3), E('⚠️', 0.42, 0.55, 0.18, at=Wd(84, 'risky'), wobble=8, wobble_hz=3, sound='tick'),
          M(expr='think', pose='think')]),
     # 85-91 future, answer, one ask
     dict(at=S(85), bg='#5a189a', pattern='none', sparkles=True, transition='zoom', items=[E('🔮', 0.4, 0.48, 0.22, anim='bounce', sound='choir'), E('🇺🇸', 0.4, 0.25, 0.08), M(expr='think', pose='think')]),
     dict(at=S(86), bg='#5a189a', pattern='none', sparkles=True, transition='cut', items=[E('⏳', 0.35, 0.48, 0.2, spin=30, at=Wd(86, 'centuries'), sound='tick'), E('🐌', 0.58, 0.6, 0.1, at=Wd(86, 'project'), xs=[(Wd(86, 'project'), 0.55), (S(87), 0.7)]),
          M(expr='sad', pose='shrug')]),
     dict(at=S(87), bg=SUN, pattern='rays', transition='zoom', items=[E('🇺🇸', 0.3, 0.48, 0.18), E('📏', 0.52, 0.48, 0.16, at=Wd(87, 'metric')), E('❓', 0.42, 0.22, 0.12, at=Wd(87, 'why'), sound='tick'), M(expr='think', pose='think')]),
     dict(at=S(88), bg=MINT, pattern='rays', transition='cut', items=[P('IT DOES!', 0.42, 0.17, 0.08, at=Wd(88, 'does'), rot=-4, sound='ding'), E('🏴‍☠️', 0.22, 0.55, 0.12, at=Wd(88, 'pirates'), sound='pop'),
          E('💰', 0.42, 0.55, 0.12, at=Wd(88, 'expensive'), sound='pop'), E('⏰', 0.62, 0.55, 0.12, at=Wd(88, 'deadline'), sound='pop'), M(expr='grin', pose='cheer')]),
     dict(at=S(89), bg='#ffafcc', pattern='dots', transition='cut', items=[E('🧠', 0.38, 0.45, 0.2, anim='bounce'), dict(type='halo', x=0.38, y=0.25, s=0.12, at=Wd(89, 'more'), sound='choir'), M(expr='grin', pose='hips')]),
     dict(at=S(90), bg='#8338ec', pattern='stripes', transition='zoom', items=[M(x=0.42, s=0.26, expr='grin', pose='point', look=1)]),
     dict(at=S(91), bg=SUN, pattern='rays', transition='cut', items=[E('💬', 0.38, 0.42, 0.22, anim='bounce', sound='pop'), P('RENAME ONE UNIT', 0.38, 0.42, 0.045, at=Wd(91, 'rename'), rot=-3),
          E('✏️', 0.6, 0.6, 0.08, at=Wd(91, 'comments'), wobble=20, wobble_hz=6), M(expr='grin', pose='point', look=-1)]),
    ]
    return dict(format='long', mascots={'host': {'shirt': shirt, 'hair': '#2b1a12'}}, music={'level': 0.1}, sting=False, scenes=sc)

if __name__ == '__main__':
    import sys
    LANG = sys.argv[1] if len(sys.argv) > 1 else 'en'
    json.dump(build(LANG), open(f'videos/metric_{LANG}/scenes.json', 'w'), ensure_ascii=False, indent=0)
    print('ok', LANG)
