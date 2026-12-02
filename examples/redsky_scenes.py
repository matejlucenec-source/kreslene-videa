"""Scenes for 'Is "Red Sky at Night" Actually True?' (EN + SK share this generator; anchors are sentence numbers 0-95).
Run from the repo root:  python3 examples/redsky_scenes.py en   (writes videos/redsky_<lang>/scenes.json)
Look: full-frame painted skies (item sky: day -> sunset with 'warm'), cartoon clouds (cloud: puff / veil / anvil that grows),
a 22-degree halo (skyring), and a running duel 'Nori vs the weather app' (📱) instead of a case file."""
import json, sys
T = {
 'en': dict(vs='NORI vs APP', s1='SIGN #1', s2='SIGN #2', s3='SIGN #3', ww='WAIT, WHAT?', mt='MATTHEW 16', yrs='~2,000 YEARS', west='WEST → EAST',
            lat='30°–60°', hp='HIGH', lp='LOW', tiy='TRY IT YOURSELF', deg='22°', deg20='≈ 20°', exam='FINAL EXAM', nopic='NO PICNIC!',
            mostly='MOSTLY YES', anvil='ANVIL', cb='CUMULONIMBUS', cs='CIRROSTRATUS', miles='3–5 miles', winner='APP WINS', signs=['Red sky', 'Halo', 'Anvil'],
            hw='HOMEWORK', comment='WAS THE SKY RIGHT?', soon='RAIN SOON?', hint='HINT ≠ PROMISE'),
 'sk': dict(vs='NORI vs APKA', s1='ZNAMENIE Č. 1', s2='ZNAMENIE Č. 2', s3='ZNAMENIE Č. 3', ww='POČKAŤ, ČO?', mt='MATÚŠ 16', yrs='~2 000 ROKOV', west='ZO ZÁPADU NA VÝCHOD',
            lat='30°–60°', hp='VYSOKÝ', lp='NÍZKY', tiy='VYSKÚŠAJ SI TO', deg='22°', deg20='≈ 20°', exam='ZÁVEREČNÁ SKÚŠKA', nopic='ŽIADNY PIKNIK!',
            mostly='VÄČŠINOU ÁNO', anvil='NÁKOVA', cb='KUMULONIMBUS', cs='CIROSTRATUS', miles='5–8 km', winner='VYHRALA APKA', signs=['Červená obloha', 'Halo', 'Nákova'],
            hw='DOMÁCA ÚLOHA', comment='MALA OBLOHA PRAVDU?', soon='DÁŽĎ?', hint='NÁZNAK ≠ SĽUB'),
}
SUN, CORAL, MINT, CREAM, INDIGO, NIGHT, TEAL, PLUM = '#ffbe0b', '#ff6b6b', '#06d6a0', '#fff1d6', '#2b2d6e', '#1d2350', '#0a9396', '#5a189a'
DAYSKY = dict(top='#4cc9f0', mid='#90e0ef', bottom='#caf0f8')
DUSK = dict(top2='#3a0ca3', mid2='#f72585', bottom2='#ffb703')

def S(n, plus=0): return {'sent': n, 'plus': plus}
LANG = 'en'; _SK = {}
def Wd(n, word, plus=0):
    """an English anchor word; for other languages the same relative spot inside that sentence"""
    if LANG == 'en': return {'sent': n, 'word': word, 'plus': plus}
    import re, os
    if not _SK:
        en = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'redsky_en_script.json'), encoding='utf8'))
        ws = json.load(open(f'videos/redsky_{LANG}/audio/vo.words.json', encoding='utf8'))
        _SK['en'] = en; _SK['span'] = {}
        for w in ws: a, b = _SK['span'].get(w['sent'], (w['s'], w['e'])); _SK['span'][w['sent']] = (min(a, w['s']), max(b, w['e']))
    norm = lambda x: re.sub(r"[^\w']", '', x.lower())
    line = _SK['en'][n]; line = line['text'] if isinstance(line, dict) else line
    toks = [norm(x) for x in line.split()]; k = norm(word)
    i = next((j for j, x in enumerate(toks) if x == k), None)
    if i is None: i = next(j for j, x in enumerate(toks) if x.startswith(k))
    a, b = _SK['span'][n]
    return {'sent': n, 'plus': round((b - a) * i / len(toks) + plus, 3)}

