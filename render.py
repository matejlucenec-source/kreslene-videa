#!/usr/bin/env python3
"""Render a punchy flat-cartoon explainer from scenes.json + the voiceover.

    python3 render.py <project> [--scenes scenes.json] [--out video.mp4] [--from 0 --to 10] [--still t1,t2 --sheet out.jpg]

Needs <project>/audio/vo.wav and vo.words.json (voice.py). Scene format: SCENES.md next to this file.
"""
import json, math, os, re, subprocess, sys, wave, hashlib, time
import numpy as np
import cairo

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, 'audio'))
EMOJI_DIR = os.path.join(HERE, 'assets', 'twemoji', 'assets', 'svg')
CACHE = os.path.join(HERE, 'assets', 'cache'); os.makedirs(CACHE, exist_ok=True)
FPS = 30
INK = (0.106, 0.09, 0.07)
FONT = 'Poppins'
ACCENTS = ['#ff4d6d', '#3a86ff', '#ffbe0b', '#8338ec', '#06d6a0', '#fb5607']

def arg(name, default=None):
    a = sys.argv
    return a[a.index(name) + 1] if name in a else default

def hexc(h, a=1.0):
    h = h.lstrip('#'); return (int(h[0:2], 16) / 255, int(h[2:4], 16) / 255, int(h[4:6], 16) / 255, a)
def mix(h, k, a=1.0):   # k > 1 lightens toward white, k < 1 darkens
    r, g, b, _ = hexc(h)
    if k >= 1: f = k - 1; return (r + (1 - r) * f, g + (1 - g) * f, b + (1 - b) * f, a)
    return (r * k, g * k, b * k, a)

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def smooth(u): u = clamp(u); return u * u * (3 - 2 * u)
def ease_out(u): u = clamp(u); return 1 - (1 - u) ** 3
def back_out(u, s=1.9):
    u = clamp(u); u -= 1; return u * u * ((s + 1) * u + s) + 1
def elastic(u):
    u = clamp(u)
    return 1 if u >= 1 else 1 - math.exp(-7 * u) * math.cos(u * 14)

# ---------------------------------------------------------------- timing
class Timing:
    def __init__(self, words, end):
        self.words, self.end = words, end
        self.sent_start = {}
        for w in words: self.sent_start.setdefault(w['sent'], w['s'])
    def norm(self, w): return re.sub(r"[^\w']", '', w.lower())
    def word(self, text, after=0.0):
        k = self.norm(text)
        for w in self.words:
            if w['s'] >= after - 0.01 and self.norm(w['w']) == k: return w['s']
        for w in self.words:
            if w['s'] >= after - 0.01 and self.norm(w['w']).startswith(k): return w['s']
        raise SystemExit(f'word not found after {after:.2f}s: {text!r}')
    def resolve(self, at, base=0.0):
        if at is None: return base
        if isinstance(at, (int, float)): return base + at
        if isinstance(at, str): return self.word(at, base)
        after = self.sent_start[at['sent']] if 'sent' in at else base
        t = self.word(at['word'], after) if 'word' in at else after
        return t + at.get('plus', 0)

# ---------------------------------------------------------------- primitives
def ink_stroke(cr, w, a=1.0):
    cr.set_source_rgba(*INK, a); cr.set_line_width(w); cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()

def round_rect(cr, x, y, w, h, r):
    r = max(0.1, min(r, w / 2, h / 2))
    cr.new_sub_path(); cr.arc(x + w - r, y + r, r, -math.pi / 2, 0); cr.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    cr.arc(x + r, y + h - r, r, math.pi / 2, math.pi); cr.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); cr.close_path()

def set_font(cr, size, bold=True):
    cr.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL); cr.set_font_size(size)

def wrap(cr, text, maxw):
    out = []
    for para in text.split('\n'):
        line = ''
        for w in para.split():
            test = (line + ' ' + w).strip()
            if cr.text_extents(test).x_advance > maxw and line: out.append(line); line = w
            else: line = test
        out.append(line)
    return out

def draw_text(cr, text, cx, cy, size, color='#1b1712', maxw=None, box=None, outline=None, align='center', shadow=True):
    set_font(cr, size); lines = wrap(cr, text, maxw or 1e9); lh = size * 1.16
    widths = [cr.text_extents(l).x_advance for l in lines]; tw = max(widths) if widths else 0; th = lh * len(lines)
    if box:
        pad = size * 0.5
        if shadow: round_rect(cr, cx - tw / 2 - pad + size * 0.12, cy - th / 2 - pad * 0.65 + size * 0.16, tw + 2 * pad, th + pad * 1.3, size * 0.4); cr.set_source_rgba(0, 0, 0, 0.22); cr.fill()
        round_rect(cr, cx - tw / 2 - pad, cy - th / 2 - pad * 0.65, tw + 2 * pad, th + pad * 1.3, size * 0.4)
        cr.set_source_rgba(*hexc(box)); cr.fill_preserve(); ink_stroke(cr, size * 0.1)
    for i, l in enumerate(lines):
        x = cx - widths[i] / 2 if align == 'center' else cx
        y = cy - th / 2 + lh * (i + 0.8)
        if outline:
            if shadow: cr.move_to(x + size * 0.06, y + size * 0.1); cr.text_path(l); cr.set_source_rgba(*INK, 1); cr.set_line_width(size * 0.2); cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.stroke_preserve(); cr.fill()
            cr.move_to(x, y); cr.text_path(l); cr.set_source_rgba(*hexc(outline)); cr.set_line_width(size * 0.2); cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.stroke_preserve()
        else: cr.move_to(x, y); cr.text_path(l)
        cr.set_source_rgba(*hexc(color)); cr.fill()
    return tw, th

# stickers: any PNG or emoji gets a white die-cut border, a thin ink edge and a drop shadow
_stk = {}
def sticker(surf, key, border):
    if key in _stk: return _stk[key]
    w, h = surf.get_width(), surf.get_height(); b = max(2, int(border)); off = int(b * 1.1); pad = b * 2 + off
    out = cairo.ImageSurface(cairo.FORMAT_ARGB32, w + 2 * pad, h + 2 * pad); cr = cairo.Context(out)
    ring = lambda r, col: [cr.set_source_rgba(*col) or cr.mask_surface(surf, pad + math.cos(a) * r, pad + math.sin(a) * r) for a in np.linspace(0, 2 * math.pi, 24, endpoint=False)]
    cr.set_source_rgba(0, 0, 0, 0.18)
    for a in np.linspace(0, 2 * math.pi, 12, endpoint=False): cr.mask_surface(surf, pad + off * 0.6 + math.cos(a) * b, pad + off + math.sin(a) * b)
    ring(b + 2.5, (*INK, 1)); ring(b, (1, 1, 1, 1))
    cr.set_source_surface(surf, pad, pad); cr.paint()
    _stk[key] = (out, pad); return _stk[key]

