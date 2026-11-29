#!/usr/bin/env python3
"""Printable activity pack (PDF, US Letter) for parents: coloring pages, guess-the-animal cards, worksheets.

    python3 products/pack.py --title "Farm Animals" --animals "🐄:COW,🐖:PIG,🐑:SHEEP,🐔:HEN,🐴:HORSE,🦆:DUCK" --out farm_pack.pdf
Line art is traced from Twemoji (CC-BY 4.0, credited on the last page). The fox host of StoryBox is Finn.
"""
import os, sys, io, math, random
import cairo, cairosvg
from PIL import Image, ImageFilter, ImageOps, ImageChops
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
EMO = os.path.join(ROOT, 'assets', 'twemoji', 'assets', 'svg')
W, H = 612, 792   # US Letter, points
INK = (0.1, 0.09, 0.08)

def arg(n, d=None):
    a = sys.argv; return a[a.index(n) + 1] if n in a else d

def emoji_png(e, px=1200):
    cps = [f'{ord(c):x}' for c in e]
    for name in ('-'.join(cps), '-'.join(c for c in cps if c != 'fe0f')):
        p = os.path.join(EMO, name + '.svg')
        if os.path.exists(p): return Image.open(io.BytesIO(cairosvg.svg2png(url=p, output_width=px, output_height=px))).convert('RGBA')
    raise SystemExit(f'no twemoji for {e}')

def line_art(e, px=1200):
    """Trace a coloring-book outline from the emoji's colour regions."""
    im = emoji_png(e, px); a = im.split()[3]
    pad = 40; big = Image.new('RGBA', (im.width + 2 * pad, im.height + 2 * pad), (255, 255, 255, 0)); big.paste(im, (pad, pad)); im = big; a = im.split()[3]
    flat = Image.new('RGB', im.size, 'white'); flat.paste(im, mask=a)
    q = flat.quantize(colors=10).convert('RGB')
    edges = q.filter(ImageFilter.FIND_EDGES).convert('L').point(lambda v: 255 if v > 20 else 0)
    outer = a.point(lambda v: 255 if v > 128 else 0).filter(ImageFilter.FIND_EDGES)
    edges = ImageOps.expand(edges.crop((4, 4, edges.width - 4, edges.height - 4)), 4, 0)   # drop the canvas border
    lines = ImageChops.lighter(edges, outer).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(1.2))
    out = Image.new('RGBA', im.size, (255, 255, 255, 0)); black = Image.new('RGBA', im.size, (26, 23, 20, 255))
    out.paste(black, mask=lines.point(lambda v: 255 if v > 90 else 0)); return out

def silhouette(e, px=900):
    im = emoji_png(e, px); s = Image.new('RGBA', im.size, (38, 42, 82, 255)); out = Image.new('RGBA', im.size, (0, 0, 0, 0)); out.paste(s, mask=im.split()[3]); return out

def plural(name):
    n = name.title(); return n if n in ('Sheep', 'Fish', 'Deer') else n + 's'

def place(cr, pil, cx, cy, w):
    buf = io.BytesIO(); pil.save(buf, 'PNG'); buf.seek(0); s = cairo.ImageSurface.create_from_png(buf)
    k = w / s.get_width(); cr.save(); cr.translate(cx - w / 2, cy - s.get_height() * k / 2); cr.scale(k, k); cr.set_source_surface(s, 0, 0); cr.paint(); cr.restore()

def text(cr, t, x, y, size, bold=True, color=INK, align='center', outline=False):
    cr.select_font_face('Poppins', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL); cr.set_font_size(size)
    w = cr.text_extents(t).x_advance; x0 = x - w / 2 if align == 'center' else x
    cr.move_to(x0, y); cr.text_path(t)
    if outline: cr.set_source_rgb(*INK); cr.set_line_width(size * 0.06); cr.stroke_preserve(); cr.set_source_rgb(1, 1, 1); cr.fill()
    else: cr.set_source_rgb(*color); cr.fill()

def frame(cr, title=None, color=(0.98, 0.62, 0.11)):
    cr.set_source_rgb(1, 1, 1); cr.paint()
    cr.set_source_rgb(*color); cr.set_line_width(6); cr.rectangle(24, 24, W - 48, H - 48); cr.stroke()
    cr.set_line_width(1.5); cr.rectangle(32, 32, W - 64, H - 64); cr.stroke()
    if title: text(cr, title, W / 2, 80, 30)
    text(cr, 'StoryBox Shorts', W / 2, H - 42, 10, bold=False, color=(0.5, 0.5, 0.5))

