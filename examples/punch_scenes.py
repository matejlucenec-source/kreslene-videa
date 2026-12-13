"""Scenes for 'How hard can a human punch?' (long 16:9, Nori), both languages: python3 examples/punch_scenes.py en|sk
Anchored on sentence numbers 0-106 (EN and SK scripts aligned 1:1). Trend: Joshua beat Fury (Cardiff, 12 Dec 2026).
Real people only as generic cartoon boxers (no likeness, no names on screen). No blood, no injuries shown.
New props (props2.py 2026-12-13): mallet, pendulum (ballistic target), dummy (crash-test head), mantis (peacock mantis shrimp).
Sources: Atha et al. 1985 BMJ; Walilko, Viano & Bir 2005 BJSM; Stewart et al. 2025 Bioengineering; Sha & Chiu 2026 Sensors;
Hanell & Rostami 2020 Front Neurol; Schwartz et al. 1986 J Neurosurg; McIntosh & Patton 2015 BJSM; Patek & Caldwell 2005 JEB.
"""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAVY, ARENA, NIGHT, LAB = '#14213d', '#10002b', '#0b0d1f', '#e9ecef'
TR = {'13 LB MALLET': '6 KG KLADIVO', '13 LB · 20 MPH': '6 KG · 32 KM/H', '20 MPH': '32 KM/H', '4,096 N': '4 096 N', '0.4 TON': '0,4 TONY', '14 MS': '14 MS', '1985': '1985',
      'PEAK FORCE': 'MAX. SILA', '3,427 N': '3 427 N', 'AVERAGE PUNCH': 'PRIEMERNÝ ÚDER', '9 M/S': '9 M/S', 'HAND SPEED': 'RÝCHLOSŤ PÄSTE',
      '~3 KG': '~3 KG', 'EFFECTIVE MASS': 'EFEKTÍVNA HMOTNOSŤ', 'MYTH OR FACT?': 'MÝTUS ALEBO FAKT?', 'MYTH!': 'MÝTUS!', 'TRY IT YOURSELF': 'VYSKÚŠAJ SI TO',
      'SUBSCRIBE': 'ODBERAŤ', 'LEGS TIRED': 'UNAVENÉ NOHY', 'EVERY PUNCH WEAKER': 'KAŽDÝ ÚDER SLABŠÍ', 'FEET': 'NOHY', 'HIPS': 'BOKY', 'ARM': 'RUKA',
      'AIR ONLY!': 'LEN DO VZDUCHU!', 'SPIN': 'OTOČENIE', 'PUSH': 'NÁRAZ', '6,320 N': '6 320 N', 'TO THE HEAD': 'NA HLAVU', 'NOT PROVEN': 'NEDOKÁZANÉ',
      '1,501 N': '1 501 N', '0.4 MS': '0,4 MS', '×4': '×4', '× THOUSANDS': '× TISÍCE', 'BODY WEIGHT': 'VLASTNÁ VÁHA', '~HALF': '~POLOVICA',
      'HEADGUARD': 'PRILBA', 'ROUND ': 'KOLO ', '36 MIN': '36 MIN', 'DOCTOR!': 'K LEKÁROVI!', '?': '?', 'SHRIMP WINS': 'KREVETA VYHRÁVA',
      '~4,000 N': '~4 000 N', 'CLUB': 'PALIČKA'}