_emoji = {}
def emoji_surface(e, px):
    px = int(max(32, min(1600, px)))
    key = (e, px)
    if key in _emoji: return _emoji[key]
    cps = [f'{ord(c):x}' for c in e]
    names = ['-'.join(cps), '-'.join(c for c in cps if c != 'fe0f')]
    path = next((os.path.join(EMOJI_DIR, n + '.svg') for n in names if os.path.exists(os.path.join(EMOJI_DIR, n + '.svg'))), None)
    if not path: raise SystemExit(f'no twemoji for {e!r} ({names[0]})')
    png = os.path.join(CACHE, f'{names[1]}_{px}.png')
    if not os.path.exists(png):
        import cairosvg; cairosvg.svg2png(url=path, write_to=png, output_width=px, output_height=px)
    s = cairo.ImageSurface.create_from_png(png); _emoji[key] = s; return s

_imgs = {}
def image_surface(path, maxpx=1400):
    if path not in _imgs:
        png = os.path.join(CACHE, hashlib.md5(path.encode()).hexdigest() + '.png')
        if not os.path.exists(png): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', path, '-vf', f"scale='min({maxpx},iw)':-1", png], check=True)
        _imgs[path] = cairo.ImageSurface.create_from_png(png)
    return _imgs[path]

def blit_center(cr, surf, x, y, size, rot=0.0, key=None, border_frac=0.045):
    """draw `surf` centred at x, y with width `size`, as a sticker"""
    sc = size / surf.get_width()
    if key is not None:
        st, pad = sticker(surf, key, surf.get_width() * border_frac); surf = st
    else: pad = 0
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(sc, sc)
    cr.set_source_surface(surf, -surf.get_width() / 2, -surf.get_height() / 2); cr.paint(); cr.restore()

# ---------------------------------------------------------------- the mascot
EXPR = {'happy': (0.0, 'smile', 1.0), 'talk': (0.0, 'smile', 1.0), 'wow': (-0.25, 'o', 1.35), 'sad': (0.3, 'frown', 0.9),
        'think': (0.15, 'side', 0.9), 'angry': (-0.45, 'flat', 0.9), 'smug': (0.1, 'smirk', 0.75), 'flat': (0.0, 'flat', 0.85),
        'grin': (0.0, 'grin', 1.0), 'cool': (0.0, 'smirk', 1.0)}
POSES = {'down': [(-0.55, 1.15), (0.55, 1.15)], 'wave': [(-0.55, 1.15), (0.85, -0.45)], 'point': [(-0.55, 1.15), (1.35, 0.2)],
         'pointL': [(-1.35, 0.2), (0.55, 1.15)], 'up': [(-0.95, -0.6), (0.95, -0.6)], 'hips': [(-0.75, 0.75), (0.75, 0.75)],
         'think': [(-0.55, 1.15), (0.25, -0.15)], 'shrug': [(-0.95, 0.25), (0.95, 0.25)], 'present': [(-0.55, 1.15), (1.25, 0.55)],
         'cheer': [(-0.8, -0.75), (0.8, -0.75)]}