def main():
    title = arg('--title', 'Farm Animals'); out = arg('--out', 'pack.pdf')
    animals = [tuple(x.split(':')) for x in arg('--animals', '🐄:COW,🐖:PIG,🐑:SHEEP,🐔:HEN,🐴:HORSE,🦆:DUCK').split(',')]
    surf = cairo.PDFSurface(out, W, H); cr = cairo.Context(surf)
    # cover
    cr.set_source_rgb(1, 0.96, 0.88); cr.paint()
    logo = os.path.join(ROOT, 'assets', 'brand', 'logos', 'animals.png')
    if os.path.exists(logo): place(cr, Image.open(logo), W / 2, 230, 300)
    text(cr, title.upper(), W / 2, 450, 46, outline=True)
    text(cr, 'Coloring & Activity Pack', W / 2, 495, 24)
    text(cr, 'with Finn the Fox  ·  ages 3-6', W / 2, 530, 16, bold=False)
    for k, (e, _) in enumerate(animals):
        im = emoji_png(e, 300); place(cr, im, 90 + k * (W - 180) / max(1, len(animals) - 1), 610, 70)
    text(cr, f'{len(animals)} coloring pages  ·  {len(animals)} guessing cards  ·  2 worksheets', W / 2, 700, 13, bold=False)
    cr.show_page()
    # coloring pages
    for e, name in animals:
        frame(cr); text(cr, 'Color me!', W / 2, 78, 18, bold=False)
        place(cr, line_art(e), W / 2, 380, 470)
        text(cr, name, W / 2, 700, 64, outline=True); cr.show_page()
    # guessing cards: fronts (silhouettes) then backs (answers), 2 x 3 per page, cut along the dashed lines
    for side in ('front', 'back'):
        frame(cr, 'Who am I?' if side == 'front' else 'Answers (print on the back)')
        cw, ch = 250, 190
        for i, (e, name) in enumerate(animals[:6]):
            c, r = (i % 2, i // 2) if side == 'front' else (1 - i % 2, i // 2)   # mirrored so double-sided printing lines up
            x0, y0 = 50 + c * (cw + 12), 110 + r * (ch + 12)
            cr.set_dash([6, 4]); cr.set_source_rgb(0.6, 0.6, 0.6); cr.set_line_width(1); cr.rectangle(x0, y0, cw, ch); cr.stroke(); cr.set_dash([])
            if side == 'front': place(cr, silhouette(e), x0 + cw / 2, y0 + ch / 2 - 8, 130); text(cr, '?', x0 + cw - 22, y0 + 32, 28, color=(0.98, 0.62, 0.11))
            else: place(cr, emoji_png(e, 400), x0 + cw / 2, y0 + ch / 2 - 18, 110); text(cr, name, x0 + cw / 2, y0 + ch - 18, 22)
        cr.show_page()
    # worksheet 1: match each animal to its shadow
    frame(cr, 'Match the animal to its shadow'); pick = animals[:5]; shadows = pick[:]; random.Random(3).shuffle(shadows)
    for i, (e, _) in enumerate(pick):
        y = 160 + i * 115; place(cr, emoji_png(e, 300), 140, y, 85)
        cr.arc(205, y, 6, 0, 2 * math.pi); cr.set_source_rgb(*INK); cr.fill()
    for i, (e, _) in enumerate(shadows):
        y = 160 + i * 115; place(cr, silhouette(e, 300), W - 140, y, 85)
        cr.arc(W - 205, y, 6, 0, 2 * math.pi); cr.set_source_rgb(*INK); cr.fill()
    cr.show_page()
    # worksheet 2: count the animals
    frame(cr, 'How many can you count?'); rnd = random.Random(7); count = {}
    trio = animals[:3]; spots = []
    for e, name in trio:
        n = rnd.randint(2, 5); count[name] = n
        for _ in range(n):
            for _try in range(200):
                x, y = rnd.uniform(90, W - 90), rnd.uniform(140, 500)
                if all((x - a) ** 2 + (y - b) ** 2 > 75 ** 2 for a, b in spots): break
            spots.append((x, y)); place(cr, emoji_png(e, 240), x, y, 62)
    for i, (e, name) in enumerate(trio):
        y = 580 + i * 58; place(cr, emoji_png(e, 200), 170, y - 8, 44); text(cr, plural(name) + ':', 215, y, 20, align='left')
        cr.set_source_rgb(*INK); cr.set_line_width(2); cr.rectangle(380, y - 30, 60, 42); cr.stroke()
    cr.show_page()
    # credits
    frame(cr, 'Thank you!')
    for i, line in enumerate(['Made by StoryBox Shorts.', 'For personal and classroom use. Please do not resell or share the file.',
                              f'Answers, count page: ' + ', '.join(f'{plural(k)} {v}' for k, v in count.items()) + '.',
                              'Illustrations based on Twemoji by Twitter, Inc. and other contributors,', 'licensed under CC-BY 4.0 (creativecommons.org/licenses/by/4.0).']):
        text(cr, line, W / 2, 200 + i * 34, 13, bold=(i == 0))
    cr.show_page(); surf.finish(); print(out)

if __name__ == '__main__':
    main()
