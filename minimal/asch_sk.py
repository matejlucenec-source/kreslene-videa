"""Príbehobox pilot (minimal documentary look): the Asch conformity experiment -> you, at a meeting, laughing at a joke.
python3 minimal/asch_sk.py videos/aschshort_sk [--still t1,t2,..]"""
import sys, os, json, math
sys.path.insert(0, os.path.dirname(__file__))
from mini import *

proj = sys.argv[1]
words = json.load(open(os.path.join(proj, 'audio', 'vo.words.json')))
T = Timing(words)
END = words[-1]['e'] + 0.35


def card(c, cx, cy, s=1.0, glow=0.0, wrong=0.0, k=1.0):
    """Asch's card: reference line left, A B C right; C matches."""
    if k <= 0: return
    c.save(); c.translate(cx, cy); c.scale(s * (0.9 + 0.1 * k), s * (0.9 + 0.1 * k))
    rrect(c, -360, -220, 720, 440, 26); c.set_source_rgba(0.95, 0.94, 0.9, k); c.fill()
    c.set_source_rgba(0.75, 0.73, 0.7, k); c.set_line_width(4); c.move_to(-110, -180); c.line_to(-110, 180); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(16)
    c.set_source_rgba(0.12, 0.12, 0.13, k); c.move_to(-235, 150); c.line_to(-235, -110); c.stroke()  # reference 260
    lens = {'A': 170, 'B': 340, 'C': 260}
    c.select_font_face('Fira Sans', 0, cairo.FONT_WEIGHT_BOLD); c.set_font_size(52)
    for i, (lab, L) in enumerate(lens.items()):
        x = -10 + i * 120
        col = (0.12, 0.12, 0.13)
        if lab == 'C' and glow > 0:
            g = cairo.RadialGradient(x, 150 - L / 2, 10, x, 150 - L / 2, 170); g.add_color_stop_rgba(0, *GREEN, 0.45 * glow); g.add_color_stop_rgba(1, *GREEN, 0)
            c.set_source(g); c.arc(x, 150 - L / 2, 170, 0, 2 * math.pi); c.fill(); col = tuple(a + (b - a) * glow for a, b in zip(col, (0.1, 0.62, 0.3)))
        if lab == 'A' and wrong > 0: col = tuple(a + (b - a) * wrong for a, b in zip(col, (0.85, 0.2, 0.18)))
        c.set_source_rgba(*col, k); c.set_line_width(16); c.move_to(x, 150); c.line_to(x, 150 - L); c.stroke()
        e = c.text_extents(lab); c.move_to(x - e.x_advance / 2, 205); c.show_text(lab)
    c.restore()


SEATS = [140 + i * 115 for i in range(8)]
STUDENT = 6


def table_scene(c, t, appear=None, bubbles=None, student_k=None, focus=None, ally=None, ally_k=0.0, dim=0.0):
    room(c, t)
    cam = 1.0
    c.save()
    if focus:
        z, fx, fy = focus; c.translate(W / 2, fy); c.scale(z, z); c.translate(-fx, -fy)
    for i, x in enumerate(SEATS):
        k = 1.0 if appear is None else appear[i]
        if k <= 0: continue
        isst = i == STUDENT
        a = clamp(k)
        y = GROUND - 30 + (1 - k) * 40
        nod = 0
        fill = ORANGE if isst else (GREEN if (ally == i and ally_k > 0) else None)
        figure(c, x, y, 0.72, col=INK, fill=fill, sit=True, arms=(-0.12, 0.12), alpha=a, t=t,
               head=(math.sin(t * 7) * 0.05 if isst and student_k == 'nervous' else 0))
    # table in front
    c.set_source_rgb(0.30, 0.24, 0.19); c.rectangle(60, 1150, 960, 26); c.fill()
    c.set_source_rgb(0.22, 0.17, 0.13); c.rectangle(60, 1176, 960, 150); c.fill()
    c.set_source_rgba(1, 1, 1, 0.05); c.rectangle(60, 1150, 960, 6); c.fill()
    if bubbles:
        for i, (txt, col, kk) in bubbles.items():
            bubble(c, SEATS[i], 960, txt, col, kk, size=50)
    c.restore()
    if dim: c.set_source_rgba(0, 0, 0, dim); c.paint()


