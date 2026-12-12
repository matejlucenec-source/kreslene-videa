"""StoryBox ep. "Kitty's Rainbow" (colour mixing), LONG 16:9 kids video (~5.7 min, voiced: narrator Aoede, Kitty Leda, Puppy Puck,
Bunny Zephyr).   python3 examples/storybox_rainbow_scenes.py   -> videos/sb_rainbow_en/scenes.json + videos/sb_rainbow_thumb/scenes.json
Learning goal: the three primary colours (red, yellow, blue) mix into orange, green and purple; mixing everything gives brown.
Kitty wants to paint a rainbow for Bunny's birthday with only three paints; Puppy suggests mixing; the viewer guesses each mix
(3-2-1 countdown in a 3.6 s pause); oops, all leftovers make brown -> a tree; Bunny's surprise; recap. Logo beat at ~47 % with the
whole cast (Made for Kids: no subscribe ask). New props: paintpot, mixbowl, easel, brush, fruit (props.py).
Scenes anchor on sentence numbers; times inside a scene are computed from the Whisper word timings (vo.words.json).
"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
P = os.path.join(ROOT, 'videos', 'sb_rainbow_en')
LOGO = os.path.join(ROOT, 'assets', 'brand', 'logos', 'animals.png')
RED, ORA, YEL, GRN, BLU, PUR, BRN = '#e63946', '#fb8500', '#ffd60a', '#52b788', '#3a86ff', '#8338ec', '#8b5a2b'
SCRIPT = json.load(open(os.path.join(P, 'script.json')))
W = json.load(open(os.path.join(P, 'audio', 'vo.words.json')))
S, E = {}, {}
for w in W: S.setdefault(w['sent'], w['s']); E[w['sent']] = w['e']
VOICE = {i: (x['voice'].split('-')[-1]) for i, x in enumerate(SCRIPT)}
WHO = {'Leda': 'kitten', 'Puck': 'puppy', 'Zephyr': 'bunny'}

def word_t(sent, word, nth=0):
    hits = [w['s'] for w in W if w['sent'] == sent and w['w'].lower().strip('.,!?') == word.lower()]
    return hits[min(nth, len(hits) - 1)] if hits else S[sent]

class Scene:
    def __init__(self, s0, s1, bg='#fff3e0', **kw):
        self.s0, self.s1 = s0, s1; self.t0 = S[s0]; self.items = []; self.kw = kw; self.bg = bg
    def r(self, t): return round(max(0.0, t - self.t0), 3)
    def talk(self, kind):   # talk keyframes for every sentence this character speaks inside the scene
        kf = [(0, 0)]
        for i in range(self.s0, self.s1 + 1):
            if WHO.get(VOICE[i]) == kind: kf += [(self.r(S[i]) , 0), (self.r(S[i]) + 0.05, 1), (self.r(E[i]), 1), (self.r(E[i]) + 0.1, 0)]
        return kf
    def animal(self, kind, x, y, s=0.17, kf=None, **kw):
        k = {'talk': self.talk(kind)}; k.update(kf or {})
        d = dict(type=kind, x=x, y=y, s=s, instant=True, kf=k); d.update(kw); self.items.append(d); return d
    def add(self, **d):
        if 'at_abs' in d: d['at'] = self.r(d.pop('at_abs'))
        if 'out_abs' in d: d['out'] = self.r(d.pop('out_abs'))
        self.items.append(d); return d
    def build(self):
        d = dict(at={'sent': self.s0}, bg=self.bg, pattern=self.kw.pop('pattern', 'none'), sparkles=False, items=self.items)
        d.update(self.kw); return d

def room(sc, kind='room', **kw): sc.add(type='room', kind=kind, instant=True, **kw)
def outdoors(sc, sun=True, trees=True):
    sc.add(type='sky', anim='fade', float=False, sfx=False, horizon=0.66, sun_x=0.84, sun_y=0.16, ground='#80b918', instant=True)
    sc.add(type='hills', y=0.6, color='#70a83b', color2='#80b918', instant=True)
    if trees: sc.add(type='tree', x=0.08, y=0.5, s=0.16, instant=True); sc.add(type='tree', x=0.93, y=0.52, s=0.13, kind='pine', instant=True)
def countdown(sc, sent):
    e = E[sent]
    for k, n in enumerate(('3', '2', '1')):
        sc.add(type='punch', text=n, x=0.18, y=0.45, size=0.14, box=[RED, YEL, BLU][k], at_abs=e + 0.25 + 1.15 * k, out_abs=e + 1.3 + 1.15 * k, sound='tick')
def kf_abs(sc, pairs): return [(sc.r(t), v) for t, v in pairs]

def build():
    out = []
    # 0-1 HOOK (frame 0): Kitty in her art corner, blank paper, three paint pots, worried look; big question
    sc = Scene(0, 0, '#ffe8d6', zoom=0.08); room(sc)
    sc.add(type='easel', x=0.36, y=0.42, s=0.42, instant=True, kf={'paint': [(0, 0)]})
    for j, c in enumerate((RED, YEL, BLU)): sc.add(type='paintpot', x=0.5 + j * 0.095, y=0.74, s=0.09, color=c, instant=True)
    sc.animal('kitten', 0.85, 0.55, 0.22, kf={'wave': [(0, 1), (2.5, 0)]}, facing=-1)
    sc.add(type='punch', text='3 PAINTS. 6 COLOURS?', x=0.5, y=0.17, size=0.07, box=YEL, instant=True)
    out.append(sc.build())
    # 1 Bunny's birthday daydream: Bunny hopping under a rainbow
    sc = Scene(1, 1, '#bde0fe', transition='zoom'); outdoors(sc)
    sc.add(type='easel', x=0.5, y=0.55, s=0.7, stand=False, instant=True, kf={'paint': [(0, 6)]})
    sc.animal('bunny', 0.5, 0.62, 0.16, kf={'hop': [(0, 1)], 'happy': [(0, 1)]}, xs=[(0, 0.35), (3.5, 0.62)])
    sc.add(type='text', text="BUNNY'S BIRTHDAY", x=0.5, y=0.12, size=0.055, color='#ffffff', box=PUR, at=0.4)
    out.append(sc.build())
    # 2 Kitty shows her three pots (close-up, push in)
    sc = Scene(2, 2, '#ffd6a5', transition='whip', cam={'z': [(0, 1.0), (4, 1.12)]}); sc.add(type='desk', x=0.5, y=0.8, s=0.8, instant=True)
    for j, c in enumerate((RED, YEL, BLU)): sc.add(type='paintpot', x=0.42 + j * 0.13, y=0.66, s=0.1, color=c, at_abs=word_t(2, ['red', 'yellow', 'blue'][j]) - 0.15, anim='bounce', sound='pop')
    sc.animal('kitten', 0.22, 0.56, 0.2, kf={'wave': [(0, 1), (1.5, 0)]})
    out.append(sc.build())
    # 3-4 the rainbow needs six colours: a rainbow paints itself, three gaps flash
    sc = Scene(3, 4, '#caf0f8', transition='wipe'); sc.add(type='sky', anim='fade', float=False, sfx=False, horizon=0.9, sun_x=0.1, sun_y=0.15, ground='#80b918', instant=True)
    tt = [word_t(3, w) for w in ('red', 'orange', 'yellow', 'green', 'blue', 'purple')]
    sc.add(type='easel', x=0.5, y=0.6, s=0.75, stand=False, instant=True, kf={'paint': [(0, 0)] + [(sc.r(t) + 0.5 * (k > -1), k + 1) for k, t in enumerate(tt)]})
    sc.add(type='duck', baby=True, x=0.1, y=0.72, s=0.1, instant=True, kf={'hop': [(0, 1)]}, xs=[(0, 0.08), (9, 0.92)])
    sc.add(type='text', text='MISSING: ORANGE, GREEN, PURPLE', x=0.5, y=0.13, size=0.05, color='#ffffff', box=RED, at_abs=S[4])
    out.append(sc.build())
    # 5 Kitty sad in the bedroom
    sc = Scene(5, 5, '#e2eafc', transition='slice', cam={'z': [(0, 1.05), (2, 1.15)]}); room(sc, 'bedroom')
    sc.animal('kitten', 0.5, 0.6, 0.2)
    sc.add(type='emoji', e='❓', x=0.6, y=0.25, s=0.07, at=0.6, sound='boing')
    out.append(sc.build())
    # 6 knock knock: Puppy at the door of Kitty's house
    sc = Scene(6, 6, '#bde0fe', transition='whip'); outdoors(sc)
    sc.add(type='building', kind='house', x=0.42, y=0.5, s=0.32, color='#ffafcc', instant=True)
    sc.animal('puppy', 0.68, 0.64, 0.16, facing=-1, kf={'hop': [(0, 1), (1.2, 0)]}, xs=[(0, 0.85), (1.2, 0.66)])
    sc.add(type='emoji', e='🚪', x=0.42, y=0.3, s=0.05, at_abs=word_t(6, 'knock'), sound='knock'); sc.add(type='emoji', e='✊', x=0.6, y=0.42, s=0.04, at_abs=word_t(6, 'knock', 1), sound='knock')
    out.append(sc.build())
    # 7-10 Kitty and Puppy talk: "you can mix them!"
    sc = Scene(7, 10, '#ffe8d6', transition='zoom', cam={'x': [(0, -0.02), (12, 0.02)]}); room(sc)
    sc.add(type='easel', x=0.5, y=0.42, s=0.32, instant=True)
    for j, c in enumerate((RED, YEL, BLU)): sc.add(type='paintpot', x=0.44 + j * 0.06, y=0.74, s=0.05, color=c, instant=True)
    sc.animal('kitten', 0.24, 0.6, 0.18)
    sc.animal('puppy', 0.78, 0.6, 0.18, facing=-1, kf={'happy': [(sc.r(S[9]), 0), (sc.r(S[9]) + 0.1, 1), (sc.r(E[9]), 1), (sc.r(E[9]) + 0.1, 0)]})
    sc.add(type='punch', text='MIX THEM!', x=0.5, y=0.14, size=0.07, box=GRN, at_abs=word_t(9, 'mix'))
    sc.items[-3]['kf'].update({'hop': [(sc.r(S[10]), 0), (sc.r(S[10]) + 0.1, 1), (sc.r(E[10]) + 0.5, 1), (sc.r(E[10]) + 0.7, 0)]})
    out.append(sc.build())
    # 11-13 Kitty paints the red stripe
    sc = Scene(11, 13, '#fff1e6', transition='wipe', cam={'z': [(0, 1.0), (6, 1.08)]}); room(sc, 'room', wall='#fde2e4')
    sc.add(type='easel', x=0.45, y=0.42, s=0.5, instant=True, kf={'paint': kf_abs(sc, [(S[12], 0), (E[12], 1)])})
    sc.add(type='paintpot', x=0.82, y=0.74, s=0.07, color=RED, instant=True)
    sc.add(type='brush', x=0.75, y=0.5, s=0.12, color=RED, at_abs=S[11] + 0.3, kf={'paint': kf_abs(sc, [(S[11], 0), (S[11] + 0.6, 1), (S[12], 0)])}, out_abs=S[12])
    sc.animal('kitten', 0.8, 0.6, 0.17, facing=-1, kf={'happy': kf_abs(sc, [(S[13], 0), (S[13] + 0.1, 1)])})
    out.append(sc.build())
    # 14-15 a big bowl: Puppy pours red, Kitty pours yellow
    sc = Scene(14, 15, '#e9f5db', transition='slice'); sc.add(type='desk', x=0.5, y=0.82, s=0.9, instant=True)
    sc.add(type='mixbowl', x=0.5, y=0.64, s=0.26, a=RED, b=YEL, result=ORA, instant=True, kf={'fill': kf_abs(sc, [(S[14], 0), (word_t(14, 'pours') + 0.6, 0.0), (E[14], 0.5), (word_t(15, 'pours') + 0.6, 0.5), (E[15], 1)])})
    sc.add(type='paintpot', x=0.36, y=0.38, s=0.1, color=RED, facing=1, instant=True, drop=1.6, kf={'pour': kf_abs(sc, [(word_t(14, 'pours'), 0), (word_t(14, 'pours') + 0.5, 1), (E[14] + 0.2, 1), (E[14] + 0.6, 0)])}, sound='slosh')
    sc.add(type='paintpot', x=0.64, y=0.38, s=0.1, color=YEL, facing=-1, instant=True, drop=1.6, kf={'pour': kf_abs(sc, [(word_t(15, 'pours'), 0), (word_t(15, 'pours') + 0.5, 1), (E[15] + 0.2, 1), (E[15] + 0.6, 0)])})
    sc.animal('puppy', 0.18, 0.62, 0.17); sc.animal('kitten', 0.83, 0.62, 0.17, facing=-1)
    out.append(sc.build())
    # 16-17 guessing game 1: red + yellow = ?
    out.append(guess(16, 17, RED, YEL, ORA, 'RED + YELLOW = ?', '#fff3b0'))
    # 18-19 stir -> orange
    out.append(reveal(18, 19, RED, YEL, ORA, 'kitten', 'ORANGE!'))
    # 20-21 orange things: orange, carrot, Puppy's ball
    sc = Scene(20, 21, '#ffe5d9', transition='whip', pattern='dots')
    sc.add(type='fruit', kind='orange', x=0.25, y=0.42, s=0.16, at_abs=word_t(20, 'juicy') - 0.2, anim='bounce', sound='pop')
    sc.add(type='fruit', kind='carrot', x=0.5, y=0.4, s=0.2, at_abs=word_t(20, 'crunchy') - 0.2, anim='bounce', sound='pop')
    sc.add(type='fruit', kind='ball', color=ORA, x=0.72, y=0.48, s=0.14, at_abs=word_t(21, 'ball') - 0.3, anim='bounce', sound='boing', ys=kf_abs(sc, [(S[21], 0), (S[21] + 0.4, -0.08), (S[21] + 0.8, 0)]))
    sc.animal('puppy', 0.82, 0.63, 0.17, facing=-1, kf={'hop': kf_abs(sc, [(S[21], 0), (S[21] + 0.1, 1), (E[21], 1), (E[21] + 0.2, 0)])})
    out.append(sc.build())
    # 22 orange stripe
    sc = Scene(22, 22, '#fff1e6', transition='zoom'); room(sc, 'room', wall='#fde2e4')
    sc.add(type='easel', x=0.5, y=0.42, s=0.52, instant=True, kf={'paint': kf_abs(sc, [(S[22], 1), (E[22], 2)])})
    sc.animal('kitten', 0.15, 0.6, 0.16, kf={'happy': [(0, 1)]})
    sc.add(type='paintpot', x=0.86, y=0.74, s=0.07, color=ORA, instant=True)
    out.append(sc.build())
    # 23 yellow stripe straight from the pot (Kitty with the brush at the easel, camera pans)
    sc = Scene(23, 23, '#fefae0', transition='wipe', cam={'x': [(0, 0.04), (5, -0.03)]}); room(sc, 'classroom')
    sc.add(type='easel', x=0.42, y=0.42, s=0.48, instant=True, kf={'paint': kf_abs(sc, [(word_t(23, 'paints'), 2), (E[23], 3)])})
    sc.add(type='paintpot', x=0.8, y=0.74, s=0.08, color=YEL, instant=True, kf={'pour': [(0, 0)]})
    sc.add(type='brush', x=0.72, y=0.44, s=0.13, color=YEL, instant=True, kf={'paint': [(0, 1)]}, out_abs=word_t(23, 'paints'))
    sc.animal('kitten', 0.8, 0.6, 0.16, facing=-1)
    out.append(sc.build())
    # 24 yellow like the sun, like a little duckling (outdoors)
    sc = Scene(24, 24, '#bde0fe', transition='slice', cam={'y': [(0, -0.05), (4, 0.0)]}); outdoors(sc)
    sc.add(type='duck', baby=True, x=0.5, y=0.66, s=0.16, at_abs=word_t(24, 'duckling') - 0.3, anim='bounce', sound='boing', kf={'hop': [(0, 1)], 'happy': [(0, 1)]}, xs=kf_abs(sc, [(word_t(24, 'duckling'), 0.4), (E[24] + 1, 0.6)]))
    sc.add(type='text', text='YELLOW', x=0.5, y=0.12, size=0.07, color='#1b1712', box=YEL, at=0.3)
    out.append(sc.build())
    # 25-27 three stripes; we need green -> let's mix it
    sc = Scene(25, 27, '#e9f5db', transition='zoom'); sc.add(type='desk', x=0.5, y=0.82, s=0.9, instant=True)
    sc.add(type='easel', x=0.5, y=0.36, s=0.34, stand=False, instant=True, kf={'paint': [(0, 3)]})
    sc.add(type='paintpot', x=0.42, y=0.7, s=0.08, color=YEL, at_abs=word_t(27, 'yellow') - 0.2, anim='bounce', sound='pop')
    sc.add(type='paintpot', x=0.58, y=0.7, s=0.08, color=BLU, at_abs=word_t(27, 'blue') - 0.2, anim='bounce', sound='pop')
    sc.animal('kitten', 0.18, 0.62, 0.17); sc.animal('puppy', 0.82, 0.62, 0.17, facing=-1)
    out.append(sc.build())
    # 28 a clean bowl: yellow, then blue
    sc = Scene(28, 28, '#d8f3dc', transition='whip')
    sc.add(type='mixbowl', x=0.5, y=0.64, s=0.3, a=YEL, b=BLU, result=GRN, instant=True, color='#ff8fab', kf={'fill': kf_abs(sc, [(S[28], 0), (word_t(28, 'yellow') + 0.3, 0), (word_t(28, 'yellow') + 1.0, 0.5), (word_t(28, 'blue') + 0.3, 0.5), (E[28] + 0.5, 1)])})
    sc.add(type='paintpot', x=0.34, y=0.36, s=0.11, color=YEL, facing=1, drop=1.7, instant=True, kf={'pour': kf_abs(sc, [(word_t(28, 'yellow') - 0.3, 0), (word_t(28, 'yellow') + 0.2, 1), (word_t(28, 'yellow') + 1.0, 1), (word_t(28, 'yellow') + 1.3, 0)])}, sound='slosh')
    sc.add(type='paintpot', x=0.66, y=0.36, s=0.11, color=BLU, facing=-1, drop=1.7, instant=True, kf={'pour': kf_abs(sc, [(word_t(28, 'blue') - 0.3, 0), (word_t(28, 'blue') + 0.2, 1), (E[28] + 0.4, 1), (E[28] + 0.7, 0)])})
    out.append(sc.build())
    out.append(guess(29, 30, YEL, BLU, GRN, 'YELLOW + BLUE = ?', '#caffbf', bowl='#ff8fab'))
    out.append(reveal(31, 32, YEL, BLU, GRN, 'puppy', 'GREEN!', bowl='#ff8fab'))
    # 33 green things: grass, leaves, a happy frog
    sc = Scene(33, 33, '#bde0fe', transition='zoom', cam={'x': [(0, -0.03), (11, 0.03)]}); outdoors(sc, trees=False)
    sc.add(type='tree', x=0.3, y=0.45, s=0.25, at_abs=S[33] + 0.4, anim='bounce', sound='pop')
    sc.add(type='fruit', kind='leaf', x=0.5, y=0.3, s=0.08, at_abs=word_t(33, 'leaves'), ys=kf_abs(sc, [(word_t(33, 'leaves'), 0), (E[33] + 1, 0.25)]))
    sc.add(type='critter', kind='frog', x=0.7, y=0.7, s=0.14, at_abs=word_t(33, 'frog') - 0.3, anim='bounce', sound='boing')
    sc.add(type='duck', baby=True, x=0.1, y=0.68, s=0.1, instant=True, kf={'hop': [(0, 1)]}, xs=[(0, 0.05), (12, 0.5)])
    sc.add(type='text', text='GREEN', x=0.5, y=0.12, size=0.07, color='#ffffff', box=GRN, at=0.3)
    out.append(sc.build())
    # 34 green stripe (Puppy holds the bowl, Kitty paints)
    sc = Scene(34, 34, '#fff1e6', transition='wipe'); room(sc, 'room', wall='#e2ece9')
    sc.add(type='easel', x=0.5, y=0.42, s=0.5, instant=True, kf={'paint': kf_abs(sc, [(S[34] + 0.3, 3), (E[34], 4)])})
    sc.animal('kitten', 0.16, 0.6, 0.16, kf={'happy': [(0, 1)]}); sc.animal('puppy', 0.85, 0.6, 0.16, facing=-1, kf={'hop': [(0, 1)]})
    sc.add(type='mixbowl', x=0.85, y=0.84, s=0.1, single=GRN, a=GRN, b=GRN, result=GRN, instant=True)
    out.append(sc.build())
    # 35 LOGO beat (~47 %): StoryBox logo + the whole cast, no subscribe ask
    sc = Scene(35, 35, '#d8f0ff', transition='zoom', pattern='rays')
    sc.add(type='img', path=LOGO, x=0.5, y=0.36, s=0.36, sticker=False, anim='bounce', sound='ding', at=0.1)
    for j, (kd, x) in enumerate((('kitten', 0.2), ('duck', 0.4), ('bunny', 0.6), ('puppy', 0.8))):
        if kd == 'duck': sc.add(type='duck', x=x, y=0.7, s=0.14, instant=True, kf={'wave': [(0, 1)], 'happy': [(0, 1)]})
        else: sc.animal(kd, x, 0.7, 0.14, kf={'wave': [(0.3 + 0.2 * j, 1)], 'hop': [(0, 1)] if kd == 'bunny' else [(0, 0)]}, facing=-1 if x > 0.5 else 1)
    out.append(sc.build())
    # 36-37 blue: the sky and the sea; Kitty paints at the seaside
    sc = Scene(36, 37, '#bde0fe', transition='whip', cam={'z': [(0, 1.0), (9, 1.1)]})
    sc.add(type='sky', anim='fade', float=False, sfx=False, horizon=0.6, sun_x=0.85, sun_y=0.15, ground='#f4d58d', instant=True)
    sc.add(type='sea', y=0.62, color='#4cc9f0', instant=True)
    sc.add(type='ship', x=0.82, y=0.6, s=0.12, instant=True)
    sc.add(type='island', x=0.3, y=0.82, s=0.4, instant=True)
    sc.add(type='easel', x=0.3, y=0.52, s=0.3, instant=True, kf={'paint': kf_abs(sc, [(word_t(37, 'swish') + 0.2, 4), (E[37], 5)])})
    sc.animal('kitten', 0.48, 0.66, 0.13, facing=-1)
    out.append(sc.build())
    # 38-40 one more: purple! we still have red and blue
    sc = Scene(38, 40, '#f3e8ff', transition='slice', cam={'x': [(0, 0.02), (10, -0.02)]}); room(sc, 'bedroom')
    sc.add(type='easel', x=0.5, y=0.4, s=0.3, instant=True, kf={'paint': [(0, 5)]})
    sc.add(type='paintpot', x=0.42, y=0.76, s=0.06, color=RED, at_abs=word_t(40, 'red') - 0.2, anim='bounce', sound='pop')
    sc.add(type='paintpot', x=0.58, y=0.76, s=0.06, color=BLU, at_abs=word_t(40, 'blue') - 0.2, anim='bounce', sound='pop')
    sc.animal('kitten', 0.2, 0.6, 0.17); sc.animal('puppy', 0.8, 0.6, 0.17, facing=-1, kf={'hop': kf_abs(sc, [(S[39], 0), (S[39] + 0.1, 1), (word_t(39, 'favourite') + 0.5, 1), (word_t(39, 'favourite') + 0.7, 0)])})
    sc.add(type='emoji', e='🤔', x=0.2, y=0.25, s=0.06, at_abs=S[40], sound='boing')
    out.append(sc.build())
    # 41 another clean bowl: red, then blue (Kitty pours)
    sc = Scene(41, 41, '#ede7f6', transition='zoom')
    sc.add(type='mixbowl', x=0.42, y=0.64, s=0.3, a=RED, b=BLU, result=PUR, color='#ffd60a', instant=True, kf={'fill': kf_abs(sc, [(S[41], 0), (S[41] + 0.5, 0), (S[41] + 1.4, 0.5), (word_t(41, 'blue') + 0.2, 0.5), (E[41] + 0.5, 1)])})
    sc.add(type='paintpot', x=0.27, y=0.36, s=0.1, color=RED, facing=1, drop=1.8, instant=True, kf={'pour': kf_abs(sc, [(S[41], 0), (S[41] + 0.5, 1), (S[41] + 1.4, 1), (S[41] + 1.7, 0)])}, sound='slosh')
    sc.add(type='paintpot', x=0.57, y=0.36, s=0.1, color=BLU, facing=-1, drop=1.8, instant=True, kf={'pour': kf_abs(sc, [(word_t(41, 'blue') - 0.3, 0), (word_t(41, 'blue') + 0.2, 1), (E[41] + 0.4, 1), (E[41] + 0.7, 0)])})
    sc.animal('kitten', 0.8, 0.6, 0.18, facing=-1)
    out.append(sc.build())
    out.append(guess(42, 43, RED, BLU, PUR, 'RED + BLUE = ?', '#e0c3fc', bowl='#ffd60a'))
    out.append(reveal(44, 45, RED, BLU, PUR, 'kitten', 'PURPLE!', bowl='#ffd60a'))
    # 46 purple things: grapes, a plum
    sc = Scene(46, 46, '#f3e8ff', transition='whip', pattern='dots')
    sc.add(type='fruit', kind='grapes', x=0.35, y=0.45, s=0.2, at_abs=word_t(46, 'grapes') - 0.2, anim='bounce', sound='pop')
    sc.add(type='fruit', kind='plum', x=0.65, y=0.47, s=0.15, at_abs=word_t(46, 'plum') - 0.3, anim='bounce', sound='pop')
    sc.add(type='bunny', x=0.85, y=0.66, s=0.14, facing=-1, instant=True, kf={'hop': [(0, 1)]})
    sc.add(type='text', text='PURPLE', x=0.5, y=0.12, size=0.07, color='#ffffff', box=PUR, at=0.3)
    out.append(sc.build())
    # 47-48 the last stripe, the whole rainbow, hooray
    sc = Scene(47, 48, '#fff1e6', transition='zoom', cam={'z': [(0, 1.15), (5, 1.0)]}); room(sc, 'room', wall='#fde2e4')
    sc.add(type='easel', x=0.5, y=0.42, s=0.52, instant=True, kf={'paint': kf_abs(sc, [(word_t(47, 'paints') + 0.2, 5), (word_t(47, 'purple') + 0.3, 6)])})
    sc.animal('kitten', 0.15, 0.6, 0.16, kf={'hop': kf_abs(sc, [(S[48], 0), (S[48] + 0.1, 1)]), 'happy': kf_abs(sc, [(S[48], 0), (S[48] + 0.1, 1)])})
    sc.animal('puppy', 0.85, 0.6, 0.16, facing=-1, kf={'hop': kf_abs(sc, [(S[48], 0), (S[48] + 0.1, 1)])})
    sc.add(type='confetti', at_abs=S[48])
    out.append(sc.build())
    # 49-50 oops: Puppy's tail bumps the bowls, everything pours into one big bowl
    sc = Scene(49, 50, '#e9f5db', transition='slice', shake_at=[{'sent': 49, 'word': 'bump'}]); sc.add(type='desk', x=0.5, y=0.82, s=0.9, instant=True)
    for j, (c, x) in enumerate(((ORA, 0.3), (GRN, 0.5), (PUR, 0.7))):
        sc.add(type='paintpot', x=x, y=0.48, s=0.08, color=c, facing=1 if x < 0.5 else -1, drop=1.4, instant=True, kf={'pour': kf_abs(sc, [(S[50], 0), (S[50] + 0.6 + 0.3 * j, 1), (E[50], 1), (E[50] + 0.5, 0)])})
    sc.add(type='mixbowl', x=0.5, y=0.68, s=0.36, a=RED, b=BLU, result=BRN, color='#adb5bd', instant=True, kf={'fill': kf_abs(sc, [(S[50], 0.1), (E[50], 1)]), 'mix': kf_abs(sc, [(S[50] + 1, 0), (E[50], 0.9)]), 'stir': [(0, 0)]})
    sc.animal('puppy', 0.12, 0.62, 0.16, kf={'wave': kf_abs(sc, [(S[49], 0), (word_t(49, 'wags'), 1), (word_t(49, 'bump') + 0.5, 0)])})
    sc.animal('kitten', 0.88, 0.62, 0.16, facing=-1)
    sc.add(type='emoji', e='😮', x=0.12, y=0.3, s=0.05, at_abs=word_t(49, 'bump'), sound='boing')
    out.append(sc.build())
    # 51-52 brown!
    sc = Scene(51, 52, '#f5ebe0', transition='zoom', cam={'z': [(0, 1.0), (6, 1.1)]})
    sc.add(type='mixbowl', x=0.5, y=0.6, s=0.34, single=BRN, a=BRN, b=BRN, result=BRN, color='#adb5bd', instant=True)
    sc.add(type='text', text='BROWN', x=0.5, y=0.14, size=0.07, color='#ffffff', box=BRN, at_abs=word_t(51, 'brown'))
    sc.animal('puppy', 0.2, 0.6, 0.17, kf={'hop': [(0, 0)]}); sc.add(type='fruit', kind='ball', color=BRN, x=0.82, y=0.5, s=0.08, at_abs=word_t(52, 'chocolate') - 0.2, anim='bounce', sound='pop')
    out.append(sc.build())
    # 53-55 brown is good too: a tree under the rainbow
    sc = Scene(53, 55, '#fff1e6', transition='wipe'); room(sc, 'room', wall='#e2ece9')
    sc.add(type='easel', x=0.5, y=0.42, s=0.52, instant=True, kf={'paint': [(0, 6)], 'tree': kf_abs(sc, [(S[54], 0), (word_t(54, 'trunk') + 0.3, 1), (word_t(54, 'leaves'), 1), (E[54], 2)])})
    sc.animal('kitten', 0.15, 0.6, 0.16, kf={'happy': kf_abs(sc, [(S[55], 0), (S[55] + 0.1, 1)])}); sc.animal('puppy', 0.85, 0.6, 0.16, facing=-1, kf={'hop': kf_abs(sc, [(S[55], 0), (S[55] + 0.1, 1)])})
    sc.add(type='brush', x=0.68, y=0.5, s=0.11, color=BRN, at_abs=S[54], out_abs=word_t(54, 'kitty'), kf={'paint': [(0, 1)]})
    out.append(sc.build())
    # 56 the next morning: Kitty and Puppy walk to Bunny's house with the rolled-up painting
    sc = Scene(56, 56, '#ffd6a5', transition='slice')
    sc.add(type='sky', anim='fade', float=False, sfx=False, horizon=0.66, sun_x=0.15, sun_y=0.3, ground='#80b918', instant=True)
    sc.add(type='hills', y=0.6, color='#70a83b', color2='#80b918', instant=True)
    sc.add(type='building', kind='house', x=0.8, y=0.5, s=0.28, color='#cdb4db', instant=True)
    sc.animal('kitten', 0.2, 0.66, 0.13, kf={'hop': [(0, 1)]}, xs=[(0, 0.1), (4, 0.45)], phase=0.3)
    sc.animal('puppy', 0.1, 0.66, 0.13, kf={'hop': [(0, 1)]}, xs=[(0, 0.0), (4, 0.33)])
    out.append(sc.build())
    # 57-58 happy birthday at Bunny's door
    sc = Scene(57, 58, '#bde0fe', transition='whip'); outdoors(sc)
    sc.add(type='building', kind='house', x=0.5, y=0.48, s=0.3, color='#cdb4db', instant=True)
    sc.animal('bunny', 0.5, 0.64, 0.14, kf={'happy': [(0, 1)]})
    sc.animal('kitten', 0.22, 0.65, 0.14, kf={'wave': kf_abs(sc, [(S[57], 1), (E[57], 0)])})
    sc.animal('puppy', 0.78, 0.65, 0.14, facing=-1, kf={'hop': kf_abs(sc, [(S[58], 0), (S[58] + 0.1, 1)])})
    sc.add(type='easel', x=0.33, y=0.58, s=0.12, stand=False, ribbon='#ff4d6d', instant=True, kf={'paint': [(0, 6)], 'tree': [(0, 2)], 'roll': [(0, 0.04)]})
    sc.add(type='emoji', e='🎈', x=0.88, y=0.3, s=0.06, at_abs=S[57], sound='pop')
    out.append(sc.build())
    # 59-60 the paper unrolls: a big bright rainbow; Bunny is delighted
    sc = Scene(59, 60, '#ffe5ec', transition='zoom', cam={'z': [(0, 1.08), (4, 1.0)]}); room(sc, 'bedroom')
    sc.add(type='easel', x=0.5, y=0.42, s=0.55, instant=True, kf={'paint': [(0, 6)], 'tree': [(0, 2)], 'roll': kf_abs(sc, [(word_t(59, 'unrolls'), 0.05), (word_t(59, 'unrolls') + 1.5, 1)])})
    sc.animal('bunny', 0.86, 0.62, 0.16, facing=-1, kf={'happy': kf_abs(sc, [(S[60], 0), (S[60] + 0.1, 1)]), 'hop': [(0, 0.6)] + kf_abs(sc, [(S[60], 0.6), (S[60] + 0.1, 1)])})
    sc.add(type='confetti', at_abs=word_t(59, 'rainbow')); sc.add(type='emoji', e='💖', x=0.86, y=0.28, s=0.05, at_abs=S[60], sound='ding')
    out.append(sc.build())
    # 61-62 "from only three colours!" "Only three? How?"
    sc = Scene(61, 62, '#fff3e0', transition='slice', cam={'z': [(0, 1.0), (3.5, 1.14)], 'x': [(0, 0.04), (3.5, -0.02)]}); sc.add(type='desk', x=0.5, y=0.82, s=0.9, instant=True)
    for j, c in enumerate((RED, YEL, BLU)): sc.add(type='paintpot', x=0.4 + j * 0.1, y=0.68, s=0.08, color=c, at_abs=word_t(61, 'three') + 0.15 * j, anim='bounce', sound='pop')
    sc.animal('kitten', 0.15, 0.62, 0.16, kf={'wave': [(0, 1)]}); sc.animal('bunny', 0.85, 0.62, 0.16, facing=-1, kf={'hop': [(0, 1)]})
    sc.add(type='emoji', e='❓', x=0.85, y=0.28, s=0.05, at_abs=S[62], sound='boing')
    out.append(sc.build())
    # 63-65 the friends show Bunny: three bowls, one per mix
    sc = Scene(63, 65, '#e7f6ff', transition='zoom', pattern='dots', cam={'z': [(0, 1.12), (8, 1.0)], 'x': [(0, -0.03), (8, 0.03)]})
    for j, (a, b, c, s0) in enumerate(((RED, YEL, ORA, 63), (YEL, BLU, GRN, 64), (RED, BLU, PUR, 65))):
        sc.add(type='mixbowl', x=0.25 + 0.25 * j, y=0.62, s=0.2, a=a, b=b, result=c, at_abs=S[s0] - 0.1, anim='bounce', sound='pop', kf={'stir': kf_abs(sc, [(S[s0], 1)]), 'mix': kf_abs(sc, [(S[s0] + 0.4, 0), (E[s0], 1)])})
    sc.animal('puppy', 0.08, 0.72, 0.12, kf={'hop': [(0, 1)]}); sc.animal('kitten', 0.92, 0.72, 0.12, facing=-1, kf={'hop': [(0, 1)]}, phase=0.4)
    out.append(sc.build())
    # 66 primary colours: three big pots
    sc = Scene(66, 66, '#fffcf2', transition='whip', cam={'z': [(0, 1.0), (7, 1.1)]})
    for j, c in enumerate((RED, YEL, BLU)): sc.add(type='paintpot', x=0.3 + 0.2 * j, y=0.55, s=0.15, color=c, at=0.1 + 0.25 * j, anim='bounce', sound='pop')
    sc.add(type='kitten', x=0.12, y=0.66, s=0.13, instant=True, kf={'hop': [(0, 1)]}, xs=[(0, 0.1), (7, 0.9)])
    sc.add(type='text', text='PRIMARY COLOURS', x=0.5, y=0.16, size=0.065, color='#1b1712', box=YEL, at_abs=word_t(66, 'primary'))
    out.append(sc.build())
    # 67-68 say it together: the whole cast hops on the hill, the three mixes pop up one by one
    sc = Scene(67, 68, '#bde0fe', transition='zoom'); outdoors(sc)
    for j, (kd, x) in enumerate((('kitten', 0.2), ('bunny', 0.4), ('puppy', 0.6))): sc.animal(kd, x, 0.66, 0.13, kf={'hop': [(0, 1)]}, phase=0.3 * j)
    sc.add(type='duck', x=0.8, y=0.68, s=0.13, instant=True, kf={'hop': [(0, 1)]}, facing=-1)
    for j, (txt, bx, w) in enumerate((('RED + YELLOW = ORANGE', ORA, 'red'), ('YELLOW + BLUE = GREEN', GRN, 'yellow'), ('RED + BLUE = PURPLE', PUR, 'red'))):
        t_in = word_t(68, w, 1 if j == 2 else 0)
        sc.add(type='text', text=txt, x=0.5, y=0.1 + 0.09 * j, size=0.042, color='#ffffff', box=bx, at_abs=t_in, sound='ding')
    out.append(sc.build())
    # 69 lots of colours -> brown (all leftover paint pots tip into the bowl)
    sc = Scene(69, 69, '#f5ebe0', transition='slice')
    sc.add(type='mixbowl', x=0.5, y=0.62, s=0.3, a=GRN, b=PUR, result=BRN, color='#adb5bd', instant=True, kf={'stir': [(0, 1)], 'mix': [(0.3, 0), (3.5, 1)]})
    sc.animal('bunny', 0.18, 0.6, 0.15); sc.add(type='text', text='BROWN', x=0.5, y=0.14, size=0.07, color='#ffffff', box=BRN, at_abs=word_t(69, 'brown'))
    out.append(sc.build())
    # 70-71 ending: the finished picture, everyone waves, see you next time
    sc = Scene(70, 71, '#ffe8d6', transition='zoom', cam={'z': [(0, 1.0), (8, 1.06)]}); room(sc)
    sc.add(type='easel', x=0.5, y=0.47, s=0.36, instant=True, kf={'paint': [(0, 6)], 'tree': [(0, 2)]})
    for j, (kd, x) in enumerate((('kitten', 0.14), ('bunny', 0.32), ('puppy', 0.86))):
        sc.animal(kd, x, 0.62, 0.15, facing=-1 if x > 0.5 else 1, kf={'wave': kf_abs(sc, [(S[71], 0), (S[71] + 0.1, 1)]), 'happy': kf_abs(sc, [(S[71], 0), (S[71] + 0.1, 1)])})
    sc.add(type='duck', x=0.68, y=0.64, s=0.13, instant=True, facing=-1, kf={'wave': kf_abs(sc, [(S[71], 0), (S[71] + 0.1, 1)])})
    sc.add(type='punch', text='SEE YOU NEXT TIME!', x=0.5, y=0.13, size=0.065, box=YEL, at_abs=S[71])
    out.append(sc.build())
    return out

def guess(s0, s1, a, b, res, txt, bg, bowl='#4cc9f0'):
    sc = Scene(s0, s1, bg, transition='zoom', cam={'z': [(0, 1.0), (4, 1.12)]})
    sc.add(type='mixbowl', x=0.5, y=0.56, s=0.36, a=a, b=b, result=res, color=bowl, instant=True, kf={'stir': [(0, 0)]})
    sc.add(type='text', text=txt, x=0.5, y=0.12, size=0.07, color='#1b1712', box='#ffffff', at=0.2)
    sc.add(type='emoji', e='🤔', x=0.82, y=0.42, s=0.07, at_abs=S[s1], sound='boing')
    countdown(sc, s1)
    return sc.build()

def reveal(s0, s1, a, b, res, who, txt, bowl='#4cc9f0'):
    sc = Scene(s0, s1, '#fffcf2', transition='slice')
    stir_t = S[s0]; rev = S[s1]
    sc.add(type='mixbowl', x=0.42, y=0.6, s=0.34, a=a, b=b, result=res, color=bowl, instant=True,
           kf={'stir': kf_abs(sc, [(stir_t, 1), (rev, 1), (rev + 0.3, 0)]), 'mix': kf_abs(sc, [(stir_t + 0.2, 0), (rev, 1)])})
    sc.animal(who, 0.8, 0.6, 0.18, facing=-1, kf={'happy': kf_abs(sc, [(rev, 0), (rev + 0.1, 1)]), 'hop': kf_abs(sc, [(rev, 0), (rev + 0.1, 1), (E[s1], 1), (E[s1] + 0.2, 0)])})
    sc.add(type='punch', text=txt, x=0.5, y=0.14, size=0.09, box=res, at_abs=rev + 0.1)
    sc.add(type='confetti', at_abs=rev + 0.1)
    return sc.build()

def main():
    scenes = build()
    for s in scenes:   # ACTING: nobody stands frozen; a gentle idle bounce for every animal that has no hop keys (QA: motion every 1 s)
        for it in s['items']:
            if it['type'] in ('kitten', 'puppy', 'bunny', 'duck') and 'hop' not in it.get('kf', {}):
                it.setdefault('kf', {})['hop'] = [(0, 0.6)]
    scenes[0].pop('at', None)
    proj = dict(format='long', captions=True, caption_color='#7bdff2', music={'level': 0.3}, sting=[0.0], tail=1.2, scenes=scenes)
    json.dump(proj, open(os.path.join(P, 'scenes.json'), 'w'), ensure_ascii=False)
    print(len(scenes), 'scenes')

if __name__ == '__main__':
    main()
