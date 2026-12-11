"""Scenes for 'How the Burj Khalifa was built' (fully 3D, long 16:9), both languages: python3 examples/burj_scenes.py en|sk
Every scene plays one pre-rendered Blender shot (burj3d.py -> clips3d/burj/<shot>, 90 frames) over a drawn sky gradient,
slowed to fit the sentence(s) it covers; HUD badges ('[ 828 M ]') are the only text besides the captions.
"""
import json, os, sys, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DAY = dict(top='#5aa9e6', mid='#9fd3f5', bottom='#e3f4fd')
NIGHT = dict(top='#0b0d1f', mid='#1d2b53', bottom='#3a4a7a', stars=True)
DUSK = dict(top='#3a0ca3', mid='#f77f00', bottom='#ffd166')
HOT = dict(top='#f77f00', mid='#fcbf49', bottom='#fff3b0')
INDOOR = dict(top='#495057', mid='#6c757d', bottom='#adb5bd')
SKY = {'night': NIGHT, 'fireworks': NIGHT, 'fridge': NIGHT, 'sunset': DUSK, 'heat': HOT, 'crack': HOT, 'backup': INDOOR, 'elevator': DAY}
TR = {'[ 828 M ]': '[ 828 M ]', '[ JAN 2004 ]': '[ JAN 2004 ]', '[ 1.5 M WIDE ]': '[ ŠÍRKA 1,5 M ]', '[ 43 M DEEP ]': '[ HĹBKA 43 M ]',
      '[ ~200 PILES ]': '[ ~200 PILÓT ]', 'MYTH OR FACT?': 'MÝTUS ALEBO FAKT?', 'MYTH!': 'MÝTUS!', '[ 3.7 M THICK ]': '[ HRÚBKA 3,7 M ]',
      '[ Y ]': '[ Y ]', '[ +310 M ]': '[ +310 M ]', 'SUBSCRIBE': 'ODBERAŤ', '[ 330,000 M³ ]': '[ 330 000 M³ ]', '[ 39,000 T STEEL ]': '[ 39 000 T OCELE ]',
      '[ 50 °C ]': '[ 50 °C ]', '[ 600 M · WORLD RECORD ]': '[ 600 M · SVETOVÝ REKORD ]', '[ 1 FLOOR / 3 DAYS ]': '[ 1 POSCHODIE / 3 DNI ]',
      '[ 12,000 WORKERS ]': '[ 12 000 ĽUDÍ ]', '[ ~26,000 PANELS ]': '[ ~26 000 PANELOV ]', '[ 512 M ]': '[ 512 M ]', 'WAIT, WHAT?': 'POČKAJ, ČOŽE?',
      '[ 4,000+ T ]': '[ 4 000+ T ]', '[ 8 LIFTS ]': '[ 8 ZDVIHOV ]', '[ 4 JAN 2010 ]': '[ 4. 1. 2010 ]', '[ 57 ELEVATORS ]': '[ 57 VÝŤAHOV ]',
      '[ −8 °C ]': '[ −8 °C ]', '[ 2× EIFFEL ]': '[ 2× EIFFEL ]'}

