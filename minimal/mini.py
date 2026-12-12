"""mini.py: the "minimal documentary" look for Príbehobox / Nowmation (owner's reference reels, 2026-12-12).
NOT the Nori look: dark calm room, thin line figures, one idea per scene, one-word captions, a stat badge top-left,
quote cards, no emoji. Pure cairo, frames piped into ffmpeg.

A video = a scene file with SCENES: list of (sentence_index, draw_fn(c, t, T)) where T gives timing helpers.
"""
import cairo, math, json, os, subprocess, sys, wave, struct
import numpy as np

W, H, FPS = 1080, 1920, 30
GROUND = 1330
CAP_Y = 790
INK = (0.93, 0.93, 0.92)
DIM = (0.55, 0.56, 0.58)
GREEN = (0.36, 0.86, 0.47)
RED = (0.96, 0.33, 0.30)
YEL = (1.0, 0.82, 0.25)
ORANGE = (0.98, 0.58, 0.22)


# ---------- easing ----------
def clamp(x, a=0, b=1): return max(a, min(b, x))
def ease(x): x = clamp(x); return x * x * (3 - 2 * x)
def back(x):
    x = clamp(x); s = 1.9; x -= 1; return x * x * ((s + 1) * x + s) + 1
def pop(t, t0, d=0.35): return back((t - t0) / d) if t >= t0 else 0.0
def fade(t, t0, d=0.3): return ease((t - t0) / d)


class Timing:
    def __init__(self, words):
        self.words = words
        self.S, self.E = {}, {}
        for w in words:
            self.S[w['sent']] = min(self.S.get(w['sent'], 1e9), w['s']); self.E[w['sent']] = max(self.E.get(w['sent'], 0), w['e'])
        self.n = max(self.S) + 1

    def word_t(self, sent, k):
        """start time of the k-th word (0-based) of a sentence"""
        ws = [w for w in self.words if w['sent'] == sent]
        return ws[min(k, len(ws) - 1)]['s']

    def find(self, sent, text):
        for w in self.words:
            if w['sent'] == sent and text.lower() in w['w'].lower(): return w['s']
        return self.S[sent]


# ---------- drawing primitives ----------
def rrect(c, x, y, w, h, r):
    c.new_sub_path(); c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()


def room(c, t, lamp=True, warm=0.0):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, 0.105, 0.11, 0.125); g.add_color_stop_rgb(0.69, 0.13, 0.135, 0.15); g.add_color_stop_rgb(0.69, 0.16, 0.135, 0.115)
    g.add_color_stop_rgb(1, 0.09, 0.075, 0.065)
    c.set_source(g); c.paint()
    if lamp:
        x = W / 2; sway = math.sin(t * 0.9) * 6
        c.set_source_rgba(1, 1, 1, 0.25); c.set_line_width(2); c.move_to(x, 0); c.line_to(x + sway, 150); c.stroke()
        cone = cairo.LinearGradient(0, 170, 0, GROUND)
        cone.add_color_stop_rgba(0, 1, 0.86, 0.6, 0.10 + warm); cone.add_color_stop_rgba(1, 1, 0.86, 0.6, 0.0)
        c.move_to(x + sway - 50, 175); c.line_to(x + sway + 50, 175); c.line_to(x + 470, GROUND); c.line_to(x - 470, GROUND); c.close_path()
        c.set_source(cone); c.fill()
        c.move_to(x + sway - 55, 178); c.curve_to(x + sway - 50, 140, x + sway + 50, 140, x + sway + 55, 178); c.close_path()
        c.set_source_rgb(0.85, 0.85, 0.83); c.fill()
        c.arc(x + sway, 180, 12, 0, math.pi); c.set_source_rgb(1, 0.92, 0.7); c.fill()
    # floor glow
    fg = cairo.RadialGradient(W / 2, GROUND, 10, W / 2, GROUND, 520)
    fg.add_color_stop_rgba(0, 1, 0.85, 0.6, 0.10 + warm); fg.add_color_stop_rgba(1, 1, 0.85, 0.6, 0)
    c.save(); c.translate(0, GROUND); c.scale(1, 0.18); c.translate(0, -GROUND); c.arc(W / 2, GROUND, 520, 0, 2 * math.pi); c.set_source(fg); c.fill(); c.restore()


