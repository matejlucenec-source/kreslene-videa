"""Príbehobox ep. 4: "What if a whale swallowed you?" / "Čo ak by ťa prehltla veľryba?" Native 9:16 Short, EN + SK.
First MIXED 2D + 3D episode (owner, 2026-12-06: style like his reference Shorts, see VIDEO_MAKER.md "Owner's style references"):
frame 0 is mid-action (a humpback lunges up at a panicking diver), hard cuts every 1.5-3 s with punch-ins and shakes, a sound on
every pop, HUD badges ('[ 50 TONS ] ONE GULP'), two 3D inserts rendered with blender3d.py (clips3d/whale_gulp, clips3d/whale_throat),
red word-highlight captions. Run after voice.py:  python3 examples/whatifwhale_scenes.py en|sk -> videos/whatifwhale_<lang>/scenes.json
Sources: National Geographic (Hobson, 2021: humpback throat ~fist-sized, stretches to ~15 in; mouth ~10 ft; only sperm whales could
swallow a human), Live Science (Turner, 2021: gulp >50,000 kg of water; Packard ~30 s at 45 ft), NPR (Treisman, 2021: 30-40 s, bruised,
no broken bones)."""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
T = {'en': dict(hook="YOU WON'T FIT", title='WHAT IF...? A WHALE SWALLOWED YOU', mouth=('10 FT', 'MOUTH'), gulp=('50+ TONS', 'ONE GULP'),
                throat=('15 IN', 'THROAT, MAX'), year=('2021', 'CAPE COD'), depth=('45 FT', 'DOWN'), only=('1 SPECIES', 'SPERM WHALE'), sub='SUBSCRIBE', logo='en'),
     'sk': dict(hook='NEZMESTÍŠ SA', title='ČO AK...? PREHLTNE ŤA VEĽRYBA', mouth=('3 M', 'TLAMA'), gulp=('50+ TON', 'JEDEN HLT'),
                throat=('38 CM', 'HRDLO, MAX'), year=('2021', 'USA'), depth=('14 M', 'HĹBKA'), only=('1 DRUH', 'VORVAŇ'), sub='ODBERAŤ', logo='sk')}


