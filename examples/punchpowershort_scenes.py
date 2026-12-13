"""Native vertical Short: 'Your strongest punch doesn't start in your arm' (EN + SK): python3 examples/punchpowershort_scenes.py en|sk
Frame 0: a boxer mid-punch, glowing arrows run from the floor through the hips to the glove + NOT YOUR ARM.
Last line bridges to the long video 'How hard can a human punch?' (no subscribe ask, VIRAL RULES D).
Pictures in the top band (y < 0.47), captions in the middle, Nori in the bottom band.
Sources: Atha et al. 1985 BMJ (padded 6 kg mallet at 20 mph); Stewart et al. 2025 Bioengineering (leg fatigue -> every punch weaker)."""
import json, os, sys
ARENA, NAVY = '#10002b', '#14213d'
TR = {'13 LB · 20 MPH': '6 KG · 32 KM/H', 'NOT YOUR ARM': 'NIE RUKA', '13 LB MALLET': '6 KG KLADIVO', '20 MPH': '32 KM/H', 'LEGS TIRED': 'UNAVENÉ NOHY', 'EVERY PUNCH WEAKER': 'KAŽDÝ ÚDER SLABŠÍ',
      'FEET': 'NOHY', 'HIPS': 'BOKY', 'ARM': 'RUKA', 'TRY IT NOW': 'SKÚS TO TERAZ', 'FULL STORY': 'CELÝ PRÍBEH', 'LONG VIDEO': 'DLHÉ VIDEO', 'SPEED': 'RÝCHLOSŤ'}

