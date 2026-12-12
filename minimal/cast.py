"""cast.py: soft animal cast + props for the minimal-documentary look (own designs, cairo).
Animals: mouse, cat, dog, monkey, bird, chick (hen = bird with comb). Props: table, cage, bowl, water, door, button, card,
bars, counter, heart, phone, quote, clock, coins, bulb, box, crowd. All draw functions take (c, x, y, s, t, **opts)."""
import math, cairo
from mini import rrect, W, H, INK, GREEN, RED, YEL, ORANGE, DIM, clamp, ease, back, bubble, heart, quote_box

COLORS = {'orange': (0.98, 0.62, 0.28), 'white': (0.90, 0.91, 0.94), 'blue': (0.45, 0.80, 0.96), 'green': (0.45, 0.86, 0.55),
          'pink': (0.98, 0.60, 0.72), 'grey': (0.62, 0.64, 0.70), 'yellow': (1.0, 0.84, 0.35), 'red': (0.94, 0.36, 0.33),
          'brown': (0.62, 0.43, 0.30), 'purple': (0.70, 0.55, 0.95), 'black': (0.20, 0.20, 0.24)}


def col(name, default='white'):
    if isinstance(name, (list, tuple)): return tuple(name)
    return COLORS.get(name or default, COLORS[default])


def _shade(cl, k=0.72): return tuple(v * k for v in cl)


def _shadow(c, r=80):
    c.save(); c.scale(1, 0.2); c.arc(0, 0, r, 0, 2 * math.pi); c.restore(); c.set_source_rgba(0, 0, 0, 0.32); c.fill()


def _eyes(c, xs, y, r=9, look=0.0, closed=False, sad=False):
    for x in xs:
        if closed:
            c.set_source_rgb(0.1, 0.1, 0.12); c.set_line_width(4); c.move_to(x - r, y); c.line_to(x + r, y); c.stroke(); continue
        c.arc(x, y, r * 1.5, 0, 2 * math.pi); c.set_source_rgb(1, 1, 1); c.fill()
        c.arc(x + look * r * 0.5, y + 1, r, 0, 2 * math.pi); c.set_source_rgb(0.07, 0.07, 0.09); c.fill()
        c.arc(x + look * r * 0.5 + r * 0.35, y - r * 0.35, r * 0.32, 0, 2 * math.pi); c.set_source_rgb(1, 1, 1); c.fill()
        if sad:
            c.set_source_rgb(0.1, 0.1, 0.12); c.set_line_width(4); c.move_to(x - r * 1.4, y - r * 2.4 + (r if x < 0 else 0)); c.line_to(x + r * 1.4, y - r * 2.4 + (0 if x < 0 else r)); c.stroke()


def _blink(t, seed): return (t * 0.7 + seed * 0.37) % 3.9 < 0.11


def mouse(c, x, y, s=1.0, t=0, color='white', face='neutral', facing=1, do='idle', look=0.0, **k):
    body = col(color, 'white'); dk = _shade(body)
    hop = abs(math.sin(t * 9)) * 18 if do in ('run', 'jump') else 0
    sw = math.sin(t * 14) * 6 if do == 'shiver' else 0
    c.save(); c.translate(x + sw, y); c.scale(s * facing, s); _shadow(c, 90); c.translate(0, -hop)
    c.set_source_rgb(0.92, 0.6, 0.65); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(-80, -30); c.curve_to(-140, -20, -150, -60, -200, -40 + math.sin(t * 3) * 10); c.stroke()
    g = cairo.LinearGradient(0, -100, 0, 0); g.add_color_stop_rgb(0, *body); g.add_color_stop_rgb(1, *dk)
    c.save(); c.translate(0, -50); c.scale(1, 0.62); c.arc(0, 0, 85, 0, 2 * math.pi); c.restore(); c.set_source(g); c.fill()
    c.save(); c.translate(78, -72); c.scale(1, 0.85); c.arc(0, 0, 44, 0, 2 * math.pi); c.restore(); c.set_source(g); c.fill()
    for ex, er in ((55, 24), (95, 20)):
        c.arc(ex, -118, er, 0, 2 * math.pi); c.set_source_rgb(*body); c.fill(); c.arc(ex, -118, er * 0.55, 0, 2 * math.pi); c.set_source_rgb(0.98, 0.66, 0.72); c.fill()
    _eyes(c, [92], -80, 6, look, _blink(t, x) or face == 'sleep', face in ('sad', 'worried', 'scared'))
    c.arc(122, -64, 7, 0, 2 * math.pi); c.set_source_rgb(0.93, 0.45, 0.55); c.fill()
    c.arc(100, -55, 9, 0, 2 * math.pi); c.set_source_rgba(1, 0.5, 0.6, 0.35); c.fill()
    c.restore()


