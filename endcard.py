#!/usr/bin/env python3
"""Animated end card: the channel logo spins in, a line is spoken, a subscribe button gets tapped.

    python3 endcard.py <channel> <short|long>      channel: sk | en | animals
Writes assets/brand/endcards/<channel>_<format>.mp4 (made once, then appended to every video of that channel).
"""
import os, sys, math, json, subprocess, wave
import numpy as np, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, 'audio'))
import render as R

CH = {
 'sk': dict(logo='sk.png', bg=('#fff4dc', '#ffd27a'), ray='#ffffff', text='Sleduj nás pre viac videí!', button='ODBERAŤ', voice='sk-SK-Chirp3-HD-Puck', lang='sk', ink='#13254f', box='#ffffff'),
 'en': dict(logo='en.png', bg=('#06122e', '#0b2a5c'), ray='#1fd5ff', text='Follow us for more videos!', button='SUBSCRIBE', voice='en-US-Chirp3-HD-Charon', lang='en', ink='#ffffff', box='#0b2a5c'),
 'animals': dict(logo='animals.png', bg=('#d8f0ff', '#ffe3f1'), ray='#ffffff', text='More stories soon!', button='SUBSCRIBE', voice=None, lang='en', ink='#2b3a67', box='#ffffff'),
}

def speak(c, path):
    proj = os.path.join(HERE, 'assets', 'brand', 'endcards', 'tmp', c['lang'] + '_' + c['voice'].split('-')[-1]); os.makedirs(proj, exist_ok=True)   # own folder per voice: parallel runs once mixed up the SK/EN text
    json.dump([c['text']], open(os.path.join(proj, 'script.json'), 'w'), ensure_ascii=False)
    subprocess.run(['python3', os.path.join(HERE, 'voice.py'), proj, '--lang', c['lang'], '--voice', c['voice']], check=True, capture_output=True)
    os.replace(os.path.join(proj, 'audio', 'vo.wav'), path)

