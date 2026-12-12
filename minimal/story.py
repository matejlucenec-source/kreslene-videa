"""story.py: render one Príbehobox (SK) / Nowmation (EN) Short in the minimal-documentary look from an item JSON.

    python3 story.py item.json outdir [--still t1,t2,..] [--novoice]

ITEM (one per language; both languages share the same beats/scene plan, only say/tts/badge text differ):
{ "channel": "pribehobox"|"nowmation", "lang": "sk"|"en", "title": "...", "voice": optional Google voice,
  "music": {"mood": "dark"|"warm"|"tense", "seed": 7},
  "cover": ["line 1", "line 2"], "kicker": "small line above the cover title",
  "beats": [ {                       # ONE beat = ONE spoken sentence (5-14 words)
      "say": "text shown in captions", "tts": "optional phonetic version for the voice",
      "bg": "lab"|"dark"|"night"|"dusk"|"blood"|"room",
      "cast": [ {"who": "person|mouse|rat|cat|dog|monkey|bird|hen", "x": 0.5, "size": 1.0, "color": "orange|white|blue|green|pink|grey|brown|yellow|red|purple",
                 "face": "neutral|happy|sad|worried|scared|sleep|angry", "do": "idle|run|jump|shiver|peck|flap|nod|throw",
                 "facing": 1|-1, "sit": false, "count": 1, "at": 0, "glow": false} ],
      "table": false,                 # a table in front of the cast (people sit behind it)
      "props": [ {"kind": "card|cage|bowl|water|door|button|bars|counter|phone|clock|coins|bulb|box|heart|quote|bubble",
                  "x": 0.5, "y": 0.6, "size": 1.0, "at": "word" or seconds, ...kind options...} ],
         # bubble: {"text": "A", "over": <cast index>, "color": "red"}; quote: {"lines": ["..", ".."], "author": "Name"};
         # counter: {"value": "75 %", "sub": "..."}; bars: {"values": [4,1], "labels": ["..",".."], "colors": ["red","green"]}
      "badge": {"label": "small grey text", "value": "BIG", "color": "green|red|yellow|white", "at": "word"},
      "cam": "push"|"pull"|"still" } ] }
"""
import sys, os, json, math, subprocess, shutil, re
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from mini import *
import cast as CA
from music import make as make_music, write as write_wav

BADGE_COL = {'green': GREEN, 'red': RED, 'yellow': YEL, 'white': INK, 'orange': ORANGE}
VOICE = {'pribehobox': 'gemini:Algieba', 'nowmation': 'gemini:Algenib'}   # owner 2026-12-12 19:08: Algieba SK, Algenib EN, faster
FALLBACK = {'pribehobox': 'sk-SK-Chirp3-HD-Charon', 'nowmation': 'en-US-Chirp3-HD-Algenib'}
STYLE = {'sk': ('Rozprávaj po slovensky ako napínavý rozprávač príbehov na sociálnych sieťach: svižným, rýchlejším tempom, živo, s emóciou '
                'a napätím, krátke pauzy len pred dôležitými slovami, otázku na konci zvedavo, ako keď sa pýtaš kamaráta'),
         'en': ('Narrate like a gripping social-media storyteller: brisk, faster pace, lively and emotional, with suspense, short pauses '
                'only before key words; the final question curious and warm, like asking a friend')}
TEMPO = 1.06


def _norm(w): return re.sub(r"[^\w%]", '', w.lower())


