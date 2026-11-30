"""Series 'Myth or Fact? with Nori', episode 1: do bulls hate red? Native vertical Short (1080x1920), EN + SK.
Run from the repo root after voice.py:  python3 examples/myths01_scenes.py en|sk   -> videos/myths01_<lang>/scenes.json
Anchors are fractions of a sentence (F), so one generator serves every language. Captions sit in the middle (y 0.53):
pictures go in the top band (0.08-0.45) and Nori in the bottom band."""
import json, sys
T = {'en': dict(badge='MYTH OR FACT? · EP 1', q='BULLS HATE RED?', myth='MYTH!', move='MOVEMENT!', ep2='EP 2', y='2007'),
     'sk': dict(badge='MÝTUS ALEBO FAKT? · 1. DIEL', q='BÝKY NENÁVIDIA ČERVENÚ?', myth='MÝTUS!', move='POHYB!', ep2='2. DIEL', y='2007')}

def build(lang):
    t = T[lang]; shirt = '#1fd5ff' if lang == 'en' else '#ffbe0b'
    W_ = json.load(open(f'videos/myths01_{lang}/audio/vo.words.json', encoding='utf8'))
    span = {}
    for w in W_: a, b = span.get(w['sent'], (w['s'], w['e'])); span[w['sent']] = (min(a, w['s']), max(b, w['e']))
    def F(n, frac=0.0, plus=0.0): a, b = span[n]; return {'sent': n, 'plus': round((b - a) * frac + plus, 3)}
    S = lambda n, plus=0: {'sent': n, 'plus': plus}
    M = lambda **k: dict(type='mascot', **{'x': 0.5, 'y': 0.99, 's': 0.3, **k})
    E = lambda e, x, y, s, **k: dict(type='emoji', e=e, x=x, y=y, s=s, **k)
    P = lambda text, x, y, size=0.08, **k: dict(type='punch', text=text, x=x, y=y, size=size, **k)
    FLAG = lambda x, y, col, **k: dict(type='shape', shape='rect', x=x, y=y, w=0.16, h=0.11, r=0.01, color=col, **k)
    ARENA = dict(floor=True, floor_y=0.42, floor_color='#e9c46a')
    sc = [
     # 0 hook: angry bull, red flag, the question
     dict(bg='#e63946', pattern='rays', zoom=0.06, items=[P(t['badge'], 0.5, 0.07, 0.05, box='#ffffff', at=0.0, rot=-2, out=F(0, 0.9)),
          E('🐂', 0.42, 0.27, 0.42, at=0.05, wobble=4, wobble_hz=6, sound='steam'), dict(type='steamburst', x=0.22, y=0.25, s=0.18, at=F(0, 0.4), sound='steam'),
          FLAG(0.78, 0.22, '#d00000', at=F(0, 0.6), wobble=8, wobble_hz=5), M(expr='wow', pose='up')]),
     # 1 + pause: countdown
     dict(at=S(1), bg='#ffbe0b', pattern='dots', transition='cut', items=[P(t['q'], 0.5, 0.08, 0.055, box='#ffffff', rot=-2),
          E('🤔', 0.5, 0.28, 0.24, out=S(2, -3.5)),
          E('3️⃣', 0.5, 0.28, 0.3, at=S(2, -3.5), out=S(2, -2.4), sound='tap'), E('2️⃣', 0.5, 0.28, 0.3, at=S(2, -2.4), out=S(2, -1.3), sound='tap'),
          E('1️⃣', 0.5, 0.28, 0.3, at=S(2, -1.3), out=S(2, -0.15), sound='tap'), M(expr='think', pose='think')]),
     # 2 reveal
     dict(at=S(2), bg='#ff4d6d', pattern='rays', transition='cut', items=[P(t['myth'], 0.5, 0.12, 0.14, box='#ffffff', at=F(2, 0.55), rot=-6),
          E('❌', 0.5, 0.32, 0.26, at=F(2, 0.6), sound='record_scratch'), M(expr='cool', pose='hips')]),
     # 3 colour blind: you see red, the bull sees a dull lump
     dict(at=S(3), bg='#cdeffd', pattern='grid', items=[E('🧍', 0.24, 0.13, 0.13), dict(type='shape', shape='circle', x=0.24, y=0.32, w=0.2, color='#e63946', at=F(3, 0.15)),
          E('🐂', 0.74, 0.13, 0.17, at=F(3, 0.05)), dict(type='shape', shape='circle', x=0.74, y=0.32, w=0.2, color='#9c9572', at=F(3, 0.55), sound='boing'),
          M(expr='happy', pose='present')]),
     # 4 MythBusters 2007: three flags
     dict(at=S(4), bg='#3a86ff', pattern='stripes', items=[E('📺', 0.5, 0.12, 0.2, anim='bounce'), P(t['y'], 0.78, 0.07, 0.07, box='#ffbe0b', at=F(4, 0.05), out=F(4, 0.55)),
          FLAG(0.25, 0.32, '#d00000', at=F(4, 0.6)), FLAG(0.5, 0.32, '#3a86ff', at=F(4, 0.75)), FLAG(0.75, 0.32, '#ffffff', at=F(4, 0.9)), M(expr='happy', pose='point', look=-1)]),
     # 5 flags still: lazy bull
     dict(at=S(5), **ARENA, bg='#f4a261', pattern='none', sparkles=False, items=[FLAG(0.22, 0.18, '#d00000'), FLAG(0.5, 0.18, '#3a86ff'), FLAG(0.78, 0.18, '#ffffff'),
          E('🐂', 0.5, 0.36, 0.22, wobble=3, wobble_hz=1), E('🥱', 0.72, 0.31, 0.1, at=F(5, 0.6), sound='boing'), M(expr='flat', pose='shrug')]),
     # 6 only blue moves: the bull chases blue, ignores red
     dict(at=S(6), **ARENA, bg='#f4a261', pattern='none', sparkles=False, transition='cut', items=[FLAG(0.22, 0.18, '#d00000'),
          FLAG(0.5, 0.18, '#3a86ff', xs=[(F(6, 0.2), 0.5), (F(6, 0.45), 0.8), (F(6, 0.7), 0.55), (F(6, 0.95), 0.85)], wobble=10, wobble_hz=6, sound='whoosh'),
          dict(type='emoji', e='🐂', x=0.45, y=0.36, s=0.22, xs=[(F(6, 0.4), 0.45), (F(6, 0.65), 0.72), (F(6, 0.85), 0.5), (F(6, 1.0), 0.75)], at=F(6, 0.3), sound='whoosh'),
          E('💨', 0.3, 0.38, 0.08, at=F(6, 0.6)), M(expr='grin', pose='point', look=-1)]),
     # 7 Nori in red stands still, two bullfighters run
     dict(at=S(7), **ARENA, bg='#f4a261', pattern='none', sparkles=False, items=[
          dict(type='emoji', e='🏃', x=0.15, y=0.3, s=0.15, xs=[(F(7, 0.55), 0.15), (F(7, 1.0), 0.4)], at=F(7, 0.55)),
          dict(type='emoji', e='🏃', x=0.85, y=0.36, s=0.15, xs=[(F(7, 0.6), 0.85), (F(7, 1.0), 0.62)], at=F(7, 0.6)),
          M(expr=[(None, 'smug'), (F(7, 0.5), 'flat')], pose='down', spec={'shirt': '#d00000', 'tee': '#9d0208'})]),
     # 8 the bull goes only for the runners
     dict(at=S(8), **ARENA, bg='#f4a261', pattern='none', sparkles=False, transition='cut', items=[E('🏃', 0.2, 0.3, 0.15, xs=[(F(8, 0.2), 0.2), (F(8, 1.0), 0.02)]),
          E('🏃', 0.82, 0.36, 0.15, xs=[(F(8, 0.2), 0.82), (F(8, 1.0), 0.98)]),
          dict(type='emoji', e='🐂', x=0.5, y=0.18, s=0.2, xs=[(F(8, 0.1), 0.5), (F(8, 0.6), 0.25)], sound='whoosh'), E('💥', 0.22, 0.25, 0.1, at=F(8, 0.6), sound='thud'),
          M(expr='wow', pose='down', spec={'shirt': '#d00000', 'tee': '#9d0208'})]),
     # 9 the rule
     dict(at=S(9), bg='#06d6a0', pattern='rays', items=[E('🎨', 0.3, 0.25, 0.16), E('❌', 0.3, 0.25, 0.12, at=F(9, 0.35), sound='record_scratch'),
          P(t['move'], 0.6, 0.12, 0.08, box='#ffffff', at=F(9, 0.65), rot=-4), E('💨', 0.66, 0.3, 0.16, at=F(9, 0.7), wobble=10, wobble_hz=8), M(expr='cool', pose='cheer')]),
     # 10 the first cape is magenta and yellow
     dict(at=S(10), **ARENA, bg='#ffafcc', pattern='none', sparkles=False, items=[dict(type='shape', shape='rect', x=0.66, y=0.2, w=0.26, h=0.22, r=0.02, color='#c9184a', wobble=8, wobble_hz=4),
          dict(type='shape', shape='rect', x=0.66, y=0.2, w=0.26, h=0.07, r=0.01, color='#ffd60a', wobble=8, wobble_hz=4),
          dict(type='emoji', e='🐂', x=0.2, y=0.33, s=0.2, xs=[(F(10, 0.6), 0.2), (F(10, 0.85), 0.48)], at=F(10, 0.55), sound='whoosh'), E('💥', 0.55, 0.26, 0.1, at=F(10, 0.86), sound='thud'),
          M(expr='wow', pose='present')]),
     # 11 the red cape is tradition
     dict(at=S(11), bg='#9d0208', pattern='stripes', items=[dict(type='shape', shape='rect', x=0.4, y=0.24, w=0.22, h=0.18, r=0.02, color='#e63946', wobble=5, wobble_hz=2),
          E('📜', 0.7, 0.24, 0.16, at=F(11, 0.7), sound='ding'), M(expr='smug', pose='present')]),
     # 12 next episode
     dict(at=S(12), bg='#3a86ff', pattern='dots', transition='zoom', items=[E('🐟', 0.32, 0.25, 0.22, wobble=8, wobble_hz=3), E('❓', 0.6, 0.18, 0.12, at=F(12, 0.4), sound='boing'),
          P(t['ep2'], 0.7, 0.36, 0.07, box='#ffbe0b', at=F(12, 0.1), rot=-6), M(expr='grin', pose='point', look=-1)]),
    ]
    return dict(format='short', mascots={'host': {'shirt': shirt, 'hair': '#2b1a12'}}, music={'level': 0.1}, sting=False, scenes=sc)

if __name__ == '__main__':
    lang = sys.argv[1] if len(sys.argv) > 1 else 'en'
    json.dump(build(lang), open(f'videos/myths01_{lang}/scenes.json', 'w'), ensure_ascii=False, indent=0)
    print('ok', lang)