def cat(c, x, y, s=1.0, t=0, color='orange', face='neutral', facing=1, do='idle', look=0.0, **k):
    body = col(color, 'orange'); dk = _shade(body)
    hop = abs(math.sin(t * 6)) * 40 if do == 'jump' else 0
    c.save(); c.translate(x, y); c.scale(s * facing, s); _shadow(c, 90); c.translate(0, -hop)
    c.set_source_rgb(*dk); c.set_line_width(20); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(-60, -40); c.curve_to(-130, -40, -120, -150 + math.sin(t * 2.5) * 20, -90, -190); c.stroke()
    g = cairo.LinearGradient(-60, 0, 60, 0); g.add_color_stop_rgb(0, *body); g.add_color_stop_rgb(1, *dk)
    c.save(); c.translate(0, -85); c.scale(0.8, 1); c.arc(0, 0, 85, 0, 2 * math.pi); c.restore(); c.set_source(g); c.fill()
    hy = -215
    for sx in (-1, 1):
        c.move_to(sx * 30, hy - 60); c.line_to(sx * 75, hy - 120); c.line_to(sx * 85, hy - 30); c.close_path(); c.set_source_rgb(*body); c.fill()
        c.move_to(sx * 40, hy - 62); c.line_to(sx * 70, hy - 100); c.line_to(sx * 75, hy - 45); c.close_path(); c.set_source_rgb(0.98, 0.7, 0.75); c.fill()
    c.arc(0, hy, 88, 0, 2 * math.pi); c.set_source(g); c.fill()
    c.set_source_rgba(*_shade(body, 0.6), 0.6); c.set_line_width(7)
    for dx in (-25, 0, 25): c.move_to(dx, hy - 85); c.line_to(dx * 0.8, hy - 55); c.stroke()
    _eyes(c, [-32, 32], hy, 13, look, _blink(t, x) or face == 'sleep', face in ('sad', 'worried', 'scared'))
    c.move_to(-7, hy + 22); c.line_to(7, hy + 22); c.line_to(0, hy + 31); c.close_path(); c.set_source_rgb(0.95, 0.5, 0.6); c.fill()
    for sx in (-1, 1):
        c.arc(sx * 50, hy + 30, 13, 0, 2 * math.pi); c.set_source_rgba(1, 0.5, 0.6, 0.35); c.fill()
    c.restore()


def dog(c, x, y, s=1.0, t=0, color='brown', face='happy', facing=1, do='idle', look=0.0, **k):
    body = col(color, 'brown'); dk = _shade(body)
    c.save(); c.translate(x, y); c.scale(s * facing, s); _shadow(c, 100)
    c.set_source_rgb(*dk); c.set_line_width(18); c.set_line_cap(cairo.LINE_CAP_ROUND)
    wag = math.sin(t * (14 if face == 'happy' else 3)) * 0.5
    c.move_to(-90, -110); c.line_to(-90 - math.cos(wag) * 70, -110 - math.sin(wag + 1) * 70); c.stroke()
    g = cairo.LinearGradient(0, -170, 0, 0); g.add_color_stop_rgb(0, *body); g.add_color_stop_rgb(1, *dk)
    rrect(c, -110, -170, 200, 110, 55); c.set_source(g); c.fill()
    c.set_line_width(26)
    for lx in (-80, -40, 30, 65): c.move_to(lx, -80); c.line_to(lx, -8); c.set_source_rgb(*dk); c.stroke()
    hx, hy = 95, -205
    c.arc(hx, hy, 72, 0, 2 * math.pi); c.set_source(g); c.fill()
    c.save(); c.translate(hx + 55, hy + 20); c.scale(1.2, 0.8); c.arc(0, 0, 35, 0, 2 * math.pi); c.restore(); c.set_source_rgb(*[min(1, v * 1.15) for v in body]); c.fill()
    c.arc(hx + 92, hy + 10, 12, 0, 2 * math.pi); c.set_source_rgb(0.1, 0.1, 0.1); c.fill()
    c.save(); c.translate(hx - 45, hy - 10); c.rotate(0.3 + math.sin(t * 3) * 0.05); c.scale(0.55, 1); c.arc(0, 30, 45, 0, 2 * math.pi); c.restore(); c.set_source_rgb(*dk); c.fill()
    _eyes(c, [hx + 10, hx + 45], hy - 15, 10, look, _blink(t, x), face in ('sad', 'worried', 'scared'))
    if face == 'happy':
        c.set_source_rgb(0.95, 0.45, 0.5); c.save(); c.translate(hx + 70, hy + 48); c.scale(0.7, 1); c.arc(0, 0, 14, 0, math.pi); c.restore(); c.fill()
    c.restore()