def gemini_voice(item, proj, v):
    """ONE Gemini TTS request for the whole script (free quota), then Whisper word times mapped onto the script words."""
    import difflib, whisper, wave as _w
    sys.path.insert(0, os.path.dirname(HERE)); from voice import gemini_tts
    lang = item['lang']; beats = item['beats']
    spoken = '\n'.join((b.get('tts') or b['say']).strip() for b in beats)
    os.makedirs(os.path.join(proj, 'audio'), exist_ok=True)
    raw = os.path.join(proj, 'audio', 'gem_raw.wav'); vo = os.path.join(proj, 'audio', 'vo.wav')
    gemini_tts(spoken, v.split(':', 1)[1], raw, item.get('style') or STYLE[lang])
    # trim leading/trailing silence, speed up a little, keep pitch
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', raw, '-af', f'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,atempo={TEMPO}',
                    '-ar', '24000', '-ac', '1', vo], check=True)
    model = whisper.load_model('small' if lang == 'sk' else 'base')
    res = model.transcribe(vo, language=lang, word_timestamps=True)
    H = [(w['word'].strip(), w['start'], w['end']) for seg in res['segments'] for w in seg.get('words', [])]
    S = [(wd, i) for i, b in enumerate(beats) for wd in (b.get('tts') or b['say']).split()]
    C = [(wd, i) for i, b in enumerate(beats) for wd in b['say'].split()]
    sm = difflib.SequenceMatcher(None, [_norm(w) for w, _ in S], [_norm(h[0]) for h in H], autojunk=False)
    t = [None] * len(S)
    for a, bb, n in sm.get_matching_blocks():
        for k in range(n): t[a + k] = (H[bb + k][1], H[bb + k][2])
    total = H[-1][2] if H else 30.0
    known = [k for k, x in enumerate(t) if x]
    for k in range(len(S)):
        if t[k]: continue
        prv = max([j for j in known if j < k], default=None); nxt = min([j for j in known if j > k], default=None)
        t0 = t[prv][1] if prv is not None else 0.0; t1 = t[nxt][0] if nxt is not None else total
        lo = prv if prv is not None else -1; hi = nxt if nxt is not None else len(S)
        f0 = (k - lo) / (hi - lo); f1 = (k - lo + 1) / (hi - lo)
        t[k] = (t0 + (t1 - t0) * f0, t0 + (t1 - t0) * f1)
    # captions show 'say' words: spread each sentence's caption words over that sentence's spoken span
    words = []
    for i in range(len(beats)):
        span = [t[k] for k in range(len(S)) if S[k][1] == i]
        cap = [w for w, j in C if j == i]
        if not span or not cap: continue
        s0, s1 = span[0][0], span[-1][1]
        if len(span) == len(cap):
            words += [{'w': w, 's': round(float(a), 3), 'e': round(float(b2), 3), 'sent': i} for w, (a, b2) in zip(cap, span)]
        else:
            L = sum(len(w) + 2 for w in cap); acc = 0
            for w in cap:
                a = s0 + (s1 - s0) * acc / L; acc += len(w) + 2; words.append({'w': w, 's': round(float(a), 3), 'e': round(float(s0 + (s1 - s0) * acc / L), 3), 'sent': i})
    json.dump(words, open(os.path.join(proj, 'audio', 'vo.words.json'), 'w'), ensure_ascii=False)
    return words   # a little extra speed after synthesis (pitch kept); the owner wants it faster
VOICE_FX = ('asetrate=48000*0.955,aresample=48000,atempo=1.047,bass=g=4:f=110,equalizer=f=3500:t=q:w=1:g=2,'
            'acompressor=threshold=-20dB:ratio=3:attack=5:release=120:makeup=3,aecho=0.85:0.6:45|90:0.12|0.07')


