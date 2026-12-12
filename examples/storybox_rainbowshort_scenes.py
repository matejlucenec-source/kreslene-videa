"""StoryBox Short "3 paints, 6 colours?" (native 9:16, ~36 s, own script; voiced: narrator Aoede, Kitty Leda, Puppy Puck).
    python3 examples/storybox_rainbowshort_scenes.py  -> videos/sbshort_rainbow_en/scenes.json + videos/sbshort_rainbow_cover/scenes.json
Hook (frame 0): Kitty, three paint pots, a blank page, '3 PAINTS. 6 COLOURS?'. Each mix is one quick shot (pour, stir, new colour),
the colour count climbs 3 -> 6, the viewer guesses purple, the rainbow paints itself, Puppy's oops makes brown, and the last line
("Do you have three paints?") leads back into the first ("You have three paints..."): the last frame matches frame 0, so it loops.
No subscribe ask, no logo (Made for Kids Short, VIRAL RULES D: the loop is the CTA).
"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
P = os.path.join(ROOT, 'videos', 'sbshort_rainbow_en')
RED, ORA, YEL, GRN, BLU, PUR, BRN = '#e63946', '#fb8500', '#ffd60a', '#52b788', '#3a86ff', '#8338ec', '#8b5a2b'
W = json.load(open(os.path.join(P, 'audio', 'vo.words.json')))

def wt(sent, word, nth=0):
    h = [w['s'] for w in W if w['sent'] == sent and w['w'].lower().strip('.,!?') == word.lower()]
    return h[min(nth, len(h) - 1)]
def E(sent): return max(w['e'] for w in W if w['sent'] == sent)

def room(): return dict(type='room', kind='room', instant=True)
def scene(t0, items, bg='#ffe8d6', **kw):
    d = dict(at=t0, bg=bg, pattern=kw.pop('pattern', 'none'), sparkles=False, items=items); d.update(kw); return d

def start_frame(t0, text):   # frame 0 and the last frame (loop): Kitty, three pots, blank page
    it = [room(), dict(type='easel', x=0.42, y=0.32, s=0.55, instant=True, kf={'paint': [(0, 0)]})]
    for j, c in enumerate((RED, YEL, BLU)): it.append(dict(type='paintpot', x=0.3 + j * 0.2, y=0.535, s=0.14, color=c, instant=True))
    it.append(dict(type='kitten', x=0.8, y=0.4, s=0.27, facing=-1, instant=True, kf={'wave': [(0, 1), (1.6, 0)], 'talk': [(0, 0)]}))
    if text: it.append(dict(type='punch', text='3 PAINTS. 6 COLOURS?', x=0.5, y=0.11, size=0.07, box=YEL, instant=True))
    return it

def mix_shot(t0, a, b, res, s_mix, reveal_t, who='kitten', label=None):
    it = [dict(type='mixbowl', x=0.5, y=0.45, s=0.6, a=a, b=b, result=res, instant=True,
               kf={'fill': [(0, 0.2), (1.2, 1)], 'stir': [(0, 0), (s_mix - t0, 1), (reveal_t - t0 + 0.4, 0)], 'mix': [(s_mix - t0, 0), (reveal_t - t0, 1)]}),
          dict(type='paintpot', x=0.22, y=0.27, s=0.16, color=a, facing=1, drop=1.6, instant=True, kf={'pour': [(0, 1), (0.9, 1), (1.2, 0)]}),
          dict(type='paintpot', x=0.78, y=0.27, s=0.16, color=b, facing=-1, drop=1.6, instant=True, kf={'pour': [(0, 0), (0.5, 1), (1.3, 1), (1.6, 0)]}, sound='slosh'),
          dict(type=who, x=0.2 if who == 'kitten' else 0.8, y=0.58, s=0.24, facing=1 if who == 'kitten' else -1, instant=True,
               kf={'happy': [(reveal_t - t0, 0), (reveal_t - t0 + 0.1, 1)], 'hop': [(reveal_t - t0, 0), (reveal_t - t0 + 0.1, 1)], 'talk': [(0, 1)]})]
    if label: it.append(dict(type='punch', text=label, x=0.5, y=0.12, size=0.11, box=res, at=reveal_t - t0 + 0.05))
    it.append(dict(type='confetti', at=reveal_t - t0 + 0.05))
    return it

def count_shot(t0, cols, n, missing=None, miss_t=None):
    it = [dict(type='sky', anim='fade', float=False, sfx=False, horizon=0.75, sun_x=0.85, sun_y=0.12, ground='#80b918', instant=True),
          dict(type='hills', y=0.7, color='#70a83b', color2='#80b918', instant=True)]
    pos = [(0.25, 0.36), (0.5, 0.36), (0.75, 0.36), (0.25, 0.56), (0.5, 0.56), (0.75, 0.56)]
    for j, c in enumerate(cols):
        x, y = pos[j]; it.append(dict(type='paintpot', x=x, y=y, s=0.15, color=c, instant=j < len(cols) - 1, at=0.05, anim='bounce', sound='pop'))
    it.append(dict(type='punch', text=str(n), x=0.5, y=0.16, size=0.18, box=cols[-1], at=0.1))
    if missing: it.append(dict(type='emoji', e='❓', x=pos[len(cols)][0], y=pos[len(cols)][1], s=0.12, at=miss_t - t0, sound='boing'))
    return it

def build():
    sc = []
    sc.append(scene(0, start_frame(0, True)))                                                        # 0 hook
    t = wt(0, 'can'); sc.append(scene(t, [dict(type='sky', anim='fade', float=False, sfx=False, horizon=0.8, sun_x=0.15, sun_y=0.12, ground='#80b918', instant=True),
        dict(type='easel', x=0.5, y=0.4, s=0.9, stand=False, instant=True, kf={'paint': [(0, 0), (wt(0, 'six') - t, 0), (E(0) - t + 0.3, 6)]}),
        dict(type='punch', text='6 COLOURS', x=0.5, y=0.15, size=0.1, box=PUR, at=wt(0, 'six') - t)], transition='zoom'))   # six colours
    t = wt(1, 'red'); it = [room()]
    for j, (c, w) in enumerate(((RED, 'red'), (YEL, 'yellow'), (BLU, 'blue'))):
        it.append(dict(type='paintpot', x=0.25 + j * 0.25, y=0.42, s=0.2, color=c, at=wt(1, w) - t - 0.1, anim='bounce', sound='pop'))
    it.append(dict(type='punch', text='3', x=0.5, y=0.16, size=0.18, box=BLU, at=wt(1, "three") - t))
    sc.append(scene(t, it, '#fff1e6', transition='whip'))                                             # red, yellow, blue: three
    t = wt(2, 'red'); sc.append(scene(t, mix_shot(t, RED, YEL, ORA, wt(2, 'stir'), wt(2, 'orange'), 'kitten', 'ORANGE!'), '#fff3b0', transition='slice'))
    t = wt(3, "that's"); sc.append(scene(t, count_shot(t, [RED, YEL, BLU, ORA], 4, True, wt(3, 'green')), transition='zoom'))
    t = wt(4, 'yellow'); sc.append(scene(t, mix_shot(t, YEL, BLU, GRN, wt(4, 'stir'), wt(4, 'green'), 'kitten', 'GREEN!'), '#caffbf', transition='whip'))
    t = wt(5, 'five'); sc.append(scene(t, count_shot(t, [RED, YEL, BLU, ORA, GRN], 5, True, wt(5, 'purple')), transition='slice'))
    t = wt(6, 'quick')                                                                               # guess: red + blue = ?
    sc.append(scene(t, [dict(type='mixbowl', x=0.5, y=0.42, s=0.6, a=RED, b=BLU, result=PUR, instant=True, color='#ffd60a', kf={'stir': [(0, 0)]}),
        dict(type='text', text='RED + BLUE = ?', x=0.5, y=0.15, size=0.1, color='#1b1712', box='#ffffff', at=0.1),
        dict(type='emoji', e='🤔', x=0.8, y=0.62, s=0.14, at=E(6) - t, sound='boing'),
        dict(type='punch', text='?', x=0.2, y=0.62, size=0.16, box=PUR, at=E(6) - t + 0.6, sound='tick')], '#e0c3fc', transition='zoom',
        cam={'z': [(0, 1.0), (5, 1.12)]}))
    t = wt(7, 'purple') - 0.25; sc.append(scene(t, mix_shot(t, RED, BLU, PUR, t, t + 0.25, 'kitten', 'PURPLE!'), '#f3e8ff', transition='slice'))
    t = wt(8, 'six'); sc.append(scene(t, [room(), dict(type='easel', x=0.5, y=0.3, s=0.75, instant=True, kf={'paint': [(0, 0), (E(8) - t, 6)]}),
        dict(type='kitten', x=0.22, y=0.55, s=0.26, instant=True, kf={'happy': [(0, 1)], 'hop': [(1.5, 0), (1.6, 1)]}),
        dict(type='puppy', x=0.78, y=0.55, s=0.26, facing=-1, instant=True, kf={'happy': [(0, 1)], 'hop': [(1.5, 0), (1.6, 1)]}),
        dict(type='confetti', at=wt(8, 'rainbow') - t)], '#fde2e4', transition='zoom'))
    t = wt(9, 'oops'); sc.append(scene(t, [dict(type='desk', x=0.5, y=0.58, s=1.2, instant=True),
        dict(type='mixbowl', x=0.5, y=0.44, s=0.55, a=GRN, b=PUR, result=BRN, color='#adb5bd', instant=True, kf={'fill': [(0, 0.3), (1.5, 1)], 'mix': [(0.4, 0), (wt(9, 'brown') - t, 1)]}),
        *[dict(type='paintpot', x=x, y=0.22, s=0.13, color=c, facing=1 if x < 0.5 else -1, drop=1.4, instant=True, kf={'pour': [(0, 0), (0.4 + 0.2 * j, 1), (2.0, 1), (2.4, 0)]}) for j, (c, x) in enumerate(((ORA, 0.2), (GRN, 0.5), (PUR, 0.8)))],
        dict(type='puppy', x=0.84, y=0.5, s=0.22, facing=-1, instant=True, kf={'talk': [(0, 1)], 'wave': [(0, 1), (1, 0)]}),
        dict(type='text', text='BROWN!', x=0.5, y=0.15, size=0.1, color='#ffffff', box=BRN, at=wt(9, 'brown') - t)], '#f5ebe0', transition='whip',
        shake_at=[0.05], ))
    t = wt(10, 'now'); sc.append(scene(t, start_frame(t, False), transition='zoom'))                  # back to frame 0 -> loop
    sc[0].pop('at')
    return sc

def main():
    sc = build()
    proj = dict(format='short', captions=True, caption_color='#7bdff2', caption_y=0.66, music={'level': 0.3}, sting=[0.0], tail=0.3, scenes=sc)
    json.dump(proj, open(os.path.join(P, 'scenes.json'), 'w'), ensure_ascii=False)
    # cover (for Instagram/TikTok upload): a different moment than the long thumbnail: the purple pour + big question
    cov = [dict(dur=3.0, bg='#e0c3fc', pattern='none', sparkles=False, items=[
        dict(type='mixbowl', x=0.5, y=0.5, s=0.66, a=RED, b=BLU, result=PUR, instant=True, color='#ffd60a', kf={'stir': [(0, 1)], 'mix': [(0, 0.45)]}),
        dict(type='paintpot', x=0.24, y=0.3, s=0.18, color=RED, facing=1, drop=1.5, instant=True, kf={'pour': [(0, 1)]}),
        dict(type='paintpot', x=0.76, y=0.3, s=0.18, color=BLU, facing=-1, drop=1.5, instant=True, kf={'pour': [(0, 1)]}),
        dict(type='kitten', x=0.25, y=0.67, s=0.26, instant=True, kf={'wave': [(0, 1)]}),
        dict(type='puppy', x=0.75, y=0.67, s=0.26, facing=-1, instant=True, kf={'happy': [(0, 1)]}),
        dict(type='punch', text='RED + BLUE = ?', x=0.5, y=0.15, size=0.1, box=YEL, instant=True)])]
    out = os.path.join(ROOT, 'videos', 'sbshort_rainbow_cover'); os.makedirs(out, exist_ok=True)
    json.dump(dict(format='short', silent=True, captions=False, scenes=cov), open(os.path.join(out, 'scenes.json'), 'w'), ensure_ascii=False)
    print(len(sc), 'scenes')

if __name__ == '__main__':
    main()
