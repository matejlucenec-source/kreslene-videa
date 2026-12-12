#!/usr/bin/env python3
"""Hard quality check before ANY video is handed over (owner, 2026-12-05: "the agent must check its own work").

    python3 qa_check.py videos/<slug>_<lang> --video <final.mp4> [--deliver odovzdanie/<date>/<slug>_<lang>]

Measures the things the owner rejected in the first Codex "what if" Shorts, and fails (exit 1) when they are wrong:
  1. Speech too fast / too many words: words per second of the voice-over, word count of a Short.
  2. Same 2-3 pictures over and over: identical scene set-ups (by item types), repeated frames in the final video.
  3. No real drawn picture: scenes built only from plain shapes / sets with no story prop.
  4. Wrong format / length.
It also writes review/kontrola.jpg (a frame every 2 s of the FINAL video). The agent must open that sheet and look at it
before handing over; the numbers alone do not prove the video is good.
Only when everything passes does it write KONTROLA_OK into the --deliver folder. telegram_send.py package and the hand-over
task refuse folders without KONTROLA_OK.
"""
import argparse, json, os, subprocess, sys, glob, tempfile
from collections import Counter

# Item types that are not a story picture on their own (sets, plain shapes, text, the host, overlays).
GENERIC = {'shape', 'mascot', 'text', 'emoji', 'img', 'punch', 'subbutton', 'caption', 'sky', 'room', 'hills', 'space',
           'sea', 'city', 'road', 'desk', 'pine', 'house', 'arrow', 'label', 'title', 'countdown', 'bigtext', 'grass', 'building', 'tree', 'cabin', 'draw'}
MAX_WPS = {'en': 2.9, 'sk': 2.7}          # spoken words per second (CLAUDE.md: about 2.7 w/s)
SHORT_WORDS = (65, 125)                    # 25-45 s Short, target 30-40 s (CLAUDE.md VIRAL RULES A)


def ffprobe(path):
    r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries',
                        'stream=width,height:format=duration', '-of', 'json', path], capture_output=True, text=True)
    j = json.loads(r.stdout or '{}')
    st = (j.get('streams') or [{}])[0]
    return st.get('width'), st.get('height'), float(j.get('format', {}).get('duration', 0))


def frames(path, every, w=48, h=27):
    """Small grey frames every `every` seconds (for repeat detection)."""
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-vf', f'fps=1/{every},scale={w}:{h},format=gray',
                        '-f', 'rawvideo', '-'], capture_output=True)
    b = r.stdout
    n = len(b) // (w * h)
    return [b[i * w * h:(i + 1) * w * h] for i in range(n)]