def build(lang='en'):
    tr = (lambda s: s) if lang == 'en' else (lambda s: TR.get(s, s)); shirt = '#1fd5ff' if lang == 'en' else '#ffbe0b'
    W_ = json.load(open(f'videos/punchpowershort_{lang}/audio/vo.words.json', encoding='utf8'))
    span = {}
    for w in W_: a, b = span.get(w['sent'], (w['s'], w['e'])); span[w['sent']] = (min(a, w['s']), max(b, w['e']))
    def F(n, frac=0.0, plus=0.0): a, b = span[n]; return {'sent': n, 'plus': round((b - a) * frac + plus, 3)}
    S = lambda n: {'sent': n}
    M = lambda **k: dict(type='mascot', **{'x': 0.5, 'y': 0.99, 's': 0.34, **k})
    B = lambda **k: dict(type='mascot', who='boxer', talk=False, **{'x': 0.5, 'y': 0.5, 's': 0.24, **k})
    PU = lambda text, y=0.135, size=0.07, **k: dict(type='punch', text=tr(text), x=0.5, y=y, size=size, **{'box': '#ffbe0b', 'rot': -3, **k})
    G = lambda **k: dict(type='glove', **{'x': 0.62, 'y': 0.25, 's': 0.2, 'color': '#3a86ff', **k})
    DR = lambda pts, at, c: dict(type='draw', kind='arrow', pts=pts, at=at, color=c, width=0.012, dur=0.35)
    sc = []
    def add(at, items, bg, **k):
        n = at['sent'] if at else 0
        cam = k.pop('cam', None) or {'z': [(S(n), 1.0), (F(n, 1.0), 1.08)]}
        sc.append(dict(**({'at': at} if at is not None else {}), bg=bg, pattern=k.pop('pattern', 'none'), sparkles=k.pop('sparkles', False), items=items, cam=cam, **k))
    X = 'cut'
    chain = lambda t0, inst=False: [dict(type='draw', kind='arrow', pts=[[0.47, 0.50], [0.47, 0.39]], color='#06d6a0', width=0.014, dur=0.3, **({'instant': True} if inst else {'at': t0})),
                                    dict(type='draw', kind='arrow', pts=[[0.48, 0.38], [0.54, 0.29]], color='#ffbe0b', width=0.014, dur=0.3, **({'instant': True} if inst else {'at': {'sent': t0['sent'], 'plus': t0['plus'] + 0.35}})),
                                    dict(type='draw', kind='arrow', pts=[[0.55, 0.28], [0.62, 0.24]], color='#ff006e', width=0.014, dur=0.3, **({'instant': True} if inst else {'at': {'sent': t0['sent'], 'plus': t0['plus'] + 0.7}}))]
    # 0 HOOK: boxer mid-punch, the force chain already glowing, NOT YOUR ARM
    add(None, [dict(type='ring', y=0.45, instant=True), B(pose='point', expr='angry', instant=True), G(instant=True, kf={'punch': [(None, 0.6), (F(0, 0.3), 1)], 'hit': [(F(0, 0.3), 0), (F(0, 0.4), 1), (F(0, 0.9), 0)]}, sound='thud'),
               *chain(None, inst=True), PU('NOT YOUR ARM', instant=True, box='#e63946', color='#ffffff'), M(pose='up', expr='wow', instant=True)], ARENA, shake_at=[F(0, 0.35)], punch_at=[(F(0, 0.35), 0.08)])
    # 1 padded 13 lb mallet at 20 mph
    add(S(1), [dict(type='mallet', x=0.15, y=0.4, s=0.42, angle=-80, arc=75, kf={'swing': [(F(1, 0.3), 0), (F(1, 0.6), 1)], 'hit': [(F(1, 0.6), 0), (F(1, 0.7), 1)]}),
               PU('13 LB · 20 MPH', size=0.06, sound='ding'), M(pose='up', expr='wow')], ARENA, transition='whip', shake_at=[F(1, 0.62)])
    # 2 the arm is only the tip of a whip
    add(S(2), [B(pose='hips', expr='smug'), dict(type='draw', kind='path', pts=[[0.2, 0.42], [0.35, 0.3], [0.5, 0.36], [0.7, 0.18], [0.85, 0.12]], at=F(2, 0.4), color='#ffffff', dur=0.5),
               dict(type='emoji', e='💥', x=0.86, y=0.11, size=0.08, at=F(2, 0.85), sound='pop'), M(pose='shrug', expr='think')], NAVY, transition='zoom')
    # 3 scientists in Scotland tired out only the legs of ten boxers
    add(S(3), [dict(type='room', kind='lab', instant=True), B(x=0.35, pose='up', expr='sad', kf={'steam': [(F(3, 0.5), 0), (F(3, 0.8), 1)]}),
               dict(type='timer', x=0.75, y=0.2, s=0.25, kf={'run': [(S(3), 0), (F(3, 1.0), 1)]}, label='9.5 min' if lang == 'en' else '9,5 min'), PU('LEGS TIRED', size=0.06), M(pose='point', look=-1, expr='happy')],
        '#e9ecef', transition='whip')
    # 4 every type of punch got weaker
    add(S(4), [dict(type='room', kind='lab', instant=True), B(x=0.3, pose='point', expr='sad'), G(x=0.37, y=0.25, s=0.14, color='#06d6a0', kf={'punch': [(F(4, 0.2), 0), (F(4, 0.4), 0.4), (F(4, 0.6), 0), (F(4, 0.8), 0.4)]}),
               dict(type='scope', x=0.78, y=0.22, s=0.22, amp=0.15), PU('EVERY PUNCH WEAKER', size=0.05, box='#e63946', color='#ffffff', at=F(4, 0.4), sound='thud'), M(pose='shrug', expr='wow')], '#e9ecef', transition=X)
    # 5 the power starts at the floor
    add(S(5), [dict(type='ring', y=0.45, instant=True), B(pose='hips', expr='smug'), dict(type='draw', kind='circle', pts=[[0.5, 0.48], [0.16, 0.03]], at=F(5, 0.4), color='#06d6a0'),
               M(pose='point', look=-1, expr='grin')], ARENA, transition='zoom', cam={'z': [(S(5), 1.0), (F(5, 1.0), 1.25)], 'y': [(S(5), 0.0), (F(5, 1.0), 0.08)]})
    # 6 feet push, hips twist, only then the arm snaps out
    add(S(6), [dict(type='ring', y=0.45, instant=True), B(pose=[(S(6), 'hips'), (F(6, 0.75), 'point')], expr='angry'), *chain(F(6, 0.1)),
               dict(type='punch', text=tr('FEET'), x=0.25, y=0.45, size=0.04, box='#06d6a0', at=F(6, 0.1)), dict(type='punch', text=tr('HIPS'), x=0.25, y=0.35, size=0.04, box='#ffbe0b', at=F(6, 0.4)),
               dict(type='punch', text=tr('ARM'), x=0.8, y=0.3, size=0.04, box='#ff006e', color='#ffffff', at=F(6, 0.75)),
               G(kf={'punch': [(F(6, 0.75), 0), (F(6, 0.88), 1)], 'hit': [(F(6, 0.88), 0), (F(6, 0.95), 1)]}), M(pose='present', expr='happy')], ARENA, transition=X)
    # 7 try it: punch the air with just your arm
    add(S(7), [dict(type='room', kind='bedroom', instant=True), dict(type='mascot', who='you', talk=False, x=0.5, y=0.47, s=0.24, pose=[(S(7), 'down'), (F(7, 0.6), 'point')], expr='think'),
               G(x=0.62, y=0.33, s=0.1, color='#e63946', kf={'punch': [(F(7, 0.6), 0), (F(7, 0.9), 0.3)]}), PU('TRY IT NOW', size=0.06), M(pose='point', look=-1, expr='grin')], '#ffe8d6', transition='whip')
    # 8 now push off your back foot and turn your hips (pause: the viewer tries)
    add(S(8), [dict(type='room', kind='bedroom', instant=True), dict(type='mascot', who='you', talk=False, x=0.5, y=0.47, s=0.24, pose=[(S(8), 'down'), (F(8, 0.8), 'point')], expr='grin'),
               dict(type='draw', kind='arrow', pts=[[0.47, 0.47], [0.5, 0.38]], at=F(8, 0.3), color='#06d6a0', width=0.012), dict(type='draw', kind='arrow', pts=[[0.5, 0.37], [0.58, 0.32]], at=F(8, 0.6), color='#ffbe0b', width=0.012),
               G(x=0.62, y=0.33, s=0.1, color='#e63946', kf={'punch': [(F(8, 0.8), 0), (F(8, 0.95), 1)], 'hit': [(F(8, 0.95), 0), (F(8, 1.0, 0.1), 1), (F(8, 1.0, 0.8), 0)]}), M(pose='cheer', expr='grin')], '#ffe8d6', transition=X,
        cam={'z': [(S(8), 1.0), (F(8, 1.0, 1.2), 1.12)]})
    # 9 feel the difference?
    add(S(9), [B(pose='cheer', expr='grin'), dict(type='emoji', e='⚡', x=0.78, y=0.12, size=0.12, at=F(9, 0.3), sound='ding'), M(pose='cheer', expr='grin')], '#ffbe0b', pattern='rays', transition='zoom')
    # 10 bridge to the long video: the long video's pendulum lab
    add(S(10), [dict(type='room', kind='lab', instant=True), dict(type='pendulum', x=0.62, y=0.34, s=0.3, kf={'swing': [(S(10), 0), (F(10, 0.4), 1), (F(10, 1.0), 0.3)]}),
                G(x=0.3, y=0.34, s=0.14, kf={'punch': [(S(10), 0), (F(10, 0.3), 1)]}), PU('LONG VIDEO', size=0.06, box='#ffffff'), M(pose='point', look=-1, expr='grin')], '#e9ecef', transition='whip')
    mascots = {'host': {'shirt': shirt, 'hair': '#2b1a12'}, 'boxer': {'shirt': '#3a86ff', 'hair': '#1b1712'}, 'you': {'shirt': '#06d6a0', 'hair': '#5a3825'}}
    return dict(format='short', mascots=mascots, music={'level': 0.08}, tail=0.3, scenes=sc)

if __name__ == '__main__':
    lang = sys.argv[1] if len(sys.argv) > 1 else 'en'
    json.dump(build(lang), open(f'videos/punchpowershort_{lang}/scenes.json', 'w'), ensure_ascii=False, indent=0)
    print('ok', lang)
