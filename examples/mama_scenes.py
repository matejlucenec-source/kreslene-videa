"""StoryBox game 'Where is my Mommy?': a baby animal must find its mom among three. Silent (music + sound effects)."""
import json, os, random
LOGO = '/home/claude/kreslene-videa/assets/brand/logos/animals.png'
P = [('🐔', '#ffd166'), ('🦆', '#8ecae6'), ('🐄', '#b7e4c7'), ('🐷', '#ffc8dd'), ('🐑', '#a2d2ff'), ('🐴', '#ffb703'), ('🐶', '#ffcad4'),
     ('🐱', '#cdb4db'), ('🐘', '#bde0fe'), ('🦁', '#ffbe0b'), ('🐒', '#90be6d'), ('🐧', '#caf0f8'), ('🐻', '#e9c46a'), ('🦒', '#ffe8a3'),
     ('🐸', '#b5e48c'), ('🐰', '#ffd6e0'), ('🦊', '#ffd8be'), ('🐢', '#99d98c'), ('🐬', '#90e0ef'), ('🦓', '#e9ecef')]
FINN = '🦊'

def build(fmt, pairs, dur, seed=3):
    short = fmt == 'short'; R = random.Random(seed)
    mom_s, baby_s = (0.22, 0.12) if short else (0.17, 0.085)
    mom_y, baby_y = (0.4, 0.76) if short else (0.4, 0.8)
    xs = (0.2, 0.5, 0.8) if short else (0.24, 0.5, 0.76)
    sc = [dict(dur=4.0, bg='#ffd6e0', pattern='rays', items=[
        dict(type='img', path=LOGO, x=0.5, y=0.36 if short else 0.42, s=0.62 if short else 0.3, sticker=False, anim='bounce'),
        dict(type='punch', text='WHERE IS MY MOMMY?', x=0.5, y=0.72 if short else 0.85, size=0.075 if short else 0.05, box='#ffbe0b', at=1.0, sound='boing')])]
    names = [e for e, _ in P]
    for k, (e, bg) in enumerate(pairs):
        others = [x for x in names if x != e]; R.shuffle(others)
        moms = others[:2] + [e]; R.shuffle(moms); right = moms.index(e)
        rv = dur * 0.6   # reveal time
        items = []
        for i, m in enumerate(moms):
            it = dict(type='emoji', e=m, x=xs[i], y=mom_y, s=mom_s, at=0.25 + 0.3 * i, anim='bounce', sound='pop')
            if i != right: it['out'] = rv
            items.append(it)
        items += [
            dict(type='emoji', e=e, x=0.5, y=baby_y, s=baby_s, at=1.3, anim='drop', sound='boing', wobble=6, wobble_hz=5,
                 xs=[[rv, 0.5], [rv + 0.8, xs[right]]], ys=[[rv, 0.0], [rv + 0.8, (mom_y + mom_s * (0.95 if short else 1.25)) - baby_y]]),
            dict(type='punch', text='MAMA?', x=0.5 + (0.22 if short else 0.13), y=baby_y - (0.07 if short else 0.11), size=0.055 if short else 0.035, box='#ffffff', at=1.7, out=rv),
            dict(type='punch', text='3', x=0.5, y=0.12 if short else 0.13, size=0.12 if short else 0.08, box='#ff4d6d', at=dur * 0.28, out=dur * 0.38, sound='tap'),
            dict(type='punch', text='2', x=0.5, y=0.12 if short else 0.13, size=0.12 if short else 0.08, box='#ffbe0b', at=dur * 0.38, out=dur * 0.48, sound='tap'),
            dict(type='punch', text='1', x=0.5, y=0.12 if short else 0.13, size=0.12 if short else 0.08, box='#06d6a0', at=dur * 0.48, out=dur * 0.58, sound='tap'),
            dict(type='emoji', e='❤️', x=xs[right], y=mom_y - mom_s * (0.55 if short else 0.85), s=mom_s * 0.45, at=rv + 0.8, anim='pop', sound='ding', wobble=10),
            dict(type='confetti', at=rv + 0.8),
            dict(type='emoji', e=FINN, x=0.1 if short else 0.07, y=0.9 if short else 0.86, s=0.16 if short else 0.08, rot=-8, at=0.2, sfx=False,
                 wobble=14, wobble_hz=7),
        ]
        sc.append(dict(dur=dur, bg=bg, pattern=['dots', 'rays', 'grid', 'stripes'][k % 4], transition=['wipe', 'zoom', 'slice', 'whip'][k % 4], items=items))
    sc.append(dict(dur=3.5, bg='#ffd6e0', pattern='rays', items=[dict(type='punch', text='ALL TOGETHER!', x=0.5, y=0.15, size=0.08 if short else 0.055, box='#ffbe0b', sound='choir'),
        *[dict(type='emoji', e=e, x=0.12 + 0.19 * (i % 5) if short else 0.1 + 0.1 * (i % 9), y=(0.35 + 0.13 * (i // 5)) if short else (0.4 + 0.2 * (i // 9)),
               s=0.13 if short else 0.07, at=0.1 * i, anim='bounce', sfx=False) for i, (e, _) in enumerate(pairs[:15 if short else 18])],
        dict(type='confetti', at=0.5)]))
    return dict(format=fmt, silent=True, music={'level': 0.42}, sting=[0.0], scenes=sc)

if __name__ == '__main__':
    for d in ('mama_long', 'mama_short'): os.makedirs(d, exist_ok=True)
    json.dump(build('long', P, 9.0), open('mama_long/scenes.json', 'w'), ensure_ascii=False)
    json.dump(build('short', [P[1], P[6], P[9], P[11], P[15]], 8.0, seed=7), open('mama_short/scenes.json', 'w'), ensure_ascii=False)
    print('ok')
