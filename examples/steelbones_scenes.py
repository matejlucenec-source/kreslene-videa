"""Príbehobox ep. 1: "What if your bones were made of steel?" / "Čo ak by si mal kosti z ocele?" Native vertical Short (1080x1920), EN + SK.
Run from the repo root after voice.py:  python3 examples/steelbones_scenes.py en|sk   -> videos/steelbones_<lang>/scenes.json
Frame 0 = the strongest picture, already moving: a shining steel skeleton straining and sweating, Nori recoiling, one big text, a thud at 0.0 s.
Mid-video (line 6): channel logo + subscribe button gag. The last line ("So next time you wish your bones were steel...") leads back into the hook.
Layout as in the Myth-or-Fact Shorts: pictures in the top band (0.04-0.45), captions in the middle, Nori in the bottom band.
New drawn props (props.py): bone, skeleton, marrow, stairs, detector. Sources: BioNumbers 107236 (skeleton ~15 % of body weight),
Inside Science/AIP 2017 (bone bears about as much as stainless steel at 4-5x less weight), Britannica (marrow ~200 billion red cells a day),
UC Davis Health (bones are living organs)."""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
T = {'en': dict(hook='WHAT IF... STEEL BONES?', pct='15%', heavy='×4–5 HEAVIER', extra='+70 LB', alive='ALIVE!', cells='200 BILLION / DAY',
                zero='0', sub='SUBSCRIBE', logo='en'),
     'sk': dict(hook='ČO AK... OCEĽOVÉ KOSTI?', pct='15 %', heavy='4–5× ŤAŽŠIA', extra='+30 KG', alive='ŽIVÉ!', cells='200 MILIÁRD / DEŇ',
                zero='0', sub='ODBERAŤ', logo='sk')}