def dark(c, warm=(0.11, 0.09, 0.08)):
    g = cairo.RadialGradient(W / 2, H * 0.42, 30, W / 2, H * 0.42, H * 0.75)
    g.add_color_stop_rgb(0, *warm); g.add_color_stop_rgb(1, 0.025, 0.022, 0.02); c.set_source(g); c.paint()


def vignette(c, s=0.45):
    g = cairo.RadialGradient(W / 2, H * 0.45, W * 0.35, W / 2, H * 0.45, H * 0.78)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, s); c.set_source(g); c.paint()


def figure(c, x, y, s=1.0, col=INK, fill=None, sit=False, arms=(-0.25, 0.25), head=0.0, nod=0.0, lean=0.0, alpha=1.0, facing=1, t=0):
    """thin line person, feet (or seat) at y. arms: angles from straight down (rad), +forward."""
    c.save(); c.translate(x, y); c.scale(s * facing, s)
    breath = math.sin(t * 2.2 + x * 0.01) * 2.5
    lw = 5.5
    c.set_line_width(lw); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    hip = -140 if sit else -230
    c.save(); c.rotate(lean)
    # legs
    c.set_source_rgba(*col, alpha)
    if sit:
        c.move_to(-14, hip); c.line_to(60, hip); c.line_to(62, 0); c.stroke()
        c.move_to(14, hip); c.line_to(78, hip + 4); c.line_to(80, 0); c.stroke()
    else:
        c.move_to(-14, hip); c.line_to(-18, 0); c.stroke(); c.move_to(14, hip); c.line_to(18, 0); c.stroke()
    # torso capsule
    top = hip - 230 + breath
    rrect(c, -34, top, 68, hip - top + 10, 32)
    if fill:
        c.set_source_rgba(*fill, alpha); c.fill_preserve()
    c.set_source_rgba(*col, alpha); c.stroke()
    # arms
    for i, a in enumerate(arms):
        sx = -30 if i == 0 else 30
        c.move_to(sx * 0.6, top + 40)
        c.line_to(sx * 0.6 + math.sin(a) * 175, top + 40 + math.cos(a) * 175); c.stroke()
    # head
    c.save(); c.translate(0, top - 58 + nod); c.rotate(head)
    c.arc(0, 0, 44, 0, 2 * math.pi)
    if fill: c.set_source_rgba(*fill, alpha); c.fill_preserve()
    else: c.set_source_rgba(0.12, 0.12, 0.13, alpha); c.fill_preserve()
    c.set_source_rgba(*col, alpha); c.stroke()
    c.arc(18, -4, 5.5, 0, 2 * math.pi); c.set_source_rgba(*((0.1, 0.1, 0.1) if fill else col), alpha); c.fill()
    c.restore(); c.restore(); c.restore()
    return top - 58 + nod  # head y (local, unscaled)


