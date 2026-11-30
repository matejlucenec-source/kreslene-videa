"""Scenes for 'Why does your cat stare at nothing?' (EN + SK share this generator; anchors are sentence numbers 0-94).
Run from the repo root:  python3 examples/catsenses_scenes.py en   (writes videos/catsenses_<lang>/scenes.json)
Look: a night-house palette, a drawn cat eye (item cateye), flashlight beams (beam), sound rings (waves) and a 'case file' of suspects."""
import json, sys
T = {
 'en': dict(mof='MYTH OR FACT?', claim='Cats see in total darkness', myth='MYTH!', notmyth='NOT A MYTH:', x7='5.5–7× BETTER', how='HOW?', rods='#1 RODS',
            tap='TAPETUM LUCIDUM', s1='SUSPECT #1', s2='SUSPECT #2', s3='SUSPECT #3', e20='20/20', e100='20/100', e200='20/200', e30='20/30', wrong='I WAS WRONG',
            close='10 in', fov=['200°', '180°', '240°', '350°'], motion='10–12× BETTER', ww='WAIT, WHAT?', uv='ULTRAVIOLET', y2014='2014', probably='PROBABLY',
            list=['Dim light', 'Ultrasound', 'Ultraviolet'], hz=' Hz', you='YOU', cat='CAT', comment='YOUR CAT?'),
 'sk': dict(mof='MÝTUS ALEBO FAKT?', claim='Mačky vidia v úplnej tme', myth='MÝTUS!', notmyth='NIE JE MÝTUS:', x7='5,5–7× LEPŠIE', how='AKO?', rods='#1 TYČINKY',
            tap='TAPETUM LUCIDUM', s1='PODOZRIVÝ Č. 1', s2='PODOZRIVÝ Č. 2', s3='PODOZRIVÝ Č. 3', e20='6/6', e100='6/30', e200='6/60', e30='6/9', wrong='MÝLIL SOM SA',
            close='25 cm', fov=['200°', '180°', '240°', '350°'], motion='10–12× LEPŠIE', ww='POČKAŤ, ČO?', uv='ULTRAFIALOVÉ', y2014='2014', probably='PRAVDEPODOBNE',
            list=['Slabé svetlo', 'Ultrazvuk', 'Ultrafialové'], hz=' Hz', you='TY', cat='MAČKA', comment='TVOJA MAČKA?'),
}
NIGHT, INDIGO, PLUM, UV, TEAL, SUN, MINT, CORAL, CREAM, SKY = '#1d2350', '#2b2d6e', '#5a189a', '#7b2cbf', '#0a9396', '#ffbe0b', '#06d6a0', '#ff6b6b', '#fff1d6', '#8ecae6'

