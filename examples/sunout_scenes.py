"""Príbehobox: "What if the Sun went out?" / "Čo ak by Slnko zhaslo?" Native vertical Short (1080x1920), EN + SK. No Nori, no host
(owner, 2026-12-05): a narrator over drawn scenes of the situation itself.
Run from the repo root after voice.py:  python3 examples/sunout_scenes.py en|sk   -> videos/sunout_<lang>/scenes.json
Frame 0: the Sun turning black in space while its last light is still flying to a bright Earth, one big text, a thud at 0.0 s.
Line 10: channel logo + subscribe button (no character). The last line leads back into the first (loop).
Pictures live above (0.04-0.45) and below (0.6-1.0) the captions at 0.53.
New props (props.py): sunout, photons, stopwatch, icecream, thermo, icelid, plant, lamp, microbes.
Sources: Smithsonian NASM (light 8 min 20 s), Caltech / D. Stevenson (surface below freezing within days to a week, about -100 F in
a year), Popular Science 2013 (below 0 F within a week; plants die in weeks, big trees survive decades; ice insulates the ocean;
microbes in the crust survive), Live Science (the Moon goes dark too)."""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
T = {'en': dict(hook='THE SUN IS GONE', title='WHAT IF... THE SUN WENT OUT?', cold='BELOW 0 °F', sub='SUBSCRIBE', logo='en', watch='8:20'),
     'sk': dict(hook='SLNKO ZHASLO', title='ČO AK... SLNKO ZHASLO?', cold='POD −18 °C', sub='ODBERAŤ', logo='sk', watch='8:20')}