def monkey(c, x, y, s=1.0, t=0, color='brown', face='neutral', facing=1, do='idle', look=0.0, **k):
    body = col(color, 'brown'); dk = _shade(body); skin = (0.98, 0.82, 0.68)
    jump = abs(math.sin(t * 8)) * 50 if do in ('jump', 'angry') else 0
    c.save(); c.translate(x, y); c.scale(s * facing, s); _shadow(c, 80); c.translate(0, -jump)
    c.set_source_rgb(*dk); c.set_line_width(16); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(-50, -40); c.curve_to(-140, -40, -140, -160, -90, -170); c.stroke()
    g = cairo.LinearGradient(-60, 0, 60, 0); g.add_color_stop_rgb(0, *body); g.add_color_stop_rgb(1, *dk)
    c.save(); c.translate(0, -95); c.scale(0.8, 1); c.arc(0, 0, 80, 0, 2 * math.pi); c.restore(); c.set_source(g); c.fill()
    arm = -1.2 if do in ('throw', 'angry') else 0.3
    c.set_line_width(22); c.set_source_rgb(*dk)
    c.move_to(45, -140); c.line_to(45 + math.sin(arm + 1.6) * 110, -140 + math.cos(arm + 1.6) * 110); c.stroke()
    hy = -225
    for sx in (-1, 1):
        c.arc(sx * 85, hy, 30, 0, 2 * math.pi); c.set_source_rgb(*body); c.fill(); c.arc(sx * 85, hy, 17, 0, 2 * math.pi); c.set_source_rgb(*skin); c.fill()
    c.arc(0, hy, 82, 0, 2 * math.pi); c.set_source(g); c.fill()
    c.save(); c.translate(0, hy + 15); c.scale(1.1, 0.9); c.arc(0, 0, 58, 0, 2 * math.pi); c.restore(); c.set_source_rgb(*skin); c.fill()
    _eyes(c, [-25, 25], hy - 5, 11, look, _blink(t, x), face in ('sad', 'worried', 'scared', 'angry'))
    c.set_source_rgb(0.3, 0.2, 0.15); c.set_line_width(4)
    if face == 'angry': c.arc(0, hy + 45, 14, 0, 2 * math.pi); c.fill()
    elif face == 'happy': c.arc(0, hy + 25, 18, 0.3, math.pi - 0.3); c.stroke()
    else: c.move_to(-12, hy + 38); c.line_to(12, hy + 38); c.stroke()
    c.restore()


