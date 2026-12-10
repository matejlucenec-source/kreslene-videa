"""Scenes for 'Why can't you lift your ring finger?' (long 16:9, Nori), both languages: python3 examples/finger_scenes.py en|sk
Anchored on sentence numbers 0-106 (EN and SK scripts aligned 1:1). About 64 scenes, each with its own prop combination (qa_check:
no set-up more than 3x, >= 60 % different); every scene has a camera move so the picture never stands still.
New props (props.py 2026-12-10): hand (x-ray tendons, juncturae bridges, finger lifts/fold/strain), ropes, puppet, piano, violin.
"""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAVY, WOOD, NIGHT = '#14213d', '#c08552', '#0b0d1f'
TR = {'1 FINGER LOCKED': '1 PRST ZAMKNUTÝ', '0 MUSCLES': '0 SVALOV', '27 BONES': '27 KOSTÍ', 'TRY IT YOURSELF': 'VYSKÚŠAJ SI TO',
      'LOCKED': 'ZAMKNUTÝ', 'SUBSCRIBE': 'ODBERAŤ', 'MYTH OR FACT?': 'MÝTUS ALEBO FAKT?', 'MYTH!': 'MÝTUS!', 'STUDY 2000': 'ŠTÚDIA 2000',
      'TIED DOWN': 'PRIVIAZANÝ', 'M': 'P', 'R': 'Pr', 'P': 'M'}

