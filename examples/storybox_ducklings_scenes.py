"""StoryBox ep. "Mama Duck counts her ducklings" (count to 5), native vertical Short, silent (music + sound only).
    python3 examples/storybox_ducklings_scenes.py   -> videos/sb_ducklings/scenes.json and videos/sb_ducklings_cover/scenes.json
Learning goal: counting 1-5. Frame 0: Mama Duck at the pond, asking where her babies are. Each duckling pops out of a different
hiding place (bush, tree, hill, flower, reeds), hops into the line and gets its number. Mid-video (~50 %): StoryBox logo + "See you
next time!" style friendly line (no subscribe ask: Made for Kids). Ending: all five counted again 1-2-3-4-5, then the question again
so the Short loops.
"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
LOGO = os.path.join(ROOT, 'assets', 'brand', 'logos', 'animals.png')
NUM_COL = ['#ff4d6d', '#ffbe0b', '#06d6a0', '#3a86ff', '#8338ec']
LINE_X = [0.12, 0.31, 0.5, 0.69, 0.88]; LINE_Y = 0.71

def set_items(extra_trees=True):
    it = [dict(type='sky', anim='fade', float=False, sfx=False, horizon=0.62, sun_x=0.82, sun_y=0.12, ground='#80b918', instant=True),
          dict(type='hills', y=0.56, color='#70a83b', color2='#80b918', instant=True),
          dict(type='sea', y=0.84, color='#4cc9f0', instant=True)]
    if extra_trees:
        it += [dict(type='tree', x=0.1, y=0.47, s=0.26, instant=True), dict(type='tree', x=0.9, y=0.5, s=0.2, kind='pine', instant=True)]
    return it

def mama(x, y, s, **kw):
    return dict(type='duck', x=x, y=y, s=s, facing=kw.pop('facing', 1), instant=True, **kw)

def build():
    scenes = []
    # 1) hook: Mama Duck looks around, big question on frame 0
    scenes.append(dict(dur=4.5, bg='#8ecae6', pattern='none', sparkles=False, items=set_items() + [
        mama(0.5, 0.52, 0.5, kf={'talk': [(0, 1), (1.6, 1), (1.8, 0), (2.6, 0), (2.8, 1), (3.6, 1), (3.8, 0)]}, xs=[(0, 0.42), (2.2, 0.58), (4.4, 0.46)]),
        dict(type='punch', text='WHERE ARE MY BABIES?', x=0.5, y=0.15, size=0.062, box='#ffbe0b', instant=True)]))
    # 2) counting: one scene, ducklings pop out of hiding places one by one; each gets its number
    hide = [dict(type='tree', x=0.16, y=0.5, s=0.24), dict(type='tree', x=0.86, y=0.5, s=0.22, kind='pine'), None, None, None]
    T0, STEP = 1.0, 3.2
    items = set_items(extra_trees=False) + [h for h in hide if h] + [mama(0.5, 0.48, 0.42, kf={'happy': [(0, 0), (T0 + STEP * 4.6, 0), (T0 + STEP * 4.8, 1)]})]
    starts = [(0.16, 0.5), (0.86, 0.52), (0.5, 0.62), (0.05, 0.75), (0.95, 0.75)]   # where each duckling appears
    for k in range(5):
        ta = T0 + STEP * k
        sx, sy = starts[k]
        items.append(dict(type='duck', baby=True, x=sx, y=sy, s=0.2, phase=0.2 * k, at=ta, anim='bounce', sound='boing',
                          xs=[(ta, sx), (ta + 1.2, LINE_X[k])], ys=[(ta, 0.0), (ta + 1.2, LINE_Y - sy)],
                          kf={'hop': [(ta, 1), (ta + 1.2, 1), (ta + 1.5, 0)], 'wave': [(ta + 1.4, 1), (ta + 2.2, 0)]}))
        items.append(dict(type='punch', text=str(k + 1), x=0.5, y=0.16, size=0.17, box=NUM_COL[k], at=ta + 1.3, out=ta + STEP - 0.05))
    dur2 = T0 + STEP * 5 + 1.0
    scenes.append(dict(dur=dur2, bg='#8ecae6', pattern='none', sparkles=False, transition='wipe', items=items))
    # (mid-video logo is inserted between duckling 3 and 4 below, as its own short beat)
    # 3) finale: all five hop, count again together, question returns (loop)
    fin = set_items() + [mama(0.5, 0.48, 0.42, kf={'happy': [(0, 1)], 'talk': [(3.4, 0), (3.6, 1)]})]
    for k in range(5):
        fin.append(dict(type='duck', baby=True, x=LINE_X[k], y=LINE_Y, s=0.2, phase=0.15 * k, instant=True,
                        kf={'hop': [(0.3 + 0.55 * k, 0), (0.35 + 0.55 * k, 1), (0.9 + 0.55 * k, 1), (1.0 + 0.55 * k, 0)], 'happy': [(0, 1)]}))
    fin.append(dict(type='punch', text='1 2 3 4 5!', x=0.5, y=0.16, size=0.11, box='#ffbe0b', at=0.3, out=3.2))
    fin.append(dict(type='confetti', at=3.0))
    fin.append(dict(type='punch', text='FIVE DUCKLINGS!', x=0.5, y=0.16, size=0.08, box='#06d6a0', at=3.25))
    scenes.append(dict(dur=5.5, bg='#8ecae6', pattern='none', sparkles=False, transition='zoom', items=fin))
    return scenes

def logo_beat():
    return dict(dur=2.4, bg='#d8f0ff', pattern='rays', sparkles=True, transition='zoom', items=[
        dict(type='img', path=LOGO, x=0.5, y=0.4, s=0.62, sticker=False, anim='bounce', sound='ding'),
        dict(type='kitten', x=0.2, y=0.74, s=0.2, at=0.3, kf={'wave': [(0.3, 1)]}),
        dict(type='bunny', x=0.5, y=0.76, s=0.2, at=0.45, kf={'happy': [(0, 1)]}),
        dict(type='puppy', x=0.8, y=0.74, s=0.2, facing=-1, at=0.6, kf={'wave': [(0.6, 1)]})])

def main():
    sc = build()
    # split the counting scene so the logo beat lands mid-video (after duckling 3): scene 2a (ducklings 1-3), logo, 2b (4-5)
    count = sc[1]; T0, STEP = 1.0, 3.2; cut = T0 + STEP * 3
    a = dict(count, dur=cut, items=[i for i in count['items'] if not (i.get('at') is not None and i['at'] >= cut)])
    b_items = []
    for i in count['items']:
        at = i.get('at')
        if at is None:
            b_items.append(i); continue
        if at < cut:   # ducklings 1-3 already sit in the line: show them there from the start
            if i['type'] == 'duck':
                k = [d for d in count['items'] if d['type'] == 'duck' and d.get('baby')].index(i)
                b_items.append(dict(type='duck', baby=True, x=LINE_X[k], y=LINE_Y, s=0.2, phase=0.2 * k, instant=True))
            continue
        j = dict(i); j['at'] = at - cut + 0.6
        for key in ('xs', 'ys'):
            if key in j: j[key] = [(t - cut + 0.6, v) for t, v in j[key]]
        if 'kf' in j: j['kf'] = {kk: [(t - cut + 0.6, v) for t, v in vv] for kk, vv in j['kf'].items()}
        if 'out' in j: j['out'] = j['out'] - cut + 0.6
        b_items.append(j)
    for i in b_items:   # Mama's happy keyframes follow the shift
        if i['type'] == 'duck' and not i.get('baby') and 'kf' in i: i['kf'] = {'happy': [(0, 0), (STEP * 1.6 + 0.6, 0), (STEP * 1.8 + 0.6, 1)]}
    b = dict(count, dur=count['dur'] - cut + 0.6, items=b_items, transition='zoom')
    scenes = [sc[0], a, logo_beat(), b, sc[2]]
    proj = dict(format='short', silent=True, captions=False, music={'level': 0.42}, sting=[0.0], scenes=scenes)
    out = os.path.join(ROOT, 'videos', 'sb_ducklings'); os.makedirs(out, exist_ok=True)
    json.dump(proj, open(os.path.join(out, 'scenes.json'), 'w'), ensure_ascii=False)
    # cover: one still scene (drawn, no Nori; StoryBox has its own cast)
    cov = [dict(dur=3.0, bg='#8ecae6', pattern='none', sparkles=False, items=set_items() + [
        mama(0.5, 0.5, 0.52, kf={'happy': [(0, 1)]}),
        *[dict(type='duck', baby=True, x=LINE_X[k], y=0.74, s=0.17, phase=0.3 * k, instant=True, kf={'happy': [(0, 1)]}) for k in range(5)],
        dict(type='punch', text='COUNT THE DUCKLINGS!', x=0.5, y=0.17, size=0.07, box='#ffbe0b', instant=True)])]
    out2 = os.path.join(ROOT, 'videos', 'sb_ducklings_cover'); os.makedirs(out2, exist_ok=True)
    json.dump(dict(format='short', silent=True, captions=False, scenes=cov), open(os.path.join(out2, 'scenes.json'), 'w'), ensure_ascii=False)
    print('total', round(sum(s['dur'] for s in scenes), 1), 's')

if __name__ == '__main__':
    main()