class Story:
    def __init__(self, item, words):
        self.it = item; self.words = words; self.T = Timing(words); self.beats = item['beats']
        self.end = words[-1]['e'] + 0.35

    def at(self, i, v, default=0.0):
        S = self.T.S[i]
        if i == 0 and v in (None, 0, '0'): return -1.0   # hook: everything already on screen at frame 0
        if v is None: return S + default
        if isinstance(v, (int, float)): return S + float(v)
        return self.T.find(i, str(v)) - 0.05

    def beat_at(self, t):
        S = self.T.S; ks = [k for k in sorted(S) if S[k] <= t + 0.06]
        return ks[-1] if ks else 0

    def bg(self, c, name, t):
        if name == 'lab': lab(c, t)
        elif name in ('night', 'dusk', 'blood'): outdoor(c, t, name, moon=(790, 470, 105) if name != 'dusk' else (800, 430, 120))
        elif name == 'room': room(c, t)
        else: dark(c, (0.12, 0.12, 0.14))

    def draw(self, c, t):
        i = self.beat_at(t); b = self.beats[min(i, len(self.beats) - 1)]
        S = self.T.S; t0 = S[i]; t1 = S.get(i + 1, self.end); lt = t - t0; dur = max(0.5, t1 - t0)
        c.save()
        cam = b.get('cam', 'push'); z = 1.0 + (0.06 * lt / dur if cam == 'push' else (0.06 - 0.06 * lt / dur if cam == 'pull' else 0))
        if i > 0: z += 0.035 * (1 - ease(lt / 0.35))
        c.translate(W / 2, 1050); c.scale(z, z); c.translate(-W / 2, -1050)
        self.bg(c, b.get('bg', 'dark'), t)
        # props behind the cast (water, door, cage behind? cage in front)
        props = b.get('props', []) or []
        heads = []
        back_kinds = ('water', 'door', 'bars', 'counter', 'clock', 'bulb', 'phone', 'card', 'coins', 'box', 'bowl', 'button')
        for p in props:
            if p.get('kind') in back_kinds: self.prop(c, i, p, t)
        # cast
        for ci, a in enumerate(b.get('cast', []) or []):
            heads.append(self.actor(c, i, a, t))
        if b.get('table'): CA.table(c, W / 2, 1190, 1.0, t)
        for p in props:
            if p.get('kind') not in back_kinds: self.prop(c, i, p, t, heads)
        c.restore()
        bd = b.get('badge')
        if bd and bd.get('value'):
            k = 1.0 if i == 0 else pop(t, self.at(i, bd.get('at'), 0.15))
            badge(c, str(bd.get('label', ''))[:28], str(bd['value'])[:14], k, BADGE_COL.get(bd.get('color', 'yellow'), YEL))
        if i == 0 and self.it.get('hook_text'):
            self.headline(c, self.it['hook_text'])
        caption(c, self.words, t)
        if i > 0 and lt < 0.12: c.set_source_rgba(0, 0, 0, 0.5 * (1 - lt / 0.12)); c.paint()
        finish(c, t)

    def headline(self, c, lines):
        c.select_font_face('Fira Sans', 0, cairo.FONT_WEIGHT_BOLD)
        for j, ln in enumerate(lines[:2]):
            c.set_font_size(78); e = c.text_extents(ln); c.set_source_rgb(*(INK if j == 0 else RED))
            c.move_to(W / 2 - e.x_advance / 2, 520 + j * 92); c.show_text(ln)

    def actor(self, c, i, a, t):
        who = a.get('who', 'person'); n = max(1, min(12, int(a.get('count', 1)))); size = float(a.get('size', 1.0))
        c.new_path(); x0 = float(a.get('x', 0.5)) * W; k = 1.0 if i == 0 else pop(t, self.at(i, a.get('at'), 0.05))
        if k <= 0: return None
        ground = 1330 if not a.get('sit') else 1330
        spacing = min(200, 900 / n) * (size if n > 1 else 1)
        head = None
        for j in range(n):
            x = x0 + (j - (n - 1) / 2) * spacing
            y = ground + (1 - k) * 60
            tt = t + j * 0.37
            if who == 'person':
                sc = 0.9 * size * (0.8 if n > 4 else 1)
                if a.get('sit'): sc *= 0.75
                nod = max(0, math.sin(t * 6 + j)) * 12 if a.get('do') == 'nod' else 0
                head = person(c, x, y, sc, body=CA.col(a.get('color'), 'white'), face=a.get('face', 'neutral'), sit=a.get('sit', False),
                              t=tt, look=float(a.get('look', 0)), facing=int(a.get('facing', 1)), nod=nod,
                              glow=CA.col(a.get('color'), 'white') if a.get('glow') else None)
            else:
                fn = CA.ANIMALS.get(who, CA.mouse)
                sc = 1.05 * size * (0.75 if n > 4 else 1)
                fn(c, x, y, sc, t=tt, color=a.get('color'), face=a.get('face', 'neutral'), facing=int(a.get('facing', 1)), do=a.get('do', 'idle'),
                   look=float(a.get('look', 0)))
                head = y - 260 * sc
        return (x0, head)

    def prop(self, c, i, p, t, heads=()):
        c.new_path(); kind = p.get('kind'); k = 1.0 if i == 0 else pop(t, self.at(i, p.get('at'), 0.25))
        if k <= 0: return
        x = float(p.get('x', 0.5)) * W; y = float(p.get('y', 0.62)) * H; s = float(p.get('size', 1.0)) * (0.85 + 0.15 * k)
        # ACTION (owner 2026-12-12: "keď sa hovorí, že jedna dostane uhorku, má byť ukázané, že ju dostane"):
        # "to": [x, y] moves the prop there at "move_at" (word or seconds) along an arc ("arc" px), optional "spin" turns;
        # "gone_at": the prop shrinks away (eaten / taken); "hand": "left"|"right" = an experimenter's arm brings / holds it.
        rot = 0.0; moving = False; u = 0.0
        if p.get('to'):
            tm = self.at(i, p.get('move_at'), 0.5) if i or p.get('move_at') is not None else -1
            if i == 0 and p.get('move_at') is not None: tm = self.T.find(0, str(p['move_at'])) if isinstance(p['move_at'], str) else float(p['move_at'])
            u = ease((t - tm) / float(p.get('move_dur', 0.7)))
            x2, y2 = float(p['to'][0]) * W, float(p['to'][1]) * H
            moving = 0 < u < 1
            x, y = x + (x2 - x) * u, y + (y2 - y) * u - float(p.get('arc', 120)) * math.sin(math.pi * u)
            rot = float(p.get('spin', 0)) * 2 * math.pi * u
        if p.get('gone_at') is not None:
            tg = self.T.find(i, p['gone_at']) if isinstance(p['gone_at'], str) else self.T.S[i] + float(p['gone_at'])
            gk = 1 - ease((t - tg) / 0.35)
            if gk <= 0.01: return
            s *= gk
        if p.get('hand'):
            side = -1 if p['hand'] == 'left' else 1
            hold_end = (self.at(i, p.get('move_at'), 0.5) + float(p.get('move_dur', 0.7))) if p.get('to') and p.get('hand_drops', True) else 1e9
            ext = ease((t - (self.at(i, p.get('at'), 0.25) - 0.35)) / 0.35) * (1 - ease((t - hold_end) / 0.5))
            if ext > 0.01:
                sx = W / 2 + side * (W / 2 + 60); hx = sx + (x - sx + side * 40) * ext; hy = y + 30
                c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(56); c.set_source_rgb(0.92, 0.93, 0.95)
                c.move_to(sx, hy + 60); c.line_to(hx, hy); c.stroke()
                c.arc(hx - side * 6, hy, 30, 0, 2 * math.pi); c.set_source_rgb(0.98, 0.82, 0.68); c.fill()
                if p.get('to') is None or t < hold_end: x = hx - side * 40 if not p.get('to') else x
        if kind == 'heart': heart(c, x, y, 0.8 * s * clamp(k), clamp(k)); return
        if kind == 'quote':
            lines = [(l, INK) for l in p.get('lines', [])[:4]]
            if lines: lines[-1] = (lines[-1][0], YEL)
            quote_box(c, lines, clamp(k), y=y - 150)
            if p.get('author'):
                c.select_font_face('Fira Sans', 0, cairo.FONT_WEIGHT_NORMAL); c.set_font_size(38); c.set_source_rgba(1, 1, 1, 0.65 * clamp(k))
                e = c.text_extents(p['author']); c.move_to(W / 2 - e.x_advance / 2, y - 150 + len(lines) * 82 + 120); c.show_text(p['author'])
            return
        if kind == 'bubble':
            ov = p.get('over')
            if isinstance(ov, int) and ov < len(heads) and heads[ov] and heads[ov][1]:
                x, y = heads[ov][0], heads[ov][1] - 30
            bubble(c, x, max(y, 900), str(p.get('text', ''))[:12], BADGE_COL.get(p.get('color', 'white'), INK), k, size=50); return
        fn = CA.PROPS.get(kind)
        if not fn: return
        opts = {kk: v for kk, v in p.items() if kk not in ('kind', 'x', 'y', 'size', 'at')}
        if kind == 'counter': opts['k_'] = clamp((t - self.at(i, p.get('at'), 0.25)) / 1.2) if i else 1.0
        if kind == 'bars': opts['k_'] = ease((t - self.at(i, p.get('at'), 0.25)) / 1.0) if i else 1.0
        if kind in ('door', 'cage') and 'open' in p: opts['open_'] = float(p['open']) * ease((t - self.at(i, p.get('at'), 0.25)) / 0.8)
        if kind == 'button': opts['pressed'] = 1.0 if t > self.at(i, p.get('at'), 0.25) + 0.3 else 0
        opts.pop('open', None)
        for kk in ('to', 'move_at', 'move_dur', 'arc', 'spin', 'gone_at', 'hand', 'hand_drops'): opts.pop(kk, None)
        c.save()
        if rot: c.translate(x, y - 40 * s); c.rotate(rot); c.translate(-x, -(y - 40 * s))
        try:
            fn(c, x, y, s, t, **opts)
        except TypeError:
            fn(c, x, y, s, t)
        c.restore()

    def cues(self):
        S = self.T.S; q = [(0.0, 'thud')]
        for i, b in enumerate(self.beats):
            if i not in S: continue
            if i: q.append((S[i] - 0.06, 'whoosh'))
            bd = b.get('badge') or {}
            if bd.get('value') and i: q.append((self.at(i, bd.get('at'), 0.15), {'green': 'ding', 'red': 'wrong'}.get(bd.get('color'), 'pop')))
            for p in (b.get('props') or [])[:4]:
                if i: q.append((self.at(i, p.get('at'), 0.25), 'pop'))
                if p.get('to') and i: q.append((self.at(i, p.get('move_at'), 0.5), 'whoosh'))
                if p.get('gone_at') is not None and i:
                    q.append(((self.T.find(i, p['gone_at']) if isinstance(p['gone_at'], str) else self.T.S[i] + float(p['gone_at'])), 'pop'))
        return q