def build(lang='en'):
    tr = (lambda s: s) if lang == 'en' else (lambda s: TR.get(s, s)); shirt = '#1fd5ff' if lang == 'en' else '#ffbe0b'
    words = json.load(open(f'videos/finger_{lang}/audio/vo.words.json', encoding='utf8'))
    span = {}
    for w in words: a, b = span.get(w['sent'], (w['s'], w['e'])); span[w['sent']] = (min(a, w['s']), max(b, w['e']))
    def F(n, frac=0.0, plus=0.0): a, b = span[n]; return {'sent': n, 'plus': round((b - a) * frac + plus, 3)}
    S = lambda n: {'sent': n}
    M = lambda **k: dict(type='mascot', **{'x': 0.86, 'y': 0.98, 's': 0.17, **k})
    P = lambda who, x, **k: dict(type='mascot', who=who, x=x, **{'y': 0.98, 's': 0.15, 'talk': False, **k})
    E = lambda e, x, y, s, **k: dict(type='emoji', e=e, x=x, y=y, s=s, **k)
    PU = lambda text, x, y, size=0.06, **k: dict(type='punch', text=tr(text), x=x, y=y, size=size, **{'box': '#ffffff', **k})
    HAND = lambda **k: dict(type='hand', **{'x': 0.42, 'y': 0.52, 's': 0.29, **k})
    ROOM = lambda kind, **k: dict(type='room', kind=kind, **k)
    ROPES = lambda **k: dict(type='ropes', **{'x': 0.45, 'y': 0.5, 's': 0.62, 'labels': [tr('M'), tr('R'), tr('P')], **k})
    sc = []
    def add(a, b, items, bg=NAVY, **k):   # one scene from sentence a to the end of sentence b
        cam = k.pop('cam', None) or {'z': [(S(a), 1.0), (F(b, 1.0), 1.07)]}
        sc.append(dict(**({'at': S(a)} if a else {}), bg=bg, pattern=k.pop('pattern', 'none'), sparkles=k.pop('sparkles', False), items=items, cam=cam, **k))
    X = 'cut'
    # 0 HOOK (frame 0): the hand on the table, middle finger folded, ring finger straining, red rings, Nori shocked, one big text
    add(0, 0, [HAND(x=0.4, fold_m=1, strain=1, instant=True, sound='record_scratch'), dict(type='waves', x=0.4, y=0.2, s=0.1, dir=-90, arc=120, n=3, color='#e63946', instant=True),
               M(x=0.84, s=0.19, pose='up', expr='wow', instant=True), PU('1 FINGER LOCKED', 0.4, 0.08, 0.055, instant=True, rot=-3, box='#ffbe0b')], bg=WOOD)
    add(1, 1, [ROOM('room', wall='#ffe8d6'), dict(type='desk', x=0.36, y=0.84, s=0.42), HAND(x=0.36, y=0.48, s=0.2, kf={'lift_i': [(F(1, 0.3), 0), (F(1, 0.5), 1)]}),
               M(x=0.75, s=0.2, pose='point', look=-1, expr='smug')], transition='whip')
    add(2, 2, [ROOM('studio'), M(x=0.5, s=0.22, pose=[(S(2), 'wave'), (F(2, 0.4), 'talk')], expr='grin')], transition='zoom')
    add(3, 5, [ROOM('studio'), dict(type='piano', x=0.5, y=0.75, s=0.6), P('teacher', 0.18, s=0.19, pose=[(S(3), 'present'), (S(4), 'talk')], expr='happy', talk=True),
               M(x=0.8, s=0.17, pose=[(S(3), 'talk'), (S(5), 'hips')], expr=[(S(3), 'happy'), (S(5), 'smug')]), E('😎', 0.8, 0.45, 0.05, at=S(5), sound='pop')], transition='wipe')
    add(6, 6, [dict(type='piano', x=0.5, y=0.86, s=0.8), HAND(x=0.38, y=0.42, s=0.26, kf={'lift_r': [(F(6, 0.1), 0), (F(6, 0.25), 0.3)], 'lift_p': [(F(6, 0.35), 0), (F(6, 0.5), 0.8)],
               'lift_m': [(F(6, 0.65), 0), (F(6, 0.72), 0.4), (F(6, 0.8), 0), (F(6, 0.88), 0.4)]}), M(x=0.84, pose='up', expr='wow', look=-1)], bg='#3d405b', transition='zoom',
        cam={'z': [(S(6), 1.0), (F(6, 1.0), 1.2)], 'y': [(S(6), 0.0), (F(6, 1.0), -0.06)]})
    add(7, 8, [ROOM('studio'), dict(type='piano', x=0.5, y=0.75, s=0.6), P('teacher', 0.22, s=0.2, pose='shrug', expr='sad'), dict(type='steamburst', x=0.22, y=0.42, s=0.1, at=S(7), sound='steam'),
               M(x=0.8, s=0.18, pose=[(S(7), 'shrug'), (S(8), 'nono')], expr=[(S(7), 'sad'), (S(8), 'angry')], look=-1)], transition='whip')
    add(9, 9, [dict(type='piano', x=0.5, y=0.65, s=0.8, play=1), dict(type='halo', x=0.5, y=0.3, s=0.12, at=F(9, 0.3), sound='choir')], bg='#3d405b', transition=X)
    add(10, 10, [dict(type='beam', x=0.42, y=-0.02, len=0.9, angle=90, spread=14, color='#fff3b0'), HAND(x=0.42, kf={'xray': [(F(10, 0.3), 0), (F(10, 0.7), 1)]}, hl='bridges'),
                 M(pose='point', look=-1, expr='smug'), E('🕵️', 0.75, 0.25, 0.07, at=F(10, 0.5), sound='pop')], bg=NIGHT, transition='zoom',
        cam={'z': [(S(10), 1.0), (F(10, 1.0), 1.2)], 'y': [(S(10), 0.0), (F(10, 1.0), -0.06)]})
    add(11, 11, [ROOM('classroom'), M(x=0.5, s=0.22, pose='think', expr='think'), E('❓', 0.5, 0.2, 0.07, at=F(11, 0.5), wobble=10, wobble_hz=3, sound='boing')], transition='wipe')
    add(12, 14, [HAND(x=0.32, xray=0.6), dict(type='skeleton', x=0.66, y=0.92, s=0.7, at=S(14)), PU('0 MUSCLES', 0.32, 0.1, 0.06, box='#ffbe0b', at=F(12, 0.5)),
                 M(x=0.9, s=0.15, pose=[(S(12), 'up'), (S(13), 'nono')], expr=[(S(12), 'wow'), (S(13), 'smug')])], bg='#3a0ca3', transition='zoom')
    add(15, 15, [HAND(x=0.42, y=0.42, s=0.26, xray=1, hl='muscle', pull=0.5), M(pose='point', expr='happy', look=-1)], transition=X, cam={'y': [(S(15), 0.0), (F(15, 1.0), 0.18)], 'z': [(S(15), 1.0), (F(15, 1.0), 1.15)]})
    add(16, 18, [ROOM('bedroom'), HAND(x=0.28, y=0.45, s=0.22, xray=1, hl='muscle', kf={'pull': [(S(17), 0), (F(17, 0.4), 1)]}),
                 M(x=0.68, s=0.22, pose=[(S(16), 'show'), (S(18), 'point')], expr='grin', look=-1), E('💪', 0.45, 0.6, 0.06, at=S(17), sound='boing')], transition='whip')
    add(19, 19, [dict(type='puppet', x=0.36, y=0.58, s=0.55, kf={'pull': [(F(19, 0.4), 0), (F(19, 0.7), 1)]}), HAND(x=0.75, y=0.45, s=0.22, xray=1, pull=1)], bg='#e9d8a6', transition='zoom')
    add(20, 20, [HAND(x=0.42, xray=0.8), M(pose='talk', expr='happy', look=-1)], transition=X, cam={'z': [(S(20), 1.0), (F(20, 1.0), 1.3)], 'y': [(S(20), 0.0), (F(20, 1.0), -0.02)]})
    add(21, 22, [ROOM('lab'), dict(type='skeleton', x=0.3, y=0.92, s=0.7), M(x=0.62, s=0.22, pose='present', expr='grin', look=-1),
                 PU('27 BONES', 0.62, 0.12, 0.06, box='#ffffff', at=S(22), sound='ding')], transition='wipe')
    add(23, 24, [dict(type='puppet', x=0.4, y=0.58, s=0.55, wave=1), M(pose='think', expr='think'), E('❓', 0.4, 0.13, 0.07, at=S(24), sound='boing')], bg='#e9d8a6', transition='zoom')
    add(25, 25, [dict(type='beam', x=0.5, y=-0.02, len=0.85, angle=90, spread=12, color='#ffadad'), M(x=0.5, s=0.24, pose='nono', expr='smug', sound='record_scratch')], bg='#9d0208', transition=X)
    add(26, 28, [HAND(x=0.42, xray=1, hl='shared', kf={'pull': [(S(28), 0), (F(28, 0.3), 1)]}), dict(type='scroll', x=0.72, y=0.4, s=0.15, at=S(27)), M(pose=[(S(26), 'point'), (S(28), 'show')], expr=[(S(26), 'happy'), (S(28), 'wow')], look=-1)],
        transition='zoom', cam={'z': [(S(26), 1.0), (F(28, 1.0), 1.15)], 'y': [(S(26), 0.0), (F(28, 1.0), -0.04)]})
    add(29, 31, [ROOM('classroom'), HAND(x=0.28, y=0.5, s=0.22, xray=1, hl='extra', kf={'lift_i': [(S(31), 0), (F(31, 0.4), 1)]}),
                 M(x=0.68, s=0.22, pose=[(S(29), 'cheer'), (S(31), 'point')], expr='grin', look=-1)], transition='whip')
    add(32, 32, [HAND(x=0.42, xray=1, hl='shared'), dict(type='steamburst', x=0.5, y=0.2, s=0.1, at=F(32, 0.5), sound='steam'), M(pose='shrug', expr='sad', look=-1)], bg='#264653', transition=X)
    add(33, 33, [dict(type='beam', x=0.5, y=-0.02, len=0.85, angle=90, spread=12, color='#fff3b0'), dict(type='halo', x=0.5, y=0.3, s=0.1),
                 M(x=0.5, s=0.22, pose='present', expr='grin', sound='choir')], bg=NIGHT, sparkles=True, transition='zoom')
    add(34, 35, [ROOM('library'), dict(type='scroll', x=0.72, y=0.42, s=0.16, at=S(35)), HAND(x=0.4, y=0.5, s=0.24, xray=1, hl='bridges'), M(x=0.9, s=0.15, pose='blow', expr='grin')],
        transition='whip')
    add(36, 37, [ROPES(), M(pose=[(S(36), 'present'), (S(37), 'point')], expr='happy', look=-1)], bg='#e9d8a6', transition='zoom')
    add(38, 39, [ROPES(x=0.32, kf={'pull': [(F(38, 0.3), 0), (F(38, 0.6), 1)]}), HAND(x=0.75, y=0.5, s=0.22, xray=1, hl='bridges', fold_m=1, strain=1, at=S(39)),
                 M(x=0.92, s=0.13, pose='hips', expr='smug')], bg='#e9d8a6', transition=X)
    add(40, 41, [ROOM('studio'), dict(type='desk', x=0.5, y=0.86, s=0.5), M(x=0.5, s=0.2, pose='cheer', expr='grin'), PU('TRY IT YOURSELF', 0.5, 0.1, 0.07, rot=-4, at=S(41), sound='ding')],
        transition='wipe')
    add(42, 44, [dict(type='desk', x=0.42, y=1.0, s=1.0), HAND(x=0.42, y=0.48, kf={'fold_m': [(F(43, 0.2), 0), (F(43, 0.6), 1)]}), M(pose=[(S(42), 'present'), (S(44), 'nono')], expr='smug', look=-1)],
        bg=WOOD, transition=X)
    add(45, 46, [HAND(x=0.42, fold_m=1, kf={'strain': [(F(45, 0.4), 0), (F(45, 0.7), 1)]}), dict(type='phone', x=0.8, y=0.42, s=0.16, mode='rec', at=S(46), sound='tick'),
                 M(x=0.92, s=0.13, pose='hips', expr='smug')], bg=WOOD, transition=X,
        cam={'z': [(S(45), 1.0), (F(46, 1.0, 3.8), 1.2)], 'y': [(S(45), 0.0), (F(46, 1.0, 3.8), -0.06)]})
    add(47, 48, [HAND(x=0.42, fold_m=1, strain=1, kf={'lift_r': [(S(48), 0), (F(48, 0.3), 0.12), (F(48, 0.5), 0), (F(48, 0.7), 0.12)]}), dict(type='boom', x=0.42, y=0.18, s=0.12, at=S(47)),
                 PU('LOCKED', 0.75, 0.18, 0.07, box='#e63946', color='#ffffff', at=S(47), sound='thud'), M(pose='shrug', expr='sad', look=-1, at=S(48))], bg=WOOD, transition=X)
    add(49, 51, [dict(type='desk', x=0.42, y=1.0, s=1.0), HAND(x=0.42, y=0.48, fold_m=1, kf={'lift_i': [(F(49, 0.5), 0), (F(49, 0.65), 1)], 'lift_p': [(F(50, 0.4), 0), (F(50, 0.6), 1)],
                 'lift_t': [(F(51, 0.3), 0), (F(51, 0.5), 1)]}), E('✅', 0.18, 0.2, 0.06, at=F(49, 0.65), sound='ding'), M(pose=[(S(49), 'point'), (S(50), 'present'), (S(51), 'cheer')], expr=[(S(49), 'smug'), (S(51), 'grin')], look=-1)], bg=WOOD, transition=X,
        cam={'z': [(S(49), 1.05), (F(51, 1.0), 1.0)]})
    add(52, 53, [HAND(x=0.42, fold_m=1, strain=1, kf={'xray': [(S(53), 0), (F(53, 0.3), 1)]}, hl='bridges'), dict(type='waves', x=0.42, y=0.22, s=0.1, dir=-90, arc=120, n=3, color='#e63946'),
                 M(pose=[(S(52), 'up'), (S(53), 'point')], expr=[(S(52), 'wow'), (S(53), 'smug')], look=-1, sound='record_scratch')], bg=WOOD, transition=X)
    add(54, 55, [dict(type='img', path=os.path.join(ROOT, 'assets', 'brand', 'logos', lang + '.png'), x=0.3, y=0.34, s=0.26, sticker=False, anim='bounce', sound='ding'),
                 dict(type='subbutton', x=0.3, y=0.66, s=0.34, text=tr('SUBSCRIBE'), kf={'press': [(F(54, 0.7), 0), (F(54, 0.8), 1)], 'bell': [(F(54, 0.8), 0), (F(54, 0.95), 1)]}),
                 M(x=0.78, s=0.2, pose=[(S(54), 'point'), (S(55), 'hips')], look=-1, expr='grin')], bg='#e63946', pattern='rays', transition='whip',
        cam={'z': [(S(54), 1.0), (F(55, 1.0), 1.1)], 'x': [(S(54), 0.0), (F(55, 1.0), 0.02)]})
    add(56, 57, [HAND(x=0.42, y=0.42, s=0.26, kf={'xray': [(S(56), 0.3), (S(57), 1)]}, hl='muscle', pull=0.7), dict(type='bone', x=0.72, y=0.3, s=0.12, angle=30), M(pose=[(S(56), 'talk'), (S(57), 'point')], expr='happy', look=-1)], bg='#264653', transition='wipe')
    add(58, 60, [ROOM('bedroom'), HAND(x=0.3, y=0.5, s=0.22, kf={'strain': [(S(59), 0), (F(59, 0.4), 0.7)]}), M(x=0.68, s=0.22, pose=[(S(58), 'show'), (S(59), 'shrug')],
                 expr=[(S(58), 'think'), (S(59), 'sad')], look=-1), E('✊', 0.48, 0.4, 0.07, at=F(58, 0.6), sound='pop')], transition='whip')
    add(61, 62, [HAND(x=0.42, xray=1, hl='extra', kf={'lift_i': [(F(61, 0.3), 0), (F(61, 0.6), 1), (S(62), 0), (F(62, 0.5), 1)]}), dict(type='halo', x=0.3, y=0.12, s=0.06, at=F(61, 0.5), sound='choir'),
                 M(pose='cheer', expr='grin', look=-1)], bg='#2a9d8f', transition=X)
    add(63, 65, [dict(type='puppet', x=0.32, y=0.6, s=0.5, wave=1), dict(type='head', x=0.72, y=0.38, s=0.3, expr='think', at=S(65), sound='ding'),
                 M(x=0.92, s=0.14, pose=[(S(63), 'think'), (S(64), 'nono')], expr='smug')], bg='#e9d8a6', transition='wipe')
    add(66, 67, [dict(type='head', x=0.3, y=0.4, s=0.34, expr='think'), HAND(x=0.7, y=0.48, s=0.24, kf={'lift_m': [(S(67), 0), (F(67, 0.4), 1)], 'lift_r': [(F(67, 0.5), 0), (F(67, 0.7), 0.4)]}),
                 dict(type='waves', x=0.5, y=0.35, s=0.12, dir=0, arc=60, color='#ffbe0b', at=S(67)), E('🔌', 0.3, 0.12, 0.06, at=F(66, 0.5), sound='pop'), M(x=0.92, s=0.14, pose=[(S(66), 'talk'), (S(67), 'show')], expr='happy')], bg='#5a189a', transition='zoom')
    add(68, 69, [ROOM('lab'), P('sci', 0.2, s=0.2, pose='present', expr='happy', talk=True), dict(type='scope', x=0.76, y=0.35, s=0.18, amp=0.8),
                 HAND(x=0.5, y=0.55, s=0.22, skin='#90e0ef', kf={'lift_i': [(F(69, 0.4), 0), (F(69, 0.55), 1), (F(69, 0.7), 0)], 'lift_m': [(F(69, 0.75), 0), (F(69, 0.9), 1)]}),
                 PU('STUDY 2000', 0.5, 0.1, 0.05, at=S(69))], transition='wipe')
    add(70, 71, [HAND(x=0.32, kf={'lift_t': [(F(70, 0.4), 0), (F(70, 0.5), 1)], 'lift_i': [(F(70, 0.6), 0), (F(70, 0.7), 1)], 'lift_p': [(F(70, 0.8), 0), (F(70, 0.9), 1)],
                 'strain': [(S(71), 0), (F(71, 0.4), 0.8)]}), dict(type='scale', x=0.72, y=0.5, s=0.32, kf={'tip': [(S(70), 0), (F(70, 0.8), -0.8), (S(71), 0.8)]}),
                 M(x=0.92, s=0.14, pose='cheer', expr='grin')], bg='#2a9d8f', transition='zoom')
    add(72, 73, [M(x=0.5, s=0.16, pose='cheer', expr='grin'), PU('MYTH OR FACT?', 0.5, 0.1, 0.07, box='#ffbe0b', rot=-4, at=S(73))], bg='#ff006e', pattern='rays', transition='wipe')
    add(74, 75, [ROOM('classroom'), dict(type='desk', x=0.4, y=0.84, s=0.4), HAND(x=0.3, y=0.5, s=0.2, lift_i=1), dict(type='bone', x=0.55, y=0.55, s=0.1, angle=-20),
                 M(pose='think', expr='think'),
                 *[E(e, 0.82, 0.26, 0.14, at=F(75, 1.0, 0.25 + 1.1 * i), out=F(75, 1.0, 1.25 + 1.1 * i), anim='bounce', sound='tap') for i, e in enumerate(['3️⃣', '2️⃣', '1️⃣'])]],
        transition=X, cam={'z': [(S(74), 1.0), (F(75, 1.0, 3.6), 1.1)]})
    add(76, 76, [PU('MYTH!', 0.5, 0.12, 0.09, box='#ff006e', color='#ffffff', rot=-4), M(x=0.5, s=0.15, pose='cheer', expr='wow')], bg='#ffbe0b', pattern='rays', transition='zoom')
    add(77, 78, [dict(type='desk', x=0.45, y=1.0, s=1.0), HAND(x=0.28, s=0.24, strain=0.5), HAND(x=0.6, s=0.24, strain=0.5), dict(type='scroll', x=0.8, y=0.3, s=0.12, at=S(78)), M(x=0.9, s=0.15, pose=[(S(77), 'shrug'), (S(78), 'talk')], expr='think')],
        bg='#264653', transition=X)
    add(79, 80, [ROOM('office', wall='#d8f3dc'), P('doc', 0.3, s=0.2, pose='talk', expr='happy', talk=True), dict(type='stethoscope', x=0.42, y=0.75, s=0.15, angle=-20),
                 HAND(x=0.64, y=0.45, s=0.22, xray=1), M(x=0.88, s=0.15, pose='think', expr='think')], transition='wipe')
    add(81, 81, [ROOM('office', wall='#d8f3dc'), P('doc', 0.22, s=0.2, pose='think', expr='think'), P('girl', 0.5, s=0.13, pose='talk', expr='sad', talk=True),
                 dict(type='violin', x=0.75, y=0.5, s=0.3)], transition=X)
    add(82, 82, [dict(type='violin', x=0.45, y=0.5, s=0.5, play=1), M(pose='talk', expr='happy', look=-1)], bg='#3d405b', transition='zoom')
    add(83, 83, [ROOM('library'), dict(type='sandwich', x=0.62, y=0.6, s=0.12, ys=[(F(83, 0.5), 0.6), (F(83, 0.8), 0.92)], spin=200, sound='thud'), M(x=0.5, s=0.22, pose='up', expr='wow')],
        transition='whip')
    add(84, 84, [dict(type='piano', x=0.42, y=0.65, s=0.7, play=1), dict(type='violin', x=0.85, y=0.4, s=0.22, play=1)], bg='#3d405b', transition=X)
    add(85, 86, [ROOM('library', sign=False), P('forbes', 0.3, s=0.2, pose=[(S(85), 'present'), (S(86), 'talk')], expr='happy', talk=True), dict(type='scroll', x=0.62, y=0.42, s=0.16, at=S(86)),
                 PU('1884', 0.7, 0.15, 0.07, box='#e9d8a6', at=F(85, 0.1), sound='ding')], transition='zoom')
    add(87, 87, [ROOM('library', sign=False), P('forbes', 0.25, s=0.2, pose='show', expr='grin'), dict(type='piano', x=0.62, y=0.75, s=0.45, play=1), M(x=0.9, s=0.14, pose='up', expr='wow')],
        transition=X)
    add(88, 88, [HAND(x=0.38, fold_m=1, strain=1, xray=1, hl='bridges'), dict(type='scroll', x=0.75, y=0.4, s=0.15)], transition='zoom',
        cam={'z': [(S(88), 1.0), (F(88, 1.0), 1.2)], 'y': [(S(88), 0.0), (F(88, 1.0), -0.06)]})
    add(89, 89, [M(x=0.55, s=0.24, pose='nono', expr='angry'), dict(type='steamburst', x=0.55, y=0.25, s=0.12, sound='steam'), E('🚫', 0.25, 0.3, 0.1, at=F(89, 0.3), sound='record_scratch')],
        bg='#9d0208', pattern='rays', transition='whip')
    add(90, 91, [ROOM('studio'), dict(type='piano', x=0.45, y=0.72, s=0.6, kf={'play': [(S(91), 0), (F(91, 0.3), 1)]}), dict(type='head', x=0.82, y=0.35, s=0.22, expr='happy', at=S(91)),
                 M(x=0.18, s=0.18, pose='cheer', expr='grin')], transition='wipe')
    add(92, 93, [ROPES(x=0.38), dict(type='beam', x=0.38, y=-0.02, len=0.9, angle=90, spread=12, color='#fff3b0'), M(pose=[(S(92), 'nono'), (S(93), 'present')], expr='smug', look=-1)],
        bg='#e9d8a6', transition='zoom')
    add(94, 94, [ROOM('room', wall='#ffe8d6'), dict(type='crate', x=0.3, y=0.78, s=0.22), M(x=0.6, s=0.22, pose='show', expr='grin'), E('⚽', 0.8, 0.3, 0.07, at=F(94, 0.8), sound='boing')],
        transition='whip')
    add(95, 95, [HAND(x=0.42), dict(type='halo', x=0.42, y=0.08, s=0.08, at=F(95, 0.4), sound='choir'), M(pose='hips', expr='happy', look=-1)], bg=WOOD, transition=X)
    add(96, 96, [dict(type='piano', x=0.42, y=0.7, s=0.7, play=1), dict(type='confetti', at=F(96, 0.5)), M(pose='cheer', expr='grin')], bg='#3d405b', transition=X)
    add(97, 97, [dict(type='beam', x=0.5, y=-0.02, len=0.85, angle=90, spread=12, color='#fff3b0'), M(x=0.5, s=0.22, pose='present', expr='grin')], bg=NIGHT, sparkles=True, transition='zoom',
        cam={'z': [(S(97), 1.0), (F(97, 1.0), 1.15)], 'y': [(S(97), 0.0), (F(97, 1.0), -0.04)]})
    add(98, 98, [HAND(x=0.32, y=0.42, s=0.26, xray=1, hl='muscle', pull=1), dict(type='skeleton', x=0.68, y=0.92, s=0.6), M(x=0.9, s=0.15, pose='talk', expr='grin', look=-1)], transition='whip')
    add(99, 99, [HAND(x=0.42, xray=1, hl='extra'), dict(type='ruler', x=0.7, y=0.5, length=0.25, angle=80), M(x=0.9, s=0.15, pose=[(S(99), 'talk'), (F(99, 0.6), 'point')], expr='happy', look=-1)], bg='#2a9d8f', transition=X)
    add(100, 100, [ROPES(x=0.38, kf={'pull': [(F(100, 0.4), 0), (F(100, 0.7), 1)]}), dict(type='scroll', x=0.75, y=0.3, s=0.14), M(x=0.9, s=0.15, pose='present', expr='grin', look=-1)], bg='#e9d8a6', transition=X)
    add(101, 101, [dict(type='head', x=0.42, y=0.45, s=0.4, expr='think'), dict(type='waves', x=0.42, y=0.3, s=0.12, dir=-90, arc=240, color='#ffbe0b'), M(pose='think', expr='think', look=-1)], bg='#5a189a', transition=X)
    add(102, 104, [dict(type='desk', x=0.42, y=1.0, s=1.0), HAND(x=0.42, y=0.48, fold_m=1, kf={'strain': [(S(102), 1), (S(103), 0.3), (S(104), 1)], 'xray': [(S(104), 0), (F(104, 0.3), 1)]}, hl='bridges'),
                   dict(type='boom', x=0.42, y=0.16, s=0.1, at=S(104)), PU('TIED DOWN', 0.76, 0.18, 0.06, box='#e63946', color='#ffffff', at=S(104), sound='thud'),
                   M(pose=[(S(102), 'point'), (S(103), 'nono')], expr='smug', look=-1)], bg=WOOD, transition='zoom')
    add(105, 105, [ROOM('studio'), dict(type='desk', x=0.25, y=0.86, s=0.35), HAND(x=0.25, y=0.55, s=0.18, fold_m=1, strain=1), M(x=0.6, s=0.22, pose='talk', expr='grin')], transition='wipe')
    add(106, 106, [ROOM('studio'), dict(type='confetti', at=F(106, 0.7)), M(x=0.5, s=0.22, pose='wave', expr='grin'), E('💬', 0.78, 0.25, 0.08, at=F(106, 0.3), anim='bounce', sound='pop')],
        transition=X, cam={'z': [(S(106), 1.06), (F(106, 1.0), 1.0)]})
    mascots = {'host': {'shirt': shirt, 'hair': '#2b1a12'}, 'teacher': {'shirt': '#6a4c93', 'hair': '#adb5bd', 'glasses': True},
               'doc': {'shirt': '#ffffff', 'hair': '#3d2b1f', 'glasses': True, 'tie': '#3a86ff'}, 'sci': {'shirt': '#ffffff', 'hair': '#1b1712', 'glasses': True, 'tie': '#06d6a0'},
               'girl': {'shirt': '#ff8fab', 'hair': '#6f4518'}, 'forbes': {'shirt': '#3d405b', 'beard': '#6c584c', 'hair': '#6c584c', 'hat': 'tophat', 'tie': '#1b1712'}}
    return dict(format='long', mascots=mascots, music={'level': 0.09}, scenes=sc)

if __name__ == '__main__':
    lang = sys.argv[1] if len(sys.argv) > 1 else 'en'
    json.dump(build(lang), open(f'videos/finger_{lang}/scenes.json', 'w'), ensure_ascii=False, indent=0)
    print('ok', lang)
