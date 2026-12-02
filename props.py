"""Drawn, animated props and sets for render.py (owner, 2026-12-03: "much more animation, fewer emoji").
Flat 2D cartoon look matching Nori: solid colours, soft shading, dark ink outlines. Every prop moves a little on its own
(waves roll, smoke rises, flags flap, planets turn), so a scene built from them feels alive even while Nori talks.

Item types (scenes.json, like any other item; x, y = centre, s = size as a fraction of the frame width):
  space     full-frame starfield with nebula glow           top, bottom, nebula (colour), shooting (bool)
  planet    mars / earth / moon / jupiter / sun             kind, spin (speed), glow (atmosphere colour), burn kf 0..1 (fire on the limb)
  globe     Earth with drifting continents + grid           spin, band (lat band: [lat0, lat1] in degrees), band_color
  probe     spacecraft with solar panels and a dish         angle (deg), burn kf 0..1 (flames, sparks, glow)
  rocket    rocket with flickering flame and smoke          angle, thrust kf 0..1
  ship      sailing ship, rocks on the waves                pirate (bool, black sails + skull flag), flag (colour), facing (1 right, -1 left), rock
  sea       full-width rolling waves from y down            color, storm kf 0..1 (taller, darker waves, foam)
  rain      slanted rain over the frame                     density, angle;  lightning: flashes (list of times) handled by 'flash' items
  flash     a lightning bolt + white flash                  at = moment; x = where the bolt hits
  city      skyline with lit windows                        color, rows (1 or 2), seed
  factory   factory with chimneys and rising smoke          color, smoke (bool)
  building  capitol (dome) / museum (columns) / house / school / lab   kind, color
  road      side-view road with moving lane dashes          speed (frames per second scroll, 0 = still), y = road centre
  signpost  road sign on a post with a short text           text, color, text_color
  island    sand island with a swaying palm
  tree      round tree / pine                               kind, color
  hills     rolling hills band from y down                  color, color2
  fire      animated flames                                 (size s)
  smoke     puffs rising from (x, y)                        color, rate
  boom      explosion burst (short)                         color
  room      full-frame interior                             kind: room / classroom (chalkboard) / lab (shelves) / office; wall, floor
  desk      a desk / table                                  color
  chest     treasure chest, lid opens                       open kf 0..1
  crate     wooden crate / box                              label (short text)
  jail      prison bars over the frame part                 w, h (fractions)
  scroll    a paper scroll that unrolls                     open kf 0..1
  scale     balance scale that tips                         tip kf -1..1
  ruler     a ruler with ticks                              length (fraction of W), unit ('in' or 'cm')
Demo of every prop: examples/props_demo_scenes.json (render with --still ... --sheet, format long, silent). Thumbnail item lists: examples/thumb_items/.
Scene-level camera: scene key 'cam': {'x': [(at, dx)], 'y': [(at, dy)], 'z': [(at, zoom)]} pans (fractions of the frame) and zooms.
"""
import math
import cairo
import numpy as np

ITEMS = {'space', 'planet', 'globe', 'probe', 'rocket', 'ship', 'sea', 'rain', 'flash', 'city', 'factory', 'building', 'road', 'signpost',
         'island', 'tree', 'hills', 'fire', 'smoke', 'boom', 'room', 'desk', 'chest', 'crate', 'jail', 'scroll', 'scale', 'ruler'}
FULLFRAME = {'space', 'sea', 'rain', 'room', 'hills', 'city'}   # sets: no pop-in sound, fade in

def _R():
    import render
    return render

