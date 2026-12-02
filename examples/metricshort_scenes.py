"""Native vertical Short (1080x1920), its own script: 'Pirates might be part of the reason America still measures in inches.'
Run from the repo root after voice.py:  python3 examples/metricshort_scenes.py   -> videos/metricshort_en/scenes.json
Rules (owner, 2026-12-02): a real 9:16 Reel, not a crop of the long video; frame 0 is already moving with the hook's picture and a
sound hit; a new picture every 2-3 s; no end card or cover frame, and the last line leads straight back into the first (loop).
Captions sit in the middle (y 0.53): pictures in the top band (0.08-0.45), Nori in the bottom band."""
import json

TR = {'PIRATES?!': 'PIRÁTI?!', '≈ 100 YEARS': '≈ 100 ROKOV', 'PLOT TWIST': 'PREKVAPENIE'}

def build(lang='en'):
    tr = (lambda s: s) if lang == 'en' else (lambda s: TR.get(s, s)); shirt = '#1fd5ff' if lang == 'en' else '#ffbe0b'
    W_ = json.load(open(f'videos/metricshort_{lang}/audio/vo.words.json', encoding='utf8'))
    span = {}
    for w in W_: a, b = span.get(w['sent'], (w['s'], w['e'])); span[w['sent']] = (min(a, w['s']), max(b, w['e']))
    def F(n, frac=0.0, plus=0.0): a, b = span[n]; return {'sent': n, 'plus': round((b - a) * frac + plus, 3)}
    S = lambda n, plus=0: {'sent': n, 'plus': plus}
    M = lambda **k: dict(type='mascot', **{'x': 0.5, 'y': 0.99, 's': 0.34, **k})
    E = lambda e, x, y, s, **k: dict(type='emoji', e=e, x=x, y=y, s=s, **k)
    P = lambda text, x, y, size=0.08, **k: dict(type='punch', text=tr(text), x=x, y=y, size=size, **{'box': '#ffffff', **k})
    SEA = lambda **k: dict(type='sky', anim='fade', float=False, sfx=False, **{'horizon': 0.36, 'sea': True, 'sun': False, 'top': '#0b0d1f', 'mid': '#1d3557', 'bottom': '#457b9d', 'ground': '#14213d', **k})
    sc = [
     # 0 hook, moving on frame 0
     dict(bg='#1d3557', pattern='none', sparkles=True, zoom=0.08, items=[SEA(instant=True),
          E('🏴‍☠️', 0.5, 0.25, 0.6, instant=True, wobble=8, wobble_hz=2.5, sound='whoosh'), P('PIRATES?!', 0.5, 0.07, 0.1, instant=True, rot=-4, box='#ffbe0b'),
          E('📏', 0.8, 0.4, 0.2, at=F(0, 0.7), spin=40, sound='boing'), M(expr='wow', pose='up', instant=True)]),
     # 1-2 Dombey sails with a meter and a kilogram
     dict(at=S(1), bg='#00b4d8', pattern='none', sparkles=False, transition='cut', items=[SEA(top='#48cae4', mid='#90e0ef', bottom='#caf0f8', ground='#0077b6', sun=True, sun_x=0.8, sun_y=0.08),
          dict(type='punch', text='1794', x=0.22, y=0.07, size=0.07, box='#ffbe0b', at=F(1, 0.05)), E('🇫🇷', 0.8, 0.2, 0.1, at=F(1, 0.3)),
          E('⛵', 0.2, 0.3, 0.28, xs=[(S(1), 0.2), (S(2), 0.7)], wobble=5, wobble_hz=1.5, sound='whoosh_soft'), M(expr='happy', pose='present')]),
     dict(at=S(2), bg='#5a189a', pattern='stripes', transition='zoom', items=[E('📏', 0.3, 0.24, 0.28, at=F(2, 0.4), sound='ding'), E('⚖️', 0.72, 0.24, 0.28, at=F(2, 0.65), sound='ding'),
          dict(type='halo', x=0.5, y=0.1, s=0.2, at=F(2, 0.3), sound='choir'), M(expr='grin', pose='cheer')]),
     # 3 Jefferson waits
     dict(at=S(3), bg='#e9edc9', pattern='dots', transition='cut', items=[E('🎩', 0.36, 0.12, 0.16, at=F(3, 0.05), sound='pop'), E('👴', 0.36, 0.3, 0.26, at=F(3, 0.05)),
          E('🇺🇸', 0.72, 0.18, 0.14, at=F(3, 0.55)), E('🇫🇷', 0.72, 0.36, 0.14, at=F(3, 0.85), sound='ding'), M(expr='happy', pose='point', look=-1)]),
     # 4 storm
     dict(at=S(4), bg='#343a40', pattern='none', sparkles=False, transition='whip', zoom=0.06, items=[SEA(top='#212529', mid='#495057', bottom='#6c757d', ground='#1d3557'),
          dict(type='cloud', x=0.5, y=0.1, s=0.6, color='#6c757d', at=F(4, 0.05), sound='thud'), E('⛈️', 0.8, 0.14, 0.14, at=F(4, 0.15)),
          E('⛵', 0.3, 0.33, 0.24, wobble=25, wobble_hz=2.5, xs=[(F(4, 0.2), 0.3), (F(4, 0.9), 0.7)], sound='whoosh'), E('🏴‍☠️', 0.8, 0.3, 0.16, at=F(4, 0.8), sound='record_scratch')]),
     # 5 captured, prison on Montserrat
     dict(at=S(5), bg='#6c584c', pattern='stripes', transition='cut', items=[E('⚔️', 0.5, 0.2, 0.3, at=F(5, 0.05), sound='glass_tinkle', out=F(5, 0.5)),
          E('🏝️', 0.36, 0.26, 0.32, at=F(5, 0.55)), E('⛓️', 0.7, 0.24, 0.2, at=F(5, 0.65), sound='thud'), M(expr='wow', pose='up')]),
     # 6 died, the standards never arrived
     dict(at=S(6), bg='#3d405b', pattern='none', sparkles=True, transition='fade', items=[E('🕯️', 0.5, 0.22, 0.26, anim='fade', out=F(6, 0.45)),
          E('📏', 0.3, 0.22, 0.2, at=F(6, 0.5)), E('⚖️', 0.6, 0.22, 0.2, at=F(6, 0.55)), E('❌', 0.45, 0.24, 0.34, at=F(6, 0.75), sound='record_scratch'), M(expr='sad', pose='down')]),
     # 7 Congress never adopted it
     dict(at=S(7), bg='#e9edc9', pattern='dots', transition='cut', items=[E('🏛️', 0.5, 0.24, 0.34, at=F(7, 0.0)), E('🚫', 0.5, 0.24, 0.3, at=F(7, 0.5), anim='fade', sound='thud'), M(expr='sad', pose='shrug')]),
     # 8 NIST: arguably delayed ~a century
     dict(at=S(8), bg='#bde0fe', pattern='grid', transition='cut', items=[E('⏳', 0.5, 0.22, 0.3, at=F(8, 0.45), spin=40, sound='tick'),
          P('≈ 100 YEARS', 0.5, 0.06, 0.08, at=F(8, 0.85), box='#ffbe0b'), M(expr='wow', pose='up')]),
     # 9 plot twist
     dict(at=S(9), bg='#ff006e', pattern='rays', transition='zoom', items=[P('PLOT TWIST', 0.5, 0.06, 0.08, at=F(9, 0.0), rot=-4, sound='record_scratch'),
          E('📏', 0.5, 0.28, 0.3, at=F(9, 0.4), anim='bounce'), E('🤠', 0.5, 0.15, 0.16, at=F(9, 0.55), ys=[(F(9, 0.55), -0.15), (F(9, 0.7), 0.0)], sound='boing'), M(expr='grin', pose='cheer')]),
     # 10 the loop line: hands back to frame 0
     dict(at=S(10), bg='#1d3557', pattern='none', sparkles=True, transition='cut', items=[SEA(), E('🇺🇸', 0.3, 0.2, 0.3, at=F(10, 0.0)), E('🦶', 0.7, 0.12, 0.2, at=F(10, 0.4), sound='pop'),
          E('⚖️', 0.72, 0.33, 0.2, at=F(10, 0.55), sound='pop'), M(expr='smug', pose='point', look=-1)]),
    ]
    return dict(format='short', mascots={'host': {'shirt': shirt, 'hair': '#2b1a12'}}, music={'level': 0.1}, sting=False, scenes=sc)

if __name__ == '__main__':
    import sys
    lang = sys.argv[1] if len(sys.argv) > 1 else 'en'
    json.dump(build(lang), open(f'videos/metricshort_{lang}/scenes.json', 'w'), ensure_ascii=False, indent=0)
    print('ok', lang)