def draw_mascot(cr, x, y, R, spec, t, mouth_open, expr='happy', pose='down', look=0.0, seed=0, pop=0.0):
    shirt, hair, skin = spec.get('shirt', '#ff4d6d'), spec.get('hair', '#2b1a12'), spec.get('skin', '#fff6e8')
    lw = R * 0.095
    hop = abs(math.sin(t * 5.5 + seed)) * R * 0.05 * (1 if mouth_open > 0.1 else 0.35)
    sq = 1 + 0.06 * pop * math.sin(pop * 9)   # squash on expression change
    # ground shadow
    cr.save(); cr.translate(x, y + R * 3.55); cr.scale(R * 1.1 * (1 - hop / R), R * 0.18); cr.arc(0, 0, 1, 0, 2 * math.pi); cr.restore(); cr.set_source_rgba(0, 0, 0, 0.18); cr.fill()
    y -= hop
    cr.save(); cr.translate(x, y + R * 3.4); cr.scale(1 / sq, sq); cr.translate(-x, -(y + R * 3.4))
    hip = (x, y + R * 2.35)
    for s in (-1, 1):
        cr.move_to(hip[0] + s * R * 0.22, hip[1] - R * 0.1); cr.line_to(hip[0] + s * R * 0.3, hip[1] + R * 1.0); ink_stroke(cr, R * 0.19)
        cr.save(); cr.translate(hip[0] + s * R * 0.42, hip[1] + R * 1.05); cr.scale(R * 0.2, R * 0.12); cr.arc(0, 0, 1, 0, 2 * math.pi); cr.restore(); cr.set_source_rgba(*INK, 1); cr.fill()
    sh = (x, y + R * 1.25); wv = math.sin(t * 9) * 0.25
    for (s, (hx, hy)) in zip((-1, 1), POSES.get(pose, POSES['down'])):
        if pose in ('wave',) and s == 1: hx += wv
        if pose == 'cheer': hy += math.sin(t * 10 + s) * 0.12
        sx, sy = sh[0] + s * R * 0.5, sh[1]; ex, ey = x + hx * R, y + R * 1.25 + hy * R
        mx, my = (sx + ex) / 2 + s * R * 0.12, (sy + ey) / 2 + R * 0.08
        cr.move_to(sx, sy); cr.curve_to(mx, my, mx, my, ex, ey); ink_stroke(cr, R * 0.19)
        cr.arc(ex, ey, R * 0.16, 0, 2 * math.pi); cr.set_source_rgba(*INK, 1); cr.fill()
    round_rect(cr, x - R * 0.66, y + R * 0.75, R * 1.32, R * 1.72, R * 0.55)
    cr.set_source_rgba(*hexc(shirt)); cr.fill_preserve(); ink_stroke(cr, lw * 1.3)
    round_rect(cr, x - R * 0.5, y + R * 0.95, R * 0.25, R * 1.2, R * 0.12); cr.set_source_rgba(1, 1, 1, 0.22); cr.fill()   # sheen
    cr.move_to(x - R * 0.22, y + R * 0.85); cr.line_to(x, y + R * 1.12); cr.line_to(x + R * 0.22, y + R * 0.85); ink_stroke(cr, lw * 0.8)
    cr.save(); cr.translate(x, y); cr.scale(1.0, 0.95)
    cr.arc(0, 0, R, 0, 2 * math.pi); cr.set_source_rgba(*hexc(skin)); cr.fill_preserve(); ink_stroke(cr, lw * 1.3)
    if spec.get('style', 'cap') != 'bald':
        cr.arc(0, 0, R, math.pi * 1.06, math.pi * 1.94); cr.curve_to(R * 0.62, -R * 0.5, -R * 0.15, -R * 0.3, -R * 0.99, -R * 0.2)
        cr.close_path(); cr.set_source_rgba(*hexc(hair)); cr.fill_preserve(); ink_stroke(cr, lw * 1.1)
        cr.arc(-R * 0.35, -R * 0.72, R * 0.12, 0, 2 * math.pi); cr.set_source_rgba(1, 1, 1, 0.25); cr.fill()
    cr.restore()
    b, mouth, es = EXPR.get(expr, EXPR['happy'])
    lx = look * R * 0.18
    for s in (-1, 1):   # blush
        cr.save(); cr.translate(x + s * R * 0.58, y + R * 0.3); cr.scale(R * 0.17, R * 0.09); cr.arc(0, 0, 1, 0, 2 * math.pi); cr.restore(); cr.set_source_rgba(1, 0.42, 0.5, 0.45); cr.fill()
    blink = (t * 1.0 + seed * 0.37) % 3.7 < 0.12
    for s in (-1, 1):
        ex, ey = x + s * R * 0.32 + lx, y - R * 0.02
        if blink: cr.move_to(ex - R * 0.11, ey); cr.line_to(ex + R * 0.11, ey); ink_stroke(cr, lw)
        elif expr == 'wow':
            cr.arc(ex, ey, R * 0.18, 0, 2 * math.pi); cr.set_source_rgba(1, 1, 1, 1); cr.fill_preserve(); ink_stroke(cr, lw * 0.8)
            cr.arc(ex, ey, R * 0.07, 0, 2 * math.pi); cr.set_source_rgba(*INK, 1); cr.fill()
        else:
            cr.save(); cr.translate(ex, ey); cr.scale(0.1 * es * R, 0.14 * es * R); cr.arc(0, 0, 1, 0, 2 * math.pi); cr.restore(); cr.set_source_rgba(*INK, 1); cr.fill()
            cr.arc(ex + R * 0.03, ey - R * 0.05, R * 0.035, 0, 2 * math.pi); cr.set_source_rgba(1, 1, 1, 1); cr.fill()   # eye shine
            if expr in ('smug', 'flat', 'cool'): cr.rectangle(ex - R * 0.14, ey - R * 0.17, R * 0.28, R * 0.13); cr.set_source_rgba(*hexc(skin)); cr.fill(); cr.move_to(ex - R * 0.14, ey - R * 0.04); cr.line_to(ex + R * 0.14, ey - R * 0.04); ink_stroke(cr, lw)
        by = ey - R * 0.32; cr.move_to(ex - R * 0.15, by + s * b * R * 0.12); cr.line_to(ex + R * 0.15, by - s * b * R * 0.12); ink_stroke(cr, lw * 1.4)
    if expr == 'cool':   # sunglasses
        for s in (-1, 1): round_rect(cr, x + s * R * 0.32 - R * 0.2, y - R * 0.15, R * 0.4, R * 0.25, R * 0.08); cr.set_source_rgba(*INK, 1); cr.fill()
        cr.move_to(x - R * 0.12, y - R * 0.06); cr.line_to(x + R * 0.12, y - R * 0.06); ink_stroke(cr, lw)
    my = y + R * 0.42
    if mouth_open > 0.05:
        cr.save(); cr.translate(x + lx * 0.5, my); cr.scale(R * 0.24, R * (0.07 + 0.22 * mouth_open)); cr.arc(0, 0, 1, 0, 2 * math.pi); cr.restore()
        cr.set_source_rgba(0.42, 0.08, 0.12, 1); cr.fill_preserve(); ink_stroke(cr, lw)
        cr.save(); cr.translate(x + lx * 0.5, my + R * (0.04 + 0.12 * mouth_open)); cr.scale(R * 0.13, R * 0.06 * mouth_open + 0.01); cr.arc(0, 0, 1, math.pi, 2 * math.pi); cr.restore(); cr.set_source_rgba(1, 0.45, 0.5, 1); cr.fill()
    elif mouth == 'smile': cr.arc(x + lx * 0.5, my - R * 0.12, R * 0.23, 0.2 * math.pi, 0.8 * math.pi); ink_stroke(cr, lw * 1.2)
    elif mouth == 'grin':
        cr.arc(x, my - R * 0.06, R * 0.25, 0, math.pi); cr.close_path(); cr.set_source_rgba(1, 1, 1, 1); cr.fill_preserve(); ink_stroke(cr, lw)
    elif mouth == 'frown': cr.arc(x + lx * 0.5, my + R * 0.16, R * 0.2, 1.2 * math.pi, 1.8 * math.pi); ink_stroke(cr, lw * 1.2)
    elif mouth == 'o': cr.arc(x + lx * 0.5, my, R * 0.11, 0, 2 * math.pi); cr.set_source_rgba(0.42, 0.08, 0.12, 1); cr.fill_preserve(); ink_stroke(cr, lw)
    elif mouth == 'side': cr.move_to(x + R * 0.02, my); cr.line_to(x + R * 0.24, my - R * 0.05); ink_stroke(cr, lw * 1.2)
    elif mouth == 'smirk': cr.move_to(x - R * 0.15, my); cr.curve_to(x, my + R * 0.05, x + R * 0.15, my, x + R * 0.24, my - R * 0.1); ink_stroke(cr, lw * 1.2)
    else: cr.move_to(x - R * 0.18, my); cr.line_to(x + R * 0.18, my); ink_stroke(cr, lw * 1.2)
    if expr in ('wow', 'sad'):
        cr.move_to(x + R * 0.85, y - R * 0.55); cr.curve_to(x + R * 0.95, y - R * 0.35, x + R * 0.98, y - R * 0.25, x + R * 0.85, y - R * 0.22)
        cr.curve_to(x + R * 0.72, y - R * 0.25, x + R * 0.75, y - R * 0.35, x + R * 0.85, y - R * 0.55); cr.set_source_rgba(0.45, 0.75, 1, 1); cr.fill_preserve(); ink_stroke(cr, lw * 0.6)
    cr.restore()

# ---------------------------------------------------------------- items
def float_off(t, x, amt):
    return math.sin(t * 1.7 + x * 9.1) * amt, math.sin(t * 1.3 + x * 5.3) * 0.03

