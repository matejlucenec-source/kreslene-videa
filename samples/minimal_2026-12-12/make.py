"""Still samples for the new non-Nori look ("minimal documentary", from the owner's reference reels 2026-12-12).
A: Príbehobox experiment story (muted dark lab diorama, one-word caption)
B: Nowmation 'what happens if' (black minimal figure + warm accent, one-word caption, other font)
C: Príbehobox history / psychology (dark, elegant serif text, minimal dot timeline)
"""
import cairo, math, random
W, H = 1080, 1920
random.seed(4)


def surf():
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    return s, cairo.Context(s)


def hexc(h, a=1):
    h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)) + (a,)


def vignette(c, strength=0.55):
    g = cairo.RadialGradient(W / 2, H * 0.45, W * 0.3, W / 2, H * 0.45, H * 0.75)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, strength)
    c.set_source(g); c.paint()


def word(c, txt, y, font='Fira Sans', size=96, weight=cairo.FONT_WEIGHT_BOLD, color='#ffffff', shadow=0.55, slant=cairo.FONT_SLANT_NORMAL):
    c.select_font_face(font, slant, weight); c.set_font_size(size)
    e = c.text_extents(txt); x = W / 2 - e.width / 2 - e.x_bearing
    for r in range(10, 0, -2):  # soft shadow
        c.set_source_rgba(0, 0, 0, shadow / 7); c.move_to(x + 3, y + 5)
        c.text_path(txt); c.set_line_width(r); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    c.set_source_rgba(*hexc(color)); c.move_to(x, y); c.show_text(txt)


def mouse(c, x, y, s=1.0, ang=0, body='#c9ccd1', shade='#9aa0a8'):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    # tail
    c.set_source_rgba(*hexc('#e7a2a8')); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(-70, 8); c.curve_to(-130, 20, -150, -10, -200, 10); c.stroke()
    # shadow
    c.save(); c.scale(1, 0.28); c.arc(0, 150, 90, 0, 2 * math.pi); c.restore(); c.set_source_rgba(0, 0, 0, 0.25); c.fill()
    # body
    c.save(); c.scale(1.0, 0.62); c.arc(0, 0, 80, 0, 2 * math.pi); c.restore()
    g = cairo.LinearGradient(0, -50, 0, 50); g.add_color_stop_rgba(0, *hexc(body)); g.add_color_stop_rgba(1, *hexc(shade))
    c.set_source(g); c.fill_preserve(); c.set_source_rgba(0.25, 0.27, 0.3, 0.6); c.set_line_width(2.5); c.stroke()
    # head
    c.save(); c.translate(70, -12); c.scale(1.0, 0.8); c.arc(0, 0, 38, 0, 2 * math.pi); c.restore()
    c.set_source(g); c.fill_preserve(); c.set_source_rgba(0.25, 0.27, 0.3, 0.6); c.stroke()
    # ear
    c.arc(58, -45, 20, 0, 2 * math.pi); c.set_source_rgba(*hexc(body)); c.fill_preserve(); c.set_source_rgba(0.25, 0.27, 0.3, 0.6); c.stroke()
    c.arc(58, -45, 11, 0, 2 * math.pi); c.set_source_rgba(*hexc('#e9a7ae')); c.fill()
    # eye, nose
    c.arc(88, -20, 6, 0, 2 * math.pi); c.set_source_rgb(0.1, 0.1, 0.12); c.fill()
    c.arc(108, -6, 7, 0, 2 * math.pi); c.set_source_rgba(*hexc('#e47b86')); c.fill()
    # feet
    for fx in (-40, 30):
        c.save(); c.translate(fx, 46); c.scale(1, 0.5); c.arc(0, 0, 13, 0, 2 * math.pi); c.restore(); c.set_source_rgba(*hexc('#e7a2a8')); c.fill()
    c.restore()


