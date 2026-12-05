"""Scenes for 'Why Does Your Stomach Growl?' (long, 16:9), both languages: python3 examples/growl_scenes.py en|sk
Writes videos/growl_<lang>/scenes.json. Anchors are sentence numbers 0-105 (EN and SK scripts are aligned 1:1) plus a fraction of the
sentence's spoken span (F), so the same generator fits both voices.
Look ('Animation first'): drawn sets (library, lab, clinic, street, Greek hills, circus) with drawn props acting.
New props for this story (props.py): gut (x-ray torso with squeeze / gas / food / sweep / rumble / ghrelin), balloon (clown balloon with
water), waterbottle, broom, sandwich, toothpaste, stethoscope; room kind library. New sounds: growl, slosh, crinkle.
Frame: Nori's belly sings in the library -> the name -> the pipe and its waves -> what makes the sound (balloon) -> Myth or Fact ->
two bottles -> subscribe -> ghrelin + cleaning crew -> small intestine twist -> silent belly + pain -> quieter -> summary -> sandwich.
"""
import json, sys

NIGHT, NAVY, INK = '#0b0d1f', '#14213d', '#1b1712'
TR = {'NOT ONLY THE STOMACH': 'NIELEN ŽALÚDOK', 'QUIET': 'TICHO', 'BORBORYGMI': 'BORBORYGMY', 'PERISTALSIS': 'PERISTALTIKA',
      '3 / MIN': '3 ZA MIN.', '12 / MIN': '12 ZA MIN.', 'MYTH OR FACT?': 'MÝTUS ALEBO FAKT?', 'MYTH!': 'MÝTUS!',
      'TRY IT YOURSELF': 'VYSKÚŠAJ SI TO', 'SUBSCRIBE': 'ODBERAŤ', 'GHRELIN': 'GHRELÍN', 'CLEANING CREW': 'UPRATOVACIA ČATA',
      'SMALL INTESTINE': 'TENKÉ ČREVO', 'GAS + LIQUID': 'PLYN + TEKUTINA', '~2 H': '~2 HOD.', 'SILENT + PAIN = DOCTOR': 'TICHO + BOLESŤ = LEKÁR',
      'SNACK': 'DESIATA'}

