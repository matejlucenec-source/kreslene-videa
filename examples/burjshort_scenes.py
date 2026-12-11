"""Native 9:16 Short 'Burj Khalifa: the tip was built inside' (fully 3D), both languages: python3 examples/burjshort_scenes.py en|sk
Vertical Blender shots (burj3d.py --vertical -> clips3d/burjv/<shot>); captions sit in the middle band, badges at the top.
The last line ('...still the very top') leads back into the first (loop); no end card, tail 0.3 s.
"""
import json, os, sys, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DAY = dict(top='#5aa9e6', mid='#9fd3f5', bottom='#e3f4fd')
SKY = {'heat': dict(top='#f77f00', mid='#fcbf49', bottom='#fff3b0'), 'night': dict(top='#0b0d1f', mid='#1d2b53', bottom='#3a4a7a', stars=True)}
TR = {'[ 4,000+ T ]': '[ 4 000+ T ]', '[ 828 M ]': '[ 828 M ]', '[ 8 LIFTS ]': '[ 8 ZDVIHOV ]', 'FOLLOW': 'ODBERAŤ', '[ 600 M ]': '[ 600 M ]',
      '[ 50 °C ]': '[ 50 °C ]', '[ ~200 PILES ]': '[ ~200 PILÓT ]', 'BUILT INSIDE?!': 'POSTAVENÁ VNÚTRI?!'}
PLAN = [(0, 'telescope', 'BUILT INSIDE?!', 'record_scratch'), (0.55, 'spireinside', None, 'whoosh'), (1, 'orbit', '[ 828 M ]', 'ding'), (2, 'growtall', '[ 4,000+ T ]', 'thud'),
        (3, 'spireinside', None, None), (3.5, 'jack8', None, None), (4, 'telescope', None, 'whoosh'), (5, 'jack8', '[ 8 LIFTS ]', 'tick'), (6, 'orbit', 'SUB', None),
        (7, 'pumpup', '[ 600 M ]', 'ding'), (8, 'ice', None, None), (9, 'heat', '[ 50 °C ]', 'steam'), (10, 'piles', '[ ~200 PILES ]', 'pop'),
        (11, 'hook', None, 'whoosh')]


def build(lang='en'):
    tr = (lambda s: s) if lang == 'en' else (lambda s: TR.get(s, s))
    words = json.load(open(f'videos/burjshort_{lang}/audio/vo.words.json', encoding='utf8'))
    span = {}
    for w in words: a, b = span.get(w['sent'], (w['s'], w['e'])); span[w['sent']] = (min(a, w['s']), max(b, w['e']))
    F = lambda n, frac=0.0, plus=0.0: {'sent': n, 'plus': round((span[n][1] - span[n][0]) * frac + plus, 3)}
    S = lambda n: {'sent': n}
    sc = []
    def T(v):   # a plan position: sentence number, or sentence + fraction of it (a second shot inside one long sentence)
        n_ = int(v); fr_ = v - n_; return span[n_][0] + (span[n_][1] - span[n_][0]) * fr_
    def A(v):
        n_ = int(v); fr_ = v - n_; return S(n_) if fr_ == 0 else F(n_, fr_)
    for k, (v, shot, badge, snd) in enumerate(PLAN):
        n = int(v)
        dur = (T(PLAN[k + 1][0]) if k + 1 < len(PLAN) else span[n][1] + 0.3) - T(v)
        nfr = max(1, len(glob.glob(os.path.join(ROOT, 'clips3d', 'burjv', shot, 'f_*.png'))))
        speed = max(0.6, min(1.0, nfr / 30.0 / max(0.5, dur)))
        items = [dict(type='sky', horizon=1.4, sun=False, **SKY.get(shot, DAY)),
                 dict(type='clip', dir=f'clips3d/burjv/{shot}', fps=30, speed=round(speed, 3), x=0.5, y=0.5, **({'instant': True} if k == 0 else {}))]
        if badge == 'SUB':
            items += [dict(type='img', path=os.path.join(ROOT, 'assets', 'brand', 'logos', lang + '.png'), x=0.5, y=0.2, s=0.36, sticker=False, anim='bounce', sound='ding'),
                      dict(type='subbutton', x=0.5, y=0.76, s=0.5, text=tr('FOLLOW'), kf={'press': [(F(n, 0.6), 0), (F(n, 0.7), 1)], 'bell': [(F(n, 0.7), 0), (F(n, 0.9), 1)]})]
        elif badge:
            big = badge == 'BUILT INSIDE?!'
            items.append(dict(type='punch', text=tr(badge), x=0.5, y=0.12, size=0.085 if big else 0.07, box='#ffbe0b' if big else '#111827',
                              color='#1b1712' if big else '#ffffff', rot=-3 if big else 0, **({'instant': True} if k == 0 else {'at': F(n, 0.1) if v == n else A(v)}), **({'sound': snd} if snd else {})))
        elif snd:
            items.append(dict(type='emoji', e='💨', x=0.85, y=0.12, s=0.09, at=F(n, 0.2) if v == n else A(v), sound=snd))
        end = F(n, 1.0, 0.3)
        cam = {'z': [(A(v), 1.0), (end, 1.07)]}
        sc.append(dict(**({'at': A(v)} if k else {}), bg='#9fd3f5', pattern='none', sparkles=False, items=items, cam=cam, transition=('cut', 'whip', 'zoom')[k % 3] if k else 'cut'))
    return dict(format='short', mascots={}, music={'level': 0.08}, tail=0.3, scenes=sc)


if __name__ == '__main__':
    lang = sys.argv[1] if len(sys.argv) > 1 else 'en'
    json.dump(build(lang), open(f'videos/burjshort_{lang}/scenes.json', 'w'), ensure_ascii=False, indent=0)
    print('ok', lang)