def main():
    ch, fmt = sys.argv[1], sys.argv[2]; c = CH[ch]
    W, H = (1080, 1920) if fmt == 'short' else (1920, 1080)
    out_dir = os.path.join(HERE, 'assets', 'brand', 'endcards'); os.makedirs(out_dir, exist_ok=True)
    vo = os.path.join(out_dir, f"{ch}_{(c['voice'] or 'none').split('-')[-1]}_voice.wav")
    if c['voice'] and not os.path.exists(vo): speak(c, vo)
    vdur = R.read_mono(vo, 48000).size / 48000 if c['voice'] else 0
    DUR = max(4.2, 0.6 + vdur + 1.4); TV = 0.6
    logo = cairo.ImageSurface.create_from_png(os.path.join(HERE, 'assets', 'brand', 'logos', c['logo']))
    short = W < H; L = (0.62 * W) if short else (0.42 * H)
    lx, ly = (W / 2, H * 0.36) if short else (W * 0.3, H * 0.5)
    tx, ty = (W / 2, H * 0.66) if short else (W * 0.69, H * 0.4)
    bx, by = (W / 2, H * 0.77) if short else (W * 0.69, H * 0.62)
    rs = np.random.RandomState(4); parts = [(rs.rand() * 2 * math.pi, 0.6 + rs.rand() * 0.8, rs.choice(R.ACCENTS), 4 + rs.rand() * 8) for _ in range(46)]
    def frame(t):
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cr = cairo.Context(s)
        g = cairo.LinearGradient(0, 0, W, H); g.add_color_stop_rgba(0, *R.hexc(c['bg'][0])); g.add_color_stop_rgba(1, *R.hexc(c['bg'][1])); cr.set_source(g); cr.paint()
        cr.save(); cr.translate(lx, ly); cr.rotate(t * 0.35)
        for i in range(20): cr.move_to(0, 0); cr.arc(0, 0, max(W, H), i * math.pi / 10, i * math.pi / 10 + math.pi / 20); cr.close_path()
        cr.set_source_rgba(*R.hexc(c['ray'], 0.18)); cr.fill(); cr.restore()
        u = R.back_out(t / 0.7, 1.6); spin = (1 - R.ease_out(t / 0.7)) * -2 * math.pi
        pulse = 1 + 0.03 * math.sin(t * 4) * R.smooth((t - 0.8) / 0.4)
        # glow ring
        for k in range(6):
            cr.arc(lx, ly, L / 2 * u * pulse + k * L * 0.012, 0, 2 * math.pi); cr.set_source_rgba(*R.hexc(c['ray'], 0.16 - k * 0.025)); cr.set_line_width(L * 0.014); cr.stroke()
        cr.save(); cr.translate(lx, ly); cr.rotate(spin); sc = max(0.001, L * u * pulse / logo.get_width()); cr.scale(sc, sc)
        cr.set_source_surface(logo, -logo.get_width() / 2, -logo.get_height() / 2); cr.paint(); cr.restore()
        if 0.55 < t < 2.2:   # confetti burst out of the logo
            d = t - 0.55
            for a, sp, col, sz in parts:
                r = L * 0.5 + d * sp * L * 0.9; x, y = lx + math.cos(a) * r, ly + math.sin(a) * r + d * d * L * 0.4
                cr.save(); cr.translate(x, y); cr.rotate(a + d * 8); cr.rectangle(-sz, -sz / 2, sz * 2, sz); cr.set_source_rgba(*R.hexc(col, max(0, 1 - d / 1.65))); cr.fill(); cr.restore()
        v = R.back_out((t - TV) / 0.4, 2.2)
        if v > 0.001:
            cr.save(); cr.translate(tx, ty + (1 - min(1, v)) * H * 0.05); cr.scale(v, v); cr.translate(-tx, -ty)
            R.draw_text(cr, c['text'], tx, ty, (0.07 * W) if short else (0.045 * W), c['ink'] if c['box'] != '#ffffff' else '#1b1712', maxw=(0.85 * W) if short else (0.5 * W), box=c['box']); cr.restore()
        tb = TV + 0.5; bv = R.back_out((t - tb) / 0.35, 2.4)
        if bv > 0.001:
            tap = 2.0 + vdur * 0.4; pressed = tap <= t < tap + 0.18; done = t >= tap
            bw, bh = (0.5 * W, 0.075 * H) if short else (0.24 * W, 0.11 * H)
            cr.save(); cr.translate(bx, by); s2 = bv * (0.93 if pressed else 1); cr.scale(s2, s2)
            R.round_rect(cr, -bw / 2 + 6, -bh / 2 + 9, bw, bh, bh * 0.3); cr.set_source_rgba(0, 0, 0, 0.25); cr.fill()
            R.round_rect(cr, -bw / 2, -bh / 2, bw, bh, bh * 0.3); cr.set_source_rgba(*R.hexc('#9aa3ad' if done else '#ff2d2d')); cr.fill_preserve(); R.ink_stroke(cr, bh * 0.06)
            R.draw_text(cr, c['button'], 0, 0, bh * 0.42, '#ffffff', shadow=False)
            bell = R.emoji_surface('🔔', bh * 0.9); R.blit_center(cr, bell, bw / 2 + bh * 0.2, -bh * 0.45, bh * 0.75, math.sin(t * 14) * 0.3 * (1 if done else 0), key=('bell', int(bh)))
            cr.restore()
            if tap - 0.6 < t < tap + 0.7:   # a finger taps it
                k = R.smooth((t - (tap - 0.6)) / 0.6); hand = R.emoji_surface('👆', bh * 1.2)
                R.blit_center(cr, hand, bx + bw * 0.3, by + bh * (1.6 - 0.9 * k) + (6 if pressed else 0), bh * 1.0, key=('hand', int(bh)))
        fade = R.smooth((t - (DUR - 0.35)) / 0.35)
        if fade > 0: cr.set_source_rgba(0, 0, 0, fade); cr.paint()
        return s
    out = os.path.join(out_dir, f'{ch}_{fmt}.mp4'); silent = out + '.v.mp4'
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', silent], stdin=subprocess.PIPE)
    for n in range(int(DUR * 30)): ff.stdin.write(bytes(frame(n / 30).get_data()))
    ff.stdin.close(); ff.wait()
    from dsp import SR
    import sfx_lib
    n = int(DUR * SR); buf = np.zeros((2, n), np.float32)
    stg = R.read_mono(os.path.join(HERE, 'assets', 'brand', 'sting.wav'), SR); buf[:, :min(n, len(stg))] += stg[:n] * 0.5
    if c['voice']:
        v = R.read_mono(vo, SR); i = int(TV * SR); m = min(len(v), n - i); buf[:, i:i + m] += v[:m]
    tap = 2.0 + vdur * 0.4
    for tt, name, gain in [(0.55, 'pop', 0.3), (TV + 0.5, 'pop', 0.25), (tap, 'ding', 0.3)]:
        x = sfx_lib.render(name).astype(np.float32); i = int(tt * SR); m = min(x.shape[1], n - i); buf[:, i:i + m] += x[:, :m] * gain
    aw = out + '.a.wav'
    with wave.open(aw, 'wb') as f:
        f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((np.clip(buf.T, -1, 1) * 32767).astype(np.int16).tobytes())
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', silent, '-i', aw, '-af', 'loudnorm=I=-14:TP=-1.5', '-ar', '48000', '-ac', '2', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', out], check=True)
    os.remove(silent); os.remove(aw); print(out, f'{DUR:.1f}s')

if __name__ == '__main__':
    main()
