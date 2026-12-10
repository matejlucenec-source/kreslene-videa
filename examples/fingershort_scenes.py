"""Native vertical Short: 'One of your fingers can't fully move on its own' (EN + SK): python3 examples/fingershort_scenes.py en|sk
Frame 0: the hand on the table, middle finger folded, the ring finger straining, big text. Loops: '...and that's why' -> line 0.
Pictures in the top band (y < 0.47), captions in the middle, Nori in the bottom band. Props: hand, ropes, piano (props.py)."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WOOD, NAVY = '#c08552', '#14213d'
TR = {'TRY IT NOW': 'SKÚS TO TERAZ', 'LOCKED': 'ZAMKNUTÝ', '1884': '1884', 'FOLLOW': 'SLEDUJ'}

def build(lang='en'):
    tr = (lambda s: s) if lang == 'en' else (lambda s: TR.get(s, s)); shirt = '#1fd5ff' if lang == 'en' else '#ffbe0b'
    W_ = json.load(open(f'videos/fingershort_{lang}/audio/vo.words.json', encoding='utf8'))
    span = {}
    for w in W_: a, b = span.get(w['sent'], (w['s'], w['e'])); span[w['sent']] = (min(a, w['s']), max(b, w['e']))
    def F(n, frac=0.0, plus=0.0): a, b = span[n]; return {'sent': n, 'plus': round((b - a) * frac + plus, 3)}
    S = lambda n: {'sent': n}
    M = lambda **k: dict(type='mascot', **{'x': 0.5, 'y': 0.99, 's': 0.34, **k})
    E = lambda e, x, y, s, **k: dict(type='emoji', e=e, x=x, y=y, s=s, **k)
    PU = lambda text, y=0.075, size=0.075, **k: dict(type='punch', text=tr(text), x=0.5, y=y, size=size, **{'box': '#ffbe0b', 'rot': -3, **k})
    HAND = lambda **k: dict(type='hand', **{'x': 0.5, 'y': 0.24, 's': 0.55, 'forearm': False, **k})
    sc = []
    def add(at, items, bg, **k):   # every scene gets a slow camera push unless it has its own move
        n = at['sent'] if at else 0
        cam = k.pop('cam', None) or {'z': [(S(n), 1.0), (F(n, 1.0), 1.08)]}
        sc.append(dict(**({'at': at} if at is not None else {}), bg=bg, pattern=k.pop('pattern', 'none'), sparkles=k.pop('sparkles', False), items=items, cam=cam, **k))
    X = 'cut'
    add(None, [HAND(fold_m=1, strain=1, instant=True, sound='record_scratch'), PU('LOCKED', instant=True, box='#e63946', color='#ffffff'), M(pose='up', expr='wow', instant=True)], WOOD, zoom=0.05)
    add(S(1), [dict(type='desk', x=0.5, y=0.33, s=0.7), HAND(), PU('TRY IT NOW', size=0.06), M(pose='point', look=-1, expr='grin')], WOOD, transition='whip')
    add(S(2), [HAND(kf={'fold_m': [(F(2, 0.2), 0), (F(2, 0.7), 1)]}), dict(type='waves', x=0.5, y=0.06, s=0.1, dir=-90, arc=120, n=3, color='#ffbe0b', at=F(2, 0.6)), M(pose='present', expr='happy')], WOOD, transition=X)
    add(S(3), [HAND(fold_m=1, kf={'strain': [(F(3, 0.4), 0), (F(3, 0.8), 1)]}), dict(type='steamburst', x=0.78, y=0.1, s=0.12, at=F(3, 0.8), sound='steam'), M(pose='point', look=-1, expr='smug')], WOOD, transition=X)
    add(S(4), [HAND(fold_m=1, strain=1), M(pose='hips', expr='smug'), dict(type='phone', x=0.84, y=0.12, s=0.2, mode='rec', at=F(4, 1.0, 0.1), sound='tick')], WOOD, transition=X,
        cam={'z': [(F(4, 1.0), 1.0), (F(4, 1.0, 2.5), 1.15)]})
    add(S(5), [HAND(fold_m=1, strain=1, kf={'lift_i': [(F(5, 0.5), 0), (F(5, 0.8), 1)]}), dict(type='halo', x=0.22, y=0.1, s=0.08, at=F(5, 0.8), sound='choir'), M(pose='up', expr='wow', sound='boing')], WOOD, transition='zoom')
    add(S(6), [dict(type='beam', x=0.5, y=-0.02, len=0.5, angle=90, spread=14, color='#fff3b0'), HAND(xray=1, hl='extra', pull=1), M(pose='point', look=-1, expr='happy')], NAVY, transition='whip')
    add(S(7), [HAND(xray=1, hl='shared'), dict(type='scroll', x=0.82, y=0.1, s=0.16, at=F(7, 0.3)), M(pose='shrug', expr='sad')], NAVY, transition=X)
    add(S(8), [dict(type='img', path=os.path.join(ROOT, 'assets', 'brand', 'logos', lang + '.png'), x=0.5, y=0.2, s=0.6, sticker=False, anim='bounce', sound='ding'),
               dict(type='subbutton', x=0.5, y=0.42, s=0.55, text='SUBSCRIBE' if lang == 'en' else 'ODBERAŤ', kf={'press': [(F(8, 0.5), 0), (F(8, 0.65), 1)], 'bell': [(F(8, 0.65), 0), (F(8, 0.9), 1)]}),
               M(pose='cheer', expr='grin')], '#e63946', pattern='rays', transition='zoom')
    add(S(9), [HAND(xray=1, hl='bridges'), M(pose='point', look=-1, expr='wow')], NAVY, transition='whip', cam={'z': [(S(9), 1.0), (F(9, 1.0), 1.4)], 'y': [(S(9), 0.0), (F(9, 1.0), -0.04)]})
    add(S(10), [dict(type='ropes', x=0.5, y=0.24, s=0.7, labels=['M', 'R', 'P'] if lang == 'en' else ['P', 'Pr', 'M'], kf={'pull': [(F(10, 0.2), 0), (F(10, 0.6), 1)]}), M(pose='present', expr='happy')], '#e9d8a6', transition=X)
    add(S(11), [dict(type='piano', x=0.5, y=0.3, s=0.85, play=1), PU('1884', size=0.07, box='#e9d8a6'), M(pose='up', expr='wow')], '#3d405b', transition='zoom')
    add(S(12), [M(pose='nono', expr='angry', sound='record_scratch'), dict(type='steamburst', x=0.5, y=0.62, s=0.12, sound='steam'), E('🚫', 0.5, 0.22, 0.14)], '#9d0208', pattern='rays', transition=X)
    add(S(13), [dict(type='desk', x=0.5, y=0.33, s=0.7), HAND(fold_m=1, strain=1, xray=1, hl='bridges'), M(pose='hips', expr='smug')], NAVY, transition='whip')
    mascots = {'host': {'shirt': shirt, 'hair': '#2b1a12'}}
    return dict(format='short', mascots=mascots, music={'level': 0.08}, tail=0.3, scenes=sc)

if __name__ == '__main__':
    lang = sys.argv[1] if len(sys.argv) > 1 else 'en'
    json.dump(build(lang), open(f'videos/fingershort_{lang}/scenes.json', 'w'), ensure_ascii=False, indent=0)
    print('ok', lang)