def bubble(c, x, y, text, col=INK, k=1.0, size=64, txtcol=None):
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(k, k)
    c.select_font_face('Fira Sans', 0, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    e = c.text_extents(text); w = max(e.x_advance + 50, 96); h = size + 40
    rrect(c, -w / 2, -h, w, h, 26); c.move_to(-14, 0); c.line_to(0, 22); c.line_to(14, 0)
    c.set_source_rgba(0.08, 0.08, 0.09, 0.92); c.fill_preserve(); c.set_source_rgb(*col); c.set_line_width(5); c.stroke()
    c.set_source_rgb(*(txtcol or col)); c.move_to(-e.x_advance / 2, -h / 2 + e.height / 2 - 2); c.show_text(text)
    c.restore()


def badge(c, label, value, k=1.0, col=YEL, x=70, y=290, size=96):
    if k <= 0: return
    c.save(); a = clamp(k)
    c.select_font_face('Fira Sans', 0, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size); ev = c.text_extents(value)
    c.select_font_face('Fira Sans', 0, cairo.FONT_WEIGHT_NORMAL); c.set_font_size(40); el = c.text_extents(label)
    w = max(ev.x_advance, el.x_advance) + 56; h = size + 96
    c.translate(x, y); c.scale(0.8 + 0.2 * k, 0.8 + 0.2 * k)
    rrect(c, 0, 0, w, h, 22); c.set_source_rgba(0, 0, 0, 0.55 * a); c.fill()
    c.set_source_rgba(1, 1, 1, 0.72 * a); c.move_to(28, 58); c.show_text(label)
    c.select_font_face('Fira Sans', 0, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    c.set_source_rgba(*col, a); c.move_to(28, 64 + size); c.show_text(value)
    c.restore()


def caption(c, words, t, y=CAP_Y, size=88):
    cur = None
    for w in words:
        if w['s'] - 0.02 <= t < w['e'] + 0.25: cur = w
        if w['s'] > t: break
    if not cur: return
    txt = cur['w']
    k = back((t - cur['s']) / 0.18)
    c.select_font_face('Fira Sans', 0, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    e = c.text_extents(txt); c.save(); c.translate(W / 2, y); s = 0.85 + 0.15 * k; c.scale(s, s)
    x = -e.width / 2 - e.x_bearing
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    for r, a in ((16, 0.10), (10, 0.18), (5, 0.35)):
        c.move_to(x + 2, 4); c.text_path(txt); c.set_source_rgba(0, 0, 0, a); c.set_line_width(r); c.stroke()
    c.set_source_rgb(1, 1, 1); c.move_to(x, 0); c.show_text(txt); c.restore()


def quote_box(c, lines, k=1.0, y=420, hl=None):
    """lines: list of (text, colour) rows; serif-free bold like the reference quote card"""
    if k <= 0: return
    c.save(); c.translate(W / 2, y); c.scale(0.9 + 0.1 * k, 0.9 + 0.1 * k)
    c.select_font_face('Fira Sans', 0, cairo.FONT_WEIGHT_BOLD); c.set_font_size(62)
    w = max(c.text_extents(t).x_advance for t, _ in lines) + 90; h = len(lines) * 82 + 60
    rrect(c, -w / 2, 0, w, h, 26); c.set_source_rgba(0.06, 0.06, 0.07, 0.9 * k); c.fill_preserve()
    c.set_source_rgba(1, 1, 1, 0.55 * k); c.set_line_width(3); c.stroke()
    for i, (tx, col) in enumerate(lines):
        e = c.text_extents(tx); c.set_source_rgba(*col, k); c.move_to(-e.x_advance / 2, 95 + i * 82); c.show_text(tx)
    c.restore()


def heart(c, x, y, s, a=1.0):
    if s <= 0.01: return
    g = cairo.RadialGradient(x, y, 5, x, y, 150 * s); g.add_color_stop_rgba(0, 1, 0.45, 0.5, 0.6 * a); g.add_color_stop_rgba(1, 1, 0.45, 0.5, 0)
    c.set_source(g); c.arc(x, y, 150 * s, 0, 2 * math.pi); c.fill()
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(0, 40); c.curve_to(-90, -20, -50, -90, 0, -45); c.curve_to(50, -90, 90, -20, 0, 40); c.close_path()
    c.set_source_rgba(1, 0.97, 0.97, a); c.fill(); c.restore()


# ---------- sound ----------
SR = 44100


def synth_sfx(kind):
    n = int(SR * {'pop': 0.12, 'whoosh': 0.35, 'ding': 0.9, 'thud': 0.25, 'tick': 0.05, 'wrong': 0.35}[kind]); tt = np.arange(n) / SR
    if kind == 'pop':
        f = 520 + 900 * np.exp(-tt * 40); y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 28) * 0.45
    elif kind == 'whoosh':
        rng = np.random.default_rng(1); y = rng.standard_normal(n); y = np.convolve(y, np.ones(30) / 30, 'same'); env = np.sin(np.pi * tt / tt[-1]) ** 2; y = y * env * 0.5
    elif kind == 'ding':
        y = (np.sin(2 * np.pi * 1318 * tt) + 0.4 * np.sin(2 * np.pi * 2637 * tt)) * np.exp(-tt * 5) * 0.28
    elif kind == 'thud':
        y = np.sin(2 * np.pi * (70 + 60 * np.exp(-tt * 30)) * tt) * np.exp(-tt * 14) * 0.9
    elif kind == 'tick':
        y = np.sin(2 * np.pi * 2200 * tt) * np.exp(-tt * 120) * 0.35
    else:  # wrong: low double buzz
        y = np.sign(np.sin(2 * np.pi * 140 * tt)) * 0.12 * (np.exp(-((tt - 0.07) / 0.05) ** 2) + np.exp(-((tt - 0.24) / 0.05) ** 2))
    return y.astype(np.float32)


def pad(dur, seed=3):
    """soft, low, sad-curious drone (own synth, no licensed music)"""
    tt = np.arange(int(SR * dur)) / SR; y = np.zeros_like(tt)
    chords = [(110, 130.8, 164.8), (98, 123.5, 146.8), (87.3, 110, 130.8), (98, 123.5, 164.8)]
    seg = 4.0
    for i, ch in enumerate(chords * int(dur / (seg * 4) + 2)):
        s0 = i * seg
        if s0 > dur: break
        m = (tt >= s0 - 1) & (tt < s0 + seg + 1)
        env = np.clip(np.minimum((tt[m] - (s0 - 1)) / 1.5, ((s0 + seg + 1) - tt[m]) / 1.5), 0, 1)
        for f in ch:
            y[m] += (np.sin(2 * np.pi * f * tt[m]) + 0.3 * np.sin(2 * np.pi * f * 2.003 * tt[m])) * env * 0.05
    rng = np.random.default_rng(seed); air = np.convolve(rng.standard_normal(len(tt)), np.ones(400) / 400, 'same') * 0.08
    return (y + air).astype(np.float32)


def mix_audio(vo_path, cues, dur, out, music=True):
    with wave.open(vo_path) as w:
        sr = w.getframerate(); ch = w.getnchannels(); data = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    if ch == 2: data = data.reshape(-1, 2).mean(1)
    if sr != SR:
        data = np.interp(np.arange(int(len(data) * SR / sr)) * sr / SR, np.arange(len(data)), data).astype(np.float32)
    n = int(dur * SR); mix = np.zeros(n, np.float32)
    mix[:min(n, len(data))] += data[:n]
    if music:
        p = pad(dur) * 0.55; mix += p[:n]
    for t0, kind in cues:
        s = synth_sfx(kind); i = int(t0 * SR); j = min(n, i + len(s))
        if 0 <= i < n: mix[i:j] += s[:j - i]
    mix = np.clip(mix / max(1.0, np.abs(mix).max() / 0.95), -1, 1)
    with wave.open(out, 'w') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())


def render(draw_frame, dur, out_mp4, audio_wav, stills=None, sheet=None):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    if stills:
        import cv2
        ims = []
        for t in stills:
            c.save(); draw_frame(c, t); c.restore(); surf.flush()
            a = np.ndarray((H, W, 4), np.uint8, surf.get_data())[:, :, :3].copy()
            im = cv2.resize(a, (270, 480)); cv2.putText(im, f'{t:.1f}s', (8, 470), 0, 0.7, (0, 255, 255), 2); ims.append(im)
        while len(ims) % 6: ims.append(np.zeros_like(ims[0]))
        rows = [np.hstack(ims[i:i + 6]) for i in range(0, len(ims), 6)]; cv2.imwrite(sheet, np.vstack(rows)); return
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-i', audio_wav, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p',
                          '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', out_mp4], stdin=subprocess.PIPE)
    for i in range(int(dur * FPS)):
        c.save(); draw_frame(c, i / FPS); c.restore(); surf.flush()
        p.stdin.write(bytes(surf.get_data()))
    p.stdin.close(); p.wait()