def bird(c, x, y, s=1.0, t=0, color='white', face='neutral', facing=1, do='idle', look=0.0, hen=False, **k):
    body = col(color, 'white'); dk = _shade(body)
    peck = max(0, math.sin(t * 5)) * 0.4 if do == 'peck' else 0
    c.save(); c.translate(x, y); c.scale(s * facing, s); _shadow(c, 70)
    c.set_source_rgb(0.95, 0.68, 0.2); c.set_line_width(7)
    for lx in (-18, 18): c.move_to(lx, -50); c.line_to(lx, -4); c.stroke(); c.move_to(lx - 12, -4); c.line_to(lx + 14, -4); c.stroke()
    g = cairo.LinearGradient(0, -170, 0, -40); g.add_color_stop_rgb(0, *body); g.add_color_stop_rgb(1, *dk)
    c.save(); c.translate(0, -105); c.scale(1.15, 0.9); c.arc(0, 0, 70, 0, 2 * math.pi); c.restore(); c.set_source(g); c.fill()
    c.move_to(-70, -120); c.line_to(-120, -170); c.line_to(-100, -100); c.close_path(); c.set_source_rgb(*dk); c.fill()
    c.save(); c.translate(-10, -100); c.rotate(-0.3 + math.sin(t * (12 if do == 'flap' else 1)) * 0.3); c.scale(1.3, 0.7); c.arc(0, 0, 35, 0, 2 * math.pi); c.restore(); c.set_source_rgb(*dk); c.fill()
    c.save(); c.translate(55, -165); c.rotate(peck)
    c.arc(0, 0, 45, 0, 2 * math.pi); c.set_source_rgb(*body); c.fill()
    if hen:
        for dx in (-15, 0, 15): c.arc(dx, -45, 13, 0, 2 * math.pi); c.set_source_rgb(0.92, 0.25, 0.25); c.fill()
        c.save(); c.translate(38, 25); c.scale(0.6, 1); c.arc(0, 0, 12, 0, 2 * math.pi); c.restore(); c.fill()
    c.move_to(40, -8); c.line_to(72, 2); c.line_to(40, 12); c.close_path(); c.set_source_rgb(0.97, 0.65, 0.15); c.fill()
    _eyes(c, [18], -10, 8, look, _blink(t, x), face in ('sad', 'worried', 'scared'))
    c.restore(); c.restore()


def hen(c, x, y, s=1.0, **k):
    k.setdefault('color', 'brown'); bird(c, x, y, s, hen=True, **k)


# ---------------- props ----------------
def table(c, x, y, s=1.0, t=0, w=900, **k):
    c.save(); c.translate(x, y)
    c.set_source_rgb(0.30, 0.24, 0.19); c.rectangle(-w / 2, 0, w, 26 * s); c.fill()
    c.set_source_rgb(0.22, 0.17, 0.13); c.rectangle(-w / 2, 26 * s, w, 170 * s); c.fill()
    c.set_source_rgba(1, 1, 1, 0.06); c.rectangle(-w / 2, 0, w, 6); c.fill(); c.restore()


def cage(c, x, y, s=1.0, t=0, open_=0.0, **k):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgba(0.85, 0.86, 0.9, 0.9); c.set_line_width(6)
    c.rectangle(-200, -330, 400, 330); c.stroke()
    for i in range(1, 10):
        xx = -200 + i * 40
        if open_ > 0 and i in (4, 5, 6): continue
        c.move_to(xx, -330); c.line_to(xx, 0); c.stroke()
    c.set_line_width(10); c.move_to(-210, 0); c.line_to(210, 0); c.stroke(); c.restore()


def bowl(c, x, y, s=1.0, t=0, food=True, **k):
    c.save(); c.translate(x, y); c.scale(s, s)
    if food:
        for dx, dy in ((-30, -50), (0, -60), (30, -50), (-15, -40), (15, -42)): c.arc(dx, dy, 18, 0, 2 * math.pi); c.set_source_rgb(0.92, 0.72, 0.35); c.fill()
    c.move_to(-90, -45); c.curve_to(-80, 10, 80, 10, 90, -45); c.close_path(); c.set_source_rgb(0.75, 0.32, 0.28); c.fill()
    c.restore()


def water(c, x, y, s=1.0, t=0, w=1080, **k):
    c.save(); g = cairo.LinearGradient(0, y, 0, y + 600); g.add_color_stop_rgba(0, 0.25, 0.5, 0.85, 0.85); g.add_color_stop_rgba(1, 0.05, 0.15, 0.4, 0.95)
    c.move_to(x - w / 2, y)
    for i in range(0, int(w) + 20, 20): c.line_to(x - w / 2 + i, y + math.sin(t * 2 + i * 0.03) * 8)
    c.line_to(x + w / 2, y + 700); c.line_to(x - w / 2, y + 700); c.close_path(); c.set_source(g); c.fill()
    c.set_source_rgba(1, 1, 1, 0.35); c.set_line_width(3)
    c.move_to(x - w / 2, y)
    for i in range(0, int(w) + 20, 20): c.line_to(x - w / 2 + i, y + math.sin(t * 2 + i * 0.03) * 8)
    c.stroke(); c.restore()


