#!/usr/bin/env python3
"""Documentary-style video from still pictures (Quietly Legendary: true stories, heroes, eerie real events).

    python3 stills.py <project> [--out video.mp4] [--still t1,t2]

Reads <project>/stills.json:
  {"format": "long" | "short",               16:9 1920x1080 or 9:16 1080x1920
   "grade": "none" | "warm" | "cold" | "sepia" | "bw" | "night",   colour look applied to every picture
   "grain": 0.06, "vignette": 0.55, "flicker": 0.0,   film grain strength, dark corners, old-projector flicker (eerie stories)
   "fade": 0.8,                               crossfade seconds between shots
   "audio": "audio/vo.wav",                   optional voiceover (voice.py); music: "audio/music.wav" (mixed at music_level)
   "shots": [{"img": "img/01.jpg", "dur": 6.0,
              "move": "in" | "out" | "left" | "right" | "up" | "down" | "still",
              "focus": [0.5, 0.4],             point the camera drifts toward / zooms on (fractions of the picture)
              "zoom": 1.15,                    how far it pushes (1.0 = none)
              "label": "Pripjať, 1986",        optional lower-left place/date label (one short line)
              "zoom0": 2.0,                    optional: start already zoomed (zoom0 -> zoom), camera fixed on focus
              "pan": [[0.2, 0.5], [0.4, 0.5]]}]}  optional: pan between two focus points at zoom
Pictures: JPG/PNG/WebP. Use only pictures you may reuse (public domain, CC with credit, own drawings, licensed stock),
and list the credits in the description. Never present a made-up picture as a real photo of the event.
"""
import json, math, os, subprocess, sys, time
import numpy as np
import cairo

HERE = os.path.dirname(os.path.abspath(__file__))
FPS = 30
def arg(n, d=None):
    a = sys.argv; return a[a.index(n) + 1] if n in a else d

def load_png(path, cache):
    os.makedirs(cache, exist_ok=True)
    png = os.path.join(cache, os.path.basename(path) + '.png')
    if not os.path.exists(png) or os.path.getmtime(png) < os.path.getmtime(path):
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', path, '-vf', "scale='min(3840,iw)':-2", png], check=True)
    return cairo.ImageSurface.create_from_png(png)