# ================= v2 look (owner 2026-12-12: "ešte to nemá na Kernwerte": richer light, depth, soft characters) =================
import random as _rnd
_STARS = [(_rnd.Random(7).random(), 0) for _ in range(0)]
_rs = _rnd.Random(11)
STARS = [(_rs.uniform(0, W), _rs.uniform(0, H * 0.55), _rs.uniform(0.8, 2.6), _rs.uniform(0, 6.28)) for _ in range(140)]
DUST = [(_rs.uniform(-1, 1), _rs.uniform(0, 1), _rs.uniform(1.5, 4), _rs.uniform(0, 6.28), _rs.uniform(0.2, 0.6)) for _ in range(70)]
PAL = {
    'night': dict(top=(0.04, 0.06, 0.13), mid=(0.10, 0.13, 0.24), low=(0.17, 0.19, 0.30), moon=(0.96, 0.96, 0.92), far=(0.13, 0.16, 0.27),
                  near=(0.06, 0.08, 0.15), ground=(0.08, 0.10, 0.17), fog=(0.55, 0.62, 0.85)),
    'dusk': dict(top=(0.20, 0.10, 0.18), mid=(0.55, 0.28, 0.30), low=(0.93, 0.62, 0.42), moon=(1.0, 0.93, 0.75), far=(0.45, 0.24, 0.28),
                 near=(0.22, 0.11, 0.16), ground=(0.16, 0.08, 0.12), fog=(1.0, 0.75, 0.6)),
    'blood': dict(top=(0.06, 0.02, 0.04), mid=(0.20, 0.05, 0.08), low=(0.36, 0.08, 0.12), moon=(1.0, 0.92, 0.9), far=(0.22, 0.06, 0.09),
                  near=(0.10, 0.03, 0.05), ground=(0.12, 0.03, 0.06), fog=(1.0, 0.5, 0.55)),
}