def diff(a, b):
    return sum(abs(x - y) for x, y in zip(a, b)) / len(a)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('project')
    ap.add_argument('--video', required=True)
    ap.add_argument('--deliver')
    ap.add_argument('--lang')
    ap.add_argument('--explainer60', action='store_true', help='giant-thing explainer Short up to 60 s, ONLY with the owner\'s OK (CLAUDE.md H)')
    ap.add_argument('--series', help='pribehobox / storybox / gni / naucime / quietly')
    a = ap.parse_args()
    P = a.project.rstrip('/')
    lang = a.lang or ('sk' if P.endswith('_sk') else 'en')
    fails, warns, info = [], [], []

    stills_mode = not os.path.exists(os.path.join(P, 'scenes.json')) and os.path.exists(os.path.join(P, 'stills.json'))
    if stills_mode:   # Quietly Legendary documentary from still pictures (stills.py): no drawn scenes; check pictures + output
        st = json.load(open(os.path.join(P, 'stills.json')))
        sc = {'format': st.get('format', 'long'), 'scenes': []}
        imgs = Counter(x['img'] for x in st['shots'])
        info.append(f'stills: {len(st["shots"])} zaberov, {len(imgs)} roznych obrazkov, najcastejsi {imgs.most_common(1)[0][1]}x')
        if len(imgs) < 12:
            fails.append(f'malo roznych obrazkov: {len(imgs)} (aspon 12 pre dokument)')
        if max(x['dur'] for x in st['shots']) > 25:
            fails.append('niektory zaber trva viac ako 25 s')
    else:
        sc = json.load(open(os.path.join(P, 'scenes.json')))
    fmt = sc.get('format', 'long')
    short = fmt == 'short'
    scenes = sc['scenes']

    series = a.series or ('pribehobox' if os.path.basename(P).startswith(('whatif', 'coak', 'pribeh')) else '')
    if series == 'pribehobox':
        hosts = [m for m in (sc.get('mascots') or {})] if isinstance(sc.get('mascots'), dict) else []
        used = any(i.get('type') == 'mascot' and i.get('who', 'host') == 'host' for s in scenes for i in s.get('items', []))
        if used or 'host' in hosts:
            fails.append('Pribehobox nema mat Noriho ani inu hlavnu postavu-moderatora (majitel 2026-12-05): '
                         'znazorni samotnu situaciu; postavy len ked ich pribeh potrebuje (napr. clovek, ktory kope)')

    # 1. speech speed and length
    wj = glob.glob(os.path.join(P, 'audio', '*words.json'))
    if wj:
        words = json.load(open(wj[0]))
        n = len(words)
        span = (words[-1]['e'] - words[0]['s']) if n else 0
        # subtract pauses longer than 0.6 s (quiz pauses, beats) so only speech counts
        gaps = sum(max(0, words[i + 1]['s'] - words[i]['e'] - 0.6) for i in range(n - 1))
        wps = n / max(0.1, span - gaps)
        info.append(f'hlas: {n} slov, {wps:.2f} slov/s (limit {MAX_WPS[lang]})')
        if wps > MAX_WPS[lang]:
            fails.append(f'hlas je prirychly: {wps:.2f} slov/s > {MAX_WPS[lang]}. Skrat text (nie zrychlit hlas), '
                         f'--grate max 1.05 EN / 1.0 SK')
        sw = (SHORT_WORDS[0], 165) if a.explainer60 else SHORT_WORDS
        if short and not (sw[0] <= n <= sw[1]):
            fails.append(f'Short ma {n} slov, ma mat {sw[0]}-{sw[1]} (25-45 s, cieľ 30-40 s; --explainer60 len so suhlasom majitela)')
        # VIRAL RULES (CLAUDE.md, owner 2026-12-11): hook on the first word, no intro, no subscribe ask in Shorts, one CTA
        text = ' '.join(w.get('w', w.get('word', '')) for w in words).lower()
        if n and words[0]['s'] > 0.6:
            fails.append(f'prve slovo zacina az v {words[0]["s"]:.1f} s: hook musi zacat hned (max 0.6 s)')
        for bad in ('welcome back', 'thanks for watching', 'vitajte spat', 'vitaj spat', 'dakujem za pozretie', 'hi, i', 'ahoj, som'):
            if bad in text:
                fails.append(f'zakazana fraza "{bad}" (intro/outro bez hodnoty, VIRAL RULES B/D)')
        if short:
            for bad in ('subscribe', 'follow for', 'follow us', 'daj odber', 'odoberaj', 'sleduj nas', 'like and share', 'tag a friend'):
                if bad in text:
                    fails.append(f'Short obsahuje "{bad}": v Shorte ziadna vyzva na odber (VIRAL RULES D: most na dlhe video, send/save alebo slucka)')
    else:
        fails.append('chyba audio/*words.json (hlas nebol zarovnany Whisperom)')

    # 2. + 3. scene variety and real drawn props
    if short and any(i.get('type') == 'subbutton' for s_ in scenes for i in s_.get('items', [])):
        fails.append('Short ma subbutton gag: v Shortoch ziadna vyzva na odber (VIRAL RULES D)')
    if stills_mode: scenes = [{'items': [{'type': f'photo{i}'}]} for i in range(5)]   # sets/props checks do not apply to photo documentaries
    sigs, bare = [], 0
    shape_items = all_items = 0
    for s in scenes:
        # a pre-rendered 3D shot ('clip') is its own picture: the set-up is told apart by which shot it plays
        types = [i.get('type', '?') + (':' + os.path.basename(str(i.get('dir', '')).rstrip('/')) if i.get('type') == 'clip' else '')
                 for i in s.get('items', [])]
        all_items += len(types)
        shape_items += types.count('shape')
        story = sorted(set(t for t in types if t not in GENERIC))
        if not story:
            bare += 1
        sigs.append(tuple(sorted(set(types) - {'mascot', 'text', 'emoji', 'img', 'subbutton', 'punch'})))
    c = Counter(sigs)
    distinct = len(c)
    info.append(f'scen: {len(scenes)}, roznych zostav: {distinct}, scen bez kresleneho rekvizitu: {bare}, '
                f'plochych tvarov: {shape_items}/{all_items}')
    top, top_n = c.most_common(1)[0]
    if top_n > 3:
        fails.append(f'ta ista zostava sceny sa opakuje {top_n}x ({", ".join(top) or "prazdna"}); max 3x')
    if distinct < max(4, round(len(scenes) * 0.6)):
        fails.append(f'malo roznych scen: {distinct} z {len(scenes)} (treba aspon 60 % roznych)')
    if bare > len(scenes) * 0.25:
        fails.append(f'{bare} z {len(scenes)} scen nema ziadny kresleny rekvizit z props.py (len pozadie/tvary/Nori)')
    if all_items and shape_items / all_items > 0.35:
        fails.append(f'obraz je hlavne z plochych tvarov ({shape_items}/{all_items} poloziek su "shape"); '
                     f'nakresli rekvizity do props.py')
    for i in range(1, len(sigs)):
        if sigs[i] == sigs[i - 1] and scenes[i].get('cam') == scenes[i - 1].get('cam'):
            warns.append(f'scena {i} vyzera ako {i-1} (rovnaka zostava aj kamera)')

    # 4. final file
    if not os.path.exists(a.video):
        fails.append(f'chyba video {a.video}')
    else:
        w, h, dur = ffprobe(a.video)
        info.append(f'video: {w}x{h}, {dur:.1f} s')
        if short and (w, h) != (1080, 1920):
            fails.append(f'Short ma byt 1080x1920, je {w}x{h}')
        if short and not (24 <= dur <= (61 if a.explainer60 else 46)):
            fails.append(f'Short ma {dur:.1f} s, ma mat 25-45 s (ciel 30-40 s)')
        if not short and dur < 300:
            warns.append(f'dlhe video ma len {dur/60:.1f} min')
        # repeated pictures in the real output: a frame every 2 s compared with all non-neighbouring earlier frames
        fr = frames(a.video, 2)
        rep = 0
        for i in range(2, len(fr)):
            if min(diff(fr[i], fr[j]) for j in range(0, i - 1)) < 6:
                rep += 1
        share = rep / max(1, len(fr) - 2)
        info.append(f'opakovane obrazy vo videu: {rep}/{max(1, len(fr) - 2)} ({share:.0%})')
        if share > 0.35:
            fails.append(f'{share:.0%} zaberov je skoro rovnakych ako skorsie zabery (dookola tie iste obrazy); max 35 %')
        # v2 (2026-12-06, idea from claude-video-2 scripts/pacing_check.py, MIT): pacing measured from the pixels, 0.1 s steps,
        # captions masked out (they always change). A 'change' = more than 0.4 % of pixels move by more than 14 levels.
        cw, ch = (54, 96) if short else (96, 54)
        r = subprocess.run(['ffmpeg', '-v', 'error', '-i', a.video, '-vf', f'fps=10,scale={cw}:{ch},format=gray', '-f', 'rawvideo', '-'], capture_output=True)
        fb = r.stdout; n10 = len(fb) // (cw * ch); cap = (int(ch * 0.45), int(ch * 0.62)) if short else (int(ch * 0.8), ch)
        def changed(i):
            x0, x1 = fb[(i - 1) * cw * ch:i * cw * ch], fb[i * cw * ch:(i + 1) * cw * ch]; c = 0; tot = 0
            for row in range(ch):
                if cap[0] <= row < cap[1]: continue
                for q in range(row * cw, (row + 1) * cw):
                    tot += 1; c += abs(x0[q] - x1[q]) > 14
            return c / max(1, tot) > 0.004
        gap = best = 0; best_at = 0
        for i in range(1, n10):
            gap = 0 if changed(i) else gap + 1
            if gap > best: best, best_at = gap, i
        info.append(f'najdlhsie miesto bez pohybu: {best / 10:.1f} s (pri {best_at / 10:.1f} s)')
        if best / 10 > 1.2:
            fails.append(f'obraz stoji {best / 10:.1f} s (pri {best_at / 10:.1f} s); nieco sa ma hybat aspon kazdu 1 s (VIDEO_MAKER.md)')
        if short and n10 > 3:   # loop seam: last -> first frame jump vs a normal step
            def d(i, j): return sum(abs(fb[i * cw * ch + q] - fb[j * cw * ch + q]) for q in range(cw * ch)) / (cw * ch)
            steps = sorted(d(i, i - 1) for i in range(1, n10, max(1, n10 // 40)))
            seam = d(0, n10 - 1); med = steps[len(steps) // 2] or 1
            info.append(f'slučka Shortu: skok koniec->zaciatok {seam:.1f} (bezny krok {med:.1f})')
            if seam > med * 6: warns.append('koniec Shortu sa vizualne nenapaja na zaciatok (slučka je vidiet)')
        # contact sheet for the agent's own visual check
        os.makedirs(os.path.join(P, 'review'), exist_ok=True)
        sheet = os.path.join(P, 'review', 'kontrola.jpg')
        cols = 8 if short else 6
        rows = max(1, int(dur // 2) // cols + 1)
        tw = 200 if short else 320
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', a.video, '-vf',
                        f'fps=1/2,scale={tw}:-2,tile={cols}x{rows}:padding=4:color=white', '-frames:v', '1',
                        '-q:v', '4', sheet])
        info.append(f'pozri si: {sheet} (zaber kazde 2 s)')

    rep_txt = '\n'.join(['KONTROLA: ' + ('PRESLA' if not fails else 'NEPRESLA'), ''] + info +
                        [''] + ['CHYBA  ' + f for f in fails] + ['POZOR  ' + x for x in warns])
    open(os.path.join(P, 'review', 'kontrola.txt'), 'w').write(rep_txt + '\n')
    print(rep_txt)
    if a.deliver:
        okf = os.path.join(a.deliver, 'KONTROLA_OK')
        if fails:
            if os.path.exists(okf):
                os.remove(okf)
        else:
            open(okf, 'w').write(rep_txt + '\n')
    sys.exit(1 if fails else 0)


if __name__ == '__main__':
    main()
