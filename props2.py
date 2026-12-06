"""Drawn props, part 2 (video maker v2, 2026-12-06). Same flat ink look as props.py; every prop moves on its own.
Item types (scenes.json; x, y = centre unless noted, s = size as a fraction of the frame width):
  airliner  side-view jet airliner, length s            facing 1/-1, livery (stripe colour); kf trail 0..1 (contrails), bump 0..1
                                                        (turbulence bob), door 0..1 (the front door outline glows), tilt (deg)
  cabin     full-frame airliner cabin looking down the aisle (seat rows, windows, overhead bins, lights)   kf dim 0..1, shake 0..1
  plugdoor  cross-section of a plug door in the fuselage: wider inside than outside; inside air dots crowd, outside thin
            kf push 0..1 (pressure arrows from the cabin press the door into its frame), pull 0..1 (a hand tugs the handle,
            door does not budge), open 0..1 (on the ground: door moves in, turns, swings out), equal 0..1 (air dots even out)
  elephant  side-view elephant, length s                 facing, color; kf walk 0..1, trunk 0..1 (trunk up + trumpet rings), lift 0..1
  altimeter round cockpit gauge, radius s/2              kf alt 0..1 (needle sweeps 0 -> 40,000 ft scale), danger 0..1 (red arc glows)
  pressbox  'air in a box' cross-section: a cabin-shaped box packed with air dots and thin air outside   kf squeeze 0..1, leak 0..1
  fridge    kitchen fridge, (x, y) = centre, height s  kf open 0..1 (door swings, light + cold mist inside), color
  draw      self-drawing annotation (arrow / circle / underline / path) that draws on over `dur` s, line boils a little
            kind, pts [[x, y], ...] in frame fractions (arrow: from -> to; circle: centre + [rx, ry]), color, width (fraction of W), dur
"""
import math
import cairo
import numpy as np

ITEMS = {'fridge', 'airliner', 'cabin', 'plugdoor', 'elephant', 'altimeter', 'pressbox', 'draw'}
FULLFRAME = {'cabin'}


def _R():
    import render
    return render


