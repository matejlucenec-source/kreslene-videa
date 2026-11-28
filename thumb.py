#!/usr/bin/env python3
"""YouTube thumbnail (1280x720): big 2-4 word text, the mascot with a strong face, one or two emoji stickers.

    python3 thumb.py --text "YOUR BRAIN CHEATS" --emoji "🧠,🤣" --expr wow --bg "#ff4d6d" --shirt "#1fd5ff" --out thumb.png [--accent "#ffbe0b"]
Rules (packaging): text <= 4 words and different from the title, one focal object, faces big, high contrast, readable at phone size.
"""
import os, sys, math
import cairo
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import render as R

def arg(n, d=None):
    a = sys.argv; return a[a.index(n) + 1] if n in a else d

def main():
    W, H = 1280, 720
    text, emo = arg('--text', 'WHY?'), [e for e in arg('--emoji', '🧠').split(',') if e]
    bg, acc, out = arg('--bg', '#ff4d6d'), arg('--accent', '#ffbe0b'), arg('--out', 'thumb.png')
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cr = cairo.Context(s)
    g = cairo.RadialGradient(W * 0.6, H * 0.5, 50, W * 0.6, H * 0.5, W * 0.8); g.add_color_stop_rgba(0, *R.mix(bg, 1.25)); g.add_color_stop_rgba(1, *R.mix(bg, 0.7))
    cr.set_source(g); cr.paint()
    cr.save(); cr.translate(W * 0.72, H * 0.55)
    for i in range(16): cr.move_to(0, 0); cr.arc(0, 0, W, i * math.pi / 8, i * math.pi / 8 + math.pi / 16); cr.close_path()
    cr.set_source_rgba(1, 1, 1, 0.12); cr.fill(); cr.restore()
    # emoji stickers on the right, the first one big
    for k, e in enumerate(emo[:2]):
        sz = 380 if k == 0 else 210; x, y = (W * 0.72, H * 0.52) if k == 0 else (W * 0.9, H * 0.8)
        R.blit_center(cr, R.emoji_surface(e, sz), x, y, sz, math.radians(-8 if k == 0 else 10), key=('t', e, sz), border_frac=0.07)
    # the mascot bottom-left, big face
    R.draw_mascot(cr, W * 0.2, H * 0.62, 125, {'shirt': arg('--shirt', '#1fd5ff'), 'hair': '#2b1a12'}, 0.3, 0.0, arg('--expr', 'wow'), arg('--pose', 'up'))
    # the words, stacked, top-left, two colours
    words = text.upper().split(); lines = [' '.join(words[:2]), ' '.join(words[2:])] if len(words) > 2 else [text.upper()]
    R.set_font(cr, 10); size = 150
    for line in lines:
        cr.set_font_size(size)
        while cr.text_extents(line).x_advance > W * 0.62 and size > 60: size -= 4; cr.set_font_size(size)
    y = 150
    for i, line in enumerate([l for l in lines if l]):
        cr.set_font_size(size); x = 50
        cr.move_to(x + 8, y + 10); cr.text_path(line); cr.set_source_rgba(0, 0, 0, 0.45); cr.fill()
        cr.move_to(x, y); cr.text_path(line); cr.set_source_rgba(*R.INK, 1); cr.set_line_width(size * 0.22); cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.stroke_preserve()
        cr.set_source_rgba(*R.hexc('#ffffff' if i == 0 else acc)); cr.fill(); y += size * 1.05
    s.write_to_png(out); print(out)

if __name__ == '__main__':
    main()
