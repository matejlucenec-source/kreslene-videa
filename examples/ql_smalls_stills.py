"""Quietly Legendary: 'Robert Smalls: the man who sailed a Confederate ship to freedom' (16:9 documentary from still pictures).
Run from the repo root after voice.py:  python3 examples/ql_smalls_stills.py [en|sk]  -> videos/ql_smalls_<lang>/stills.json
The Slovak version uses the same 84-sentence order and the same pictures (img/ is shared), with Slovak labels.
Pictures (videos/ql_smalls_en/img/, downloaded from Wikimedia Commons; see the credits in the hand-over) are public domain
except monument.jpg (Ken Lund, CC BY-SA 2.0). Shots are anchored on sentence numbers of script.json (0-based)."""
import json, os, sys
LANG = sys.argv[1] if len(sys.argv) > 1 else 'en'
P = f'videos/ql_smalls_{LANG}'
W = json.load(open(f'{P}/audio/vo.words.json'))
start = {}
for w in W: start[w['sent']] = min(start.get(w['sent'], 1e9), w['s'])
END = W[-1]['e'] + 2.5
L = lambda half: [0.26 if half == 'l' else 0.74, 0.5]   # stereo cards: centre of the left / right picture
from PIL import Image
def span_frac(img, c, z):
    """stills.py 'focus' is a fraction of the scroll span; turn a point of the picture (fractions) into it"""
    iw, ih = Image.open(f'{P}/img/{img}').size; sc = max(1920 / iw, 1080 / ih) * z
    out = []
    for f, n, Wd in ((c[0], iw, 1920), (c[1], ih, 1080)):
        span = n * sc - Wd
        out.append(0.5 if span < 1 else round(min(1, max(0, (f * n * sc - Wd / 2) / span)), 3))
    return out
