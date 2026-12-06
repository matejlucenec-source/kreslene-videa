"""Príbehobox ep. 3: "What if you opened a plane door in flight?" / "Čo ak otvoríš dvere lietadla počas letu?" Native 9:16 Short, EN + SK.
First video of video maker v2 (VIDEO_MAKER.md): word-anchored punch-ins, shakes on the turn, motivated push/iris/flash transitions,
self-drawing arrows and circles, paper grain, new props (props2.py: airliner, cabin, plugdoor, elephant, altimeter, pressbox, fridge).
Run after voice.py:  python3 examples/whatifdoor_scenes.py en|sk  -> videos/whatifdoor_<lang>/scenes.json
No host (owner, 2026-12-05). People only where the story needs them: 'you' (teal), a crew member (navy, cap + tie), passengers.
Cold open: the key word "pull" gets the same tug sound each time (car door opens, fridge opens, the plane door does NOT).
Loop: the last line ("next time you sit by that door...") cuts back to the hook (the airliner with the glowing door).
Sources: Live Science (Geggel, 2017: >23,700 lb / 10,700 kg to open a 767 door at cruise, 'nearly two African elephants',
plug door, below 8,000 ft pressure matches outside, pull in-turn-push out, a crowd of passengers subdued a man);
14 CFR 25.841 (cabin altitude max 8,000 ft); CBS Boston 2023 (>24,000 lb at 36,000 ft)."""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
T = {'en': dict(hook="THIS DOOR WON'T OPEN", title='WHAT IF...? PLANE DOOR, MID-FLIGHT', big='23,700 LB', alt='8,000 FT', sub='SUBSCRIBE', logo='en'),
     'sk': dict(hook='TIETO DVERE SA NEOTVORIA', title='ČO AK...? DVERE POČAS LETU', big='10 700 KG', alt='2 400 M', sub='ODBERAŤ', logo='sk')}