def build(lang='en'):
    tr = (lambda s: s) if lang == 'en' else (lambda s: TR.get(s, s)); shirt = '#1fd5ff' if lang == 'en' else '#ffbe0b'
    words = json.load(open(f'videos/punch_{lang}/audio/vo.words.json', encoding='utf8'))
    span = {}
    for w in words: a, b = span.get(w['sent'], (w['s'], w['e'])); span[w['sent']] = (min(a, w['s']), max(b, w['e']))
    def F(n, frac=0.0, plus=0.0): a, b = span[n]; return {'sent': n, 'plus': round((b - a) * frac + plus, 3)}
    S = lambda n: {'sent': n}
    M = lambda **k: dict(type='mascot', **{'x': 0.86, 'y': 0.98, 's': 0.17, **k})
    P = lambda who, x, **k: dict(type='mascot', who=who, x=x, **{'y': 0.98, 's': 0.15, 'talk': False, **k})
    E = lambda e, x, y, s, **k: dict(type='emoji', e=e, x=x, y=y, s=s, **k)
    PU = lambda text, x, y, size=0.06, **k: dict(type='punch', text=tr(text), x=x, y=y, size=size, **{'box': '#ffffff', **k})
    HUD = lambda value, label, x=0.5, y=0.14, **k: dict(type='hud', x=x, y=y, value=tr(value), label=tr(label), **k)
    G = lambda **k: dict(type='glove', **{'x': 0.3, 'y': 0.45, 's': 0.25, **k})
    RING = lambda **k: dict(type='ring', y=0.74, **k)
    MAL = lambda **k: dict(type='mallet', **{'x': 0.2, 'y': 0.7, 's': 0.38, **k})
    PEN = lambda **k: dict(type='pendulum', **{'x': 0.45, 'y': 0.62, 's': 0.55, **k})
    DUM = lambda **k: dict(type='dummy', **{'x': 0.55, 'y': 0.5, 's': 0.45, **k})
    MAN = lambda **k: dict(type='mantis', **{'x': 0.4, 'y': 0.55, 's': 0.55, **k})
    SK = lambda **k: dict(type='topskull', **{'x': 0.42, 'y': 0.5, 's': 0.32, 'deg': 75, **k})
    ROOM = lambda kind, **k: dict(type='room', kind=kind, **k)
    DR = lambda kind, pts, **k: dict(type='draw', kind=kind, pts=pts, **{'color': '#ffbe0b', **k})
    sc = []
    def add(a, b, items, bg=NAVY, **k):   # one scene from sentence a to the end of sentence b
        if items and items[0].get('type') == 'mascot' and items[0].get('x') == 0.88 and items[0].get('s') == 0.14: items = items[1:] + items[:1]   # talking Nori on top
        cam = k.pop('cam', None) or {'z': [(S(a), 1.0), (F(b, 1.0), 1.07)]}
        sc.append(dict(**({'at': S(a)} if a else {}), bg=bg, pattern=k.pop('pattern', 'none'), sparkles=k.pop('sparkles', False), items=items, cam=cam, **k))
    def at(n, frac):   # a scene that starts mid-sentence
        return F(n, frac)
    def addm(start, b, items, bg=NAVY, **k):
        cam = k.pop('cam', None) or {'z': [(start, 1.0), (F(b, 1.0), 1.07)]}
        sc.append(dict(at=start, bg=bg, pattern=k.pop('pattern', 'none'), sparkles=k.pop('sparkles', False), items=items, cam=cam, **k))
    X = 'cut'
    # 0 HOOK frame 0: the padded mallet mid-swing at Nori's head, impact star, one big text
    add(0, 0, [MAL(x=0.16, y=0.72, s=0.42, angle=-75, arc=70, instant=True, kf={'swing': [(None, 0.35), (F(0, 0.45), 1)], 'hit': [(F(0, 0.45), 0), (F(0, 0.55), 1), (F(0, 0.95), 0)]}, sound='thud'),
               M(x=0.72, s=0.22, pose='up', expr='wow', instant=True), PU('13 LB · 20 MPH', 0.4, 0.16, 0.065, instant=True, rot=-3, box='#ffbe0b')], bg=ARENA,
        shake_at=[F(0, 0.5)], punch_at=[(F(0, 0.5), 0.1)])
    add(1, 1, [ROOM('lab'), P('sci', 0.3, s=0.2, pose='present', expr='happy', talk=True), dict(type='scroll', x=0.62, y=0.42, s=0.16, kf={'open': [(S(1), 0), (F(1, 0.5), 1)]}, sound='crinkle'),
               M(x=0.88, s=0.16, pose='point', look=-1, expr='smug')], transition='whip')
    add(2, 2, [dict(type='underwater', instant=True), MAN(x=0.3, y=0.5, s=0.45, kf={'strike': [(F(2, 0.7), 0), (F(2, 0.78), 1)], 'cav': [(F(2, 0.78), 0), (F(2, 1.0), 1)]}), E('❓', 0.3, 0.2, 0.07, at=F(2, 0.6), sound='boing'),
               M(x=0.8, s=0.2, pose='think', expr='think', look=-1)], bg='#0077b6', transition='zoom')
    add(3, 4, [ROOM('studio'), M(x=0.5, s=0.22, pose=[(S(3), 'wave'), (F(3, 0.4), 'talk'), (S(4), 'nono')], expr=[(S(3), 'grin'), (S(4), 'smug')]),
               G(x=0.2, y=0.42, s=0.14, angle=-20, at=S(4), kf={'punch': [(F(4, 0.3), 0), (F(4, 0.45), 0.4)]})], transition='zoom')
    add(5, 5, [RING(), P('blue', 0.3, s=0.2, pose='cheer', expr='grin'), P('red', 0.7, s=0.2, pose='shrug', expr='sad', flip=True),
               dict(type='confetti', at=F(5, 0.5)), G(x=0.27, y=0.33, s=0.12, angle=-60, color='#3a86ff')], bg=ARENA, transition='whip')
    add(6, 6, [RING(), P('blue', 0.32, s=0.19, pose='point', expr='angry'), P('red', 0.68, s=0.19, pose='point', expr='mad', flip=True),
               G(x=0.36, y=0.45, s=0.12, color='#3a86ff', kf={'punch': [(F(6, 0.2), 0), (F(6, 0.3), 1), (F(6, 0.45), 0)]}),
               G(x=0.64, y=0.44, s=0.12, facing=-1, kf={'punch': [(F(6, 0.5), 0), (F(6, 0.6), 1), (F(6, 0.75), 0)]}),
               dict(type='counter', x=0.5, y=0.12, to=12, prefix=tr('ROUND '), size=0.07, dur=1.6, at=F(6, 0.1), box='#ffffff', color='#1b1712')], bg=ARENA, transition=X,
        punch_at=[(F(6, 0.3), 0.05), (F(6, 0.6), 0.05)])
    add(7, 8, [ROOM('studio'), M(x=0.4, s=0.22, pose=[(S(7), 'think'), (S(8), 'cheer')], expr=[(S(7), 'think'), (S(8), 'grin')]),
               dict(type='timer', x=0.75, y=0.4, s=0.18, kf={'run': [(S(8), 0), (F(8, 1.0), 0.3)]}, at=S(8), sound='tick')], transition='wipe')
    # Bruno and the pendulum (1985)
    add(9, 9, [ROOM('lab'), P('sci', 0.2, s=0.18, pose='present', expr='happy', talk=True), P('boxer', 0.55, s=0.2, pose='hips', expr='grin'), G(x=0.6, y=0.6, s=0.1, angle=-80, color='#3a86ff'),
               PU('1985', 0.8, 0.15, 0.07, box='#e9d8a6', at=F(9, 0.1), sound='ding')], transition='whip')
    add(10, 10, [ROOM('lab'), PEN(x=0.5, y=0.62, s=0.55, kf={'swing': [(S(10), 0.2), (F(10, 0.5), -0.2), (F(10, 1.0), 0.15)]}), E('🙅', 0.2, 0.3, 0.07, at=S(10), sound='pop')],
        transition='zoom', cam={'z': [(S(10), 1.1), (F(10, 1.0), 1.0)]})
    add(11, 11, [ROOM('lab'), P('boxer', 0.25, s=0.2, pose='point', expr='angry'), G(x=0.32, y=0.6, s=0.12, color='#3a86ff', kf={'punch': [(F(11, 0.15), 0), (F(11, 0.28), 1)], 'hit': [(F(11, 0.28), 0), (F(11, 0.35), 1), (F(11, 0.6), 0)]}),
                 PEN(x=0.62, y=0.62, s=0.5, kf={'swing': [(F(11, 0.28), 0), (F(11, 0.4), 1), (F(11, 0.8), 0.4), (F(11, 1.0), 0.8)], 'meter': [(F(11, 0.6), 0), (F(11, 0.9), 1)]}), dict(type='scope', x=0.9, y=0.3, s=0.12, amp=0.8, at=F(11, 0.6))],
        transition=X, shake_at=[F(11, 0.3)])
    add(12, 13, [ROOM('lab'), P('boxer', 0.18, s=0.2, pose='point', expr='angry'), G(x=0.22, y=0.6, s=0.12, color='#3a86ff', kf={'punch': [(F(13, 0.2), 0), (F(13, 0.8), 1)]}),
                 DR('arrow', [[0.3, 0.42], [0.62, 0.42]], at=F(13, 0.4), color='#ff006e'), HUD('0.49 M' if lang == 'en' else '0,49 M', '0.1 S' if lang == 'en' else '0,1 S', x=0.5, y=0.2, at=F(13, 0.6), sound='ding'),
                 PEN(x=0.75, y=0.62, s=0.45)], transition='zoom')
    add(14, 14, [M(x=0.88, s=0.14, pose=[(F(14, 0.000), 'talk'), (F(14, 0.125), 'point'), (F(14, 0.250), 'shrug'), (F(14, 0.375), 'present'), (F(14, 0.500), 'talk'), (F(14, 0.625), 'up'), (F(14, 0.750), 'point'), (F(14, 0.875), 'hips')], look=-1, expr='happy'), dict(type='road', y=0.78, speed=40), dict(type='car', x=0.35, y=0.7, s=0.22, xs=[(S(14), 0.1), (F(14, 1.0, 0.6), 0.6)], kf={'drive': [(S(14), 0), (F(14, 1.0), 1)]}), G(x=0.7, y=0.45, s=0.2, kf={'punch': [(S(14), 0), (F(14, 0.3), 1)]}),
                 PU('20 MPH', 0.5, 0.12, 0.07, box='#ffbe0b', at=F(14, 0.55), sound='ding')], bg='#a2d2ff', transition='whip',
        cam={'z': [(S(14), 1.0), (F(14, 1.0, 0.6), 1.12)], 'x': [(S(14), -0.03), (F(14, 1.0, 0.6), 0.03)]})
    add(15, 15, [dict(type='counter', x=0.5, y=0.42, to=4096, suffix=' N', sep=',' if lang == 'en' else ' ', size=0.16, dur=1.6, at=F(15, 0.02), box='#ffbe0b', color='#1b1712'),
                 G(x=0.15, y=0.75, s=0.2, kf={'hit': [(F(15, 0.8), 0), (F(15, 0.9), 1)]}), M(x=0.88, s=0.16, pose='up', expr='wow')], bg=ARENA, pattern='rays', transition='zoom', cam={'z': [(S(15), 1.12), (F(15, 1.0), 1.0)], 'x': [(S(15), 0.03), (F(15, 1.0), -0.02)]},
        punch_at=[(F(15, 0.85), 0.1)])
    add(16, 16, [dict(type='crate', x=0.5, y=0.12, s=0.25, label='400 KG', kf={'drop': [(F(16, 0.2), 0), (F(16, 0.45), 1)]}, ys=[(F(16, 0.2), 0.1), (F(16, 0.45), 0.62)], sound='thud'),
                 dict(type='bathscale', x=0.5, y=0.8, s=0.35, kf={'load': [(F(16, 0.45), 0), (F(16, 0.6), 1)]}), dict(type='timer', x=0.82, y=0.35, s=0.16, kf={'run': [(F(16, 0.5), 0), (F(16, 0.6), 0.04)]}, label='14 ms')],
        bg='#ffe8cc', transition='wipe', shake_at=[F(16, 0.47)])
    add(17, 17, [dict(type='head', x=0.42, y=0.45, s=0.42, expr='wow'), G(x=0.1, y=0.45, s=0.22, kf={'punch': [(F(17, 0.3), 0), (F(17, 0.5), 0.6)], 'hit': [(F(17, 0.5), 0), (F(17, 0.6), 1), (F(17, 0.9), 0)]}),
                 HUD('6,320 N', 'TO THE HEAD', x=0.6, y=0.15, at=F(17, 0.6), sound='ding'), M(x=0.9, s=0.14, pose='up', expr='wow')], bg='#3a0ca3', transition='zoom')
    add(18, 18, [ROOM('library'), P('sci', 0.3, s=0.2, pose='think', expr='think'), P('sci2', 0.62, s=0.2, pose='think', expr='think', flip=True), E('💡', 0.46, 0.25, 0.08, at=F(18, 0.7), sound='ding'), dict(type='crate', x=0.46, y=0.82, s=0.12, label='?')], transition='whip')
    add(19, 19, [MAL(x=0.2, y=0.75, s=0.5, angle=-90, arc=80, kf={'swing': [(F(19, 0.5), 0), (F(19, 0.85), 1)], 'hit': [(F(19, 0.85), 0), (F(19, 0.92), 1)]}),
                 PU('13 LB MALLET', 0.62, 0.12, 0.06, box='#ffbe0b', at=F(19, 0.35)), dict(type='scale', x=0.78, y=0.55, s=0.28, kf={'tip': [(F(19, 0.2), 0), (F(19, 0.4), -0.8)]})],
        bg=ARENA, transition=X, shake_at=[F(19, 0.87)])
    add(20, 21, [dict(type='scroll', x=0.35, y=0.45, s=0.3, kf={'open': [(S(20), 0), (F(20, 0.4), 1)]}), DR('underline', [[0.22, 0.55], [0.48, 0.55]], at=F(20, 0.6), color='#e63946'),
                 M(x=0.75, s=0.2, pose=[(S(20), 'point'), (S(21), 'shrug')], expr=[(S(20), 'smug'), (S(21), 'wow')], look=-1), dict(type='steamburst', x=0.75, y=0.4, s=0.1, at=F(21, 0.5), sound='steam')],
        bg='#e9d8a6', transition='zoom')
    # Detroit 2005 dummy
    add(22, 22, [RING(), P('boxer', 0.4, s=0.22, pose='hips', expr='smug'), E('🤔', 0.7, 0.3, 0.07, at=F(22, 0.5), sound='boing'), M(x=0.86, s=0.15, pose='think', expr='think', look=-1)], bg=ARENA, transition='whip')
    add(23, 23, [ROOM('lab'), *[P(w, 0.12 + i * 0.12, s=0.11 + i * 0.012, pose='hips', expr='grin', at=F(23, 0.3 + i * 0.07), sound='pop') for i, w in enumerate(['b1', 'b2', 'b3', 'b4', 'b5', 'b6', 'b7'])], dict(type='bathscale', x=0.93, y=0.9, s=0.1, kf={'load': [(F(23, 0.6), 0), (F(23, 0.9), 0.7)]})],
        transition='wipe', cam={'x': [(S(23), -0.03), (F(23, 1.0), 0.03)], 'z': [(S(23), 1.05), (F(23, 1.0), 1.05)]})
    add(24, 24, [M(x=0.88, s=0.14, pose=[(F(24, 0.000), 'talk'), (F(24, 0.125), 'point'), (F(24, 0.250), 'shrug'), (F(24, 0.375), 'present'), (F(24, 0.500), 'talk'), (F(24, 0.625), 'up'), (F(24, 0.750), 'point'), (F(24, 0.875), 'hips')], look=-1, expr='happy'), ROOM('lab'), DUM(x=0.5, y=0.48, s=0.5), DR('circle', [[0.4, 0.5], [0.09, 0.1]], at=F(24, 0.6), color='#e63946')], transition='zoom')
    add(25, 26, [ROOM('lab'), DUM(x=0.6, y=0.48, s=0.45, kf={'hit': [(F(25, 0.75), 0), (F(25, 0.82), 1), (F(26, 0.3), 0.6)]}), P('b4', 0.25, s=0.2, pose='point', expr='angry'),
                 G(x=0.33, y=0.5, s=0.12, color='#06d6a0', kf={'punch': [(F(25, 0.6), 0), (F(25, 0.78), 1), (F(25, 0.95), 0)]}), M(x=0.92, s=0.13, pose='shrug', expr='smug', at=S(26))],
        transition=X, shake_at=[F(25, 0.8)])
    add(27, 27, [ROOM('lab'), DUM(x=0.42, y=0.48, s=0.5, kf={'hit': [(F(27, 0.4), 0), (F(27, 0.5), 1), (F(27, 1.0), 0)]}), dict(type='scope', x=0.8, y=0.32, s=0.16, kf={'amp': [(F(27, 0.4), 0), (F(27, 0.5), 1)]}),
                 dict(type='phone', x=0.8, y=0.7, s=0.14, mode='rec')], transition='zoom')
    add(28, 29, [dict(type='counter', x=0.5, y=0.35, to=3427, suffix=' N', sep=',' if lang == 'en' else ' ', size=0.13, dur=1.2, at=F(28, 0.4), box='#ffffff', color='#1b1712'),
                 HUD('9 M/S', 'HAND SPEED', x=0.5, y=0.62, at=S(29), sound='ding'), G(x=0.15, y=0.82, s=0.16, kf={'punch': [(S(29), 0), (F(29, 0.4), 1)]}), M(x=0.88, s=0.15, pose='point', expr='happy', look=-1)],
        bg='#3a0ca3', transition='whip')
    add(30, 31, [RING(), P('b1', 0.25, s=0.13, pose='point', expr='happy'), P('b7', 0.7, s=0.22, pose='hips', expr='smug', flip=True, at=S(31), sound='thud'),
                 dict(type='timer', x=0.48, y=0.2, s=0.12, at=F(31, 0.5), label='= =')], bg=ARENA, transition='zoom')
    add(32, 33, [P('b7', 0.4, s=0.24, pose='point', expr='angry'), G(x=0.5, y=0.48, s=0.14, color='#9d0208'), DR('arrow', [[0.2, 0.65], [0.48, 0.5]], at=F(32, 0.4), color='#ff006e'),
                 HUD('~3 KG', 'EFFECTIVE MASS', x=0.5, y=0.15, at=S(33), sound='ding')], bg='#264653', transition='wipe')
    add(34, 35, [ROOM('studio'), G(x=0.32, y=0.45, s=0.2, kf={'punch': [(F(34, 0.3), 0), (F(34, 0.45), 0.5)]}), P('b7', 0.2, s=0.18, pose='point', expr='grin', at=F(34, 0.6), sound='pop'),
                 dict(type='bathscale', x=0.65, y=0.82, s=0.25, kf={'load': [(S(35), 0), (F(35, 0.5), 0.3)]}), M(x=0.88, s=0.15, pose='present', expr='happy', look=-1)], transition='zoom')
    add(36, 37, [ROOM('classroom'), dict(type='skeleton', x=0.2, y=0.92, s=0.55), M(x=0.5, s=0.22, pose=[(S(36), 'show'), (S(37), 'point')], expr=[(S(36), 'think'), (S(37), 'grin')]), E('✊', 0.28, 0.35, 0.08, at=F(36, 0.5), sound='pop')], transition='whip')
    # Myth or fact
    add(38, 38, [M(x=0.5, s=0.16, pose='cheer', expr='grin'), PU('MYTH OR FACT?', 0.5, 0.12, 0.07, box='#ffbe0b', rot=-4, sound='ding'), G(x=0.2, y=0.6, s=0.16, kf={'punch': [(F(38, 0.6), 0), (F(38, 0.75), 0.5)]})],
        bg='#ff006e', pattern='rays', transition='wipe')
    add(39, 39, [ROOM('classroom'), dict(type='skeleton', x=0.35, y=0.92, s=0.7), M(pose='think', expr='think'),
                 *[E(e, 0.7, 0.26, 0.14, at=F(39, 1.0, 0.25 + 1.1 * i), out=F(39, 1.0, 1.25 + 1.1 * i), anim='bounce', sound='tap') for i, e in enumerate(['3️⃣', '2️⃣', '1️⃣'])]],
        transition=X, cam={'z': [(S(39), 1.0), (F(39, 1.0, 3.6), 1.1)]})
    add(40, 41, [PU('MYTH!', 0.5, 0.12, 0.09, box='#ff006e', color='#ffffff', rot=-4, sound='record_scratch'), M(x=0.3, s=0.16, pose='cheer', expr='wow'),
                 DR('path', [[0.55, 0.75], [0.65, 0.55], [0.72, 0.6], [0.8, 0.4], [0.9, 0.35]], at=S(41), color='#ffffff', dur=0.6), E('💥', 0.9, 0.33, 0.06, at=F(41, 0.7), sound='pop')],
        bg='#ffbe0b', pattern='rays', transition='zoom')
    add(42, 43, [RING(), P('boxer', 0.45, s=0.26, pose=[(S(42), 'hips'), (F(43, 0.8), 'point')], expr='angry'),
                 DR('arrow', [[0.42, 0.95], [0.42, 0.75]], at=F(43, 0.1), color='#06d6a0'), DR('arrow', [[0.42, 0.75], [0.46, 0.58]], at=F(43, 0.3), color='#ffbe0b'),
                 DR('arrow', [[0.46, 0.58], [0.5, 0.45]], at=F(43, 0.55), color='#ff006e'), G(x=0.56, y=0.44, s=0.12, color='#3a86ff', kf={'punch': [(F(43, 0.8), 0), (F(43, 0.92), 1)]}),
                 PU('FEET', 0.2, 0.85, 0.045, box='#06d6a0', at=F(43, 0.1)), PU('HIPS', 0.2, 0.62, 0.045, box='#ffbe0b', at=F(43, 0.35)), PU('ARM', 0.75, 0.3, 0.045, box='#ff006e', color='#ffffff', at=F(43, 0.8))],
        bg=ARENA, transition=X, cam={'y': [(S(42), 0.08), (F(43, 1.0), -0.02)], 'z': [(S(42), 1.15), (F(43, 1.0), 1.0)]})
    add(44, 45, [ROOM('studio'), P('coach', 0.3, s=0.2, pose='present', expr='happy', talk=True), dict(type='ropes', x=0.65, y=0.5, s=0.4, kf={'pull': [(F(44, 0.3), 0), (F(44, 0.7), 1)]}),
                 P('sci', 0.85, s=0.17, pose='point', expr='grin', at=S(45), sound='pop', flip=True)], transition='wipe')
    add(46, 46, [ROOM('lab'), P('b3', 0.35, s=0.2, pose='point', expr='angry'), G(x=0.42, y=0.55, s=0.12, color='#06d6a0', kf={'punch': [(F(46, 0.4), 0), (F(46, 0.5), 1), (F(46, 0.6), 0)]}),
                 dict(type='scope', x=0.78, y=0.3, s=0.16, kf={'amp': [(F(46, 0.4), 0), (F(46, 0.5), 1)]}), dict(type='block', x=0.35, y=0.97, s=0.3, color='#adb5bd'),
                 DR('arrow', [[0.35, 0.99], [0.35, 0.88]], at=F(46, 0.75), color='#ffbe0b')], transition='zoom')
    add(47, 48, [ROOM('room', wall='#d8f3dc'), P('b3', 0.4, s=0.2, pose=[(S(47), 'up'), (S(48), 'shrug')], expr='sad', kf={'steam': [(F(47, 0.6), 0), (F(47, 0.8), 1)]}),
                 dict(type='timer', x=0.75, y=0.35, s=0.16, kf={'run': [(S(47), 0), (F(47, 1.0), 1)]}, label='9.5 min' if lang == 'en' else '9,5 min'),
                 PU('LEGS TIRED', 0.5, 0.1, 0.05, box='#ffbe0b', at=S(48)), E('🦵', 0.2, 0.6, 0.07, at=S(48), sound='pop')], transition='whip')
    add(49, 50, [ROOM('lab'), P('b3', 0.3, s=0.2, pose='point', expr='sad'), G(x=0.38, y=0.55, s=0.12, color='#06d6a0', kf={'punch': [(F(49, 0.3), 0), (F(49, 0.45), 0.5), (F(49, 0.6), 0)]}),
                 dict(type='scope', x=0.75, y=0.3, s=0.16, amp=0.2), DR('arrow', [[0.88, 0.25], [0.88, 0.45]], at=F(49, 0.6), color='#e63946'),
                 PU('EVERY PUNCH WEAKER', 0.55, 0.12, 0.045, box='#e63946', color='#ffffff', at=S(50), sound='thud')], transition=X)
    add(51, 51, [ROOM('lab'), P('b5', 0.35, s=0.22, pose='point', expr='angry'), dict(type='block', x=0.38, y=0.97, s=0.25, color='#ffbe0b'),
                 DR('circle', [[0.38, 0.93], [0.08, 0.04]], at=F(51, 0.6), color='#ff006e'), G(x=0.45, y=0.5, s=0.13, color='#9d0208', kf={'punch': [(F(51, 0.75), 0), (F(51, 0.85), 1)]}),
                 PU('24', 0.8, 0.15, 0.07, box='#ffffff', at=F(51, 0.1))], transition='wipe')
    add(52, 52, [RING(), P('boxer', 0.45, s=0.2, pose='point', expr='angry'), DR('circle', [[0.45, 0.95], [0.12, 0.05]], at=F(52, 0.6), color='#06d6a0'),
                 E('👀', 0.75, 0.3, 0.07, at=F(52, 0.6), sound='pop')], bg=ARENA, transition='zoom', cam={'y': [(S(52), 0.0), (F(52, 1.0), 0.1)], 'z': [(S(52), 1.0), (F(52, 1.0), 1.12)]})
    # Try it yourself
    add(53, 54, [ROOM('bedroom'), M(x=0.5, s=0.22, pose=[(S(53), 'cheer'), (S(54), 'present')], expr='grin'), PU('TRY IT YOURSELF', 0.5, 0.1, 0.06, rot=-4, at=F(53, 0.3), sound='ding'), dict(type='timer', x=0.82, y=0.4, s=0.13, at=S(54), kf={'run': [(S(54), 0), (F(54, 1.0), 0.2)]})], transition='wipe')
    add(55, 57, [ROOM('bedroom'), M(x=0.45, s=0.24, pose=[(S(55), 'down'), (F(55, 0.4), 'point'), (S(57), 'shrug')], expr=[(S(55), 'think'), (S(57), 'sad')]),
                 G(x=0.55, y=0.62, s=0.1, kf={'punch': [(F(55, 0.4), 0), (F(55, 0.7), 0.3), (F(56, 1.0, 1.0), 0), (F(56, 1.0, 2.0), 0.3)]}), E('😑', 0.75, 0.3, 0.06, at=S(57), sound='boing')],
        transition=X, cam={'z': [(S(55), 1.0), (F(57, 1.0), 1.1)]})
    add(58, 60, [ROOM('bedroom'), M(x=0.45, s=0.24, pose=[(S(58), 'down'), (F(58, 0.6), 'point'), (S(60), 'cheer')], expr=[(S(58), 'think'), (S(60), 'grin')]),
                 DR('arrow', [[0.42, 0.98], [0.45, 0.75]], at=F(58, 0.4), color='#06d6a0'), DR('arrow', [[0.45, 0.75], [0.55, 0.62]], at=F(58, 0.6), color='#ffbe0b'),
                 G(x=0.55, y=0.62, s=0.1, kf={'punch': [(F(58, 0.7), 0), (F(58, 0.85), 1), (F(59, 1.0, 1.0), 0), (F(59, 1.0, 1.6), 1)]}), E('⚡', 0.78, 0.4, 0.07, at=S(60), sound='ding')],
        transition=X, cam={'z': [(S(58), 1.1), (F(60, 1.0), 1.0)]})
    add(61, 61, [ROOM('room', wall='#ffe8d6'), M(x=0.35, s=0.22, pose='nono', expr='smug'), PU('AIR ONLY!', 0.62, 0.15, 0.06, box='#e63946', color='#ffffff', sound='record_scratch'),
                 P('kid', 0.75, s=0.14, pose='shrug', expr='wow', flip=True)], transition='whip')
    # subscribe ask
    add(62, 63, [dict(type='img', path=os.path.join(ROOT, 'assets', 'brand', 'logos', lang + '.png'), x=0.3, y=0.34, s=0.26, sticker=False, anim='bounce', sound='ding'),
                 dict(type='subbutton', x=0.3, y=0.66, s=0.34, text=tr('SUBSCRIBE'), kf={'press': [(F(62, 0.75), 0), (F(62, 0.85), 1)], 'bell': [(F(62, 0.85), 0), (F(62, 1.0), 1)]}),
                 M(x=0.75, s=0.2, pose=[(S(62), 'point'), (S(63), 'hips')], look=-1, expr='grin'), G(x=0.55, y=0.4, s=0.12, facing=-1, kf={'punch': [(F(62, 0.65), 0), (F(62, 0.75), 1)]})],
        bg='#e63946', pattern='rays', transition='whip', cam={'z': [(S(62), 1.0), (F(63, 1.0), 1.1)], 'x': [(S(62), 0.0), (F(63, 1.0), 0.02)]})
    # knockout
    add(64, 65, [RING(), P('boxer', 0.4, s=0.22, pose='hips', expr='smug'), dict(type='crate', x=0.7, y=0.6, s=0.18, label='400 KG'), M(x=0.88, s=0.15, pose=[(S(64), 'talk'), (S(65), 'nono')], expr='think', look=-1)],
        bg=ARENA, transition='zoom')
    add(66, 66, [M(x=0.88, s=0.14, pose=[(F(66, 0.000), 'talk'), (F(66, 0.125), 'point'), (F(66, 0.250), 'shrug'), (F(66, 0.375), 'present'), (F(66, 0.500), 'talk'), (F(66, 0.625), 'up'), (F(66, 0.750), 'point'), (F(66, 0.875), 'hips')], look=-1, expr='happy'), dict(SK(x=0.42, y=0.5, s=0.34), kf={'turn': [(F(66, 0.2), 0), (F(66, 0.45), 0.15), (F(66, 0.7), -0.1), (F(66, 0.95), 0)]}), DR('circle', [[0.42, 0.5], [0.2, 0.26]], at=F(66, 0.5), color='#4cc9f0'), dict(type='waterbottle', x=0.78, y=0.55, s=0.2, fill=0.8, at=F(66, 0.6), kf={'shake': [(F(66, 0.65), 0), (F(66, 0.8), 1), (F(66, 1.0), 0.3)]})],
        bg='#0b2545', transition='iris', iris_at=[0.42, 0.5], cam={'z': [(S(66), 1.0), (F(66, 1.0), 1.15)], 'x': [(S(66), 0.0), (F(66, 1.0), -0.04)]})
    add(67, 67, [dict(type='head', x=0.55, y=0.45, s=0.38, expr='wow'),
                 G(x=0.12, y=0.45, s=0.2, kf={'punch': [(F(67, 0.3), 0), (F(67, 0.48), 0.9)]}), PU('PUSH', 0.82, 0.15, 0.05, box='#ffffff', at=F(67, 0.55), sound='thud')], bg='#3a0ca3', transition='whip')
    add(68, 69, [M(x=0.88, s=0.14, pose=[(F(68, 0.000), 'talk'), (F(68, 0.125), 'point'), (F(68, 0.250), 'shrug'), (F(68, 0.375), 'present'), (F(68, 0.500), 'talk'), (F(68, 0.625), 'up'), (F(68, 0.750), 'point'), (F(68, 0.875), 'hips')], look=-1, expr='happy'), SK(x=0.5, y=0.48, s=0.36, kf={'turn': [(F(68, 0.5), 0), (F(68, 0.7), 1)], 'lag': [(F(68, 0.5), 0), (F(68, 0.85), 1)]}),
                 G(x=0.12, y=0.38, s=0.2, angle=-10, kf={'punch': [(F(68, 0.3), 0), (F(68, 0.55), 1)]}), PU('SPIN', 0.82, 0.15, 0.06, box='#ff4d6d', color='#ffffff', at=F(68, 0.7), sound='whoosh'),
                 DR('path', [[0.62, 0.78], [0.72, 0.7], [0.75, 0.55]], at=S(69), color='#ffbe0b')], bg='#0b2545', transition=X, shake_at=[F(68, 0.56)])
    add(70, 71, [ROOM('lab'), DUM(x=0.4, y=0.48, s=0.48, kf={'hit': [(F(70, 0.4), 0), (F(70, 0.5), 1), (F(70, 0.8), 0)], 'spin': [(F(70, 0.7), 0), (F(70, 0.85), 1), (F(71, 0.2), 0)]}),
                 dict(type='scope', x=0.78, y=0.3, s=0.16, amp=0.9), HUD('PUSH' if lang == 'en' else 'NÁRAZ', '58 G', x=0.66, y=0.66, at=F(70, 0.5)), P('doc', 0.9, s=0.13, pose='think', expr='think', at=S(71))],
        transition='zoom')
    add(72, 73, [SK(x=0.45, y=0.5, s=0.38, kf={'turn': [(S(72), 0), (F(72, 0.4), 1)], 'lag': [(S(72), 0), (F(72, 0.9), 1)]}), DR('path', [[0.3, 0.5], [0.4, 0.45], [0.5, 0.5], [0.6, 0.45]], at=S(73), color='#ff006e')],
        bg='#0b2545', transition=X, cam={'z': [(S(72), 1.0), (F(73, 1.0), 1.25)]})
    add(74, 74, [RING(), P('red', 0.5, s=0.22, pose='down', expr='flat', ys=[(F(74, 0.3), 0.98), (F(74, 0.7), 1.25)]), dict(type='halo', x=0.5, y=0.45, s=0.08, at=F(74, 0.5), sound='choir')],
        bg=ARENA, transition='zoom', fade_at=None)
    add(75, 77, [ROOM('library'), M(x=0.25, s=0.2, pose=[(S(75), 'up'), (S(76), 'shrug')], expr=[(S(75), 'wow'), (S(76), 'think')]), dict(type='scroll', x=0.65, y=0.42, s=0.2, at=S(77), kf={'open': [(S(77), 0), (F(77, 0.4), 1)]}),
                 PU('2020', 0.65, 0.12, 0.06, box='#e9d8a6', at=F(77, 0.15), sound='ding')], transition='whip')
    add(78, 78, [ROOM('library'), P('sci', 0.3, s=0.2, pose='shrug', expr='think'), P('sci2', 0.6, s=0.2, pose='shrug', expr='think', flip=True), PU('NOT PROVEN', 0.45, 0.12, 0.055, box='#ffbe0b', at=F(78, 0.4), sound='record_scratch')], transition=X)
    add(79, 80, [dict(type='balloon', x=0.45, y=0.45, s=0.5, fill=0.7, angle=0, kf={'squeeze': [(F(79, 0.3), 0), (F(79, 0.7), 1)]}), DR('circle', [[0.45, 0.45], [0.06, 0.06]], at=F(79, 0.7), color='#ff006e'),
                 dict(type='waterbottle', x=0.8, y=0.5, s=0.2, fill=0.6, kf={'shake': [(S(80), 0), (F(80, 0.4), 1)]}), M(x=0.9, s=0.13, pose='think', expr='think', look=-1, at=S(80))], bg='#5a189a', transition='zoom')
    add(81, 81, [ROOM('bedroom'), P('red', 0.4, s=0.18, pose='down', expr='flat'), E('💤', 0.5, 0.35, 0.07, at=F(81, 0.4), sound='pop'), dict(type='phone', x=0.75, y=0.45, s=0.16, mode='play')], transition='whip')
    add(82, 82, [ROOM('office', wall='#d8f3dc'), P('doc', 0.3, s=0.2, pose='talk', expr='happy', talk=True), dict(type='stethoscope', x=0.42, y=0.75, s=0.15, angle=-20),
                 M(x=0.7, s=0.2, pose='nono', expr='smug'), PU('DOCTOR!', 0.7, 0.12, 0.05, box='#06d6a0', at=F(82, 0.6), sound='ding')], transition='wipe')
    # gloves + headguards
    add(83, 85, [G(x=0.3, y=0.45, s=0.3, kf={'punch': [(S(85), 0), (F(85, 0.3), 0.3)]}), M(x=0.75, s=0.2, pose=[(S(83), 'think'), (S(84), 'shrug'), (S(85), 'point')], expr=[(S(83), 'think'), (S(84), 'flat'), (S(85), 'happy')], look=-1)],
        bg='#264653', transition='zoom')
    add(86, 86, [M(x=0.88, s=0.14, pose=[(F(86, 0.000), 'talk'), (F(86, 0.125), 'point'), (F(86, 0.250), 'shrug'), (F(86, 0.375), 'present'), (F(86, 0.500), 'talk'), (F(86, 0.625), 'up'), (F(86, 0.750), 'point'), (F(86, 0.875), 'hips')], look=-1, expr='happy'), ROOM('lab'), DUM(x=0.55, y=0.48, s=0.45, kf={'hit': [(F(86, 0.5), 0), (F(86, 0.6), 0.7), (F(86, 0.9), 0)]}), G(x=0.25, y=0.5, s=0.18, kf={'punch': [(F(86, 0.35), 0), (F(86, 0.55), 1)]}),
                 PU('1986', 0.8, 0.12, 0.06, box='#e9d8a6', at=F(86, 0.1))], transition='whip')
    add(87, 87, [M(x=0.88, s=0.14, pose=[(F(87, 0.000), 'talk'), (F(87, 0.125), 'point'), (F(87, 0.250), 'shrug'), (F(87, 0.375), 'present'), (F(87, 0.500), 'talk'), (F(87, 0.625), 'up'), (F(87, 0.750), 'point'), (F(87, 0.875), 'hips')], look=-1, expr='happy'), ROOM('lab'), DUM(x=0.55, y=0.48, s=0.45, kf={'spin': [(F(87, 0.4), 0), (F(87, 0.55), 0.5)]}), dict(type='helmetguard', x=0.55, y=0.4, s=0.3) if False else E('⛑️', 0.55, 0.2, 0.06),
                 HUD('~HALF', 'SPIN' if lang == 'en' else 'OTOČENIE', x=0.42, y=0.3, at=F(87, 0.6), sound='ding'), PU('2015', 0.85, 0.12, 0.06, box='#e9d8a6', at=F(87, 0.1))], transition=X)
    add(88, 88, [RING(), P('blue', 0.32, s=0.2, pose='point', expr='angry'), P('red', 0.68, s=0.2, pose='point', expr='mad', flip=True), E('🚫', 0.5, 0.25, 0.08, at=F(88, 0.6), sound='record_scratch')],
        bg=ARENA, transition='whip')
    # mantis shrimp
    add(89, 90, [dict(type='underwater', surface=0.12, floor=0.85), MAN(x=0.4, y=0.6, s=0.5, at=S(90), sound='pop'), M(x=0.86, s=0.16, pose=[(S(89), 'present'), (S(90), 'up')], expr=[(S(89), 'grin'), (S(90), 'wow')], look=-1)],
        bg='#0077b6', transition='zoom')
    add(91, 91, [dict(type='underwater', floor=0.85), MAN(x=0.45, y=0.55, s=0.65), dict(type='fishschool', x=0.8, y=0.25, s=0.1, n=8, color='#ffbe0b')], bg='#0077b6', transition=X,
        cam={'x': [(S(91), -0.03), (F(91, 1.0), 0.03)], 'z': [(S(91), 1.05), (F(91, 1.0), 1.1)]})
    add(92, 92, [dict(type='underwater', floor=0.85), MAN(x=0.4, y=0.55, s=0.7, kf={'strike': [(S(92), 0.4), (F(92, 0.6), 0)]}), DR('circle', [[0.53, 0.58], [0.08, 0.08]], at=F(92, 0.3), color='#ffbe0b'),
                 PU('CLUB', 0.53, 0.18, 0.05, at=F(92, 0.3))], bg='#0077b6', transition=X, cam={'z': [(S(92), 1.0), (F(92, 1.0), 1.25)], 'x': [(S(92), 0.0), (F(92, 1.0), 0.04)]})
    add(93, 94, [dict(type='underwater', floor=0.85), MAN(x=0.35, y=0.55, s=0.7, kf={'strike': [(F(93, 0.3), 0), (F(93, 0.38), 1)], 'cav': [(F(93, 0.38), 0), (F(93, 0.9), 0.55), (F(94, 0.4), 1)], 'crack': [(F(94, 0.4), 0), (F(94, 0.6), 1)]}),
                 ], bg='#0077b6', transition=X, shake_at=[F(93, 0.4), F(94, 0.42)], punch_at=[(F(93, 0.4), 0.08), (F(94, 0.42), 0.08)])
    add(95, 95, [M(x=0.88, s=0.14, pose=[(F(95, 0.000), 'talk'), (F(95, 0.125), 'point'), (F(95, 0.250), 'shrug'), (F(95, 0.375), 'present'), (F(95, 0.500), 'talk'), (F(95, 0.625), 'up'), (F(95, 0.750), 'point'), (F(95, 0.875), 'hips')], look=-1, expr='happy'), dict(type='timer', x=0.5, y=0.48, s=0.35, kf={'run': [(S(95), 0), (F(95, 0.8), 0.02)]}), HUD('0.4 MS', '1 + 2', x=0.5, y=0.12, at=F(95, 0.4), sound='ding'),
                 E('💥', 0.2, 0.45, 0.07, at=F(95, 0.2), sound='thud'), E('💥', 0.8, 0.45, 0.07, at=F(95, 0.35), sound='thud')], bg='#023e8a', transition='zoom')
    add(96, 96, [ROOM('lab'), P('sci', 0.25, s=0.2, pose='present', expr='happy', talk=True), dict(type='underwater', floor=None) if False else dict(type='fishschool', x=0.6, y=0.3, s=0.05, n=4),
                 MAN(x=0.62, y=0.6, s=0.35, kf={'strike': [(F(96, 0.5), 0), (F(96, 0.6), 1)]}), HUD('1,501 N', 'CLUB', x=0.6, y=0.15, at=F(96, 0.7), sound='ding')], transition='whip')
    add(97, 98, [M(x=0.88, s=0.14, pose=[(F(97, 0.000), 'talk'), (F(97, 0.125), 'point'), (F(97, 0.250), 'shrug'), (F(97, 0.375), 'present'), (F(97, 0.500), 'talk'), (F(97, 0.625), 'up'), (F(97, 0.750), 'point'), (F(97, 0.875), 'hips')], look=-1, expr='happy'), dict(type='scale', x=0.3, y=0.55, s=0.35, kf={'tip': [(S(97), 0), (F(97, 0.4), 0.6)]}), MAN(x=0.3, y=0.25, s=0.18, shell=False),
                 HUD('× THOUSANDS', 'BODY WEIGHT', x=0.4, y=0.15, at=F(97, 0.6), out=S(98), sound='ding'),
                 P('boxer', 0.72, s=0.18, pose='hips', expr='smug', at=S(98)), HUD('×4', 'BODY WEIGHT', x=0.6, y=0.15, at=F(98, 0.6), sound='tap')], bg='#2a9d8f', transition='wipe')
    add(99, 100, [RING(), MAN(x=0.5, y=0.58, s=0.32, shell=False, kf={'strike': [(F(99, 0.7), 0), (F(99, 0.8), 1)]}), dict(type='crown', x=0.5, y=0.38, s=0.1) if False else E('👑', 0.5, 0.35, 0.07, at=F(99, 0.75), sound='choir'),
                  PU('SHRIMP WINS', 0.5, 0.12, 0.055, box='#ffbe0b', at=F(99, 0.8)), M(x=0.86, s=0.16, pose=[(S(99), 'up'), (S(100), 'nono')], expr=[(S(99), 'wow'), (S(100), 'smug')], look=-1)],
        bg=ARENA, transition='zoom')
    # wrap-up
    add(101, 102, [ROOM('studio'), MAL(x=0.15, y=0.72, s=0.32, kf={'swing': [(S(102), 0), (F(102, 0.6), 1)], 'hit': [(F(102, 0.6), 0), (F(102, 0.7), 1)]}),
                   HUD('~4,000 N', 'PEAK FORCE', x=0.42, y=0.15, at=F(102, 0.2), sound='ding'), M(x=0.8, s=0.2, pose=[(S(101), 'think'), (S(102), 'point')], expr='grin', look=-1)], transition='whip')
    add(103, 103, [RING(), P('boxer', 0.45, s=0.2, pose='point', expr='angry'), DR('arrow', [[0.42, 0.98], [0.42, 0.78]], at=F(103, 0.1), color='#06d6a0'),
                   DR('arrow', [[0.43, 0.78], [0.47, 0.6]], at=F(103, 0.45), color='#ffbe0b'), DR('arrow', [[0.47, 0.6], [0.55, 0.47]], at=F(103, 0.75), color='#ff006e'),
                   G(x=0.58, y=0.46, s=0.12, color='#3a86ff', kf={'punch': [(F(103, 0.8), 0), (F(103, 0.92), 1)]})], bg=ARENA, transition=X)
    add(104, 104, [M(x=0.88, s=0.14, pose=[(F(104, 0.000), 'talk'), (F(104, 0.125), 'point'), (F(104, 0.250), 'shrug'), (F(104, 0.375), 'present'), (F(104, 0.500), 'talk'), (F(104, 0.625), 'up'), (F(104, 0.750), 'point'), (F(104, 0.875), 'hips')], look=-1, expr='happy'), SK(x=0.45, y=0.5, s=0.34, kf={'turn': [(F(104, 0.2), 0), (F(104, 0.4), 1)], 'lag': [(F(104, 0.2), 0), (F(104, 0.6), 1)]}), E('❓', 0.75, 0.3, 0.08, at=F(104, 0.7), wobble=10, wobble_hz=3, sound='boing')],
        bg='#0b2545', transition='zoom')
    add(105, 106, [ROOM('studio'), dict(type='confetti', at=F(106, 0.8)), M(x=0.5, s=0.22, pose=[(S(105), 'point'), (S(106), 'wave')], expr='grin'), E('💬', 0.78, 0.25, 0.08, at=F(106, 0.3), anim='bounce', sound='pop'),
                   dict(type='ball', x=0.2, y=0.3, s=0.06) if False else E('⚽', 0.2, 0.35, 0.06, at=F(106, 0.4), sound='boing')],
        transition='wipe', cam={'z': [(S(105), 1.06), (F(106, 1.0), 1.0)]})
    BOX = lambda c, h='#1b1712': {'shirt': c, 'hair': h}
    mascots = {'host': {'shirt': shirt, 'hair': '#2b1a12'}, 'boxer': BOX('#3a86ff'), 'blue': BOX('#3a86ff'), 'red': BOX('#e63946', '#3d2c1e'),
               'sci': {'shirt': '#ffffff', 'hair': '#1b1712', 'glasses': True, 'tie': '#06d6a0'}, 'sci2': {'shirt': '#ffffff', 'hair': '#adb5bd', 'glasses': True, 'tie': '#e63946'},
               'doc': {'shirt': '#ffffff', 'hair': '#3d2b1f', 'glasses': True, 'tie': '#3a86ff'}, 'coach': {'shirt': '#2a9d8f', 'hair': '#6c584c', 'hat': 'cap', 'stubble': '#6c584c'},
               'kid': {'shirt': '#ff8fab', 'hair': '#6f4518'},
               **{f'b{i}': BOX(c) for i, c in enumerate(['#e63946', '#f77f00', '#ffbe0b', '#06d6a0', '#3a86ff', '#8338ec', '#9d0208'], 1)}}
    for s_ in sc:   # drop helper keys render.py does not know
        s_.pop('fade_at', None)
    return dict(format='long', mascots=mascots, music={'level': 0.09}, scenes=sc)

if __name__ == '__main__':
    lang = sys.argv[1] if len(sys.argv) > 1 else 'en'
    json.dump(build(lang), open(f'videos/punch_{lang}/scenes.json', 'w'), ensure_ascii=False, indent=0)
    print('ok', lang)
