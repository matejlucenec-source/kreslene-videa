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


def mix_audio(vo_path, cues, dur, out):
    with wave.open(vo_path) as w:
        sr = w.getframerate(); ch = w.getnchannels(); data = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    if ch == 2: data = data.reshape(-1, 2).mean(1)
    if sr != SR:
        data = np.interp(np.arange(int(len(data) * SR / sr)) * sr / SR, np.arange(len(data)), data).astype(np.float32)
    n = int(dur * SR); mix = np.zeros(n, np.float32)
    mix[:min(n, len(data))] += data[:n]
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
