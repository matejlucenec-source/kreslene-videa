import json, sys
T = {
 'en': dict(stop='STOP!', try_='TRY IT', nothing='NOTHING.', sneak='SNEAK ATTACK!', squirm='SQUIRMING!', l=['same fingers', 'same spot', 'different result'], why='WHY?',
            cereb='CEREBELLUM', command='COMMAND', copy='COPY', predict='PREDICTION', match='MATCH!', down='VOLUME DOWN', expected='EXPECTED = BORING',
            surprise='SURPRISE = TICKLE', ucl='University College London', instant='INSTANT', barely='barely tickles', delay='+ TINY DELAY', more='MORE TICKLISH!',
            other='"someone else!"', mute=['you → muted', 'the world → noticed'], rats='RATS CHIRP!', apes='APES LAUGH', know='Now you know!', again='TRY AGAIN'),
 'sk': dict(stop='STOP!', try_='SKÚS TO', nothing='NIČ.', sneak='ÚTOK ZOZADU!', squirm='SMIECH!', l=['rovnaké prsty', 'rovnaké miesto', 'iný výsledok'], why='PREČO?',
            cereb='MOZOČEK', command='PRÍKAZ', copy='KÓPIA', predict='PREDPOVEĎ', match='ZHODA!', down='STÍŠIŤ', expected='OČAKÁVANÉ = NUDA',
            surprise='PREKVAPENIE = ŠTEKLENIE', ucl='Univerzita v Londýne', instant='HNEĎ', barely='takmer nešteklí', delay='+ MALÉ ONESKORENIE', more='ŠTEKLÍ VIAC!',
            other='„niekto iný!“', mute=['ty → stíšené', 'svet → všimnuté'], rats='POTKANY PÍSKAJÚ!', apes='ĽUDOOPY SA SMEJÚ', know='Teraz to vieš!', again='SKÚS ZNOVA'),
}
def S(n, plus=0): return {'sent': n, 'plus': plus}
def build(lang):
    t = T[lang]
    M = lambda **k: dict(type='mascot', x=0.86, y=0.98, s=0.17, **k)
    E = lambda e, x, y, s, **k: dict(type='emoji', e=e, x=x, y=y, s=s, **k)
    P = lambda text, x, y, size=0.06, **k: dict(type='punch', text=text, x=x, y=y, size=size, **k)
    X = lambda text, x, y, size=0.04, **k: dict(type='text', text=text, x=x, y=y, size=size, box=k.pop('box', '#ffffff'), **k)
    sc = [
     dict(bg='#3a86ff', pattern='rays', items=[E('🧠', 0.38, 0.42, 0.2, anim='bounce'), P(t['stop'], 0.38, 0.16, 0.07, box='#ff4d6d', color='#ffffff', at=0.05),
          E('☝️', 0.62, 0.5, 0.1, at=S(0, 2.2)), M(expr='wow', pose='up')]),
     dict(at=S(1), bg='#ffbe0b', pattern='dots', items=[E('🖐️', 0.38, 0.45, 0.22, anim='bounce'), P(t['try_'], 0.38, 0.16, box='#ffffff'), M(expr='think', pose='think')]),
     dict(at=S(2), bg='#8ecae6', pattern='grid', items=[E('😐', 0.38, 0.45, 0.2), P(t['nothing'], 0.38, 0.15, box='#1d2f6b', color='#ffffff', rot=3), M(expr='flat', pose='shrug')]),
     dict(at=S(3), bg='#8338ec', pattern='stripes', items=[E('🥷', 0.28, 0.48, 0.2, anim='slide', **{'from': 'left'}), E('🙀', 0.55, 0.42, 0.13, at=S(3, 1.6)),
          P(t['sneak'], 0.4, 0.14, box='#ffbe0b'), M(expr='wow', pose='down', look=-1)]),
     dict(at=S(4), bg='#ff4d6d', pattern='rays', items=[E('🤣', 0.38, 0.45, 0.24, anim='bounce'), P(t['squirm'], 0.38, 0.15, box='#ffffff', at=S(4, 0.4)), M(expr='grin', pose='cheer')]),
     dict(at=S(5), bg='#06d6a0', pattern='grid', items=[dict(type='list', x=0.1, y=0.25, size=0.035, items=t['l'], ats=[S(5, 0.1), S(5, 0.8), S(5, 1.5)]),
          P(t['why'], 0.55, 0.45, 0.08, box='#ff4d6d', color='#ffffff', at=S(5, 3.0)), M(expr='think', pose='think')]),
     dict(at=S(6), bg='#1d2f6b', pattern='rays', items=[E('🧠', 0.38, 0.45, 0.24, anim='bounce'), X(t['cereb'], 0.38, 0.13, 0.045, at=S(6, 2.5)),
          dict(type='arrow', **{'from': [0.38, 0.2]}, to=[0.43, 0.42], color='#ffbe0b', at=S(6, 2.7)), M(expr='happy', pose='present')]),
     dict(at=S(7), bg='#ffd166', pattern='dots', items=[E('🧠', 0.18, 0.45, 0.15), dict(type='arrow', **{'from': [0.27, 0.45]}, to=[0.5, 0.45], color='#ff4d6d', bend=0, at=S(7, 0.8)),
          E('💪', 0.6, 0.45, 0.15, at=S(7, 1.4)), X(t['command'], 0.39, 0.3, 0.032, at=S(7, 0.9)), E('📄', 0.25, 0.75, 0.09, at=S(8, 0.6)), X(t['copy'], 0.36, 0.75, 0.032, at=S(8, 0.8)),
          M(expr='happy', pose='point', flip=True)]),
     dict(at=S(9), bg='#cdeffd', pattern='dots', items=[E('🔮', 0.38, 0.45, 0.22, anim='bounce'), P(t['predict'], 0.38, 0.14, box='#8338ec', color='#ffffff'), M(expr='think', pose='think')]),
     dict(at=S(10), bg='#06d6a0', pattern='grid', items=[E('🔮', 0.2, 0.45, 0.14), E('🖐️', 0.56, 0.45, 0.14, at=S(10, 0.8)), dict(type='burst', text='=', x=0.38, y=0.45, s=0.1, size=0.05, at=S(10, 1.6)),
          P(t['match'], 0.38, 0.15, box='#ffbe0b', at=S(11, 0.3)), E('🔉', 0.38, 0.75, 0.1, at=S(11, 2.0)), X(t['down'], 0.52, 0.75, 0.03, at=S(11, 2.1)), M(expr='happy', pose='hips')]),
     dict(at=S(12), bg='#8ecae6', pattern='stripes', items=[P(t['expected'], 0.4, 0.3, 0.05, box='#ffffff', rot=-3), E('🥱', 0.4, 0.58, 0.14, at=S(12, 0.8)), M(expr='flat', pose='down')]),
     dict(at=S(13), bg='#ff4d6d', pattern='rays', items=[E('🎁', 0.38, 0.5, 0.2, anim='bounce'), P(t['surprise'], 0.38, 0.15, 0.05, box='#ffbe0b'), M(expr='grin', pose='cheer')]),
     dict(at=S(14), bg='#ffbe0b', pattern='rays', items=[E('🤖', 0.3, 0.48, 0.22, anim='drop'), X(t['ucl'], 0.38, 0.13, 0.035, at=S(14, 1.0)), E('🧽', 0.55, 0.55, 0.1, at=S(15, 1.2)),
          E('🖐️', 0.6, 0.38, 0.09, at=S(15, 0.5)), M(expr='happy', pose='present')]),
     dict(at=S(16), bg='#cdeffd', pattern='dots', items=[E('⚡', 0.25, 0.42, 0.13), X(t['instant'], 0.25, 0.68, 0.04), E('😐', 0.52, 0.42, 0.13, at=S(16, 1.2)), X(t['barely'], 0.52, 0.68, 0.03, at=S(16, 1.3)),
          M(expr='flat', pose='shrug')]),
     dict(at=S(17), bg='#ff4d6d', pattern='rays', items=[E('⏱️', 0.25, 0.45, 0.16, anim='bounce'), P(t['delay'], 0.38, 0.15, 0.045, box='#ffffff', at=S(17, 0.6)),
          E('🤣', 0.55, 0.48, 0.16, at=S(17, 3.0)), P(t['more'], 0.45, 0.78, 0.05, box='#ffbe0b', at=S(17, 3.2)), M(expr='wow', pose='up')]),
     dict(at=S(18), bg='#8338ec', pattern='stripes', items=[E('👻', 0.38, 0.45, 0.22, anim='bounce'), X(t['other'], 0.38, 0.14, 0.045), M(expr='wow', pose='down')]),
     dict(at=S(19), bg='#06d6a0', pattern='dots', items=[E('🔍', 0.22, 0.45, 0.16, anim='bounce'), dict(type='list', x=0.36, y=0.35, size=0.035, items=t['mute'], ats=[S(21, 0.3), S(21, 2.5)]),
          E('🙋', 0.5, 0.75, 0.1, at=S(20, 0.5)), M(expr='happy', pose='present')]),
     dict(at=S(22), bg='#fb5607', pattern='stripes', items=[E('🐀', 0.25, 0.5, 0.18, anim='slide', **{'from': 'left'}), E('🎵', 0.42, 0.32, 0.08, at=S(22, 3.0)), P(t['rats'], 0.4, 0.14, 0.045, box='#ffffff', at=S(22, 3.2)),
          E('🦍', 0.58, 0.55, 0.16, at=S(23)), X(t['apes'], 0.58, 0.82, 0.03, at=S(23, 0.4)), M(expr='grin', pose='cheer')]),
     dict(at=S(24), bg='#3a86ff', pattern='rays', items=[E('🧠', 0.3, 0.45, 0.18, anim='bounce'), E('🎁', 0.5, 0.5, 0.12, at=S(24, 2.5)), M(expr='happy', pose='wave')]),
     dict(at=S(25), bg='#8338ec', pattern='rays', items=[dict(type='burst', text=t['know'], x=0.3, y=0.42, s=0.26, size=0.04, color='#ffbe0b'), P(t['again'], 0.55, 0.7, 0.05, box='#ff4d6d', color='#ffffff', at=S(25, 3.0)),
          M(expr='cool', pose='cheer')]),
    ]
    return dict(format='long', mascots={'host': {'shirt': '#1fd5ff' if lang == 'en' else '#ffbe0b', 'hair': '#2b1a12'}}, music={'level': 0.1}, sting=False, scenes=sc)
for lang in ('en', 'sk'):
    json.dump(build(lang), open(f'tickle_{lang}/scenes.json', 'w'), ensure_ascii=False, indent=0)
print('ok')
