"""Native vertical Short (1080x1920), its own script: 'Plug your ears and hum.' Both languages: python3 examples/voiceshort_scenes.py en|sk
-> videos/voiceshort_<lang>/scenes.json. Frame 0 is the strongest picture, already moving (x-ray head, finger in the ear, bone rings), a sound
hit at 0.0 s and one big text; the last line ('...nobody else ever hears? Easy.') leads straight back into the first ('Plug your ears and hum.').
Captions in the middle (y 0.53): pictures in the top band (0.05-0.45), Nori in the bottom band. Drawn props from props.py (head, mic, phone,
speaker, chipmunk); emoji only as accents."""
import json, sys

TR = {'TRY THIS NOW': 'SKÚS TO HNEĎ'}

def build(lang='en'):
    tr = (lambda s: s) if lang == 'en' else (lambda s: TR.get(s, s)); shirt = '#1fd5ff' if lang == 'en' else '#ffbe0b'
    W_ = json.load(open(f'videos/voiceshort_{lang}/audio/vo.words.json', encoding='utf8'))
    span = {}
    for w in W_: a, b = span.get(w['sent'], (w['s'], w['e'])); span[w['sent']] = (min(a, w['s']), max(b, w['e']))
    def F(n, frac=0.0, plus=0.0): a, b = span[n]; return {'sent': n, 'plus': round((b - a) * frac + plus, 3)}
    S = lambda n: {'sent': n}
    M = lambda **k: dict(type='mascot', **{'x': 0.5, 'y': 0.99, 's': 0.34, **k})
    P = lambda who, x, **k: dict(type='mascot', who=who, x=x, **{'y': 0.99, 's': 0.26, 'talk': False, **k})
    E = lambda e, x, y, s, **k: dict(type='emoji', e=e, x=x, y=y, s=s, **k)
    HEAD = lambda **k: dict(type='head', **{'x': 0.5, 'y': 0.22, 's': 0.62, **k})
    EARCAM = lambda a, b, z0=1.0, z1=2.1: {'z': [(a, z0), (b, z1)], 'x': [(a, 0.0), (b, 0.2)], 'y': [(a, 0.0), (b, -0.19)]}
    SKY = lambda **k: dict(type='sky', anim='fade', float=False, sfx=False, **{'horizon': 0.46, 'sun_x': 0.82, 'sun_y': 0.07, 'ground': '#95d5b2', **k})
    BEAMS = [dict(type='beam', x=0.08, y=0.5, len=0.9, angle=-65, spread=9, color='#fff3b0', body='#495057'), dict(type='beam', x=0.92, y=0.5, len=0.9, angle=-115, spread=9, color='#fff3b0', body='#495057')]
    sc = []
    def add(at, items, bg, **k): sc.append(dict(**({'at': at} if at is not None else {}), bg=bg, pattern=k.pop('pattern', 'none'), sparkles=k.pop('sparkles', False), items=items, **k))
    # 0 hook on frame 0: finger in the ear, humming, orange rings through the skull
    add(None, [HEAD(plug=1, bone=1, talk=1, expr='wow', instant=True, sound='whoosh'),
               dict(type='punch', text=tr('TRY THIS NOW'), x=0.5, y=0.045, size=0.085, box='#ffbe0b', rot=-3, instant=True),
               M(pose='up', expr='grin', instant=True)], '#264653', zoom=0.06)
    add(S(1), [HEAD(plug=1, bone=1, talk=1, expr='wow'), dict(type='waves', x=0.5, y=0.22, s=0.5, dir=0, arc=360, n=4, color='#ff7b00', sound='thud'),
               M(pose='cheer', expr='wow')], '#264653', transition='cut')
    add(S(2), [HEAD(bone=1, talk=1, expr='happy'), M(pose='point', expr='grin', look=-1)], '#7f5539', transition='zoom', cam={'z': [(S(2), 1.0), (F(2, 1.0), 1.15)]})
    add(S(3), [SKY(), dict(type='hills', y=0.46), dict(type='road', y=0.3, h=0.05, speed=0.4), dict(type='road', y=0.41, h=0.05, speed=0.4, color='#6c584c'),
               dict(type='car', x=0.2, y=0.3, s=0.34, color='#3a86ff', xs=[(S(3), 0.1), (F(4, 0.4), 0.9)], sound='whoosh'),
               dict(type='car', x=0.2, y=0.41, s=0.34, color='#ff7b00', xs=[(F(3, 0.5), 0.1), (F(4, 1.0), 0.9)]), M(pose='point', expr='grin')], '#8ecae6', transition='whip')
    add(S(4), [HEAD(talk=1, kf={'air': [(S(4), 0), (F(4, 0.15), 1)], 'bone': [(F(4, 0.45), 0), (F(4, 0.65), 1)]}), M(pose='talk', expr='happy')], '#023e8a', transition='zoom')
    add(S(5), [HEAD(bone=1, talk=1), dict(type='speaker', x=0.5, y=0.1, s=0.2, loud=1, at=F(5, 0.3), anim='bounce', sound='thud'), M(pose='hips', expr='cool')], '#7f5539', transition='cut')
    add(S(6), [HEAD(bone=1, talk=1, kf={'plug': [(S(6), 0), (F(6, 0.3), 1)]})], '#264653', transition='cut', cam=EARCAM(F(6, 0.3), F(6, 0.7)))
    add(S(7), [dict(type='room', kind='studio', y=0.46), dict(type='mic', x=0.42, y=0.24, s=0.44, live=1), M(x=0.72, pose='point', look=-1, expr='happy', s=0.3)], '#3d405b', transition='whip')
    add(S(8), [dict(type='room', kind='bedroom', y=0.46), dict(type='phone', x=0.32, y=0.25, s=0.36, mode='play'),
               dict(type='chipmunk', x=0.72, y=0.3, s=0.3, talk=1, at=F(8, 0.4), anim='bounce', sound='boing'), M(pose='up', expr='wow')], '#cdb4db', transition='cut')
    add(S(9), [SKY(ground='#adb5bd'), dict(type='city', y=0.46, rows=2, color='#6d597a'), P('friend1', 0.2, y=0.46, s=0.17, expr='happy'), P('friend2', 0.8, y=0.46, s=0.17, expr='grin', flip=True),
               dict(type='phone', x=0.5, y=0.22, s=0.26, mode='play'), dict(type='halo', x=0.5, y=0.07, s=0.12, at=F(9, 0.6), sound='choir'), M(pose='shrug', expr='wow')], '#8ecae6', transition='zoom')
    add(S(10), [*BEAMS, M(x=0.5, y=0.44, s=0.26, pose='cheer', expr='cool', talk=True), M(x=0.5, y=0.99, s=0.16, pose='cheer', expr='happy', talk=False, at=F(10, 0.55), sound='pop')],
        '#240046', sparkles=True, transition='whip')
    add(S(11), [HEAD(bone=0.4, talk=0.5, kf={'plug': [(F(11, 0.5), 0), (F(11, 1.0, 0.25), 0.85)]}), E('❓', 0.82, 0.05, 0.1, at=F(11, 0.2), wobble=10, wobble_hz=3), M(pose='point', look=1, expr='smug')],
        '#264653', transition='cut')
    return dict(format='short', mascots={'host': {'shirt': shirt, 'hair': '#2b1a12'}, 'friend1': {'shirt': '#ff006e', 'hair': '#6f4518'},
                                         'friend2': {'shirt': '#06d6a0', 'hair': '#1b1712', 'hat': 'cap', 'cap': '#3a86ff'}}, music={'level': 0.1}, sting=False, tail=0.3, scenes=sc)

if __name__ == '__main__':
    lang = sys.argv[1] if len(sys.argv) > 1 else 'en'
    json.dump(build(lang), open(f'videos/voiceshort_{lang}/scenes.json', 'w'), ensure_ascii=False, indent=0)
    print('ok', lang)