def build(lang='en'):
    t = T[lang]; shirt = '#1fd5ff' if lang == 'en' else '#ffbe0b'
    W_ = json.load(open(f'videos/steelbones_{lang}/audio/vo.words.json', encoding='utf8'))
    span = {}
    for w in W_: a, b = span.get(w['sent'], (w['s'], w['e'])); span[w['sent']] = (min(a, w['s']), max(b, w['e']))
    def F(n, frac=0.0, plus=0.0): a, b = span[n]; return {'sent': n, 'plus': round((b - a) * frac + plus, 3)}
    S = lambda n, plus=0: {'sent': n, 'plus': plus}
    NORI = lambda **k: dict(type='mascot', **{'x': 0.5, 'y': 0.99, 's': 0.3, **k})
    P = lambda text, x=0.5, y=0.06, size=0.075, **k: dict(type='punch', text=text, x=x, y=y, size=size, **{'box': '#ffffff', 'rot': -3, **k})
    SKY = lambda **k: [dict(type='sky', anim='fade', float=False, sfx=False, horizon=0.44, sun_x=0.85, sun_y=0.08, ground='#95d5b2', **k), dict(type='hills', y=0.44)]
    LAB = lambda: dict(type='room', kind='lab', y=0.46)
    sc = []
    def add(at, items, bg, **k): sc.append(dict(**({'at': at} if at is not None else {}), bg=bg, pattern=k.pop('pattern', 'none'), sparkles=k.pop('sparkles', False), items=items, **k))

    # 0 hook (frame 0): a shining steel skeleton straining and sweating, Nori recoils, one big text
    add(None, [dict(type='skeleton', x=0.4, y=0.285, s=0.66, steel=True, strain=1, walk=0.4, instant=True, sound='thud'),
               P(t['hook'], y=0.05, size=0.07, box='#ffbe0b', instant=True),
               NORI(x=0.74, pose='up', expr='wow', instant=True)], '#1b263b', pattern='rays', zoom=0.05)
    # 1 sounds like a superpower: Nori cheers, a steel bone shines like a trophy
    add(S(1), [dict(type='bone', x=0.5, y=0.22, s=0.55, steel=True, angle=-12, wobble=6, wobble_hz=1.5, sound='ding'),
               NORI(pose='cheer', expr='grin')], '#3a0ca3', pattern='rays', sparkles=True, transition='zoom')
    # 2 the skeleton is about 15 % of body weight
    add(S(2), [LAB(), dict(type='skeleton', x=0.3, y=0.26, s=0.6), P(t['pct'], x=0.7, y=0.18, size=0.12, box='#06d6a0', at=F(2, 0.5)),
               NORI(x=0.72, pose='point', expr='happy')], '#e9ecef', transition='whip')
    # 3 steel that strong weighs 4-5x more: the balance tips towards the steel bone
    add(S(3), [LAB(), dict(type='scale', x=0.5, y=0.3, s=0.6, kf={'tip': [(S(3), 0), (F(3, 0.6), 1)]}),
               dict(type='bone', x=0.28, y=0.26, s=0.17, ys=[(S(3), 0), (F(3, 0.6), -0.045)]),
               dict(type='bone', x=0.72, y=0.26, s=0.17, steel=True, ys=[(S(3), 0), (F(3, 0.6), 0.045)], sound='thud'),
               P(t['heavy'], y=0.05, size=0.065, box='#ffbe0b', at=F(3, 0.6)), NORI(x=0.5, pose='shrug', expr='flat')], '#e9ecef', transition='cut')
    # 4 about 70 extra pounds / 30 kg, same muscles: Nori puffs, the steel skeleton strains beside him
    add(S(4), [*SKY(), dict(type='skeleton', x=0.3, y=0.27, s=0.6, steel=True, strain=1, walk=0.3),
               P(t['extra'], x=0.72, y=0.14, size=0.11, box='#ff4d6d', at=F(4, 0.25), sound='boing'),
               NORI(x=0.66, pose='rant', expr='flat', kf={'puff': [(S(4), 0), (F(4, 0.6), 1)], 'red': [(F(4, 0.4), 0), (F(4, 1.0), 0.7)]})], '#8ecae6', transition='cut')
    # 5 every staircase turns into a mountain
    add(S(5), [*SKY(), dict(type='stairs', x=0.62, y=0.46, s=0.9, steps=9, rise=0.48, color='#a0522d', instant=True),
               NORI(x=0.2, s=0.26, pose='up', expr='wow', kf={'puff': [(S(5), 1)]})], '#8ecae6', transition='whip',
        cam={'z': [(S(5), 1.0), (F(5, 1.0, 0.2), 1.12)], 'y': [(S(5), 0.0), (F(5, 1.0, 0.2), -0.03)]})
    # 6 MID: logo + subscribe button gag
    add(S(6), [dict(type='img', path=os.path.join(ROOT, 'assets', 'brand', 'logos', t['logo'] + '.png'), x=0.5, y=0.17, s=0.56, sticker=False, anim='bounce', sound='ding'),
               dict(type='subbutton', x=0.5, y=0.4, s=0.6, text=t['sub'], kf={'press': [(F(6, 0.55), 0), (F(6, 0.7), 1)], 'bell': [(F(6, 0.7), 0), (F(6, 0.85), 1)]}),
               NORI(pose='point', expr='grin')], '#ffbe0b' if lang == 'en' else '#3a86ff', pattern='rays', sparkles=True, transition='zoom')
    # 7 now the blood part: the marrow appears in close-up
    add(S(7), [dict(type='marrow', x=0.5, y=0.27, s=0.5, flow=0.3, sound='whoosh'), NORI(x=0.72, pose='think', expr='think')], '#370617', transition='zoom',
        cam={'z': [(S(7), 0.85), (F(7, 1.0, 0.2), 1.0)]})
    # 8 bones aren't just a frame, they're alive: a real skeleton waves and walks
    add(S(8), [*SKY(), dict(type='skeleton', x=0.33, y=0.27, s=0.6, kf={'walk': [(F(8, 0.4), 0), (F(8, 0.5), 1)]}, xs=[(F(8, 0.4), 0.3), (F(8, 1.0, 0.3), 0.42)]),
               P(t['alive'], x=0.72, y=0.12, size=0.1, box='#06d6a0', at=F(8, 0.55)), NORI(x=0.72, pose='present', expr='happy')], '#8ecae6', transition='cut')
    # 9 the marrow makes about 200 billion red blood cells every day
    add(S(9), [dict(type='marrow', x=0.5, y=0.3, s=0.55, kf={'flow': [(S(9), 0.4), (F(9, 0.5), 1)]}),
               P(t['cells'], y=0.05, size=0.065, box='#ffbe0b', at=F(9, 0.45)), NORI(x=0.78, s=0.26, pose='cheer', expr='wow')], '#370617', transition='cut',
        cam={'z': [(S(9), 1.0), (F(9, 1.0), 1.1)]})
    # 10 solid steel makes zero; old cells die and nothing replaces them
    add(S(10), [dict(type='marrow', x=0.5, y=0.27, s=0.48, steel=True, sound='thud'), P(t['zero'], x=0.78, y=0.12, size=0.16, box='#ff4d6d', at=F(10, 0.15)),
                NORI(x=0.3, pose='nono', expr='flat')], '#1b263b', transition='cut')
    # 11 a real bone heals; a bent steel one stays bent
    add(S(11), [LAB(), dict(type='bone', x=0.3, y=0.2, s=0.4, angle=-8, kf={'crack': [(S(11), 0), (F(11, 0.15), 1)], 'heal': [(F(11, 0.3), 0), (F(11, 0.5), 1)]}, sound='crinkle'),
                dict(type='bone', x=0.72, y=0.2, s=0.4, steel=True, angle=8, kf={'bend': [(F(11, 0.55), 0), (F(11, 0.7), 1)]}),
                NORI(x=0.5, pose='shrug', expr='grin')], '#e9ecef', transition='whip')
    # 12 every airport metal detector would scream: the steel skeleton walks through, the alarm flashes
    add(S(12), [dict(type='room', kind='room', y=0.46), dict(type='detector', x=0.5, y=0.24, s=0.42, kf={'alarm': [(F(12, 0.35), 0), (F(12, 0.45), 1)]}),
                dict(type='skeleton', x=0.15, y=0.27, s=0.4, steel=True, walk=1, xs=[(S(12), 0.12), (F(12, 0.45), 0.5), (F(12, 1.0, 0.3), 0.55)], sound='record_scratch'),
                NORI(x=0.82, s=0.26, pose='up', expr='wow')], '#e9ecef', transition='cut')
    # 13 remember: real bones carry about as much as steel at a fraction of the weight (the real bone floats, the steel one sinks)
    add(S(13), [*SKY(), dict(type='bone', x=0.3, y=0.2, s=0.38, ys=[(S(13), 0.02), (F(13, 0.8), -0.05)], wobble=5, wobble_hz=1),
                dict(type='bone', x=0.72, y=0.26, s=0.38, steel=True, ys=[(S(13), -0.02), (F(13, 0.8), 0.06)]),
                NORI(x=0.5, pose='hips', expr='cool')], '#8ecae6', sparkles=True, transition='zoom')
    # 14 so next time you wish your bones were steel... (loops into the hook: the steel skeleton again)
    add(S(14), [dict(type='skeleton', x=0.4, y=0.26, s=0.64, steel=True, walk=0.2), NORI(x=0.72, pose='think', expr='smug')], '#1b263b', pattern='rays', transition='zoom',
        cam={'z': [(S(14), 1.0), (F(14, 1.0, 0.3), 1.12)]})
    return dict(format='short', mascots={'host': {'shirt': shirt, 'hair': '#2b1a12'}}, music={'level': 0.1}, sting=False, tail=0.3, scenes=sc)


if __name__ == '__main__':
    lang = sys.argv[1] if len(sys.argv) > 1 else 'en'
    json.dump(build(lang), open(f'videos/steelbones_{lang}/scenes.json', 'w'), ensure_ascii=False, indent=0)
    print('ok', lang)