def _pines(c, base, height, spacing, col, seed, t=0, sway=0.0):
    r = _rnd.Random(seed); x = -spacing
    c.set_source_rgb(*col)
    while x < W + spacing:
        h = height * r.uniform(0.6, 1.25); w = h * 0.32; xx = x + math.sin(t * 0.6 + x) * sway
        c.move_to(xx, base - h)
        for k in range(4):
            yk = base - h + h * (k + 1) / 4; wk = w * (k + 1) / 4
            c.line_to(xx + wk, yk); c.line_to(xx + wk * 0.45, yk)
        for k in range(3, -1, -1):
            yk = base - h + h * (k + 1) / 4; wk = w * (k + 1) / 4
            c.line_to(xx - wk * 0.45, yk); c.line_to(xx - wk, yk)
        c.close_path(); c.fill(); c.rectangle(xx - 5, base - 4, 10, 30); c.fill()
        x += spacing * r.uniform(0.6, 1.3)


def outdoor(c, t, pal='night', moon=(780, 520, 120), ground_y=1330, trees=True):
    P = PAL[pal]
    g = cairo.LinearGradient(0, 0, 0, ground_y)
    g.add_color_stop_rgb(0, *P['top']); g.add_color_stop_rgb(0.6, *P['mid']); g.add_color_stop_rgb(1, *P['low']); c.set_source(g); c.paint()
    for x, y, r, ph in STARS:
        if y > ground_y - 300: continue
        a = 0.35 + 0.35 * math.sin(t * 1.7 + ph)
        c.set_source_rgba(1, 1, 1, a * (1 if pal == 'night' else 0.4)); c.arc(x, y, r * 0.7, 0, 2 * math.pi); c.fill()
    if moon:
        mx, my, mr = moon
        for rr, a in ((mr * 3.2, 0.06), (mr * 2.0, 0.10), (mr * 1.35, 0.16)):
            gg = cairo.RadialGradient(mx, my, mr * 0.8, mx, my, rr); gg.add_color_stop_rgba(0, *P['moon'], a); gg.add_color_stop_rgba(1, *P['moon'], 0)
            c.set_source(gg); c.arc(mx, my, rr, 0, 2 * math.pi); c.fill()
        mg = cairo.RadialGradient(mx - mr * 0.3, my - mr * 0.3, 5, mx, my, mr)
        mg.add_color_stop_rgb(0, 1, 1, 1); mg.add_color_stop_rgb(1, *[v * 0.9 for v in P['moon']]); c.set_source(mg); c.arc(mx, my, mr, 0, 2 * math.pi); c.fill()
        c.set_source_rgba(0.75, 0.75, 0.8, 0.18)
        for dx, dy, rr in ((-30, -20, 22), (35, 25, 15), (10, 45, 10)): c.arc(mx + dx * mr / 120, my + dy * mr / 120, rr * mr / 120, 0, 2 * math.pi); c.fill()
    if trees:
        _pines(c, ground_y - 120, 330, 150, P['far'], 1, t)
        fog = cairo.LinearGradient(0, ground_y - 260, 0, ground_y)
        fog.add_color_stop_rgba(0, *P['fog'], 0); fog.add_color_stop_rgba(1, *P['fog'], 0.16); c.set_source(fog); c.rectangle(0, ground_y - 260, W, 260); c.fill()
        _pines(c, ground_y - 20, 460, 230, P['near'], 2, t, 2)
    c.set_source_rgb(*P['ground']); c.rectangle(0, ground_y, W, H - ground_y); c.fill()
    gl = cairo.LinearGradient(0, ground_y, 0, ground_y + 40); gl.add_color_stop_rgba(0, *P['fog'], 0.18); gl.add_color_stop_rgba(1, *P['fog'], 0)
    c.set_source(gl); c.rectangle(0, ground_y, W, 40); c.fill()


