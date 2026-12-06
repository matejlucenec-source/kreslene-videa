"""Príbehobox ep. 2: "What if your skin were 100x thicker?" / "Čo ak by tvoja koža bola stokrát hrubšia?" Native vertical Short (1080x1920), EN + SK.
Run from the repo root after voice.py:  python3 examples/whatifskin_scenes.py en|sk   -> videos/whatifskin_<lang>/scenes.json
No host (owner, 2026-12-05): a calm narrator over drawn scenes of the thing itself. People appear only where the story needs them:
'you' (teal shirt; grey wrinkled hide once the skin is thick) and a friend (pink shirt).
Frame 0 = the strongest picture, already moving: a skin cross-section whose hide layer is growing, a hide-covered arm that folds a
sheet of paper, one big text, a thud at 0.0 s. Cold open (lines 1-3): the keyword "thick skin" / "hrubá koža" gets the same
'tink' spark every time (paper folds, cactus wobbles, the hug does not register). Mid-video (line 9): logo + subscribe gag.
The last line ("Next time someone tells you to grow a thicker skin...") leads back into the first (the hide starts growing again).
New drawn props (props.py): arm, cactus, mosquito, skinlayers, rhino, bathscale.
Sources: Skin Cancer Foundation (skin = 10-15 % of body weight), Cleveland Clinic (about 1,000 nerve endings per square inch of skin),
San Diego Zoo Wildlife Alliance (rhino skin is sensitive: sunburn, biting insects, mud wallowing)."""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
HIDE = '#9c8f80'
T = {'en': dict(hook='100× THICKER SKIN?', title='WHAT IF...? 100× THICKER SKIN', pct='10–15 %', ten='10× YOUR WEIGHT',
                nerves='1,000 / INCH²', sub='SUBSCRIBE', logo='en'),
     'sk': dict(hook='100× HRUBŠIA KOŽA?', title='ČO AK...? 100× HRUBŠIA KOŽA', pct='10–15 %', ten='10× TVOJA VÁHA',
                nerves='150 / cm²', sub='ODBERAŤ', logo='sk')}