def build(lang='en'):
    tr = (lambda s: s) if lang == 'en' else (lambda s: TR.get(s, s)); shirt = '#1fd5ff' if lang == 'en' else '#ffbe0b'
    words = json.load(open(f'videos/growl_{lang}/audio/vo.words.json', encoding='utf8'))
    span = {}
    for w in words: a, b = span.get(w['sent'], (w['s'], w['e'])); span[w['sent']] = (min(a, w['s']), max(b, w['e']))
    def F(n, frac=0.0, plus=0.0): a, b = span[n]; return {'sent': n, 'plus': round((b - a) * frac + plus, 3)}
    S = lambda n: {'sent': n}
    M = lambda **k: dict(type='mascot', **{'x': 0.86, 'y': 0.98, 's': 0.17, **k})
    P = lambda who, x, **k: dict(type='mascot', who=who, x=x, **{'y': 0.98, 's': 0.15, 'talk': False, **k})
    E = lambda e, x, y, s, **k: dict(type='emoji', e=e, x=x, y=y, s=s, **k)
    PU = lambda text, x, y, size=0.06, **k: dict(type='punch', text=tr(text), x=x, y=y, size=size, **{'box': '#ffffff', **k})
    GUT = lambda **k: dict(type='gut', **{'x': 0.4, 'y': 0.52, **k, 's': round(k.get('s', 0.52) * 0.82, 3)})   # 0.82: the torso fits the 16:9 frame
    LIB = lambda **k: [dict(type='room', kind='library', sign_text=tr('QUIET'), **k)]
    LAB = lambda: [dict(type='room', kind='lab')]
    CLINIC = lambda: [dict(type='room', kind='office', wall='#d8f3dc')]
    KITCHEN = lambda: [dict(type='room', kind='room', wall='#ffe8d6')]
    SKY = lambda **k: dict(type='sky', anim='fade', float=False, sfx=False, **{'horizon': 0.72, 'sun_x': 0.85, 'sun_y': 0.18, 'ground': '#adb5bd', **k})
    STREET = lambda **k: [SKY(**k), dict(type='city', y=0.72, rows=2, color='#6d597a'), dict(type='road', y=0.84, h=0.12, speed=0)]
    GREECE = lambda: [SKY(horizon=0.7, ground='#e9c46a', sun_x=0.2), dict(type='hills', y=0.7, color='#a7c957', color2='#e9c46a'),
                      dict(type='building', kind='museum', x=0.7, y=0.72, s=0.36, color='#f8f9fa')]
    CIRCUS = lambda: [dict(type='beam', x=0.12, y=1.02, len=0.9, angle=-58, spread=10, color='#fff3b0', body='#495057'),
                      dict(type='beam', x=0.88, y=1.02, len=0.9, angle=-122, spread=10, color='#fff3b0', body='#495057')]
    sc = []
    def add(at, items, bg=NAVY, **k): sc.append(dict(**({'at': at} if at is not None else {}), bg=bg, pattern=k.pop('pattern', 'none'), sparkles=k.pop('sparkles', False), items=items, **k))
    X = 'cut'

    # 0 HOOK, moving on frame 0: the x-ray belly roars, the small intestine glows, Nori recoils; one big text; growl at 0.0
    add(None, [dict(type='gut', x=0.42, y=0.53, s=0.47, squeeze=1, gas=1, rumble=1, hl='small', instant=True, sound='growl'),
               M(x=0.84, s=0.19, pose='up', expr='wow', instant=True, xs=[(S(0), 0.8), (F(0, 0.3), 0.86)]),
               PU('NOT ONLY THE STOMACH', 0.42, 0.09, 0.055, instant=True, rot=-3, box='#ffbe0b')], bg='#3a0ca3', zoom=0.04)
    # 1 and it doesn't mean what you think
    add(S(1), [*KITCHEN(), dict(type='desk', x=0.4, y=0.82, s=0.4), dict(type='sandwich', x=0.4, y=0.6, s=0.2, unwrap=1),
               M(x=0.72, s=0.2, pose='nono', expr='smug', look=-1)], transition='whip')
    # 2-5 Nori's library disaster
    add(S(2), [*LIB(), M(x=0.5, s=0.2, pose=[(S(2), 'wave'), (F(2, 0.4), 'talk')], expr='grin')], transition='zoom')
    add(F(2, 0.7), [*LIB(), M(x=0.5, s=0.2, pose='up', expr='wow', sound='growl'), dict(type='waves', x=0.5, y=0.72, s=0.18, dir=0, arc=360, n=4, color='#ffbe0b')],
        transition=X, cam={'z': [(F(2, 0.7), 1.0), (F(2, 1.0), 1.4)], 'y': [(F(2, 0.7), 0.0), (F(2, 1.0), 0.1)]})
    add(S(3), [*LIB(), P('reader1', 0.16, s=0.15, expr=[(S(3), 'happy'), (F(3, 0.15), 'wow')], flip=True), P('reader2', 0.32, s=0.15, expr='wow',
               pose=[(S(3), 'down'), (F(3, 0.35), 'up')]), E('📖', 0.32, 0.6, 0.06, at=F(3, 0.4), ys=[(F(3, 0.4), 0.6), (F(3, 0.6), 0.9)], spin=200, sound='thud'),
               M(x=0.7, s=0.18, pose=[(S(3), 'up'), (F(3, 0.7), 'present')], expr=[(S(3), 'wow'), (F(3, 0.7), 'smug')], look=-1)], transition='whip')
    add(S(4), [*LIB(), P('librarian', 0.3, s=0.2, pose='nono', expr='angry'), E('🐕', 0.52, 0.82, 0.09, at=F(4, 0.55), anim='bounce', sound='boing'),
               M(x=0.78, s=0.18, pose='shrug', expr='sad')], transition=X, cam={'z': [(S(4), 1.0), (F(4, 1.0), 1.15)], 'x': [(S(4), 0.0), (F(4, 1.0), -0.05)]})
    add(S(5), [*KITCHEN(), dict(type='desk', x=0.36, y=0.82, s=0.4), dict(type='sandwich', x=0.36, y=0.62, s=0.18, unwrap=1, at=S(5)),
               M(x=0.7, s=0.2, pose=[(S(5), 'shrug'), (F(5, 0.6), 'nono')], expr=[(S(5), 'think'), (F(5, 0.6), 'angry')])], transition='wipe')
    # 6-9 promises
    add(S(6), [*LAB(), GUT(x=0.36, s=0.48, squeeze=0.6, gas=0.6), dict(type='stethoscope', x=0.4, y=0.5, s=0.2, listen=1, at=F(6, 0.4), sound='pop'),
               M(x=0.78, pose='point', look=-1, expr='grin')], transition='zoom')
    add(S(7), [GUT(x=0.36, squeeze=1, gas=1, kf={'rumble': [(S(7), 0), (F(7, 0.75), 1)]}), M(pose='present', expr='happy')],
        bg='#264653', transition=X, cam={'z': [(S(7), 1.0), (F(7, 1.0), 1.1)]})
    add(S(8), [*LAB(), dict(type='desk', x=0.45, y=0.84, s=0.5), dict(type='waterbottle', x=0.36, y=0.6, s=0.24, fill=1, kf={'shake': [(F(8, 0.4), 0), (F(8, 0.5), 1)]}),
               dict(type='waterbottle', x=0.56, y=0.6, s=0.24, fill=0.25, label='#ff006e', kf={'shake': [(F(8, 0.6), 0), (F(8, 0.7), 1)]}, sound='slosh'),
               M(x=0.84, pose='cheer', expr='grin')], transition='whip')
    add(S(9), [*CLINIC(), P('doc', 0.3, s=0.2, pose='present', expr='happy', talk=True), dict(type='stethoscope', x=0.52, y=0.62, s=0.22, listen=1),
               M(x=0.8, s=0.17, pose='think', expr='think')], transition='wipe')
    # 10-16 the name: borborygmi, the Greeks
    add(S(10), [*LIB(), M(x=0.5, s=0.22, pose='present', expr='grin')], transition='whip', cam={'z': [(S(10), 1.0), (F(10, 1.0), 1.15)]})
    add(S(11), [*CLINIC(), P('doc', 0.32, s=0.2, pose='talk', expr='happy', talk=True), PU('BORBORYGMI', 0.5, 0.15, 0.07, box='#ffbe0b', at=F(11, 0.6), rot=-3),
                M(x=0.82, s=0.17, pose='up', expr='wow')], transition=X)
    add(S(12), [PU('BORBORYGMI', 0.5, 0.1, 0.08, box='#ffbe0b', wobble=6, wobble_hz=2), M(x=0.5, s=0.16, pose='talk', expr='grin'),
                dict(type='waves', x=0.5, y=0.62, s=0.12, dir=0, arc=360, n=3, color='#ffbe0b', at=F(12, 0.3))], bg='#ff006e', pattern='rays', transition='zoom')
    add(S(13), [*GREECE(), P('greek', 0.3, s=0.2, pose='talk', expr='grin', talk=True), M(x=0.08, s=0.12, pose='think', expr='think', y=0.98)], bg='#8ecae6', transition='whip')
    add(F(13, 0.55), [*GREECE(), P('greek', 0.3, s=0.2, pose='up', expr='wow', sound='growl'),
                      dict(type='waves', x=0.3, y=0.75, s=0.14, dir=0, arc=360, n=3, color='#ffbe0b')], bg='#8ecae6', transition=X,
        cam={'z': [(F(13, 0.55), 1.0), (F(13, 1.0), 1.3)], 'x': [(F(13, 0.55), 0.0), (F(13, 1.0), -0.12)]})
    add(S(14), [*LIB(sign=True), M(x=0.5, s=0.22, pose='talk', expr='smug'), dict(type='waves', x=0.5, y=0.45, s=0.14, dir=-90, arc=300, color='#ffbe0b', at=F(14, 0.5))],
        transition='whip', cam={'z': [(S(14), 1.1), (F(14, 1.0), 1.3)]})
    add(S(15), [*LIB(), P('librarian', 0.25, s=0.18, pose='nono', expr='angry', at=F(15, 0.4), anim='slide', from_='left'), M(x=0.62, s=0.2, pose='talk', expr=[(S(15), 'grin'), (F(15, 0.5), 'wow')])],
        transition=X)
    add(S(16), [*CIRCUS(), M(x=0.5, s=0.22, pose='hips', expr='cool'), dict(type='halo', x=0.5, y=0.2, s=0.1, at=F(16, 0.5), sound='choir')], bg='#240046', sparkles=True, transition='zoom')
    # 17-30 the pipe and its waves
    add(S(17), [GUT(x=0.5, s=0.5), M(x=0.84, pose='point', look=-1, expr='happy', at=S(17))], bg='#1d3557', transition='zoom',
        cam={'z': [(S(17), 0.7), (F(17, 1.0), 1.0)]})
    add(S(18), [GUT(x=0.4, hl='pipe'), M(pose='present', expr='grin')], bg='#1d3557', transition=X)
    add(S(19), [GUT(x=0.4, hl='pipe', squeeze=0.4)], bg='#1d3557', transition=X,
        cam={'z': [(S(19), 1.4), (F(19, 0.35), 1.6), (F(19, 0.7), 1.6), (F(19, 1.0), 1.4)], 'y': [(S(19), -0.25), (F(19, 0.35), -0.08), (F(19, 0.7), 0.12), (F(19, 1.0), 0.16)],
             'x': [(S(19), -0.08), (F(19, 0.35), -0.05), (F(19, 1.0), -0.08)]})
    add(S(20), [*KITCHEN(), dict(type='desk', x=0.3, y=0.84, s=0.36), M(x=0.62, s=0.2, pose='nono', expr='smug')], transition='whip')
    add(S(21), [*KITCHEN(), dict(type='desk', x=0.3, y=0.84, s=0.36), GUT(x=0.3, y=0.42, s=0.3, squeeze=1), M(x=0.7, s=0.2, pose='hips', expr='happy')], transition=X)
    add(S(22), [GUT(x=0.4, squeeze=1, food=0.6), M(pose='point', look=-1, expr='wow')], bg='#2a9d8f', transition='zoom',
        cam={'z': [(S(22), 1.0), (F(22, 1.0), 1.25)], 'y': [(S(22), 0.0), (F(22, 1.0), -0.05)]})
    add(S(23), [GUT(x=0.36, squeeze=1, food=0.6), PU('PERISTALSIS', 0.76 if lang == 'en' else 0.72, 0.14, 0.05, box='#06d6a0', at=F(23, 0.6))], bg='#2a9d8f', transition=X)
    add(S(24), [*KITCHEN(), dict(type='desk', x=0.45, y=0.84, s=0.6), dict(type='toothpaste', x=0.45, y=0.64, s=0.4, squeeze=1), M(x=0.84, pose='point', look=-1, expr='happy')],
        transition='whip')
    add(S(25), [*KITCHEN(), dict(type='desk', x=0.45, y=0.84, s=0.6), dict(type='toothpaste', x=0.45, y=0.64, s=0.4, squeeze=1)], transition=X,
        cam={'z': [(S(25), 1.2), (F(25, 1.0), 1.6)], 'x': [(S(25), 0.0), (F(25, 1.0), 0.06)]})
    add(S(26), [GUT(x=0.36, squeeze=1), M(pose='shrug', expr='smug'), E('🙌', 0.62, 0.3, 0.06, at=F(26, 0.3), sound='pop'), E('❌', 0.62, 0.3, 0.07, at=F(26, 0.45), sound='thud')],
        bg='#264653', transition=X)
    add(S(27), [GUT(x=0.36, kf={'squeeze': [(S(27), 1)]}, hl='stomach'), PU('3 / MIN', 0.74, 0.2, 0.06, box='#ffbe0b', at=F(27, 0.6))], bg='#264653', transition='zoom')
    add(S(28), [GUT(x=0.36, squeeze=1, hl='small'), PU('12 / MIN', 0.74, 0.2, 0.06, box='#ff006e', color='#ffffff', at=F(28, 0.6))], bg='#264653', transition=X)
    add(S(29), [*LIB(), dict(type='desk', x=0.4, y=0.84, s=0.44), dict(type='phone', x=0.4, y=0.6, s=0.16, mode='play'), M(x=0.72, s=0.2, pose='talk', expr='grin', look=-1),
                E('⏱️', 0.4, 0.3, 0.06, at=F(29, 0.4), sound='tick')], transition='whip')
    add(S(30), [*LIB(), M(x=0.62, s=0.2, pose='hips', expr='smug'), GUT(x=0.3, y=0.48, s=0.34, squeeze=1, gas=0.5)], transition=X)
    # 31-39 what makes the noise: gas + liquid, the clown balloon
    add(S(31), [GUT(x=0.42, squeeze=0.5), E('❓', 0.42, 0.1, 0.08, at=F(31, 0.4), wobble=10, wobble_hz=3, sound='boing'), M(pose='think', expr='think')], bg='#3a0ca3', transition='wipe')
    add(S(32), [GUT(x=0.4, squeeze=1, food=0.5, gas=0.5)], bg='#3a0ca3', transition=X,
        cam={'z': [(S(32), 1.0), (F(32, 1.0), 2.0)], 'y': [(S(32), 0.0), (F(32, 1.0), 0.06)], 'x': [(S(32), 0.0), (F(32, 1.0), -0.04)]})
    add(S(33), [GUT(x=0.4, squeeze=1, food=1, gas=1, hl='small'), M(pose='point', look=-1, expr='wow')], bg='#7209b7', transition='zoom')
    add(S(34), [GUT(x=0.4, squeeze=1, gas=1, food=0.3)], bg='#7209b7', transition=X,
        cam={'z': [(S(34), 1.8), (F(34, 1.0), 2.4)], 'y': [(S(34), 0.18), (F(34, 1.0), 0.22)], 'x': [(S(34), 0.0), (F(34, 1.0), 0.0)]})
    add(S(35), [*CIRCUS(), P('clown', 0.28, s=0.2, pose='present', expr='grin'), dict(type='balloon', x=0.6, y=0.5, s=0.5, fill=0.5, angle=-8, at=F(35, 0.4), sound='boing')],
        bg='#240046', sparkles=True, transition='whip')
    add(S(36), [*CIRCUS(), dict(type='balloon', x=0.5, y=0.5, s=0.75, fill=0.5, squeeze=1, sound='slosh', sleeve='#ff006e'), P('clown', 0.14, s=0.15, pose='cheer', expr='grin')],
        bg='#240046', transition=X)
    add(S(37), [*CIRCUS(), dict(type='balloon', x=0.5, y=0.5, s=0.75, fill=0.5, squeeze=1, sleeve='#ff006e'), PU('BORBORYGMI', 0.5, 0.16, 0.06, box='#ffbe0b', at=F(37, 0.4))],
        bg='#240046', transition=X)
    add(S(38), [GUT(x=0.36, squeeze=1, gas=1, rumble=0.6), M(pose='talk', expr='grin'), E('💬', 0.62, 0.22, 0.06, at=F(38, 0.2)), E('🚫', 0.62, 0.22, 0.07, at=F(38, 0.4), sound='record_scratch')],
        bg='#264653', transition='zoom')
    add(S(39), [GUT(x=0.36, squeeze=1, gas=1), PU('GAS + LIQUID', 0.76, 0.14, 0.05, box='#4cc9f0', at=F(39, 0.4)), M(pose='present', expr='smug')], bg='#264653', transition=X)
    # 40-53 Myth or Fact
    add(S(40), [dict(type='beam', x=0.5, y=-0.02, len=0.85, angle=90, spread=12, color='#fff3b0'), M(x=0.5, s=0.24, pose='cheer', expr='grin')], bg=NIGHT, transition='wipe')
    add(S(41), [PU('MYTH OR FACT?', 0.5, 0.1, 0.07, box='#ffbe0b', rot=-4), M(x=0.5, s=0.16, pose='up', expr='grin')], bg='#ff006e', pattern='rays', transition='zoom')
    add(S(42), [GUT(x=0.4, s=0.46, squeeze=1, rumble=1), M(pose='think', expr='think'), E('🍽️', 0.68, 0.26, 0.07, at=F(42, 0.6), sound='pop')], bg='#8338ec', transition=X)
    add(S(43), [GUT(x=0.4, s=0.46, squeeze=1, rumble=1), M(pose='think', expr='smug'),
                *[E(e, 0.72, 0.24, 0.14, at=F(43, 1.0, 0.25 + 1.1 * i), out=F(43, 1.0, 1.25 + 1.1 * i), anim='bounce', sound='tap') for i, e in enumerate(['3️⃣', '2️⃣', '1️⃣'])]],
        bg='#8338ec', transition=X)
    add(S(44), [PU('MYTH!', 0.5, 0.14, 0.09, box='#ff006e', color='#ffffff', rot=-4), M(x=0.5, s=0.2, pose='cheer', expr='wow')], bg='#ffbe0b', pattern='rays', transition='zoom')
    add(S(45), [GUT(x=0.3, s=0.42, squeeze=1, rumble=0.7), GUT(x=0.66, s=0.42, squeeze=1, food=1, rumble=0.7, at=F(45, 0.5), sound='growl')], bg='#264653', transition=X)
    add(S(46), [*KITCHEN(), dict(type='desk', x=0.3, y=0.84, s=0.36), dict(type='sandwich', x=0.3, y=0.66, s=0.16, unwrap=1), GUT(x=0.62, y=0.46, s=0.4, squeeze=1, food=1)],
        transition='whip')
    add(S(47), [*LIB(), M(x=0.5, s=0.22, pose='shrug', expr='think'), E('❓', 0.5, 0.2, 0.08, at=F(47, 0.5), wobble=10, wobble_hz=3, sound='boing')], transition=X)
    add(S(48), [GUT(x=0.4, squeeze=1, food=1), dict(type='waves', x=0.4, y=0.6, s=0.12, dir=0, arc=360, n=2, color='#adb5bd'), M(pose='point', look=-1, expr='happy')],
        bg='#2a9d8f', transition='zoom')
    add(S(49), [*KITCHEN(), dict(type='desk', x=0.5, y=0.84, s=0.5), GUT(x=0.5, y=0.42, s=0.36, squeeze=1, food=1), E('🛏️', 0.5, 0.42, 0.1, at=F(49, 0.5), sound='pop')], transition=X,
        cam={'z': [(S(49), 1.0), (F(49, 1.0), 1.2)]})
    add(S(50), [GUT(x=0.4, squeeze=1, gas=1, kf={'rumble': [(S(50), 0), (F(50, 0.6), 1)]}, at=S(50)), M(pose='up', expr='wow')], bg='#9d0208', transition='whip',
        cam={'z': [(F(50, 0.55), 1.0), (F(50, 0.75), 1.25)]})
    add(S(51), [*LIB(), M(x=0.5, s=0.22, pose='shrug', expr='sad'), dict(type='scroll', x=0.22, y=0.5, s=0.18, kf={'open': [(S(51), 0), (F(51, 0.4), 1)]})], transition='wipe')
    add(S(52), [*KITCHEN(), dict(type='desk', x=0.36, y=0.84, s=0.4), dict(type='sandwich', x=0.36, y=0.66, s=0.16, unwrap=1), GUT(x=0.36, y=0.38, s=0.26, squeeze=1, rumble=0.4, food=1),
                M(x=0.72, s=0.2, pose='rant', expr='angry')], transition=X)
    add(S(53), [*LAB(), dict(type='desk', x=0.45, y=0.84, s=0.5), dict(type='waterbottle', x=0.4, y=0.6, s=0.24, fill=1), dict(type='waterbottle', x=0.52, y=0.6, s=0.24, fill=0.25, label='#ff006e'),
                M(x=0.82, pose='point', look=-1, expr='grin')], transition='whip')
    # 54-61 Try it yourself: two bottles
    add(S(54), [PU('TRY IT YOURSELF', 0.5, 0.1, 0.07, box='#ffffff', rot=-4), M(x=0.5, s=0.16, pose='cheer', expr='grin')], bg='#06d6a0', pattern='rays', transition='zoom')
    add(S(55), [*LAB(), dict(type='desk', x=0.45, y=0.84, s=0.6), dict(type='waterbottle', x=0.32, y=0.6, s=0.26, fill=1, at=F(55, 0.1), sound='pop'),
                dict(type='waterbottle', x=0.56, y=0.6, s=0.26, fill=0.25, label='#ff006e', at=F(55, 0.55), sound='pop'), M(x=0.84, pose='present', expr='happy', look=-1)], transition=X)
    add(S(56), [*LAB(), dict(type='desk', x=0.45, y=0.84, s=0.6), dict(type='waterbottle', x=0.32, y=0.6, s=0.26, fill=1, kf={'shake': [(F(56, 0.4), 0), (F(56, 0.5), 1), (F(56, 0.8), 0)]}),
                dict(type='waterbottle', x=0.56, y=0.6, s=0.26, fill=0.25, label='#ff006e', kf={'shake': [(F(56, 0.8), 0), (F(56, 0.9), 1)]}), M(x=0.84, pose='point', look=-1, expr='happy')],
        transition=X)
    add(S(57), [*LAB(), dict(type='desk', x=0.45, y=0.84, s=0.6), dict(type='waterbottle', x=0.32, y=0.6, s=0.26, fill=1), dict(type='waterbottle', x=0.56, y=0.6, s=0.26, fill=0.25, label='#ff006e'),
                M(x=0.84, pose='hips', expr='smug'), E('⏳', 0.84, 0.3, 0.06, at=F(57, 1.0, 0.2), spin=90, sound='tick')], transition=X,
        cam={'z': [(F(57, 1.0), 1.0), (F(57, 1.0, 3.5), 1.15)]})
    add(S(58), [*LAB(), dict(type='waterbottle', x=0.42, y=0.48, s=0.5, fill=1, shake=1), M(x=0.82, s=0.18, pose='up', expr='think', look=-1)], transition='zoom')
    add(S(59), [*LAB(), dict(type='waterbottle', x=0.42, y=0.48, s=0.5, fill=0.25, label='#ff006e', shake=1, sound='slosh'), M(x=0.82, s=0.18, pose='cheer', expr='wow', look=-1)], transition='whip')
    add(S(60), [*LAB(), dict(type='waterbottle', x=0.3, y=0.5, s=0.4, fill=1, shake=1), dict(type='waterbottle', x=0.62, y=0.5, s=0.4, fill=0.25, label='#ff006e', shake=1, sound='slosh')],
        transition=X)
    add(S(61), [GUT(x=0.26, s=0.4, squeeze=1, food=1), GUT(x=0.66, s=0.4, squeeze=1, gas=1, rumble=1, at=F(61, 0.45), sound='growl'), dict(type='sandwich', x=0.26, y=0.12, s=0.1, unwrap=1)],
        bg='#264653', transition='zoom')
    # 62-63 subscribe ask (middle of the video)
    add(S(62), [dict(type='subbutton', x=0.42, y=0.42, s=0.42, text=tr('SUBSCRIBE'), kf={'press': [(F(62, 0.75), 0), (F(62, 0.85), 1)], 'bell': [(F(62, 0.85), 0), (F(62, 0.95), 1)]}),
                M(x=0.82, s=0.2, pose='point', look=-1, expr='grin')], bg='#e63946', pattern='rays', transition='whip')
    add(S(63), [dict(type='subbutton', x=0.42, y=0.42, s=0.42, text=tr('SUBSCRIBE'), press=1, bell=1), GUT(x=0.42, y=0.82, s=0.2, squeeze=1),
                M(x=0.82, s=0.2, pose='hips', expr='happy')], bg='#e63946', transition=X)
    # 64-78 why so loud when hungry: ghrelin + the cleaning crew
    add(S(64), [*LIB(), M(x=0.64, s=0.2, pose='up', expr='think'), GUT(x=0.2, y=0.48, s=0.28, rumble=1, squeeze=1)], transition='wipe')
    add(S(65), [*LIB(), M(x=0.5, s=0.22, pose='talk', expr='grin'), E('✌️', 0.5, 0.25, 0.07, at=F(65, 0.3), sound='pop')], transition=X)
    add(S(66), [GUT(x=0.4, hl='stomach', kf={'ghrelin': [(F(66, 0.6), 0), (F(66, 0.8), 1)]}), PU('GHRELIN', 0.76, 0.14, 0.06, box='#06d6a0', at=F(66, 0.7))], bg='#1b4332', transition='zoom')
    add(S(67), [GUT(x=0.4, ghrelin=1), M(pose='present', expr='happy')], bg='#1b4332', transition=X, cam={'z': [(S(67), 1.0), (F(67, 1.0), 1.5)], 'y': [(S(67), 0.0), (F(67, 1.0), -0.2)]})
    add(S(68), [dict(type='head', x=0.36, y=0.38, s=0.42, expr='wow'), GUT(x=0.36, y=1.05, s=0.6, ghrelin=1, squeeze=1, kf={'rumble': [(F(68, 0.55), 0), (F(68, 0.7), 1)]}),
                M(pose='point', look=-1, expr='grin'), E('🍔', 0.36, 0.1, 0.08, at=F(68, 0.3), wobble=10, wobble_hz=3, sound='pop')], bg='#1b4332', transition=X)
    add(S(69), [*STREET(), M(x=0.5, s=0.2, pose='talk', expr='grin')], transition='whip')
    add(S(70), [GUT(x=0.4, sweep=1), E('⏰', 0.76, 0.2, 0.07, at=F(70, 0.2), wobble=12, wobble_hz=4, sound='ding'), PU('~2 H', 0.76, 0.36, 0.05, box='#ffffff', at=F(70, 0.35))],
        bg='#023e8a', transition='zoom')
    add(S(71), [*LAB(), P('sci', 0.3, s=0.2, pose='present', expr='happy', talk=True), GUT(x=0.66, y=0.44, s=0.4, sweep=1)], transition=X)
    add(S(72), [GUT(x=0.4, sweep=1), P('sweeper1', 0.82, s=0.17, pose='cheer', expr='grin', at=F(72, 0.2), anim='slide'), PU('CLEANING CREW', 0.5, 0.1, 0.055, box='#4cc9f0', at=F(72, 0.5))],
        bg='#023e8a', transition=X)
    add(S(73), [*STREET(), E('🎉', 0.2, 0.25, 0.06), P('sweeper1', 0.2, s=0.16, pose='scoop', expr='grin', xs=[(S(73), 0.1), (F(73, 1.0), 0.5)]),
                dict(type='broom', x=0.28, y=0.88, s=0.2, sweep=1, xs=[(S(73), 0.18), (F(73, 1.0), 0.58)]),
                P('sweeper2', 0.5, s=0.16, pose='scoop', expr='happy', xs=[(S(73), 0.4), (F(73, 1.0), 0.8)]), dict(type='broom', x=0.58, y=0.88, s=0.2, sweep=1, xs=[(S(73), 0.48), (F(73, 1.0), 0.88)], sound='whoosh_soft')],
        bg='#8ecae6', transition='whip')
    add(S(74), [GUT(x=0.4, sweep=1, food=0), M(pose='hips', expr='happy')], bg='#023e8a', transition=X, cam={'z': [(S(74), 1.0), (F(74, 1.0), 1.15)]})
    add(S(75), [*LIB(), dict(type='broom', x=0.45, y=0.86, s=0.5, sweep=1, sound='whoosh'), M(x=0.82, s=0.18, pose='up', expr='wow', look=-1)], bg='#e9d8a6', transition='wipe',
        cam={'z': [(S(75), 1.0), (F(75, 1.0), 0.9)]})
    add(S(76), [GUT(x=0.4, sweep=1, kf={'rumble': [(F(76, 0.5), 0), (F(76, 0.65), 1)]}, sound='growl'), dict(type='barrel', x=0.8, y=0.6, s=0.16, kf={'shake': [(F(76, 0.6), 1)]}, at=F(76, 0.55))],
        bg='#023e8a', transition=X, cam={'z': [(S(76), 1.0), (F(76, 0.6), 1.0), (F(76, 0.7), 1.15)]})
    add(S(77), [GUT(x=0.36, rumble=1), E('🍕', 0.62, 0.2, 0.06, at=F(77, 0.5), sound='pop'), M(pose='nono', expr='smug')], bg='#9d0208', transition='whip')
    add(S(78), [GUT(x=0.4, sweep=1, rumble=0.6), P('sweeper1', 0.82, s=0.17, pose='cheer', expr='grin')], bg='#023e8a', transition=X)
    # 79-83 the small intestine twist (pays off the hook)
    add(S(79), [*LIB(), M(x=0.5, s=0.22, pose='point', expr='smug')], transition='zoom')
    add(S(80), [GUT(x=0.4, squeeze=1, hl='stomach', rumble=0.5), M(pose='nono', expr='grin')], bg='#3a0ca3', transition=X)
    add(S(81), [GUT(x=0.4, squeeze=1, gas=1, hl='small', rumble=1, sound='growl'), PU('SMALL INTESTINE', 0.76, 0.2, 0.045, box='#ffb3c6', at=F(81, 0.5))], bg='#3a0ca3', transition=X)
    add(S(82), [*CIRCUS(), GUT(x=0.3, s=0.36, hl='small', squeeze=1, gas=1), M(x=0.7, s=0.2, pose='cheer', expr='grin'),
                dict(type='waves', x=0.3, y=0.5, s=0.14, dir=0, arc=360, color='#ffbe0b', at=F(82, 0.6), sound='choir')], bg='#240046', sparkles=True, transition='whip')
    add(S(83), [GUT(x=0.4, hl='stomach', squeeze=0.3), dict(type='steamburst', x=0.48, y=0.22, s=0.15, at=F(83, 0.3), sound='steam'), M(pose='shrug', expr='sad')], bg='#6c757d', transition=X)
    # 84-90 silent belly + pain
    add(S(84), [*CLINIC(), M(x=0.5, s=0.22, pose='up', expr='wow')], transition='wipe', cam={'z': [(S(84), 1.0), (F(84, 1.0), 1.2)]})
    add(S(85), [*CLINIC(), P('patient', 0.3, s=0.2, pose='down', expr='happy'),
                dict(type='stethoscope', x=0.33, y=0.76, s=0.14, listen=1, angle=-30), P('doc', 0.64, s=0.2, pose='pointL', expr='happy', talk=True),
                dict(type='scope', x=0.86, y=0.4, s=0.2, amp=0.8)], transition=X)
    add(S(86), [*CLINIC(), P('patient', 0.3, s=0.2, pose='down', expr='sad'), dict(type='stethoscope', x=0.33, y=0.76, s=0.14, angle=-30), P('doc', 0.64, s=0.2, pose='think', expr='think', talk=True),
                dict(type='scope', x=0.86, y=0.4, s=0.2, kf={'amp': [(F(86, 0.4), 0.8), (F(86, 0.6), 0)]})], transition=X)
    add(S(87), [GUT(x=0.36, hl='pipe'), dict(type='scope', x=0.76, y=0.4, s=0.24, amp=0), PU('SILENT + PAIN = DOCTOR', 0.5, 0.08, 0.045, box='#ffffff', at=F(87, 0.4))],
        bg='#495057', transition='zoom')
    add(S(88), [*LIB(), GUT(x=0.3, y=0.46, s=0.36, squeeze=1, gas=1, rumble=1, sound='growl'), M(x=0.68, s=0.2, pose='cheer', expr='grin', look=-1),
                E('👍', 0.68, 0.28, 0.07, at=F(88, 0.7), sound='ding')], transition='whip')
    add(S(89), [*LIB(), P('librarian', 0.3, s=0.2, pose='nono', expr='angry'), M(x=0.7, s=0.2, pose='shrug', expr='sad')], transition=X)
    add(S(90), [*LIB(), P('librarian', 0.25, s=0.2, pose='nono', expr='angry'), M(x=0.62, s=0.18, pose='rant', expr='grin', talk=True),
                dict(type='broom', x=0.82, y=0.86, s=0.22, sweep=1, at=F(90, 0.5), sound='whoosh_soft')], transition=X, cam={'z': [(S(90), 1.0), (F(90, 1.0), 1.15)]})
    # 91-95 make it quieter
    add(S(91), [*KITCHEN(), M(x=0.5, s=0.22, pose='think', expr='think'), dict(type='speaker', x=0.22, y=0.6, s=0.16, kf={'loud': [(S(91), 1), (F(91, 1.0), 0.2)]})], transition='wipe')
    add(S(92), [*KITCHEN(), dict(type='desk', x=0.36, y=0.84, s=0.4), dict(type='sandwich', x=0.36, y=0.62, s=0.2, kf={'unwrap': [(F(92, 0.4), 0), (F(92, 0.7), 1)]}, sound='crinkle'),
                M(x=0.72, s=0.2, pose='cheer', expr='grin')], transition=X)
    add(S(93), [GUT(x=0.3, s=0.44, squeeze=1, kf={'food': [(S(93), 0), (F(93, 0.4), 1)]}), dict(type='waterbottle', x=0.7, y=0.5, s=0.36, fill=1, shake=1)], bg='#2a9d8f', transition='zoom')
    add(S(94), [*LIB(), M(x=0.5, s=0.22, pose='shrug', expr='smug'), dict(type='waterbottle', x=0.2, y=0.6, s=0.24, fill=0.25, label='#ff006e', shake=1, sound='slosh')], transition='whip')
    add(S(95), [GUT(x=0.4, squeeze=1, gas=1, rumble=0.7), dict(type='waves', x=0.4, y=0.5, s=0.4, dir=0, arc=360, n=3, color='#adb5bd', at=F(95, 0.5)), M(pose='hips', expr='happy')],
        bg='#264653', transition=X)
    # 96-101 summary: one fresh picture per point
    add(S(96), [*CIRCUS(), M(x=0.5, s=0.22, pose='present', expr='grin')], bg='#240046', sparkles=True, transition='zoom')
    add(S(97), [*GREECE(), P('greek', 0.3, s=0.2, pose='talk', expr='grin', talk=True), PU('BORBORYGMI', 0.4, 0.12, 0.06, box='#ffbe0b', at=F(97, 0.3))], bg='#8ecae6', transition='whip')
    add(S(98), [*CIRCUS(), dict(type='balloon', x=0.5, y=0.48, s=0.7, fill=0.5, squeeze=1, sleeve='#ff006e', sound='slosh')], bg='#240046', transition=X)
    add(S(99), [GUT(x=0.28, s=0.4, squeeze=1, food=1), GUT(x=0.66, s=0.4, squeeze=1, gas=1, rumble=1, at=F(99, 0.55), sound='growl')], bg='#264653', transition=X)
    add(S(100), [GUT(x=0.36, kf={'ghrelin': [(S(100), 1), (F(100, 0.45), 0)], 'sweep': [(F(100, 0.4), 0), (F(100, 0.5), 1)]}),
                 P('sweeper1', 0.82, s=0.17, pose='scoop', expr='grin', at=F(100, 0.45), anim='slide')], bg='#023e8a', transition='zoom')
    add(S(101), [GUT(x=0.4, squeeze=1, gas=1, hl='small', rumble=0.6), M(pose='point', look=-1, expr='smug')], bg='#3a0ca3', transition=X)
    # 102-105 the ending gag, comment question, sign-off
    add(S(102), [*LIB(), M(x=0.5, s=0.22, pose='hips', expr='cool', xs=[(S(102), 1.15), (F(102, 0.5), 0.5)], sound='whoosh_soft'),
                 dict(type='sandwich', x=0.62, y=0.72, s=0.08, xs=[(S(102), 1.27), (F(102, 0.5), 0.62)])], transition='whip')
    add(S(103), [*LIB(), P('reader1', 0.14, s=0.15, expr='happy', flip=True), P('librarian', 0.32, s=0.18, pose='down', expr='happy'), M(x=0.68, s=0.2, pose='down', expr='happy'),
                 dict(type='sandwich', x=0.68, y=0.66, s=0.14, kf={'unwrap': [(F(103, 0.55), 0), (F(103, 0.9), 1)]}, crinkle=True, at=F(103, 0.5), sound='crinkle')], transition=X,
        cam={'z': [(S(103), 1.0), (F(103, 0.5), 1.0), (F(103, 0.6), 1.3)], 'x': [(F(103, 0.5), 0.0), (F(103, 0.6), 0.12)], 'y': [(F(103, 0.5), 0.0), (F(103, 0.6), 0.06)]})
    add(F(103, 0.85), [*LIB(), P('reader1', 0.14, s=0.15, expr='angry', flip=True, pose='nono'), P('librarian', 0.32, s=0.18, pose='nono', expr='angry'),
                       M(x=0.68, s=0.2, pose='up', expr='wow'), dict(type='sandwich', x=0.68, y=0.66, s=0.14, unwrap=1, crinkle=True), E('🤫', 0.32, 0.3, 0.07, sound='record_scratch')], transition=X)
    add(S(104), [*LIB(), M(x=0.62, s=0.22, pose='talk', expr='grin'), GUT(x=0.26, y=0.48, s=0.32, squeeze=1, rumble=0.5),
                 E('💬', 0.82, 0.2, 0.08, at=F(104, 0.7), anim='bounce', sound='pop')], transition='wipe')
    add(S(105), [*LIB(), M(x=0.5, s=0.22, pose='wave', expr='grin'), dict(type='confetti', at=F(105, 0.4))], transition=X)

    mascots = {'host': {'shirt': shirt, 'hair': '#2b1a12'},
               'librarian': {'shirt': '#6a4c93', 'hair': '#adb5bd', 'glasses': True},
               'reader1': {'shirt': '#ff006e', 'hair': '#6f4518'}, 'reader2': {'shirt': '#06d6a0', 'hair': '#1b1712', 'hat': 'cap', 'cap': '#3a86ff', 'glasses': True},
               'doc': {'shirt': '#ffffff', 'hair': '#3d2b1f', 'glasses': True, 'tie': '#3a86ff'}, 'sci': {'shirt': '#ffffff', 'hair': '#1b1712', 'glasses': True, 'tie': '#06d6a0'},
               'greek': {'shirt': '#f8f9fa', 'beard': '#e9ecef', 'hair': '#e9ecef'}, 'clown': {'shirt': '#ff006e', 'hat': 'tophat', 'vest': '#ffbe0b'},
               'sweeper1': {'shirt': '#fb8500', 'hat': 'cap', 'cap': '#fb8500', 'vest': '#ffd60a'}, 'sweeper2': {'shirt': '#fb8500', 'hat': 'hardhat', 'vest': '#ffd60a', 'stubble': '#3d2b1f'},
               'patient': {'shirt': '#90e0ef', 'hair': '#6f4518'}}
    for s_ in sc:
        for it in s_['items']:
            if 'from_' in it: it['from'] = it.pop('from_')
    return dict(format='long', mascots=mascots, music={'level': 0.09}, scenes=sc)

if __name__ == '__main__':
    lang = sys.argv[1] if len(sys.argv) > 1 else 'en'
    json.dump(build(lang), open(f'videos/growl_{lang}/scenes.json', 'w'), ensure_ascii=False, indent=0)
    print('ok', lang)