def build(lang='en'):
    t = T[lang]
    W_ = json.load(open(f'videos/whatifwhale_{lang}/audio/vo.words.json', encoding='utf8'))
    span = {}
    for w in W_: a, b = span.get(w['sent'], (w['s'], w['e'])); span[w['sent']] = (min(a, w['s']), max(b, w['e']))
    def F(n, frac=0.0, plus=0.0): a, b = span[n]; return {'sent': n, 'plus': round((b - a) * frac + plus, 3)}
    S = lambda n, plus=0: {'sent': n, 'plus': plus}
    def WD(n, i):
        ws = [w for w in W_ if w['sent'] == n]; return {'sent': n, 'plus': round(ws[i]['s'] - span[n][0], 3)}
    SEA = lambda **k: dict(type='underwater', instant=True, **k)
    P = lambda text, x=0.5, y=0.17, size=0.075, **k: dict(type='punch', text=text, x=x, y=y, size=size, **{'box': '#ffffff', 'rot': -3, **k})
    HUD = lambda vl, x=0.5, y=0.2, at=None, **k: dict(type='hud', value=vl[0], label=vl[1], x=x, y=y, size=0.062, at=at, sound='ding', **k)
    sc = []
    def add(at, items, bg='#03045e', **k): sc.append(dict(**({'at': at} if at is not None else {}), bg=bg, pattern=k.pop('pattern', 'none'), sparkles=k.pop('sparkles', False), items=items, transition=k.pop('transition', 'cut'), **k))

    # 0 HOOK (frame 0 mid-action): a humpback lunges up from the deep, jaws opening, at a panicking diver; big text; shake on 'fit'
    add(None, [SEA(surface=0.06), dict(type='diver', x=0.5, y=0.3, s=0.5, angle=-10, instant=True, kf={'panic': [(S(0), 1)]}, sound='thud'),
               dict(type='humpback', x=0.55, y=0.72, s=1.25, tilt=-62, instant=True, ys=[(S(0), 0.14), (F(0, 1.0), 0.0)], kf={'gulp': [(S(0), 0.25), (F(0, 0.6), 0.55)]}),
               P(t['hook'], y=0.15, size=0.09, box='#ff4d6d', color='#ffffff', instant=True)],
        punch_at=[(WD(0, -2), 0.12)], shake_at=[WD(0, -1)])
    # 1 a fish? gulp. gone.
    add(S(1), [SEA(), dict(type='humpback', x=0.38, y=0.52, s=1.1, instant=True, kf={'gulp': [(F(1, 0.3), 0), (F(1, 0.75), 0.8), (F(1, 1.0, 0.2), 1)]}),
               dict(type='fishschool', x=0.86, y=0.5, s=0.05, n=1, instant=True, to=[0.82, 0.5], kf={'suck': [(F(1, 0.45), 0), (F(1, 0.75), 1)]})],
        punch_at=[(F(1, 0.55), 0.08)], sound_at=[(F(1, 0.55), 'slosh')])
    # 2 a whole school of fish? gulp. gone.
    add(S(2), [SEA(), dict(type='fishschool', x=0.72, y=0.42, s=0.2, n=34, instant=True, color='#ffbe0b', to=[0.6, 0.55], kf={'suck': [(F(2, 0.55), 0), (F(2, 0.9), 1)]}),
               dict(type='humpback', x=0.25, y=0.6, s=1.15, tilt=-12, instant=True, kf={'gulp': [(F(2, 0.4), 0), (F(2, 0.8), 0.8), (F(2, 1.0, 0.2), 1)]})],
        punch_at=[(F(2, 0.65), 0.1)], sound_at=[(F(2, 0.65), 'slosh')])
    # 3 you? gulp... stuck: the diver is dragged to the jaws, then STOPS; record scratch, shake
    add(S(3), [SEA(), dict(type='humpback', x=0.3, y=0.58, s=1.2, instant=True, kf={'gulp': [(S(3), 0.2), (F(3, 0.4), 0.6)]}),
               dict(type='diver', x=0.85, y=0.5, s=0.32, facing=-1, instant=True, xs=[(F(3, 0.2), 0.95), (F(3, 0.55), 0.82)], kf={'panic': [(S(3), 0.3), (F(3, 0.5), 1)]}),
               dict(type='emoji', e='❗', x=0.82, y=0.3, size=0.09, at=F(3, 0.75), sound='record_scratch')],
        shake_at=[F(3, 0.72)], punch_at=[(F(3, 0.72), 0.14)])
    # 4 TITLE CARD: iris open on a humpback gliding past
    add(S(4), [SEA(surface=0.1), dict(type='humpback', x=0.5, y=0.6, s=0.9, xs=[(S(4), 0.35), (F(4, 1.0, 0.4), 0.62)], instant=True),
               P(t['title'], y=0.2, size=0.062, box='#ffbe0b', rot=-2, at=S(4))], transition='iris', iris_at=[0.5, 0.6])
    # 5 a humpback's mouth opens about 10 ft: camera pushes into the open mouth; HUD
    add(S(5), [SEA(), dict(type='humpback', x=0.4, y=0.5, s=1.5, instant=True, kf={'gulp': [(S(5), 0.0), (F(5, 0.4), 0.45)]}),
               HUD(t['mouth'], y=0.2, at=F(5, 0.3))],
        cam={'z': [(S(5), 1.0), (F(5, 1.0, 0.3), 1.25)], 'x': [(S(5), 0.0), (F(5, 1.0, 0.3), 0.12)]})
    # 6 one gulp: over 50 tons of water -> 3D: a cube of 50 m3 of sea water rises next to a car and a person
    add(S(6), [dict(type='clip', dir='clips3d/whale_gulp', instant=True, x=0.5, y=0.5, sound='slosh'), HUD(t['gulp'], y=0.2, at=F(6, 0.35))],
        transition='flash', punch_at=[(F(6, 0.6), 0.06)])
    # 7 but the throat? about the size of your fist: zoom on the throat, a circle draws round it, a small fist icon
    add(S(7), [SEA(), dict(type='humpback', x=0.3, y=0.45, s=1.6, instant=True, kf={'gulp': [(S(7), 0.45)]}),
               dict(type='draw', kind='circle', pts=[[0.6, 0.49], [0.1, 0.05]], at=F(7, 0.3), color='#ff4d6d'),
               dict(type='emoji', e='✊', x=0.78, y=0.3, size=0.12, at=F(7, 0.6), sound='boing')],
        cam={'z': [(S(7), 1.0), (F(7, 1.0, 0.3), 1.2)]})
    # 8 THE TURN: fully stretched ~15 in / 38 cm; shoulders don't fit -> 3D: a real-size diver head-first into the 38 cm ring, stops
    add(S(8), [dict(type='clip', dir='clips3d/whale_throat', instant=True, x=0.5, y=0.5), HUD(t['throat'], y=0.2, at=F(8, 0.2))],
        transition='flash', shake_at=[WD(8, -5)], punch_at=[(WD(8, -5), 0.1)])
    # 9 MID: logo + subscribe gag, a little humpback swims across
    add(S(9), [dict(type='img', path=os.path.join(ROOT, 'assets', 'brand', 'logos', t['logo'] + '.png'), x=0.5, y=0.28, s=0.58, sticker=False, anim='bounce', sound='ding'),
               dict(type='humpback', x=0.5, y=0.56, s=0.45, xs=[(S(9), -0.2), (F(9, 1.0, 0.3), 1.2)]),
               dict(type='subbutton', x=0.5, y=0.84, s=0.55, text=t['sub'], kf={'press': [(F(9, 0.45), 0), (F(9, 0.6), 1)], 'bell': [(F(9, 0.6), 0), (F(9, 0.85), 1)]})],
        bg='#ffbe0b' if lang == 'en' else '#3a86ff', pattern='rays', transition='zoom')
    # 10 this really happened, 2021: a lobster boat on the surface, the diver goes down
    add(S(10), [SEA(surface=0.3), dict(type='boat', x=0.45, y=0.28, s=0.6, instant=True),
                dict(type='diver', x=0.55, y=0.6, s=0.3, angle=70, instant=True, ys=[(S(10), -0.18), (F(10, 1.0, 0.3), 0.05)]), HUD(t['year'], y=0.12, at=F(10, 0.25))],
        transition='push_up')
    # 11 45 ft down... everything went dark: a huge jaw rises from below, then black
    add(S(11), [SEA(floor=0.88), dict(type='diver', x=0.5, y=0.3, s=0.32, instant=True, kf={'swim': [(S(11), 1)]}), HUD(t['depth'], y=0.12, at=F(11, 0.1)),
                dict(type='humpback', x=0.5, y=0.95, s=1.4, tilt=-75, instant=True, ys=[(S(11), 0.3), (F(11, 0.8), -0.25)], kf={'gulp': [(S(11), 0.3), (F(11, 0.7), 0.55)]}),
                dict(type='shape', shape='rect', x=0.5, y=0.5, w=1.2, h=1.2, color='#000000', at=WD(11, -1), anim='fade', sound='thud')],
        transition='push_up', punch_at=[(F(11, 0.6), 0.1)])
    # 12 about 30 s later the whale surfaced and spat him out: breach, the diver flies out in an arc, splash
    add(S(12), [SEA(surface=0.42, sky='#90e0ef'), dict(type='boat', x=0.8, y=0.4, s=0.4, instant=True),
                dict(type='humpback', x=0.45, y=0.5, s=1.0, tilt=-55, instant=True, ys=[(S(12), 0.25), (F(12, 0.5), -0.02)], kf={'gulp': [(F(12, 0.4), 0.2), (F(12, 0.6), 0.5)]}),
                dict(type='diver', x=0.55, y=0.25, s=0.24, spin=420, at=F(12, 0.55), xs=[(F(12, 0.55), 0.55), (F(12, 1.0, 0.3), 0.9)], ys=[(F(12, 0.55), 0.0), (F(12, 0.8), -0.12), (F(12, 1.0, 0.3), 0.12)], sound='boing')],
        bg='#90e0ef', transition='flash', shake_at=[F(12, 0.5)])
    # 13 he was bruised, but alive: the diver bobs on the surface next to the boat, waves; small bandage icon
    add(S(13), [SEA(surface=0.4, sky='#90e0ef'), dict(type='boat', x=0.62, y=0.38, s=0.5, instant=True),
                dict(type='diver', x=0.3, y=0.43, s=0.26, angle=-20, instant=True, kf={'swim': [(S(13), 0.4)]}),
                dict(type='emoji', e='🩹', x=0.3, y=0.3, size=0.08, at=F(13, 0.3), sound='pop')], bg='#90e0ef',
        cam={'z': [(S(13), 1.05), (F(13, 1.0, 0.3), 1.0)]})
    # 14 only one whale has a throat big enough: the sperm whale swims in, a circle draws round its head; HUD
    add(S(14), [SEA(deep='#000814'), dict(type='spermwhale', x=0.5, y=0.55, s=1.0, instant=True, xs=[(S(14), 0.3), (F(14, 1.0, 0.3), 0.55)], kf={'gulp': [(F(14, 0.6), 0), (F(14, 0.8), 0.6)]}),
                HUD(t['only'], y=0.2, at=F(14, 0.4)), dict(type='draw', kind='circle', pts=[[0.8, 0.55], [0.16, 0.08]], at=F(14, 0.7), color='#ff4d6d')],
        transition='push_left', punch_at=[(F(14, 0.75), 0.08)])
    # 15 next time you're diving... check which whale is coming (loops into the hook: the shadow of open jaws rises below you)
    add(S(15), [SEA(surface=0.06), dict(type='diver', x=0.5, y=0.3, s=0.45, angle=-10, instant=True, kf={'swim': [(S(15), 1)], 'panic': [(F(15, 0.7), 0), (F(15, 0.95), 1)]}),
                dict(type='humpback', x=0.55, y=0.95, s=1.25, tilt=-62, instant=True, ys=[(S(15), 0.3), (F(15, 1.0, 0.3), 0.14)], kf={'gulp': [(F(15, 0.5), 0), (F(15, 1.0, 0.3), 0.25)]})],
        transition='cut', cam={'z': [(S(15), 1.0), (F(15, 1.0, 0.3), 1.1)]})
    for s_ in sc:   # scene-level sounds -> an invisible item that only plays the sound
        for at, snd in s_.pop('sound_at', []): s_['items'].append(dict(type='text', text='', x=0.5, y=0.5, at=at, sound=snd, sfx=False))
    return dict(format='short', music={'level': 0.12}, sting=False, tail=0.3, caption_y=0.7, caption_color='#ff4d6d', scenes=sc)


if __name__ == '__main__':
    lang = sys.argv[1] if len(sys.argv) > 1 else 'en'
    json.dump(build(lang), open(f'videos/whatifwhale_{lang}/scenes.json', 'w'), ensure_ascii=False, indent=0)
    print('ok', lang)