def build(lang='en'):
    t = T[lang]
    W_ = json.load(open(f'videos/whatifskin_{lang}/audio/vo.words.json', encoding='utf8'))
    span = {}
    for w in W_: a, b = span.get(w['sent'], (w['s'], w['e'])); span[w['sent']] = (min(a, w['s']), max(b, w['e']))
    def F(n, frac=0.0, plus=0.0): a, b = span[n]; return {'sent': n, 'plus': round((b - a) * frac + plus, 3)}
    S = lambda n, plus=0: {'sent': n, 'plus': plus}
    YOU = lambda hide=False, **k: dict(type='mascot', who='you', talk=False, **({'spec': {'skin': HIDE, 'hands_skin': HIDE}} if hide else {}), **{'x': 0.5, 'y': 0.45, 's': 0.26, **k})
    FRIEND = lambda **k: dict(type='mascot', who='friend', talk=False, **{'x': 0.5, 'y': 0.45, 's': 0.26, **k})
    P = lambda text, x=0.5, y=0.06, size=0.075, **k: dict(type='punch', text=text, x=x, y=y, size=size, **{'box': '#ffffff', 'rot': -3, **k})
    SKY = lambda ground='#95d5b2', **k: [dict(type='sky', anim='fade', float=False, sfx=False, horizon=0.62, sun_x=0.85, sun_y=0.08, ground=ground, **k), dict(type='hills', y=0.62, **({'color': '#e9c46a', 'color2': '#f4a261'} if ground != '#95d5b2' else {}))]
    sc = []
    def add(at, items, bg, **k): sc.append(dict(**({'at': at} if at is not None else {}), bg=bg, pattern=k.pop('pattern', 'none'), sparkles=k.pop('sparkles', False), items=items, **k))

    # 0 HOOK (frame 0): a skin cross-section grows a thick grey hide; below, a hide-covered arm folds a sheet of paper; one big text
    add(None, [dict(type='skinlayers', x=0.5, y=0.33, s=0.8, instant=True, sound='thud', kf={'thick': [(S(0), 0.35), (F(0, 1.0), 1)]}),
               P(t['hook'], y=0.06, size=0.075, box='#ffbe0b', instant=True),
               dict(type='arm', x=0.74, y=0.88, s=0.7, thick=1, tool='paper', instant=True, kf={'poke': [(S(0), 0.8), (F(0, 0.8), 1)]})],
        '#1b263b', pattern='rays', zoom=0.06)
    # 1 paper cut? the paper folds on the hide; 'tink'
    add(S(1), [dict(type='room', kind='office', y=0.64),
               dict(type='arm', x=0.78, y=0.45, s=0.8, kf={'thick': [(S(1), 0), (F(1, 0.35), 1)], 'poke': [(F(1, 0.2), 0), (F(1, 0.6), 1)]}, tool='paper', sound='ding', at=S(1))],
        '#e9ecef', transition='whip', cam={'z': [(S(1), 1.0), (F(1, 1.0, 0.3), 1.12)]})
    # 2 hug a cactus? 'you' (hide) hugs a saguaro, it wobbles, you grin
    add(S(2), [*SKY(ground='#e9c46a'), dict(type='cactus', x=0.62, y=0.64, s=0.46, kf={'squish': [(F(2, 0.3), 0), (F(2, 0.4), 1), (F(2, 1.0), 0.3)]}, sound='boing', instant=True),
               YOU(hide=True, instant=True, x=0.4, y=0.64, s=0.32, pose=[(S(2), 'down'), (F(2, 0.3), 'up')], expr=[(S(2), 'happy'), (F(2, 0.45), 'grin')],
                   xs=[(S(2), 0.3), (F(2, 0.3), 0.45)])], '#8ecae6', transition='cut')
    # 3 your best friend hugs you... you feel nothing: the friend's smile drops, a '?' over your head
    add(S(3), [dict(type='room', kind='bedroom', y=0.64),
               FRIEND(x=0.62, y=0.64, s=0.34, flip=True, pose=[(S(3), 'wave'), (F(3, 0.25), 'present')], expr=[(S(3), 'happy'), (F(3, 0.75), 'sad')], xs=[(S(3), 0.75), (F(3, 0.25), 0.6)]),
               YOU(hide=True, x=0.4, y=0.64, s=0.34, expr=[(S(3), 'happy'), (F(3, 0.7), 'flat')]),
               dict(type='emoji', e='❓', x=0.4, y=0.14, size=0.1, at=F(3, 0.75), sound='record_scratch')],
        '#e9ecef', transition='cut', cam={'z': [(S(3), 1.0), (F(3, 1.0, 0.3), 1.15)], 'y': [(S(3), 0), (F(3, 1.0, 0.3), 0.03)]})
    # 4 TITLE CARD: what if your skin were 100x thicker? the hide grows on a big cross-section
    add(S(4), [dict(type='skinlayers', x=0.5, y=0.45, s=0.72, kf={'thick': [(S(4), 0), (F(4, 1.0), 1)]}, sound='whoosh'),
               P(t['title'], y=0.08, size=0.068, box='#ffbe0b', rot=-2)],
        '#3a0ca3', pattern='rays', sparkles=True, transition='zoom')
    # 5 at first you're unstoppable: a mosquito's needle bends on the hide, a thorn snaps; you cheer below
    add(S(5), [*SKY(), dict(type='arm', x=0.8, y=0.4, s=0.85, thick=1, tool='thorn', kf={'poke': [(F(5, 0.6), 0), (F(5, 0.85), 1)]}),
               dict(type='mosquito', x=0.3, y=0.26, s=0.32, facing=1, kf={'land': [(F(5, 0.3), 0), (F(5, 0.4), 1)], 'bend': [(F(5, 0.4), 0), (F(5, 0.5), 1)]}, sound='ding', at=F(5, 0.25)),
               YOU(hide=True, x=0.5, y=0.995, s=0.24, pose=[(S(5), 'hips'), (F(5, 0.85), 'cheer')], expr=[(S(5), 'smug'), (F(5, 0.85), 'grin')])],
        '#8ecae6', transition='whip')
    # 6 then you try to stand up: you strain, rise a little, sink back (puff + red face)
    add(S(6), [*SKY(), YOU(hide=True, x=0.5, y=0.6, s=0.34, pose='up', expr=[(S(6), 'flat'), (F(6, 0.5), 'mad')],
                          ys=[(S(6), 0.6), (F(6, 0.45), 0.55), (F(6, 0.8), 0.6)], kf={'red': [(S(6), 0), (F(6, 0.6), 0.8)]}),
               dict(type='emoji', e='💦', x=0.68, y=0.2, size=0.08, at=F(6, 0.6), sound='boing'),
               dict(type='bathscale', x=0.5, y=0.6, s=0.45, instant=True, kf={'load': [(S(6), 0.2)]})],
        '#8ecae6', transition='cut', cam={'z': [(S(6), 1.0), (F(6, 1.0, 0.2), 1.08)]})
    # 7 your skin is already 10-15 % of your weight: normal you on a scale, a thin cross-section
    add(S(7), [dict(type='room', kind='lab', y=0.64), dict(type='bathscale', x=0.35, y=0.6, s=0.4, instant=True, kf={'load': [(S(7), 0), (F(7, 0.3), 0.35)]}),
               YOU(x=0.35, y=0.6, s=0.32, expr='happy', instant=True), P(t['pct'], x=0.74, y=0.2, size=0.11, box='#06d6a0', at=F(7, 0.35)),
               dict(type='skinlayers', x=0.5, y=0.88, s=0.5)], '#e9ecef', transition='slice')
    # 8 100x thicker? at least ten of you: the scale needle slams, cracks; ten little copies of you stack up below
    ten = []
    rows = [(4, 0.99), (3, 0.935), (2, 0.88), (1, 0.825)]; j = 0
    for n, yy in rows:
        for q in range(n):
            ten.append(YOU(x=0.5 + (q - (n - 1) / 2) * 0.11, y=yy, s=0.075, expr='wow', at=F(8, 0.3 + j * 0.05))); j += 1
    add(S(8), [dict(type='room', kind='lab', y=0.64), dict(type='bathscale', x=0.35, y=0.6, s=0.4, kf={'load': [(S(8), 0.35), (F(8, 0.35), 1)]}, sound='thud', at=F(8, 0.3)),
               YOU(hide=True, x=0.35, y=0.6, s=0.34, expr=[(S(8), 'flat'), (F(8, 0.35), 'wow')], kf={'red': [(F(8, 0.3), 0), (F(8, 0.6), 0.6)]}),
               P(t['ten'], x=0.5, y=0.08, size=0.08, box='#ff4d6d', at=F(8, 0.4)), *ten], '#e9ecef', transition='cut')
    # 9 MID: logo + subscribe button gag; a mosquito buzzes round the bell
    add(S(9), [dict(type='img', path=os.path.join(ROOT, 'assets', 'brand', 'logos', t['logo'] + '.png'), x=0.5, y=0.25, s=0.6, sticker=False, anim='bounce', sound='ding'),
               dict(type='subbutton', x=0.5, y=0.87, s=0.55, text=t['sub'], kf={'press': [(F(9, 0.5), 0), (F(9, 0.65), 1)], 'bell': [(F(9, 0.65), 0), (F(9, 0.85), 1)]}),
               dict(type='mosquito', x=0.2, y=0.5, s=0.16, xs=[(S(9), 0.15), (F(9, 1.0), 0.85)])],
        '#ffbe0b' if lang == 'en' else '#3a86ff', pattern='rays', sparkles=True, transition='zoom')
    # 10 and touch? about 1,000 nerve endings per square inch: a fingertip presses thin skin, signals race down the nerves
    add(S(10), [dict(type='skinlayers', x=0.5, y=0.36, s=0.85, kf={'touch': [(F(10, 0.15), 0), (F(10, 0.35), 1)]}),
                P(t['nerves'], x=0.5, y=0.06, size=0.075, box='#ffd166', at=F(10, 0.5)),
                YOU(x=0.5, y=0.995, s=0.24, expr=[(S(10), 'think'), (F(10, 0.4), 'happy')], pose='think')],
        '#370617', transition='zoom', cam={'z': [(S(10), 0.9), (F(10, 1.0, 0.2), 1.05)]})
    # 11 now they're buried under armour: the hide grows, the signals die; no warm sun, no soft blanket
    add(S(11), [*SKY(), dict(type='skinlayers', x=0.5, y=0.38, s=0.72, touch=1, kf={'thick': [(S(11), 0), (F(11, 0.3), 1)]}, sound='thud', at=S(11)),
                YOU(hide=True, x=0.5, y=0.995, s=0.24, expr=[(S(11), 'flat'), (F(11, 0.7), 'sad')], pose=[(S(11), 'down'), (F(11, 0.5), 'shrug')])],
        '#8ecae6', transition='cut')
    # 12 funny thing: the rhino, king of thick skin, is sensitive: it can sunburn, bugs bite it
    add(S(12), [*SKY(ground='#e9c46a'), dict(type='rhino', x=0.5, y=0.5, s=0.8, walk=1, bugs=True, instant=True, xs=[(S(12), 0.4), (F(12, 1.0), 0.5)]),
                dict(type='mosquito', x=0.75, y=0.3, s=0.16, facing=-1, at=F(12, 0.7), sound='ding')],
        '#8ecae6', transition='whip', cam={'x': [(S(12), 0.0), (F(12, 1.0), -0.04)]})
    # 13 that's why it rolls in mud: mud coat, slosh
    add(S(13), [*SKY(ground='#95d5b2'), dict(type='shape', shape='rect', x=0.5, y=0.69, w=0.98, h=0.045, r=0.022, color='#7f5539', instant=True),
                dict(type='rhino', x=0.5, y=0.5, s=0.8, instant=True, kf={'mud': [(S(13), 0), (F(13, 0.8), 1)], 'walk': [(S(13), 0.4), (F(13, 0.5), 0)]}, sound='slosh')],
        '#8ecae6', transition='cut', cam={'z': [(S(13), 1.0), (F(13, 1.0, 0.3), 1.1)]})
    # 14 next time someone tells you to grow a thicker skin... (loops into the hook: the hide starts growing again)
    add(S(14), [dict(type='skinlayers', x=0.5, y=0.33, s=0.8, kf={'thick': [(F(14, 0.6), 0), (F(14, 1.0, 0.3), 0.35)]}),
                FRIEND(x=0.68, y=0.995, s=0.24, pose='point', flip=True, expr='smug'), YOU(x=0.3, y=0.995, s=0.24, expr=[(S(14), 'think'), (F(14, 0.8), 'wow')])],
        '#1b263b', pattern='rays', transition='zoom', cam={'z': [(S(14), 1.0), (F(14, 1.0, 0.3), 1.08)]})
    mascots = {'you': {'shirt': '#06d6a0', 'hair': '#5a3825'}, 'friend': {'shirt': '#ff8fab', 'hair': '#e09f3e', 'style': 'long'}}
    return dict(format='short', mascots=mascots, music={'level': 0.1}, sting=False, tail=0.3, caption_y=0.70, scenes=sc)


if __name__ == '__main__':
    lang = sys.argv[1] if len(sys.argv) > 1 else 'en'
    json.dump(build(lang), open(f'videos/whatifskin_{lang}/scenes.json', 'w'), ensure_ascii=False, indent=0)
    print('ok', lang)