Z0 = {'beaufort_bay.jpg': 2.1, 'beaufort_bay2.jpg': 2.1, 'sumter_stereo.jpg': 2.5}   # stereo cards: always start on one picture
# (first sentence, image, move, focus, zoom, label)
SHOTS = [
    (0, 'sumter_flag.jpg', 'in', [0.5, 0.45], 1.25, 'Charleston Harbor, May 1862'),
    (2, 'harper_sheet.jpg', 'in', [0.74, 0.5], 2.2, None),
    (4, 'smalls_harper.jpg', 'in', [0.5, 0.22], 1.3, 'Robert Smalls'),
    (6, 'map_batteries.jpg', 'up', [0.55, 0.5], 1.3, None),
    (8, 'beaufort_bay.jpg', 'in', L('l'), 2.3, 'Beaufort, South Carolina'),
    (10, 'chs_roof.jpg', 'in', [0.5, 0.5], 1.2, 'Charleston'),
    (12, 'steamers_wharf.jpg', 'right', [0.5, 0.55], 1.25, None),
    (13, 'map_1861.jpg', 'left', [0.45, 0.5], 1.35, None),
    (15, 'harper_sheet.jpg', 'in', [0.73, 0.5], 1.9, 'The Planter'),
    (17, 'smalls_young.jpg', 'in', [0.5, 0.35], 1.2, None),
    (19, 'map_1861.jpg', 'in', [0.22, 0.4], 2.0, None),
    (21, 'army_wharf.jpg', 'in', [0.5, 0.45], 1.25, '12 May 1862'),
    (23, 'heroes_ebony.jpg', 'down', [0.5, 0.45], 1.3, None),
    (24, 'steamers_wharf.jpg', 'in', [0.4, 0.5], 1.6, '3 a.m.'),
    (26, 'harper_sheet.jpg', 'in', [0.78, 0.55], 2.5, None),
    (28, 'chs_roof.jpg', 'right', [0.35, 0.65], 1.8, 'North Atlantic Wharf'),
    (31, 'heroes_ebony.jpg', 'up', [0.5, 0.6], 1.5, None),
    (33, 'map_batteries.jpg', 'in', [0.5, 0.35], 1.8, None),
    (35, 'map_1861.jpg', 'right', [0.65, 0.6], 1.8, None),
    (38, 'sumter_stereo.jpg', 'in', [0.25, 0.47], 2.7, 'Fort Sumter, 4:15 a.m.'),
    (40, 'sumter_flag.jpg', 'out', [0.5, 0.35], 1.4, None),
    (42, 'alston_poster.jpg', 'in', [0.3, 0.3], 1.3, None),
    (43, 'map_1861.jpg', 'right', [0.85, 0.6], 2.0, None),
    (45, 'harper_sheet.jpg', 'in', [0.74, 0.45], 2.6, None),
    (47, 'map_portroyal.jpg', 'in', [0.15, 0.82], 2.4, 'The Union blockade'),
    (50, 'smalls_harper.jpg', 'in', [0.5, 0.24], 1.7, None),
    (52, 'heroes_ebony.jpg', 'down', [0.5, 0.4], 1.25, None),
    (55, 'map_batteries.jpg', 'left', [0.45, 0.55], 1.6, None),
    (56, 'smalls_young.jpg', 'out', [0.5, 0.35], 1.35, None),
    (57, 'harper_sheet.jpg', 'out', [0.5, 0.5], 1.15, 'Harper\'s Weekly, 14 June 1862'),
    (60, 'steamers_wharf.jpg', 'left', [0.6, 0.55], 1.5, None),
    (62, 'alston_poster.jpg', 'in', [0.78, 0.28], 2.2, None),
    (64, 'smalls_house.jpg', 'in', [0.5, 0.5], 1.2, 'Beaufort, January 1864'),
    (66, 'beaufort_bay2.jpg', 'in', L('l'), 2.3, None),
    (67, 'radical_leg.jpg', 'up', [0.5, 0.45], 1.6, 'South Carolina legislature'),
    (68, 'smalls_brady.jpg', 'in', [0.5, 0.25], 1.3, 'U.S. Congressman, 1875-1887'),
    (70, 'smalls_brady2.jpg', 'out', [0.5, 0.3], 1.35, '1839-1915'),
    (71, 'map_1861.jpg', 'in', [0.5, 0.5], 1.15, None),
    (74, 'harper_sheet.jpg', 'out', [0.74, 0.5], 2.0, None),
    (76, 'heroes_ebony.jpg', 'in', [0.5, 0.5], 1.2, None),
    (78, 'tabernacle.jpg', 'up', [0.5, 0.5], 1.3, 'Beaufort'),
    (79, 'monument.jpg', 'in', [0.35, 0.45], 1.35, None),
    (81, 'smalls_brady.jpg', 'in', [0.5, 0.22], 1.7, None),
    (83, 'smalls_harper.jpg', 'out', [0.5, 0.33], 1.3, None),
]
SKL = {'Charleston Harbor, May 1862': 'Prístav Charleston, máj 1862', 'Beaufort, South Carolina': 'Beaufort, Južná Karolína', 'The Planter': 'Planter', '12 May 1862': '12. mája 1862', '3 a.m.': '3:00 ráno', 'North Atlantic Wharf': 'Severoatlantické mólo', 'Fort Sumter, 4:15 a.m.': 'Fort Sumter, 4:15 ráno', 'The Union blockade': 'Blokáda Únie', "Harper's Weekly, 14 June 1862": "Harper's Weekly, 14. júna 1862", 'Beaufort, January 1864': 'Beaufort, január 1864', 'South Carolina legislature': 'Zákonodarný zbor Južnej Karolíny', 'U.S. Congressman, 1875-1887': 'Kongresman USA, 1875 – 1887'}
shots = []
for i, (n, img, mv, foc, z, lab) in enumerate(SHOTS):
    t0 = 0.0 if i == 0 else start[n] - 0.25
    t1 = END if i == len(SHOTS) - 1 else start[SHOTS[i + 1][0]] - 0.25
    sh = {'img': f'img/{img}', 'dur': round(t1 - t0, 2), 'move': mv, 'focus': span_frac(img, foc, z), 'zoom': z}
    z0 = Z0.get(img) or (z * 0.9 if z >= 1.8 else None)   # strong crops start already pushed in
    if z0: sh['zoom0'] = round(z0, 2); sh['focus'] = span_frac(img, foc, z0)
    if lab: sh['label'] = SKL.get(lab, lab) if LANG == 'sk' else lab
    shots.append(sh)
json.dump({'format': 'long', 'grade': 'sepia', 'grain': 0.05, 'vignette': 0.55, 'flicker': 0.0, 'fade': 0.8,
           'audio': 'audio/vo.wav', 'music': 'audio/music.wav', 'music_level': 0.12, 'shots': shots},
          open(f'{P}/stills.json', 'w'), indent=0)
print(len(shots), 'shots', round(END, 1), 's', 'max', max(s['dur'] for s in shots))
