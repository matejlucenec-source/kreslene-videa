#!/usr/bin/env python3
"""Vertical cover (1080x1920) for a Short on Instagram / TikTok, and the Short with that cover as its last 0.6 s frame.

    python3 cover.py --l1 "YOUR CAT" --l2 "HEARS THIS" --tag "...you can't" --emoji "🐭,🎶" --bg "#2b1d6e" --shirt "#1fd5ff" --accent "#ffbe0b" --out cover.png [--short short.mp4]
Everything important sits inside the centre 3:4 crop (y 240-1680) that the Instagram grid shows.
With --short it also writes <short>_cover.mp4 (pick the last frame as the cover where the app cannot upload an image).
"""
import os, sys, subprocess, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import render as R
def arg(n, d=None):
    a = sys.argv; return a[a.index(n) + 1] if n in a else d

def main():
    W, H = 1080, 1920; out = arg('--out', 'cover.png'); emo = [e for e in arg('--emoji', '❓').split(',') if e]
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cr = cairo.Context(s)
    R.draw_bg(cr, {'bg': arg('--bg', '#2b1d6e'), 'pattern': 'rays', '_i': 5, 'sparkles': True}, W, H, 1.3)
    ctx = {'W': W, 'H': H, 'mascots': {'host': {}}, 'mouth': lambda t: 0.0, 'cur_sent': lambda t: 0, 'accent': lambda it: '#ffbe0b'}
    def item(**k): k.setdefault('_in', -10); k.setdefault('_out', 1e9); k.setdefault('float', False); R.draw_item(cr, k, 5.0, ctx)
    item(type='emoji', e=emo[0], x=0.42, y=0.5, s=0.46, rot=-6)
    if len(emo) > 1: item(type='emoji', e=emo[1], x=0.74, y=0.38, s=0.18, rot=10)
    R.draw_mascot(cr, W * 0.76, H * 0.62, 95, {'shirt': arg('--shirt', '#1fd5ff'), 'hair': '#2b1a12'}, 0.3, 0.0, arg('--expr', 'wow'), 'up')
    y = 420
    for txt, col in ((arg('--l1', ''), '#ffffff'), (arg('--l2', ''), arg('--accent', '#ffbe0b'))):
        if not txt: continue
        R.set_font(cr, 10); size = 170; cr.set_font_size(size)
        while cr.text_extents(txt).x_advance > W * 0.88: size -= 4; cr.set_font_size(size)
        x = (W - cr.text_extents(txt).x_advance) / 2
        cr.move_to(x + 9, y + 12); cr.text_path(txt); cr.set_source_rgba(0, 0, 0, 0.45); cr.fill()
        cr.move_to(x, y); cr.text_path(txt); cr.set_source_rgba(*R.INK, 1); cr.set_line_width(size * 0.22); cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.stroke_preserve()
        cr.set_source_rgba(*R.hexc(col)); cr.fill(); y += size * 1.05
    if arg('--tag'): R.draw_text(cr, arg('--tag'), W * 0.36, H * 0.77, 66, '#1b1712', box='#ffffff')
    s.write_to_png(out); print(out)
    if arg('--short'):
        src = arg('--short'); clip = out + '.clip.mp4'; dst = src[:-4] + '_cover.mp4'
        run = lambda *a: subprocess.run(['ffmpeg', '-v', 'error', '-y', *a], check=True)
        run('-loop', '1', '-t', '0.6', '-i', out, '-f', 'lavfi', '-t', '0.6', '-i', 'anullsrc=r=48000:cl=stereo', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-shortest', clip)
        run('-i', src, '-i', clip, '-filter_complex', '[0:v]setsar=1,fps=30[v0];[1:v]setsar=1,fps=30[v1];[0:a]aformat=sample_rates=48000:channel_layouts=stereo[a0];[1:a]aformat=sample_rates=48000:channel_layouts=stereo[a1];[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]',
            '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', dst)
        os.remove(clip); print(dst)

if __name__ == '__main__':
    main()