def voice(item, out, novoice=False):
    proj = os.path.join(out, 'proj'); os.makedirs(proj, exist_ok=True)
    if novoice and os.path.exists(os.path.join(proj, 'audio', 'vo.words.json')): return proj
    json.dump([({'text': b['say'], 'say': b['tts']} if b.get('tts') else b['say']) for b in item['beats']],
              open(os.path.join(proj, 'script.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    v = item.get('voice') or VOICE.get(item['channel'], 'en-US-Chirp3-HD-Algenib')
    eng = os.path.dirname(HERE)
    if v.startswith('gemini:'):
        try:
            gemini_voice(item, proj, v)
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(proj, 'audio', 'vo.wav'), '-af', 'bass=g=2:f=110,acompressor=threshold=-20dB:ratio=2.5:attack=5:release=120:makeup=2',
                            '-ar', '44100', '-ac', '1', os.path.join(proj, 'audio', 'vo_fx.wav')], check=True)
            return proj
        except Exception as e:
            print('Gemini voice failed, falling back to Chirp:', str(e)[:300], flush=True)
            v = FALLBACK.get(item['channel'], 'en-US-Chirp3-HD-Algenib')
    for rate in (item.get('rate', 1.12 if item['lang'] == 'sk' else 1.0), 1.2):
        subprocess.run(['python3', os.path.join(eng, 'voice.py'), proj, '--lang', item['lang'], '--voice', v, '--grate', str(rate)], check=True, cwd=eng)
        w = json.load(open(os.path.join(proj, 'audio', 'vo.words.json')))
        if w[-1]['e'] <= 60: break
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(proj, 'audio', 'vo.wav'), '-af', VOICE_FX, '-ar', '44100', '-ac', '1',
                    os.path.join(proj, 'audio', 'vo_fx.wav')], check=True)
    return proj