def draw(cr, it, t, x, y, s, W, H, kfv, t_in):
    R = _R(); k = it['type']
    ink = lambda w, a=1.0: R.ink_stroke(cr, w, a)
    col = lambda c, a=1.0: cr.set_source_rgba(*R.hexc(c, a))
    lw = max(1.5, s * 0.012)

    def ellipse(cx, cy, rx, ry):
        cr.save(); cr.translate(cx, cy); cr.scale(max(0.01, rx), max(0.01, ry)); cr.arc(0, 0, 1, 0, 2 * math.pi); cr.restore()

    def puff(cx, cy, r, c='#f1f3f5', a=1.0, outline=True):
        cr.new_path(); cr.arc(cx, cy, r, 0, 2 * math.pi); col(c, a); cr.fill_preserve()
        if outline: cr.set_source_rgba(*R.INK, 0.6 * a); cr.set_line_width(r * 0.12); cr.stroke()
        else: cr.new_path()

    def flames(cx, cy, size, ang=-math.pi / 2, seed=0, alpha=1.0):
        """a cluster of flickering tongues pointing along ang"""
        cr.save(); cr.translate(cx, cy); cr.rotate(ang + math.pi / 2)
        for layer, (c, sc) in enumerate((('#e85d04', 1.0), ('#ffba08', 0.68), ('#fff3b0', 0.38))):
            for j in range(5):
                ph = t * 9 + j * 1.7 + seed; hh = size * sc * (0.75 + 0.25 * math.sin(ph)) * (1.0 if j == 2 else 0.7)
                ww = size * sc * 0.28; ox = (j - 2) * size * sc * 0.16
                cr.move_to(ox - ww, 0); cr.curve_to(ox - ww, -hh * 0.45, ox + math.sin(ph * 1.3) * ww * 0.6, -hh * 0.7, ox + math.sin(ph) * ww * 0.3, -hh)
                cr.curve_to(ox + ww * 0.5, -hh * 0.6, ox + ww, -hh * 0.35, ox + ww, 0); cr.close_path()
                col(c, alpha); cr.fill()
        cr.restore()

    def window_grid(x0, y0, w, h, nx, ny, lit_c='#ffe066', dark='#2b2d42', seed=1):
        rs = np.random.RandomState(seed)
        for i in range(nx):
            for j in range(ny):
                on = rs.rand() < 0.55
                if on and rs.rand() < 0.15: on = (math.sin(t * 0.7 + i * 3 + j) > -0.6)
                cr.rectangle(x0 + (i + 0.2) * w / nx, y0 + (j + 0.2) * h / ny, w / nx * 0.6, h / ny * 0.55); col(lit_c if on else dark, 0.95); cr.fill()

    if k == 'space':
        g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgba(0, *R.hexc(it.get('top', '#070818'))); g.add_color_stop_rgba(1, *R.hexc(it.get('bottom', '#1b1446')))
        cr.rectangle(-W * 0.3, -H * 0.3, W * 1.6, H * 1.6); cr.set_source(g); cr.fill()
        neb = R.hexc(it.get('nebula', '#7b2cbf'))
        for (nx_, ny_, nr) in ((0.25, 0.3, 0.5), (0.8, 0.7, 0.45), (0.6, 0.15, 0.3)):
            rg = cairo.RadialGradient(nx_ * W, ny_ * H, 0, nx_ * W, ny_ * H, nr * W); rg.add_color_stop_rgba(0, neb[0], neb[1], neb[2], 0.28); rg.add_color_stop_rgba(1, neb[0], neb[1], neb[2], 0)
            cr.rectangle(0, 0, W, H); cr.set_source(rg); cr.fill()
        rs = np.random.RandomState(it.get('seed', 3))
        for i in range(140):
            sx, sy, sz = rs.rand() * W, rs.rand() * H, rs.rand(); tw = 0.5 + 0.5 * math.sin(t * (1.5 + sz * 2) + i)
            cr.arc(sx, sy, W * (0.0009 + 0.0022 * sz) * (0.7 + 0.5 * tw), 0, 2 * math.pi); cr.set_source_rgba(1, 1, 1, 0.35 + 0.6 * tw * sz + 0.1); cr.fill()
        if it.get('shooting', True):
            u = ((t - t_in) * 0.35) % 1.0
            if u < 0.18:
                v = u / 0.18; sx0, sy0 = W * (0.1 + 0.6 * v), H * (0.08 + 0.18 * v)
                g2 = cairo.LinearGradient(sx0, sy0, sx0 - W * 0.12, sy0 - H * 0.04); g2.add_color_stop_rgba(0, 1, 1, 1, 0.9); g2.add_color_stop_rgba(1, 1, 1, 1, 0)
                cr.move_to(sx0, sy0); cr.line_to(sx0 - W * 0.12, sy0 - H * 0.04); cr.set_source(g2); cr.set_line_width(W * 0.003); cr.stroke()

    elif k in ('planet', 'globe'):
        r = s / 2; kind = it.get('kind', 'earth' if k == 'globe' else 'mars'); spin = it.get('spin', 0.04)
        pal = {'mars': ('#c1440e', '#9c2f0a', '#e07a3f', '#ff9e6d'), 'earth': ('#219ebc', '#2d6a4f', '#52b788', '#8ecae6'),
               'moon': ('#ced4da', '#adb5bd', '#e9ecef', '#ffffff'), 'jupiter': ('#e9c46a', '#bc6c25', '#f4a261', '#ffe8d6'),
               'sun': ('#ffbe0b', '#fb8500', '#ffd60a', '#fff3b0')}[kind]
        gc = R.hexc(it.get('glow', {'mars': '#ff9e6d', 'earth': '#8ecae6', 'moon': '#ffffff', 'jupiter': '#ffe8d6', 'sun': '#ffd60a'}[kind]))
        rg = cairo.RadialGradient(x, y, r * 0.9, x, y, r * (1.45 if kind == 'sun' else 1.25)); rg.add_color_stop_rgba(0, gc[0], gc[1], gc[2], 0.55); rg.add_color_stop_rgba(1, gc[0], gc[1], gc[2], 0)
        cr.arc(x, y, r * 1.5, 0, 2 * math.pi); cr.set_source(rg); cr.fill()
        cr.save(); cr.arc(x, y, r, 0, 2 * math.pi); cr.clip()
        col(pal[0]); cr.paint()
        off = ((t - t_in) * spin * 2 * r) % (2 * r * 2)
        rs = np.random.RandomState({'mars': 4, 'earth': 7, 'moon': 2, 'jupiter': 5, 'sun': 8}[kind])
        if kind == 'jupiter':
            for i in range(9):
                yy = y - r + (i + 0.5) * 2 * r / 9; cr.rectangle(x - r, yy - r * 0.07, 2 * r, r * (0.08 + 0.06 * (i % 3))); col(pal[1] if i % 2 else pal[2], 0.8); cr.fill()
            ellipse(x + ((off * 0.6) % (2.6 * r)) - 1.3 * r, y + r * 0.35, r * 0.22, r * 0.12); col('#d62828', 0.85); cr.fill()
        elif kind == 'sun':
            for i in range(14):
                px = x - r + (rs.rand() * 4 * r + off * 0.3) % (2 * r); py = y - r + rs.rand() * 2 * r
                cr.arc(px, py, r * (0.08 + 0.1 * rs.rand()) * (0.8 + 0.2 * math.sin(t * 3 + i)), 0, 2 * math.pi); col(pal[2], 0.7); cr.fill()
        else:
            n = 14 if kind == 'earth' else 14
            for i in range(n):
                bx, by, br = rs.rand() * 4 * r, y - r * 0.85 + rs.rand() * 1.7 * r, r * (0.22 + 0.3 * rs.rand() if kind == 'earth' else 0.05 + 0.14 * rs.rand())
                px = x - r + ((bx + off) % (4 * r)) - r
                if kind == 'earth':   # a continent: a lumpy blob of overlapping circles
                    cr.new_path()
                    for q in range(6):
                        qa = rs.rand() * 6.28; qd = br * 0.55 * rs.rand(); qr = br * (0.35 + 0.35 * rs.rand())
                        cr.new_sub_path(); cr.arc(px + math.cos(qa) * qd, by + math.sin(qa) * qd * 0.7, qr, 0, 2 * math.pi)
                    col(pal[1] if i % 2 else pal[2]); cr.fill()
                else:
                    cr.arc(px, by, br, 0, 2 * math.pi); col(pal[1], 0.9); cr.fill()
                    cr.arc(px - br * 0.15, by - br * 0.15, br * 0.75, 0, 2 * math.pi); col(pal[2], 0.5); cr.fill()
            if kind == 'earth':
                for i in range(5):   # clouds
                    px = x - r + ((rs.rand() * 4 * r + off * 1.6) % (4 * r)) - r; py = y - r + rs.rand() * 2 * r
                    ellipse(px, py, r * 0.25, r * 0.05); cr.set_source_rgba(1, 1, 1, 0.75); cr.fill()
                if kind == 'earth' and k == 'globe' and it.get('grid', True):
                    for la in (-60, -30, 0, 30, 60):
                        yy = y - math.sin(math.radians(la)) * r; hw = math.cos(math.radians(la)) * r
                        cr.move_to(x - hw, yy); cr.line_to(x + hw, yy); cr.set_source_rgba(1, 1, 1, 0.25); cr.set_line_width(r * 0.01); cr.stroke()
                if it.get('band'):
                    l0, l1 = it['band']
                    y0_, y1_ = y - math.sin(math.radians(l1)) * r, y - math.sin(math.radians(l0)) * r
                    cr.rectangle(x - r, y0_, 2 * r, y1_ - y0_); col(it.get('band_color', '#ffbe0b'), 0.5 + 0.15 * math.sin(t * 3)); cr.fill()
                    if it.get('band2'):
                        l0, l1 = it['band2']; y0_, y1_ = y - math.sin(math.radians(l1)) * r, y - math.sin(math.radians(l0)) * r
                        cr.rectangle(x - r, y0_, 2 * r, y1_ - y0_); col(it.get('band_color', '#ffbe0b'), 0.5 + 0.15 * math.sin(t * 3)); cr.fill()
        sh = cairo.RadialGradient(x - r * 0.35, y - r * 0.35, r * 0.2, x, y, r * 1.05)   # light from the upper left
        sh.add_color_stop_rgba(0, 1, 1, 1, 0.18 if kind != 'sun' else 0.3); sh.add_color_stop_rgba(0.6, 0, 0, 0, 0); sh.add_color_stop_rgba(1, 0, 0, 0, 0.0 if kind == 'sun' else 0.38)
        cr.arc(x, y, r, 0, 2 * math.pi); cr.set_source(sh); cr.fill()
        cr.restore()
        cr.arc(x, y, r, 0, 2 * math.pi); ink(max(2, r * 0.025))
        burn = R.clamp(kfv('burn', 0.0))
        if burn > 0.01:   # something burning up on the limb (upper left by default)
            ba = math.radians(it.get('burn_at', 215)); bx, by = x + math.cos(ba) * r * 1.02, y + math.sin(ba) * r * 1.02
            flames(bx, by, r * 0.35 * burn, ang=ba + math.pi, seed=3)

    elif k == 'probe':
        burn = R.clamp(kfv('burn', 0.0)); L = s
        cr.translate(x, y); cr.rotate(math.radians(kfv('angle', it.get('angle', 0))) + math.sin(t * 1.3) * 0.04 * (1 - burn) + math.sin(t * 25) * 0.04 * burn)
        if burn > 0.01:
            gl = cairo.RadialGradient(0, 0, L * 0.1, 0, 0, L * 0.9); gl.add_color_stop_rgba(0, 1, 0.6, 0.1, 0.6 * burn); gl.add_color_stop_rgba(1, 1, 0.3, 0, 0)
            cr.arc(0, 0, L * 0.9, 0, 2 * math.pi); cr.set_source(gl); cr.fill()
            flames(L * 0.28, 0, L * 0.85 * burn, ang=0, seed=1)   # the trail streams out behind (to the right)
        for sgn in (-1, 1):   # solar panels
            cr.move_to(0, sgn * L * 0.12); cr.line_to(0, sgn * L * 0.22); ink(L * 0.02)
            cr.save(); cr.translate(0, sgn * L * 0.36); cr.rotate(sgn * 0.08 * math.sin(t))
            R.round_rect(cr, -L * 0.13, -L * 0.14, L * 0.26, L * 0.28, L * 0.015); col('#3a86ff'); cr.fill_preserve(); ink(L * 0.012)
            for i in (1, 2): cr.move_to(-L * 0.13 + i * L * 0.26 / 3, -L * 0.14); cr.line_to(-L * 0.13 + i * L * 0.26 / 3, L * 0.14)
            for j in (1, 2, 3): cr.move_to(-L * 0.13, -L * 0.14 + j * L * 0.28 / 4); cr.line_to(L * 0.13, -L * 0.14 + j * L * 0.28 / 4)
            cr.set_source_rgba(1, 1, 1, 0.45); cr.set_line_width(L * 0.006); cr.stroke(); cr.restore()
        R.round_rect(cr, -L * 0.13, -L * 0.13, L * 0.26, L * 0.26, L * 0.03)
        gf = cairo.LinearGradient(-L * 0.13, -L * 0.13, L * 0.13, L * 0.13); gf.add_color_stop_rgba(0, *R.hexc('#ffd166')); gf.add_color_stop_rgba(1, *R.hexc('#e09f3e'))
        cr.set_source(gf); cr.fill_preserve(); ink(L * 0.014)
        for i in range(3): cr.move_to(-L * 0.1 + i * L * 0.08, -L * 0.12); cr.line_to(-L * 0.06 + i * L * 0.08, L * 0.12)
        cr.set_source_rgba(1, 1, 1, 0.35); cr.set_line_width(L * 0.006); cr.stroke()
        cr.move_to(-L * 0.13, 0); cr.line_to(-L * 0.22, 0); ink(L * 0.015)   # dish on the front (left)
        cr.save(); cr.translate(-L * 0.25, 0); cr.scale(0.45, 1); cr.arc(0, 0, L * 0.12, math.pi * 0.5, math.pi * 1.5); cr.restore()
        col('#f1f3f5'); cr.fill_preserve(); ink(L * 0.012)
        if burn > 0.3:   # sparks
            rs = np.random.RandomState(int(t * 20) % 997)
            for i in range(10):
                sx_, sy_ = L * (0.2 + rs.rand() * 0.9), (rs.rand() - 0.5) * L * 0.5
                cr.arc(sx_, sy_, L * 0.012, 0, 2 * math.pi); col('#ffd60a', burn); cr.fill()

    elif k == 'rocket':
        L = s; th = R.clamp(kfv('thrust', it.get('thrust', 1.0)))
        cr.translate(x, y); cr.rotate(math.radians(kfv('angle', it.get('angle', 0))) + math.sin(t * 30) * 0.01 * th)
        if th > 0.01:
            flames(0, L * 0.42, L * 0.6 * th, ang=math.pi / 2, seed=2)
            rs = np.random.RandomState(1)
            for i in range(6):
                u = ((t - t_in) * 1.2 + i / 6) % 1.0
                puff((rs.rand() - 0.5) * L * 0.5 * u, L * (0.6 + u * 0.9), L * (0.07 + 0.2 * u), '#dee2e6', th * (1 - u))
        for sgn in (-1, 1):   # fins
            cr.move_to(sgn * L * 0.1, L * 0.15); cr.line_to(sgn * L * 0.24, L * 0.42); cr.line_to(sgn * L * 0.1, L * 0.36); cr.close_path(); col('#e63946'); cr.fill_preserve(); ink(L * 0.014)
        cr.move_to(0, -L * 0.5); cr.curve_to(L * 0.17, -L * 0.3, L * 0.14, L * 0.2, L * 0.1, L * 0.4); cr.line_to(-L * 0.1, L * 0.4); cr.curve_to(-L * 0.14, L * 0.2, -L * 0.17, -L * 0.3, 0, -L * 0.5)
        cr.close_path(); col('#f1f3f5'); cr.fill_preserve(); ink(L * 0.016)
        cr.move_to(0, -L * 0.5); cr.curve_to(L * 0.09, -L * 0.42, L * 0.12, -L * 0.34, L * 0.13, -L * 0.28); cr.line_to(-L * 0.13, -L * 0.28); cr.curve_to(-L * 0.12, -L * 0.34, -L * 0.09, -L * 0.42, 0, -L * 0.5)
        col('#e63946'); cr.fill_preserve(); ink(L * 0.014)
        cr.arc(0, -L * 0.08, L * 0.065, 0, 2 * math.pi); col('#8ecae6'); cr.fill_preserve(); ink(L * 0.012)
        cr.arc(-L * 0.02, -L * 0.1, L * 0.02, 0, 2 * math.pi); cr.set_source_rgba(1, 1, 1, 0.8); cr.fill()

    elif k == 'ship':
        L = s; pirate = it.get('pirate', False); face = it.get('facing', 1); rock = it.get('rock', 1.0) * (1 + 2 * R.clamp(kfv('storm', 0.0)))
        cr.translate(x, y + math.sin(t * 1.6 + x) * L * 0.02 * rock); cr.rotate(math.sin(t * 1.3 + x) * 0.05 * rock); cr.scale(face, 1)
        hull = '#4a2c17' if pirate else '#8d5524'; sail = '#2b2d42' if pirate else '#fff8e7'
        for mx, mh in ((-L * 0.18, L * 0.62), (L * 0.1, L * 0.75)):   # masts
            cr.rectangle(mx - L * 0.012, -mh, L * 0.024, mh); col('#5c3a1e'); cr.fill_preserve(); ink(L * 0.008)
            for j, (sw, sh_) in enumerate(((L * 0.17, L * 0.2), (L * 0.14, L * 0.16))):   # square sails that billow
                sy0 = -mh + L * 0.08 + j * L * 0.24; bil = L * 0.03 * (1 + 0.3 * math.sin(t * 2 + j))
                cr.move_to(mx - sw, sy0); cr.line_to(mx + sw, sy0); cr.curve_to(mx + sw + bil, sy0 + sh_ * 0.5, mx + sw + bil, sy0 + sh_ * 0.6, mx + sw, sy0 + sh_)
                cr.line_to(mx - sw, sy0 + sh_); cr.curve_to(mx - sw + bil, sy0 + sh_ * 0.6, mx - sw + bil, sy0 + sh_ * 0.5, mx - sw, sy0); cr.close_path()
                col(sail); cr.fill_preserve(); ink(L * 0.009)
                if pirate and j == 0:   # skull on the main sail
                    cx_, cy_ = mx, sy0 + sh_ * 0.45
                    cr.arc(cx_, cy_ - sh_ * 0.06, sh_ * 0.18, 0, 2 * math.pi); col('#f1f3f5'); cr.fill()
                    for sg in (-1, 1): cr.arc(cx_ + sg * sh_ * 0.07, cy_ - sh_ * 0.07, sh_ * 0.05, 0, 2 * math.pi); col('#2b2d42'); cr.fill()
                    for sg in (-1, 1): cr.move_to(cx_ - sh_ * 0.25, cy_ + sg * sh_ * 0.1 + sh_ * 0.12); cr.line_to(cx_ + sh_ * 0.25, cy_ - sg * sh_ * 0.1 + sh_ * 0.12); cr.set_source_rgba(0.95, 0.95, 0.96, 1); cr.set_line_width(sh_ * 0.06); cr.stroke()
        fx, fy = L * 0.1, -L * 0.75; wv = math.sin(t * 6)   # flag on the main mast, flapping
        cr.move_to(fx, fy); cr.curve_to(fx + L * 0.06, fy - L * 0.02 * wv, fx + L * 0.1, fy + L * 0.02 * wv, fx + L * 0.15, fy + L * 0.005 * wv)
        cr.line_to(fx + L * 0.15, fy + L * 0.08); cr.curve_to(fx + L * 0.1, fy + L * 0.09 + L * 0.02 * wv, fx + L * 0.06, fy + L * 0.06 - L * 0.02 * wv, fx, fy + L * 0.08); cr.close_path()
        col('#1b1712' if pirate else it.get('flag', '#e63946')); cr.fill_preserve(); ink(L * 0.006)
        if pirate: cr.arc(fx + L * 0.075, fy + L * 0.04, L * 0.018, 0, 2 * math.pi); col('#ffffff'); cr.fill()
        cr.move_to(-L * 0.48, -L * 0.08); cr.line_to(L * 0.42, -L * 0.1); cr.curve_to(L * 0.38, L * 0.05, L * 0.3, L * 0.12, L * 0.2, L * 0.13)   # hull, bow to the right
        cr.line_to(-L * 0.35, L * 0.13); cr.curve_to(-L * 0.42, L * 0.08, -L * 0.46, L * 0.0, -L * 0.48, -L * 0.08); cr.close_path()
        col(hull); cr.fill_preserve(); ink(L * 0.012)
        cr.move_to(-L * 0.46, -L * 0.02); cr.line_to(L * 0.39, -L * 0.04); col('#ffbe0b' if not pirate else '#9d0208'); cr.set_line_width(L * 0.02); cr.stroke()
        for i in range(5): cr.arc(-L * 0.3 + i * L * 0.14, L * 0.05, L * 0.022, 0, 2 * math.pi); col('#1b1712'); cr.fill()

    elif k == 'sea':
        storm = R.clamp(kfv('storm', 0.0)); y0 = y; base = R.hexc(it.get('color', '#0077b6'))
        dark = lambda c, f: tuple(max(0, v * f) for v in c[:3])
        for layer in range(4):
            amp = H * (0.008 + 0.006 * layer) * (1 + 3 * storm); wl = W * (0.18 + 0.05 * layer); sp = (0.25 + 0.12 * layer) * (1 + 1.5 * storm)
            yy = y0 + layer * H * 0.045 * (1 + storm * 0.5); f = (1.0 - 0.12 * layer) * (1 - 0.45 * storm) + 0.1 * layer * storm
            c = dark(base, 1.15 - 0.15 * layer if storm < 0.5 else f)
            cr.move_to(-W * 0.3, H * 1.3)
            for i in range(0, 81):
                xx = -W * 0.3 + i * W * 1.6 / 80; cr.line_to(xx, yy + math.sin((xx / wl) * 2 * math.pi + t * sp * 6 + layer) * amp)
            cr.line_to(W * 1.3, H * 1.3); cr.close_path(); cr.set_source_rgba(c[0], c[1], c[2], 1); cr.fill()
            if storm > 0.3 or layer == 0:   # foam crests
                for i in range(0, 81, 4):
                    xx = -W * 0.3 + i * W * 1.6 / 80; ph = (xx / wl) * 2 * math.pi + t * sp * 6 + layer
                    if math.sin(ph) > 0.8: cr.arc(xx, yy + math.sin(ph) * amp - amp * 0.2, W * 0.004 * (1 + storm), 0, 2 * math.pi); cr.set_source_rgba(1, 1, 1, 0.6 + 0.3 * storm); cr.fill()

    elif k == 'rain':
        n = int(it.get('density', 120)); ang = math.radians(it.get('angle', 15)); rs = np.random.RandomState(2)
        for i in range(n):
            sp = 1.6 + rs.rand(); u = ((t - t_in) * sp + rs.rand()) % 1.0
            rx_, ry_ = rs.rand() * W * 1.3 - W * 0.15 + u * H * math.tan(ang), -H * 0.1 + u * H * 1.2
            cr.move_to(rx_, ry_); cr.line_to(rx_ - math.sin(ang) * H * 0.04, ry_ - math.cos(ang) * H * 0.04)
            cr.set_source_rgba(0.85, 0.92, 1, 0.55); cr.set_line_width(W * 0.0018); cr.stroke()

    elif k == 'flash':
        d = t - t_in
        if d < 0.6:
            cr.set_source_rgba(1, 1, 1, 0.55 * max(0, 1 - d / 0.25)); cr.paint()
            rs = np.random.RandomState(int(t_in * 10) % 97); px, py = x, 0
            cr.move_to(px, py)
            for i in range(7): px += (rs.rand() - 0.5) * W * 0.06; py += y / 7; cr.line_to(px, py)
            cr.set_source_rgba(1, 1, 0.75, max(0, 1 - d / 0.6)); cr.set_line_width(W * 0.008); cr.stroke_preserve()
            cr.set_source_rgba(1, 1, 1, max(0, 1 - d / 0.6)); cr.set_line_width(W * 0.003); cr.stroke()

    elif k == 'city':
        rs = np.random.RandomState(it.get('seed', 4)); base = it.get('color', '#3d405b')
        for row in range(it.get('rows', 2)):
            xx = -W * 0.05; c = R.mix(base, 1.25 - 0.25 * row)
            while xx < W * 1.05:
                bw = W * (0.05 + 0.07 * rs.rand()); bh = H * (0.15 + 0.3 * rs.rand()) * (1.2 - 0.3 * row); top = y - bh + row * H * 0.05
                cr.rectangle(xx, top, bw, H * 1.2); cr.set_source_rgba(*c); cr.fill_preserve(); R.ink_stroke(cr, W * 0.002, 0.6)
                if row == it.get('rows', 2) - 1: window_grid(xx + bw * 0.08, top + bh * 0.06, bw * 0.84, bh * 0.85, max(2, int(bw / (W * 0.018))), max(3, int(bh / (H * 0.04))), seed=abs(int(xx)) % 99991)
                xx += bw + W * 0.004

    elif k == 'factory':
        L = s; c = it.get('color', '#9c6644')
        for i, cx_ in enumerate((-L * 0.3, -L * 0.08)):   # chimneys + smoke
            cr.rectangle(cx_, -L * 0.75 + y - y, L * 0.09, L * 0.5);
        cr.translate(x, y)
        for i, cx_ in enumerate((-L * 0.32, -L * 0.1)):
            cr.rectangle(cx_, -L * 0.72, L * 0.09, L * 0.5); col('#6c584c'); cr.fill_preserve(); ink(L * 0.01)
            cr.rectangle(cx_, -L * 0.62, L * 0.09, L * 0.04); col('#e63946'); cr.fill()
            if it.get('smoke', True):
                for j in range(5):
                    u = ((t - t_in) * 0.5 + j / 5 + i * 0.3) % 1.0
                    puff(cx_ + L * 0.045 + math.sin(u * 4 + i) * L * 0.04 + u * L * 0.12, -L * 0.72 - u * L * 0.55, L * (0.04 + 0.09 * u), '#ced4da', 1 - u)
        cr.move_to(-L * 0.5, L * 0.2); cr.line_to(-L * 0.5, -L * 0.22)
        for i in range(4): cr.line_to(-L * 0.5 + (i + 1) * L * 0.25, -L * 0.36); cr.line_to(-L * 0.5 + (i + 1) * L * 0.25, -L * 0.22)
        cr.line_to(L * 0.5, L * 0.2); cr.close_path(); col(c); cr.fill_preserve(); ink(L * 0.012)
        for i in range(4):
            R.round_rect(cr, -L * 0.44 + i * L * 0.24, -L * 0.12, L * 0.14, L * 0.12, L * 0.01); col('#ffe066' if (i + int(t * 0.5)) % 3 else '#fff3b0'); cr.fill_preserve(); ink(L * 0.008)
        cr.rectangle(-L * 0.06, L * 0.04, L * 0.12, L * 0.16); col('#495057'); cr.fill_preserve(); ink(L * 0.008)

    elif k == 'building':
        L = s; kind = it.get('kind', 'capitol'); c = it.get('color', '#f1f3f5')
        cr.translate(x, y)
        if kind in ('capitol', 'museum', 'school', 'lab'):
            if kind == 'capitol':   # dome on a drum
                cr.rectangle(-L * 0.14, -L * 0.42, L * 0.28, L * 0.14); col(c); cr.fill_preserve(); ink(L * 0.01)
                for i in range(6): cr.rectangle(-L * 0.12 + i * L * 0.045, -L * 0.4, L * 0.015, L * 0.1); col('#ced4da'); cr.fill()
                cr.arc(0, -L * 0.42, L * 0.15, math.pi, 2 * math.pi); col(c); cr.fill_preserve(); ink(L * 0.01)
                cr.rectangle(-L * 0.012, -L * 0.64, L * 0.024, L * 0.08); col(c); cr.fill_preserve(); ink(L * 0.006)
                fx = -L * 0.0; fy = -L * 0.72; wv = math.sin(t * 6)
                cr.move_to(fx, fy - L * 0.04); cr.line_to(fx, fy + L * 0.06); ink(L * 0.006)
                cr.move_to(fx, fy - L * 0.04); cr.curve_to(fx + L * 0.03, fy - L * 0.04 - L * 0.01 * wv, fx + L * 0.05, fy - L * 0.03 + L * 0.01 * wv, fx + L * 0.08, fy - L * 0.04)
                cr.line_to(fx + L * 0.08, fy); cr.curve_to(fx + L * 0.05, fy + L * 0.01 * wv, fx + L * 0.03, fy - L * 0.01 * wv, fx, fy); cr.close_path(); col(it.get('flag', '#e63946')); cr.fill_preserve(); ink(L * 0.004)
            cr.move_to(-L * 0.42, -L * 0.2); cr.line_to(0, -L * 0.33 if kind != 'capitol' else -L * 0.29); cr.line_to(L * 0.42, -L * 0.2); cr.close_path(); col(c); cr.fill_preserve(); ink(L * 0.01)
            cr.rectangle(-L * 0.4, -L * 0.2, L * 0.8, L * 0.05); col(R.mix(c, 0.92) and c); cr.fill_preserve(); ink(L * 0.01)
            for i in range(7):
                cr.rectangle(-L * 0.37 + i * L * 0.12, -L * 0.15, L * 0.05, L * 0.3); col(c); cr.fill_preserve(); ink(L * 0.007)
            cr.rectangle(-L * 0.45, L * 0.15, L * 0.9, L * 0.06); col(c); cr.fill_preserve(); ink(L * 0.01)
            if kind in ('school', 'lab'):
                cr.arc(0, -L * 0.25, L * 0.035, 0, 2 * math.pi); col('#ffffff'); cr.fill_preserve(); ink(L * 0.006)
        else:   # house
            cr.rectangle(-L * 0.3, -L * 0.2, L * 0.6, L * 0.4); col(c if kind == 'house' and it.get('color') else '#ffd6a5'); cr.fill_preserve(); ink(L * 0.012)
            cr.move_to(-L * 0.38, -L * 0.18); cr.line_to(0, -L * 0.5); cr.line_to(L * 0.38, -L * 0.18); cr.close_path(); col(it.get('roof', '#e63946')); cr.fill_preserve(); ink(L * 0.012)
            cr.rectangle(-L * 0.06, -L * 0.02, L * 0.12, L * 0.22); col('#8d5524'); cr.fill_preserve(); ink(L * 0.008)
            for sx in (-L * 0.2, L * 0.13):
                cr.rectangle(sx, -L * 0.1, L * 0.08, L * 0.08); col('#ffe066'); cr.fill_preserve(); ink(L * 0.006)

    elif k == 'road':
        hh = H * it.get('h', 0.12); cr.rectangle(-W * 0.3, y - hh / 2, W * 1.6, hh); col(it.get('color', '#495057')); cr.fill()
        cr.rectangle(-W * 0.3, y - hh / 2, W * 1.6, H * 0.008); col('#adb5bd'); cr.fill(); cr.rectangle(-W * 0.3, y + hh / 2 - H * 0.008, W * 1.6, H * 0.008); col('#adb5bd'); cr.fill()
        off = ((t - t_in) * it.get('speed', 0.6) * W) % (W * 0.12)
        for i in range(-3, 16):
            cr.rectangle(-W * 0.1 + i * W * 0.12 - off, y - H * 0.005, W * 0.06, H * 0.01); col('#ffd60a'); cr.fill()

    elif k == 'signpost':
        L = s; txt = it.get('text', '')
        cr.rectangle(x - L * 0.03, y - L * 0.2, L * 0.06, L * 0.8); col('#adb5bd'); cr.fill_preserve(); ink(L * 0.012)
        R.round_rect(cr, x - L * 0.45, y - L * 0.55, L * 0.9, L * 0.45, L * 0.05); col(it.get('color', '#2d6a4f')); cr.fill_preserve(); ink(L * 0.02)
        R.round_rect(cr, x - L * 0.4, y - L * 0.5, L * 0.8, L * 0.35, L * 0.035); cr.set_source_rgba(1, 1, 1, 0.9); cr.set_line_width(L * 0.015); cr.stroke()
        R.draw_text(cr, txt, x, y - L * 0.325, L * 0.22, it.get('text_color', '#ffffff'), maxw=L * 0.75, shadow=False)

    elif k == 'island':
        L = s; cr.translate(x, y)
        ellipse(0, 0, L * 0.5, L * 0.12); col('#f4d58d'); cr.fill_preserve(); ink(L * 0.01)
        sway = math.sin(t * 1.5) * 0.08
        cr.move_to(-L * 0.05, -L * 0.02); cr.curve_to(-L * 0.04, -L * 0.25, L * 0.05, -L * 0.45, L * 0.08 + sway * L * 0.3, -L * 0.6); col('#8d5524'); cr.set_line_width(L * 0.05); cr.stroke_preserve()
        cr.set_source_rgba(*R.INK, 1); cr.set_line_width(L * 0.006); cr.stroke()
        tx, ty = L * 0.08 + sway * L * 0.3, -L * 0.6
        for i in range(6):
            a = -math.pi / 2 + (i - 2.5) * 0.55 + sway
            ex, ey = tx + math.cos(a) * L * 0.3, ty + math.sin(a) * L * 0.18 + L * 0.08
            cr.move_to(tx, ty); cr.curve_to(tx + math.cos(a) * L * 0.1, ty - L * 0.08, ex - math.cos(a) * L * 0.05, ey - L * 0.08, ex, ey)
            cr.curve_to(ex - math.cos(a) * L * 0.1, ey - L * 0.02, tx + math.cos(a) * L * 0.08, ty - L * 0.01, tx, ty); col('#2d6a4f'); cr.fill_preserve(); ink(L * 0.006)
        for i in range(3): cr.arc(tx + (i - 1) * L * 0.03, ty + L * 0.03, L * 0.025, 0, 2 * math.pi); col('#6f4518'); cr.fill()

    elif k == 'tree':
        L = s; cr.translate(x, y); sway = math.sin(t * 1.2 + x) * 0.03
        cr.rectangle(-L * 0.05, -L * 0.3, L * 0.1, L * 0.3); col('#8d5524'); cr.fill_preserve(); ink(L * 0.01)
        cr.rotate(sway)
        if it.get('kind', 'round') == 'pine':
            for i in range(3): cr.move_to(-L * (0.3 - i * 0.06), -L * (0.25 + i * 0.2)); cr.line_to(0, -L * (0.6 + i * 0.2)); cr.line_to(L * (0.3 - i * 0.06), -L * (0.25 + i * 0.2)); cr.close_path(); col(it.get('color', '#2d6a4f')); cr.fill_preserve(); ink(L * 0.01)
        else:
            for (ox, oy, rr) in ((-0.15, -0.45, 0.2), (0.15, -0.45, 0.2), (0, -0.62, 0.24)):
                cr.arc(ox * L, oy * L, rr * L, 0, 2 * math.pi); col(it.get('color', '#52b788')); cr.fill_preserve(); ink(L * 0.01)
            for (ox, oy, rr) in ((-0.15, -0.45, 0.2), (0.15, -0.45, 0.2), (0, -0.62, 0.24)):
                cr.arc(ox * L, oy * L, rr * L * 0.97, 0, 2 * math.pi); col(it.get('color', '#52b788')); cr.fill()

    elif k == 'hills':
        for i, (c, hh, ph) in enumerate(((it.get('color2', '#95d5b2'), 0.0, 0.5), (it.get('color', '#52b788'), H * 0.06, 2.1))):
            cr.move_to(-W * 0.3, H * 1.3)
            for j in range(41):
                xx = -W * 0.3 + j * W * 1.6 / 40; cr.line_to(xx, y + hh + math.sin(xx / W * 5 + ph) * H * 0.04)
            cr.line_to(W * 1.3, H * 1.3); cr.close_path(); col(c); cr.fill_preserve(); R.ink_stroke(cr, W * 0.003, 0.6)

    elif k == 'fire':
        flames(x, y, s, seed=x)
    elif k == 'smoke':
        for j in range(7):
            u = ((t - t_in) * it.get('rate', 0.45) + j / 7) % 1.0
            puff(x + math.sin(u * 5 + j) * s * 0.2 + u * s * 0.3, y - u * s * 1.6, s * (0.12 + 0.3 * u), it.get('color', '#adb5bd'), 1 - u)
    elif k == 'boom':
        d = t - t_in; u = R.clamp(d / 0.5)
        if d < 1.2:
            cr.translate(x, y); r0 = s * (0.2 + 0.8 * R.ease_out(u))
            for layer, (c, f) in enumerate((('#e85d04', 1.0), ('#ffba08', 0.75), ('#fff3b0', 0.45))):
                for i in range(28):
                    a = i * math.pi / 14; rr = r0 * f * (1 if i % 2 == 0 else 0.62)
                    (cr.move_to if i == 0 else cr.line_to)(math.cos(a) * rr, math.sin(a) * rr)
                cr.close_path(); col(c, max(0, 1 - max(0, d - 0.6) / 0.6)); cr.fill()

    elif k == 'room':
        kind = it.get('kind', 'room'); wall = it.get('wall', {'room': '#ffe8d6', 'classroom': '#e9edc9', 'lab': '#e0fbfc', 'office': '#dee2e6'}[kind])
        fy = y if it.get('y') is not None else H * 0.72
        col(wall); cr.rectangle(-W * 0.3, -H * 0.3, W * 1.6, fy + H * 0.3); cr.fill()
        col(it.get('floor', '#bc8a5f')); cr.rectangle(-W * 0.3, fy, W * 1.6, H); cr.fill()
        for i in range(0, 30): cr.move_to(-W * 0.3 + i * W * 0.08, fy); cr.line_to(-W * 0.3 + i * W * 0.08 - W * 0.04, H * 1.2); cr.set_source_rgba(0, 0, 0, 0.08); cr.set_line_width(W * 0.002); cr.stroke()
        cr.rectangle(-W * 0.3, fy - H * 0.015, W * 1.6, H * 0.015); col('#ffffff'); cr.fill_preserve(); R.ink_stroke(cr, W * 0.002, 0.5)
        if kind == 'classroom':
            R.round_rect(cr, W * 0.12, fy - H * 0.58, W * 0.5, H * 0.38, W * 0.01); col('#8d5524'); cr.fill_preserve(); R.ink_stroke(cr, W * 0.004)
            cr.rectangle(W * 0.135, fy - H * 0.565, W * 0.47, H * 0.35); col('#1b4332'); cr.fill()
            if it.get('board'): R.draw_text(cr, it['board'], W * 0.37, fy - H * 0.39, W * 0.04, '#ffffff', maxw=W * 0.42, shadow=False)
        elif kind == 'lab':
            for row in range(2):
                sy = fy - H * (0.3 + 0.2 * row); cr.rectangle(W * 0.08, sy, W * 0.4, H * 0.015); col('#8d5524'); cr.fill_preserve(); R.ink_stroke(cr, W * 0.002)
                for i in range(5):
                    bx = W * (0.11 + i * 0.08); c_ = ('#06d6a0', '#ff6b6b', '#4cc9f0', '#ffbe0b', '#c77dff')[(i + row) % 5]
                    cr.move_to(bx - W * 0.012, sy); cr.line_to(bx - W * 0.006, sy - H * 0.07); cr.line_to(bx + W * 0.006, sy - H * 0.07); cr.line_to(bx + W * 0.012, sy); cr.close_path()
                    col('#ffffff', 0.7); cr.fill_preserve(); R.ink_stroke(cr, W * 0.002)
                    lvl = 0.5 + 0.1 * math.sin(t * 2 + i); cr.rectangle(bx - W * 0.011, sy - H * 0.035 * lvl, W * 0.022, H * 0.035 * lvl); col(c_, 0.85); cr.fill()
        else:   # room / office: a window with sky and a picture frame
            R.round_rect(cr, W * 0.1, fy - H * 0.55, W * 0.24, H * 0.3, W * 0.008); col('#8ecae6'); cr.fill_preserve(); R.ink_stroke(cr, W * 0.004)
            cr.move_to(W * 0.22, fy - H * 0.55); cr.line_to(W * 0.22, fy - H * 0.25); cr.move_to(W * 0.1, fy - H * 0.4); cr.line_to(W * 0.34, fy - H * 0.4); R.ink_stroke(cr, W * 0.004)
            ellipse(W * 0.16 + ((t * 0.01) % 0.2) * W, fy - H * 0.48, W * 0.03, H * 0.015); cr.set_source_rgba(1, 1, 1, 0.9); cr.fill()
            R.round_rect(cr, W * 0.45, fy - H * 0.52, W * 0.12, H * 0.16, W * 0.005); col('#ffd166'); cr.fill_preserve(); R.ink_stroke(cr, W * 0.004)
            cr.rectangle(W * 0.46, fy - H * 0.505, W * 0.1, H * 0.13); col('#90be6d'); cr.fill()

    elif k == 'desk':
        L = s; cr.translate(x, y)
        cr.rectangle(-L * 0.5, -L * 0.08, L, L * 0.06); col(it.get('color', '#bc8a5f')); cr.fill_preserve(); ink(L * 0.01)
        for sx in (-L * 0.45, L * 0.41): cr.rectangle(sx, -L * 0.02, L * 0.04, L * 0.32); col(R.mix(it.get('color', '#bc8a5f'), 0.8) and it.get('color', '#bc8a5f')); cr.fill_preserve(); ink(L * 0.008)

    elif k == 'chest':
        L = s; op = R.clamp(kfv('open', 0.0)); cr.translate(x, y)
        if op > 0.05:
            gl = cairo.RadialGradient(0, -L * 0.15, 0, 0, -L * 0.15, L * 0.6); gl.add_color_stop_rgba(0, 1, 0.85, 0.2, 0.7 * op); gl.add_color_stop_rgba(1, 1, 0.85, 0.2, 0)
            cr.arc(0, -L * 0.15, L * 0.6, 0, 2 * math.pi); cr.set_source(gl); cr.fill()
        R.round_rect(cr, -L * 0.4, -L * 0.15, L * 0.8, L * 0.4, L * 0.03); col('#8d5524'); cr.fill_preserve(); ink(L * 0.015)
        for sx in (-L * 0.28, L * 0.24): cr.rectangle(sx, -L * 0.15, L * 0.04, L * 0.4); col('#ffbe0b'); cr.fill_preserve(); ink(L * 0.006)
        cr.save(); cr.translate(0, -L * 0.15); cr.rotate(-op * 1.9 * 0.5); cr.translate(0, 0)
        cr.move_to(-L * 0.4, 0); cr.curve_to(-L * 0.4, -L * 0.25, L * 0.4, -L * 0.25, L * 0.4, 0); cr.close_path(); col('#9c6644'); cr.fill_preserve(); ink(L * 0.015)
        cr.restore()
        cr.rectangle(-L * 0.05, -L * 0.12, L * 0.1, L * 0.1); col('#ffbe0b'); cr.fill_preserve(); ink(L * 0.008)

    elif k == 'crate':
        L = s; cr.translate(x, y)
        cr.rectangle(-L * 0.35, -L * 0.3, L * 0.7, L * 0.6); col('#d4a373'); cr.fill_preserve(); ink(L * 0.015)
        for i in range(1, 4): cr.move_to(-L * 0.35, -L * 0.3 + i * L * 0.15); cr.line_to(L * 0.35, -L * 0.3 + i * L * 0.15)
        cr.set_source_rgba(*R.INK, 0.35); cr.set_line_width(L * 0.006); cr.stroke()
        cr.move_to(-L * 0.35, -L * 0.3); cr.line_to(L * 0.35, L * 0.3); cr.set_source_rgba(0.55, 0.36, 0.2, 1); cr.set_line_width(L * 0.05); cr.stroke()
        if it.get('label'): R.draw_text(cr, it['label'], 0, 0, L * 0.12, '#1b1712', box='#ffffff', shadow=False)

    elif k == 'jail':
        ww, hh = it.get('w', 0.3) * W, it.get('h', 0.4) * H
        cr.rectangle(x - ww / 2, y - hh / 2, ww, hh * 0.06); col('#6c757d'); cr.fill_preserve(); R.ink_stroke(cr, W * 0.003)
        for i in range(7):
            bx = x - ww / 2 + (i + 0.5) * ww / 7; cr.rectangle(bx - W * 0.006, y - hh / 2, W * 0.012, hh); col('#868e96'); cr.fill_preserve(); R.ink_stroke(cr, W * 0.002)

    elif k == 'scroll':
        L = s; op = R.clamp(kfv('open', 1.0)); cr.translate(x, y); hh = L * 0.7 * max(0.05, op)
        cr.rectangle(-L * 0.35, -hh / 2, L * 0.7, hh); col('#fefae0'); cr.fill_preserve(); ink(L * 0.012)
        for j in range(int(6 * op)): cr.move_to(-L * 0.25, -hh / 2 + L * 0.08 + j * L * 0.1); cr.line_to(L * 0.2 - (j % 2) * L * 0.1, -hh / 2 + L * 0.08 + j * L * 0.1)
        cr.set_source_rgba(*R.INK, 0.4); cr.set_line_width(L * 0.015); cr.stroke()
        for sy in (-hh / 2, hh / 2): R.round_rect(cr, -L * 0.42, sy - L * 0.05, L * 0.84, L * 0.1, L * 0.05); col('#e9c46a'); cr.fill_preserve(); ink(L * 0.012)

    elif k == 'scale':
        L = s; tip = max(-1, min(1, kfv('tip', 0.0))) + math.sin(t * 2) * 0.03; cr.translate(x, y)
        cr.move_to(-L * 0.2, L * 0.4); cr.line_to(L * 0.2, L * 0.4); cr.line_to(0, L * 0.32); cr.close_path(); col('#ffbe0b'); cr.fill_preserve(); ink(L * 0.012)
        cr.rectangle(-L * 0.02, -L * 0.3, L * 0.04, L * 0.65); col('#ffbe0b'); cr.fill_preserve(); ink(L * 0.01)
        cr.save(); cr.translate(0, -L * 0.3); cr.rotate(tip * 0.3)
        cr.rectangle(-L * 0.42, -L * 0.015, L * 0.84, L * 0.03); col('#ffbe0b'); cr.fill_preserve(); ink(L * 0.01)
        for sx in (-1, 1):
            px = sx * L * 0.4; py = 0
            cr.save(); cr.translate(px, py); cr.rotate(-tip * 0.3)
            cr.move_to(0, 0); cr.line_to(-L * 0.1, L * 0.25); cr.move_to(0, 0); cr.line_to(L * 0.1, L * 0.25); ink(L * 0.006)
            cr.move_to(-L * 0.14, L * 0.25); cr.curve_to(-L * 0.1, L * 0.34, L * 0.1, L * 0.34, L * 0.14, L * 0.25); cr.close_path(); col('#ffd166'); cr.fill_preserve(); ink(L * 0.01)
            cr.restore()
        cr.restore()
        cr.arc(0, -L * 0.3, L * 0.035, 0, 2 * math.pi); col('#ffbe0b'); cr.fill_preserve(); ink(L * 0.008)

    elif k == 'ruler':
        L = it.get('length', 0.5) * W; hh = L * 0.12; unit = it.get('unit', 'cm'); cr.translate(x, y); cr.rotate(math.radians(it.get('angle', 0)))
        R.round_rect(cr, -L / 2, -hh / 2, L, hh, hh * 0.15); col('#ffd166' if unit == 'cm' else '#90e0ef'); cr.fill_preserve(); ink(max(2, L * 0.006))
        n = 10 if unit == 'cm' else 8; sub = 10 if unit == 'cm' else 8
        for i in range(n * sub + 1):
            xx = -L / 2 + L * 0.04 + i * (L * 0.92) / (n * sub); big = i % sub == 0; mid = (i % (sub // 2) == 0)
            cr.move_to(xx, -hh / 2); cr.line_to(xx, -hh / 2 + hh * (0.5 if big else 0.32 if mid else 0.2)); cr.set_source_rgba(*R.INK, 1); cr.set_line_width(L * (0.003 if big else 0.0015)); cr.stroke()
            if big: R.draw_text(cr, str(i // sub), xx, hh * 0.18, hh * 0.28, '#1b1712', shadow=False)