# (first sentence, last sentence, shot, badge text or None, badge sound)
PLAN = [(0, 0, 'hook', None, None), (1, 1, 'telescope', None, None), (1.55, 1, 'spireinside', None, 'whoosh'), (2, 2, 'spiral', None, None), (3, 3, 'skyline', '[ 828 M ]', 'ding'),
        (4, 4, 'heat', '[ 50 °C ]', 'steam'), (5, 5, 'ice', None, None), (6, 7, 'lot', '[ JAN 2004 ]', 'ding'), (8, 8, 'soft', None, None),
        (9, 9, 'sandcastle', None, 'boing'), (10, 10, 'drill', '[ 1.5 M WIDE ]', 'pop'), (11, 11, 'pilefill', '[ 43 M DEEP ]', 'pop'),
        (12, 12, 'grip', None, None), (13, 13, 'piles', '[ ~200 PILES ]', 'ding'), (14, 16, 'hook', 'MYTH OR FACT?', 'ding'),
        (17, 17, 'soft', 'MYTH!', 'record_scratch'), (18, 18, 'grip', None, None), (19, 20, 'raft', '[ 3.7 M THICK ]', 'thud'),
        (21, 22, 'salt', None, None), (23, 23, 'topple', None, 'boing'), (24, 24, 'yplan', '[ Y ]', 'ding'), (25, 25, 'tripod', None, None),
        (26, 26, 'topple', None, None), (27, 28, 'vortex', None, 'whoosh'), (29, 29, 'tunnel', None, None), (30, 30, 'confuse', None, 'whoosh'),
        (31, 31, 'spiral', None, None), (32, 32, 'confuse', None, None), (33, 33, 'growtall', '[ +310 M ]', 'ding'), (34, 35, 'fireworks', 'SUB', None),
        (36, 36, 'cube', '[ 330,000 M³ ]', 'thud'), (37, 37, 'cube', None, None), (38, 38, 'rebar', '[ 39,000 T STEEL ]', 'thud'), (39, 39, 'ice', None, 'ding'),
        (40, 40, 'heat', '[ 50 °C ]', 'steam'), (41, 41, 'crack', None, 'record_scratch'), (42, 42, 'ice', None, None), (43, 43, 'night', None, None),
        (44, 44, 'fridge', None, 'boing'), (45, 45, 'pump', None, None), (46, 46, 'pumpup', '[ 600 M · WORLD RECORD ]', 'ding'),
        (47, 47, 'skyline', '[ 2× EIFFEL ]', 'pop'), (48, 48, 'backup', None, None), (49, 49, 'jumpform', None, None),
        (50, 50, 'floors', '[ 1 FLOOR / 3 DAYS ]', 'tick'), (51, 51, 'workers', '[ 12,000 WORKERS ]', 'pop'), (52, 52, 'workers', None, None),
        (53, 53, 'glass', None, 'whoosh'), (54, 54, 'panel', '[ ~26,000 PANELS ]', 'ding'), (55, 55, 'glass', None, None), (56, 56, 'panel', None, None),
        (57, 57, 'facade512', '[ 512 M ]', 'ding'), (58, 58, 'telescope', 'WAIT, WHAT?', 'record_scratch'), (59, 59, 'growtall', None, None),
        (60, 60, 'crane', '[ 4,000+ T ]', 'boing'), (61, 61, 'spireinside', None, None), (62, 62, 'telescope', None, 'whoosh'), (62.5, 62, 'jack8', None, None),
        (63, 63, 'cloudtop', '[ 8 LIFTS ]', 'tick'), (64, 64, 'growtall', '[ 828 M ]', 'choir'), (65, 65, 'fireworks', '[ 4 JAN 2010 ]', 'pop'),
        (66, 66, 'elevator', '[ 57 ELEVATORS ]', 'whoosh'), (67, 67, 'cloudtop', '[ −8 °C ]', 'ding'), (68, 68, 'sunset', None, None), (68.45, 68, 'elevator', None, 'whoosh'),
        (69, 69, 'orbit', None, None), (70, 70, 'piles', None, None), (71, 71, 'spiral', None, None), (72, 72, 'pumpup', None, None),
        (73, 73, 'spireinside', None, None), (74, 74, 'cloudtop', None, None)]
TRANS = ['cut', 'whip', 'zoom', 'cut', 'wipe']