def door(c, x, y, s=1.0, t=0, open_=0.0, **k):
    c.save(); c.translate(x, y); c.scale(s, s)
    g = cairo.RadialGradient(0, -250, 10, 0, -250, 300); g.add_color_stop_rgba(0, 1, 0.92, 0.7, 0.5 * open_); g.add_color_stop_rgba(1, 1, 0.92, 0.7, 0)
    c.set_source(g); c.arc(0, -250, 300, 0, 2 * math.pi); c.fill()
    c.rectangle(-110, -500, 220, 500); c.set_source_rgb(1, 0.92, 0.72) if open_ > 0 else c.set_source_rgb(0.18, 0.16, 0.16); c.fill()
    c.save(); c.translate(-110, 0); c.scale(1 - 0.85 * open_, 1); c.rectangle(0, -500, 220, 500); c.set_source_rgb(0.45, 0.32, 0.24); c.fill(); c.restore()
    c.restore()


def button(c, x, y, s=1.0, t=0, pressed=0.0, color='red', **k):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -90, -40, 180, 50, 12); c.set_source_rgb(0.3, 0.3, 0.33); c.fill()
    c.save(); c.translate(0, -40 + pressed * 18); c.scale(1, 0.45); c.arc(0, 0, 70, 0, 2 * math.pi); c.restore(); c.set_source_rgb(*col(color, 'red')); c.fill()
    c.restore()


def bars(c, x, y, s=1.0, t=0, values=(4, 1), labels=('', ''), colors=('red', 'green'), k_=1.0, **k):
    c.save(); c.translate(x, y); m = max(values) or 1; n = len(values); bw = 200 if n <= 3 else 120; gap = 80
    total = n * bw + (n - 1) * gap
    for i, v in enumerate(values):
        h = 600 * v / m * k_; bx = -total / 2 + i * (bw + gap)
        rrect(c, bx, -max(h, 4), bw, max(h, 4), 14); c.set_source_rgb(*col(colors[i % len(colors)], 'white')); c.fill()
        c.select_font_face('Fira Sans', 0, cairo.FONT_WEIGHT_NORMAL); c.set_font_size(38); c.set_source_rgba(1, 1, 1, 0.8)
        lab = str(labels[i]) if i < len(labels) else ''; e = c.text_extents(lab); c.move_to(bx + bw / 2 - e.x_advance / 2, 55); c.show_text(lab)
    c.restore()


def counter(c, x, y, s=1.0, t=0, value='0', k_=1.0, color='white', sub='', **k):
    import re
    txt = str(value); m = re.match(r'^([^0-9]*)(\d[\d ]*)(.*)$', txt)
    if m and k_ < 1:
        n = int(m.group(2).replace(' ', '')); cur = int(round(n * ease(k_)))
        txt = m.group(1) + f'{cur:,}'.replace(',', ' ') + m.group(3)
    c.save(); c.translate(x, y); c.scale(s, s)
    c.select_font_face('Fira Sans', 0, cairo.FONT_WEIGHT_BOLD); c.set_font_size(170)
    e = c.text_extents(txt)
    c.set_source_rgba(0, 0, 0, 0.35); c.move_to(-e.x_advance / 2 + 4, 6); c.show_text(txt)
    c.set_source_rgb(*col(color, 'white')); c.move_to(-e.x_advance / 2, 0); c.show_text(txt)
    if sub:
        c.select_font_face('Fira Sans', 0, cairo.FONT_WEIGHT_NORMAL); c.set_font_size(44); c.set_source_rgba(1, 1, 1, 0.7)
        e = c.text_extents(sub.upper()); c.move_to(-e.x_advance / 2, 70); c.show_text(sub.upper())
    c.restore()


def phone(c, x, y, s=1.0, t=0, text='', **k):
    c.save(); c.translate(x, y); c.scale(s, s)
    g = cairo.RadialGradient(0, -300, 20, 0, -300, 380); g.add_color_stop_rgba(0, 0.6, 0.8, 1, 0.25); g.add_color_stop_rgba(1, 0.6, 0.8, 1, 0)
    c.set_source(g); c.arc(0, -300, 380, 0, 2 * math.pi); c.fill()
    rrect(c, -150, -560, 300, 560, 40); c.set_source_rgb(0.08, 0.08, 0.1); c.fill_preserve(); c.set_source_rgb(0.85, 0.85, 0.88); c.set_line_width(6); c.stroke()
    rrect(c, -130, -530, 260, 500, 26); c.set_source_rgb(0.25, 0.45, 0.75); c.fill()
    if text:
        c.select_font_face('Fira Sans', 0, cairo.FONT_WEIGHT_BOLD); c.set_font_size(46); c.set_source_rgb(1, 1, 1)
        e = c.text_extents(text); c.move_to(-e.x_advance / 2, -280); c.show_text(text)
    c.restore()