def draw_item(cr, it, t, ctx):
    W, H = ctx['W'], ctx['H']
    t_in, t_out = it['_in'], it['_out']
    u = (t - t_in) / 0.38
    if u < 0 or t >= t_out + 0.25: return
    anim = it.get('anim', 'pop')
    pop = back_out(u, 2.4) if anim == 'pop' else elastic(u) if anim == 'bounce' else smooth(u)
    leave = smooth((t - t_out) / 0.25) if t > t_out else 0.0
    x, y = it.get('x', 0.5) * W, it.get('y', 0.5) * H
    s = it.get('s', 0.2) * W
    k = it['type']
    fl = it.get('float', k in ('emoji', 'img', 'text', 'counter', 'sticker'))
    dy, drot = float_off(t, it.get('x', 0.5) + it.get('y', 0.5), H * 0.006) if fl else (0, 0)
    y += dy
    cr.save()
    sc = max(0.001, pop * (1 - leave))
    if anim in ('pop', 'bounce'): cr.translate(x, y); cr.rotate((1 - min(1, pop)) * 0.35 + drot * 0.5); cr.scale(sc, sc); cr.translate(-x, -y)
    elif anim == 'slide': cr.translate((1 - ease_out(u)) * W * 0.7 * (1 if it.get('from', 'right') == 'right' else -1), 0)
    elif anim == 'drop': cr.translate(0, -(1 - back_out(u, 1.3)) * H * 0.6)
    elif anim == 'fade': pass
    if k == 'emoji' and it.get('_reveal') and t < it['_reveal']:   # a guessing-game silhouette
        surf = emoji_surface(it['e'], s * 1.0); sc2 = s / surf.get_width()
        cr.translate(x, y); cr.rotate(math.sin(t * 3) * 0.04); cr.scale(sc2, sc2)
        cr.set_source_rgba(*hexc(it.get('shadow_color', '#1d2350'))); cr.mask_surface(surf, -surf.get_width() / 2, -surf.get_height() / 2)
    elif k == 'emoji':
        if it.get('_reveal'):
            b = 1 + 0.35 * math.exp(-(t - it['_reveal']) * 6) * math.cos((t - it['_reveal']) * 18); cr.translate(x, y); cr.scale(b, b); cr.translate(-x, -y)
        surf = emoji_surface(it['e'], s * 1.0)
        blit_center(cr, surf, x, y, s, math.radians(it.get('rot', 0)), key=('e', it['e'], int(s)) if it.get('sticker', True) else None, border_frac=0.07)
    elif k == 'img':
        surf = image_surface(it['path'])
        blit_center(cr, surf, x, y, s, math.radians(it.get('rot', 0)), key=('i', it['path'], int(s)) if it.get('sticker', True) else None, border_frac=0.03)
    elif k == 'text':
        draw_text(cr, it['text'], x, y, it.get('size', 0.06) * W, it.get('color', '#1b1712'), maxw=it.get('maxw', 0.86) * W, box=it.get('box'), outline=it.get('outline'))
    elif k == 'punch':   # a word slammed onto the screen
        g = clamp((t - t_in) / 0.16); scl = 2.8 - 1.8 * ease_out(g) + (0.08 * math.sin((t - t_in - 0.16) * 30) * math.exp(-(t - t_in) * 8) if g >= 1 else 0)
        cr.translate(x, y); cr.rotate(math.radians(it.get('rot', -5))); cr.scale(scl / max(0.001, sc), scl / max(0.001, sc)); cr.translate(-x, -y)
        bx_ = it.get('box', ctx['accent'](it)); draw_text(cr, it['text'], x, y, it.get('size', 0.11) * W, it.get('color', '#1b1712' if str(bx_).lower() in ('#ffffff', '#fff', '#ffbe0b', '#ffd166') else '#ffffff'), maxw=0.9 * W, box=it.get('box', ctx['accent'](it)), outline=None if it.get('box', 1) else '#1b1712')
    elif k == 'list':
        size = it.get('size', 0.05) * W; gap = size * it.get('gap', 2.0)
        for i, line in enumerate(it['items']):
            ti = it['_times'][i]
            if t < ti: continue
            v = max(0.001, back_out((t - ti) / 0.3, 2.2)); yy = y + i * gap; xx = x + (1 - ease_out((t - ti) / 0.3)) * -W * 0.3
            cr.save(); cr.translate(xx, yy)
            tw = cr.text_extents(line).x_advance if False else None
            set_font(cr, size); tw = cr.text_extents(line).x_advance
            round_rect(cr, -size * 0.4 + size * 0.1, -size * 0.85 + size * 0.14, tw + size * 2.4, size * 1.7, size * 0.5); cr.set_source_rgba(0, 0, 0, 0.18); cr.fill()
            round_rect(cr, -size * 0.4, -size * 0.85, tw + size * 2.4, size * 1.7, size * 0.5); cr.set_source_rgba(1, 1, 1, 1); cr.fill_preserve(); ink_stroke(cr, size * 0.09)
            cr.arc(size * 0.5, 0, size * 0.5, 0, 2 * math.pi); cr.set_source_rgba(*hexc(ACCENTS[i % len(ACCENTS)])); cr.fill_preserve(); ink_stroke(cr, size * 0.08)
            if it.get('bullet'): es = emoji_surface(it['bullet'], size); blit_center(cr, es, size * 0.5, 0, size * 0.75)
            else: draw_text(cr, str(i + 1), size * 0.5, 0, size * 0.62, '#ffffff', shadow=False)
            draw_text(cr, line, size * 1.4, 0, size, it.get('color', '#1b1712'), align='left', shadow=False)
            cr.restore()
    elif k == 'arrow':
        (x0, y0), (x1, y1) = [(p[0] * W, p[1] * H) for p in (it['from'], it['to'])]
        g = ease_out((t - t_in) / 0.4); xe, ye = x0 + (x1 - x0) * g, y0 + (y1 - y0) * g
        bend = it.get('bend', 0.15); mx, my = (x0 + xe) / 2 - (ye - y0) * bend, (y0 + ye) / 2 + (xe - x0) * bend
        lw = it.get('w', 0.014) * W; col = hexc(it.get('color', '#1b1712'))
        for pas in (0, 1):
            cr.move_to(x0, y0); cr.curve_to(mx, my, mx, my, xe, ye)
            cr.set_source_rgba(*(INK + (1,)) if pas == 0 else col); cr.set_line_width(lw * (1.6 if pas == 0 else 1)); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
            a = math.atan2(ye - my, xe - mx); hl = lw * 3.4 * (1.15 if pas == 0 else 1)
            cr.move_to(xe + math.cos(a) * lw * 0.6 * (1 - pas), ye + math.sin(a) * lw * 0.6 * (1 - pas)); cr.line_to(xe - hl * math.cos(a - 0.55), ye - hl * math.sin(a - 0.55)); cr.line_to(xe - hl * math.cos(a + 0.55), ye - hl * math.sin(a + 0.55)); cr.close_path(); cr.fill()
    elif k == 'counter':
        g = ease_out((t - t_in) / it.get('dur', 1.2)); v = it.get('from', 0) + (it['to'] - it.get('from', 0)) * g
        dec = it.get('decimals', 0); num = f'{v:,.{dec}f}'.replace(',', it.get('sep', ' '))
        bump = 1 + 0.12 * math.exp(-max(0, t - t_in - it.get('dur', 1.2)) * 10) * (g >= 1)
        cr.translate(x, y); cr.scale(bump, bump); cr.translate(-x, -y)
        draw_text(cr, it.get('prefix', '') + num + it.get('suffix', ''), x, y, it.get('size', 0.12) * W, it.get('color', '#ffffff'), box=it.get('box'), outline=it.get('outline', '#1b1712' if not it.get('box') else None))
    elif k == 'bars':
        bw, bh = it.get('w', 0.7) * W, it.get('h', 0.3) * H; vals = it['values']; n = len(vals); mx = max(vals) or 1
        cols = it.get('colors', ACCENTS); slot = bw / n; x0 = x - bw / 2
        round_rect(cr, x0 - slot * 0.25, y - bh - W * 0.09, bw + slot * 0.5, bh + W * 0.17, W * 0.03); cr.set_source_rgba(1, 1, 1, 0.85); cr.fill_preserve(); ink_stroke(cr, W * 0.006)
        cr.move_to(x0 - slot * 0.1, y); cr.line_to(x0 + bw + slot * 0.1, y); ink_stroke(cr, W * 0.006)
        for i, v in enumerate(vals):
            g = elastic((t - t_in - i * 0.18) / 0.9); hh = bh * v / mx * max(0, g)
            round_rect(cr, x0 + slot * (i + 0.15), y - hh, slot * 0.7, max(1, hh), min(slot * 0.14, max(1, hh) / 2))
            cr.set_source_rgba(*hexc(cols[i % len(cols)])); cr.fill_preserve(); ink_stroke(cr, W * 0.006)
            if hh > 4: round_rect(cr, x0 + slot * (i + 0.22), y - hh + W * 0.01, slot * 0.12, max(1, hh - W * 0.03), slot * 0.06); cr.set_source_rgba(1, 1, 1, 0.3); cr.fill()
            if g > 0.5:
                draw_text(cr, it.get('labels', [''] * n)[i], x0 + slot * (i + 0.5), y + W * 0.04, W * 0.034, shadow=False)
                draw_text(cr, it.get('fmt', '{}').format(v), x0 + slot * (i + 0.5), y - hh - W * 0.035, W * 0.045, shadow=False)
    elif k == 'mascot':
        R = s * 0.5
        spec = {**ctx['mascots'].get(it.get('who', 'host'), {}), **it.get('spec', {})}
        sents = it.get('talk_sents'); speaking = it.get('talk', True) and (sents is None or ctx['cur_sent'](t) in sents)
        mo = ctx['mouth'](t) if speaking else 0.0
        expr, ep = it.get('expr', 'happy'), 0.0
        if isinstance(expr, list):
            past = [(tt, e) for (tt, e) in it['_exprs'] if tt <= t]; expr = past[-1][1] if past else it['_exprs'][0][1]
            if past: ep = clamp(1 - (t - past[-1][0]) / 0.35)
        pose = it.get('pose', 'down')
        if isinstance(pose, list):
            past = [(tt, p) for (tt, p) in it['_poses'] if tt <= t]; pose = past[-1][1] if past else it['_poses'][0][1]
        if it.get('flip'): cr.translate(x, 0); cr.scale(-1, 1); cr.translate(-x, 0)
        draw_mascot(cr, x, y - R * 3.55, R, spec, t, mo, expr, pose, it.get('look', 0.0), seed=sum(map(ord, it.get('who', 'host'))) % 7, pop=ep)
    elif k == 'confetti':
        d = t - t_in; rs = np.random.RandomState(int(t_in * 100) % 9999)
        if d < 3.0:
            for i in range(90):
                px, sp, rot, col, sz = rs.rand() * W, 0.5 + rs.rand(), rs.rand() * 6, ACCENTS[i % len(ACCENTS)], W * (0.006 + rs.rand() * 0.01)
                yy = -H * 0.05 + d * sp * H * 0.55 + d * d * H * 0.06; xx = px + math.sin(d * 4 + i) * W * 0.02
                cr.save(); cr.translate(xx, yy); cr.rotate(rot + d * 6 * sp); cr.rectangle(-sz, -sz * 0.5, sz * 2, sz); cr.set_source_rgba(*hexc(col, max(0, 1 - d / 3))); cr.fill(); cr.restore()
    elif k == 'shape':
        kind = it.get('shape', 'circle'); w2, h2 = it.get('w', 0.2) * W, it.get('h', 0.2) * W
        if kind == 'circle': cr.arc(x, y, w2 / 2, 0, 2 * math.pi)
        else: round_rect(cr, x - w2 / 2, y - h2 / 2, w2, h2, it.get('r', 0.03) * W)
        cr.set_source_rgba(*hexc(it.get('color', '#ffffff'))); cr.fill_preserve(); ink_stroke(cr, W * 0.006)
    elif k == 'burst':   # a starburst badge behind a short text
        r0 = s * 0.5; n = 14; cr.translate(x, y); cr.rotate(t * 0.6)
        for i in range(2 * n): a = i * math.pi / n; rr = r0 if i % 2 == 0 else r0 * 0.78; (cr.move_to if i == 0 else cr.line_to)(math.cos(a) * rr, math.sin(a) * rr)
        cr.close_path(); cr.set_source_rgba(*hexc(it.get('color', '#ffbe0b'))); cr.fill_preserve(); ink_stroke(cr, W * 0.007)
        cr.rotate(-t * 0.6); cr.translate(-x, -y)
        draw_text(cr, it.get('text', ''), x, y, it.get('size', 0.06) * W, it.get('text_color', '#1b1712'), maxw=s * 0.8, shadow=False)
    cr.restore()

