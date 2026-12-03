"""Scenes for 'Why Do I Sound So Weird on Recordings?' (long, 16:9), both languages: python3 examples/voice_scenes.py en|sk
Writes videos/voice_<lang>/scenes.json. Anchors are sentence numbers 0-91 (EN and SK scripts are aligned 1:1) plus a fraction of the
sentence's spoken span (F), so the same generator fits both voices.
Look (owner, 2026-12-03 'Animation first'): every scene is a drawn set with drawn props that move and characters acting in it.
New props for this story (props.py): head (x-ray head with the air road and the bone road), ear (ear cross-section), mic, phone,
speaker, chipmunk, barrel; room kinds studio and bedroom. Emoji only as small accents (<= 2 per scene).
Frame: Nori's own recording disaster -> the two roads to the inner ear -> finger experiment -> study -> Myth or Fact -> why we cringe.
"""
import json, sys

NIGHT, NAVY, INK = '#0b0d1f', '#14213d', '#1b1712'
TR = {"YOU'VE NEVER HEARD IT": 'TENTO HLAS NEPOZNÁŠ', 'AIR ROAD': 'CESTA VZDUCHOM', 'BONE ROAD': 'CESTA KOSŤOU', 'SHORTCUT': 'SKRATKA',
      'TRY IT YOURSELF': 'VYSKÚŠAJ SI TO', 'MYTH OR FACT?': 'MÝTUS ALEBO FAKT?', 'MYTH!': 'MÝTUS!', 'CLOSED': 'ZATVORENÉ',
      'OCCLUSION EFFECT': 'OKLÚZNY EFEKT', ' Hz': ' Hz', 'BASS': 'BASY'}