def S(n, plus=0): return {'sent': n, 'plus': plus}
LANG = 'en'; _SK = {}
def Wd(n, word, plus=0):
    """an English anchor word; for other languages the same relative spot inside that sentence (no word matching needed)"""
    if LANG == 'en': return {'sent': n, 'word': word, 'plus': plus}
    import re, os
    if not _SK:
        en = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'catsenses_en_script.json'), encoding='utf8'))
        ws = json.load(open(f'videos/catsenses_{LANG}/audio/vo.words.json', encoding='utf8'))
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
    EYE = lambda x, y, s, **k: dict(type='cateye', x=x, y=y, s=s, **k)
    BEAM = lambda x, y, **k: dict(type='beam', x=x, y=y, **k)
    WAV = lambda x, y, s, **k: dict(type='waves', x=x, y=y, s=s, **k)
    pj = {'shirt': '#cdb4db', 'tee': '#ffafcc'}   # Nori in pajamas
    sc = [
     # 0-1 hook: two glowing eyes in a dark room
     dict(bg=NIGHT, pattern='dots', floor=True, floor_color='#14183a', zoom=0.08, items=[
          EYE(0.36, 0.4, 0.16, glow=1, kf={'open': [(None, 1.0), (Wd(0, 'nothing'), 0.2)]}, at=0.0, sound='whoosh_soft'),
          EYE(0.56, 0.4, 0.16, glow=1, kf={'open': [(None, 1.0), (Wd(0, 'nothing'), 0.2)]}, at=0.05),
          E('❓', 0.72, 0.22, 0.08, at=Wd(0, 'nothing'), sound='boing')]),
     dict(at=S(1), bg=CREAM, pattern='grid', floor=True, floor_color='#c9a66b', transition='cut', items=[
          E('🐈', 0.22, 0.66, 0.17, anim='slide', **{'from': 'left'}), E('❓', 0.44, 0.34, 0.07, at=Wd(1, 'three')), E('❓', 0.54, 0.3, 0.07, at=Wd(1, 'three', 0.25)),
          E('❓', 0.64, 0.34, 0.07, at=Wd(1, 'three', 0.5)), E('👁️', 0.54, 0.56, 0.1, at=Wd(1, 'never'), sound='ding'), M(expr='wow', pose='down', look=-1)]),
     # 2-5 Nori's confession
     dict(at=S(2), bg=SUN, pattern='rays', items=[M(x=0.42, s=0.26, expr='happy', pose='wave'), E('🫣', 0.66, 0.3, 0.12, at=Wd(2, 'confession'), sound='ding')]),
     dict(at=S(3), bg=PLUM, pattern='stripes', items=[E('🐈', 0.3, 0.55, 0.16), E('👻', 0.5, 0.36, 0.15, anim='slide', wobble=6, wobble_hz=3, at=Wd(3, 'haunted'), sound='choir'),
          M(expr='wow', pose='up', look=-1)]),
     dict(at=S(4), bg=NIGHT, pattern='dots', floor=True, floor_color='#14183a', items=[E('🕒', 0.16, 0.22, 0.09, sound='tick'), E('🐈‍⬛', 0.34, 0.64, 0.17, wobble=3, wobble_hz=5, at=Wd(4, 'wide')),
          dict(type='shape', shape='rect', x=0.7, y=0.5, w=0.004, h=0.33, color='#0f1230', at=Wd(4, 'corner')),
          E('💸', 0.6, 0.32, 0.1, at=Wd(4, 'money'), sound='cash_register'), M(x=0.88, expr='flat', pose='shrug', spec=pj)]),
     dict(at=S(5), bg='#141838', pattern='dots', floor=True, floor_color='#0e1130', transition='cut', items=[
          BEAM(0.7, 0.6, len=0.62, spread=12, kf={'angle': [(None, 190), (Wd(5, 'Twice'), 190), (Wd(5, 'Twice', 0.4), 165), (Wd(5, 'flashlight'), 200)]}, sound='tap'),
          E('👻', 0.2, 0.45, 0.1, at=Wd(5, 'ghost'), out=Wd(5, 'checked'), sound='pop'), E('🧸', 0.62, 0.3, 0.08, at=Wd(5, 'pajamas'), sound='boing'),
          M(x=0.84, expr='flat', pose='point', flip=True, spec=pj)]),
     # 6-8 the promise
     dict(at=S(6), bg=TEAL, pattern='grid', items=[E('👀', 0.28, 0.42, 0.15, anim='bounce'), E('👂', 0.48, 0.42, 0.13, at=Wd(6, 'ears')), E('🐈', 0.38, 0.72, 0.1, at=Wd(6, 'corner')),
          M(expr='happy', pose='present')]),
     dict(at=S(7), bg=UV, pattern='rays', items=[EYE(0.38, 0.42, 0.26, color='#c77dff', glow=0.6, kf={'open': [(None, 0.2), (Wd(7, 'light'), 0.9)]}),
          E('🌈', 0.62, 0.25, 0.1, at=Wd(7, 'see'), sound='choir'), M(expr='smug', pose='point', look=-1)]),
     dict(at=S(8), bg=CORAL, pattern='dots', transition='zoom', items=[E('🎯', 0.4, 0.45, 0.2, anim='bounce'), M(expr='grin', pose='hips')]),
     # 9-12 MYTH OR FACT?
     dict(at=S(9), bg=SUN, pattern='rays', transition='slice', items=[P(t['mof'], 0.42, 0.42, 0.075, box='#ffffff', out=S(10)),
          X(t['claim'], 0.42, 0.2, 0.045, at=S(10), out=S(12)), E('🐈‍⬛', 0.24, 0.55, 0.16, at=S(10, 0.3)), E('🌑', 0.44, 0.55, 0.13, at=Wd(10, 'darkness')),
          E('3️⃣', 0.63, 0.5, 0.11, at=S(12, -3.5), out=S(12, -2.4), sound='tap'), E('2️⃣', 0.63, 0.5, 0.11, at=S(12, -2.4), out=S(12, -1.3), sound='tap'),
          E('1️⃣', 0.63, 0.5, 0.11, at=S(12, -1.3), out=S(12, -0.2), sound='tap'), M(expr=[(None, 'think'), (S(12), 'grin')], pose=[(None, 'think'), (S(12), 'cheer')])]),
     dict(at=Wd(12, 'myth'), bg=CORAL, pattern='rays', transition='cut', items=[P(t['myth'], 0.4, 0.3, 0.11, box='#ffffff', at=Wd(12, 'myth'), rot=-6), E('❌', 0.4, 0.6, 0.14, sound='record_scratch'),
          M(expr='cool', pose='hips')]),
     # 13-14 total darkness: almost nothing on screen (the joke)
     dict(at=S(13), bg='#07080f', pattern='none', sparkles=False, transition='cut', items=[E('🫥', 0.5, 0.45, 0.07, at=Wd(13, 'nothing'), sound='pop')]),
     dict(at=S(14), bg='#3a86ff', pattern='grid', items=[E('💡', 0.34, 0.42, 0.17, anim='bounce', sound='ding'), E('😼', 0.56, 0.5, 0.12, at=Wd(14, 'owns'), sound='stamp'),
          M(expr='smug', pose='shrug')]),
     # 15-17 dim light superpower
     dict(at=S(15), bg=MINT, pattern='rays', items=[E('✅', 0.4, 0.45, 0.18, anim='bounce', sound='ding'), M(expr='happy', pose='up')]),
     dict(at=S(16), bg=INDIGO, pattern='dots', items=[P(t['x7'], 0.42, 0.2, 0.06, box=SUN, at=Wd(16, 'five')), E('😺', 0.32, 0.56, 0.16, at=Wd(16, 'dim')),
          E('🌙', 0.55, 0.52, 0.1, at=Wd(16, 'better')), M(expr='wow', pose='up')]),
     dict(at=S(17), bg='#141838', pattern='stripes', floor=True, floor_y=0.76, floor_color='#0e1130', items=[E('🫣', 0.14, 0.5, 0.12), E('🧦', 0.38, 0.68, 0.08, at=Wd(17, 'sock')),
          dict(type='emoji', e='🐈', x=0.72, y=0.6, s=0.15, xs=[(Wd(17, 'attack', -0.3), 0.72), (Wd(17, 'attack', 0.2), 0.5)], at=Wd(17, 'normal'), sound='whoosh'),
          E('💥', 0.42, 0.56, 0.08, at=Wd(17, 'attack', 0.25), sound='boing')]),
     # 18-26 the two tricks
     dict(at=S(18), bg=SUN, pattern='dots', transition='cut', items=[P(t['how'], 0.42, 0.4, 0.11, box='#ffffff'), M(expr='think', pose='think')]),
     dict(at=S(19), bg=SKY, pattern='grid', items=[EYE(0.32, 0.45, 0.28, open=0.8), P(t['rods'], 0.56, 0.22, 0.05, box='#ffffff', at=Wd(19, 'rods')),
          E('🌙', 0.62, 0.55, 0.08, at=Wd(19, 'faint')), M(expr='happy', pose='present')]),
     dict(at=S(20), bg='#cdeffd', pattern='dots', items=[E('😺', 0.22, 0.5, 0.14), E('🌙', 0.22, 0.24, 0.1, at=Wd(20, 'rods')), E('🌈', 0.32, 0.27, 0.05, at=Wd(20, 'cones')),
          E('🧍', 0.56, 0.5, 0.14, at=Wd(20, 'you')), E('🌙', 0.53, 0.25, 0.05, at=Wd(20, 'rods', 0.2)), E('🌈', 0.63, 0.24, 0.1, at=Wd(20, 'color')), M(expr='happy', pose='shrug')]),
     dict(at=S(21), bg=CORAL, pattern='rays', transition='zoom', items=[E('✌️', 0.4, 0.45, 0.18, anim='bounce'), M(expr='grin', pose='cheer')]),
     dict(at=S(22), bg=INDIGO, pattern='stripes', items=[E('🪞', 0.4, 0.45, 0.22, anim='drop', sound='glass_tinkle'), M(expr='wow', pose='up', look=-1)]),
     dict(at=S(23), bg=PLUM, pattern='rays', items=[X(t['tap'], 0.42, 0.2, 0.05), E('🪄', 0.42, 0.55, 0.16, at=Wd(23, 'spell'), spin=-40, sound='choir'), M(expr='smug', pose='present')]),
     dict(at=S(24), bg=NIGHT, pattern='grid', items=[EYE(0.4, 0.48, 0.34, open=0.9, kf={'glow': [(None, 0.0), (Wd(24, 'bounces'), 0.0), (Wd(24, 'second'), 1.0)]}),
          dict(type='arrow', **{'from': [0.05, 0.22]}, to=[0.37, 0.45], color='#ffd166', at=Wd(24, 'light')),
          dict(type='arrow', **{'from': [0.43, 0.45]}, to=[0.72, 0.22], color='#9ef01a', at=Wd(24, 'bounces'), bend=-0.15, sound='glass_tinkle'), M(expr='happy', pose='point', look=-1)]),
     dict(at=S(25), bg='#0b0d1f', pattern='dots', floor=True, floor_color='#080a18', transition='cut', items=[E('📷', 0.18, 0.4, 0.12, sound='camera_beep'),
          EYE(0.48, 0.42, 0.12, open=1, glow=1, at=Wd(25, 'glow')), EYE(0.64, 0.42, 0.12, open=1, glow=1, at=Wd(25, 'glow', 0.05))]),
     dict(at=S(26), bg='#0b0d1f', pattern='dots', transition='cut', items=[E('😈', 0.4, 0.45, 0.2, anim='bounce', out=Wd(26, 'mirror'), sound='boing'),
          E('🪞', 0.4, 0.45, 0.2, at=Wd(26, 'mirror'), sound='glass_tinkle'), M(expr='smug', pose='hips')]),
     # 27-31 pupils
     dict(at=S(27), bg=TEAL, pattern='grid', items=[EYE(0.4, 0.45, 0.36, open=0.5, wobble=3, wobble_hz=2), E('🛸', 0.68, 0.22, 0.1, at=Wd(27, 'sci'), sound='whoosh_soft'),
          M(expr='wow', pose='up', look=-1)]),
     dict(at=S(28), bg='#ffd166', pattern='rays', items=[E('☀️', 0.14, 0.2, 0.12, spin=20), EYE(0.45, 0.48, 0.4, kf={'open': [(None, 0.6), (Wd(28, 'squeezes'), 0.6), (Wd(28, 'slit'), 0.0)]}, sound='whoosh_soft'),
          M(expr='happy', pose='point', look=-1)]),
     dict(at=S(29), bg=NIGHT, pattern='dots', transition='cut', items=[E('🌙', 0.14, 0.2, 0.1), EYE(0.45, 0.48, 0.4, kf={'open': [(None, 0.0), (Wd(29, 'opens'), 0.0), (Wd(29, 'huge'), 1.0)]}, sound='boing'),
          M(expr='wow', pose='down', look=-1)]),
     dict(at=S(30), bg=CREAM, pattern='grid', items=[EYE(0.28, 0.45, 0.22, open=0.0), E('👁️', 0.56, 0.45, 0.16, at=Wd(30, 'round')),
          E('☀️', 0.28, 0.75, 0.07, at=Wd(30, 'noon')), E('🌙', 0.4, 0.75, 0.07, at=Wd(30, 'midnight')), M(expr='happy', pose='present')]),
     dict(at=S(31), bg='#8338ec', pattern='stripes', items=[EYE(0.38, 0.45, 0.32, kf={'open': [(None, 0.0), (Wd(31, 'night'), 1.0), (Wd(31, 'day'), 0.0), (Wd(31, 'switches'), 1.0), (Wd(31, 'asking'), 0.1)]}),
          E('😼', 0.64, 0.3, 0.1, at=Wd(31, 'asking'), sound='stamp'), M(expr='cool', pose='hips')]),
     # 32 suspect #1 (case file look: cream paper, grid)
     dict(at=S(32), bg=CREAM, pattern='grid', transition='slice', items=[P(t['s1'], 0.4, 0.18, 0.06, box='#ff4d6d', color='#ffffff'), E('🔦', 0.3, 0.52, 0.15, at=Wd(32, 'light')),
          E('🌑', 0.5, 0.52, 0.12, at=Wd(32, 'dark')), E('🔍', 0.4, 0.55, 0.08, at=Wd(32, 'pick'), sound='ding'), M(expr='smug', pose='think')]),
     # 33-36 hearing
     dict(at=S(33), bg='#ff9f1c', pattern='rays', items=[E('👂', 0.4, 0.45, 0.22, anim='bounce', sound='boing'), M(expr='happy', pose='point', look=-1)]),
     dict(at=S(34), bg='#3a86ff', pattern='dots', items=[E('🧍', 0.22, 0.5, 0.14), dict(type='counter', x=0.5, y=0.45, to=20000, dur=1.4, size=0.08, suffix=t['hz'], sep=' ' if lang == 'sk' else ',', at=Wd(34, 'twenty')),
          M(expr='happy', pose='present')]),
     dict(at=S(35), bg=MINT, pattern='dots', transition='cut', items=[E('🐈', 0.22, 0.5, 0.15, anim='bounce'), dict(type='counter', x=0.52, y=0.45, **{'from': 20000}, to=64000, dur=1.3, size=0.08, suffix=t['hz'], sep=' ' if lang == 'sk' else ',', at=Wd(35, 'sixty')),
          M(expr='wow', pose='up')]),
     dict(at=S(36), bg='#cdeffd', pattern='grid', items=[dict(type='bars', x=0.42, y=0.64, w=0.4, h=0.42, values=[20, 64], labels=[t['you'], t['cat']], fmt='{}k', colors=['#3a86ff', '#ff4d6d']),
          E('🏆', 0.66, 0.24, 0.09, at=Wd(36, 'widest'), sound='ding'), M(expr='grin', pose='point', look=-1)]),
     # 37-42 mice in ultrasound
     dict(at=S(37), bg=MINT, pattern='rays', items=[E('❓', 0.4, 0.42, 0.14, out=Wd(37, 'Mice')), E('🐭', 0.4, 0.45, 0.2, anim='bounce', at=Wd(37, 'Mice'), sound='boing'), M(expr='wow', pose='up')]),
     dict(at=S(38), bg='#ffd166', pattern='dots', items=[E('🐁', 0.22, 0.52, 0.15), WAV(0.3, 0.48, 0.25, dir=0, arc=70, at=Wd(38, 'ultrasound')), E('🔇', 0.62, 0.48, 0.1, at=Wd(38, 'cannot'), sound='record_scratch'),
          M(expr='flat', pose='shrug')]),
     dict(at=S(39), bg='#ff4d6d', pattern='rays', items=[E('🐀', 0.28, 0.52, 0.16), E('🖐️', 0.42, 0.38, 0.09, at=Wd(39, 'tickled'), wobble=20, wobble_hz=14),
          dict(type='confetti', at=Wd(39, 'party')), E('😼', 0.6, 0.5, 0.11, at=Wd(39, 'Your', 0.0), sound='stamp'), M(expr='grin', pose='cheer')]),
     dict(at=S(40), bg='#a2d2ff', pattern='grid', floor=True, floor_y=0.74, items=[E('🐭', 0.2, 0.66, 0.07), WAV(0.22, 0.62, 0.18, dir=0, arc=80, n=3, at=Wd(40, 'call')),
          dict(type='emoji', e='🐁', x=0.7, y=0.64, s=0.14, xs=[(Wd(40, 'follows'), 0.7), (Wd(40, 'carry'), 0.34)], at=Wd(40, 'mother'), sound='whoosh_soft'),
          M(expr='happy', pose='down', look=-1)]),
     dict(at=S(41), bg='#ffafcc', pattern='dots', items=[E('🐭', 0.3, 0.52, 0.15, talk_sents=[41]), E('🎶', 0.46, 0.34, 0.09, at=Wd(41, 'sing'), wobble=10, wobble_hz=4),
          E('💕', 0.6, 0.48, 0.1, at=Wd(41, 'love'), sound='choir'), M(expr='happy', pose='hips')]),
     dict(at=S(42), bg=CORAL, pattern='stripes', items=[E('🔇', 0.32, 0.45, 0.14, at=Wd(42, 'silent'), out=Wd(42, 'dinner')), E('🔔', 0.32, 0.45, 0.16, at=Wd(42, 'dinner'), wobble=15, wobble_hz=12, sound='ding'),
          E('🍽️', 0.52, 0.5, 0.12, at=Wd(42, 'bell')), E('😼', 0.12, 0.7, 0.08, at=Wd(42, 'cat')), M(expr='grin', pose='point', look=-1)]),
     # 43-47 radar ears
     dict(at=S(43), bg=TEAL, pattern='grid', items=[E('📡', 0.36, 0.45, 0.2, anim='bounce', spin=0, wobble=10, wobble_hz=2), M(expr='wow', pose='up')]),
     dict(at=S(44), bg='#ffd166', pattern='dots', items=[E('🐈', 0.4, 0.58, 0.16), E('👂', 0.34, 0.3, 0.07, wobble=25, wobble_hz=3), E('👂', 0.47, 0.3, 0.07, wobble=25, wobble_hz=4),
          E('🍳', 0.1, 0.45, 0.09, at=Wd(44, 'kitchen')), M(x=0.82, expr='flat', pose='down', look=-1)]),
     dict(at=S(45), bg=PLUM, pattern='rays', transition='cut', items=[M(x=0.5, s=0.22, expr='flat', pose='shrug'), E('😼', 0.28, 0.4, 0.12, sound='boing')]),
     dict(at=S(46), bg='#141838', pattern='grid', floor=True, floor_y=0.76, floor_color='#0e1130', items=[dict(type='shape', shape='rect', x=0.08, y=0.45, w=0.1, h=0.55, r=0.0, color='#b5838d'),
          E('🐈', 0.4, 0.6, 0.15), WAV(0.16, 0.48, 0.2, dir=0, arc=60, at=Wd(46, 'wall')), E('🎧', 0.4, 0.34, 0.08, at=Wd(46, 'listening'), sound='ding'), M(expr='smug', pose='think')]),
     dict(at=S(47), bg=CREAM, pattern='grid', transition='slice', items=[P(t['s2'], 0.4, 0.18, 0.06, box='#3a86ff', color='#ffffff'), E('🧱', 0.22, 0.55, 0.11, at=Wd(47, 'wall')),
          E('🐭', 0.4, 0.55, 0.11, at=Wd(47, 'floor')), E('🧊', 0.58, 0.55, 0.11, at=Wd(47, 'fridge')), M(expr='smug', pose='think')]),
     dict(at=S(48), bg=CREAM, pattern='grid', transition='cut', items=[E('🔦', 0.2, 0.42, 0.11), E('✅', 0.26, 0.3, 0.05, at=Wd(48, 'light'), sound='ding'), E('🔊', 0.42, 0.42, 0.11, at=Wd(48, 'secret')),
          E('✅', 0.48, 0.3, 0.05, at=Wd(48, 'sounds'), sound='ding'), E('❓', 0.64, 0.42, 0.12, at=Wd(48, 'third'), wobble=8, wobble_hz=3, sound='tick'), M(expr='happy', pose='wave')]),
     # 49-55 Nori was wrong about blurry vision
     dict(at=S(49), bg=SUN, pattern='dots', items=[E('🍽️', 0.38, 0.5, 0.15, sound='chomp'), M(expr='sad', pose='shrug')]),
     dict(at=S(50), bg='#bfb3a6', pattern='stripes', items=[E('🖼️', 0.38, 0.45, 0.2, wobble=4, wobble_hz=1.5), E('🌫️', 0.38, 0.45, 0.15, at=Wd(50, 'blurry')), M(expr='smug', pose='present')]),
     dict(at=S(51), bg='#ffffff', pattern='grid', transition='cut', items=[P(t['e20'], 0.4, 0.3, 0.07, box='#ffffff', at=Wd(51, 'twenty'), out=Wd(51, 'older'), rot=0),
          P(t['e100'], 0.4, 0.3, 0.07, box='#ffd166', at=Wd(51, 'hundred'), out=Wd(51, 'even'), rot=0), P(t['e200'], 0.4, 0.3, 0.07, box='#ff9f1c', at=Wd(51, 'even', 0.5), rot=0),
          E('😺', 0.4, 0.62, 0.12, at=Wd(51, 'cats')), M(expr='think', pose='think')]),
     dict(at=S(52), bg='#a7c957', pattern='dots', floor=True, floor_y=0.74, items=[E('🧍', 0.12, 0.6, 0.1), E('🌳', 0.74, 0.5, 0.12, at=Wd(52, 'sharp')),
          dict(type='emoji', e='🐈', x=0.2, y=0.64, s=0.09, xs=[(Wd(52, 'cat'), 0.2), (Wd(52, 'twenty'), 0.66)], at=Wd(52, 'cat'), sound='whoosh_soft')]),
     dict(at=S(53), bg=MINT, pattern='rays', items=[E('🔬', 0.28, 0.48, 0.14), P(t['e30'], 0.5, 0.35, 0.08, box='#ffffff', at=Wd(53, 'thirty'), rot=-4), M(expr='wow', pose='up')]),
     dict(at=S(54), bg='#ffafcc', pattern='dots', items=[M(x=0.48, s=0.24, expr=[(None, 'sad'), (Wd(54, 'apologizing'), 'happy')], pose=[(None, 'shrug'), (Wd(54, 'apologizing'), 'present')]),
          E('🙏', 0.7, 0.4, 0.09, at=Wd(54, 'Sorry'), sound='ding'), E('🐈', 0.24, 0.6, 0.14, at=Wd(54, 'personally'))]),
     dict(at=S(55), bg='#3d405b', pattern='stripes', transition='cut', items=[E('😾', 0.4, 0.45, 0.28, anim='bounce', sound='record_scratch'), M(expr='sad', pose='down', look=-1)]),
     # 56-59 too close to focus
     dict(at=S(56), bg='#f4a261', pattern='grid', items=[E('🐈', 0.3, 0.52, 0.18), E('🍗', 0.44, 0.66, 0.06, at=Wd(56, 'close')), M(expr='think', pose='present')]),
     dict(at=S(57), bg='#f4a261', pattern='grid', transition='zoom', zoom=0.12, items=[E('😺', 0.36, 0.36, 0.2), E('🍗', 0.4, 0.64, 0.08), E('🌫️', 0.4, 0.64, 0.1, at=Wd(57, 'fuzzy'), wobble=6, wobble_hz=3),
          X(t['close'], 0.58, 0.62, 0.035, at=Wd(57, 'ten')), M(expr='happy', pose='point', look=-1)]),
     dict(at=S(58), bg='#e9c46a', pattern='dots', items=[E('😿', 0.36, 0.44, 0.18, wobble=5, wobble_hz=2), E('🍗', 0.38, 0.7, 0.06, at=Wd(58, 'treat')), E('❓', 0.56, 0.28, 0.08, at=Wd(58, 'nose'), sound='boing'),
          M(expr='happy', pose='shrug')]),
     dict(at=S(59), bg='#2a9d8f', pattern='rays', items=[E('🐱', 0.36, 0.45, 0.2), E('👃', 0.56, 0.3, 0.07, at=Wd(59, 'smell'), sound='pop'), E('〰️', 0.18, 0.45, 0.08, at=Wd(59, 'whiskers')),
          E('〰️', 0.54, 0.47, 0.08, at=Wd(59, 'whiskers', 0.1)), M(expr='happy', pose='present')]),
     # 60-65 colours
     dict(at=S(60), bg='#ffffff', pattern='dots', transition='whip', items=[E('🎨', 0.4, 0.45, 0.2, anim='bounce'), M(expr='think', pose='think')]),
     dict(at=S(61), bg='#cdeffd', pattern='grid', items=[E('🔵', 0.3, 0.45, 0.13, at=Wd(61, 'blues')), E('🟡', 0.5, 0.45, 0.13, at=Wd(61, 'yellows')), M(expr='happy', pose='present')]),
     dict(at=S(62), bg='#cdeffd', pattern='grid', transition='cut', items=[E('🔴', 0.3, 0.45, 0.12), E('🟢', 0.5, 0.45, 0.12), E('❌', 0.4, 0.45, 0.2, at=Wd(62, 'blind'), sound='record_scratch'),
          M(expr='flat', pose='shrug')]),
     dict(at=S(63), bg='#e9f5db', pattern='none', floor=True, floor_color='#2dc653', floor_y=0.7, sparkles=False, items=[dict(type='shape', shape='circle', x=0.4, y=0.66, w=0.09, color='#e63946'),
          E('🛍️', 0.2, 0.4, 0.09, at=Wd(63, 'bought')), M(expr='happy', pose='point', look=-1)]),
     dict(at=S(64), bg='#c9c5b9', pattern='none', floor=True, floor_color='#a8a48a', floor_y=0.7, sparkles=False, transition='cut', items=[dict(type='shape', shape='circle', x=0.4, y=0.66, w=0.09, color='#9c9572'),
          E('😐', 0.62, 0.36, 0.09, at=Wd(64, 'dull'), sound='pop'), M(expr='flat', pose='down', look=-1)]),
     dict(at=S(65), bg='#e9f5db', pattern='none', floor=True, floor_color='#2dc653', floor_y=0.7, sparkles=False, transition='cut', items=[
          dict(type='shape', shape='circle', x=0.4, y=0.66, w=0.09, color='#e63946', xs=[(Wd(65, 'chase'), 0.4), (Wd(65, 'moves'), 0.1)]),
          dict(type='emoji', e='🐈', x=0.7, y=0.6, s=0.15, xs=[(Wd(65, 'chase'), 0.7), (Wd(65, 'moves', 0.3), 0.26)], sound='whoosh'), M(expr='grin', pose='cheer')]),
     # 66-67 field of view: the rings ARE the field of view
     dict(at=S(66), bg=INDIGO, pattern='dots', items=[E('🐈', 0.3, 0.5, 0.11), WAV(0.3, 0.5, 0.2, dir=180, arc=200, n=3, hz=0.6, at=Wd(66, 'wider'), color='#ffbe0b'),
          X(t['fov'][0], 0.3, 0.2, 0.035, at=Wd(66, 'two'), out=Wd(66, 'eighty')), E('🧍', 0.58, 0.5, 0.1, at=Wd(66, 'compared')),
          WAV(0.58, 0.5, 0.18, dir=180, arc=180, n=3, hz=0.6, at=Wd(66, 'compared'), color='#8ecae6'), X(t['fov'][1], 0.58, 0.2, 0.035, at=Wd(66, 'eighty'))]),
     dict(at=S(67), bg='#3a0ca3', pattern='dots', transition='whip', items=[E('🐶', 0.24, 0.5, 0.11, at=Wd(67, 'Dogs')), WAV(0.24, 0.5, 0.18, dir=180, arc=240, n=3, hz=0.6, at=Wd(67, 'Dogs'), color='#06d6a0'),
          E('🐴', 0.58, 0.5, 0.12, at=Wd(67, 'horses')), WAV(0.58, 0.5, 0.2, dir=180, arc=350, n=3, hz=0.6, at=Wd(67, 'horses'), color='#ff4d6d'),
          X(t['fov'][3], 0.58, 0.2, 0.035, at=Wd(67, 'three')), E('🫣', 0.76, 0.36, 0.07, at=Wd(67, 'sneaking'), out=Wd(67, 'kicked')), E('💥', 0.72, 0.4, 0.09, at=Wd(67, 'kicked'), sound='thud'),
          M(x=0.9, s=0.13, expr=[(None, 'happy'), (Wd(67, "Don't"), 'angry')], pose=[(None, 'present'), (Wd(67, "Don't"), 'nono')])]),
     # 68-70 motion: you win
     dict(at=S(68), bg='#ffd166', pattern='rays', items=[E('🤯', 0.4, 0.45, 0.2, anim='bounce', sound='boing'), M(expr='wow', pose='up')]),
     dict(at=S(69), bg=SKY, pattern='grid', items=[E('☀️', 0.14, 0.2, 0.1, spin=20), E('🧍', 0.3, 0.55, 0.14, at=Wd(69, 'you')), P(t['motion'], 0.48, 0.22, 0.055, box='#ffffff', at=Wd(69, 'ten')),
          E('🐈', 0.62, 0.6, 0.11, at=Wd(69, 'cat')), M(expr='grin', pose='hips')]),
     dict(at=S(70), bg='#bde0fe', pattern='grid', items=[dict(type='shape', shape='rect', x=0.3, y=0.4, w=0.26, h=0.3, r=0.01, color='#e0fbfc'), E('🐦', 0.3, 0.36, 0.09, at=Wd(70, 'bird'), wobble=10, wobble_hz=6),
          E('😺', 0.32, 0.72, 0.14, at=Wd(70, 'misses'), wobble=10, wobble_hz=2), E('❓', 0.46, 0.62, 0.06, at=Wd(70, 'misses', 0.4), sound='boing'), M(expr='happy', pose='nono')]),
     # 71-84 WAIT, WHAT? ultraviolet
     dict(at=S(71), bg=UV, pattern='rays', transition='zoom', items=[E('👁️', 0.4, 0.45, 0.15, out=Wd(71, 'Wait')), P(t['ww'], 0.4, 0.42, 0.09, box=SUN, at=Wd(71, 'Wait'), rot=-6, sound='record_scratch'),
          M(expr=[(None, 'smug'), (Wd(71, 'Wait'), 'wow')], pose=[(None, 'think'), (Wd(71, 'Wait'), 'up')])]),
     dict(at=S(72), bg='#3c096c', pattern='stripes', items=[EYE(0.4, 0.45, 0.36, color='#c77dff', open=0.6, kf={'glow': [(None, 0.0), (Wd(72, 'ultraviolet'), 0.9)]}),
          X(t['uv'], 0.4, 0.14, 0.045, at=Wd(72, 'ultraviolet')), M(expr='wow', pose='up', look=-1)]),
     dict(at=S(73), bg='#ffbe0b', pattern='rays', items=[E('☀️', 0.24, 0.42, 0.17, spin=15, out=Wd(73, 'black')), E('🥵', 0.48, 0.48, 0.12, at=Wd(73, 'sunburn'), out=Wd(73, 'black'), sound='steam'),
          E('🪩', 0.28, 0.4, 0.15, at=Wd(73, 'black'), spin=60), E('👕', 0.5, 0.5, 0.14, at=Wd(73, 'glow'), sound='choir'), M(expr='happy', pose='present')]),
     dict(at=S(74), bg='#e0e1dd', pattern='grid', transition='slice', items=[P(t['y2014'], 0.22, 0.22, 0.06, box='#ffffff', out=Wd(74, 'thirty')), E('🔬', 0.4, 0.45, 0.14, at=Wd(74, 'scientists')),
          E('🇬🇧', 0.24, 0.55, 0.09, at=Wd(74, 'London')), dict(type='counter', x=0.62, y=0.3, to=38, dur=1.0, size=0.08, at=Wd(74, 'thirty')), E('🐾', 0.62, 0.55, 0.09, at=Wd(74, 'mammals')),
          M(expr='happy', pose='present')]),
     dict(at=S(75), bg=NIGHT, pattern='dots', items=[EYE(0.56, 0.45, 0.3, open=0.7), BEAM(0.08, 0.45, len=0.45, spread=6, angle=0, color='#e0aaff', body='#7b2cbf', at=Wd(75, 'ultraviolet'), sound='whoosh_soft'),
          E('🔍', 0.56, 0.2, 0.07, at=Wd(75, 'lens'), sound='ding')]),
     dict(at=S(76), bg='#ffe5ec', pattern='grid', items=[E('👁️', 0.6, 0.45, 0.16), BEAM(0.08, 0.45, len=0.3, spread=6, angle=0, color='#c77dff', body='#7b2cbf'),
          dict(type='shape', shape='rect', x=0.42, y=0.45, w=0.03, h=0.2, r=0.005, color='#8d99ae', at=Wd(76, 'blocks'), sound='thud'), E('❌', 0.6, 0.22, 0.07, at=Wd(76, 'never')),
          M(expr='sad', pose='shrug')]),
     dict(at=S(77), bg=MINT, pattern='rays', items=[E('🐈', 0.16, 0.42, 0.1), E('🐶', 0.3, 0.42, 0.1, at=Wd(77, 'dogs')), E('✅', 0.23, 0.22, 0.06, at=Wd(77, 'through'), sound='ding'),
          E('🦔', 0.46, 0.42, 0.09, at=Wd(77, 'hedgehogs')), E('🦒', 0.6, 0.38, 0.11, at=Wd(77, 'okapis'), sound='boing'), E('🦓', 0.62, 0.62, 0.08, at=Wd(77, 'zebra'), sound='pop'),
          M(x=0.88, s=0.15, expr=[(None, 'happy'), (Wd(77, 'giraffe'), 'grin')], pose='present')]),
     dict(at=S(78), bg='#e0e1dd', pattern='grid', items=[E('🔬', 0.28, 0.5, 0.14), P(t['probably'], 0.5, 0.3, 0.06, box='#ffffff', at=Wd(78, 'probably')), M(expr='think', pose='think')]),
     dict(at=S(79), bg='#adb5bd', pattern='dots', items=[E('🧠', 0.36, 0.45, 0.18, anim='bounce'), E('❓', 0.52, 0.28, 0.08, at=Wd(79, 'prove'), wobble=8, wobble_hz=3, sound='tick'),
          M(expr='think', pose='shrug')]),
     dict(at=S(80), bg='#3c096c', pattern='rays', transition='zoom', items=[E('🌈', 0.4, 0.45, 0.16, anim='bounce'), M(expr='wow', pose='up')]),
     dict(at=S(81), bg='#ffd166', pattern='dots', items=[E('🌼', 0.36, 0.45, 0.2, out=Wd(81, 'show')), E('🌼', 0.36, 0.45, 0.2, at=Wd(81, 'show')),
          WAV(0.36, 0.45, 0.2, dir=0, arc=360, n=3, hz=0.8, color='#c77dff', at=Wd(81, 'show'), sound='choir'), M(expr='happy', pose='present')]),
     dict(at=S(82), bg='#240046', pattern='stripes', items=[E('🧽', 0.28, 0.48, 0.13), E('🧺', 0.5, 0.5, 0.13, at=Wd(82, 'surfaces')),
          WAV(0.5, 0.5, 0.16, dir=0, arc=360, n=3, hz=0.8, color='#e0aaff', at=Wd(82, 'different')), M(expr='smug', pose='present')]),
     dict(at=S(83), bg='#f8f9fa', pattern='none', sparkles=False, transition='cut', items=[E('🐈', 0.3, 0.68, 0.13),
          E('✨', 0.48, 0.3, 0.1, at=Wd(83, 'plain', 0.3), sound='glass_tinkle'), E('🌸', 0.58, 0.48, 0.08, at=Wd(83, 'cat')), M(expr='wow', pose='up', look=-1)]),
     dict(at=S(84), bg='#7b2cbf', pattern='grid', items=[E('🏠', 0.3, 0.45, 0.18), E('🖼️', 0.48, 0.3, 0.08, at=Wd(84, 'decorations')), E('💸', 0.5, 0.6, 0.08, at=Wd(84, 'rent'), sound='cash_register'),
          E('😼', 0.16, 0.72, 0.08, at=Wd(84, "cat's"), sound='stamp'), M(expr='grin', pose='point', look=-1)]),
     # 85-90 case closed: the three suspects
     dict(at=S(85), bg=CREAM, pattern='grid', transition='slice', items=[E('🕵️', 0.4, 0.45, 0.2, anim='bounce', sound='ding'), M(expr='cool', pose='hips')]),
     dict(at=S(86), bg=CREAM, pattern='grid', transition='cut', items=[dict(type='list', x=0.12, y=0.25, size=0.045, gap=2.2, items=t['list'], bullet=None,
          ats=[S(87, 0.2), S(88, 0.2), S(89, 0.6)]), E('🔦', 0.52, 0.25, 0.08, at=S(87, 0.4)), E('🔊', 0.52, 0.45, 0.08, at=S(88, 0.4)), E('🌈', 0.52, 0.65, 0.08, at=Wd(89, 'ultraviolet')), E('🌫️', 0.62, 0.25, 0.07, at=Wd(87, 'dust')), E('🐭', 0.62, 0.45, 0.07, at=Wd(88, 'mouse')),
          E('🦗', 0.7, 0.45, 0.06, at=Wd(88, 'insect')), E('🌸', 0.62, 0.65, 0.07, at=Wd(89, 'pattern'), sound='choir'),
          M(expr=[(None, 'happy'), (S(89), 'wow')], pose=[(None, 'present'), (S(89), 'up')])]),
     dict(at=S(90), bg=INDIGO, pattern='dots', items=[E('👻', 0.26, 0.4, 0.13), E('❌', 0.26, 0.4, 0.15, at=Wd(90, 'ghost'), sound='record_scratch'), E('😈', 0.44, 0.4, 0.1, at=Wd(90, 'demon')),
          E('❌', 0.44, 0.4, 0.12, at=Wd(90, 'demon', 0.3)), E('😺', 0.62, 0.55, 0.15, at=Wd(90, 'better')), dict(type='halo', x=0.62, y=0.4, s=0.1, at=Wd(90, 'sensors'), sound='choir')]),
     # 91-94 callback + one ask
     dict(at=S(91), bg='#141838', pattern='dots', floor=True, floor_color='#0e1130', transition='cut', items=[BEAM(0.7, 0.6, len=0.6, spread=12, kf={'angle': [(None, 190), (Wd(91, 'flashlight'), 160)]}, sound='tap'),
          M(x=0.84, expr='smug', pose='point', flip=True, spec=pj)]),
     dict(at=S(92), bg='#ffafcc', pattern='rays', items=[E('🐈', 0.24, 0.55, 0.15), M(x=0.56, s=0.22, expr=[(None, 'think'), (Wd(92, 'were'), 'grin')], pose=[(None, 'think'), (Wd(92, 'were'), 'shrug')]),
          E('🤪', 0.76, 0.3, 0.09, at=Wd(92, 'were'), sound='boing')]),
     dict(at=S(93), bg=SUN, pattern='rays', transition='zoom', items=[E('💬', 0.38, 0.42, 0.22, anim='bounce', sound='pop'), P(t['comment'], 0.38, 0.42, 0.05, box='#ffffff', at=Wd(93, 'stare'), rot=-3),
          M(expr='grin', pose='point', look=-1)]),
     dict(at=S(94), bg=MINT, pattern='dots', items=[E('🏆', 0.3, 0.45, 0.16, at=Wd(94, 'weirdest')), E('🎬', 0.5, 0.45, 0.14, at=Wd(94, 'video'), sound='ding'), M(expr='happy', pose='wave')]),
    ]
    return dict(format='long', mascots={'host': {'shirt': shirt, 'hair': '#2b1a12'}}, music={'level': 0.1}, sting=False, scenes=sc)

if __name__ == '__main__':
    lang = sys.argv[1] if len(sys.argv) > 1 else 'en'
    LANG = lang
    json.dump(build(lang), open(f'videos/catsenses_{lang}/scenes.json', 'w'), ensure_ascii=False, indent=0)
    print('ok', lang)