def build(lang):
    t = T[lang]; shirt = '#1fd5ff' if lang == 'en' else '#ffbe0b'
    M = lambda **k: dict(type='mascot', **{'x': 0.86, 'y': 0.98, 's': 0.17, **k})
    E = lambda e, x, y, s, **k: dict(type='emoji', e=e, x=x, y=y, s=s, **k)
    P = lambda text, x, y, size=0.06, **k: dict(type='punch', text=text, x=x, y=y, size=size, **k)
    X = lambda text, x, y, size=0.04, **k: dict(type='text', text=text, x=x, y=y, size=size, box=k.pop('box', '#ffffff'), **k)
    SKY = lambda **k: dict(type='sky', anim='fade', float=False, sfx=False, **{**DAYSKY, **DUSK, **k})
    CL = lambda x, y, s, **k: dict(type='cloud', x=x, y=y, s=s, **k)
    RING = lambda x, y, s, **k: dict(type='skyring', x=x, y=y, s=s, anim='fade', **k)
    sailor = {'hat': 'cap', 'shirt': '#023e8a', 'collar': '#ffffff'}
    sc = [
     # 0-1 hook: the phone buzzes, but the sky already turned
     dict(bg='#4cc9f0', pattern='none', sparkles=False, zoom=0.06, items=[
          SKY(horizon=0.74, sun_x=0.3, sun_y=0.5, kf={'warm': [(None, 0.0), (Wd(0, 'sky'), 0.0), (Wd(0, 'warn'), 1.0)]}, ground='#52b788'),
          CL(0.62, 0.22, 0.2, drift=0.01), E('📱', 0.18, 0.4, 0.13, wobble=12, wobble_hz=30, at=Wd(0, 'buzzes'), sound='phone_ring'),
          E('⛈️', 0.62, 0.42, 0.1, at=Wd(0, 'storm'))]),
     dict(at=S(1), bg=CREAM, pattern='grid', transition='cut', items=[E('📖', 0.38, 0.45, 0.2, anim='bounce'), E('☁️', 0.46, 0.3, 0.08, at=Wd(1, 'read'), sound='ding'),
          M(expr='smug', pose='point', look=-1)]),
     # 2-7 the duel
     dict(at=S(2), bg=SUN, pattern='rays', transition='zoom', items=[M(x=0.3, s=0.24, expr='grin', pose='wave'), P(t['vs'], 0.52, 0.2, 0.06, box='#ffffff', at=Wd(2, 'duel')),
          E('📱', 0.68, 0.5, 0.18, at=Wd(2, 'app'), wobble=6, wobble_hz=4), E('⚔️', 0.5, 0.5, 0.1, at=Wd(2, 'duel', 0.2), sound='glass_tinkle')]),
     dict(at=S(3), bg='#3a86ff', pattern='grid', items=[E('📱', 0.2, 0.45, 0.16), E('🛰️', 0.42, 0.3, 0.1, at=Wd(3, 'satellites'), spin=25), E('🖥️', 0.58, 0.5, 0.1, at=Wd(3, 'supercomputers')),
          E('📊', 0.72, 0.3, 0.08, at=Wd(3, 'millions'), sound='ding')]),
     dict(at=S(4), bg='#ffafcc', pattern='dots', transition='cut', items=[dict(type='shape', shape='rect', x=0.32, y=0.42, w=0.22, h=0.22, r=0.01, color='#bde0fe'),
          E('🪟', 0.32, 0.42, 0.2, at=Wd(4, 'window')), E('🍪', 0.6, 0.35, 0.09, at=Wd(4, 'snacks'), wobble=10, wobble_hz=3, sound='chomp'),
          M(x=0.62, s=0.2, expr=[(None, 'happy'), (Wd(4, 'snacks'), 'grin')], pose=[(None, 'present'), (Wd(4, 'snacks'), 'scoop')], look=0.5)]),
     dict(at=S(5), bg='#023e8a', pattern='none', sparkles=False, items=[SKY(horizon=0.66, sea=True, sun_x=0.75, sun_y=0.25, ground='#0077b6', top='#48cae4', mid='#90e0ef', bottom='#ade8f4'),
          E('⛵', 0.28, 0.62, 0.16, ys=[(None, 0.0)], wobble=6, wobble_hz=2), E('🐑', 0.62, 0.78, 0.07, at=Wd(5, 'shepherds')), E('📵', 0.5, 0.3, 0.09, at=Wd(5, 'app'), sound='record_scratch')]),
     dict(at=S(6), bg=MINT, pattern='rays', items=[E('🌅', 0.22, 0.42, 0.12, at=Wd(6, 'three')), E('⭕', 0.42, 0.42, 0.12, at=Wd(6, 'three', 0.3)), E('❓', 0.62, 0.42, 0.12, at=Wd(6, 'three', 0.6)),
          E('⏰', 0.42, 0.68, 0.07, at=Wd(6, 'warn'), sound='tick'), M(expr='happy', pose='present')]),
     dict(at=S(7), bg=PLUM, pattern='stripes', transition='zoom', items=[E('❓', 0.4, 0.45, 0.2, anim='bounce', wobble=6, wobble_hz=3), E('👀', 0.6, 0.3, 0.1, at=Wd(7, 'unsee'), sound='boing'),
          M(expr='smug', pose='point', look=-1)]),
     # 8-11 sign 1: the saying
     dict(at=S(8), bg=CREAM, pattern='grid', transition='slice', items=[P(t['s1'], 0.42, 0.25, 0.07, box='#ff4d6d', color='#ffffff'), E('🗣️', 0.42, 0.55, 0.13, at=Wd(8, 'saying')),
          M(expr='happy', pose='present')]),
     dict(at=S(9), bg='#3a0ca3', pattern='none', sparkles=False, items=[
          SKY(horizon=0.68, sea=True, sun_x=0.5, kf={'sun_y': [(None, 0.55), (Wd(9, 'morning'), 0.62), (Wd(9, 'morning', 0.3), 0.6)], 'warm': [(None, 1.0)]}, ground='#03045e', ground2='#03045e'),
          E('⛵', 0.25, 0.62, 0.13, wobble=6, wobble_hz=2), E('😊', 0.25, 0.3, 0.08, at=Wd(9, 'delight'), out=Wd(9, 'morning'), sound='ding'),
          E('⚠️', 0.25, 0.3, 0.09, at=Wd(9, 'warning'), sound='record_scratch')]),
     dict(at=S(10), bg='#a7c957', pattern='dots', floor=True, floor_y=0.74, floor_color='#6a994e', items=[E('🇬🇧', 0.18, 0.25, 0.08), E('🐑', 0.32, 0.6, 0.13, at=Wd(10, 'shepherds'), anim='bounce'),
          E('⛵', 0.55, 0.6, 0.12, at=Wd(10, 'sailors')), E('🏆', 0.44, 0.32, 0.09, at=Wd(10, 'credit'), wobble=15, wobble_hz=6, sound='boing'),
          M(x=0.85, expr='smug', pose='shrug', spec={'hat': 'cap'})]),
     dict(at=S(11), bg='#bc6c25', pattern='stripes', transition='cut', items=[E('📜', 0.38, 0.45, 0.2, anim='drop', sound='thud'), E('🕸️', 0.52, 0.3, 0.08, at=Wd(11, 'Really')),
          M(expr='wow', pose='up', look=-1)]),
     # 12-16 WAIT, WHAT? Matthew 16
     dict(at=S(12), bg=SUN, pattern='rays', transition='zoom', items=[P(t['ww'], 0.42, 0.42, 0.09, box='#ffffff', rot=-6, sound='record_scratch'), M(expr='wow', pose='up')]),
     dict(at=S(13), bg='#6d597a', pattern='dots', items=[E('📖', 0.38, 0.45, 0.22, anim='bounce'), dict(type='halo', x=0.38, y=0.22, s=0.14, at=Wd(13, 'Bible'), sound='choir'),
          M(expr='wow', pose='present')]),
     dict(at=S(14), bg='#ffe8d6', pattern='grid', transition='slice', items=[X(t['mt'], 0.4, 0.15, 0.04), E('🌇', 0.3, 0.5, 0.16, at=Wd(14, 'evening')),
          E('☀️', 0.52, 0.5, 0.11, at=Wd(14, 'fair'), sound='ding'), M(expr='happy', pose='present')]),
     dict(at=S(15), bg='#ffe8d6', pattern='grid', transition='cut', items=[X(t['mt'], 0.4, 0.15, 0.04), E('🌄', 0.3, 0.5, 0.16, at=Wd(15, 'morning')),
          E('⛈️', 0.52, 0.5, 0.12, at=Wd(15, 'stormy'), sound='thud'), M(expr='flat', pose='present')]),
     dict(at=S(16), bg=CREAM, pattern='dots', items=[P(t['yrs'], 0.4, 0.2, 0.06, box=SUN, at=Wd(16, 'two'), out=Wd(16, 'still')), E('🏺', 0.3, 0.52, 0.12, at=Wd(16, 'reading')),
          E('📱', 0.5, 0.52, 0.12, at=Wd(16, 'app'), sound='pop'), M(expr=[(None, 'happy'), (Wd(16, 'still'), 'sad')], pose=[(None, 'present'), (Wd(16, 'still'), 'shrug')])]),
     # 17-23 why red: scattering
     dict(at=S(17), bg=TEAL, pattern='grid', items=[E('🤔', 0.4, 0.45, 0.2, anim='bounce'), E('🌇', 0.6, 0.3, 0.1, at=Wd(17, 'red'), sound='ding'), M(expr='think', pose='think')]),
     dict(at=S(18), bg='#ffffff', pattern='dots', items=[E('☀️', 0.2, 0.45, 0.16, spin=20), dict(type='arrow', **{'from': [0.3, 0.45]}, to=[0.48, 0.45], color='#ffffff', at=Wd(18, 'white')),
          E('🌈', 0.6, 0.45, 0.16, at=Wd(18, 'mix'), sound='choir'), M(expr='happy', pose='present')]),
     dict(at=S(19), bg='#90e0ef', pattern='none', sparkles=False, items=[E('☀️', 0.12, 0.45, 0.12),
          dict(type='arrow', **{'from': [0.2, 0.45]}, to=[0.75, 0.45], color='#ff4d6d', bend=0.0, at=Wd(19, 'hits')),
          dict(type='arrow', **{'from': [0.42, 0.45]}, to=[0.5, 0.15], color='#3a86ff', bend=0.2, at=Wd(19, 'scatter')),
          dict(type='arrow', **{'from': [0.42, 0.45]}, to=[0.3, 0.72], color='#3a86ff', bend=-0.2, at=Wd(19, 'blue')),
          dict(type='arrow', **{'from': [0.42, 0.45]}, to=[0.62, 0.7], color='#3a86ff', bend=0.2, at=Wd(19, 'blue', 0.2)),
          dict(type='shape', shape='circle', x=0.42, y=0.45, w=0.04, color='#caf0f8', at=Wd(19, 'molecules'), sound='pop')]),
     dict(at=S(20), bg='#4cc9f0', pattern='none', sparkles=False, transition='cut', items=[SKY(horizon=0.74, sun_x=0.75, sun_y=0.2, ground='#52b788'),
          E('🔵', 0.25, 0.25, 0.05, at=Wd(20, 'bouncing'), wobble=40, wobble_hz=6), E('🔵', 0.45, 0.35, 0.05, at=Wd(20, 'bouncing', 0.15), wobble=40, wobble_hz=7),
          E('🔵', 0.6, 0.18, 0.05, at=Wd(20, 'everywhere'), wobble=40, wobble_hz=5), E('🧍', 0.4, 0.74, 0.1, at=Wd(20, 'you'))]),
     dict(at=S(21), bg='#f77f00', pattern='none', sparkles=False, items=[SKY(horizon=0.74, kf={'sun_y': [(None, 0.3), (Wd(21, 'low'), 0.7)], 'warm': [(None, 0.2), (Wd(21, 'travel'), 0.7)]}, sun_x=0.15, ground='#52b788'),
          dict(type='arrow', **{'from': [0.18, 0.68]}, to=[0.7, 0.6], color='#ffd166', bend=0.03, at=Wd(21, 'travel')), E('🧍', 0.74, 0.7, 0.09)]),
     dict(at=S(22), bg='#f77f00', pattern='none', sparkles=False, transition='cut', items=[SKY(horizon=0.74, sun_x=0.15, sun_y=0.7, warm=1.0, ground='#52b788'),
          E('🔵', 0.3, 0.4, 0.05, at=Wd(22, 'blue'), ys=[(Wd(22, 'scattered'), 0.0), (Wd(22, 'away'), -0.4)]), E('🔵', 0.42, 0.45, 0.05, at=Wd(22, 'blue', 0.1), ys=[(Wd(22, 'scattered'), 0.0), (Wd(22, 'away'), -0.45)]),
          E('🟠', 0.6, 0.62, 0.06, at=Wd(22, 'orange'), sound='pop'), E('🔴', 0.68, 0.62, 0.06, at=Wd(22, 'red'), sound='pop')]),
     dict(at=S(23), bg=CORAL, pattern='rays', transition='zoom', items=[E('🍽️', 0.36, 0.5, 0.18), E('🌅', 0.36, 0.42, 0.11, at=Wd(23, 'leftovers'), sound='ding'),
          E('✨', 0.55, 0.3, 0.08, at=Wd(23, 'Beautiful'), sound='glass_tinkle'), M(expr='grin', pose='hips')]),
     # 24-27 dust + high pressure
     dict(at=S(24), bg='#ff9e00', pattern='none', sparkles=False, transition='cut', items=[SKY(horizon=0.74, sun_x=0.2, sun_y=0.68, warm=1.0, ground='#2d6a4f'), E('🍽️', 0.5, 0.42, 0.12, at=Wd(24, 'leftovers')), E('📅', 0.66, 0.3, 0.08, at=Wd(24, 'tomorrow'), sound='ding'), M(expr='smug', pose='point', look=-1)]),
     dict(at=S(25), bg='#dda15e', pattern='dots', transition='cut', items=[E('💨', 0.38, 0.45, 0.2, anim='slide', sound='whoosh'), E('🟤', 0.55, 0.36, 0.04, at=0.4), E('🟤', 0.6, 0.5, 0.03, at=0.5),
          M(expr='smug', pose='blow')]),
     dict(at=S(26), bg='#fefae0', pattern='grid', items=[P(t['hp'], 0.4, 0.2, 0.06, box='#3a86ff', color='#ffffff', at=Wd(26, 'high')),
          dict(type='shape', shape='rect', x=0.4, y=0.5, w=0.5, h=0.02, r=0.005, color='#3a86ff', at=Wd(26, 'calm')),
          E('🟤', 0.28, 0.6, 0.04, at=Wd(26, 'dust'), wobble=20, wobble_hz=3), E('🟤', 0.4, 0.64, 0.035, at=Wd(26, 'dust', 0.1), wobble=20, wobble_hz=4),
          E('🟤', 0.52, 0.58, 0.04, at=Wd(26, 'particles'), wobble=20, wobble_hz=2), E('🔒', 0.66, 0.6, 0.06, at=Wd(26, 'traps'), sound='stamp')]),
     dict(at=S(27), bg='#f77f00', pattern='none', sparkles=False, transition='cut', items=[SKY(horizon=0.74, sun_x=0.5, sun_y=0.66, warm=0.6, kf={'warm': [(None, 0.6), (Wd(27, 'stronger'), 1.0)]}, ground='#bc6c25'),
          E('🟤', 0.3, 0.6, 0.03, wobble=20, wobble_hz=3), E('🟤', 0.68, 0.58, 0.03, wobble=20, wobble_hz=4), E('🔥', 0.5, 0.36, 0.08, at=Wd(27, 'stronger'), sound='whoosh_soft')]),
     dict(at=S(28), bg='#4cc9f0', pattern='none', sparkles=False, items=[SKY(horizon=0.74, sun_x=0.3, sun_y=0.22, ground='#52b788'), CL(0.65, 0.25, 0.14, face=True),
          E('😎', 0.3, 0.22, 0.07, at=Wd(28, 'dry'), sound='ding'), M(expr='cool', pose='hips')]),
     # 28-33 west to east
     dict(at=S(29), bg=SUN, pattern='dots', transition='slice', items=[E('🧩', 0.4, 0.45, 0.2, anim='bounce', sound='pop'), M(expr='happy', pose='present')]),
     dict(at=S(30), bg='#caf0f8', pattern='grid', items=[E('🌍', 0.3, 0.45, 0.22, spin=6), P(t['west'], 0.6, 0.22, 0.05 if lang == 'en' else 0.04, box='#ffffff', at=Wd(30, 'west')),
          CL(0.5, 0.5, 0.1, xs=[(Wd(30, 'travels'), 0.48), (Wd(30, 'east'), 0.72)]), E('🇬🇧', 0.52, 0.72, 0.06, at=Wd(30, 'Britain')), E('🇺🇸', 0.66, 0.72, 0.06, at=Wd(30, 'United'))]),
     dict(at=S(31), bg='#ff9e00', pattern='none', sparkles=False, transition='cut', items=[SKY(horizon=0.74, sun_x=0.12, sun_y=0.62, warm=0.9, ground='#2d6a4f'),
          E('⬅️', 0.35, 0.3, 0.09, at=Wd(31, 'west'), sound='ding'), M(expr='happy', pose='point', look=-1)]),
     dict(at=S(32), bg='#ff9e00', pattern='none', sparkles=False, items=[SKY(horizon=0.74, sun_x=0.1, sun_y=0.64, warm=1.0, ground='#2d6a4f'),
          CL(0.55, 0.3, 0.16, color='#ffafcc', at=Wd(32, 'red')), CL(0.82, 0.22, 0.12, color='#ff8fab', at=Wd(32, 'red', 0.2)),
          E('🟤', 0.3, 0.55, 0.03, at=Wd(32, 'dusty'), wobble=15, wobble_hz=3), E('🟤', 0.38, 0.6, 0.03, at=Wd(32, 'dusty', 0.1)), E('🧍', 0.8, 0.7, 0.08)]),
     dict(at=S(33), bg='#ff9e00', pattern='none', sparkles=False, transition='cut', items=[SKY(horizon=0.74, sun_x=0.1, sun_y=0.64, warm=1.0, ground='#2d6a4f'),
          CL(0.2, 0.32, 0.14, color='#ffffff', face=True, xs=[(Wd(33, 'heading'), 0.2), (Wd(33, 'way'), 0.62)], sound='whoosh_soft'), E('🧍', 0.8, 0.7, 0.08), E('👋', 0.86, 0.6, 0.05, at=Wd(33, 'way'))]),
     dict(at=S(34), bg='#4cc9f0', pattern='none', sparkles=False, items=[SKY(horizon=0.74, sun_x=0.5, sun_y=0.2, ground='#52b788'), E('🧺', 0.35, 0.68, 0.08), E('😄', 0.5, 0.66, 0.08, at=Wd(34, 'arrives')),
          E('⛵', 0.2, 0.68, 0.08, at=Wd(34, 'delight'), sound='ding'), M(expr='happy', pose='cheer', spec=sailor)]),
     # 34-37 morning flips
     dict(at=S(35), bg=CREAM, pattern='stripes', transition='whip', items=[E('🔄', 0.4, 0.45, 0.2, spin=-180, sound='whoosh'), M(expr='think', pose='think')]),
     dict(at=S(36), bg='#ffb703', pattern='none', sparkles=False, items=[SKY(horizon=0.74, kf={'sun_y': [(None, 0.8), (Wd(36, 'rises'), 0.62)]}, sun_x=0.86, warm=1.0, ground='#2d6a4f'),
          E('➡️', 0.6, 0.3, 0.08, at=Wd(36, 'east'), sound='ding'), CL(0.4, 0.3, 0.14, color='#ffafcc', xs=[(Wd(36, 'past'), 0.4), (Wd(36, 'east', 0.6), 0.7)]), E('🧍', 0.2, 0.7, 0.08)]),
     dict(at=S(37), bg='#6c757d', pattern='none', sparkles=False, transition='cut', items=[SKY(horizon=0.74, sun=False, top='#6c757d', mid='#adb5bd', bottom='#dee2e6', ground='#495057'),
          CL(0.15, 0.3, 0.2, color='#adb5bd', at=Wd(37, 'low'), xs=[(Wd(37, 'low'), -0.1), (Wd(37, 'clouds'), 0.3)]), P(t['lp'], 0.6, 0.2, 0.05, box='#ff4d6d', color='#ffffff', at=Wd(37, 'low')),
          E('💨', 0.5, 0.5, 0.08, at=Wd(37, 'wind'), sound='whoosh'), E('🌧️', 0.3, 0.55, 0.1, at=Wd(37, 'rain'))]),
     dict(at=S(38), bg='#023e8a', pattern='stripes', items=[E('⛵', 0.38, 0.5, 0.18, wobble=14, wobble_hz=4), E('🚨', 0.55, 0.28, 0.1, sound='record_scratch'), M(expr='wow', pose='up', spec=sailor)]),
     # 38-39 the answer + NOAA
     dict(at=S(39), bg=MINT, pattern='rays', transition='zoom', items=[E('🌍', 0.3, 0.48, 0.16), P(t['mostly'], 0.5, 0.25, 0.07, box='#ffffff', at=Wd(39, 'mostly'), rot=-4),
          M(expr=[(None, 'think'), (Wd(39, 'mostly'), 'grin')], pose=[(None, 'think'), (Wd(39, 'mostly'), 'cheer')])]),
     dict(at=S(40), bg='#caf0f8', pattern='grid', items=[E('🌍', 0.36, 0.48, 0.28), dict(type='shape', shape='rect', x=0.36, y=0.31, w=0.24, h=0.03, r=0.01, color='#ffbe0b', at=Wd(40, 'belt'), sound='ding'),
          dict(type='shape', shape='rect', x=0.36, y=0.65, w=0.24, h=0.03, r=0.01, color='#ffbe0b', at=Wd(40, 'south')), X(t['lat'], 0.66, 0.4, 0.04, at=Wd(40, 'thirty')),
          E('💨', 0.62, 0.6, 0.06, at=Wd(40, 'westerly'))]),
     # 40-45 Nori's beach fail
     dict(at=S(41), bg='#ffafcc', pattern='dots', transition='cut', items=[M(x=0.45, s=0.24, expr='sad', pose='shrug'), E('🙈', 0.66, 0.35, 0.1, sound='boing')]),
     dict(at=S(42), bg='#00b4d8', pattern='none', sparkles=False, items=[SKY(horizon=0.6, sea=True, sun_x=0.75, sun_y=0.2, ground='#0096c7', top='#48cae4', mid='#90e0ef', bottom='#caf0f8'),
          dict(type='shape', shape='rect', x=0.5, y=0.92, w=1.4, h=0.16, r=0.0, color='#f6d186', float=False), E('🌴', 0.15, 0.62, 0.17), M(x=0.6, expr='happy', pose='wave', spec={'tee': '#ffbe0b'})]),
     dict(at=S(43), bg='#3a0ca3', pattern='none', sparkles=False, items=[SKY(horizon=0.6, sea=True, sun_x=0.5, sun_y=0.56, warm=1.0, ground='#03045e', ground2='#03045e'),
          dict(type='shape', shape='rect', x=0.5, y=0.92, w=1.4, h=0.16, r=0.0, color='#d4a373', float=False), E('🌴', 0.15, 0.62, 0.17),
          M(x=0.7, expr=[(None, 'happy'), (Wd(43, 'trust'), 'smug')], pose=[(None, 'present'), (Wd(43, 'trust'), 'hips')], spec=sailor), E('⛵', 0.45, 0.3, 0.06, at=Wd(43, 'sailor'), sound='ding')]),
     dict(at=S(44), bg='#495057', pattern='none', sparkles=False, transition='cut', items=[SKY(horizon=0.6, sea=True, sun=False, top='#343a40', mid='#6c757d', bottom='#adb5bd', ground='#343a40'),
          CL(0.4, 0.42, 0.3, kind='anvil', grow=0.45, color='#6c757d', rain=True), E('🥪', 0.35, 0.68, 0.07, at=Wd(44, 'sandwich'), wobble=20, wobble_hz=8, sound='boing'),
          M(x=0.7, expr='sad', pose='down', spec={'tee': '#ffbe0b', 'red': 0.0}), E('💦', 0.78, 0.45, 0.07, at=Wd(44, 'soaked'), sound='steam')]),
     dict(at=S(45), bg='#caf0f8', pattern='grid', items=[E('🌍', 0.36, 0.48, 0.28), dict(type='shape', shape='rect', x=0.36, y=0.48, w=0.26, h=0.03, r=0.01, color='#ff4d6d', at=Wd(45, 'equator')),
          dict(type='arrow', **{'from': [0.66, 0.4]}, to=[0.5, 0.4], color='#ff4d6d', bend=0.0, at=Wd(45, 'east'), sound='whoosh_soft'), E('🔄', 0.66, 0.62, 0.08, at=Wd(45, 'other'), sound='record_scratch')]),
     dict(at=S(46), bg=CORAL, pattern='stripes', items=[E('🇬🇧', 0.3, 0.42, 0.1, at=Wd(46, 'Britain')), E('🏝️', 0.48, 0.48, 0.14, at=Wd(46, 'tropical'), sound='boing'),
          M(expr=[(None, 'sad'), (Wd(46, 'mine'), 'grin')], pose=[(None, 'shrug'), (Wd(46, 'mine'), 'nono')])]),
     # 46-52 sign 2: halo
     dict(at=S(47), bg='#264653', pattern='grid', transition='cut', items=[E('🌅', 0.2, 0.38, 0.1, at=Wd(47, 'sky')), X('1 : 0', 0.4, 0.38, 0.06, at=Wd(47, 'one')), E('🥪', 0.6, 0.38, 0.1, at=Wd(47, 'sandwich'), wobble=15, wobble_hz=6, sound='boing'), M(expr='sad', pose='shrug')]),
     dict(at=S(48), bg=CREAM, pattern='grid', transition='slice', items=[E('✅', 0.25, 0.42, 0.1, sound='ding'), P(t['s2'], 0.48, 0.25, 0.07, box='#3a86ff', color='#ffffff', at=Wd(48, 'two')),
          E('🫥', 0.48, 0.55, 0.12, at=Wd(48, 'hiding')), M(expr='smug', pose='think')]),
     dict(at=S(49), bg='#90e0ef', pattern='none', sparkles=False, items=[SKY(horizon=0.8, sun=False, top='#8ecae6', mid='#bde0fe', bottom='#e9f5fb', ground='#52b788'),
          CL(0.42, 0.42, 0.7, kind='veil', alpha=0.4), RING(0.42, 0.42, 0.5, at=Wd(49, 'ring'), sound='choir'), M(expr='wow', pose='up', look=-1)]),
     dict(at=S(50), bg=NIGHT, pattern='none', sparkles=False, transition='cut', items=[SKY(horizon=0.85, sun=False, stars=True, top='#0b0d1f', mid='#1d2350', bottom='#2b2d6e', ground='#0e1130'),
          RING(0.42, 0.42, 0.5, light_color='#f1f3f5'), dict(type='halo', x=0.42, y=0.2, s=0.12, at=Wd(50, 'angel'), sound='choir'), E('😇', 0.65, 0.3, 0.07, at=Wd(50, 'angel')),
          M(expr=[(None, 'happy'), (Wd(50, 'no'), 'smug')], pose=[(None, 'present'), (Wd(50, 'no'), 'nono')])]),
     dict(at=S(51), bg='#8ecae6', pattern='none', sparkles=False, items=[SKY(horizon=0.85, sun=False, top='#219ebc', mid='#8ecae6', bottom='#caf0f8', ground='#52b788'),
          CL(0.4, 0.28, 0.6, kind='veil', alpha=0.6, at=Wd(51, 'cloud')), E('❄️', 0.3, 0.3, 0.05, at=Wd(51, 'ice'), spin=60), E('❄️', 0.45, 0.25, 0.04, at=Wd(51, 'ice', 0.1), spin=-60),
          E('❄️', 0.55, 0.32, 0.05, at=Wd(51, 'crystals'), spin=50), X(t['cs'], 0.4, 0.12, 0.035, at=Wd(51, 'cirrostratus'), out=Wd(51, 'three')), X(t['miles'], 0.4, 0.12, 0.035, at=Wd(51, 'three')),
          E('✈️', 0.7, 0.45, 0.06, at=Wd(51, 'miles'), xs=[(Wd(51, 'miles'), 0.75), (Wd(51, 'up', 1.0), 0.6)])]),
     dict(at=S(52), bg='#e0fbfc', pattern='grid', items=[E('🧊', 0.3, 0.45, 0.18, anim='bounce'),
          dict(type='arrow', **{'from': [0.08, 0.38]}, to=[0.24, 0.45], color='#ffd166', bend=0.0, at=Wd(52, 'light')),
          dict(type='arrow', **{'from': [0.36, 0.45]}, to=[0.56, 0.62], color='#ffd166', bend=0.0, at=Wd(52, 'bends'), sound='glass_tinkle'), M(expr='happy', pose='present')]),
     dict(at=S(53), bg='#bde0fe', pattern='none', sparkles=False, items=[SKY(horizon=0.85, sun=False, top='#8ecae6', mid='#bde0fe', bottom='#e9f5fb', ground='#52b788'),
          RING(0.4, 0.42, 0.52), dict(type='arrow', **{'from': [0.4, 0.42]}, to=[0.63, 0.42], color='#ff4d6d', bend=0.0, at=Wd(53, 'twenty')),
          P(t['deg'], 0.52, 0.34, 0.05, box='#ffffff', at=Wd(53, 'degrees'), rot=0), M(expr='smug', pose='point', look=-1)]),
     dict(at=S(54), bg='#bde0fe', pattern='none', sparkles=False, transition='cut', items=[SKY(horizon=0.85, sun=False, top='#8ecae6', mid='#bde0fe', bottom='#e9f5fb', ground='#52b788'),
          RING(0.4, 0.42, 0.52, kf={'alpha': [(None, 1.0)]}), E('🔦', 0.4, 0.6, 0.05, at=Wd(54, 'inside'), out=Wd(54, 'because')), E('👁️', 0.72, 0.45, 0.09, at=Wd(54, 'eyes'), sound='ding'),
          dict(type='shape', shape='circle', x=0.4, y=0.42, w=0.47, color='#1d3557', at=Wd(54, 'darker'), out=Wd(54, 'outside'))]),
     # 53-58 why care: warm front
     dict(at=S(55), bg=SUN, pattern='rays', transition='zoom', items=[E('🤷', 0.4, 0.45, 0.2, anim='bounce'), M(expr='think', pose='shrug')]),
     dict(at=S(56), bg='#8ecae6', pattern='none', sparkles=False, items=[SKY(horizon=0.74, sun_x=0.6, sun_y=0.3, top='#a8dadc', mid='#cfe8ef', bottom='#e9f5fb', ground='#52b788'),
          CL(0.75, 0.3, 0.55, kind='veil', alpha=0.6, xs=[(None, 1.1), (Wd(56, 'approaching'), 0.7)]),
          CL(1.0, 0.45, 0.4, color='#adb5bd', at=Wd(56, 'front'), xs=[(Wd(56, 'front'), 1.25), (Wd(56, 'front', 1.0), 0.95)]), RING(0.6, 0.3, 0.28, at=Wd(56, 'sign'))]),
     dict(at=S(57), bg='#e9ecef', pattern='grid', transition='slice', items=[E('🇬🇧', 0.22, 0.3, 0.08), E('🏛️', 0.22, 0.55, 0.13, at=Wd(57, 'Office')), CL(0.5, 0.35, 0.3, kind='veil', alpha=0.8, at=Wd(57, 'sheet')),
          E('🌧️', 0.5, 0.58, 0.11, at=Wd(57, 'rain'), sound='pop'), E('⏳', 0.66, 0.58, 0.08, at=Wd(57, 'day'), sound='tick')]),
     dict(at=S(58), bg=NIGHT, pattern='none', sparkles=False, transition='cut', items=[SKY(horizon=0.85, sun=False, stars=True, top='#0b0d1f', mid='#1d2350', bottom='#2b2d6e', ground='#0e1130'),
          RING(0.4, 0.38, 0.42, light_color='#f1f3f5'), E('🌧️', 0.62, 0.55, 0.1, at=Wd(58, 'rain'), sound='ding'), M(expr='happy', pose='present')]),
     dict(at=S(59), bg='#ffd166', pattern='dots', items=[E('⚠️', 0.4, 0.45, 0.18, anim='bounce', sound='record_scratch'), M(expr='flat', pose='nono')]),
     dict(at=S(60), bg='#ffafcc', pattern='stripes', items=[P(t['hint'], 0.4, 0.2, 0.055, box='#ffffff', out=Wd(60, 'friend')), E('📱', 0.32, 0.52, 0.12, at=Wd(60, 'friend')),
          E('💬', 0.48, 0.4, 0.08, at=Wd(60, 'five'), sound='pop'), E('🐢', 0.58, 0.62, 0.08, at=Wd(60, 'away'), xs=[(Wd(60, 'away'), 0.58), (Wd(60, 'away', 3.0), 0.66)], sound='boing'),
          M(expr='smug', pose='shrug')]),
     # 59-65 TRY IT YOURSELF: the hand ruler
     dict(at=S(61), bg=MINT, pattern='rays', transition='zoom', items=[P(t['tiy'], 0.42, 0.4, 0.075 if lang == 'en' else 0.06, box='#ffffff', at=Wd(61, 'Try'), rot=-4), E('🧪', 0.7, 0.3 if lang == 'en' else 0.2, 0.09, sound='ding'),
          M(expr='grin', pose='cheer')]),
     dict(at=S(62), bg='#bde0fe', pattern='none', sparkles=False, items=[SKY(horizon=0.85, sun=False, top='#8ecae6', mid='#bde0fe', bottom='#e9f5fb', ground='#52b788'),
          RING(0.36, 0.42, 0.5), E('🔎', 0.66, 0.38, 0.1, at=Wd(62, 'check'), wobble=8, wobble_hz=2), M(expr='happy', pose='point', look=-1)]),
     dict(at=S(63), bg='#ff4d6d', pattern='stripes', transition='cut', items=[E('☀️', 0.38, 0.38, 0.14), E('🚫', 0.38, 0.38, 0.2, at=Wd(63, 'never'), sound='record_scratch'),
          E('🕶️', 0.56, 0.6, 0.09, at=Wd(63, 'straight')), M(expr='angry', pose='nono')]),
     dict(at=S(64), bg='#bde0fe', pattern='none', sparkles=False, items=[SKY(horizon=0.85, sun=False, top='#8ecae6', mid='#bde0fe', bottom='#e9f5fb', ground='#52b788'),
          RING(0.4, 0.4, 0.48), E('🖐️', 0.4, 0.7, 0.16, at=Wd(64, 'arm'), ys=[(Wd(64, 'arm'), 0.2), (Wd(64, 'spread'), 0.0)], sound='whoosh_soft')]),
     dict(at=S(65), bg='#bde0fe', pattern='none', sparkles=False, transition='cut', items=[SKY(horizon=0.85, sun=False, top='#8ecae6', mid='#bde0fe', bottom='#e9f5fb', ground='#52b788'),
          RING(0.4, 0.4, 0.48), E('🖐️', 0.51, 0.47, 0.26, rot=-90, at=Wd(65, 'thumb'), sound='pop'), E('✨', 0.63, 0.4, 0.05, at=Wd(65, 'little'), sound='ding')]),
     dict(at=S(66), bg='#bde0fe', pattern='none', sparkles=False, items=[SKY(horizon=0.85, sun=False, top='#8ecae6', mid='#bde0fe', bottom='#e9f5fb', ground='#52b788'),
          RING(0.4, 0.4, 0.48), E('🖐️', 0.51, 0.47, 0.26, rot=-90), P(t['deg20'], 0.4, 0.14, 0.05, box='#ffffff', at=Wd(66, 'twenty'), rot=0)]),
     dict(at=S(67), bg=NIGHT, pattern='none', sparkles=False, transition='cut', items=[SKY(horizon=0.85, sun=False, stars=True, top='#0b0d1f', mid='#1d2350', bottom='#2b2d6e', ground='#0e1130'), RING(0.4, 0.4, 0.48, light_color='#f1f3f5'), E('🖐️', 0.51, 0.47, 0.26, rot=-90, at=Wd(67, 'trick')), E('✨', 0.7, 0.25, 0.06, at=Wd(67, 'magical'), sound='glass_tinkle')]),
     dict(at=S(68), bg=SUN, pattern='rays', transition='zoom', items=[E('🖐️', 0.32, 0.45, 0.18, wobble=10, wobble_hz=3), E('🏅', 0.46, 0.3, 0.08, at=Wd(68, 'instrument'), sound='ding'),
          E('🧼', 0.56, 0.58, 0.09, at=Wd(68, 'wash'), sound='boing'), M(expr=[(None, 'grin'), (Wd(68, 'wash'), 'flat')], pose=[(None, 'cheer'), (Wd(68, 'wash'), 'nono')])]),
     # 66-76 sign 3: puffs and anvils
     dict(at=S(69), bg=CREAM, pattern='grid', transition='slice', items=[P(t['s3'], 0.42, 0.25, 0.07, box='#8338ec', color='#ffffff'), E('👀', 0.42, 0.55, 0.12, at=Wd(69, 'unsee'), sound='boing'),
          M(expr='smug', pose='think')]),
     dict(at=S(70), bg='#4cc9f0', pattern='none', sparkles=False, items=[SKY(horizon=0.78, sun_x=0.82, sun_y=0.18, ground='#80b918'), CL(0.3, 0.35, 0.2, face=True, at=Wd(70, 'clouds'), sound='pop'),
          M(expr='happy', pose='present')]),
     dict(at=S(71), bg='#4cc9f0', pattern='none', sparkles=False, transition='cut', items=[SKY(horizon=0.78, sun_x=0.82, sun_y=0.18, ground='#80b918'),
          CL(0.2, 0.3, 0.17, drift=0.004), CL(0.48, 0.22, 0.14, drift=0.005, at=Wd(71, 'puffy')), CL(0.66, 0.36, 0.13, drift=0.003, at=Wd(71, 'cumulus')),
          E('🐑', 0.42, 0.68, 0.09, at=Wd(71, 'sheep'), sound='boing'), E('☀️', 0.18, 0.6, 0.07, at=Wd(71, 'fair'), sound='ding')]),
     dict(at=S(72), bg='#4cc9f0', pattern='none', sparkles=False, items=[SKY(horizon=0.78, sun_x=0.82, sun_y=0.18, ground='#80b918'), CL(0.4, 0.22, 0.17),
          E('🫧', 0.3, 0.7, 0.06, at=Wd(72, 'rises'), ys=[(Wd(72, 'rises'), 0.0), (Wd(72, 'bubbles', 0.8), -0.4)]), E('🫧', 0.45, 0.72, 0.05, at=Wd(72, 'bubbles'), ys=[(Wd(72, 'bubbles'), 0.0), (Wd(72, 'sunny', 0.8), -0.42)]),
          E('🔥', 0.36, 0.76, 0.05, at=Wd(72, 'warm'))]),
     dict(at=S(73), bg='#4cc9f0', pattern='none', sparkles=False, transition='cut', items=[SKY(horizon=0.78, sun_x=0.82, sun_y=0.18, ground='#80b918'), CL(0.15, 0.25, 0.12), CL(0.38, 0.18, 0.1), CL(0.6, 0.28, 0.12), E('🧺', 0.4, 0.7, 0.1, at=Wd(73, 'picnic'), sound='pop'), M(expr='happy', pose='cheer')]),
     dict(at=S(74), bg='#90e0ef', pattern='none', sparkles=False, transition='cut', items=[SKY(horizon=0.84, sun_x=0.85, sun_y=0.15, ground='#80b918'),
          CL(0.42, 0.8, 0.32, kind='anvil', kf={'grow': [(None, 0.0), (Wd(74, 'keeps'), 0.05), (Wd(74, 'growing', 0.8), 0.35)]}), M(expr='wow', pose='up', look=-1)]),
     dict(at=S(75), bg='#90e0ef', pattern='none', sparkles=False, items=[SKY(horizon=0.84, sun_x=0.85, sun_y=0.15, ground='#80b918'), E('🏔️', 0.78, 0.74, 0.12, at=Wd(75, 'mountains')),
          CL(0.42, 0.8, 0.32, kind='anvil', kf={'grow': [(None, 0.35), (Wd(75, 'mountains'), 0.6), (Wd(75, 'ceiling'), 0.62), (Wd(75, 'flat'), 1.0)]}),
          dict(type='shape', shape='rect', x=0.42, y=0.24, w=0.7, h=0.006, r=0.0, color='#e63946', at=Wd(75, 'ceiling'), sound='thud')]),
     dict(at=S(76), bg='#90e0ef', pattern='none', sparkles=False, transition='cut', items=[SKY(horizon=0.84, sun=False, ground='#80b918', top='#90a4ae', mid='#b0bec5', bottom='#cfd8dc'),
          CL(0.36, 0.8, 0.32, kind='anvil', grow=1.0), P(t['anvil'], 0.72, 0.18, 0.045, box='#ffffff', at=Wd(76, 'anvil'), rot=0), E('⚒️', 0.72, 0.4, 0.12, at=Wd(76, 'blacksmith'), wobble=25, wobble_hz=8, sound='stamp')]),
     dict(at=S(77), bg='#495057', pattern='none', sparkles=False, items=[SKY(horizon=0.84, sun=False, ground='#495057', top='#343a40', mid='#6c757d', bottom='#adb5bd'),
          CL(0.4, 0.8, 0.32, kind='anvil', grow=1.0, color='#dee2e6'), X(t['cb'], 0.72, 0.3, 0.035, at=Wd(77, 'cumulonimbus')), E('⛈️', 0.72, 0.55, 0.1, at=Wd(77, 'thunderstorm'), sound='thud')]),
     dict(at=S(78), bg='#343a40', pattern='none', sparkles=False, transition='cut', items=[SKY(horizon=0.84, sun=False, ground='#343a40', top='#212529', mid='#495057', bottom='#6c757d'),
          CL(0.4, 0.7, 0.3, kind='anvil', grow=1.0, color='#ced4da', rain=True, bolt=True), E('⚡', 0.72, 0.25, 0.08, at=Wd(78, 'Lightning'), sound='thud'), E('🧊', 0.72, 0.5, 0.07, at=Wd(78, 'hail'), sound='glass_tinkle'),
          E('👹', 0.4, 0.2, 0.08, at=Wd(78, 'monster'), sound='boing')]),
     dict(at=S(79), bg='#023e8a', pattern='none', sparkles=False, items=[SKY(horizon=0.66, sea=True, sun=False, top='#343a40', mid='#6c757d', bottom='#adb5bd', ground='#03045e'), CL(0.65, 0.6, 0.3, kind='anvil', grow=1.0, color='#ced4da', rain=True), E('⛵', 0.25, 0.68, 0.12, wobble=14, wobble_hz=4), E('🔭', 0.22, 0.45, 0.07, at=Wd(79, 'watched'), sound='ding')]),
     dict(at=S(80), bg='#90e0ef', pattern='none', sparkles=False, items=[SKY(horizon=0.84, sun=False, ground='#80b918', top='#90a4ae', mid='#b0bec5', bottom='#cfd8dc'),
          CL(0.2, 0.8, 0.2, kind='anvil', grow=1.0, at=Wd(80, 'everywhere')), CL(0.5, 0.8, 0.26, kind='anvil', grow=1.0, at=Wd(80, 'everywhere', 0.2)),
          E('👀', 0.75, 0.3, 0.1, at=Wd(80, 'unsee'), sound='ding'), M(expr='smug', pose='point', look=-1)]),
     dict(at=S(81), bg='#ff4d6d', pattern='stripes', transition='cut', items=[E('⛈️', 0.2, 0.35, 0.12), E('🏠', 0.42, 0.5, 0.16, at=Wd(81, 'inside'), sound='car_door'),
          E('⏱️', 0.6, 0.3, 0.08, at=Wd(81, 'five')), E('❌', 0.6, 0.3, 0.1, at=Wd(81, 'Now'), sound='record_scratch'), M(expr='angry', pose='rant')]),
     # 77-82 FINAL EXAM with a real 3 s pause
     dict(at=S(82), bg=SUN, pattern='rays', transition='slice', items=[P(t['exam'], 0.42, 0.4, 0.075 if lang == 'en' else 0.055, box='#ffffff', at=Wd(82, 'Final'), rot=-4), E('📝', 0.68, 0.3 if lang == 'en' else 0.2, 0.09, sound='pop'),
          M(expr='grin', pose='hips')]),
     dict(at=S(83), bg='#ffb703', pattern='none', sparkles=False, items=[SKY(horizon=0.74, sun_x=0.75, kf={'sun_y': [(None, 0.62), (Wd(83, 'lunch'), 0.28)], 'warm': [(None, 1.0), (Wd(83, 'lunch'), 0.15)]}, ground='#52b788'),
          RING(0.75, 0.28, 0.32, at=Wd(83, 'ring'), sound='choir'), E('🧺', 0.3, 0.68, 0.1, at=Wd(83, 'Picnic'), sound='pop'), E('❓', 0.42, 0.55, 0.07, at=Wd(83, 'no'))]),
     dict(at=S(84), bg='#ffd166', pattern='dots', transition='cut', items=[E('🧺', 0.24, 0.45, 0.14), E('🤔', 0.42, 0.42, 0.12, out=S(85, -3.5)),
          E('3️⃣', 0.42, 0.42, 0.14, at=S(85, -3.5), out=S(85, -2.4), sound='tap'), E('2️⃣', 0.42, 0.42, 0.14, at=S(85, -2.4), out=S(85, -1.3), sound='tap'),
          E('1️⃣', 0.42, 0.42, 0.14, at=S(85, -1.3), out=S(85, -0.2), sound='tap'), M(expr='think', pose='think')]),
     dict(at=S(85), bg=CORAL, pattern='rays', transition='cut', items=[P(t['nopic'], 0.4, 0.3, 0.08, box='#ffffff', at=Wd(85, 'No'), rot=-6), E('🧺', 0.4, 0.58, 0.12), E('❌', 0.4, 0.58, 0.16, at=Wd(85, 'picnic'), sound='record_scratch'),
          M(expr='grin', pose='nono')]),
     dict(at=S(86), bg='#ffb703', pattern='none', sparkles=False, items=[SKY(horizon=0.74, sun_x=0.85, sun_y=0.62, warm=1.0, ground='#2d6a4f'),
          CL(0.45, 0.3, 0.14, color='#ffafcc', xs=[(Wd(86, 'moving'), 0.45), (Wd(86, 'away', 0.6), 1.1)], sound='whoosh_soft'),
          RING(0.3, 0.3, 0.28, at=Wd(86, 'halo'), sound='choir'), CL(-0.1, 0.5, 0.3, color='#adb5bd', at=Wd(86, 'front'), xs=[(Wd(86, 'front'), -0.15), (Wd(86, 'coming', 0.6), 0.12)])]),
     dict(at=S(87), bg='#ffe8d6', pattern='grid', items=[E('⚠️', 0.2, 0.3, 0.07, at=Wd(87, 'Two')), E('⚠️', 0.3, 0.3, 0.07, at=Wd(87, 'warnings')), E('🏠', 0.4, 0.55, 0.16, at=Wd(87, 'indoors')),
          E('🥪', 0.4, 0.6, 0.06, at=Wd(87, 'sandwich'), sound='chomp'), M(expr=[(None, 'happy'), (Wd(87, 'Trust'), 'smug')], pose=[(None, 'present'), (Wd(87, 'Trust'), 'hips')])]),
     # 83-87 the duel result + title answered again
     dict(at=S(88), bg=SUN, pattern='rays', transition='zoom', items=[M(x=0.3, s=0.22, expr='think', pose='think'), E('📱', 0.6, 0.48, 0.16, wobble=6, wobble_hz=4), E('🏆', 0.45, 0.25, 0.1, at=Wd(88, 'won'), wobble=10, wobble_hz=3, sound='tick')]),
     dict(at=S(89), bg='#3a86ff', pattern='dots', transition='cut', items=[E('📱', 0.42, 0.48, 0.18, anim='bounce'), dict(type='confetti', at=Wd(89, 'won')), P(t['winner'], 0.42, 0.2, 0.055, box=SUN, at=Wd(89, 'won')),
          E('🛰️', 0.62, 0.36, 0.08, at=Wd(89, 'satellites')), E('👍', 0.2, 0.62, 0.1, at=Wd(89, 'thumb'), sound='boing'), M(expr='sad', pose='shrug')]),
     dict(at=S(90), bg='#ff9e00', pattern='none', sparkles=False, items=[SKY(horizon=0.74, sun_x=0.2, sun_y=0.6, warm=1.0, ground='#2d6a4f'), E('📱', 0.64, 0.5, 0.1, at=Wd(90, 'notification'), wobble=12, wobble_hz=30),
          E('🆓', 0.42, 0.3, 0.08, at=Wd(90, 'free'), sound='cash_register'), M(expr='happy', pose='point', look=-1)]),
     dict(at=S(91), bg=MINT, pattern='rays', transition='slice', items=[E('🌅', 0.3, 0.48, 0.18), P(t['mostly'], 0.5, 0.25, 0.07, box='#ffffff', at=Wd(91, 'Mostly'), rot=-4),
          E('⬅️', 0.5, 0.55, 0.08, at=Wd(91, 'west'), sound='ding'), M(expr='grin', pose='cheer')]),
     dict(at=S(92), bg=CREAM, pattern='grid', transition='cut', items=[dict(type='list', x=0.14, y=0.25, size=0.045, gap=2.2, items=t['signs'], bullet=None,
          ats=[Wd(92, 'red'), Wd(92, 'halos'), Wd(92, 'anvils')]), E('🌅', 0.58 if lang == 'en' else 0.66, 0.25, 0.08, at=Wd(92, 'red')), E('⭕', 0.58 if lang == 'en' else 0.66, 0.45, 0.08, at=Wd(92, 'halos')), E('⛈️', 0.58 if lang == 'en' else 0.66, 0.65, 0.08, at=Wd(92, 'anvils')),
          M(expr='happy', pose='present')]),
     # 88-90 homework + one ask
     dict(at=S(93), bg='#8338ec', pattern='stripes', transition='zoom', items=[P(t['hw'], 0.42, 0.35, 0.07, box='#ffffff', rot=-3), E('😍', 0.66, 0.55, 0.09, at=Wd(93, 'best'), sound='ding'), M(expr='grin', pose='hips')]),
     dict(at=S(94), bg='#ff9e00', pattern='none', sparkles=False, items=[SKY(horizon=0.74, kf={'sun_y': [(None, 0.5), (Wd(94, 'tomorrow'), 0.7)], 'warm': [(None, 0.6), (Wd(94, 'color'), 1.0)]}, sun_x=0.3, ground='#2d6a4f'),
          E('📓', 0.62, 0.5, 0.12, at=Wd(94, 'write'), sound='pop'), E('✏️', 0.7, 0.42, 0.06, at=Wd(94, 'write', 0.2), wobble=20, wobble_hz=8), E('📅', 0.8, 0.3, 0.07, at=Wd(94, 'tomorrow'))]),
     dict(at=S(95), bg=SUN, pattern='rays', transition='zoom', items=[E('💬', 0.38, 0.42, 0.22, anim='bounce', sound='pop'), P(t['comment'], 0.38, 0.42, 0.045, box='#ffffff', at=Wd(95, 'comments'), rot=-3),
          E('🥪', 0.62, 0.62, 0.07, at=Wd(95, 'soaked'), sound='boing'), M(expr='grin', pose='point', look=-1)]),
    ]
    return dict(format='long', mascots={'host': {'shirt': shirt, 'hair': '#2b1a12'}}, music={'level': 0.1}, sting=False, scenes=sc)

if __name__ == '__main__':
    lang = sys.argv[1] if len(sys.argv) > 1 else 'en'
    LANG = lang
    json.dump(build(lang), open(f'videos/redsky_{lang}/scenes.json', 'w'), ensure_ascii=False, indent=0)
    print('ok', lang)
