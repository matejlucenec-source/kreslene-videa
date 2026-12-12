"""Native vertical Short: 'Do not put your wet phone in rice' (EN + SK): python3 examples/riceshort_scenes.py en|sk
Source: Apple support 102643. Frame 0: the wet phone dropping into a bowl of rice + NO RICE! + Nori recoils (nono).
Loop: '...next time your phone takes a swim' (phone splashes into water) -> line 0 (phone into rice).
Pictures in the top band (y < 0.47), captions in the middle, Nori in the bottom band.
New props (props2.py): wetphone, ricebowl, hairdryer, timer, splash."""
import json, sys
TR = {'NO RICE!': 'ŽIADNA RYŽA!', '30 MIN': '30 MIN', '24 H': '24 HOD'}

def build(lang='en'):
    tr = (lambda s: s) if lang == 'en' else (lambda s: TR.get(s, s)); shirt = '#1fd5ff' if lang == 'en' else '#ffbe0b'
    W_ = json.load(open(f'videos/riceshort_{lang}/audio/vo.words.json', encoding='utf8'))
    span = {}
    for w in W_: a, b = span.get(w['sent'], (w['s'], w['e'])); span[w['sent']] = (min(a, w['s']), max(b, w['e']))
    def F(n, frac=0.0, plus=0.0): a, b = span[n]; return {'sent': n, 'plus': round((b - a) * frac + plus, 3)}
    S = lambda n: {'sent': n}
    M = lambda **k: dict(type='mascot', **{'x': 0.5, 'y': 0.99, 's': 0.34, **k})
    E = lambda e, x, y, s, **k: dict(type='emoji', e=e, x=x, y=y, s=s, **k)
    PU = lambda text, y=0.075, size=0.075, **k: dict(type='punch', text=tr(text), x=0.5, y=y, size=size, **{'box': '#ffbe0b', 'rot': -3, **k})
    PH = lambda **k: dict(type='wetphone', **{'x': 0.5, 'y': 0.25, 's': 0.3, **k})
    X = lambda at, cx=0.5, cy=0.25, r=0.13: [dict(type='draw', kind='path', pts=[[cx - r, cy - r * 0.56], [cx + r, cy + r * 0.56]], color='#e63946', width=0.016, dur=0.25, at=at, sound='record_scratch'),
                                              dict(type='draw', kind='path', pts=[[cx + r, cy - r * 0.56], [cx - r, cy + r * 0.56]], color='#e63946', width=0.016, dur=0.25, at={**at, 'plus': at['plus'] + 0.2})]
    sc = []
    def add(at, items, bg, **k):
        n = at['sent'] if at else 0
        cam = k.pop('cam', None) or {'z': [(S(n), 1.0), (F(n, 1.0), 1.08)]}
        sc.append(dict(**({'at': at} if at is not None else {}), bg=bg, pattern=k.pop('pattern', 'none'), sparkles=k.pop('sparkles', False), items=items, cam=cam, **k))
    C = 'cut'
    # 0: frame 0 = the mistake itself, mid-action
    add(None, [dict(type='ricebowl', x=0.5, y=0.33, s=0.62, instant=True),
               PH(y=0.2, s=0.24, angle=-12, wet=1, instant=True, ys=[(None, 0.0), (F(0, 0.6), 0.08)]),
               dict(type='ricebowl', x=0.5, y=0.33, s=0.62, front=True, instant=True),
               PU('NO RICE!', y=0.15, size=0.09, instant=True, box='#e63946', color='#ffffff'), M(pose='nono', expr='wow', instant=True, sound='record_scratch')], '#3a0ca3', zoom=0.05)
    # 1: Apple says so; Nori admits he did it too
    add(S(1), [PH(y=0.24, s=0.34, wet=1, alert=1, wobble=1), M(pose='shrug', expr='sad', at=F(1, 0.5), sound='boing')], '#4361ee', transition='whip',
        cam={'z': [(S(1), 1.0), (F(1, 1.0), 1.22)], 'x': [(S(1), -0.02), (F(1, 1.0), 0.02)]})
    # 2: grains jump into the port, red glow
    add(S(2), [PH(y=0.2, s=0.28, angle=0, wet=1, kf={'damage': [(F(2, 0.5), 0), (F(2, 0.85), 1)]}),
               dict(type='ricebowl', x=0.5, y=0.42, s=0.45, kf={'jump': [(F(2, 0.1), 0), (F(2, 0.6), 1)]}, to=[0.5, 0.3]),
               M(pose='point', look=-1, expr='wow', sound='boing')], '#7209b7', transition=C,
        cam={'z': [(S(2), 1.0), (F(2, 1.0), 1.12)]})
    # 3: not the only mistake
    add(S(3), [dict(type='ricebowl', x=0.27, y=0.3, s=0.34), dict(type='hairdryer', x=0.72, y=0.24, s=0.3, facing=-1), dict(type='steamburst', x=0.5, y=0.14, s=0.12, sound='steam'), M(pose='up', expr='angry')], '#9d0208', pattern='rays', transition='zoom')
    # 4: no hair dryer / compressed air (crossed out) ... no cotton swab in the port
    add(S(4), [PH(x=0.66, y=0.25, s=0.28, wet=1), dict(type='hairdryer', x=0.28, y=0.22, s=0.36, kf={'blow': [(S(4), 1)]})] + X(F(4, 0.25), 0.45, 0.24)
        + [M(pose='nono', expr='angry')], '#f77f00', transition='whip')
    add(F(4, 0.62), [PH(y=0.2, s=0.34, wet=1, angle=0), E('🚫', 0.5, 0.38, 0.12, sound='ding'), M(pose='nono', expr='smug')], '#d62828', transition=C,
        cam={'z': [(F(4, 0.62), 1.15), (F(4, 1.0), 1.3)], 'y': [(F(4, 0.62), 0.06), (F(4, 1.0), 0.08)]})
    # 5: so what works?
    add(S(5), [dict(type='scroll', x=0.5, y=0.25, s=0.45, kf={'open': [(S(5), 0), (F(5, 0.8), 1)]}), E('❓', 0.82, 0.16, 0.1), M(pose='shrug', expr='happy')], '#2a9d8f', transition='zoom')
    # 6: tap against your hand, port down, water drips out
    add(S(6), [PH(y=0.19, s=0.32, wet=1, angle=0, kf={'tap': [(F(6, 0.1), 0), (F(6, 0.3), 1)]}, sound='tick'), M(pose='present', expr='grin')], '#0077b6', transition='whip')
    # 7: dry place with airflow
    add(S(7), [dict(type='desk', x=0.5, y=0.36, s=0.75), PH(y=0.23, s=0.27, wet=1, kf={'dry': [(F(7, 0.2), 0), (F(7, 1.0), 1)]}), M(pose='point', look=-1, expr='happy')], '#e9d8a6', transition=C)
    # 8: at least 30 minutes ... up to 24 hours
    add(S(8), [dict(type='timer', x=0.5, y=0.22, s=0.3, label=tr('30 MIN'), kf={'run': [(S(8), 0), (F(8, 0.45), 1)]}, sound='tick'), M(pose='up', expr='smug')], '#06d6a0', transition='zoom')
    add(F(8, 0.5), [dict(type='timer', x=0.5, y=0.22, s=0.3, color='#3a86ff', label=tr('24 H'), turns=2, kf={'run': [(F(8, 0.5), 0), (F(8, 1.0), 1)]}, sound='ding'), M(pose='hips', expr='wow')], '#023e8a', transition=C)
    # 9: next time your phone takes a swim -> splash -> loops into frame 0
    add(S(9), [dict(type='splash', x=0.5, y=0.36, s=0.5, kf={'splash': [(F(9, 0.45), 0), (F(9, 1.0), 1)]}),
               PH(y=0.07, s=0.22, angle=20, wet=0, ys=[(S(9), 0.0), (F(9, 0.5), 0.27)], sound='whoosh'), M(pose='up', expr='wow')], '#3a0ca3', transition='whip')
    # loop tail: the last ~0.3 s already show frame 0 (minus its sounds), so the replay has no visible jump
    f0 = [{k: v for k, v in it.items() if k != 'sound'} for it in sc[0]['items']]
    add(F(9, 1.0, 0.02), f0, '#3a0ca3', transition=C, cam={'z': [(F(9, 1.0, 0.02), 1.0)]}, zoom=0.05)
    mascots = {'host': {'shirt': shirt, 'hair': '#2b1a12'}}
    return dict(format='short', mascots=mascots, music={'level': 0.08}, tail=0.3, scenes=sc)

if __name__ == '__main__':
    lang = sys.argv[1] if len(sys.argv) > 1 else 'en'
    json.dump(build(lang), open(f'videos/riceshort_{lang}/scenes.json', 'w'), ensure_ascii=False, indent=0)
    print('ok', lang)