# ---------------------------------------------------------------- background
def draw_bg(cr, sc, W, H, t):
    bg = sc.get('bg', '#ffd166')
    g = cairo.LinearGradient(0, 0, W * 0.3, H); g.add_color_stop_rgba(0, *mix(bg, 1.18)); g.add_color_stop_rgba(1, *mix(bg, 0.86))
    cr.set_source(g); cr.paint()
    pat = sc.get('pattern', 'dots'); d = mix(bg, 0.9, 0.55)
    if pat == 'rays':
        cr.save(); cr.translate(W / 2, H * 0.42); cr.rotate(t * 0.12)
        for i in range(18): cr.move_to(0, 0); cr.arc(0, 0, H * 1.3, i * math.pi / 9, i * math.pi / 9 + math.pi / 18); cr.close_path()
        cr.set_source_rgba(*mix(bg, 1.12, 0.5)); cr.fill(); cr.restore()
    elif pat == 'dots':
        step = W * 0.055; off = (t * W * 0.015) % step; cr.set_source_rgba(*d)
        for j, yy in enumerate(np.arange(-step, H + step, step)):
            for xx in np.arange(-step, W + step, step): cr.arc(xx + off + (step / 2 if j % 2 else 0), yy - off, W * 0.005, 0, 2 * math.pi); cr.fill()
    elif pat == 'grid':
        step = W * 0.08; off = (t * W * 0.02) % step; cr.set_source_rgba(*d); cr.set_line_width(W * 0.002)
        for xx in np.arange(-step, W + step, step): cr.move_to(xx + off, 0); cr.line_to(xx + off, H)
        for yy in np.arange(-step, H + step, step): cr.move_to(0, yy + off); cr.line_to(W, yy + off)
        cr.stroke()
    elif pat == 'stripes':
        cr.save(); cr.translate((t * W * 0.03) % (W * 0.12), 0); cr.set_source_rgba(*mix(bg, 1.08, 0.6))
        for i in range(-20, 30): cr.move_to(i * W * 0.12, 0); cr.line_to(i * W * 0.12 + W * 0.06, 0); cr.line_to(i * W * 0.12 + W * 0.06 - H * 0.5, H); cr.line_to(i * W * 0.12 - H * 0.5, H); cr.close_path()
        cr.fill(); cr.restore()
    # soft floating blobs and twinkles for depth
    rs = np.random.RandomState(sc.get('_i', 0) * 7 + 3)
    for i in range(6):
        bx, by, br, sp = rs.rand() * W, rs.rand() * H, (0.12 + rs.rand() * 0.2) * W, 0.2 + rs.rand() * 0.3
        cr.arc(bx + math.sin(t * sp + i) * W * 0.05, by + math.cos(t * sp * 0.8 + i) * H * 0.03, br, 0, 2 * math.pi); cr.set_source_rgba(*mix(bg, 1.25, 0.22)); cr.fill()
    if sc.get('sparkles', True):
        for i in range(10):
            sx, sy = rs.rand() * W, rs.rand() * H * 0.8; tw = max(0, math.sin(t * 2.5 + i * 1.7)); r = W * 0.012 * tw
            if r < 1: continue
            cr.move_to(sx, sy - r * 2); cr.curve_to(sx, sy, sx, sy, sx + r * 2, sy); cr.curve_to(sx, sy, sx, sy, sx, sy + r * 2); cr.curve_to(sx, sy, sx, sy, sx - r * 2, sy); cr.curve_to(sx, sy, sx, sy, sx, sy - r * 2)
            cr.set_source_rgba(1, 1, 1, 0.85); cr.fill()
    if sc.get('floor'):
        fy = sc.get('floor_y', 0.86) * H
        cr.rectangle(0, fy, W, H - fy); cr.set_source_rgba(*mix(sc.get('floor_color', bg), 0.82)); cr.fill()
        cr.move_to(0, fy); cr.line_to(W, fy); ink_stroke(cr, W * 0.005)
    # vignette
    rg = cairo.RadialGradient(W / 2, H * 0.45, min(W, H) * 0.3, W / 2, H * 0.45, max(W, H) * 0.75)
    rg.add_color_stop_rgba(0, 0, 0, 0, 0); rg.add_color_stop_rgba(1, 0, 0, 0, 0.22); cr.set_source(rg); cr.paint()