def build(lang='en'):
    tr = (lambda s: s) if lang == 'en' else (lambda s: TR.get(s, s))
    words = json.load(open(f'videos/burj_{lang}/audio/vo.words.json', encoding='utf8'))
    span = {}
    for w in words: a, b = span.get(w['sent'], (w['s'], w['e'])); span[w['sent']] = (min(a, w['s']), max(b, w['e']))
    F = lambda n, frac=0.0, plus=0.0: {'sent': n, 'plus': round((span[n][1] - span[n][0]) * frac + plus, 3)}
    S = lambda n: {'sent': n}
    sc = []
    def T(v):   # plan position: a sentence, or sentence + fraction (a second shot inside one long sentence)
        n_ = int(v); return span[n_][0] + (span[n_][1] - span[n_][0]) * (v - n_)
    def A(v, frac=0.0):
        n_ = int(v); f_ = v - n_; return S(n_) if (f_ == 0 and frac == 0) else F(n_, f_ if f_ else frac)
    for k, (a, b, shot, badge, snd) in enumerate(PLAN):
        nxt = PLAN[k + 1][0] if k + 1 < len(PLAN) else None
        dur = (T(nxt) if nxt is not None else span[b][1] + 1.0) - T(a) + (3.6 if b == 16 else 0)
        nfr = max(1, len(glob.glob(os.path.join(ROOT, 'clips3d', 'burj', shot, 'f_*.png'))))
        speed = max(0.6, min(1.0, nfr / 30.0 / max(0.5, dur)))
        items = [dict(type='sky', horizon=1.4, sun=False, **SKY.get(shot, DAY)),
                 dict(type='clip', dir=f'clips3d/burj/{shot}', fps=30, speed=round(speed, 3), x=0.5, y=0.5, **({'instant': True} if k == 0 else {}))]
        if badge == 'SUB':
            items += [dict(type='img', path=os.path.join(ROOT, 'assets', 'brand', 'logos', lang + '.png'), x=0.3, y=0.36, s=0.24, sticker=False, anim='bounce', sound='ding'),
                      dict(type='subbutton', x=0.3, y=0.66, s=0.32, text=tr('SUBSCRIBE'), kf={'press': [(F(34, 0.05), 0), (F(34, 0.12), 1), (F(34, 0.2), 0), (F(34, 0.75), 0), (F(34, 0.85), 1)], 'bell': [(F(34, 0.0), 0), (F(34, 0.12), 1), (F(34, 0.24), 0), (F(34, 0.36), 1), (F(34, 0.48), 0), (F(34, 0.6), 1), (F(34, 0.72), 0), (F(34, 0.85), 1), (F(34, 0.98), 0)] + [(F(35, i / 8), i % 2) for i in range(9)]})]
        elif badge:
            big = badge in ('MYTH OR FACT?', 'MYTH!', 'WAIT, WHAT?')
            items.append(dict(type='punch', text=tr(badge), x=0.5, y=0.12, size=0.07 if big else 0.05, box='#ffbe0b' if big else '#111827',
                              color='#1b1712' if big else '#ffffff', rot=-3 if big else 0, at=A(a, 0.15), **({'sound': snd} if snd else {})))
        elif snd:
            items.append(dict(type='emoji', e={'boing': '😅', 'whoosh': '💨', 'record_scratch': '❗', 'ding': '✨'}.get(snd, '✨'), x=0.88, y=0.15, s=0.06, at=A(a, 0.3), sound=snd))
        if b == 16:   # quiz countdown during the pause after sentence 16
            items += [dict(type='emoji', e=e, x=0.86, y=0.3, s=0.13, at=F(16, 1.0, 0.2 + 1.1 * i), out=F(16, 1.0, 1.2 + 1.1 * i), anim='bounce', sound='tap')
                      for i, e in enumerate(['3️⃣', '2️⃣', '1️⃣'])]
        end = F(b, 1.0, 3.6 if b == 16 else 0.4)
        cam = {'z': [(A(a), 1.0), (end, 1.06 + 0.02 * (k % 3))], 'x': [(A(a), 0.0), (end, (-0.012, 0.012, 0.0)[k % 3])]}
        sc.append(dict(**({'at': A(a)} if k else {}), bg='#9fd3f5', pattern='none', sparkles=False, items=items, cam=cam, transition=TRANS[k % len(TRANS)] if k else 'cut'))
    return dict(format='long', mascots={}, music={'level': 0.1}, scenes=sc)


if __name__ == '__main__':
    lang = sys.argv[1] if len(sys.argv) > 1 else 'en'
    json.dump(build(lang), open(f'videos/burj_{lang}/scenes.json', 'w'), ensure_ascii=False, indent=0)
    print('ok', lang)