def spotlight(c, t, x=W / 2, top=0, ground=1330, width=430, col=(1, 0.93, 0.78), a=0.16):
    cone = cairo.LinearGradient(0, top, 0, ground)
    cone.add_color_stop_rgba(0, *col, a * 1.4); cone.add_color_stop_rgba(1, *col, a * 0.5)
    c.move_to(x - 30, top); c.line_to(x + 30, top); c.line_to(x + width, ground); c.line_to(x - width, ground); c.close_path()
    c.set_source(cone); c.fill()
    pool = cairo.RadialGradient(x, ground, 10, x, ground, width * 1.1); pool.add_color_stop_rgba(0, *col, a * 1.6); pool.add_color_stop_rgba(1, *col, 0)
    c.save(); c.translate(0, ground); c.scale(1, 0.16); c.translate(0, -ground); c.arc(x, ground, width * 1.1, 0, 2 * math.pi); c.set_source(pool); c.fill(); c.restore()
    for dx, dy, r, ph, sp in DUST:   # dust floating in the light
        yy = top + ((dy + t * 0.02 * sp) % 1) * (ground - top); half = 30 + (width - 30) * (yy - top) / (ground - top)
        xx = x + dx * half * 0.9 + math.sin(t * sp + ph) * 8
        c.set_source_rgba(*col, 0.35 * (0.5 + 0.5 * math.sin(t * 2 * sp + ph))); c.arc(xx, yy, r * 0.6, 0, 2 * math.pi); c.fill()


def lab(c, t, light=True):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, 0.07, 0.075, 0.09); g.add_color_stop_rgb(0.69, 0.11, 0.115, 0.135)
    g.add_color_stop_rgb(0.69, 0.085, 0.08, 0.085); g.add_color_stop_rgb(1, 0.04, 0.04, 0.045); c.set_source(g); c.paint()
    c.set_source_rgba(1, 1, 1, 0.025); c.set_line_width(2)
    for i in range(0, W, 90): c.move_to(i, 0); c.line_to(i, GROUND); c.stroke()
    if light:
        spotlight(c, t, top=150)
        c.set_source_rgba(1, 1, 1, 0.25); c.set_line_width(2); c.move_to(W / 2, 0); c.line_to(W / 2, 150); c.stroke()
        c.move_to(W / 2 - 60, 160); c.curve_to(W / 2 - 55, 118, W / 2 + 55, 118, W / 2 + 60, 160); c.close_path(); c.set_source_rgb(0.82, 0.82, 0.8); c.fill()
        c.arc(W / 2, 162, 14, 0, math.pi); c.set_source_rgb(1, 0.94, 0.75); c.fill()