def build(lang='en'):
    t = T[lang]
    W_ = json.load(open(f'videos/whatifdoor_{lang}/audio/vo.words.json', encoding='utf8'))
    span = {}
    for w in W_: a, b = span.get(w['sent'], (w['s'], w['e'])); span[w['sent']] = (min(a, w['s']), max(b, w['e']))
    def F(n, frac=0.0, plus=0.0): a, b = span[n]; return {'sent': n, 'plus': round((b - a) * frac + plus, 3)}
    S = lambda n, plus=0: {'sent': n, 'plus': plus}
    def WD(n, i):   # the i-th word of sentence n (negative = from the end)
        ws = [w for w in W_ if w['sent'] == n]; return {'sent': n, 'plus': round(ws[i]['s'] - span[n][0], 3)}
    nw = lambda n: sum(1 for w in W_ if w['sent'] == n)
    YOU = lambda **k: dict(type='mascot', who='you', talk=False, **{'x': 0.5, 'y': 0.6, 's': 0.3, **k})
    CREW = lambda **k: dict(type='mascot', who='crew', talk=False, spec={'hat': 'cap', 'tie': '#e63946'}, **{'x': 0.5, 'y': 0.6, 's': 0.3, **k})
    P = lambda text, x=0.5, y=0.16, size=0.075, **k: dict(type='punch', text=text, x=x, y=y, size=size, **{'box': '#ffffff', 'rot': -3, **k})
    SKY = lambda **k: [dict(type='sky', anim='fade', float=False, sfx=False, horizon=0.86, sun_x=0.82, sun_y=0.12, ground='#95d5b2', **k)]
    sc = []
    def add(at, items, bg, **k): sc.append(dict(**({'at': at} if at is not None else {}), bg=bg, pattern=k.pop('pattern', 'none'), sparkles=k.pop('sparkles', False), items=items, **k))

    # 0 HOOK, frame 0: the airliner high above the clouds, its door glowing; a red circle draws itself round the door; big text
    add(None, [*SKY(top='#023e8a', bottom='#90e0ef', instant=True), dict(type='cloud', x=0.25, y=0.8, s=0.5, instant=True), dict(type='cloud', x=0.8, y=0.86, s=0.45, instant=True),
               dict(type='airliner', x=0.48, y=0.45, s=1.05, instant=True, sound='thud', kf={'trail': [(S(0), 0.6), (F(0, 1.0), 1)], 'door': [(S(0), 1)]}),
               dict(type='draw', kind='circle', pts=[[0.86, 0.43], [0.09, 0.07]], at=F(0, 0.25), dur=0.5, color='#ff4d6d'),
               P(t['hook'], y=0.16, size=0.072, box='#ffbe0b', instant=True)],
        '#023e8a', punch_at=[(WD(0, -2), 0.1)], cam={'x': [(S(0), 0.0), (F(0, 1.0), 0.06)]})
    # 1 car door? pull: it opens (tug sound + door swings)
    add(S(1), [*SKY(), dict(type='road', y=0.8, speed=0, instant=True), dict(type='car', x=0.46, y=0.66, s=0.78, instant=True, kf={'door': [(F(1, 0.35), 0), (F(1, 0.6), 1)]}),
               YOU(x=0.86, y=0.62, s=0.28, flip=True, pose=[(S(1), 'down'), (F(1, 0.3), 'point')], expr=[(S(1), 'happy'), (F(1, 0.6), 'grin')], at=S(1), sound='car_door')],
        '#8ecae6', transition='push_left', punch_at=[(F(1, 0.55), 0.08)])
    # 2 fridge door? pull: it opens, light + cold mist
    add(S(2), [dict(type='room', kind='room', y=0.7, wall='#ffe8cc', instant=True), dict(type='fridge', x=0.42, y=0.5, s=0.62, instant=True, kf={'open': [(F(2, 0.35), 0), (F(2, 0.65), 1)]}, sound='car_door', at=F(2, 0.3)),
               YOU(x=0.76, y=0.62, s=0.3, flip=True, pose=[(S(2), 'down'), (F(2, 0.3), 'point')], expr=[(S(2), 'happy'), (F(2, 0.65), 'grin')])],
        '#ffe8cc', transition='push_left', punch_at=[(F(2, 0.6), 0.08)])
    # 3 a plane door way up high? pull... nothing: cabin door cross-section, a hand tugs, record scratch
    add(S(3), [dict(type='plugdoor', x=0.55, y=0.46, s=0.62, instant=True, kf={'pull': [(F(3, 0.25), 0), (F(3, 0.45), 1)]}, sound='car_door', at=F(3, 0.3)),
               dict(type='altimeter', x=0.78, y=0.86, s=0.3, instant=True, alt=0.9)],
        '#ffe8cc', transition='push_left', shake_at=[F(3, 0.8)], punch_at=[(F(3, 0.8), 0.12)])
    sc[-1]['items'].append(dict(type='emoji', e='❌', x=0.25, y=0.2, size=0.1, at=F(3, 0.8), sound='record_scratch'))
    # 4 TITLE CARD (iris from the door): what if you opened a plane door in flight?
    add(S(4), [*SKY(top='#03045e', bottom='#48cae4'), dict(type='airliner', x=0.5, y=0.55, s=0.95, kf={'trail': [(S(4), 1)], 'door': [(S(4), 1)]}, xs=[(S(4), 0.42), (F(4, 1.0, 0.4), 0.58)]),
               P(t['title'], y=0.17, size=0.064, box='#ffbe0b', rot=-2, at=S(4))],
        '#03045e', transition='iris', iris_at=[0.55, 0.46], sparkles=True)
    # 5 in movies it bursts open, bags fly: the cabin shakes, suitcases tumble through the air (comic, nobody hurt)
    bags = [dict(type='crate', x=0.3 + j * 0.2, y=0.4, s=0.2, label='', spin=200 + j * 90, at=F(5, 0.45 + j * 0.08),
                 xs=[(F(5, 0.45), 0.3 + j * 0.2), (F(5, 1.0, 0.3), 0.9 + j * 0.1)], ys=[(F(5, 0.45), 0.0), (F(5, 1.0, 0.3), -0.25 + j * 0.05)]) for j in range(3)]
    add(S(5), [dict(type='cabin', instant=True, kf={'shake': [(S(5), 0.3), (F(5, 0.4), 1)], 'dim': [(S(5), 0.0), (F(5, 0.4), 0.5)]}), *bags],
        '#e9e3d6', transition='flash', shake_at=[F(5, 0.4)], music_fx='dramatic')
    sc[-1]['items'].append(dict(type='emoji', e='🎬', x=0.2, y=0.2, size=0.09, at=S(5)))
    # 6 real life: cabin air is squeezed like a balloon -> pressbox packed with air dots, arrows push outward
    add(S(6), [dict(type='pressbox', x=0.5, y=0.45, s=0.86, instant=True, kf={'squeeze': [(S(6), 0), (F(6, 0.8), 1)]}),
               dict(type='draw', kind='arrow', pts=[[0.2, 0.75], [0.36, 0.52]], at=F(6, 0.5), color='#ffbe0b')],
        '#0b2545', transition='zoom', cam={'z': [(S(6), 1.0), (F(6, 1.0, 0.3), 1.12)]})
    # 7 outside the air is thin, so cabin air pushes out: altimeter needle high, pressbox arrows grow
    add(S(7), [dict(type='pressbox', x=0.5, y=0.38, s=0.8, instant=True, squeeze=1, kf={'squeeze': [(S(7), 0.6), (F(7, 0.9), 1)]}),
               dict(type='altimeter', x=0.5, y=0.78, s=0.34, kf={'alt': [(S(7), 0.3), (F(7, 0.6), 0.9)]}, at=S(7))],
        '#0b2545', transition='cut', punch_at=[(F(7, 0.75), 0.08)], cam={'y': [(S(7), 0.0), (F(7, 1.0), 0.04)]})
    # 8 the door is a plug, wider inside than outside: cross-section; arrow draws to the wide inner edge
    add(S(8), [dict(type='plugdoor', x=0.5, y=0.46, s=0.62, instant=True),
               dict(type='draw', kind='arrow', pts=[[0.2, 0.18], [0.44, 0.27]], at=F(8, 0.45), color='#ffbe0b'),
               dict(type='draw', kind='arrow', pts=[[0.82, 0.78], [0.56, 0.68]], at=F(8, 0.75), color='#8ecae6')],
        '#ffe8cc', transition='push_up', cam={'z': [(S(8), 1.0), (F(8, 1.0, 0.3), 1.1)]})
    # 9 air presses it into its frame: pressure arrows slam the door into the stops
    add(S(9), [dict(type='plugdoor', x=0.5, y=0.46, s=0.62, instant=True, kf={'push': [(S(9), 0), (F(9, 0.4), 1)]})],
        '#ffe8cc', transition='cut', shake_at=[F(9, 0.45)], punch_at=[(F(9, 0.45), 0.1)])
    # 10 THE TURN / climax: hold the 'before' (one elephant), then the number crashes in, a second elephant drops in, flash
    add(S(10), [dict(type='hills', y=0.78, color='#e9c46a', color2='#f4a261', instant=True),
                dict(type='elephant', x=0.3, y=0.6, s=0.42, instant=True, kf={'walk': [(S(10), 1), (F(10, 0.3), 0)], 'trunk': [(F(10, 0.6), 0), (F(10, 0.75), 1)]}, xs=[(S(10), 0.15), (F(10, 0.3), 0.3)]),
                dict(type='elephant', x=0.72, y=0.6, s=0.42, facing=-1, anim='drop', at=WD(10, -4), sound='thud'),
                dict(type='counter', x=0.5, y=0.2, to=23700 if lang == 'en' else 10700, sep=',' if lang == 'en' else ' ', suffix=' LB' if lang == 'en' else ' KG', size=0.12, dur=1.1, at=F(10, 0.15), box='#ffbe0b', color='#1b1712'),
                dict(type='draw', kind='underline', pts=[[0.2, 0.26], [0.8, 0.26]], at=F(10, 0.55), color='#ff4d6d')],
        '#8ecae6', transition='flash', shake_at=[WD(10, -4)], punch_at=[(WD(10, -4), 0.14)])
    # 11 MID: logo + subscribe gag, a tiny airliner crosses behind
    add(S(11), [dict(type='img', path=os.path.join(ROOT, 'assets', 'brand', 'logos', t['logo'] + '.png'), x=0.5, y=0.28, s=0.58, sticker=False, anim='bounce', sound='ding'),
                dict(type='airliner', x=0.5, y=0.55, s=0.4, kf={'trail': [(S(11), 1)]}, xs=[(S(11), -0.2), (F(11, 1.0, 0.3), 1.2)]),
                dict(type='subbutton', x=0.5, y=0.84, s=0.55, text=t['sub'], kf={'press': [(F(11, 0.45), 0), (F(11, 0.6), 1)], 'bell': [(F(11, 0.6), 0), (F(11, 0.85), 1)]})],
        '#ffbe0b' if lang == 'en' else '#3a86ff', pattern='rays', sparkles=True, transition='zoom')
    # 12 when does it open? down low: the airliner descends over hills, altimeter unwinds
    add(S(12), [*SKY(), dict(type='hills', y=0.8, instant=True), dict(type='airliner', x=0.5, y=0.3, s=0.8, tilt=6, instant=True, ys=[(S(12), 0.0), (F(12, 1.0, 0.3), 0.25)]),
                dict(type='altimeter', x=0.82, y=0.16, s=0.26, instant=True, kf={'alt': [(S(12), 0.9), (F(12, 1.0, 0.3), 0.2)]})],
        '#8ecae6', transition='push_down')
    # 13 below 8,000 ft the pressures match: the air dots spread out evenly, the pressure arrows fade; big altitude tag
    add(S(13), [dict(type='plugdoor', x=0.5, y=0.48, s=0.62, instant=True, kf={'push': [(S(13), 1), (F(13, 0.6), 0)], 'equal': [(F(13, 0.4), 0), (F(13, 0.7), 1)]}),
                P(t['alt'], y=0.16, size=0.085, box='#06d6a0', at=F(13, 0.2))],
        '#ffe8cc', transition='cut', punch_at=[(F(13, 0.75), 0.08)])
    # 14 on the ground the crew pulls it in, turns it, pushes it out: the door does exactly that; crew member works the handle
    add(S(14), [dict(type='plugdoor', x=0.6, y=0.46, s=0.56, instant=True, equal=1, kf={'open': [(F(14, 0.25), 0), (F(14, 1.0), 1)]}),
                CREW(x=0.2, y=0.88, s=0.3, pose=[(S(14), 'point'), (F(14, 0.6), 'present')], expr='happy')],
        '#ffe8cc', transition='cut', cam={'x': [(S(14), 0.0), (F(14, 1.0), 0.05)]})
    # 15 one man tried anyway; passengers had to stop him (calm, no violence: they step in and hold his arms)
    add(S(15), [dict(type='cabin', instant=True),
                dict(type='mascot', who='man', talk=False, x=0.5, y=0.66, s=0.3, pose=[(S(15), 'point'), (F(15, 0.5), 'down')], expr=[(S(15), 'mad'), (F(15, 0.7), 'sad')]),
                dict(type='mascot', who='p1', talk=False, x=0.25, y=0.7, s=0.28, pose='present', expr='flat', xs=[(F(15, 0.35), 0.1), (F(15, 0.6), 0.32)]),
                dict(type='mascot', who='p2', talk=False, x=0.75, y=0.7, s=0.28, flip=True, pose='present', expr='flat', xs=[(F(15, 0.4), 0.9), (F(15, 0.65), 0.68)])],
        '#e9e3d6', transition='push_left')
    # 16 next time you sit by that door... you'll know why: you in the cabin, a circle draws round the door handle (loops to the hook)
    add(S(16), [dict(type='cabin', instant=True, kf={'dim': [(S(16), 0.3)]}),
                YOU(x=0.38, y=0.7, s=0.32, expr=[(S(16), 'think'), (F(16, 0.7), 'smug')], pose=[(S(16), 'think'), (F(16, 0.7), 'point')]),
                dict(type='shape', shape='rect', x=0.72, y=0.3, w=0.42, h=0.17, r=0.08, color='#8ecae6', instant=True),
                dict(type='airliner', x=0.72, y=0.3, s=0.36, kf={'door': [(F(16, 0.5), 1)], 'trail': [(S(16), 1)]}),
                dict(type='draw', kind='circle', pts=[[0.84, 0.29], [0.06, 0.05]], at=F(16, 0.6), color='#ff4d6d')],
        '#e9e3d6', transition='iris', iris_at=[0.5, 0.5], cam={'z': [(S(16), 1.0), (F(16, 1.0, 0.3), 1.12)]})
    for s_ in sc: s_.pop('music_fx', None)
    mascots = {'you': {'shirt': '#06d6a0', 'hair': '#5a3825'}, 'crew': {'shirt': '#1d3557', 'hair': '#2b2d42'},
               'man': {'shirt': '#e76f51', 'hair': '#3d2c1e'}, 'p1': {'shirt': '#8338ec', 'hair': '#e09f3e', 'style': 'long'}, 'p2': {'shirt': '#3a86ff', 'hair': '#1b1712'}}
    return dict(format='short', mascots=mascots, music={'level': 0.1}, sting=False, tail=0.3, caption_y=0.70, scenes=sc)


if __name__ == '__main__':
    lang = sys.argv[1] if len(sys.argv) > 1 else 'en'
    json.dump(build(lang), open(f'videos/whatifdoor_{lang}/scenes.json', 'w'), ensure_ascii=False, indent=0)
    print('ok', lang)