def sample_a():
    s, c = surf()
    c.set_source_rgba(*hexc('#24272b')); c.paint()
    c.set_source_rgba(1, 1, 1, 0.035); c.set_line_width(2)
    for i in range(0, W, 60): c.move_to(i, 0); c.line_to(i, H); c.stroke()
    for j in range(0, H, 60): c.move_to(0, j); c.line_to(W, j); c.stroke()
    # enclosure floor (perspective ellipse box)
    cx, cy, rx, ry = W / 2, 1080, 620, 230
    c.save(); c.translate(cx, cy + 70); c.scale(1, ry / rx); c.arc(0, 0, rx, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(0.75, 0.77, 0.8, 1); c.fill()
    c.save(); c.translate(cx, cy); c.scale(1, ry / rx); c.arc(0, 0, rx, 0, 2 * math.pi); c.restore()
    g = cairo.LinearGradient(0, cy - ry, 0, cy + ry); g.add_color_stop_rgb(0, 0.88, 0.89, 0.9); g.add_color_stop_rgb(1, 0.72, 0.74, 0.77)
    c.set_source(g); c.fill_preserve(); c.set_source_rgba(0.3, 0.32, 0.35, 0.8); c.set_line_width(3); c.stroke()
    c.set_source_rgba(0.3, 0.32, 0.35, 0.25); c.set_line_width(2)
    for k in range(36):
        a = k / 36 * 2 * math.pi
        c.move_to(cx + math.cos(a) * 150, cy + math.sin(a) * 150 * ry / rx); c.line_to(cx + math.cos(a) * rx, cy + math.sin(a) * ry); c.stroke()
    # food tower + water bottle (abundance)
    c.set_source_rgba(1, 1, 1, 0.22); c.rectangle(cx - 18, 260, 36, cy - 260); c.fill()
    c.set_source_rgba(1, 1, 1, 0.4); c.set_line_width(2); c.rectangle(cx - 18, 260, 36, cy - 260); c.stroke()
    # many mice
    pos = []
    for i in range(46):
        a = random.uniform(0, 2 * math.pi); r = math.sqrt(random.uniform(0.08, 0.9))
        pos.append((cx + math.cos(a) * rx * r * 0.92, cy + math.sin(a) * ry * r * 0.9, random.uniform(-0.6, 0.6), random.choice([1, -1])))
    for x, y, an, f in sorted(pos, key=lambda p: p[1]):
        sc = 0.42 + (y - (cy - ry)) / (2 * ry) * 0.18
        c.save(); c.translate(x, y); c.scale(f, 1); mouse(c, 0, 0, sc, an * 0.3); c.restore()
    # one lonely mouse in front, big (cinematic)
    mouse(c, 330, 1560, 1.9, -0.05)
    vignette(c, 0.6)
    # subtle top label (day counter like the reference 'Tag 13')
    c.select_font_face('Inter', 0, cairo.FONT_WEIGHT_BOLD); c.set_font_size(44)
    c.set_source_rgba(1, 1, 1, 0.92); c.rectangle(W / 2 - 120, 300, 240, 76); c.fill()
    c.set_source_rgb(0.12, 0.12, 0.13); e = c.text_extents('Deň 560'); c.move_to(W / 2 - e.width / 2 - e.x_bearing, 352); c.show_text('Deň 560')
    word(c, 'raj.', 640, size=120)
    s.write_to_png('A_pribehobox_pokus.png')


def figure(c, x, y, s=1, col=(0.93, 0.93, 0.93)):
    c.save(); c.translate(x, y); c.scale(s, s); c.set_source_rgb(*col)
    c.arc(0, -330, 42, 0, 2 * math.pi); c.fill()
    c.move_to(-48, -270); c.curve_to(-60, -150, -50, -60, -40, 0); c.line_to(40, 0); c.curve_to(50, -60, 60, -150, 48, -270); c.close_path(); c.fill()
    c.set_line_width(26); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(-22, -10); c.line_to(-30, 190); c.stroke(); c.move_to(22, -10); c.line_to(34, 190); c.stroke()
    c.move_to(-46, -250); c.line_to(-70, -120); c.stroke(); c.move_to(46, -250); c.line_to(70, -120); c.stroke()
    c.restore()


def sample_b():
    s, c = surf()
    c.set_source_rgb(0.04, 0.04, 0.045); c.paint()
    # clock arc (like the 'comfort zone' ring) as a 264-hour dial
    cx, cy = W / 2, 1120
    c.set_line_width(4); c.set_source_rgba(1, 1, 1, 0.18); c.arc(cx, cy, 430, math.pi, 2 * math.pi); c.stroke()
    c.set_line_width(10); c.set_source_rgba(*hexc('#ff3b30')); c.arc(cx, cy, 470, math.pi * 1.08, math.pi * 1.55); c.stroke()
    c.select_font_face('Inter', 0, cairo.FONT_WEIGHT_BOLD); c.set_font_size(34)
    for i, ch in enumerate('NO SLEEP ZONE'):
        a = math.pi * 1.12 + i * 0.05
        c.save(); c.translate(cx + math.cos(a) * 500, cy + math.sin(a) * 500); c.rotate(a + math.pi / 2)
        c.set_source_rgba(*hexc('#ff3b30')); c.show_text(ch); c.restore()
    for k in range(12):
        a = math.pi + k / 11 * math.pi
        c.set_source_rgba(1, 1, 1, 0.35 if k % 3 else 0.8); c.set_line_width(4)
        c.move_to(cx + math.cos(a) * 400, cy + math.sin(a) * 400); c.line_to(cx + math.cos(a) * 430, cy + math.sin(a) * 430); c.stroke()
    # table + coffee cups + figure (silhouette, side view)
    c.set_source_rgb(0.85, 0.85, 0.85); c.rectangle(520, 1240, 420, 14); c.fill(); c.rectangle(900, 1254, 12, 240); c.fill()
    for i, x in enumerate((600, 700, 800)):
        c.set_source_rgb(0.95, 0.95, 0.95); c.rectangle(x, 1185, 54, 55); c.fill()
        c.set_line_width(5); c.arc(x + 60, 1210, 14, -math.pi / 2, math.pi / 2); c.stroke()
        c.set_source_rgba(1, 1, 1, 0.5); c.set_line_width(3)
        for d in (-10, 8):
            c.move_to(x + 27 + d, 1170); c.curve_to(x + 15 + d, 1140, x + 40 + d, 1120, x + 27 + d, 1090); c.stroke()
    figure(c, 430, 1300, 1.0)
    # big counter, the one number
    c.select_font_face('Inter', 0, cairo.FONT_WEIGHT_BOLD); c.set_font_size(150)
    t = '264 h'; e = c.text_extents(t); c.set_source_rgb(1, 1, 1); c.move_to(W / 2 - e.width / 2 - e.x_bearing, 470); c.show_text(t)
    c.set_font_size(38); c.set_source_rgba(1, 1, 1, 0.55)
    t = 'WITHOUT SLEEP'; e = c.text_extents(t); c.move_to(W / 2 - e.width / 2 - e.x_bearing, 535); c.show_text(t)
    word(c, 'awake', 1640, font='Inter', size=92, color='#ffd23f')
    s.write_to_png('B_nowmation_minimal.png')


def sample_c():
    s, c = surf()
    g = cairo.RadialGradient(W / 2, H * 0.4, 50, W / 2, H * 0.4, H * 0.8)
    g.add_color_stop_rgb(0, 0.13, 0.1, 0.08); g.add_color_stop_rgb(1, 0.03, 0.025, 0.02); c.set_source(g); c.paint()
    c.select_font_face('Inter', 0, cairo.FONT_WEIGHT_NORMAL); c.set_font_size(26); c.set_source_rgba(1, 1, 1, 0.35)
    t = 'P R Í B E H O B O X'; e = c.text_extents(t); c.move_to(W / 2 - e.width / 2, 300); c.show_text(t)

    def serif_line(parts, y, size=76):
        c.select_font_face('Crimson Text', 0, cairo.FONT_WEIGHT_NORMAL); c.set_font_size(size)
        tw = sum(c.text_extents(p).x_advance for p, _ in parts); x = W / 2 - tw / 2
        for p, col in parts:
            c.set_source_rgba(*col); c.move_to(x, y); c.show_text(p); x += c.text_extents(p).x_advance
    cream = (0.96, 0.93, 0.87, 1); dim = (0.96, 0.93, 0.87, 0.35); red = hexc('#e0473c')
    serif_line([('20. júl 1944. ', cream), ('Bomba', red)], 640)
    serif_line([('vybuchla. ', cream), ('Hitler', dim)], 740)
    serif_line([('prežil.', cream)], 840)
    # minimal dot timeline of failed attempts (lollipops), the one that matters in red
    base = 1380; c.set_source_rgba(1, 1, 1, 0.25); c.set_line_width(2); c.move_to(110, base); c.line_to(970, base); c.stroke()
    xs = [150 + i * 64 for i in range(13)]
    for i, x in enumerate(xs):
        hgt = 120 + (i % 4) * 18
        big = i == 9
        c.set_source_rgba(1, 1, 1, 0.55 if not big else 0.9); c.set_line_width(2 if not big else 3)
        c.move_to(x, base); c.line_to(x, base - (330 if big else hgt)); c.stroke()
        if big:
            gg = cairo.RadialGradient(x, base - 330, 4, x, base - 330, 90); gg.add_color_stop_rgba(0, *red[:3], 0.9); gg.add_color_stop_rgba(1, *red[:3], 0)
            c.set_source(gg); c.arc(x, base - 330, 90, 0, 2 * math.pi); c.fill()
            c.set_source_rgba(*red); c.arc(x, base - 330, 34, 0, 2 * math.pi); c.fill()
        else:
            c.set_source_rgba(*hexc('#f0a640')); c.arc(x, base - hgt, 10, 0, 2 * math.pi); c.fill()
    c.select_font_face('Inter', 0, cairo.FONT_WEIGHT_NORMAL); c.set_font_size(30); c.set_source_rgba(1, 1, 1, 0.45)
    for x, t in ((150, '1939'), (xs[9] - 30, '1944')):
        c.move_to(x - 30, base + 50); c.show_text(t)
    vignette(c, 0.4)
    s.write_to_png('C_pribehobox_historia.png')


sample_a(); sample_b(); sample_c()