def draw(cr, it, t, x, y, s, W, H, kfv, t_in):
    R = _R(); k = it['type']; tt = t
    ink = lambda w, a=1.0: R.ink_stroke(cr, w, a)
    col = lambda c, a=1.0: cr.set_source_rgba(*R.hexc(c, a))
    lw = max(1.5, s * 0.012)
    L = s

    def ellipse(cx, cy, rx, ry):
        cr.save(); cr.translate(cx, cy); cr.scale(max(0.01, rx), max(0.01, ry)); cr.arc(0, 0, 1, 0, 2 * math.pi); cr.restore()

    def arrow(x0, y0, x1, y1, w, c='#ff4d6d', a=1.0, head=2.6):
        ang = math.atan2(y1 - y0, x1 - x0); hl = w * head
        bx, by = x1 - math.cos(ang) * hl, y1 - math.sin(ang) * hl
        cr.new_path(); cr.move_to(x0, y0); cr.line_to(bx, by); cr.set_line_cap(cairo.LINE_CAP_ROUND)
        cr.set_source_rgba(*R.INK, a); cr.set_line_width(w * 1.6); cr.stroke_preserve(); col(c, a); cr.set_line_width(w); cr.stroke()
        cr.new_path(); cr.move_to(x1, y1)
        for sgn in (1, -1): cr.line_to(bx + math.cos(ang + sgn * math.pi / 2) * hl * 0.6, by + math.sin(ang + sgn * math.pi / 2) * hl * 0.6)
        cr.close_path(); col(c, a); cr.fill_preserve(); cr.set_source_rgba(*R.INK, a); cr.set_line_width(w * 0.35); cr.stroke()

    cr.save()
    if k == 'airliner':
        face = it.get('facing', 1); bump = R.clamp(kfv('bump', 0.0)); trail = R.clamp(kfv('trail', 0.0)); door = R.clamp(kfv('door', 0.0))
        bob = math.sin(tt * 1.6) * L * 0.006 + bump * (math.sin(tt * 13) * L * 0.012 + math.sin(tt * 7.3) * L * 0.008)
        cr.translate(x, y + bob); cr.scale(face, 1); cr.rotate(math.radians(it.get('tilt', -3)) + bump * math.sin(tt * 9) * 0.02)
        if trail > 0.01:   # contrails behind the engines
            for (ty_, w_) in ((L * 0.05, L * 0.018), (L * 0.11, L * 0.014)):
                g = cairo.LinearGradient(-L * 0.2, 0, -L * 0.2 - L * 1.4 * trail, 0); g.add_color_stop_rgba(0, 1, 1, 1, 0.85); g.add_color_stop_rgba(1, 1, 1, 1, 0)
                cr.new_path(); cr.move_to(-L * 0.18, ty_)
                for j in range(1, 25):
                    xx = -L * 0.18 - L * 1.4 * trail * j / 24; cr.line_to(xx, ty_ + math.sin(j * 0.8 + tt * 2) * w_ * 0.4 * j / 24)
                cr.set_source(g); cr.set_line_width(w_ * 2); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
        # far wing
        cr.new_path(); cr.move_to(-L * 0.02, -L * 0.02); cr.line_to(-L * 0.18, -L * 0.13); cr.line_to(-L * 0.24, -L * 0.13); cr.line_to(-L * 0.12, -L * 0.02); cr.close_path(); col('#adb5bd'); cr.fill_preserve(); ink(lw)
        # tail fin + stabiliser
        cr.new_path(); cr.move_to(-L * 0.36, -L * 0.03); cr.line_to(-L * 0.47, -L * 0.2); cr.line_to(-L * 0.42, -L * 0.2); cr.line_to(-L * 0.28, -L * 0.04); cr.close_path(); col(it.get('livery', '#3a86ff')); cr.fill_preserve(); ink(lw * 1.2)
        cr.new_path(); cr.move_to(-L * 0.38, L * 0.0); cr.line_to(-L * 0.48, -L * 0.02); cr.line_to(-L * 0.46, L * 0.015); cr.line_to(-L * 0.36, L * 0.02); cr.close_path(); col('#dee2e6'); cr.fill_preserve(); ink(lw)
        # fuselage
        cr.new_path(); cr.move_to(-L * 0.46, -L * 0.035)
        cr.curve_to(-L * 0.2, -L * 0.06, L * 0.25, -L * 0.065, L * 0.4, -L * 0.055)
        cr.curve_to(L * 0.5, -L * 0.05, L * 0.52, L * 0.0, L * 0.5, L * 0.025)
        cr.curve_to(L * 0.47, L * 0.06, L * 0.3, L * 0.065, -L * 0.2, L * 0.06)
        cr.curve_to(-L * 0.35, L * 0.058, -L * 0.45, L * 0.02, -L * 0.46, -L * 0.035); cr.close_path()
        g = cairo.LinearGradient(0, -L * 0.065, 0, L * 0.065); g.add_color_stop_rgba(0, 1, 1, 1, 1); g.add_color_stop_rgba(1, 0.82, 0.85, 0.9, 1)
        cr.set_source(g); cr.fill_preserve(); ink(lw * 1.5)
        cr.new_path(); cr.move_to(-L * 0.44, L * 0.012); cr.curve_to(-L * 0.1, L * 0.02, L * 0.3, L * 0.022, L * 0.49, L * 0.01); cr.set_source_rgba(*R.hexc(it.get('livery', '#3a86ff'))); cr.set_line_width(L * 0.012); cr.stroke()
        for j in range(22):   # windows
            wx = -L * 0.3 + j * L * 0.031; cr.new_path(); ellipse(wx, -L * 0.022, L * 0.008, L * 0.011); col('#1d3557'); cr.fill()
        cr.new_path(); cr.move_to(L * 0.43, -L * 0.035); cr.line_to(L * 0.48, -L * 0.03); cr.line_to(L * 0.485, -L * 0.012); cr.line_to(L * 0.435, -L * 0.015); cr.close_path(); col('#1d3557'); cr.fill()
        dx_ = L * 0.36   # front door
        R.round_rect(cr, dx_ - L * 0.017, -L * 0.045, L * 0.034, L * 0.07, L * 0.008); cr.set_source_rgba(*R.INK, 0.7); cr.set_line_width(lw * 0.8); cr.stroke()
        if door > 0.01:
            gl = 0.5 + 0.5 * math.sin(tt * 8)
            R.round_rect(cr, dx_ - L * 0.017, -L * 0.045, L * 0.034, L * 0.07, L * 0.008); col('#ffbe0b', door * (0.5 + 0.4 * gl)); cr.fill_preserve(); cr.set_source_rgba(1, 0.75, 0, door); cr.set_line_width(lw * 2); cr.stroke()
        # near wing + engine
        cr.new_path(); cr.move_to(L * 0.05, L * 0.03); cr.line_to(-L * 0.16, L * 0.2); cr.line_to(-L * 0.22, L * 0.2); cr.line_to(-L * 0.08, L * 0.035); cr.close_path(); col('#ced4da'); cr.fill_preserve(); ink(lw * 1.2)
        R.round_rect(cr, -L * 0.1, L * 0.065, L * 0.12, L * 0.05, L * 0.022); col('#e9ecef'); cr.fill_preserve(); ink(lw * 1.2)
        cr.new_path(); ellipse(L * 0.02, L * 0.09, L * 0.008, L * 0.022); col('#495057'); cr.fill()

    elif k == 'fridge':
        op = R.clamp(kfv('open', 0.0)); c = it.get('color', '#e9ecef'); fw, fh = L * 0.5, L
        cr.translate(x, y)
        R.round_rect(cr, -fw / 2, -fh / 2, fw, fh, L * 0.04); col('#dee2e6'); cr.fill_preserve(); ink(lw * 1.5)
        if op > 0.01:   # inside: light, shelves, a few foods, cold mist
            R.round_rect(cr, -fw / 2 + L * 0.02, -fh / 2 + L * 0.02, fw - L * 0.04, fh - L * 0.04, L * 0.03); col('#fff8d6'); cr.fill()
            for j in range(3):
                yy = -fh / 2 + fh * (0.3 + j * 0.22); cr.new_path(); cr.move_to(-fw / 2 + L * 0.03, yy); cr.line_to(fw / 2 - L * 0.03, yy); cr.set_source_rgba(*R.INK, 0.5); cr.set_line_width(lw); cr.stroke()
            for (fx, fy, fc) in ((-0.12, 0.25, '#ff4d6d'), (0.08, 0.27, '#06d6a0'), (-0.05, 0.48, '#ffbe0b'), (0.12, 0.69, '#3a86ff')):
                cr.new_path(); ellipse(fx * L, -fh / 2 + fy * fh, L * 0.05, L * 0.04); col(fc); cr.fill_preserve(); ink(lw * 0.8)
            for j in range(4):
                ph = (tt * 0.6 + j / 4) % 1; cr.new_path(); ellipse(-fw * 0.1 + j * fw * 0.1, fh * 0.3 + ph * fh * 0.25, L * (0.05 + ph * 0.06), L * 0.025); cr.set_source_rgba(1, 1, 1, 0.5 * (1 - ph) * op); cr.fill()
        ang = op * 1.35   # door hinged on the left edge, swings toward the viewer (drawn as a narrowing panel)
        dw = fw * math.cos(ang); cr.new_path(); cr.move_to(-fw / 2, -fh / 2); cr.line_to(-fw / 2 - dw * 0 + (fw if op < 0.01 else dw * (1 if ang < 1.57 else -1)) * (1 if op < 0.01 else -0.55), -fh / 2 - L * 0.03 * op)
        cr.new_path()
        px = -fw / 2 - fw * 0.55 * math.sin(ang) * 1.0; pw = fw * math.cos(ang) if op > 0.01 else fw
        if op < 0.01: R.round_rect(cr, -fw / 2, -fh / 2, fw, fh, L * 0.04)
        else:
            cr.move_to(-fw / 2, -fh / 2); cr.line_to(-fw / 2 - fw * 0.6 * math.sin(ang), -fh / 2 - L * 0.04 * math.sin(ang)); cr.line_to(-fw / 2 - fw * 0.6 * math.sin(ang), fh / 2 + L * 0.04 * math.sin(ang)); cr.line_to(-fw / 2, fh / 2); cr.close_path()
        col(c); cr.fill_preserve(); ink(lw * 1.5)
        if op < 0.01:
            cr.new_path(); cr.move_to(-fw / 2, -fh * 0.15); cr.line_to(fw / 2, -fh * 0.15); cr.set_source_rgba(*R.INK, 0.7); cr.set_line_width(lw); cr.stroke()
            R.round_rect(cr, fw / 2 - L * 0.07, -fh * 0.1, L * 0.025, fh * 0.25, L * 0.01); col('#adb5bd'); cr.fill_preserve(); ink(lw)

    elif k == 'cabin':
        dim = R.clamp(kfv('dim', 0.0)); sh = R.clamp(kfv('shake', 0.0))
        cr.translate(math.sin(tt * 23) * W * 0.004 * sh, math.cos(tt * 19) * H * 0.003 * sh)
        vx, vy = W * 0.5, H * 0.42
        wall = it.get('wall', '#e9e3d6')
        cr.rectangle(-W * 0.2, -H * 0.2, W * 1.4, H * 1.4); col(wall); cr.fill()
        # ceiling and floor planes
        cr.new_path(); cr.move_to(-W * 0.2, -H * 0.2); cr.line_to(W * 1.2, -H * 0.2); cr.line_to(vx + W * 0.08, vy - H * 0.06); cr.line_to(vx - W * 0.08, vy - H * 0.06); cr.close_path(); col('#f8f9fa'); cr.fill()
        cr.new_path(); cr.move_to(-W * 0.2, H * 1.2); cr.line_to(W * 1.2, H * 1.2); cr.line_to(vx + W * 0.08, vy + H * 0.08); cr.line_to(vx - W * 0.08, vy + H * 0.08); cr.close_path(); col('#5c677d'); cr.fill()
        cr.new_path(); cr.move_to(vx - W * 0.16, H * 1.2); cr.line_to(vx + W * 0.16, H * 1.2); cr.line_to(vx + W * 0.012, vy + H * 0.08); cr.line_to(vx - W * 0.012, vy + H * 0.08); cr.close_path(); col(it.get('carpet', '#3a5a9b')); cr.fill()
        for j in range(8):   # light strip running down the ceiling
            u = ((j + (tt * 0.0)) / 8.0); z = 1 / (0.35 + u * 2.2)
            cr.new_path(); ellipse(vx, vy - H * 0.06 - (H * 0.62) * (z - 0.31) * 0.5, W * 0.04 * z, H * 0.006 * z); col('#fff8d6', 0.9 * (1 - dim * 0.7)); cr.fill()
        rows = it.get('rows', 7)
        for side in (-1, 1):
            for r_ in range(rows, -1, -1):   # far rows first
                u = r_ / rows; z = 1 / (0.45 + u * 2.6)
                cx = vx + side * W * 0.27 * z * 1.25; cy = vy + H * 0.2 * z * 1.25
                sw, sh_ = W * 0.24 * z, H * 0.2 * z
                # window
                wx = vx + side * W * 0.56 * z * 1.25; wy = vy - H * 0.05 * z * 1.25
                cr.new_path(); ellipse(wx, wy, W * 0.022 * z, H * 0.028 * z); col('#8ecae6'); cr.fill_preserve(); cr.set_source_rgba(*R.INK, 0.6); cr.set_line_width(max(1, lw * z)); cr.stroke()
                cr.new_path(); ellipse(wx - W * 0.006 * z, wy - H * 0.01 * z, W * 0.006 * z, H * 0.008 * z); cr.set_source_rgba(1, 1, 1, 0.8); cr.fill()
                # overhead bin
                R.round_rect(cr, cx - sw * 0.75 + side * sw * 0.15, vy - H * 0.27 * z * 1.25, sw * 1.5, H * 0.09 * z, sw * 0.08); col('#f1f3f5'); cr.fill_preserve(); cr.set_source_rgba(*R.INK, 0.55); cr.set_line_width(max(1, lw * z)); cr.stroke()
                # seat back with headrest cover
                R.round_rect(cr, cx - sw / 2, cy - sh_, sw, sh_ * 1.3, sw * 0.18); col(it.get('seat', '#2b4c7e')); cr.fill_preserve(); cr.set_source_rgba(*R.INK, 0.9); cr.set_line_width(max(1, lw * 1.2 * z)); cr.stroke()
                R.round_rect(cr, cx - sw * 0.38, cy - sh_ * 0.96, sw * 0.76, sh_ * 0.28, sw * 0.08); col('#f8f9fa'); cr.fill()
        if dim > 0.01: cr.rectangle(-W, -H, W * 3, H * 3); cr.set_source_rgba(0.02, 0.03, 0.1, dim * 0.5); cr.fill()

    elif k == 'plugdoor':
        push = R.clamp(kfv('push', 0.0)); pull = R.clamp(kfv('pull', 0.0)); op = R.clamp(kfv('open', 0.0)); eq = R.clamp(kfv('equal', 0.0))
        cr.translate(x, y); hh = L * 0.9; wall = L * 0.16
        # inside (left) warm, outside (right) deep blue
        cr.rectangle(-W * 1.5, -H * 1.5, W * 1.5, H * 3); col('#ffe8cc'); cr.fill()
        cr.rectangle(0, -H * 1.5, W * 1.5, H * 3); col('#0b2545'); cr.fill()
        rs = np.random.RandomState(5)
        for j in range(260):   # air molecules: crowded inside, few outside (until 'equal')
            px = (-rs.rand() * W * 0.75) if j < 180 else (rs.rand() * W * 0.75)
            if j >= 180 and rs.rand() > 0.3 + 0.7 * eq: continue
            py = (rs.rand() * 2 - 1) * H * 0.55
            jx = math.sin(tt * (3 + rs.rand() * 4) + j) * L * 0.02; jy = math.cos(tt * (3 + rs.rand() * 4) + j * 1.3) * L * 0.02
            if j < 180: jx += push * L * 0.05 * (0.5 + 0.5 * math.sin(tt * 6 + j))
            cr.new_path(); cr.arc(px + jx, py + jy, L * 0.012, 0, 2 * math.pi); col('#e85d04' if j < 180 else '#8ecae6', 0.85); cr.fill()
        # fuselage wall with door frame stops (narrow outside)
        for sgn in (-1, 1):
            cr.new_path(); cr.move_to(-wall / 2, sgn * H); cr.line_to(wall / 2, sgn * H); cr.line_to(wall / 2, sgn * L * 0.36); cr.line_to(-wall / 2, sgn * L * 0.45); cr.close_path()
            col('#adb5bd'); cr.fill_preserve(); ink(lw * 1.4)
        # the door: wider on the inside (left) than the outside (right) -> a wedge that pushes INTO the frame
        ang = 0.0; dx = 0.0
        if op > 0:   # ground: pull in, rotate, swing out
            dx = -L * 0.25 * R.smooth(min(1, op / 0.35)); ang = math.radians(-70) * R.smooth(max(0, (op - 0.35) / 0.4))
            dx += L * 0.55 * R.smooth(max(0, (op - 0.7) / 0.3))
        jit = pull * math.sin(tt * 40) * L * 0.003
        cr.save(); cr.translate(dx + jit, 0); cr.rotate(ang)
        cr.new_path(); cr.move_to(-wall / 2, -L * 0.45); cr.line_to(wall / 2, -L * 0.36); cr.line_to(wall / 2, L * 0.36); cr.line_to(-wall / 2, L * 0.45); cr.close_path()
        col('#e9ecef'); cr.fill_preserve(); ink(lw * 1.8)
        R.round_rect(cr, -wall / 2 - L * 0.05, -L * 0.04, L * 0.05, L * 0.08, L * 0.015); col('#ffbe0b'); cr.fill_preserve(); ink(lw)   # handle
        cr.restore()
        if push > 0.01:   # pressure arrows from the cabin, pulsing, pressing the door outward into the frame
            for j in range(5):
                yy = (-0.32 + j * 0.16) * L; ph = 0.5 + 0.5 * math.sin(tt * 5 + j)
                arrow(-L * 0.75, yy, -wall / 2 - L * 0.04 + ph * L * 0.02, yy, L * 0.03, '#ff4d6d', push)
        if pull > 0.01:   # a cartoon hand on the handle, tugging (inward = left)
            hx = -wall / 2 - L * 0.08 - pull * L * 0.04 + math.sin(tt * 30) * L * 0.01 * pull
            cr.new_path(); ellipse(hx, 0, L * 0.07, L * 0.055); col('#f4a261', pull); cr.fill_preserve(); ink(lw * 1.2, pull)
            R.round_rect(cr, hx - L * 0.5, -L * 0.04, L * 0.45, L * 0.08, L * 0.03); col('#3a86ff', pull); cr.fill_preserve(); ink(lw * 1.2, pull)
            for q in range(3):   # strain lines
                cr.new_path(); cr.move_to(hx - L * 0.1 - q * L * 0.05, -L * 0.12); cr.line_to(hx - L * 0.13 - q * L * 0.05, -L * 0.18); cr.set_source_rgba(*R.INK, pull); cr.set_line_width(lw); cr.stroke()

    elif k == 'elephant':
        wk = R.clamp(kfv('walk', 0.0)); tr = R.clamp(kfv('trunk', 0.0)); lift = R.clamp(kfv('lift', 0.0)); face = it.get('facing', 1); c = it.get('color', '#9aa5b1'); c2 = '#7b8794'
        cr.translate(x, y - lift * L * 0.25 + math.sin(tt * 6) * L * 0.005 * wk); cr.scale(face, 1)
        sw = math.sin(tt * 6) * 0.22 * wk; br = 1 + 0.012 * math.sin(tt * 1.8 + x)
        for j, lx in enumerate((-0.24, 0.14, -0.15, 0.22)):
            cr.save(); cr.translate(L * lx, L * 0.1); cr.rotate(sw * (1 if j % 2 else -1))
            R.round_rect(cr, -L * 0.07, 0, L * 0.14, L * 0.27, L * 0.05); col(c2 if j < 2 else c); cr.fill_preserve(); ink(lw * 1.2)
            cr.new_path(); ellipse(0, L * 0.26, L * 0.06, L * 0.015); col('#e9ecef'); cr.fill(); cr.restore()
        cr.save(); cr.scale(1, br); ellipse(0, 0, L * 0.36, L * 0.24); cr.restore(); col(c); cr.fill_preserve(); ink(lw * 1.5)
        cr.new_path(); cr.move_to(-L * 0.35, -L * 0.03); cr.curve_to(-L * 0.42, 0, -L * 0.42, L * 0.08, -L * 0.4, L * 0.12); cr.set_source_rgba(*R.INK, 1); cr.set_line_width(lw * 1.2); cr.stroke()
        cr.save(); cr.translate(L * 0.3, -L * 0.1)
        cr.new_path(); ellipse(0, 0, L * 0.17, L * 0.16); col(c); cr.fill_preserve(); ink(lw * 1.4)
        ta = -1.9 * tr   # trunk curls up when trumpeting
        cr.new_path(); cr.move_to(L * 0.12, L * 0.02)
        ex, ey = L * 0.2 + math.cos(ta + 1.5) * L * 0.0, L * 0.28 + ta * L * 0.17
        cr.curve_to(L * 0.22, L * 0.1, L * 0.2 + math.sin(tt * 2) * L * 0.02, L * 0.2 + ta * L * 0.05, ex + L * 0.04 * tr, ey)
        cr.set_source_rgba(*R.INK, 1); cr.set_line_width(L * 0.075); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke_preserve(); col(c); cr.set_line_width(L * 0.055); cr.stroke()
        flap = math.sin(tt * 3 + x) * 0.15
        cr.save(); cr.translate(-L * 0.06, -L * 0.02); cr.rotate(flap); cr.new_path(); ellipse(-L * 0.06, L * 0.02, L * 0.11, L * 0.14); col(c2); cr.fill_preserve(); ink(lw * 1.2); cr.restore()
        blink = 1 if (tt % 3.7) > 0.12 else 0.15
        cr.new_path(); ellipse(L * 0.07, -L * 0.04, L * 0.017, L * 0.02 * blink); col('#1b1712'); cr.fill()
        cr.new_path(); cr.move_to(L * 0.13, L * 0.05); cr.curve_to(L * 0.15, L * 0.1, L * 0.2, L * 0.1, L * 0.22, L * 0.08); cr.set_source_rgba(1, 1, 0.95, 1); cr.set_line_width(L * 0.022); cr.stroke()   # tusk
        if tr > 0.3:
            for q in range(3):
                ph = (tt * 1.6 + q / 3) % 1; cr.new_path(); cr.arc(ex + L * 0.04, ey, L * (0.05 + ph * 0.2), -0.9, 0.9); cr.set_source_rgba(*R.INK, (1 - ph) * tr); cr.set_line_width(lw); cr.stroke()
        cr.restore()

    elif k == 'altimeter':
        alt = R.clamp(kfv('alt', 0.0)); dg = R.clamp(kfv('danger', 0.0)); Rr = L * 0.5
        cr.translate(x, y)
        cr.new_path(); cr.arc(0, 0, Rr * 1.08, 0, 2 * math.pi); col('#343a40'); cr.fill_preserve(); ink(lw * 1.8)
        cr.new_path(); cr.arc(0, 0, Rr, 0, 2 * math.pi); col('#111827'); cr.fill()
        a0, a1 = math.radians(135), math.radians(405)
        if dg > 0.01:
            cr.new_path(); cr.arc(0, 0, Rr * 0.86, a0 + (a1 - a0) * 0.8, a1); cr.set_source_rgba(1, 0.2, 0.25, dg * (0.6 + 0.4 * math.sin(tt * 7))); cr.set_line_width(Rr * 0.1); cr.stroke()
        for j in range(41):
            a = a0 + (a1 - a0) * j / 40; r1 = Rr * (0.74 if j % 5 == 0 else 0.82)
            cr.new_path(); cr.move_to(math.cos(a) * r1, math.sin(a) * r1); cr.line_to(math.cos(a) * Rr * 0.9, math.sin(a) * Rr * 0.9); cr.set_source_rgba(1, 1, 1, 0.9); cr.set_line_width(lw * (1.4 if j % 5 == 0 else 0.7)); cr.stroke()
        a = a0 + (a1 - a0) * alt + math.sin(tt * 3) * 0.01
        cr.new_path(); cr.move_to(-math.cos(a) * Rr * 0.12, -math.sin(a) * Rr * 0.12); cr.line_to(math.cos(a) * Rr * 0.8, math.sin(a) * Rr * 0.8); cr.set_source_rgba(1, 0.75, 0.04, 1); cr.set_line_width(Rr * 0.06); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
        cr.new_path(); cr.arc(0, 0, Rr * 0.08, 0, 2 * math.pi); col('#e9ecef'); cr.fill()
        cr.new_path(); ellipse(-Rr * 0.35, -Rr * 0.45, Rr * 0.35, Rr * 0.16); cr.set_source_rgba(1, 1, 1, 0.08); cr.fill()

    elif k == 'pressbox':
        sq = R.clamp(kfv('squeeze', 0.0)); lk = R.clamp(kfv('leak', 0.0))
        cr.translate(x, y); w_, h_ = L, L * 0.42
        cr.rectangle(-W, -H, W * 3, H * 3); col('#0b2545'); cr.fill()
        rs = np.random.RandomState(9)
        for j in range(26):
            px, py = (rs.rand() * 2 - 1) * W * 0.6, (rs.rand() * 2 - 1) * H * 0.4
            cr.new_path(); cr.arc(px + math.sin(tt + j) * L * 0.02, py, L * 0.01, 0, 2 * math.pi); col('#8ecae6', 0.7); cr.fill()
        R.round_rect(cr, -w_ / 2, -h_ / 2, w_, h_, h_ * 0.5); col('#fff3e0'); cr.fill_preserve(); ink(lw * 2)
        for j in range(140):
            px, py = (rs.rand() * 2 - 1) * (w_ / 2 - L * 0.05), (rs.rand() * 2 - 1) * (h_ / 2 - L * 0.04)
            px += math.sin(tt * 5 + j) * L * 0.01; py += math.cos(tt * 4.4 + j * 1.7) * L * 0.01
            cr.new_path(); cr.arc(px, py, L * 0.008, 0, 2 * math.pi); col('#e85d04', 0.85); cr.fill()
        for j in range(10):   # outward pressure arrows all round the box
            a = j * 2 * math.pi / 10; ph = 0.5 + 0.5 * math.sin(tt * 4 + j)
            ex, ey = math.cos(a) * (w_ / 2 + L * 0.03), math.sin(a) * (h_ / 2 + L * 0.03)
            arrow(ex * 0.98, ey * 0.98, ex + math.cos(a) * L * (0.07 + 0.03 * ph) * (0.4 + sq), ey + math.sin(a) * L * (0.07 + 0.03 * ph) * (0.4 + sq), L * 0.014, '#ff4d6d', 0.5 + 0.5 * sq)

    elif k == 'draw':
        dur = it.get('dur', 0.45); u = R.clamp((t - t_in) / dur); g = 1 - (1 - u) ** 3
        c = it.get('color', '#ff4d6d'); w = it.get('width', 0.008) * W; kind = it.get('kind', 'arrow'); pts = it.get('pts', [[0.3, 0.5], [0.6, 0.5]])
        boil = lambda j: (math.sin(int(t * 12) * 1.7 + j * 2.3) * w * 0.25, math.cos(int(t * 12) * 1.3 + j * 1.9) * w * 0.25)   # line boil on twos
        cr.restore(); cr.save()   # annotations ignore the item's pop transform
        def stroke_path(path_pts):
            n = len(path_pts); m = max(2, int(n * g))
            cr.new_path(); cr.move_to(*path_pts[0])
            for j in range(1, m):
                bx, by = boil(j); cr.line_to(path_pts[j][0] + bx, path_pts[j][1] + by)
            cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_line_join(cairo.LINE_JOIN_ROUND)
            cr.set_source_rgba(*R.INK, 1); cr.set_line_width(w * 1.7); cr.stroke_preserve(); col(c); cr.set_line_width(w); cr.stroke()
            return path_pts[m - 1], path_pts[max(0, m - 3)]
        if kind == 'circle':
            cx, cy = pts[0][0] * W, pts[0][1] * H; rx, ry = pts[1][0] * W, pts[1][1] * H
            P = [(cx + math.cos(-2.2 + a * 2 * math.pi * 1.08 / 60) * rx * (1 + 0.04 * math.sin(a * 0.3)), cy + math.sin(-2.2 + a * 2 * math.pi * 1.08 / 60) * ry) for a in range(61)]
            stroke_path(P)
        elif kind == 'underline':
            x0, y0 = pts[0][0] * W, pts[0][1] * H; x1 = pts[1][0] * W
            stroke_path([(x0 + (x1 - x0) * j / 30, y0 + math.sin(j * 0.5) * w * 0.4) for j in range(31)])
        else:   # arrow / path: curved line from first to last point, head drawn at the end
            P0 = [(p[0] * W, p[1] * H) for p in pts]
            if len(P0) == 2:
                (x0, y0), (x1, y1) = P0; mx, my = (x0 + x1) / 2 - (y1 - y0) * it.get('bend', 0.2), (y0 + y1) / 2 + (x1 - x0) * it.get('bend', 0.2)
                P = [((1 - q) ** 2 * x0 + 2 * (1 - q) * q * mx + q * q * x1, (1 - q) ** 2 * y0 + 2 * (1 - q) * q * my + q * q * y1) for q in [j / 40 for j in range(41)]]
            else: P = P0
            end, prev = stroke_path(P)
            if kind == 'arrow' and g > 0.15:
                ang = math.atan2(end[1] - prev[1], end[0] - prev[0]); hl = w * 3.2 * min(1, (g - 0.15) / 0.3)
                cr.new_path(); cr.move_to(end[0] - math.cos(ang - 0.5) * hl, end[1] - math.sin(ang - 0.5) * hl); cr.line_to(*end); cr.line_to(end[0] - math.cos(ang + 0.5) * hl, end[1] - math.sin(ang + 0.5) * hl)
                cr.set_source_rgba(*R.INK, 1); cr.set_line_width(w * 1.7); cr.stroke_preserve(); col(c); cr.set_line_width(w); cr.stroke()
    cr.restore()
