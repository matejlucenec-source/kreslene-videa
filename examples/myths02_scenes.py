"""Series 'Myth or Fact? with Nori', episode 2: space sounds, real or fake? Native vertical Short (1080x1920), EN + SK.
Run from the repo root after voice.py:  python3 examples/myths02_scenes.py en|sk   -> videos/myths02_<lang>/scenes.json
Frame 0 = the strongest picture, already moving: the Perseus black hole rippling its gas, Nori in a space helmet recoiling, one big text,
a sound hit at 0.0 s. The last line ('...remember:') leads straight back into the first ('That black hole sound you saved?...'), so it loops.
Captions sit in the middle (y 0.53): pictures in the top band (0.04-0.45), Nori in the bottom band. Drawn props (props.py): space,
blackhole, voyager, rover, scope, speaker, phone, mic, planet, ear, room, hills; mascot spec 'helmet'. Emoji only for the 3-2-1 countdown and
tiny accents. Series look as in episode 1: badge with the episode number, the question, 3-2-1 countdown, the reveal."""
import json, sys

T = {'en': dict(hook="YOU'LL NEVER HEAR IT", badge='MYTH OR FACT? · EP 2', q='MIC IN SPACE?', myth='MYTH!', voy='VOYAGER 1', per='PERSEUS',
                oct='57 OCTAVES LOW', up='×288 QUADRILLION', mars='MARS', quiet='TOO QUIET?!'),
     'sk': dict(hook='UŠI HO NEZACHYTIA', badge='MÝTUS ALEBO FAKT? · 2. DIEL', q='MIKROFÓN VO VESMÍRE?', myth='MÝTUS!', voy='VOYAGER 1',
                per='PERZEUS', oct='O 57 OKTÁV NIŽŠIE', up='×288 BILIÁRD', mars='MARS', quiet='AŽ TAKÉ TICHO?!')}