def scene(c, t):
    S = T.S
    i = max(k for k in S if S[k] <= t + 0.08) if t >= S[0] else 0
    lt = t - S[i]
    if i in (0, 13):
        dark(c, (0.12, 0.12, 0.13))
        z = 1.0 + 0.04 * lt
        card(c, W / 2, 1070, 1.05 * z, glow=1.0 if i == 0 else fade(t, S[13] + 0.6), wrong=fade(t, T.find(0, 'zlú')) if i == 0 else 0)
        badge(c, 'Vidíš', 'C', 1.0, GREEN, x=70, y=270)
        if i == 0: badge(c, 'Povieš', 'A', 1.0, RED, x=330, y=270)
    elif i == 1:
        ap = [pop(t, S[1] + 0.25 + j * 0.28) for j in range(8)]
        table_scene(c, t, appear=ap)
        badge(c, 'Rok', '1951', pop(t, S[1]), YEL)
    elif i == 2:
        dark(c, (0.12, 0.12, 0.13))
        card(c, W / 2, 1080, 1.12 + 0.03 * lt, glow=fade(t, T.find(2, 'rovnako'), 0.4))
        badge(c, 'Správne je', 'C', pop(t, T.find(2, 'rovnako')), GREEN)
    elif i == 3:
        bub = {}
        tw = T.find(3, 'povedia')
        n = 0
        for j in range(8):
            if j == STUDENT: continue
            bub[j] = ('A', RED, pop(t, tw + n * 0.22, 0.25)); n += 1
        table_scene(c, t, bubbles=bub)
        badge(c, 'Herci', '7 z 8', pop(t, S[3] + 0.1), RED)
    elif i == 4:
        z = 1.0 + 0.55 * ease(lt / 0.8)
        tz = T.find(4, 'zopakuje')
        table_scene(c, t, student_k='nervous', focus=(z, SEATS[STUDENT], 1150))
        badge(c, 'Vidí', 'C', 1.0, GREEN, x=70, y=270)
        badge(c, 'Povie', 'A', pop(t, tz), RED, x=330, y=270)
    elif i == 5:
        room(c, t)
        xs = [240, 440, 640, 840]
        for j, x in enumerate(xs):
            red = j < 3 and t > S[5] + 0.4 + j * 0.3
            figure(c, x, GROUND - 10, 0.62, col=INK, fill=(RED if red else None), t=t, arms=(-0.15, 0.15))
        n = int(75 * ease((t - S[5] - 0.2) / 1.2))
        badge(c, 'Pridali sa aspoň raz', f'{n} %', pop(t, S[5]), RED)
    elif i == 6:
        table_scene(c, t, dim=0.55)
        k = pop(t, S[6] + 0.1, 0.45)
        quote_box(c, [('„Inteligentní mladí ľudia', INK), ('sú ochotní nazvať', INK), ('bielu čiernou.“', YEL)], k, y=900)
        c.select_font_face('Fira Sans', 0, cairo.FONT_WEIGHT_NORMAL); c.set_font_size(36); c.set_source_rgba(1, 1, 1, 0.6 * clamp(k))
        tx = 'Solomon Asch'; e = c.text_extents(tx); c.move_to(W / 2 - e.x_advance / 2, 1260); c.show_text(tx)
    elif i == 7:
        room(c, t, warm=0.05)
        for j, x in enumerate([230, 430, 650]):
            figure(c, x, GROUND - 10, 0.6, t=t, arms=(-0.9 + math.sin(t * 9 + j) * 0.1, 0.9), head=-0.12 + math.sin(t * 9 + j) * 0.05)
            bubble(c, x + 10, 1000 - (j % 2) * 30, 'HA HA', INK, pop(t, S[7] + 0.9 + j * 0.15), size=44)
        figure(c, 860, GROUND - 10, 0.6, fill=ORANGE, t=t, arms=(-0.1, 0.1))
        bubble(c, 870, 1020, 'ha…', DIM, pop(t, T.find(7, 'smial')), size=44)
    elif i == 8:
        room(c, t, lamp=False)
        c.set_source_rgb(0.30, 0.24, 0.19); c.rectangle(130, 1180, 820, 22); c.fill()
        for j, x in enumerate([250, 450, 650, 850]):
            nd = max(0, math.sin((t - S[8]) * 6 + j * 0.4)) * 14 if t > T.find(8, 'prikývol') else 0
            figure(c, x, GROUND - 20, 0.5, sit=True, fill=(ORANGE if j == 3 else None), nod=nd, t=t, arms=(0.5, -0.2))
        # thought: a different opinion
        k = pop(t, T.find(8, 'nesúhlasil') - 0.1)
        if k > 0:
            c.save(); c.translate(850, 870); c.scale(k, k)
            for r, (dx, dy) in ((14, (-40, 110)), (22, (-20, 70))):
                c.arc(dx, dy, r, 0, 2 * math.pi); c.set_source_rgba(0.95, 0.95, 0.95, 0.9); c.fill()
            c.arc(0, 0, 70, 0, 2 * math.pi); c.fill()
            c.set_source_rgb(*RED); c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.move_to(-25, -25); c.line_to(25, 25); c.stroke(); c.move_to(25, -25); c.line_to(-25, 25); c.stroke(); c.restore()
        badge(c, 'Porada', 'áno, áno…', pop(t, S[8]), INK)
    elif i == 9:
        tp = T.find(9, 'pravdu')
        ak = pop(t, tp - 0.2)
        bub = {j: ('A', RED, 1.0) for j in range(8) if j not in (STUDENT, 2)}
        bub[2] = ('C', GREEN, ak)
        table_scene(c, t, bubbles=bub, ally=2, ally_k=ak)
        badge(c, 'Spojenec', '1', ak, GREEN)
    elif i == 10:
        dark(c, (0.11, 0.11, 0.12))
        k = ease((t - S[10] - 0.2) / 0.9)
        base = 1300
        for x, hgt, col, lab in ((340, 640, RED, 'bez neho'), (740, 640 - 480 * k, GREEN, 's ním')):
            rrect(c, x - 110, base - hgt, 220, hgt, 14); c.set_source_rgb(*col); c.fill()
            c.select_font_face('Fira Sans', 0, cairo.FONT_WEIGHT_NORMAL); c.set_font_size(40); c.set_source_rgba(1, 1, 1, 0.75)
            e = c.text_extents(lab); c.move_to(x - e.x_advance / 2, base + 60); c.show_text(lab)
        badge(c, 'Zlé odpovede', '4× menej', pop(t, T.find(10, 'štyrikrát')), GREEN)
    elif i == 11:
        dark(c, (0.13, 0.1, 0.09))
        k = pop(t, S[11], 0.6)
        heart(c, W / 2, 1000, 0.9 * k, clamp(k))
        figure(c, W / 2 - 170, GROUND - 40, 0.62, fill=ORANGE, t=t, arms=(-0.2, -1.0))
        figure(c, W / 2 + 170, GROUND - 40, 0.62, fill=GREEN, t=t, arms=(-0.2, -1.0), facing=-1)
    elif i == 12:
        dark(c, (0.11, 0.11, 0.13))
        rrect(c, W / 2 - 170, 820, 340, 600, 44); c.set_source_rgb(0.08, 0.08, 0.09); c.fill_preserve()
        c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
        c.select_font_face('Fira Sans', 0, cairo.FONT_WEIGHT_BOLD); c.set_font_size(40); c.set_source_rgb(*INK)
        tx = 'Poslať'; e = c.text_extents(tx); c.move_to(W / 2 - e.x_advance / 2, 1360); c.show_text(tx)
        heart(c, W / 2, 1060, 0.55, 0.9)
        figure(c, W / 2 - 70, 1260, 0.3, fill=ORANGE, t=t); figure(c, W / 2 + 70, 1260, 0.3, fill=GREEN, t=t, facing=-1)
        fl = ease((t - T.find(12, 'Pošli') - 0.2) / 1.2)
        x, y = W / 2 + fl * 420, 1100 - fl * 360
        c.save(); c.translate(x, y); c.rotate(-0.6); c.scale(1.3, 1.3)
        c.move_to(-60, 0); c.line_to(60, -40); c.line_to(10, 40); c.line_to(0, 10); c.close_path(); c.set_source_rgb(*YEL); c.fill(); c.restore()
    caption(c, words, t)
    vignette(c, 0.35)


def cues():
    S = T.S; q = [(0.0, 'thud'), (T.find(0, 'zlú'), 'wrong')]
    for i in range(1, 14): q.append((S[i] - 0.05, 'whoosh'))
    q += [(S[1] + 0.25 + j * 0.28, 'pop') for j in range(8)]
    q += [(T.find(2, 'rovnako'), 'ding'), (T.find(4, 'zopakuje'), 'wrong'), (S[6] + 0.1, 'thud'), (T.find(9, 'pravdu'), 'ding'),
          (T.find(10, 'štyrikrát'), 'ding'), (S[11], 'thud')]
    tw = T.find(3, 'povedia'); q += [(tw + n * 0.22, 'tick') for n in range(7)]
    return q


if __name__ == '__main__':
    if '--still' in sys.argv:
        ts = [float(x) for x in sys.argv[sys.argv.index('--still') + 1].split(',')]
        render(scene, END, None, None, stills=ts, sheet=os.path.join(proj, 'sheet.jpg'))
    else:
        mix_audio(os.path.join(proj, 'audio', 'vo.wav'), cues(), END, os.path.join(proj, 'mix.wav'))
        render(scene, END, os.path.join(proj, 'short.mp4'), os.path.join(proj, 'mix.wav'))