# ---------------------------------------------------------------- captions
def caption_chunks(words, max_words=3, max_chars=18):
    chunks, cur = [], []
    for w in words:
        if cur and (len(cur) >= max_words or len(' '.join(x['w'] for x in cur + [w])) > max_chars or w['sent'] != cur[-1]['sent']):
            chunks.append(cur); cur = []
        cur.append(w)
        if re.search(r'[.!?,:;]$', w['w']): chunks.append(cur); cur = []
    if cur: chunks.append(cur)
    return chunks

def draw_caption(cr, chunks, t, W, H, y_frac, hl='#ffbe0b'):
    cur = None
    for i, c in enumerate(chunks):
        end = chunks[i + 1][0]['s'] if i + 1 < len(chunks) else c[-1]['e'] + 0.5
        end = min(end, c[-1]['e'] + 0.6)
        if c[0]['s'] - 0.05 <= t < end: cur = c; break
    if not cur: return
    short = W < H; size = W * (0.082 if short else 0.046)
    set_font(cr, size)
    parts = [re.sub(r'[,.;:]$', '', w['w']) for w in cur]
    if short: parts = [p.upper() for p in parts]
    space = size * 0.36; widths = [cr.text_extents(p).x_advance for p in parts]; total = sum(widths) + space * (len(parts) - 1)
    x = W / 2 - total / 2; y = y_frac * H
    pop = max(0.001, back_out((t - cur[0]['s']) / 0.16, 2.5))
    cr.save(); cr.translate(W / 2, y); cr.scale(pop, pop); cr.rotate(math.radians(-1.5)); cr.translate(-W / 2, -y)
    for w, p, wd in zip(cur, parts, widths):
        active = w['s'] - 0.03 <= t < w['e'] + 0.08
        bump = 1 + 0.12 * math.exp(-max(0, t - w['s']) * 12) if active else 1
        cr.save(); cx = x + wd / 2; cr.translate(cx, y - size * 0.35); cr.scale(bump, bump); cr.translate(-cx, -(y - size * 0.35))
        if active:
            round_rect(cr, x - size * 0.22 + size * 0.08, y - size * 0.95 + size * 0.12, wd + size * 0.44, size * 1.25, size * 0.22); cr.set_source_rgba(0, 0, 0, 0.3); cr.fill()
            round_rect(cr, x - size * 0.22, y - size * 0.95, wd + size * 0.44, size * 1.25, size * 0.22); cr.set_source_rgba(*hexc(hl)); cr.fill_preserve(); ink_stroke(cr, size * 0.09)
            cr.move_to(x, y); cr.text_path(p); cr.set_source_rgba(*INK, 1); cr.fill()
        else:
            cr.move_to(x + size * 0.05, y + size * 0.09); cr.text_path(p); cr.set_source_rgba(*INK, 1); cr.set_line_width(size * 0.22); cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.stroke_preserve(); cr.fill()
            cr.move_to(x, y); cr.text_path(p); cr.set_source_rgba(*INK, 1); cr.set_line_width(size * 0.22); cr.stroke_preserve(); cr.set_source_rgba(1, 1, 1, 1); cr.fill()
        cr.restore(); x += wd + space
    cr.restore()

# ---------------------------------------------------------------- audio
def read_mono(path, rate):
    pcm = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-f', 's16le', '-ac', '1', '-ar', str(rate), '-'], capture_output=True, check=True).stdout
    return np.frombuffer(pcm, dtype=np.int16).astype(np.float32) / 32768

def mouth_track(path, n):
    a = read_mono(path, 16000); hop = 16000 // FPS; m = np.zeros(n)
    for i in range(n):
        seg = a[i * hop:(i + 1) * hop]
        if len(seg): m[i] = np.sqrt(np.mean(seg ** 2))
    m = m / (np.percentile(m[m > 0], 95) if (m > 0).any() else 1)
    return np.where(m > 0.12, np.clip(m, 0, 1) * (0.55 + 0.45 * np.abs(np.sin(np.arange(n) * 1.3))), 0)

