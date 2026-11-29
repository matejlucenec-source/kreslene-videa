import json
A = [('🦁','LION','ROAR!','#ffbe0b'),('🐘','ELEPHANT','TOOT!','#8ecae6'),('🐄','COW','MOO!','#06d6a0'),('🐶','DOG','WOOF!','#ff9f1c'),('🐱','CAT','MEOW!','#ff4d6d'),
     ('🐸','FROG','RIBBIT!','#06d6a0'),('🦆','DUCK','QUACK!','#3a86ff'),('🐷','PIG','OINK!','#ffafcc'),('🐑','SHEEP','BAA!','#a2d2ff'),('🐴','HORSE','NEIGH!','#fb8500'),
     ('🐓','ROOSTER','COCK-A-DOODLE!','#ffbe0b'),('🐒','MONKEY','OOH OOH AH!','#8338ec'),('🐍','SNAKE','HISS!','#06d6a0'),('🐝','BEE','BUZZ!','#ffd166'),('🦉','OWL','HOOT!','#1d2f6b'),
     ('🐻','BEAR','GRR!','#bc6c25'),('🐺','WOLF','AWOOO!','#3a86ff'),('🐧','PENGUIN','SQUAWK!','#8ecae6'),('🦒','GIRAFFE','SO TALL!','#ffbe0b'),('🐢','TURTLE','SLOW!','#06d6a0'),
     ('🐬','DOLPHIN','CLICK CLICK!','#3a86ff'),('🦓','ZEBRA','STRIPES!','#ff4d6d'),('🐊','CROCODILE','SNAP!','#06d6a0'),('🦊','FOX','THAT\'S ME!','#ff9f1c')]
LOGO = '/home/claude/kreslene/assets/brand/logos/animals.png'
def build(fmt, animals, dur):
    short = fmt == 'short'; cx = 0.5; cy = 0.42 if short else 0.48; big = 0.6 if short else 0.3
    sc = [dict(dur=4.0, bg='#a2d2ff', pattern='rays', items=[dict(type='img', path=LOGO, x=0.5, y=0.38 if short else 0.45, s=0.7 if short else 0.32, sticker=False, anim='bounce'),
          dict(type='punch', text='GUESS THE ANIMAL!', x=0.5, y=0.72 if short else 0.86, size=0.08 if short else 0.05, box='#ffbe0b', at=1.0)])]
    for k, (e, name, snd, bg) in enumerate(animals):
        c = 0.42 * dur / 11
        sc.append(dict(dur=dur, bg=bg, pattern=['rays', 'dots', 'stripes', 'grid'][k % 4], transition=['wipe', 'zoom', 'slice', 'whip'][k % 4], items=[
          dict(type='punch', text='WHO AM I?', x=0.5, y=0.12 if short else 0.13, size=0.08 if short else 0.05, box='#ffffff', out=dur * 0.45),
          dict(type='emoji', e=e, x=cx, y=cy, s=big, reveal=dur * 0.45, anim='bounce', sticker=True),
          dict(type='punch', text='3', x=0.85 if short else 0.82, y=0.12 if short else 0.2, size=0.12 if short else 0.08, box='#ff4d6d', at=dur * 0.12, out=dur * 0.23),
          dict(type='punch', text='2', x=0.85 if short else 0.82, y=0.12 if short else 0.2, size=0.12 if short else 0.08, box='#ffbe0b', at=dur * 0.23, out=dur * 0.34),
          dict(type='punch', text='1', x=0.85 if short else 0.82, y=0.12 if short else 0.2, size=0.12 if short else 0.08, box='#06d6a0', at=dur * 0.34, out=dur * 0.45),
          dict(type='confetti', at=dur * 0.45),
          dict(type='punch', text=name + '!', x=0.5, y=0.12 if short else 0.13, size=0.1 if short else 0.065, box='#ffbe0b', at=dur * 0.46),
          dict(type='burst', text=snd, x=0.73 if short else 0.75, y=0.7 if short else 0.72, s=0.42 if short else 0.2, size=0.05 if short else 0.028, color='#ffffff', at=dur * 0.62),
          dict(type='emoji', e='🦊', x=0.18, y=0.82 if short else 0.8, s=0.22 if short else 0.11, rot=-8, at=0.2, sfx=False),
        ]))
    return dict(format=fmt, silent=True, music={'level': 0.42}, sting=[0.0], scenes=sc)
import os
for d in ('animals_long', 'animals_short'): os.makedirs(d, exist_ok=True)
json.dump(build('long', A, 11.0), open('animals_long/scenes.json', 'w'), ensure_ascii=False)
json.dump(build('short', [A[0], A[2], A[5], A[3], A[23]], 9.0), open('animals_short/scenes.json', 'w'), ensure_ascii=False)
print('ok')