def mix(story, proj):
    dur = story.end; m = story.it.get('music', {}) or {}
    write_wav(os.path.join(proj, 'music.wav'), make_music(dur, int(m.get('seed', 1)), m.get('mood', 'dark')))
    # sfx + voice in python, then sidechain-duck the music under the voice with ffmpeg
    mix_audio(os.path.join(proj, 'audio', 'vo_fx.wav'), story.cues(), dur, os.path.join(proj, 'vo_sfx.wav'), music=False)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(proj, 'vo_sfx.wav'), '-i', os.path.join(proj, 'music.wav'), '-filter_complex',
                    '[0]asplit[v1][v2];[1]volume=0.28[m];[m][v1]sidechaincompress=threshold=0.03:ratio=5:release=450[md];'
                    '[md][v2]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5', '-ar', '44100', os.path.join(proj, 'mix.wav')], check=True)
    return os.path.join(proj, 'mix.wav')


def qa(story, video, out):
    w = story.words; nw = len(w); dur = story.end; first = w[0]['s']
    errs = []
    if not 24 <= dur <= 62: errs.append(f'length {dur:.1f} s (24-62)')
    if not 60 <= nw <= 165: errs.append(f'{nw} words (60-165)')
    if first > 0.6: errs.append(f'first word at {first:.2f} s')
    if nw / max(1, w[-1]['e'] - first) > 3.4: errs.append('voice too fast')
    sig = [json.dumps([b.get('bg'), [a.get('who') for a in b.get('cast', [])], [p.get('kind') for p in b.get('props', [])]]) for b in story.beats]
    if len(set(sig)) < 0.6 * len(sig): errs.append(f'only {len(set(sig))} different scenes of {len(sig)}')
    if any(not (b.get('cast') or b.get('props') or b.get('badge')) for b in story.beats): errs.append('a beat with nothing on screen')
    if len(story.beats) != story.T.n: errs.append('beats and spoken sentences differ')
    json.dump({'ok': not errs, 'errors': errs, 'seconds': round(dur, 1), 'words': nw}, open(os.path.join(out, 'qa.json'), 'w'))
    if not errs: open(os.path.join(out, 'KONTROLA_OK'), 'w').write('ok\n')
    return errs