def person(c, x, y, s=1.0, body=(0.92, 0.93, 0.95), face='neutral', look=0.0, arms=(0.15, -0.15), sit=False, t=0, alpha=1.0,
           glow=None, nod=0.0, blink=True, facing=1, mouth_open=0.0):
    """Soft rounded person (own design): pastel capsule body with shading + rim light, big head with eyes and blush."""
    c.save(); c.translate(x, y); c.scale(s * facing, s)
    breath = math.sin(t * 2.0 + x * 0.013) * 3
    # shadow
    c.save(); c.scale(1, 0.18); c.arc(0, 0, 95, 0, 2 * math.pi); c.restore(); c.set_source_rgba(0, 0, 0, 0.35 * alpha); c.fill()
    dark_ = tuple(v * 0.72 for v in body)
    if glow:
        gg = cairo.RadialGradient(0, -260, 30, 0, -260, 330); gg.add_color_stop_rgba(0, *glow, 0.45 * alpha); gg.add_color_stop_rgba(1, *glow, 0)
        c.set_source(gg); c.arc(0, -260, 330, 0, 2 * math.pi); c.fill()
    # legs
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(30); c.set_source_rgba(*dark_, alpha)
    if sit:
        c.move_to(-20, -120); c.line_to(55, -120); c.line_to(58, -8); c.stroke(); c.move_to(20, -118); c.line_to(80, -118); c.line_to(84, -8); c.stroke()
        hip = -125
    else:
        c.move_to(-22, -150); c.line_to(-24, -12); c.stroke(); c.move_to(22, -150); c.line_to(24, -12); c.stroke()
        hip = -150
    top = hip - 250 + breath
    # body
    gb = cairo.LinearGradient(-70, 0, 70, 0); gb.add_color_stop_rgba(0, *body, alpha); gb.add_color_stop_rgba(1, *dark_, alpha)
    rrect(c, -66, top, 132, hip - top + 30, 62); c.set_source(gb); c.fill()
    # arms
    c.set_line_width(26)
    for i, a in enumerate(arms):
        sx = -58 if i == 0 else 58
        c.set_source_rgba(*(body if i == 0 else dark_), alpha)
        c.move_to(sx, top + 70); c.line_to(sx + math.sin(a) * 150 * (1 if i else -1) * -1, top + 70 + math.cos(a) * 150); c.stroke()
    # head
    hy = top - 95 + nod
    gh = cairo.RadialGradient(-30, hy - 40, 10, 0, hy, 105); gh.add_color_stop_rgba(0, *[min(1, v * 1.08) for v in body], alpha); gh.add_color_stop_rgba(1, *dark_, alpha)
    c.arc(0, hy, 100, 0, 2 * math.pi); c.set_source(gh); c.fill()
    # rim light
    c.arc(0, hy, 98, -2.4, -0.9); c.set_source_rgba(1, 1, 1, 0.35 * alpha); c.set_line_width(5); c.stroke()
    # face
    ex = 34; ey = hy - 5; lx = look * 12
    closed = blink and (t * 0.7 + x * 0.003) % 3.7 < 0.12
    for sx in (-ex, ex):
        if closed or face == 'sleep':
            c.set_source_rgba(0.1, 0.1, 0.12, alpha); c.set_line_width(5); c.move_to(sx - 14, ey); c.line_to(sx + 14, ey); c.stroke(); continue
        c.arc(sx + 8, ey, 17, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, alpha); c.fill()
        c.arc(sx + 8 + lx, ey + 2, 9, 0, 2 * math.pi); c.set_source_rgba(0.08, 0.08, 0.1, alpha); c.fill()
        c.arc(sx + 11 + lx, ey - 2, 3, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, alpha); c.fill()
        if face in ('sad', 'worried'):
            c.set_source_rgba(0.1, 0.1, 0.12, alpha); c.set_line_width(5)
            c.move_to(sx - 10, ey - 30 - (0 if sx < 0 else 8)); c.line_to(sx + 24, ey - 30 - (8 if sx < 0 else 0)); c.stroke()
    for sx in (-ex - 6, ex + 18):
        c.arc(sx, ey + 30, 14, 0, 2 * math.pi); c.set_source_rgba(1, 0.45, 0.5, 0.35 * alpha); c.fill()
    c.set_source_rgba(0.12, 0.1, 0.12, alpha); c.set_line_width(5); my = ey + 45
    if face == 'happy':
        c.arc(8, my - 8, 16, 0.2, math.pi - 0.2); c.stroke()
    elif face in ('sad', 'worried'):
        c.arc(8, my + 12, 14, math.pi + 0.4, -0.4); c.stroke()
    elif mouth_open > 0:
        c.save(); c.translate(8, my); c.scale(1, 0.4 + mouth_open); c.arc(0, 0, 11, 0, 2 * math.pi); c.restore(); c.fill()
    else:
        c.move_to(-4, my); c.line_to(20, my); c.stroke()
    c.restore()
    return y + (hy - 100) * s


_GRAIN = None


def finish(c, t, vig=0.5, grain=0.05):
    """vignette + animated film grain (quarter size noise, scaled up) for a richer, filmic picture"""
    global _GRAIN
    vignette(c, vig)
    if grain:
        if _GRAIN is None:
            _GRAIN = []
            for k in range(4):
                a = (np.random.default_rng(k).random((H // 4, W // 4)) * 255).astype(np.uint8)
                img = np.zeros((H // 4, W // 4, 4), np.uint8); img[..., 0] = img[..., 1] = img[..., 2] = a; img[..., 3] = 255
                s = cairo.ImageSurface.create_for_data(img, cairo.FORMAT_ARGB32, W // 4, H // 4); _GRAIN.append((s, img))
        s, _ = _GRAIN[int(t * 12) % 4]
        c.save(); c.scale(4, 4); c.set_source_surface(s, 0, 0); c.get_source().set_filter(cairo.FILTER_NEAREST)
        c.set_operator(cairo.OPERATOR_OVERLAY); c.paint_with_alpha(grain); c.restore()