def clock(c, x, y, s=1.0, t=0, speed=1.0, **k):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.arc(0, 0, 120, 0, 2 * math.pi); c.set_source_rgb(0.95, 0.94, 0.9); c.fill_preserve(); c.set_source_rgb(0.2, 0.2, 0.22); c.set_line_width(10); c.stroke()
    for i in range(12):
        a = i / 12 * 2 * math.pi; c.move_to(math.sin(a) * 95, -math.cos(a) * 95); c.line_to(math.sin(a) * 108, -math.cos(a) * 108); c.set_line_width(6); c.stroke()
    for ln, sp, lw in ((60, 0.1, 10), (90, 1.2, 6)):
        a = t * sp * speed; c.set_line_width(lw); c.move_to(0, 0); c.line_to(math.sin(a) * ln, -math.cos(a) * ln); c.stroke()
    c.restore()


def coins(c, x, y, s=1.0, t=0, n=5, **k):
    c.save(); c.translate(x, y); c.scale(s, s)
    for i in range(int(n)):
        c.save(); c.translate(0, -i * 22); c.scale(1, 0.35); c.arc(0, 0, 70, 0, 2 * math.pi); c.restore()
        c.set_source_rgb(0.85, 0.65, 0.15); c.fill_preserve(); c.set_source_rgb(1, 0.85, 0.35); c.set_line_width(3); c.stroke()
    c.restore()


def bulb(c, x, y, s=1.0, t=0, on=1.0, **k):
    c.save(); c.translate(x, y); c.scale(s, s)
    if on:
        g = cairo.RadialGradient(0, 0, 10, 0, 0, 260); g.add_color_stop_rgba(0, 1, 0.9, 0.5, 0.55 * on); g.add_color_stop_rgba(1, 1, 0.9, 0.5, 0)
        c.set_source(g); c.arc(0, 0, 260, 0, 2 * math.pi); c.fill()
    c.arc(0, 0, 80, 0, 2 * math.pi); c.set_source_rgb(*((1, 0.93, 0.6) if on else (0.5, 0.5, 0.5))); c.fill()
    c.rectangle(-40, 70, 80, 60); c.set_source_rgb(0.6, 0.6, 0.62); c.fill(); c.restore()


def box(c, x, y, s=1.0, t=0, color='brown', label='', **k):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.rectangle(-140, -220, 280, 220); c.set_source_rgb(*col(color, 'brown')); c.fill()
    c.rectangle(-150, -240, 300, 40); c.set_source_rgb(*_shade(col(color, 'brown'), 0.8)); c.fill()
    if label:
        c.select_font_face('Fira Sans', 0, cairo.FONT_WEIGHT_BOLD); c.set_font_size(52); c.set_source_rgb(1, 1, 1)
        e = c.text_extents(label); c.move_to(-e.x_advance / 2, -95); c.show_text(label)
    c.restore()


def card(c, x, y, s=1.0, t=0, lines=(260, 170, 340, 260), right=3, mark=0.0, wrong=None, **k):
    """comparison card: reference line + 3 choices A B C; `right` = index (1-3) of the matching one"""
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -360, -220, 720, 440, 26); c.set_source_rgb(0.95, 0.94, 0.9); c.fill()
    c.set_source_rgb(0.75, 0.73, 0.7); c.set_line_width(4); c.move_to(-110, -180); c.line_to(-110, 180); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(16); c.set_source_rgb(0.12, 0.12, 0.13)
    c.move_to(-235, 150); c.line_to(-235, 150 - lines[0]); c.stroke()
    c.select_font_face('Fira Sans', 0, cairo.FONT_WEIGHT_BOLD); c.set_font_size(52)
    for i, L in enumerate(lines[1:4]):
        xx = -10 + i * 120; cl = (0.12, 0.12, 0.13)
        if i + 1 == right and mark: cl = GREEN
        if wrong and i + 1 == wrong: cl = RED
        c.set_source_rgb(*cl); c.move_to(xx, 150); c.line_to(xx, 150 - L); c.stroke()
        lab = 'ABC'[i]; e = c.text_extents(lab); c.move_to(xx - e.x_advance / 2, 205); c.show_text(lab)
    c.restore()