def cover(story, path):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    it = dict(story.it); it.pop('hook_text', None); it['beats'] = [dict(b) for b in it['beats']]; it['beats'][0].pop('badge', None)
    st = Story(it, story.words); st.it = it
    words, st.words = st.words, []
    st.draw(c, 0.0)
    c.set_source_rgba(0, 0, 0, 0.35); c.rectangle(0, 300, W, 420); c.fill()
    lines = story.it.get('cover') or [story.it.get('title', '')]
    c.select_font_face('Fira Sans', 0, cairo.FONT_WEIGHT_BOLD)
    if story.it.get('kicker'):
        c.set_font_size(42); c.set_source_rgba(1, 1, 1, 0.6); e = c.text_extents(story.it['kicker'].upper()); c.move_to(W / 2 - e.x_advance / 2, 380); c.show_text(story.it['kicker'].upper())
    for j, ln in enumerate(lines[:2]):
        size = 100
        c.set_font_size(size)
        while c.text_extents(ln).x_advance > 920 and size > 50: size -= 4; c.set_font_size(size)
        e = c.text_extents(ln); c.set_source_rgb(*(INK if j == 0 else RED)); c.move_to(W / 2 - e.x_advance / 2, 500 + j * 120); c.show_text(ln)
    surf.write_to_png(path)


def main():
    a = sys.argv; item = json.load(open(a[1], encoding='utf8')); out = os.path.abspath(a[2]); os.makedirs(out, exist_ok=True)
    proj = voice(item, out, '--novoice' in a)
    words = json.load(open(os.path.join(proj, 'audio', 'vo.words.json'), encoding='utf8'))
    st = Story(item, words)
    if '--still' in a:
        mode = a[a.index('--still') + 1]
        ts = [st.T.S[k] + min(1.2, (st.T.S.get(k + 1, st.end) - st.T.S[k]) * 0.7) for k in sorted(st.T.S)] if mode == 'beats' else \
            [st.T.S[k] + (st.T.S.get(k + 1, st.end) - st.T.S[k]) * 0.85 for k in sorted(st.T.S)] if mode == 'late' else \
            [float(x) for x in mode.split(',')]
        render(st.draw, st.end, None, None, stills=ts, sheet=os.path.join(out, 'sheet.jpg')); print(os.path.join(out, 'sheet.jpg')); return
    audio = mix(st, proj)
    video = os.path.join(out, 'short.mp4'); render(st.draw, st.end, video, audio)
    cover(st, os.path.join(out, 'cover_vertical.png'))
    ts = [st.T.S[k] + min(1.2, (st.T.S.get(k + 1, st.end) - st.T.S[k]) * 0.7) for k in sorted(st.T.S)]
    try:
        render(st.draw, st.end, None, None, stills=ts, sheet=os.path.join(out, 'kontrola.jpg'))
    except Exception as e:
        print('review sheet skipped:', e)
    errs = qa(st, video, out)
    print(json.dumps({'video': video, 'qa_errors': errs, 'seconds': round(st.end, 1), 'words': len(words)}, ensure_ascii=False))
    sys.exit(1 if errs else 0)


if __name__ == '__main__':
    main()