def build_audio(proj, events, music_cfg, t0, t1, out, sting_at=()):
    from dsp import SR
    import sfx_lib
    vp = os.path.join(proj, 'audio', 'vo.wav')
    voice = read_mono(vp, SR)[int(t0 * SR):int(t1 * SR)] if os.path.exists(vp) else np.zeros(1, np.float32)
    n = int((t1 - t0) * SR) + SR; mixbuf = np.zeros((2, n), dtype=np.float32)
    mixbuf[:, :len(voice)] += voice
    lv = {'pop': 0.16, 'whoosh': 0.22, 'whoosh_soft': 0.2, 'thud': 0.35, 'ding': 0.18, 'boing': 0.18, 'cash_register': 0.2, 'coins': 0.2, 'record_scratch': 0.25}
    for k, (tt, name) in enumerate(events):
        if not (t0 <= tt < t1): continue
        x = sfx_lib.render(name, None, seed=k).astype(np.float32); i = int((tt - t0) * SR); m = min(x.shape[1], n - i)
        if m > 0: mixbuf[:, i:i + m] += x[:, :m] * lv.get(name, 0.2)
    if music_cfg is not False:
        dur = t1 - t0
        if music_cfg.get('track', 'brand') == 'brand':   # the channel's own loop, the same in every video
            lp_ = read_mono(os.path.join(HERE, 'assets', 'brand', 'music_loop.wav'), SR)
            reps = int(np.ceil((t1 + 1) * SR / len(lp_))) + 1; full = np.tile(lp_, reps)[int(t0 * SR):int(t0 * SR) + n]
            fade = np.ones(n); fo = int(1.5 * SR); end_i = int((dur) * SR); fade[max(0, end_i - fo):end_i] = np.linspace(1, 0, min(fo, end_i)); fade[end_i:] = 0
            mus = np.stack([full * fade, full * fade]).astype(np.float32)
        else:
            import score as SC
            mus = SC.score(dur, [(0, dur, music_cfg.get('mood', 'day'))], bpm=music_cfg.get('bpm', 118), seed=music_cfg.get('seed', 3)).astype(np.float32)
            mus = mus[:, :n]
        mus /= (np.abs(mus).max() + 1e-6)
        env = np.convolve(np.abs(voice), np.ones(SR // 10) / (SR // 10), mode='same'); duck = np.ones(n, dtype=np.float32)
        duck[:len(env)] = np.where(env > 0.01, 0.6, 1.0); duck = np.convolve(duck, np.ones(SR // 5) / (SR // 5), mode='same')
        mixbuf[:, :mus.shape[1]] += mus * duck[:mus.shape[1]] * max(music_cfg.get('level', 0.3), 0.3 if os.path.exists(vp) else 0.4)
    if sting_at:
        stg = read_mono(os.path.join(HERE, 'assets', 'brand', 'sting.wav'), SR)
        for ts in sting_at:
            i = int((ts - t0) * SR)
            if 0 <= i < n: m = min(len(stg), n - i); mixbuf[:, i:i + m] += stg[:m] * 0.32
    tmp = out + '.raw.wav'
    with wave.open(tmp, 'wb') as f:
        f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((np.clip(mixbuf.T, -1, 1) * 32767).astype(np.int16).tobytes())
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-af', 'loudnorm=I=-14:TP=-1.5', '-ar', '48000', out], check=True); os.remove(tmp)

# ---------------------------------------------------------------- main
def main():
    proj = sys.argv[1]
    S = json.load(open(os.path.join(proj, arg('--scenes', 'scenes.json')), encoding='utf8'))
    silent = S.get('silent', False)
    words = [] if silent else json.load(open(os.path.join(proj, 'audio', 'vo.words.json'), encoding='utf8'))
    fmt = S.get('format', 'short'); W, H = (1080, 1920) if fmt == 'short' else (1920, 1080)
    scenes = S['scenes']
    END = sum(sc['dur'] for sc in scenes) if silent else words[-1]['e'] + S.get('tail', 0.9)
    tm = Timing(words, END); acc_t = 0.0
    for i, sc in enumerate(scenes):
        sc['_i'] = i
        if silent: sc['_t'] = acc_t; acc_t += sc['dur']
        else: sc['_t'] = 0.0 if i == 0 else tm.resolve(sc.get('at', {'sent': sc.get('sent', 0)}))
    TRANS = ['wipe', 'whip', 'zoom', 'slice']
    punches, events = [], []
    for i, sc in enumerate(scenes):
        sc['_end'] = scenes[i + 1]['_t'] if i + 1 < len(scenes) else END
        sc['_tr'] = sc.get('transition', TRANS[i % len(TRANS)])
        if i > 0: events.append((sc['_t'] - 0.12, 'whoosh'))
        for j, it in enumerate(sc.get('items', [])):
            it['_in'] = max(sc['_t'], tm.resolve(it.get('at'), sc['_t']) if it.get('at') is not None else sc['_t'] + 0.15 + 0.12 * j)
            it['_out'] = tm.resolve(it['out'], sc['_t']) if it.get('out') is not None else 1e9
            if it['type'] == 'list':
                ats = it.get('ats') or [None] * len(it['items'])
                it['_times'] = [tm.resolve(a, sc['_t']) if a is not None else it['_in'] + k * 0.6 for k, a in enumerate(ats)]
                events += [(tt, 'pop') for tt in it['_times']]
            for key in ('expr', 'pose'):
                if isinstance(it.get(key), list): it['_' + key + 's'] = [(tm.resolve(a, sc['_t']) if a is not None else sc['_t'], v) for a, v in it[key]]
            if it.get('reveal') is not None: it['_reveal'] = tm.resolve(it['reveal'], sc['_t']); events.append((it['_reveal'], 'boing'))
            if it['type'] == 'confetti': events.append((it['_in'], 'cash_burst' if False else 'paper_burst'))
            if it['type'] == 'punch': punches.append(it['_in']); events.append((it['_in'], 'thud'))
            elif it['type'] == 'counter': events.append((it['_in'] + it.get('dur', 1.2), 'ding'))
            elif it['type'] not in ('mascot', 'list') and it.get('sfx', True) and it['_in'] > sc['_t'] + 0.05: events.append((it['_in'], 'pop'))
            if it.get('sound'): events.append((it['_in'], it['sound']))
    sent_bounds = sorted(tm.sent_start.items()) or [(0, 0.0)]
    def cur_sent(t):
        c = sent_bounds[0][0]
        for k, s in sent_bounds:
            if s <= t + 0.02: c = k
        return c
    nframes = int(END * FPS)
    mouth = np.zeros(nframes + 2) if silent else mouth_track(os.path.join(proj, 'audio', 'vo.wav'), nframes + 2)
    chunks = caption_chunks(words)
    acc_i = {}
    def accent(it):
        k = id(it)
        if k not in acc_i: acc_i[k] = ACCENTS[len(acc_i) % len(ACCENTS)]
        return acc_i[k]
    ctx = {'W': W, 'H': H, 'tm': tm, 'mascots': S.get('mascots', {'host': {}}), 'mouth': lambda t: mouth[min(len(mouth) - 1, int(t * FPS))], 'cur_sent': cur_sent, 'accent': accent}
    cap_y = S.get('caption_y', 0.53 if fmt == 'short' else 0.88)
    TR = 0.32

    def scene_at(t):
        for i in range(len(scenes) - 1, -1, -1):
            if t >= scenes[i]['_t']: return i
        return 0

    def camera(cr, t, sc):
        lt = t - sc['_t']; z = 1 + sc.get('zoom', 0.04) * smooth(lt / max(0.5, sc['_end'] - sc['_t']))
        dx, dy, rot = math.sin(t * 0.7) * W * 0.004, math.cos(t * 0.55) * H * 0.003, math.sin(t * 0.4) * 0.006
        for p in punches:
            d = t - p
            if 0 <= d < 0.45:
                k = math.exp(-d * 9); z += 0.07 * k; dx += math.sin(d * 70) * W * 0.012 * k; dy += math.cos(d * 63) * H * 0.008 * k; rot += math.sin(d * 50) * 0.02 * k
        cr.translate(W / 2 + dx, H * 0.45 + dy); cr.rotate(rot); cr.scale(z, z); cr.translate(-W / 2, -H * 0.45)

    def draw_scene(cr, sc, t):
        cr.save(); camera(cr, t, sc); draw_bg(cr, sc, W, H, t)
        for it in sc.get('items', []): draw_item(cr, it, t, ctx)
        cr.restore()

    def frame(t):
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cr = cairo.Context(surf)
        i = scene_at(t); sc = scenes[i]; lt = t - sc['_t']; tr = sc['_tr']
        if i > 0 and lt < TR and tr != 'cut':
            u = smooth(lt / TR); prev = scenes[i - 1]
            if tr == 'wipe':
                draw_scene(cr, prev, t); r = u * math.hypot(W, H) * 0.62
                cr.save(); cr.arc(W / 2, H * 0.45, max(1, r), 0, 2 * math.pi); cr.clip(); draw_scene(cr, sc, t); cr.restore()
                cr.arc(W / 2, H * 0.45, max(1, r), 0, 2 * math.pi); ink_stroke(cr, W * 0.014)
            elif tr == 'whip':
                cr.save(); cr.translate(-u * W, 0); draw_scene(cr, prev, t); cr.restore()
                cr.save(); cr.translate((1 - u) * W, 0); draw_scene(cr, sc, t); cr.restore()
                for k in range(14):   # speed lines
                    yy = (k * 0.137 % 1) * H; cr.rectangle(0, yy, W, H * 0.004); cr.set_source_rgba(1, 1, 1, 0.5 * math.sin(u * math.pi)); cr.fill()
            elif tr == 'zoom':
                draw_scene(cr, sc, t)   # new scene underneath, settling from 1.12 to 1
                cr.save(); z = 1 + u * 0.35; cr.translate(W / 2, H * 0.45); cr.scale(z, z); cr.translate(-W / 2, -H * 0.45); cr.push_group(); draw_scene(cr, prev, t); cr.pop_group_to_source(); cr.paint_with_alpha(1 - u); cr.restore()
                cr.set_source_rgba(1, 1, 1, 0.5 * math.sin(u * math.pi)); cr.paint()
            elif tr == 'slice':
                draw_scene(cr, prev, t); n = 6
                for k in range(n):
                    v = smooth((lt / TR) * 1.6 - k * 0.1); cr.save(); cr.rectangle(0, k * H / n, W * v, H / n + 1); cr.clip(); draw_scene(cr, sc, t); cr.restore()
                    cr.rectangle(W * v - W * 0.01, k * H / n, W * 0.02, H / n); cr.set_source_rgba(*hexc(ACCENTS[k % len(ACCENTS)])); cr.fill()
        else: draw_scene(cr, sc, t)
        for p in punches:   # white flash on a punch
            d = t - p
            if 0 <= d < 0.12: cr.set_source_rgba(1, 1, 1, 0.35 * (1 - d / 0.12)); cr.paint()
        if S.get('captions', not silent): draw_caption(cr, chunks, t, W, H, cap_y, S.get('caption_color', '#ffbe0b'))
        if S.get('progress', fmt == 'short'):
            cr.rectangle(0, 0, W, H * 0.006); cr.set_source_rgba(0, 0, 0, 0.25); cr.fill()
            cr.rectangle(0, 0, W * t / END, H * 0.006); cr.set_source_rgba(*hexc(S.get('caption_color', '#ffbe0b'))); cr.fill()
        return surf

    if arg('--still'):
        times = [float(x) for x in arg('--still').split(',')]; tmpd = os.path.join(proj, 'review'); os.makedirs(tmpd, exist_ok=True); files = []
        for t in times:
            f = os.path.join(tmpd, f'still_{t:06.2f}.png'); frame(t).write_to_png(f); files.append(f)
        if arg('--sheet'):
            cols = int(arg('--cols', '6')); tw = 260 if fmt == 'short' else 420; th = int(tw * H / W)
            inputs = sum([['-i', f] for f in files], []); rows = math.ceil(len(files) / cols); pads = rows * cols - len(files)
            fc = ';'.join(f'[{k}:v]scale={tw}:{th}[v{k}]' for k in range(len(files)))
            if pads: fc += ';' + ';'.join(f'color=black:s={tw}x{th}:d=1[p{k}]' for k in range(pads))
            ins = ''.join(f'[v{k}]' for k in range(len(files))) + ''.join(f'[p{k}]' for k in range(pads))
            lay = '|'.join(f'{(k % cols) * tw}_{(k // cols) * th}' for k in range(rows * cols))
            if rows * cols > 1: fc += f';{ins}xstack=inputs={rows * cols}:layout={lay}[o]'
            subprocess.run(['ffmpeg', '-v', 'error', '-y', *inputs, '-filter_complex', fc, '-map', '[o]' if rows * cols > 1 else '[v0]', '-frames:v', '1', arg('--sheet')], check=True)
            print('sheet ->', arg('--sheet'))
        return

    t0, t1 = float(arg('--from', 0)), float(arg('--to', END))
    out = os.path.join(proj, arg('--out', 'video.mp4')); silent = out + '.silent.mp4'; aud = out + '.audio.wav'
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', silent], stdin=subprocess.PIPE)
    st = time.time()
    for n in range(int(t0 * FPS), int(t1 * FPS)):
        ff.stdin.write(bytes(frame(n / FPS).get_data()))
        if n % 300 == 0: print(f'  frame {n}/{int(t1 * FPS)}  {time.time() - st:.0f}s', flush=True)
    ff.stdin.close(); ff.wait()
    build_audio(proj, sorted(events), S.get('music', {}), t0, t1, aud, (S['sting'] if isinstance(S.get('sting'), list) else [0.0, END - 2.3] if S.get('sting', True) else []))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', silent, '-i', aud, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', out], check=True)
    os.remove(silent); os.remove(aud)
    print(f'{out}  {t1 - t0:.1f} s  {W}x{H}  rendered in {time.time() - st:.0f}s')

if __name__ == '__main__':
    main()
