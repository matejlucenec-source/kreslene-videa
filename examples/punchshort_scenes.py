"""New EN channel (owner, 2026-12-12: the 'What happens if...' look of his best Shorts, trending topics only), episode 1:
"One punch to the jaw can switch you off" (trend: Joshua vs Fury, Cardiff, 11 Dec 2026). Native 9:16 Short, EN only, no host.
Run after voice.py:  python3 examples/punchshort_scenes.py  -> videos/punchshort_en/scenes.json
Frame 0: a glove crashing into 'you' in the ring + ONE PUNCH. LIGHTS OUT. Loop: '...remember' -> frame 0 (tail copy of frame 0).
Sources: Walilko, Viano & Bir 2005 (Br J Sports Med 39:710; 3427 N average, higher for heavier classes);
Hanell & Rostami 2020 (Front Neurol 11:570566; knockouts typically from a hook to the side of the jaw, head rotation;
unconscious before a follow-up punch lands); boxing results 11 Dec 2026 (Joshua beat Fury by majority decision, 12 rounds).
Cartoon only: generic boxers, no likeness of real people, no blood or injuries. New props (props2.py): glove, ring, topskull."""
import json

def build():
    W_ = json.load(open('videos/punchshort_en/audio/vo.words.json', encoding='utf8'))
    span = {}
    for w in W_: a, b = span.get(w['sent'], (w['s'], w['e'])); span[w['sent']] = (min(a, w['s']), max(b, w['e']))
    def F(n, frac=0.0, plus=0.0): a, b = span[n]; return {'sent': n, 'plus': round((b - a) * frac + plus, 3)}
    S = lambda n, plus=0: {'sent': n, 'plus': plus}
    YOU = lambda **k: dict(type='mascot', who='you', talk=False, **{'x': 0.5, 'y': 0.6, 's': 0.3, **k})
    BOX = lambda who, **k: dict(type='mascot', who=who, talk=False, **{'x': 0.5, 'y': 0.6, 's': 0.28, **k})
    P = lambda text, x=0.5, y=0.17, size=0.075, **k: dict(type='punch', text=text, x=x, y=y, size=size, **{'box': '#ffffff', 'rot': -3, **k})
    RING = lambda **k: dict(type='ring', y=0.72, instant=True, **k)
    G = lambda **k: dict(type='glove', **{'x': 0.3, 'y': 0.4, 's': 0.4, **k})
    SK = lambda **k: dict(type='topskull', **{'x': 0.5, 'y': 0.38, 's': 0.52, 'deg': 75, **k})
    sc = []
    def add(at, items, bg, **k): sc.append(dict(**({'at': at} if at is not None else {}), bg=bg, pattern=k.pop('pattern', 'none'), sparkles=k.pop('sparkles', False), items=items, **k))
    # 0 HOOK: glove crashes into you mid-ring, impact star, big text
    add(None, [RING(), YOU(x=0.66, y=0.68, s=0.3, flip=True, pose='up', expr='wow', instant=True),
               G(x=0.1, y=0.42, s=0.4, instant=True, kf={'punch': [(None, 0.55), (F(0, 0.25), 1)], 'hit': [(F(0, 0.25), 0), (F(0, 0.35), 1), (F(0, 0.9), 0)]}, sound='thud'),
               P('ONE PUNCH. LIGHTS OUT.', y=0.2, size=0.058, box='#ffbe0b', instant=True)],
        '#10002b', shake_at=[F(0, 0.3)], punch_at=[(F(0, 0.3), 0.1)])
    # 1 Joshua and Fury traded punches for twelve rounds: two generic boxers trade gloves, round counter
    add(S(1), [RING(), BOX('red', x=0.28, y=0.62, pose='point', expr='mad'), BOX('blue', x=0.72, y=0.62, flip=True, pose='point', expr='angry'),
               G(x=0.34, y=0.44, s=0.18, kf={'punch': [(F(1, 0.2), 0), (F(1, 0.3), 1), (F(1, 0.45), 0), (F(1, 0.75), 0), (F(1, 0.85), 1)]}),
               G(x=0.66, y=0.42, s=0.18, facing=-1, color='#3a86ff', kf={'punch': [(F(1, 0.45), 0), (F(1, 0.55), 1), (F(1, 0.7), 0)]}),
               dict(type='counter', x=0.5, y=0.16, to=12, prefix='ROUND ', size=0.09, dur=1.6, at=F(1, 0.2), box='#ffffff', color='#1b1712')],
        '#10002b', transition='push_left', punch_at=[(F(1, 0.55), 0.06)])
    # 2 one study: Olympic boxers averaged 3,400 newtons: lab, glove hits a padded target, HUD badge types in
    add(S(2), [dict(type='room', kind='lab', instant=True), dict(type='crate', x=0.72, y=0.46, s=0.26, label='TARGET', instant=True),
               G(x=0.2, y=0.42, s=0.34, kf={'punch': [(F(2, 0.35), 0), (F(2, 0.5), 1)], 'hit': [(F(2, 0.5), 0), (F(2, 0.6), 1), (F(2, 1.0), 0)]}, sound='thud', at=F(2, 0.1)),
               dict(type='hud', x=0.5, y=0.17, value='3,400 N', label='AVERAGE PUNCH', at=F(2, 0.55), sound='ding')],
        '#e9ecef', transition='push_left', shake_at=[F(2, 0.52)])
    # 3 770 pounds of force: a 770 LB block drops with a thud, counter
    add(S(3), [RING(), dict(type='crate', x=0.5, y=0.5, s=0.36, label='770 LB', anim='drop', at=F(3, 0.35), sound='thud'),
               dict(type='counter', x=0.5, y=0.16, to=770, suffix=' LB', sep=',', size=0.1, dur=0.9, at=F(3, 0.1), box='#ffbe0b', color='#1b1712')],
        '#10002b', transition='cut', shake_at=[F(3, 0.42)], punch_at=[(F(3, 0.42), 0.1)])
    # 4 heavier boxers hit even harder: small glove, then a huge glove
    add(S(4), [dict(type='hills', y=0.62, color='#e9c46a', color2='#f4a261', instant=True),
               BOX('red', x=0.25, y=0.62, s=0.2, pose='up', expr='happy'), BOX('blue', x=0.7, y=0.66, s=0.38, flip=True, pose='hips', expr='smug', anim='drop', at=F(4, 0.3), sound='thud'),
               G(x=0.33, y=0.52, s=0.1, kf={'punch': [(F(4, 0.1), 0), (F(4, 0.25), 1)]}), G(x=0.5, y=0.44, s=0.26, facing=-1, color='#9d0208', kf={'punch': [(F(4, 0.5), 0), (F(4, 0.65), 0.4)], 'hit': [(F(4, 0.65), 0), (F(4, 0.75), 1)]}),
               dict(type='draw', kind='arrow', pts=[[0.86, 0.5], [0.86, 0.32]], at=F(4, 0.7), color='#ffbe0b')],
        '#ffe8cc', transition='push_up', shake_at=[F(4, 0.34)])
    # 5 TURN: but force isn't what switches you off -> you shrug, record scratch, the glove freezes
    add(S(5), [YOU(x=0.5, y=0.62, s=0.36, pose='shrug', expr='think'), G(x=0.2, y=0.3, s=0.26, punch=0.3),
               dict(type='emoji', e='❌', x=0.36, y=0.22, size=0.1, at=F(5, 0.35), sound='record_scratch')],
        '#3a0ca3', transition='flash', punch_at=[(F(5, 0.4), 0.1)], pattern='rays')
    # 6 your brain floats in fluid inside your skull: top view of the head, circle around the fluid
    add(S(6), [SK(), dict(type='draw', kind='circle', pts=[[0.5, 0.38], [0.36, 0.25]], at=F(6, 0.5), color='#4cc9f0')],
        '#0b2545', transition='iris', iris_at=[0.5, 0.4], cam={'z': [(S(6), 1.0), (F(6, 1.0, 0.3), 1.08)]})
    # 7 knockouts typically come from a hook to the side of the jaw: glove swings in from the side at the jaw
    add(S(7), [SK(), G(x=0.0, y=0.24, s=0.3, angle=-10, kf={'punch': [(F(7, 0.4), 0), (F(7, 0.7), 1)]}),
               P('HOOK TO THE JAW', y=0.8, size=0.06, box='#ff4d6d', color='#ffffff', at=F(7, 0.5))],
        '#0b2545', transition='cut')
    # 8 it whips your head sideways: the head snaps round, the brain still behind
    add(S(8), [SK(kf={'turn': [(F(8, 0.15), 0), (F(8, 0.45), 1)], 'lag': [(F(8, 0.15), 0), (F(8, 1.0), 0.25)]}),
               G(x=0.05, y=0.24, s=0.3, angle=-10, kf={'punch': [(S(8), 0.7), (F(8, 0.2), 1)], 'hit': [(F(8, 0.15), 0), (F(8, 0.3), 1), (F(8, 0.8), 0)]}, sound='thud')],
        '#0b2545', transition='cut', shake_at=[F(8, 0.2)], punch_at=[(F(8, 0.2), 0.12)])
    # 9 your skull turns, your brain lags behind and twists: slow-mo, strain glows red, push in
    add(S(9), [SK(s=0.6, turn=1, kf={'turn': [(S(9), 1)], 'lag': [(S(9), 0.25), (F(9, 1.0), 1.0)]}),
               dict(type='draw', kind='arrow', pts=[[0.84, 0.66], [0.66, 0.5]], at=F(9, 0.55), color='#ff4d6d')],
        '#0b2545', transition='cut', cam={'z': [(S(9), 1.0), (F(9, 1.0), 1.18)]})
    # 10 that twist is what switches you off: lights go out on you
    add(S(10), [RING(), YOU(x=0.5, y=0.62, s=0.36, pose='down', expr=[(S(10), 'wow'), (F(10, 0.5), 'flat')]),
                dict(type='emoji', e='💫', x=0.5, y=0.2, size=0.1, at=F(10, 0.5), sound='boing')],
        '#10002b', transition='flash', shake_at=[F(10, 0.5)])
    # 11 usually out before a second punch lands: you sink, the second glove arrives late and whiffs above
    add(S(11), [dict(type='smoke', x=0.5, y=0.86, s=0.2, color='#adb5bd', at=F(11, 0.55)), YOU(x=0.5, y=0.62, s=0.36, pose='down', expr='flat', ys=[(F(11, 0.1), 0.0), (F(11, 0.6), 0.3)]),
                G(x=0.08, y=0.42, s=0.32, kf={'punch': [(F(11, 0.45), 0), (F(11, 0.75), 1)]}, sound='whoosh', at=F(11, 0.4))],
        '#240046', transition='cut', pattern='rays')
    # 12 so next time a heavyweight swings, remember...: glove winds back in the ring, push in -> loops to frame 0
    add(S(12), [RING(), YOU(x=0.66, y=0.68, s=0.3, flip=True, pose='hips', expr='smug', instant=True),
                G(x=0.1, y=0.42, s=0.4, instant=True, kf={'punch': [(S(12), 0.0), (F(12, 1.0), 0.5)]})],
        '#10002b', transition='push_left', cam={'z': [(S(12), 1.0), (F(12, 1.0, 0.3), 1.06)]})
    f0 = [{k: v for k, v in it.items() if k != 'sound'} for it in sc[0]['items']]
    add(F(12, 1.0, 0.02), f0, '#10002b', transition='cut')
    mascots = {'you': {'shirt': '#06d6a0', 'hair': '#5a3825'}, 'red': {'shirt': '#e63946', 'hair': '#1b1712'}, 'blue': {'shirt': '#3a86ff', 'hair': '#3d2c1e'}}
    return dict(format='short', mascots=mascots, music={'level': 0.1}, sting=False, tail=0.3, caption_y=0.66, scenes=sc)

if __name__ == '__main__':
    json.dump(build(), open('videos/punchshort_en/scenes.json', 'w'), ensure_ascii=False, indent=0)
    print('ok')