def build(lang='en'):
    tr = (lambda s: s) if lang == 'en' else (lambda s: TR.get(s, s)); shirt = '#1fd5ff' if lang == 'en' else '#ffbe0b'
    words = json.load(open(f'videos/voice_{lang}/audio/vo.words.json', encoding='utf8'))
    span = {}
    for w in words: a, b = span.get(w['sent'], (w['s'], w['e'])); span[w['sent']] = (min(a, w['s']), max(b, w['e']))
    # the scenes were written for the 92-line draft; six lines were added later (after draft 53, 65, 76, 83), so N() maps draft numbers
    # to final ones and FN/SN address the added lines (54, 55, 68, 80, 81, 89) directly
    N = lambda n: n + 2 * (n > 53) + (n > 65) + 2 * (n > 76) + (n > 83)
    def FN(n, frac=0.0, plus=0.0): a, b = span[n]; return {'sent': n, 'plus': round((b - a) * frac + plus, 3)}
    SN = lambda n: {'sent': n}
    F = lambda n, frac=0.0, plus=0.0: FN(N(n), frac, plus)
    S = lambda n: SN(N(n))
    M = lambda **k: dict(type='mascot', **{'x': 0.86, 'y': 0.98, 's': 0.17, **k})
    P = lambda who, x, **k: dict(type='mascot', who=who, x=x, **{'y': 0.98, 's': 0.15, 'talk': False, **k})   # another person (costumed)
    E = lambda e, x, y, s, **k: dict(type='emoji', e=e, x=x, y=y, s=s, **k)
    PU = lambda text, x, y, size=0.06, **k: dict(type='punch', text=tr(text), x=x, y=y, size=size, **{'box': '#ffffff', **k})
    WV = lambda x, y, s, d, color='#3a86ff', **k: dict(type='waves', x=x, y=y, s=s, dir=d, color=color, **k)
    HEAD = lambda **k: dict(type='head', **{'x': 0.42, 'y': 0.42, 's': 0.5, **k})
    SKY = lambda **k: dict(type='sky', anim='fade', float=False, sfx=False, **{'horizon': 0.72, 'sun_x': 0.85, 'sun_y': 0.18, 'ground': '#adb5bd', **k})
    STUDIO = lambda mx=0.42, live=0: [dict(type='room', kind='studio'), dict(type='desk', x=mx + 0.02, y=0.8, s=0.36), dict(type='mic', x=mx, y=0.6, s=0.24, live=live)]
    BEDROOM = lambda: [dict(type='room', kind='bedroom')]
    OFFICE = lambda: [dict(type='room', kind='office', wall='#dee2e6')]
    LAB = lambda: [dict(type='room', kind='lab')]
    STREET = lambda **k: [SKY(**k), dict(type='city', y=0.72, rows=2, color='#6d597a'), dict(type='tree', x=0.06, y=0.8, s=0.16), dict(type='tree', x=0.95, y=0.8, s=0.14, kind='pine')]
    BEAMS = lambda: [dict(type='beam', x=0.12, y=1.02, len=0.9, angle=-58, spread=10, color='#fff3b0', body='#495057'),
                     dict(type='beam', x=0.88, y=1.02, len=0.9, angle=-122, spread=10, color='#fff3b0', body='#495057')]
    ROADS = lambda: [SKY(horizon=0.45, ground='#95d5b2'), dict(type='hills', y=0.45, color='#52b788', color2='#95d5b2'),
                     dict(type='road', y=0.6, h=0.1, speed=0.4), dict(type='road', y=0.8, h=0.1, speed=0.4, color='#6c584c')]
    sc = []
    def add(at, items, bg=NAVY, **k): sc.append(dict(**({'at': at} if at is not None else {}), bg=bg, pattern=k.pop('pattern', 'none'), sparkles=k.pop('sparkles', False), items=items, **k))
    X = 'cut'

    # 0 hook, already moving on frame 0: Nori talks on a street, friends hear his voice through the air; one big text
    add(None, [*[{**i, 'instant': True} for i in STREET()], P('friend1', 0.2, instant=True, expr='happy'), P('friend2', 0.72, instant=True, expr='grin', flip=True),
               M(x=0.46, s=0.19, pose='talk', expr='grin', instant=True), WV(0.5, 0.42, 0.22, 180, instant=True, sound='whoosh'), WV(0.5, 0.42, 0.22, 0, instant=True),
               PU("YOU'VE NEVER HEARD IT", 0.5, 0.1, 0.055, instant=True, rot=-3, box='#ffbe0b'),
               dict(type='waves', x=0.46, y=0.38, s=0.1, dir=-90, arc=300, color='#ff7b00', n=3, at=F(0, 0.85), sound='boing')], zoom=0.04,
        cam={'z': [(F(0, 0.8), 1.0), (F(0, 1.0), 1.3)], 'y': [(F(0, 0.8), 0.0), (F(0, 1.0), -0.02)]})
    # 1 the recording sounds wrong
    add(S(1), [*BEDROOM(), dict(type='desk', x=0.4, y=0.82, s=0.36), dict(type='phone', x=0.4, y=0.6, s=0.22, mode='play', angle=-6),
               dict(type='speaker', x=0.18, y=0.62, s=0.18, loud=0.8, at=F(1, 0.35)), M(x=0.72, s=0.19, expr=[(S(1), 'happy'), (F(1, 0.3), 'wow'), (F(1, 0.75), 'sad')], pose=[(S(1), 'down'), (F(1, 0.3), 'up')])],
        transition=X, cam={'z': [(F(1, 0.3), 1.0), (F(1, 1.0), 1.15)]})
    # 2 Hi I'm Nori ... wanted to move to another planet
    add(S(2), [*STUDIO(0.36), M(x=0.66, s=0.2, pose=[(S(2), 'wave'), (F(2, 0.4), 'talk')], expr=[(S(2), 'grin'), (F(2, 0.55), 'wow')])], transition='zoom')
    add(F(2, 0.72), [dict(type='space', nebula='#3a86ff'), dict(type='planet', kind='mars', x=0.74, y=0.62, s=0.42), dict(type='planet', kind='earth', x=0.12, y=0.82, s=0.2),
               dict(type='rocket', x=0.2, y=0.6, s=0.18, angle=60, xs=[(F(2, 0.72), 0.2), (S(3), 0.62)], ys=[(F(2, 0.72), 0.1), (S(3), -0.25)], sound='whoosh')], bg=NIGHT, transition='whip')
    # 3 so today we find out
    add(S(3), [HEAD(x=0.36, expr='cringe', talk=0.4), E('❓', 0.36, 0.08, 0.08, at=F(3, 0.5), wobble=10, wobble_hz=3, sound='boing'), M(pose='point', look=-1, expr='think')], bg='#1d3557', transition='wipe')
    # 4-6 three promises: why / the finger test / which voice is real
    add(S(4), [HEAD(x=0.36, air=1, bone=0.8, talk=1), M(pose='present', expr='grin')], bg='#264653', transition=X)
    add(S(5), [HEAD(x=0.36, bone=1, talk=1, expr='wow', kf={'plug': [(S(5), 0), (F(5, 0.5), 1)]}), M(pose='cheer', expr='grin')], bg='#2a9d8f', transition=X)
    add(S(6), [dict(type='scale', x=0.42, y=0.5, s=0.36, kf={'tip': [(S(6), -0.6), (F(6, 0.4), 0.6), (F(6, 0.7), -0.3), (F(6, 0.9), 0.2)]}),
               dict(type='chipmunk', x=0.58, y=0.36, s=0.1, talk=1, ys=[(S(6), 0)]), M(x=0.26, y=0.46, s=0.08, expr='smug', pose='hips', talk=False),
               M(pose='shrug', expr=[(S(6), 'think'), (F(6, 0.6), 'smug')])], bg='#e76f51', pattern='rays', transition='zoom')
    # 7-14 Nori's studio disaster
    add(S(7), [*STUDIO(0.3), M(x=0.7, s=0.2, xs=[(S(7), 1.15), (F(7, 0.8), 0.7)], pose='wave', expr='grin', sound='whoosh_soft')], transition='whip')
    add(S(8), [*STUDIO(0.4), M(x=0.66, s=0.21, pose=[(S(8), 'present'), (F(8, 0.6), 'hips')], expr='smug')], transition=X,
        cam={'z': [(S(8), 1.0), (F(8, 1.0), 1.2)], 'x': [(S(8), 0.0), (F(8, 1.0), 0.04)]})
    add(S(9), [*STUDIO(0.44, live=1), M(x=0.64, s=0.22, pose='talk', expr='grin', look=-1), dict(type='confetti', at=F(9, 0.55))], transition=X,
        cam={'z': [(S(9), 1.15), (F(9, 1.0), 1.35)], 'x': [(S(9), 0.04), (F(9, 1.0), 0.05)]})
    add(S(10), [*BEAMS(), M(x=0.5, s=0.21, pose='hips', expr=[(S(10), 'happy'), (F(10, 0.55), 'cool')]), dict(type='halo', x=0.5, y=0.2, s=0.1, at=F(10, 0.6), sound='choir')],
        bg='#240046', sparkles=True, transition='zoom', zoom=0.1)
    add(S(11), [*BEDROOM(), dict(type='desk', x=0.45, y=0.84, s=0.4), dict(type='phone', x=0.45, y=0.5, s=0.36, mode='play', sound='tap'), M(x=0.8, pose='point', look=-1, expr='happy')],
        transition=X, cam={'z': [(S(11), 1.0), (F(11, 1.0), 1.2)]})
    add(S(12), [*STUDIO(0.22), dict(type='speaker', x=0.5, y=0.6, s=0.26, loud=1), dict(type='chipmunk', x=0.5, y=0.22, s=0.2, talk=1, at=F(12, 0.15), anim='bounce', sound='boing'),
                M(x=0.82, s=0.2, pose='up', expr='wow')], transition='whip')
    add(S(13), [*STUDIO(0.25), dict(type='speaker', x=0.6, y=0.6, s=0.22, loud=0.3), M(x=0.42, s=0.18, xs=[(S(13), 0.4), (F(13, 0.5), 0.45), (F(13, 0.6), 0.75)], pose='think', expr='think'),
                E('✅', 0.25, 0.22, 0.07, at=F(13, 0.3), sound='ding'), E('✅', 0.6, 0.3, 0.07, at=F(13, 0.85), sound='ding')], transition=X)
    add(S(14), [*STUDIO(0.25), M(x=0.6, s=0.24, pose='up', expr=[(S(14), 'think'), (F(14, 0.6), 'wow')]), dict(type='steamburst', x=0.6, y=0.28, s=0.25, at=F(14, 0.8), sound='steam')],
        transition=X, cam={'z': [(F(14, 0.5), 1.0), (F(14, 0.9), 1.5)], 'y': [(F(14, 0.5), 0.0), (F(14, 0.9), -0.2)], 'x': [(F(14, 0.5), 0), (F(14, 0.9), 0.1)]})
    # 15-24 how hearing works: the air road
    add(S(15), [SKY(horizon=0.7, ground='#52b788'), dict(type='hills', y=0.7), dict(type='tree', x=0.15, y=0.78, s=0.2), dict(type='speaker', x=0.32, y=0.66, s=0.2, loud=0.8),
                M(x=0.7, s=0.18, pose='think', expr='happy', look=-1)], bg='#8ecae6', transition='wipe')
    add(S(16), [SKY(horizon=0.75, ground='#52b788'), dict(type='speaker', x=0.14, y=0.55, s=0.3, loud=1, sound='thud'),
                WV(0.3, 0.55, 0.5, 0, n=6, hz=1.0, arc=50, at=F(16, 0.45)), M(x=0.86, pose='talk', expr='grin', look=-1)], bg='#8ecae6', transition=X,
        cam={'x': [(F(16, 0.4), 0.0), (F(16, 1.0), 0.08)]})
    EAR = lambda stage, **k: dict(type='ear', **{'x': 0.45, 'y': 0.42, 's': 0.72, 'wave': 1, 'stage': stage, **k})
    add(S(17), [EAR(1, kf={'wave': [(S(17), 0), (F(17, 0.5), 1)]}), M(pose='point', look=-1, expr='happy')], bg='#ffe8d6', transition='zoom')
    add(S(18), [EAR(2), M(pose='point', look=-1, expr='wow')], bg='#ffe8d6', transition=X, cam={'z': [(S(18), 1.0), (F(18, 0.6), 1.6)], 'x': [(S(18), 0.0), (F(18, 0.6), -0.02)]})
    add(S(19), [EAR(3), M(pose='point', look=-1, expr='grin')], bg='#ffe8d6', transition=X, cam={'z': [(S(19), 1.6), (F(19, 0.5), 1.8)], 'x': [(S(19), -0.02), (F(19, 0.5), 0.04)]})
    add(S(20), [EAR(4), M(pose='present', expr='happy'), E('🐌', 0.6, 0.15, 0.07, at=F(20, 0.7), sound='pop')], bg='#ffe8d6', transition=X,
        cam={'z': [(S(20), 1.8), (F(20, 0.6), 1.5)], 'x': [(S(20), 0.04), (F(20, 0.6), 0.1)]})
    add(S(21), [*BEDROOM(), dict(type='speaker', x=0.22, y=0.6, s=0.2, loud=1), M(x=0.5, s=0.2, pose='cheer', expr=[(S(21), 'grin'), (F(21, 0.7), 'angry')]),
                P('neighbor', 0.86, s=0.17, at=F(21, 0.68), pose='scoop', expr='grin', anim='slide'), dict(type='smoke', x=0.8, y=0.5, s=0.08, at=F(21, 0.72), sound='knock')],
        transition='wipe', cam={'x': [(F(21, 0.6), 0.0), (F(21, 0.8), 0.08)]})
    add(S(22), [HEAD(air=1, talk=1), PU('AIR ROAD', 0.78 if lang == 'en' else 0.7, 0.15, 0.055, box='#3a86ff', color='#ffffff', at=F(22, 0.5))], bg='#023e8a', transition='zoom')
    add(S(23), [*STREET(), P('friend1', 0.14, pose='talk', talk=True, expr='grin'), WV(0.2, 0.5, 0.12, 0, n=3),
                dict(type='speaker', x=0.42, y=0.62, s=0.16, loud=1, at=F(23, 0.35)), dict(type='phone', x=0.62, y=0.55, s=0.18, mode='play', at=F(23, 0.65)),
                M(x=0.86, pose='talk', expr='happy', look=-1)], transition='whip')
    add(S(24), [*OFFICE(), dict(type='chest', x=0.42, y=0.7, s=0.3, kf={'open': [(S(24), 0), (F(24, 0.7), 1)]}, sound='glass_tinkle'), M(x=0.72, s=0.2, pose='hips', expr='smug')], transition=X)
    # 25-35 the bone road
    add(S(25), [*STUDIO(0.3, live=1), M(x=0.56, s=0.21, pose='talk', expr='grin', look=-1), dict(type='waves', x=0.56, y=0.33, s=0.14, dir=-90, arc=300, color='#ff7b00', at=F(25, 0.6), sound='boing')],
        transition='wipe')
    add(S(26), [HEAD(air=1, talk=1)], bg='#023e8a', transition=X, cam={'z': [(S(26), 1.0), (F(26, 0.4), 1.7)], 'y': [(S(26), 0.0), (F(26, 0.4), 0.3)], 'x': [(S(26), 0), (F(26, 0.4), -0.08)]})
    add(S(27), [HEAD(talk=1, kf={'bone': [(S(27), 0), (F(27, 0.4), 1)]})], bg='#7f5539', transition=X,
        cam={'z': [(S(27), 1.7), (F(27, 0.7), 1.0)], 'y': [(S(27), 0.3), (F(27, 0.7), 0.0)], 'x': [(S(27), -0.08), (F(27, 0.7), 0)]})
    add(S(28), [HEAD(bone=1, talk=1), dict(type='signpost', x=0.8, y=0.62, s=0.2, text=tr('SHORTCUT'), color='#ff7b00', at=F(28, 0.6), sound='pop')], bg='#7f5539', transition=X)
    add(S(29), [HEAD(bone=1, talk=1, x=0.38), PU('BONE ROAD', 0.76 if lang == 'en' else 0.72, 0.15, 0.055, box='#ff7b00', color='#ffffff', at=F(29, 0.4))], bg='#9c6644', transition='zoom')
    add(S(30), [*ROADS(), dict(type='car', x=0.2, y=0.6, s=0.2, color='#3a86ff', xs=[(S(30), 0.1), (F(30, 1.0), 0.85)], sound='whoosh'),
                dict(type='car', x=0.2, y=0.8, s=0.2, color='#ff7b00', xs=[(F(30, 0.3), 0.1), (F(30, 1.0), 0.85)]), M(x=0.08, y=0.98, s=0.14, pose='point', expr='grin')],
        bg='#8ecae6', transition='whip')
    add(S(31), [*STUDIO(0.5), dict(type='speaker', x=0.22, y=0.55, s=0.22, loud=0.5, color='#3a86ff', facing=-1), dict(type='speaker', x=0.78, y=0.55, s=0.26, loud=1, color='#ff7b00'),
                M(x=0.5, s=0.18, pose='shrug', expr='think')], transition=X)
    add(S(32), [*OFFICE(), HEAD(x=0.3, y=0.4, s=0.36, bone=1, talk=1), P('doc1', 0.62, s=0.19, pose='pointL', expr='happy', talk=True), M(x=0.88, s=0.15, expr='think', pose='think', talk=False)],
        transition='wipe')
    add(S(33), [HEAD(bone=1, talk=1, x=0.4), dict(type='speaker', x=0.4, y=0.24, s=0.14, loud=1, at=F(33, 0.4), anim='bounce', sound='thud'), M(pose='cheer', expr='grin')],
        bg='#7f5539', transition=X)
    add(S(34), [*BEAMS(), M(x=0.5, s=0.21, pose='hips', expr='cool'), dict(type='halo', x=0.5, y=0.2, s=0.1)], bg='#240046', sparkles=True, transition='zoom')
    add(S(35), [*BEDROOM(), HEAD(x=0.36, y=0.4, s=0.36, bone=0.5, talk=0.6, kf={'plug': [(F(35, 0.6), 0), (F(35, 0.8), 0.6), (F(35, 0.9), 0.3)]}),
                M(x=0.75, s=0.2, pose='wave', expr='smug'), E('⏳', 0.62, 0.2, 0.06, at=F(35, 0.45), wobble=12, wobble_hz=2, sound='tick')], transition=X)
    # 36-43 the microphone only hears the air road
    add(S(36), [*STUDIO(0.5)], transition='whip', cam={'z': [(S(36), 1.0), (F(36, 1.0), 1.5)], 'y': [(S(36), 0.0), (F(36, 1.0), 0.06)], 'x': [(S(36), 0.0), (F(36, 1.0), 0.0)]})
    add(S(37), [dict(type='mic', x=0.25, y=0.45, s=0.3, live=1, pop_side=-1), dict(type='ear', x=0.62, y=0.42, s=0.5, wave=1, stage=0, at=F(37, 0.3)), M(pose='present', expr='happy', s=0.15)],
        bg='#ffe8d6', transition='zoom')
    add(S(38), [HEAD(x=0.3, bone=1, air=1, talk=1, s=0.44), dict(type='mic', x=0.72, y=0.45, s=0.28, live=1, pop=False), E('❌', 0.6, 0.2, 0.06, at=F(38, 0.6), sound='thud')], bg='#1d3557', transition=X)
    add(S(39), [*ROADS(), dict(type='car', x=0.2, y=0.6, s=0.2, color='#3a86ff', xs=[(S(39), 0.1), (F(39, 1.0), 0.85)]), dict(type='signpost', x=0.45, y=0.72, s=0.18, text=tr('CLOSED'), color='#d62828', at=F(39, 0.5), sound='thud'),
                dict(type='car', x=0.25, y=0.8, s=0.2, color='#ff7b00', shake=1)], bg='#8ecae6', transition='whip')
    add(S(40), [*BEDROOM(), dict(type='desk', x=0.4, y=0.84, s=0.38), dict(type='phone', x=0.4, y=0.6, s=0.22, mode='play'), WV(0.43, 0.5, 0.18, 0, n=3),
                dict(type='tumbleweed', x=0.3, y=0.86, s=0.08, at=F(40, 0.5), xs=[(F(40, 0.5), -0.05), (S(41), 0.9)]), M(x=0.8, s=0.19, pose='shrug', expr='sad')], transition=X)
    add(S(41), [*OFFICE(), P('doc2', 0.2, s=0.19, pose='talk', talk=True, expr='happy'), dict(type='speaker', x=0.5, y=0.58, s=0.2, loud=0.5),
                dict(type='chipmunk', x=0.68, y=0.68, s=0.14, talk=1, at=F(41, 0.6), anim='bounce', sound='boing'), M(x=0.88, s=0.15, pose='up', expr='wow', talk=False)], transition='wipe')
    add(S(42), [*BEAMS(), P('band1', 0.25, s=0.18, pose='cheer', expr='grin'), P('band2', 0.75, s=0.18, pose='talk', expr='grin', flip=True),
                dict(type='beam', x=0.5, y=-0.02, len=0.8, angle=90, spread=8, color='#ffffff', at=F(42, 0.45)), E('❓', 0.5, 0.55, 0.08, at=F(42, 0.7), wobble=10, wobble_hz=3, sound='record_scratch')],
        bg='#240046', sparkles=True, transition='zoom')
    add(S(43), [*BEDROOM(), dict(type='speaker', x=0.3, y=0.6, s=0.22, loud=0.6), M(x=0.62, s=0.2, pose='think', expr=[(S(43), 'happy'), (F(43, 0.5), 'sad')], look=-1)], transition=X,
        cam={'z': [(S(43), 1.0), (F(43, 1.0), 1.2)]})
    # 44-57 Try it yourself: plug your ears and hum
    add(S(44), [*LAB(), dict(type='desk', x=0.6, y=0.82, s=0.4), M(x=0.62, s=0.2, pose='cheer', expr='grin')], transition='whip')
    add(S(45), [PU('TRY IT YOURSELF', 0.5, 0.1, 0.07, box='#ffffff', rot=-4), M(x=0.5, s=0.16, pose='cheer', expr='grin')], bg='#06d6a0', pattern='rays', transition='zoom')
    add(S(46), [HEAD(bone=1, talk=1, kf={'plug': [(F(46, 0.2), 0), (F(46, 0.5), 1)]}), M(pose='up', expr='happy', s=0.15)], bg='#2a9d8f', transition=X)
    add(S(47), [HEAD(bone=1, talk=1, air=1, kf={'plug': [(F(47, 0.2), 1), (F(47, 0.5), 0)]}), M(pose='talk', expr='happy', s=0.15)], bg='#2a9d8f', transition=X)
    pz = F(48, 1.0)
    add(S(48), [HEAD(bone=1, talk=1, kf={'plug': [(S(48), 0), (F(48, 1.0, 0.6), 1), (F(48, 1.0, 2.0), 1), (F(48, 1.0, 2.6), 0), (F(48, 1.0, 3.6), 0), (F(48, 1.0, 4.2), 1)]}),
                M(x=0.84, s=0.18, pose='think', expr='smug'), E('⏳', 0.75, 0.2, 0.06, at=F(48, 0.6), spin=90, sound='tick')], bg='#2a9d8f', transition=X)
    add(S(49), [HEAD(bone=1, talk=1, plug=1, expr='wow'), dict(type='waves', x=0.42, y=0.4, s=0.32, dir=0, arc=360, n=4, color='#ff7b00', at=F(49, 0.5), sound='thud'),
                M(pose='cheer', expr='wow', s=0.15)], bg='#264653', transition='zoom')
    add(S(50), [HEAD(bone=1, talk=1, plug=1)], bg='#264653', transition=X, cam={'z': [(S(50), 1.0), (F(50, 0.5), 2.4)], 'x': [(S(50), 0.0), (F(50, 0.5), 0.1)], 'y': [(S(50), 0.0), (F(50, 0.5), 0.02)]})
    add(S(51), [HEAD(bone=1, talk=1, plug=1)], bg='#264653', transition=X, cam={'z': [(S(51), 2.4), (F(51, 1.0), 2.7)], 'x': [(S(51), 0.1), (F(51, 1.0), 0.1)], 'y': [(S(51), 0.02), (F(51, 1.0), 0.02)]})
    add(S(52), [*STUDIO(0.25), P('stranger', 0.62, s=0.2, pose='talk', expr='happy', talk=True, at=S(52)),
                dict(type='barrel', x=0.62, y=0.42, s=0.2, at=F(52, 0.55), anim='drop', kf={'shake': [(F(52, 0.55), 1)]}, sound='thud')], transition='whip')
    add(S(53), [*BEDROOM(), M(x=0.45, s=0.21, pose='talk', expr='wow'), dict(type='waves', x=0.45, y=0.32, s=0.16, dir=-90, arc=300, color='#ff7b00')], transition=X)
    # added: Montreal earplugs that reduce it; 34 people, 85 percent
    add(SN(54), [*LAB(), P('eng', 0.62, s=0.2, pose='present', expr='grin', talk=True), HEAD(x=0.3, y=0.4, s=0.34, bone=0.6, talk=0.5, plug=1)], transition='whip')
    add(SN(55), [*LAB(), *[P('t%d' % i, 0.07 + 0.086 * i, s=0.1, at=FN(55, 0.03 * i), expr='happy') for i in range(8)],
                 dict(type='counter', x=0.5, y=0.2, size=0.08, to=85, dur=1.4, suffix=' %', box='#ffffff', color=INK, at=FN(55, 0.35))], transition=X)
    add(S(54), [SKY(horizon=0.7, ground='#52b788'), dict(type='hills', y=0.7), P('friend3', 0.4, s=0.2, expr='wow', pose='up'),
                dict(type='waves', x=0.4, y=0.38, s=0.22, dir=-90, arc=320, color='#ff7b00', n=5, hz=1.6), M(x=0.84, pose='point', look=-1, expr='think')], bg='#8ecae6', transition='wipe')
    add(S(55), [*OFFICE(), P('patient', 0.3, s=0.2, expr='wow', pose='down'), dict(type='steamburst', x=0.3, y=0.4, s=0.18, at=F(55, 0.6), sound='steam'),
                dict(type='waves', x=0.3, y=0.4, s=0.24, dir=-90, arc=320, color='#ff7b00', n=4, at=F(55, 0.6)), P('doc1', 0.64, s=0.19, pose='present', flip=True, talk=True)], transition=X)
    add(S(56), [dict(type='cateye', x=0.34, y=0.42, s=0.26, color='#8ecae6', open=1, kf={'look': [(S(56), -1), (F(56, 0.4), 1), (F(56, 0.7), -1), (F(56, 1.0), 1)]}),
                dict(type='cateye', x=0.62, y=0.42, s=0.26, color='#8ecae6', open=1, kf={'look': [(S(56), -1), (F(56, 0.4), 1), (F(56, 0.7), -1), (F(56, 1.0), 1)]}),
                dict(type='waves', x=0.48, y=0.42, s=0.4, dir=0, arc=360, color='#ff7b00', n=3, at=F(56, 0.6), sound='tick')], bg='#ffd6a5', transition='zoom')
    add(S(57), [*BEDROOM(), M(x=0.4, s=0.21, pose='shrug', expr='flat'), P('neighbor', 0.85, s=0.17, pose='scoop', expr='grin'), dict(type='smoke', x=0.78, y=0.5, s=0.08, sound='knock')], transition=X)
    # 58-65 the study (JAIST, reported by Medical Xpress)
    add(S(58), [*LAB(), P('sci', 0.6, s=0.2, pose='think', expr='think'), M(x=0.86, pose='point', look=-1, expr='happy')], transition='whip')
    add(S(59), [*LAB(), *[P('student%d' % i, 0.14 + 0.15 * i, s=0.14, at=F(59, 0.25 + 0.06 * i), sound='pop', expr='happy') for i in range(5)]], transition=X)
    add(F(59, 0.65), [HEAD(palate=True, expr='wow', x=0.45, s=0.5)], bg='#1d3557', transition='zoom', cam={'z': [(F(59, 0.65), 1.0), (S(60), 1.5)], 'y': [(F(59, 0.65), 0.0), (S(60), 0.12)]})
    add(S(60), [HEAD(palate=True, expr='wow', x=0.45, s=0.5), P('sci', 0.86, s=0.17, pose='cheer', expr='grin')], bg='#1d3557', transition=X,
        cam={'z': [(S(60), 1.5), (F(60, 1.0), 1.0)], 'y': [(S(60), 0.12), (F(60, 1.0), 0.0)]})
    add(S(61), [HEAD(palate=True, bone=1, x=0.45), dict(type='mic', x=0.16, y=0.38, s=0.12, live=1, pop=False, at=F(61, 0.5), sound='pop')], bg='#1d3557', transition=X)
    add(S(62), [HEAD(palate=True, bone=1, x=0.4), dict(type='counter', x=0.8, y=0.2, size=0.07, to=1000, dur=1.5, sep=',' if lang == 'en' else ' ', suffix=' Hz', box='#ffffff', color=INK, at=F(62, 0.5))],
        bg='#1d3557', transition=X)
    add(S(63), [*ROADS(), dict(type='car', x=0.2, y=0.8, s=0.2, color='#ff7b00', xs=[(S(63), 0.1), (F(63, 1.0), 0.85)], sound='whoosh'), M(x=0.08, s=0.14, pose='cheer', expr='grin')],
        bg='#8ecae6', transition='whip')
    add(S(64), [*BEAMS(), dict(type='speaker', x=0.3, y=0.58, s=0.3, loud=1, color='#ff7b00'), M(x=0.7, s=0.24, pose='hips', expr='cool')], bg='#240046', transition='zoom')
    add(S(65), [HEAD(bone=1, talk=1, x=0.4), dict(type='speaker', x=0.4, y=0.24, s=0.14, loud=1), M(pose='cheer', expr='grin')], bg='#7f5539', transition=X)
    add(SN(68), [HEAD(bone=1, talk=1, x=0.4), dict(type='speaker', x=0.66, y=0.42, s=0.1, loud=0.8, facing=-1, at=FN(68, 0.3), sound='pop'), M(pose='present', expr='happy')], bg='#5a189a', transition='zoom')
    # 66-75 Myth or Fact?
    add(S(66), [dict(type='beam', x=0.5, y=-0.02, len=0.85, angle=90, spread=12, color='#fff3b0'), M(x=0.5, s=0.24, pose='think', expr='think')], bg=NIGHT, transition='wipe')
    add(S(67), [PU('MYTH OR FACT?', 0.5, 0.1, 0.07, box='#ffbe0b', rot=-4), M(x=0.5, s=0.16, pose='up', expr='grin')], bg='#ff006e', pattern='rays', transition='zoom')
    SC = lambda **k: dict(type='scale', x=0.45, y=0.52, s=0.4, **k)
    add(S(68), [SC(tip=0), M(x=0.28, y=0.48, s=0.08, expr='cool', pose='hips', talk=False, at=F(68, 0.2), sound='pop'),
                dict(type='chipmunk', x=0.62, y=0.4, s=0.11, talk=1, at=F(68, 0.55), sound='boing'), M(x=0.88, s=0.15, pose='think', expr='think')], bg='#8338ec', transition=X)
    add(S(69), [SC(tip=0), M(x=0.28, y=0.48, s=0.08, expr='cool', pose='hips', talk=False), dict(type='chipmunk', x=0.62, y=0.4, s=0.11, talk=1),
                M(x=0.88, s=0.15, pose='think', expr='smug'),
                *[E(e, 0.78, 0.2, 0.12, at=F(69, 1.0, 0.25 + 1.15 * i), out=F(69, 1.0, 1.25 + 1.15 * i), anim='bounce', sound='tap') for i, e in enumerate(['3️⃣', '2️⃣', '1️⃣'])]],
        bg='#8338ec', transition=X)
    add(S(70), [SC(kf={'tip': [(S(70), 0), (F(70, 0.6), 0.8)]}), M(x=0.28, y=0.48, s=0.08, expr='wow', pose='up', talk=False, ys=[(S(70), 0), (F(70, 0.6), -0.1)]),
                dict(type='chipmunk', x=0.62, y=0.4, s=0.11, talk=1, ys=[(S(70), 0), (F(70, 0.6), 0.08)]), PU('MYTH!', 0.45, 0.12, 0.08, box='#ff006e', color='#ffffff', at=F(70, 0.55))],
        bg='#8338ec', transition=X)
    add(S(71), [*BEAMS(), M(x=0.5, s=0.21, pose=[(S(71), 'hips'), (F(71, 0.6), 'shrug')], expr=[(S(71), 'cool'), (F(71, 0.6), 'sad')])], bg='#240046', transition='zoom')
    add(S(72), [*STREET(), P('friend1', 0.2, expr='happy'), P('friend2', 0.75, expr='happy', flip=True), M(x=0.48, s=0.19, pose='talk', expr='grin'),
                WV(0.5, 0.42, 0.2, 180), WV(0.5, 0.42, 0.2, 0), dict(type='mic', x=0.85, y=0.5, s=0.14, live=1, pop=False, at=F(72, 0.7), sound='pop')], transition='whip')
    add(S(73), [*OFFICE(), P('doc2', 0.25, s=0.19, pose='present', talk=True, expr='happy'), dict(type='phone', x=0.55, y=0.5, s=0.2, mode='play'),
                M(x=0.85, s=0.16, pose='up', expr='wow', talk=False)], transition=X)
    add(S(74), [*BEAMS(), M(x=0.5, s=0.16, y=0.9, pose='cheer', expr='cool'), dict(type='desk', x=0.5, y=0.95, s=0.14, at=F(74, 0.6)),
                M(x=0.5, y=1.0, s=0.07, expr='happy', pose='cheer', talk=False, at=F(74, 0.6), sound='pop')], bg='#240046', sparkles=True, transition=X,
        cam={'z': [(F(74, 0.5), 1.25), (F(74, 1.0), 1.0)]})
    add(S(75), [*STREET(), P('friend1', 0.2, expr='grin', pose='cheer'), P('friend2', 0.74, expr='grin', pose='cheer', flip=True),
                dict(type='chipmunk', x=0.47, y=0.66, s=0.16, talk=1, anim='bounce', sound='boing'), E('❤️', 0.47, 0.35, 0.06, at=F(75, 0.75), anim='bounce')], transition='wipe')
    # 76-84 why we cringe
    add(S(76), [*BEDROOM(), dict(type='phone', x=0.3, y=0.5, s=0.24, mode='play'), M(x=0.62, s=0.22, pose='shrug', expr=[(S(76), 'think'), (F(76, 0.5), 'sad')], look=-1)], transition='whip')
    add(SN(80), [*OFFICE(), P('patient', 0.24, s=0.18, pose='talk', talk=False, expr='happy'), dict(type='mic', x=0.42, y=0.48, s=0.16, live=1, pop=False),
                 P('doc2', 0.68, s=0.19, pose='pointL', expr='happy', talk=True)], transition='whip')
    add(SN(81), [*OFFICE(), P('patient', 0.24, s=0.18, pose='nono', expr='sad'), dict(type='phone', x=0.44, y=0.45, s=0.18, mode='play'),
                 P('doc2', 0.68, s=0.19, pose='shrug', expr='think', flip=True)], transition=X)
    add(S(77), [*OFFICE(), HEAD(x=0.36, y=0.4, s=0.36, bone=1, talk=0.5, expr='cringe'), P('doc2', 0.68, s=0.19, pose='pointL', talk=True, expr='think')], transition=X)
    add(S(78), [*ROADS(), dict(type='car', x=0.4, y=0.8, s=0.2, color='#ff7b00', shake=1), dict(type='signpost', x=0.6, y=0.72, s=0.18, text=tr('CLOSED'), color='#d62828')], bg='#8ecae6', transition='whip')
    add(S(79), [*BEDROOM(), M(x=0.45, s=0.24, pose='present', expr='happy'), dict(type='halo', x=0.45, y=0.2, s=0.1, at=F(79, 0.5), sound='choir')], transition=X)
    add(S(80), [*STREET(), P('stranger', 0.42, s=0.2, pose='talk', talk=True, expr='grin', at=F(80, 0.2), anim='slide', from_='left'),
                WV(0.45, 0.4, 0.15, 0, color='#3a86ff'), M(x=0.8, s=0.19, pose='rant', expr='angry', at=F(80, 0.6), sound='record_scratch')], transition=X)
    add(S(81), [*OFFICE(), P('patient', 0.22, s=0.17, pose='down', expr='sad'), dict(type='phone', x=0.4, y=0.45, s=0.16, mode='play'),
                dict(type='scroll', x=0.62, y=0.42, s=0.16, kf={'open': [(F(81, 0.5), 0), (F(81, 0.8), 1)]}), P('doc1', 0.85, s=0.17, pose='think', expr='think', flip=True)], transition='wipe')
    add(S(82), [*OFFICE(), P('patient', 0.25, s=0.2, pose='rant', expr='angry', at=S(82)), P('doc1', 0.72, s=0.2, pose='shrug', expr='happy', flip=True, at=F(82, 0.5), sound='ding')], transition=X)
    add(S(83), [*BEDROOM(), M(x=0.45, s=0.24, pose='shrug', expr='sad'), P('critic', 0.62, y=0.44, s=0.06, pose='rant', expr='angry', at=F(83, 0.3), sound='pop')], transition=X,
        cam={'z': [(S(83), 1.0), (F(83, 0.6), 1.35)], 'y': [(S(83), 0.0), (F(83, 0.6), -0.15)], 'x': [(S(83), 0.0), (F(83, 0.6), 0.0)]})
    add(SN(89), [*STREET(), P('friend1', 0.2, expr='think', pose='think'), P('friend3', 0.74, expr='smug', pose='hips', flip=True), M(x=0.47, s=0.19, pose='talk', expr='grin'),
                 WV(0.5, 0.42, 0.2, 180), WV(0.5, 0.42, 0.2, 0), E('🤔', 0.2, 0.25, 0.06, at=FN(89, 0.6), sound='tick')], transition='wipe')
    add(S(84), [*STUDIO(0.32, live=1), P('doc3', 0.12, s=0.17, pose='cheer', expr='grin', talk=True), M(x=0.58, s=0.2, pose='talk', expr='grin', look=-1),
                dict(type='speaker', x=0.82, y=0.55, s=0.16, loud=0.6, facing=-1)], transition='whip')
    # 85-91 the answer, the hook pays off, one ask
    add(S(85), [HEAD(air=1, bone=1, talk=1), M(pose='up', expr='think')], bg='#3a0ca3', transition='zoom')
    add(S(86), [HEAD(air=1, talk=1, kf={'bone': [(S(86), 1), (F(86, 0.4), 0)]}), dict(type='mic', x=0.8, y=0.45, s=0.22, live=1, pop=False, at=F(86, 0.2))], bg='#3a0ca3', transition=X)
    add(S(87), [*STREET(), P('friend1', 0.16, expr='happy'), P('friend2', 0.32, expr='grin'), P('friend3', 0.72, expr='happy', flip=True), dict(type='phone', x=0.5, y=0.5, s=0.2, mode='play'),
                dict(type='halo', x=0.5, y=0.22, s=0.08, at=F(87, 0.75), sound='choir')], transition='wipe')
    add(S(88), [*STREET(), P('friend1', 0.2, expr='happy'), P('friend2', 0.72, expr='grin', flip=True), M(x=0.46, s=0.19, pose='talk', expr='grin'),
                WV(0.5, 0.42, 0.22, 180), WV(0.5, 0.42, 0.22, 0)], transition='zoom', cam={'z': [(S(88), 1.0), (F(88, 1.0), 1.15)]})
    add(S(89), [*BEDROOM(), dict(type='phone', x=0.42, y=0.5, s=0.32, mode='rec', at=F(89, 0.5), sound='camera_beep'), M(x=0.78, s=0.2, pose='point', look=-1, expr='grin')], transition=X,
        cam={'z': [(F(89, 0.5), 1.0), (F(89, 1.0), 1.15)]})
    add(S(90), [*STUDIO(0.3), M(x=0.62, s=0.22, pose='hips', expr='smug')], transition='whip')
    add(S(91), [*BEDROOM(), dict(type='phone', x=0.35, y=0.5, s=0.26, kf={}, mode='rec'), M(x=0.65, s=0.21, pose='talk', expr='grin'),
                E('💬', 0.8, 0.2, 0.08, at=F(91, 0.75), anim='bounce', sound='pop')], transition=X)
    mascots = {'host': {'shirt': shirt, 'hair': '#2b1a12'},
               'friend1': {'shirt': '#ff006e', 'hair': '#6f4518'}, 'friend2': {'shirt': '#06d6a0', 'hair': '#1b1712', 'hat': 'cap', 'cap': '#3a86ff'},
               'friend3': {'shirt': '#ffbe0b' if lang == 'en' else '#ff6b6b', 'hair': '#9c6644', 'glasses': True},
               'doc1': {'shirt': '#ffffff', 'hair': '#adb5bd', 'glasses': True, 'tie': '#3a86ff'}, 'doc2': {'shirt': '#2ec4b6', 'hair': '#1b1712', 'hat': 'cap', 'cap': '#2ec4b6', 'stubble': '#3d2b1f'},
               'doc3': {'shirt': '#ffffff', 'hair': '#3d2b1f', 'tie': '#e63946', 'glasses': True},
               'neighbor': {'shirt': '#fb5607', 'hat': 'hardhat', 'beard': '#6f4518'}, 'sci': {'shirt': '#ffffff', 'hair': '#1b1712', 'glasses': True, 'tie': '#06d6a0'},
               'stranger': {'shirt': '#6a4c93', 'hat': 'tophat', 'beard': '#adb5bd'}, 'patient': {'shirt': '#90e0ef', 'hair': '#6f4518'},
               'critic': {'shirt': '#1b1712', 'hat': 'police'}, 'eng': {'shirt': '#3a86ff', 'hat': 'hardhat', 'glasses': True},
               **{'t%d' % i: {'shirt': ['#ff6b6b', '#4cc9f0', '#06d6a0', '#ffbe0b', '#c77dff', '#ff006e', '#8ecae6', '#e9c46a'][i], 'hair': '#3d2b1f' if i % 2 else '#1b1712'} for i in range(8)}, 'band1': {'shirt': '#ff006e', 'hat': 'bandana'}, 'band2': {'shirt': '#ffbe0b', 'hat': 'cap', 'cap': '#e63946'},
               **{'student%d' % i: {'shirt': c, 'hair': h, **({'glasses': True} if i % 2 else {})} for i, (c, h) in enumerate(
                   [('#ff6b6b', '#1b1712'), ('#4cc9f0', '#1b1712'), ('#06d6a0', '#3d2b1f'), ('#ffbe0b', '#1b1712'), ('#c77dff', '#1b1712')])}}
    for s_ in sc:
        for it in s_['items']:
            if 'from_' in it: it['from'] = it.pop('from_')
            if it['type'] == 'head' and isinstance(it.get('expr'), bool): it.pop('expr')
    return dict(format='long', mascots=mascots, music={'level': 0.09}, scenes=sc)

if __name__ == '__main__':
    lang = sys.argv[1] if len(sys.argv) > 1 else 'en'
    json.dump(build(lang), open(f'videos/voice_{lang}/scenes.json', 'w'), ensure_ascii=False, indent=0)
    print('ok', lang)