def grade(surf, look):
    if look in (None, 'none'): return surf
    w, h = surf.get_width(), surf.get_height()
    out = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); c = cairo.Context(out); c.set_source_surface(surf, 0, 0); c.paint(); out.flush()
    a = np.ndarray((h, out.get_stride() // 4, 4), np.uint8, out.get_data())[:, :w]
    b, g, r = (a[..., i].astype(np.float32) for i in range(3)); y = 0.299 * r + 0.587 * g + 0.114 * b
    if look == 'bw': r = g = b = y * 1.05
    elif look == 'sepia': r, g, b = y * 1.07 + 18, y * 0.95 + 8, y * 0.78
    elif look == 'warm': r, g, b = r * 1.06 + 6, g * 1.0, b * 0.88
    elif look == 'cold': r, g, b = r * 0.9, g * 0.98, b * 1.08 + 6
    elif look == 'night': r, g, b = y * 0.55, y * 0.7 + 4, y * 0.9 + 12
    for i, ch in enumerate((b, g, r)): a[..., i] = np.clip(ch, 0, 255).astype(np.uint8)
    out.mark_dirty(); return out

def ease(u): return u * u * (3 - 2 * u)

def main():
    proj = sys.argv[1]; S = json.load(open(os.path.join(proj, 'stills.json'), encoding='utf8'))
    W, H = (1080, 1920) if S.get('format', 'long') == 'short' else (1920, 1080)
    cache = os.path.join(proj, 'review', 'stills_cache'); look = S.get('grade', 'none')
    shots = S['shots']; fade = float(S.get('fade', 0.8)); t0 = 0.0
    for sh in shots:
        sh['_surf'] = grade(load_png(os.path.join(proj, sh['img']), cache), look); sh['_t'] = t0; t0 += float(sh['dur'])
    END = t0
    rs = np.random.RandomState(7); grain_tiles = [rs.randint(0, 255, (256, 256), np.uint8) for _ in range(6)]
    def grain_surface(k):
        g = grain_tiles[k % 6]; s_ = cairo.ImageSurface(cairo.FORMAT_ARGB32, 256, 256); a = np.ndarray((256, s_.get_stride() // 4, 4), np.uint8, s_.get_data())[:, :256]
        a[..., 0] = a[..., 1] = a[..., 2] = g; a[..., 3] = 255; s_.mark_dirty(); return s_
    grains = [grain_surface(k) for k in range(6)]
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    # captions (owner, 2026-12-11: Shorts need them): 1-3 word chunks from the Whisper word timings, the spoken word in red,
    # white text with a black outline, no boxes (not the Nori look)
    chunks = []
    if S.get('captions'):
        wl = json.load(open(os.path.join(proj, S['captions']), encoding='utf8'))
        cur = []
        for i, w in enumerate(wl):
            txt = (w.get('w') or w.get('word') or '').strip()
            if not txt: continue
            cur.append((txt, w['s'], w['e']))
            nxt = wl[i + 1] if i + 1 < len(wl) else None
            if len(cur) == 3 or nxt is None or nxt.get('sent') != w.get('sent') or txt[-1] in '.,!?;:':
                chunks.append(cur); cur = []
    def draw_caps(cr, t):
        for k, ch in enumerate(chunks):
            t0 = ch[0][1]; t1 = chunks[k + 1][0][1] if k + 1 < len(chunks) and chunks[k + 1][0][1] - ch[-1][2] < 0.6 else ch[-1][2] + 0.3
            if not (t0 <= t < t1): continue
            fs = H * (0.043 if W < H else 0.05); cr.select_font_face('Poppins', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); cr.set_font_size(fs)
            words = [c[0].upper() for c in ch]; sp = cr.text_extents(' ').x_advance
            wid = sum(cr.text_extents(x).x_advance for x in words) + sp * (len(words) - 1)
            mw = W * (0.78 if W < H else 0.9)
            if wid > mw: fs *= mw / wid; cr.set_font_size(fs); sp = cr.text_extents(' ').x_advance; wid = sum(cr.text_extents(x).x_advance for x in words) + sp * (len(words) - 1)
            x = (W * (0.94 if W < H else 1.0) - wid) / 2; y = H * (0.66 if W < H else 0.83)
            for (txt, ws, we), up in zip(ch, words):
                cr.move_to(x, y); cr.text_path(up); cr.set_source_rgba(0, 0, 0, 0.9); cr.set_line_width(fs * 0.16); cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.stroke_preserve()
                cr.set_source_rgb(*((0.93, 0.25, 0.2) if ws <= t < we + 0.05 else (1, 1, 1))); cr.fill()
                x += cr.text_extents(up).x_advance + sp
            break

    def draw_shot(cr, sh, t, alpha):
        img = sh['_surf']; iw, ih = img.get_width(), img.get_height(); u = ease(min(1.0, max(0.0, (t - sh['_t']) / max(0.1, sh['dur'] + fade))))
        base = max(W / iw, H / ih); z = float(sh.get('zoom', 1.15)); mv = sh.get('move', 'in'); fx, fy = sh.get('focus', [0.5, 0.5])
        zz = {'in': 1 + (z - 1) * u, 'out': z - (z - 1) * u}.get(mv, z if mv != 'still' else 1.0); sc = base * zz
        span_x, span_y = max(0.0, iw * sc - W), max(0.0, ih * sc - H)
        cx = {'left': 1 - u, 'right': u}.get(mv, 0.5 + (fx - 0.5) * (u if mv == 'in' else 1 - u if mv == 'out' else 0)) if mv in ('left', 'right', 'in', 'out') else fx
        cy = {'up': 1 - u, 'down': u}.get(mv, 0.5 + (fy - 0.5) * (u if mv == 'in' else 1 - u if mv == 'out' else 0)) if mv in ('up', 'down', 'in', 'out') else fy
        if sh.get('zoom0') is not None:   # start already pushed in (crop of a stereo card / one figure): zoom0 -> zoom, camera stays on focus
            zz = float(sh['zoom0']) + (z - float(sh['zoom0'])) * u; sc = base * zz
            span_x, span_y = max(0.0, iw * sc - W), max(0.0, ih * sc - H); cx, cy = fx, fy
        if sh.get('pan'):   # pan between two focus points: [[x0, y0], [x1, y1]] at zoom z
            (x0, y0), (x1, y1) = sh['pan']; cx, cy = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
        ox, oy = -span_x * min(1, max(0, cx)), -span_y * min(1, max(0, cy))
        cr.save(); cr.translate(ox, oy); cr.scale(sc, sc); cr.set_source_surface(img, 0, 0); cr.get_source().set_filter(cairo.FILTER_GOOD); cr.paint_with_alpha(alpha); cr.restore()

    def frame(t):
        cr = cairo.Context(surf); cr.set_source_rgb(0, 0, 0); cr.paint()
        for sh in shots:
            a0, a1 = sh['_t'], sh['_t'] + sh['dur'] + fade
            if a0 <= t < a1:
                alpha = 1.0 if sh is shots[0] else min(1.0, (t - a0) / fade) if fade > 0 else 1.0
                draw_shot(cr, sh, t, alpha)
        fl = float(S.get('flicker', 0.0))
        if fl > 0: cr.set_source_rgba(0, 0, 0, fl * (0.5 + 0.5 * math.sin(t * 37) * math.sin(t * 13.3))); cr.paint()
        vg = float(S.get('vignette', 0.55))
        if vg > 0:
            g = cairo.RadialGradient(W / 2, H / 2, min(W, H) * 0.35, W / 2, H / 2, math.hypot(W, H) * 0.55)
            g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, vg); cr.set_source(g); cr.paint()
        gr = float(S.get('grain', 0.06))
        if gr > 0:
            k = int(t * FPS); pat = cairo.SurfacePattern(grains[k % 6]); pat.set_extend(cairo.EXTEND_REPEAT)
            m = cairo.Matrix(); m.translate((k * 97) % 256, (k * 53) % 256); pat.set_matrix(m)
            cr.save(); cr.set_operator(cairo.OPERATOR_OVERLAY); cr.set_source(pat); cr.paint_with_alpha(gr * 3); cr.restore()
        for sh in shots:   # place / date label, fades in after 0.6 s and out before the next shot
            lab = sh.get('label')
            if lab and sh['_t'] + 0.6 <= t < sh['_t'] + sh['dur']:
                a = min(1.0, (t - sh['_t'] - 0.6) / 0.5, (sh['_t'] + sh['dur'] - t) / 0.5)
                fs = H * (0.032 if W > H else 0.024); cr.select_font_face('Poppins', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); cr.set_font_size(fs)
                x0, y0 = W * 0.06, H * (0.9 if W > H else 0.585)   # 9:16: above the captions, out of the app UI (VIRAL RULES C)
                cr.rectangle(x0 - fs * 0.5, y0 - fs * 1.15, cr.text_extents(lab).x_advance + fs, fs * 1.6); cr.set_source_rgba(0, 0, 0, 0.55 * a); cr.fill()
                cr.move_to(x0, y0); cr.set_source_rgba(1, 1, 1, 0.95 * a); cr.show_text(lab)
        hk = S.get('hook')   # VIRAL RULES B: big on-screen hook text from frame 0 until hook_until
        if hk and t < float(S.get('hook_until', 3.0)):
            a = min(1.0, (float(S.get('hook_until', 3.0)) - t) / 0.3)
            cr.select_font_face('Abril Fatface', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
            fs = W * (0.1 if W < H else 0.07); words = hk.split(); lines = [hk]
            cr.set_font_size(fs)
            if cr.text_extents(hk).x_advance > W * 0.82 and len(words) > 1:
                best = min(range(1, len(words)), key=lambda k: max(cr.text_extents(' '.join(words[:k])).x_advance, cr.text_extents(' '.join(words[k:])).x_advance))
                lines = [' '.join(words[:best]), ' '.join(words[best:])]
            widest = max(cr.text_extents(l).x_advance for l in lines)
            if widest > W * 0.82: fs *= W * 0.82 / widest; cr.set_font_size(fs)
            y = H * (0.25 if W < H else 0.2)
            bh = fs * 1.1 * len(lines) + fs * 0.9   # dark band so the hook reads on any photo
            g = cairo.LinearGradient(0, y - fs * 1.3, 0, y - fs * 1.3 + bh)
            g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(0.25, 0, 0, 0, 0.6 * a); g.add_color_stop_rgba(0.75, 0, 0, 0, 0.6 * a); g.add_color_stop_rgba(1, 0, 0, 0, 0)
            cr.rectangle(0, y - fs * 1.3, W, bh); cr.set_source(g); cr.fill()
            for k, l in enumerate(lines):
                e = cr.text_extents(l); x = (W * (0.94 if W < H else 1.0) - e.x_advance) / 2
                cr.move_to(x, y); cr.text_path(l); cr.set_source_rgba(0, 0, 0, 0.9 * a); cr.set_line_width(fs * 0.12); cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.stroke_preserve()
                cr.set_source_rgba(*((0.97, 0.93, 0.84) if k == 0 else (0.93, 0.25, 0.2)), a); cr.fill(); y += fs * 1.1
        if chunks: draw_caps(cr, t)
        surf.flush(); return surf

    if arg('--still'):
        os.makedirs(os.path.join(proj, 'review'), exist_ok=True)
        for tv in [float(v) for v in arg('--still').split(',')]:
            p = os.path.join(proj, 'review', f'stills_{tv:06.2f}.png'); frame(tv).write_to_png(p); print('still ->', p)
        return
    out = os.path.join(proj, arg('--out', 'video.mp4')); pic = out + '.picture.mp4'
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-maxrate', '12M', '-bufsize', '24M', '-pix_fmt', 'yuv420p', pic], stdin=subprocess.PIPE)
    st = time.time(); n_all = int(END * FPS)
    for n in range(n_all):
        ff.stdin.write(bytes(frame(n / FPS).get_data()))
        if n % 300 == 0: print(f'  frame {n}/{n_all}  {time.time() - st:.0f}s', flush=True)
    ff.stdin.close(); ff.wait()
    vo = S.get('audio'); mu = S.get('music')
    ins, fc = ['-i', pic], []
    if vo: ins += ['-i', os.path.join(proj, vo)]
    if mu: ins += ['-stream_loop', '-1', '-i', os.path.join(proj, mu)]
    if vo and mu:
        lvl = S.get('music_level', 0.18)
        cmd = [*ins, '-filter_complex', f'[2:a]volume={lvl}[m];[1:a][m]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5[a]', '-map', '0:v', '-map', '[a]']
    elif vo or mu: cmd = [*ins, '-map', '0:v', '-map', '1:a', '-af', 'loudnorm=I=-14:TP=-1.5']
    else: cmd = [*ins, '-map', '0:v']
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *cmd, '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-t', f'{END:.2f}', out], check=True)
    os.remove(pic); print('->', out)

if __name__ == '__main__':
    main()