def build(lang='en'):
    t = T[lang]
    W_ = json.load(open(f'videos/sunout_{lang}/audio/vo.words.json', encoding='utf8'))
    span = {}
    for w in W_: a, b = span.get(w['sent'], (w['s'], w['e'])); span[w['sent']] = (min(a, w['s']), max(b, w['e']))
    def F(n, frac=0.0, plus=0.0): a, b = span[n]; return {'sent': n, 'plus': round((b - a) * frac + plus, 3)}
    S = lambda n, plus=0: {'sent': n, 'plus': plus}
    P = lambda text, x=0.5, y=0.07, size=0.075, **k: dict(type='punch', text=text, x=x, y=y, size=size, **{'box': '#ffffff', 'rot': -3, **k})
    DAY = lambda **k: dict(type='sky', anim='fade', float=False, sfx=False, **{'horizon': 0.72, 'sun_x': 0.8, 'sun_y': 0.12, 'ground': '#52b788', **k})
    NIGHT = lambda **k: dict(type='sky', anim='fade', float=False, sfx=False, **{'horizon': 0.74, 'sun': False, 'stars': True, 'top': '#03045e',
                             'mid': '#0b0d1f', 'bottom': '#1b263b', 'ground': '#0b1d14', **k})
    sc = []
    def add(at, items, bg, **k): sc.append(dict(**({'at': at} if at is not None else {}), bg=bg, pattern=k.pop('pattern', 'none'), sparkles=k.pop('sparkles', False), items=items, **k))

    # 0 frame 0: the Sun goes black, its last light still flies to a bright blue Earth
    add(None, [dict(type='space', instant=True), dict(type='sunout', x=0.3, y=0.25, s=0.36, instant=True, sound='thud', kf={'dim': [(0, 0.15), (1.2, 1.0)]}),
               dict(type='photons', x=0.47, y=0.25, x2=0.86, s=0.5, instant=True, kf={'cut': [(0, 0.0)]}),
               dict(type='planet', kind='earth', x=0.86, y=0.25, s=0.13, instant=True),
               P(t['hook'], y=0.78, size=0.085, box='#ffbe0b', instant=True)], '#070818', cam={'z': [(0, 1.0), (F(0, 0.6), 1.08)]})
    # 0b "and you have no idea": an ordinary sunny day, the Sun still in the sky
    add(F(0, 0.55), [DAY(), dict(type='hills', y=0.72, color='#40916c'), dict(type='tree', x=0.22, y=0.72, s=0.3),
                     dict(type='tree', kind='pine', x=0.8, y=0.74, s=0.24)], '#8ecae6', transition='whip')
    # 1 ice cream keeps melting
    add(S(1), [DAY(horizon=0.86, sun_x=0.15), dict(type='icecream', x=0.5, y=0.24, s=0.42, kf={'melt': [(S(1), 0.2), (F(1, 0.6), 1.0)]})], '#90e0ef', transition='zoom')
    # 1b the sky stays blue: clouds drift over a town
    add(F(1, 0.55), [DAY(horizon=0.8, sun_x=0.75, sun_y=0.1), dict(type='cloud', x=0.3, y=0.2, s=0.25, xs=[(F(1, 0.55), 0.25), (S(3), 0.4)]),
                     dict(type='building', kind='house', x=0.3, y=0.8, s=0.3), dict(type='building', kind='school', x=0.72, y=0.8, s=0.34)], '#90e0ef', transition='slice')
    # 2 light needs about eight minutes: the black Sun, the last pulses still on the way, a stopwatch runs to 8:20
    add(S(2), [dict(type='space'), dict(type='sunout', x=0.18, y=0.2, s=0.22, kf={'dim': [(S(2), 1.0)]}),
               dict(type='photons', x=0.3, y=0.2, x2=0.85, s=0.5, kf={'cut': [(S(2), 0.0)]}), dict(type='planet', kind='earth', x=0.86, y=0.2, s=0.12),
               dict(type='stopwatch', x=0.5, y=0.78, s=0.34, text=t['watch'], kf={'run': [(S(2), 0), (F(2, 1.0), 20)]}, sound='tick')], '#070818',
        transition='wipe', cam={'z': [(S(2), 1.0), (F(2, 1.0), 1.06)]})
    # 3 "then, click": the same street, the last second of daylight
    add(S(3), [DAY(horizon=0.76, sun_x=0.5, sun_y=0.14, instant=True), dict(type='city', y=0.76, color='#6c757d', instant=True),
               dict(type='lamp', x=0.2, y=0.98, s=0.36, instant=True, kf={'on': [(S(3), 0)]})], '#90e0ef', transition='cut')
    # 3b darkness, all at once: the street goes black, only lamps
    add(F(3, 0.35), [NIGHT(horizon=0.76, instant=True), dict(type='city', y=0.76, color='#212529', instant=True),
                     dict(type='lamp', x=0.2, y=0.98, s=0.36, kf={'on': [(F(3, 0.35), 0), (F(3, 0.8), 1)]}, sound='tick')], '#03045e', transition='cut')
    # 4 title card
    add(S(4), [dict(type='space', shooting=True), dict(type='sunout', x=0.5, y=0.27, s=0.42, kf={'dim': [(S(4), 1.0)]}),
               P(t['title'], y=0.8, size=0.07, box='#ffbe0b', sound='choir')], '#070818', transition='zoom', zoom=0.04)
    # 5 the Moon goes dark too: sunlight bounces off the Moon to Earth ...
    add(S(5), [dict(type='space'), dict(type='sunout', x=0.15, y=0.15, s=0.18), dict(type='photons', x=0.24, y=0.15, x2=0.62, y2=0.3, s=0.4),
               dict(type='planet', kind='moon', x=0.65, y=0.3, s=0.16), dict(type='planet', kind='earth', x=0.5, y=0.8, s=0.2)], '#070818', transition='whip')
    # 5b ... until the light stops: the Moon fades out
    add(F(5, 0.45), [dict(type='space'), dict(type='sunout', x=0.15, y=0.15, s=0.18, kf={'dim': [(F(5, 0.45), 1.0)]}),
                     dict(type='planet', kind='moon', x=0.65, y=0.3, s=0.16),
                     dict(type='shape', shape='circle', x=0.65, y=0.3, w=0.165, color='#0b0d1f', float=False, anim='fade'),
                     dict(type='planet', kind='earth', x=0.5, y=0.8, s=0.2)], '#070818', transition='cut', cam={'z': [(F(5, 0.45), 1.0), (S(6), 1.12)]})
    # 6 the stars come out, day and night: starry sky over dark hills
    add(S(6), [NIGHT(horizon=0.8), dict(type='hills', y=0.8, color='#081c15', color2='#0b2b1f'), dict(type='tree', kind='pine', x=0.15, y=0.82, s=0.3, color='#081c15')], '#03045e', transition='slice',
        cam={'y': [(S(6), 0.03), (F(6, 1.0), -0.02)]})
    # 7 streetlights ...
    add(S(7), [NIGHT(horizon=0.9), dict(type='road', y=0.93, speed=0), dict(type='lamp', x=0.25, y=0.9, s=0.45), dict(type='lamp', x=0.75, y=0.9, s=0.45),
               dict(type='building', kind='house', x=0.5, y=0.9, s=0.3, color='#495057')], '#03045e', transition='wipe')
    # 7b ... and phone screens
    add(F(7, 0.5), [NIGHT(horizon=0.84), dict(type='city', y=0.84, color='#14213d'), dict(type='phone', x=0.5, y=0.26, s=0.36, mode='play', anim='bounce')], '#0b0d1f', transition='zoom')
    # 8 but the cold comes fast: thermometer drops, frost grows, snow on the hills
    add(S(8), [NIGHT(horizon=0.78, ground='#dee2e6'), dict(type='hills', y=0.78, color='#e9ecef', color2='#ced4da'),
               dict(type='thermo', x=0.5, y=0.26, s=0.42, kf={'level': [(S(8), 0.75), (F(8, 1.0, 0.3), 0.3)], 'frost': [(S(8), 0), (F(8, 1.0, 0.3), 0.5)]})], '#1b263b', transition='whip')
    # 9 within a week: below -18 °C / 0 °F, the Earth white
    add(S(9), [dict(type='space'), dict(type='globe', x=0.5, y=0.25, s=0.4, spin=0.4, glow='#caf0f8'),
               dict(type='thermo', x=0.5, y=0.8, s=0.34, kf={'level': [(S(9), 0.3), (F(9, 0.5), 0.12)], 'frost': [(S(9), 0.5), (F(9, 0.6), 1.0)]}),
               P(t['cold'], x=0.5, y=0.07, size=0.09, box='#4cc9f0', at=F(9, 0.55), sound='ding')], '#070818', transition='zoom',
        cam={'z': [(S(9), 1.0), (F(9, 1.0), 1.07)]})
    # 10 MID: logo + subscribe button (no character)
    add(S(10), [dict(type='img', path=os.path.join(ROOT, 'assets', 'brand', 'logos', t['logo'] + '.png'), x=0.5, y=0.2, s=0.56, sticker=False, anim='bounce', sound='ding'),
                dict(type='subbutton', x=0.5, y=0.78, s=0.6, text=t['sub'], kf={'press': [(F(10, 0.55), 0), (F(10, 0.7), 1)], 'bell': [(F(10, 0.7), 0), (F(10, 0.85), 1)]})],
        '#ffbe0b' if lang == 'en' else '#3a86ff', pattern='rays', sparkles=True, transition='zoom')
    # 11 plants stop making food, most die within weeks
    add(S(11), [NIGHT(horizon=0.86, ground='#2b2d42'), dict(type='plant', x=0.5, y=0.44, s=0.4, kf={'wilt': [(S(11), 0), (F(11, 1.0), 1)]}),
                dict(type='plant', x=0.2, y=0.95, s=0.26, kf={'wilt': [(S(11), 0.2), (F(11, 0.8), 1)]}),
                dict(type='plant', x=0.8, y=0.95, s=0.26, kf={'wilt': [(S(11), 0.1), (F(11, 0.9), 1)]})], '#14213d', transition='slice')
    # 12 big old trees hang on for decades on stored sugar
    add(S(12), [NIGHT(horizon=0.8, ground='#e9ecef'), dict(type='hills', y=0.8, color='#f8f9fa', color2='#dee2e6'),
                dict(type='tree', x=0.5, y=0.82, s=0.75, color='#2d6a4f')], '#1b263b', transition='whip',
        cam={'z': [(S(12), 1.0), (F(12, 1.0), 1.15)], 'y': [(S(12), 0.0), (F(12, 1.0), 0.04)]})
    # 13 the oceans freeze on top ...
    add(S(13), [NIGHT(horizon=0.5, sea=True, ground='#023e8a'), dict(type='sea', y=0.62, color='#0077b6')], '#03045e', transition='wipe')
    # 13b ... the ice works like a lid
    add(F(13, 0.45), [dict(type='space'), dict(type='icelid', y=0.14, s=0.9, kf={'freeze': [(F(13, 0.45), 0.05), (F(13, 1.0), 0.8)]}, sound='steam')],
        '#03045e', transition='cut')
    # 14 underneath, the water stays liquid: camera sinks under the ice to the fish
    add(S(14), [dict(type='space'), dict(type='icelid', y=0.08, s=0.9, kf={'freeze': [(S(14), 0.8)]})], '#03045e', transition='cut',
        cam={'y': [(S(14), 0.0), (F(14, 1.0), -0.06)], 'z': [(S(14), 1.0), (F(14, 1.0), 1.12)]})
    # 15 deep in the rock, microbes don't even notice
    add(S(15), [dict(type='microbes', y=0.0, s=0.9)], '#3d2c23', transition='zoom', cam={'z': [(S(15), 1.0), (F(15, 1.0), 1.2)]})
    # 16 loop: how would you even know? The Sun shines, its light flies to Earth: the same shot as frame 0, just before it goes out
    add(S(16), [dict(type='space'), dict(type='sunout', x=0.3, y=0.25, s=0.36, kf={'dim': [(S(16), 0.0)]}),
                dict(type='photons', x=0.47, y=0.25, x2=0.86, s=0.5), dict(type='planet', kind='earth', x=0.86, y=0.25, s=0.13)], '#070818',
        transition='whip', cam={'z': [(S(16), 1.1), (F(16, 1.0, 0.3), 1.0)]})

    S_ = {'format': 'short', 'tail': 0.3, 'music': {'level': 0.1}, 'sting': False, 'scenes': sc}
    json.dump(S_, open(f'videos/sunout_{lang}/scenes.json', 'w'), ensure_ascii=False, indent=1)
    print(f'{len(sc)} scenes -> videos/sunout_{lang}/scenes.json')


if __name__ == '__main__':
    build(sys.argv[1] if len(sys.argv) > 1 else 'en')