def build(lang='en'):
    t = T[lang]; shirt = '#1fd5ff' if lang == 'en' else '#ffbe0b'
    W_ = json.load(open(f'videos/myths02_{lang}/audio/vo.words.json', encoding='utf8'))
    span = {}
    for w in W_: a, b = span.get(w['sent'], (w['s'], w['e'])); span[w['sent']] = (min(a, w['s']), max(b, w['e']))
    def F(n, frac=0.0, plus=0.0): a, b = span[n]; return {'sent': n, 'plus': round((b - a) * frac + plus, 3)}
    S = lambda n, plus=0: {'sent': n, 'plus': plus}
    NORI = lambda **k: dict(type='mascot', **{'x': 0.5, 'y': 0.99, 's': 0.3, **k})
    ASTRO = lambda **k: NORI(who='astro', **k)   # Nori in his space helmet
    SCI = lambda x, **k: dict(type='mascot', who='sci', x=x, **{'y': 0.99, 's': 0.24, 'talk': False, **k})
    E = lambda e, x, y, s, **k: dict(type='emoji', e=e, x=x, y=y, s=s, **k)
    P = lambda text, x=0.5, y=0.05, size=0.075, **k: dict(type='punch', text=text, x=x, y=y, size=size, **{'box': '#ffffff', 'rot': -3, **k})
    SPACE = lambda **k: dict(type='space', **k)
    MARSLAND = [dict(type='hills', y=0.36, color='#c1440e', color2='#e07a3f')]
    sc = []
    def add(at, items, bg, **k): sc.append(dict(**({'at': at} if at is not None else {}), bg=bg, pattern=k.pop('pattern', 'none'), sparkles=k.pop('sparkles', False), items=items, **k))

    # 0 hook (frame 0): the black hole rippling its gas, Nori in a helmet recoils, phone playing the 'saved' sound, one big text
    add(None, [SPACE(nebula='#9d4edd', instant=True), dict(type='blackhole', x=0.5, y=0.25, s=0.78, instant=True, sound='thud'),
               dict(type='phone', x=0.17, y=0.36, s=0.2, mode='play', instant=True, wobble=6, wobble_hz=3),
               P(t['hook'], y=0.065, size=0.08, box='#ffbe0b', instant=True),
               ASTRO(pose='up', expr='wow', instant=True)], '#10002b', zoom=0.05)
    # 1 the question: Nori floats in space next to a floating microphone; series badge, then the question
    add(S(1), [SPACE(nebula='#3a0ca3'), dict(type='mic', x=0.68, y=0.25, s=0.36, wobble=10, wobble_hz=1.2, ys=[(S(1), 0.0), (F(1, 1.0), -0.03)]),
               P(t['badge'], y=0.05, size=0.055, out=F(1, 0.45)), P(t['q'], y=0.05, size=0.07, box='#ffbe0b', at=F(1, 0.45)),
               ASTRO(x=0.4, pose='point', expr='happy', wobble=4, wobble_hz=1.0)], '#10002b', transition='cut')
    # 2 + pause: the 3-2-1 countdown
    add(S(2), [SPACE(nebula='#3a0ca3', shooting=False), P(t['q'], y=0.05, size=0.07, box='#ffbe0b'),
               dict(type='mic', x=0.78, y=0.3, s=0.24, wobble=10, wobble_hz=1.2),
               E('3️⃣', 0.42, 0.26, 0.28, at=S(3, -3.5), out=S(3, -2.4), sound='tap'), E('2️⃣', 0.42, 0.26, 0.28, at=S(3, -2.4), out=S(3, -1.3), sound='tap'),
               E('1️⃣', 0.42, 0.26, 0.28, at=S(3, -1.3), out=S(3, -0.15), sound='tap'), ASTRO(pose='think', expr='think')], '#10002b', transition='cut')
    # 3 reveal: MYTH! The mic's meter shows a dead flat line
    add(S(3), [SPACE(nebula='#d00000', shooting=False), P(t['myth'], y=0.07, size=0.13, at=F(3, 0.45), rot=-6, sound='record_scratch'),
               dict(type='mic', x=0.27, y=0.3, s=0.3, live=1), dict(type='scope', x=0.68, y=0.3, s=0.42, amp=0),
               ASTRO(pose='hips', expr='cool')], '#370617', transition='cut')
    # 4a sound needs air: a speaker on a hill, rings reach a friend
    add(S(4), [dict(type='sky', anim='fade', float=False, sfx=False, horizon=0.42, sun_x=0.82, sun_y=0.07, ground='#95d5b2'), dict(type='hills', y=0.42),
               dict(type='speaker', x=0.22, y=0.3, s=0.28, loud=1, sound='thud'), dict(type='mascot', who='pal', x=0.8, y=0.44, s=0.16, talk=False, expr='grin', flip=True),
               NORI(pose='talk', expr='happy')], '#8ecae6', transition='whip')
    # 4b ...but most of space is nearly empty: the same speaker in space, no rings, meter flat
    add(F(4, 0.62), [SPACE(nebula='#240046', shooting=False), dict(type='speaker', x=0.3, y=0.27, s=0.28, loud=0, wobble=8, wobble_hz=0.8),
               dict(type='scope', x=0.72, y=0.3, s=0.34, amp=0), E('🤫', 0.5, 0.1, 0.09, at=F(4, 0.8)), ASTRO(pose='shrug', expr='flat')], '#10002b', transition='cut')
    # 5 three places: Voyager, the black hole and Mars pop in one by one
    add(S(5), [SPACE(nebula='#5a189a'), dict(type='voyager', x=0.2, y=0.24, s=0.3, at=F(5, 0.55), sound='pop'),
               dict(type='blackhole', x=0.5, y=0.13, s=0.3, ripple=0.6, at=F(5, 0.7), sound='pop'),
               dict(type='planet', kind='mars', x=0.8, y=0.27, s=0.2, at=F(5, 0.85), sound='pop'), ASTRO(pose='think', expr='think')], '#10002b', transition='zoom')
    # 6 first: Voyager 1 far past the planets, catching plasma waves
    add(S(6), [SPACE(nebula='#023e8a'), dict(type='planet', kind='jupiter', x=0.12, y=0.38, s=0.16, xs=[(S(6), 0.14), (F(6, 1.0), -0.05)]),
               dict(type='planet', kind='sun', x=0.04, y=0.12, s=0.1, xs=[(S(6), 0.05), (F(6, 1.0), -0.1)]),
               dict(type='voyager', x=0.6, y=0.2, s=0.6, angle=-8, kf={'listen': [(F(6, 0.55), 0), (F(6, 0.75), 1)]}),
               P(t['voy'], x=0.5, y=0.045, size=0.07, box='#ffbe0b', out=F(6, 0.5)), ASTRO(x=0.3, s=0.26, pose='point', expr='grin', wobble=3, wobble_hz=1)],
        '#03045e', transition='whip', cam={'z': [(S(6), 1.0), (F(6, 1.0), 1.12)], 'x': [(S(6), 0.0), (F(6, 1.0), 0.04)]})
    # 7 the scientists amplify them and play them through a speaker
    add(S(7), [dict(type='room', kind='lab', y=0.46), dict(type='scope', x=0.3, y=0.2, s=0.34, kf={'amp': [(S(7), 0.15), (F(7, 0.5), 1)]}),
               dict(type='speaker', x=0.72, y=0.24, s=0.3, kf={'loud': [(F(7, 0.45), 0), (F(7, 0.6), 1)]}, sound='thud'),
               SCI(0.18, y=0.47, s=0.14, expr='wow'), NORI(x=0.62, pose='cheer', expr='wow')], '#e9ecef', transition='cut')
    # 8 second: the Perseus galaxy cluster (push in from far away)
    add(S(8), [SPACE(nebula='#7b2cbf'), dict(type='blackhole', x=0.5, y=0.25, s=0.55, ripple=0, sound='whoosh'),
               P(t['per'], y=0.045, size=0.075, box='#ffbe0b', at=F(8, 0.4)), ASTRO(x=0.22, s=0.24, pose='point', expr='happy')], '#10002b', transition='zoom',
        cam={'z': [(S(8), 0.75), (F(8, 1.0), 1.0)]})
    # 9 its hot gas carries real pressure waves from a giant black hole
    add(S(9), [SPACE(nebula='#9d4edd'), dict(type='blackhole', x=0.5, y=0.25, s=0.85, kf={'ripple': [(S(9), 0), (F(9, 0.5), 1)]}),
               NORI(who='astro', x=0.72, s=0.24, pose='present', expr='wow')], '#10002b', transition='cut', cam={'z': [(S(9), 1.0), (F(9, 1.0), 1.15)]})
    # 10 the note is about 57 octaves below middle C: no human ear can hear it
    add(S(10), [dict(type='ear', x=0.5, y=0.24, s=0.62, stage=0, kf={'wave': [(S(10), 1), (F(10, 0.6), 0)]}), P(t['oct'], y=0.045, size=0.065, box='#ffbe0b'),
                E('🎹', 0.86, 0.38, 0.08), E('❓', 0.2, 0.12, 0.08, at=F(10, 0.65), wobble=10, wobble_hz=3, sound='boing'), NORI(pose='shrug', expr='flat')],
        '#3d405b', transition='whip')
    # 11 NASA raised the pitch up to 288 quadrillion times: the meter wakes up, the speaker booms; that's your saved sound
    add(S(11), [SPACE(nebula='#9d4edd', shooting=False), dict(type='blackhole', x=0.5, y=0.14, s=0.32, ripple=1),
                dict(type='scope', x=0.3, y=0.33, s=0.36, kf={'amp': [(S(11), 0), (F(11, 0.45), 1)]}),
                dict(type='speaker', x=0.74, y=0.33, s=0.24, kf={'loud': [(F(11, 0.3), 0), (F(11, 0.45), 1)]}, sound='whoosh'),
                P(t['up'], y=0.045, size=0.065, box='#ffbe0b', at=F(11, 0.2), out=F(11, 0.62)),
                dict(type='phone', x=0.83, y=0.12, s=0.17, mode='play', at=F(11, 0.65), anim='bounce', sound='ding'),
                ASTRO(pose='cheer', expr='grin')], '#10002b', transition='cut')
    # 12a third: Mars (zoom toward the planet)
    add(S(12), [SPACE(nebula='#9c2f0a'), dict(type='planet', kind='mars', x=0.5, y=0.24, s=0.5, spin=0.08), P(t['mars'], y=0.045, size=0.08, box='#ffbe0b'),
                ASTRO(x=0.2, s=0.24, pose='point', expr='happy')], '#10002b', transition='whip', cam={'z': [(S(12), 1.0), (F(12, 0.4), 1.35)], 'y': [(S(12), 0.0), (F(12, 0.4), -0.12)]})
    # 12b thin air and a rover with microphones
    add(F(12, 0.42), [*MARSLAND, dict(type='rover', x=0.5, y=0.27, s=0.55, xs=[(F(12, 0.42), 0.3), (F(12, 1.0), 0.6)], kf={'drive': [(F(12, 0.42), 1), (F(12, 1.0), 0)]}, sound='whoosh'),
                      NORI(who='astro', x=0.2, s=0.26, pose='point', expr='grin', y=0.99)], '#f4a582', transition='cut')
    # 13 real recordings, and Mars is so quiet the scientists thought the microphone was broken
    add(S(13), [*MARSLAND, dict(type='rover', x=0.55, y=0.27, s=0.55, listen=0.6), NORI(who='astro', x=0.25, s=0.26, pose='cheer', expr='grin')], '#f4a582', transition='cut')
    add(F(13, 0.6), [dict(type='room', kind='lab', y=0.46), dict(type='scope', x=0.3, y=0.2, s=0.34, amp=0.03), dict(type='mic', x=0.7, y=0.26, s=0.3, live=1),
                     SCI(0.82, y=0.99, s=0.26, expr=[(None, 'think'), (F(13, 0.85), 'wow')], pose='think'),
                     E('🔧', 0.6, 0.38, 0.07, at=F(13, 0.88), wobble=25, wobble_hz=6, sound='boing'), NORI(x=0.35, pose='hips', expr='grin')], '#e9ecef', transition='cut')
    # 14 next time a clip promises the real sound of space, remember: (loops into the hook: the black hole again)
    add(S(14), [SPACE(nebula='#9d4edd'), dict(type='blackhole', x=0.72, y=0.16, s=0.38, ripple=1), dict(type='phone', x=0.35, y=0.26, s=0.32, mode='play', wobble=5, wobble_hz=2),
                E('❓', 0.58, 0.36, 0.08, at=F(14, 0.5), wobble=10, wobble_hz=3), NORI(who='astro', pose='nono', expr='smug')], '#10002b', transition='zoom',
        cam={'z': [(S(14), 1.0), (F(14, 1.0, 0.3), 1.12)]})
    return dict(format='short', mascots={'host': {'shirt': shirt, 'hair': '#2b1a12'},
                                         'astro': {'shirt': '#f1f3f5', 'hair': '#2b1a12', 'helmet': shirt, 'tee': shirt},
                                         'sci': {'shirt': '#f8f9fa', 'hair': '#6c757d', 'glasses': True, 'tie': '#3a86ff', 'fringe': '#adb5bd', 'style': 'bald'},
                                         'pal': {'shirt': '#ff006e', 'hair': '#6f4518'}},
                music={'level': 0.1}, sting=False, tail=0.3, scenes=sc)


if __name__ == '__main__':
    lang = sys.argv[1] if len(sys.argv) > 1 else 'en'
    json.dump(build(lang), open(f'videos/myths02_{lang}/scenes.json', 'w'), ensure_ascii=False, indent=0)
    print('ok', lang)
