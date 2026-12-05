"""Native vertical Short (1080x1920), its own script: 'Your belly growls even when you're full.' Both languages:
python3 examples/growlshort_scenes.py en|sk -> videos/growlshort_<lang>/scenes.json.
Frame 0: the x-ray belly full of food, still squeezing and rumbling, growl at 0.0 s, one big text. The last line ('...And here's the
twist:') leads straight back into the first. Captions in the middle (y 0.53): pictures in the top band, Nori in the bottom band.
Props: gut, waterbottle, broom, balloon, sandwich (props.py); emoji only as accents."""
import json, sys

TR = {'FULL. STILL GROWLING.': 'NAJEDENÝ? KRUČÍ!', '12 / MIN': '12 ZA MINÚTU', 'SMALL INTESTINE': 'TENKÉ ČREVO'}

def build(lang='en'):
    tr = (lambda s: s) if lang == 'en' else (lambda s: TR.get(s, s)); shirt = '#1fd5ff' if lang == 'en' else '#ffbe0b'
    W_ = json.load(open(f'videos/growlshort_{lang}/audio/vo.words.json', encoding='utf8'))
    span = {}
    for w in W_: a, b = span.get(w['sent'], (w['s'], w['e'])); span[w['sent']] = (min(a, w['s']), max(b, w['e']))
    def F(n, frac=0.0, plus=0.0): a, b = span[n]; return {'sent': n, 'plus': round((b - a) * frac + plus, 3)}
    S = lambda n: {'sent': n}
    M = lambda **k: dict(type='mascot', **{'x': 0.5, 'y': 0.99, 's': 0.34, **k})
    P = lambda who, x, **k: dict(type='mascot', who=who, x=x, **{'y': 0.99, 's': 0.26, 'talk': False, **k})
    E = lambda e, x, y, s, **k: dict(type='emoji', e=e, x=x, y=y, s=s, **k)
    PU = lambda text, y=0.045, size=0.075, **k: dict(type='punch', text=tr(text), x=0.5, y=y, size=size, **{'box': '#ffbe0b', 'rot': -3, **k})
    GUT = lambda **k: dict(type='gut', **{'x': 0.5, 'y': 0.25, 's': 0.62, **k})
    LAB = lambda: [dict(type='room', kind='lab', y=0.46)]
    LIB = lambda: [dict(type='room', kind='library', y=0.46, sign_text='QUIET' if lang == 'en' else 'TICHO')]
    sc = []
    def add(at, items, bg, **k): sc.append(dict(**({'at': at} if at is not None else {}), bg=bg, pattern=k.pop('pattern', 'none'), sparkles=k.pop('sparkles', False), items=items, **k))
    X = 'cut'
    # 0 hook on frame 0
    add(None, [GUT(food=1, squeeze=1, rumble=1, gas=0.6, instant=True, sound='growl'), PU('FULL. STILL GROWLING.', instant=True),
               dict(type='sandwich', x=0.82, y=0.42, s=0.16, unwrap=1, instant=True), M(pose='up', expr='wow', instant=True)], '#3a0ca3', zoom=0.05)
    add(F(0, 0.6), [GUT(food=1, squeeze=1, rumble=0.3), dict(type='waves', x=0.5, y=0.3, s=0.3, dir=0, arc=360, n=2, color='#adb5bd'), M(pose='point', look=-1, expr='smug')],
        '#3a0ca3', transition=X, cam={'z': [(F(0, 0.6), 1.0), (F(0, 1.0), 1.2)]})
    # 1 the pipe squeezes, 12 a minute
    add(S(1), [GUT(squeeze=1, hl='pipe'), M(pose='present', expr='happy')], '#264653', transition='zoom')
    add(F(1, 0.55), [GUT(squeeze=1, hl='small'), PU('12 / MIN', y=0.47, size=0.06, box='#ff006e', color='#ffffff'), M(pose='point', look=-1, expr='wow')], '#264653', transition=X,
        cam={'z': [(F(1, 0.55), 1.0), (F(1, 1.0), 1.3)], 'y': [(F(1, 0.55), 0.0), (F(1, 1.0), 0.03)]})
    # 2 gas and liquid gurgle: the clown balloon
    add(S(2), [dict(type='beam', x=0.08, y=0.5, len=0.9, angle=-65, spread=9, color='#fff3b0', body='#495057'),
               dict(type='balloon', x=0.5, y=0.25, s=0.9, fill=0.5, squeeze=1, angle=-6, sleeve=shirt, sound='slosh'), M(pose='cheer', expr='grin')], '#240046', sparkles=True, transition='whip')
    # 3 after a meal the food muffles it
    add(S(3), [GUT(food=1, squeeze=1), dict(type='sandwich', x=0.18, y=0.08, s=0.14, unwrap=1), E('🛏️', 0.82, 0.1, 0.1, at=F(3, 0.6), sound='pop'), M(pose='hips', expr='happy')],
        '#2a9d8f', transition=X)
    # 4 two bottles
    add(S(4), [*LAB(), dict(type='waterbottle', x=0.3, y=0.28, s=0.46, fill=1, kf={'shake': [(S(4), 0), (F(4, 0.1), 1), (F(4, 0.45), 0)]}),
               dict(type='waterbottle', x=0.7, y=0.28, s=0.46, fill=0.25, label='#ff006e', kf={'shake': [(F(4, 0.5), 0), (F(4, 0.6), 1)]}, at=F(4, 0.45), sound='slosh'),
               M(pose=[(S(4), 'think'), (F(4, 0.6), 'cheer')], expr=[(S(4), 'think'), (F(4, 0.6), 'wow')])], '#e0fbfc', transition='whip')
    # 5 after lunch / before dinner
    add(S(5), [GUT(x=0.27, s=0.48, food=1, squeeze=1), GUT(x=0.73, s=0.48, squeeze=1, gas=1, rumble=1, at=F(5, 0.5), sound='growl'), M(pose='shrug', expr='smug')], '#264653', transition='zoom')
    # 6 the cleaning wave, about two hours later
    add(S(6), [GUT(sweep=1), E('⏰', 0.85, 0.06, 0.09, at=F(6, 0.1), wobble=12, wobble_hz=4, sound='ding'), P('sweeper1', 0.82, pose='scoop', expr='grin', at=F(6, 0.5), anim='slide')],
        '#023e8a', transition='whip')
    # 7 every sweep echoes in the empty pipe
    add(S(7), [*LIB(), dict(type='broom', x=0.5, y=0.38, s=0.6, sweep=1, sound='whoosh'), M(pose='up', expr='wow')], '#e9d8a6', transition=X)
    add(F(7, 0.6), [GUT(sweep=1, rumble=1, sound='growl'), M(pose='up', expr='wow')], '#023e8a', transition=X)
    # 8 small intestine just as often
    add(S(8), [GUT(squeeze=1, gas=1, hl='small', rumble=0.8), PU('SMALL INTESTINE', y=0.47, size=0.055, box='#ffb3c6'), M(pose='point', look=-1, expr='smug')], '#3a0ca3', transition='zoom',
        cam={'z': [(S(8), 1.0), (F(8, 0.6), 1.35)], 'y': [(S(8), 0.0), (F(8, 0.6), 0.08)]})
    # 9 the quiet room, blame the empty pipe ... and here's the twist: (loops to 0)
    add(S(9), [*LIB(), P('librarian', 0.3, pose='nono', expr='angry'), GUT(x=0.62, y=0.24, s=0.42, squeeze=1, rumble=1, sound='growl'),
               M(x=0.72, pose='shrug', expr='grin')], '#e9d8a6', transition='whip', cam={'z': [(F(9, 0.7), 1.0), (F(9, 1.0), 1.2)]})
    mascots = {'host': {'shirt': shirt, 'hair': '#2b1a12'}, 'librarian': {'shirt': '#6a4c93', 'hair': '#adb5bd', 'glasses': True},
               'sweeper1': {'shirt': '#fb8500', 'hat': 'cap', 'cap': '#fb8500', 'vest': '#ffd60a'}}
    return dict(format='short', mascots=mascots, music={'level': 0.08}, tail=0.3, scenes=sc)

if __name__ == '__main__':
    lang = sys.argv[1] if len(sys.argv) > 1 else 'en'
    json.dump(build(lang), open(f'videos/growlshort_{lang}/scenes.json', 'w'), ensure_ascii=False, indent=0)
    print('ok', lang)