ANIMALS = {'mouse': mouse, 'rat': mouse, 'cat': cat, 'dog': dog, 'monkey': monkey, 'bird': bird, 'hen': hen, 'chicken': hen}
PROPS = {'table': table, 'cage': cage, 'bowl': bowl, 'water': water, 'door': door, 'button': button, 'bars': bars, 'counter': counter,
         'phone': phone, 'clock': clock, 'coins': coins, 'bulb': bulb, 'box': box, 'card': card}


def eggs(c, x, y, s=1.0, t=0, n=6, **k):
    c.save(); c.translate(x, y); c.scale(s, s)
    for i in range(int(n)):
        ex = (i % 4 - 1.5) * 70 + (i // 4) * 35; ey = -(i // 4) * 55
        c.save(); c.translate(ex, ey - 40); c.scale(0.8, 1); c.arc(0, 0, 40, 0, 2 * math.pi); c.restore()
        g = cairo.RadialGradient(ex - 12, ey - 55, 4, ex, ey - 40, 48); g.add_color_stop_rgb(0, 1, 0.98, 0.93); g.add_color_stop_rgb(1, 0.88, 0.8, 0.68)
        c.set_source(g); c.fill()
    c.restore()


PROPS['eggs'] = eggs


def cucumber(c, x, y, s=1.0, t=0, **k):
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(math.sin(t * 1.5) * 0.08)
    c.save(); c.scale(1, 0.45); c.arc(0, 0, 70, 0, 2 * math.pi); c.restore(); c.set_source_rgb(0.35, 0.6, 0.25); c.fill()
    c.save(); c.scale(1, 0.4); c.arc(0, -8, 60, 0, 2 * math.pi); c.restore(); c.set_source_rgb(0.85, 0.95, 0.7); c.fill()
    c.set_source_rgb(0.92, 0.98, 0.8)
    for dx in (-22, 0, 22): c.arc(dx, -3, 6, 0, 2 * math.pi); c.fill()
    c.restore()


def grapes(c, x, y, s=1.0, t=0, **k):
    c.save(); c.translate(x, y); c.scale(s, s)
    g = cairo.RadialGradient(0, -10, 10, 0, -10, 170); g.add_color_stop_rgba(0, 0.75, 0.45, 1, 0.35); g.add_color_stop_rgba(1, 0.75, 0.45, 1, 0)
    c.set_source(g); c.arc(0, -10, 170, 0, 2 * math.pi); c.fill()
    pos = [(-36, -60), (0, -62), (36, -60), (-18, -28), (18, -28), (-36, 4), (0, 4), (36, 4), (-18, 36), (18, 36), (0, 68)]
    for dx, dy in pos:
        gg = cairo.RadialGradient(dx - 7, dy - 7, 2, dx, dy, 22); gg.add_color_stop_rgb(0, 0.85, 0.6, 1); gg.add_color_stop_rgb(1, 0.45, 0.18, 0.6)
        c.arc(dx, dy, 21, 0, 2 * math.pi); c.set_source(gg); c.fill()
    c.set_source_rgb(0.35, 0.55, 0.2); c.set_line_width(7); c.move_to(0, -82); c.line_to(8, -110); c.stroke()
    c.restore()


def token(c, x, y, s=1.0, t=0, **k):
    c.save(); c.translate(x, y + math.sin(t * 3) * 6); c.scale(s, s)
    c.save(); c.scale(1, 0.8); c.arc(0, 0, 40, 0, 2 * math.pi); c.restore(); c.set_source_rgb(0.62, 0.64, 0.68); c.fill()
    c.save(); c.scale(1, 0.8); c.arc(-8, -8, 18, 0, 2 * math.pi); c.restore(); c.set_source_rgba(1, 1, 1, 0.25); c.fill()
    c.restore()


PROPS.update(cucumber=cucumber, grapes=grapes, token=token)


def marshmallow(c, x, y, s=1.0, t=0, n=1, **k):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.save(); c.scale(1, 0.3); c.arc(0, 0, 110, 0, 2 * math.pi); c.restore(); c.set_source_rgb(0.92, 0.92, 0.95); c.fill()   # plate
    for i in range(int(n)):
        dx = (i - (n - 1) / 2) * 90
        g = cairo.LinearGradient(dx - 40, 0, dx + 40, 0); g.add_color_stop_rgb(0, 1, 0.97, 0.97); g.add_color_stop_rgb(1, 0.92, 0.86, 0.88)
        rrect(c, dx - 38, -78, 76, 72, 26); c.set_source(g); c.fill()
        c.save(); c.translate(dx, -78); c.scale(1, 0.32); c.arc(0, 0, 38, 0, 2 * math.pi); c.restore(); c.set_source_rgb(1, 0.99, 0.99); c.fill()
    c.restore()


def crayons(c, x, y, s=1.0, t=0, **k):
    c.save(); c.translate(x, y); c.scale(s, s)
    cols = [(0.94, 0.3, 0.3), (1, 0.75, 0.2), (0.35, 0.8, 0.4), (0.3, 0.55, 0.95), (0.7, 0.45, 0.9), (1, 0.55, 0.75)]
    for i, cl in enumerate(cols):
        xx = -125 + i * 50; h = 190 + (i % 3) * 18 + math.sin(t * 2 + i) * 3
        c.rectangle(xx - 16, -h, 32, h - 60); c.set_source_rgb(*cl); c.fill()
        c.move_to(xx - 16, -h); c.line_to(xx, -h - 34); c.line_to(xx + 16, -h); c.close_path(); c.fill()
    rrect(c, -160, -110, 320, 110, 16); c.set_source_rgb(0.95, 0.78, 0.2); c.fill()
    c.select_font_face('Fira Sans', 0, cairo.FONT_WEIGHT_BOLD); c.set_font_size(40); c.set_source_rgb(0.25, 0.2, 0.1)
    e = c.text_extents('NEW'); c.move_to(-e.x_advance / 2, -42); c.show_text('NEW')
    c.restore()


PROPS.update(marshmallow=marshmallow, crayons=crayons)


def wall(c, x, y, s=1.0, t=0, **k):
    """thin partition wall between two rooms (Milgram, bystander booths)"""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.rectangle(-22, -760, 44, 760); c.set_source_rgb(0.24, 0.23, 0.25); c.fill()
    c.rectangle(-22, -760, 8, 760); c.set_source_rgb(0.32, 0.31, 0.33); c.fill()
    c.restore()


def bolt(c, x, y, s=1.0, t=0, color='yellow', **k):
    """electric shock zigzag, flickers"""
    c.save(); c.translate(x, y); c.scale(s, s)
    fl = 0.75 + 0.25 * math.sin(t * 40)
    pts = [(-20, -160), (40, -160), (5, -60), (55, -60), (-35, 90), (-5, -20), (-50, -20)]
    c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p)
    c.close_path(); r, g, b = col(color, 'yellow'); c.set_source_rgba(r, g, b, fl); c.fill_preserve()
    c.set_source_rgba(1, 1, 1, 0.5 * fl); c.set_line_width(5); c.stroke()
    c.restore()


def bottle(c, x, y, s=1.0, t=0, color='blue', label='', **k):
    """drinking bottle (rat cages: water vs drugged water)"""
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -45, -230, 90, 230, 22); c.set_source_rgba(0.85, 0.9, 0.95, 0.35); c.fill()
    rrect(c, -40, -150, 80, 145, 18); r, g, b = col(color, 'blue'); c.set_source_rgba(r, g, b, 0.85); c.fill()
    c.rectangle(-14, -270, 28, 45); c.set_source_rgb(0.55, 0.55, 0.6); c.fill()
    if label:
        c.select_font_face('Poppins', 0, 1); c.set_font_size(40); e = c.text_extents(label)
        c.move_to(-e.width / 2 - e.x_bearing, -60); c.set_source_rgb(1, 1, 1); c.show_text(label)
    c.restore()


def ball(c, x, y, s=1.0, t=0, color='red', **k):
    """toy ball that bounces"""
    c.save(); c.translate(x, y - abs(math.sin(t * 4 + x)) * 60 * s); c.scale(s, s)
    c.arc(0, -45, 45, 0, 2 * math.pi); r, g, b = col(color, 'red'); c.set_source_rgb(r, g, b); c.fill()
    c.arc(-14, -60, 12, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.45); c.fill()
    c.restore()
PROPS.update(wall=wall, bolt=bolt, bottle=bottle, ball=ball)
