#!/usr/bin/env python3
"""Send finished videos, covers, hand-over texts and error alerts to the owner's Telegram (bot API, no extra packages).

    python3 telegram_send.py text "Hotovo: ..."            # a message (split automatically above 4000 characters)
    python3 telegram_send.py text -f popis.txt
    python3 telegram_send.py error "Render zlyhal: ..."      # a message starting with a warning sign
    python3 telegram_send.py video short.mp4 [--caption "..."] [--thumb cover.png]
    python3 telegram_send.py photo cover.png [--caption "..."]
    python3 telegram_send.py blocks popisy.md               # every '### ' piece (title, description, tags) as its own message
    python3 telegram_send.py package odovzdanie/2026-12-06/foo_en   # all mp4/png/jpg + popisy.md of a hand-over folder

Credentials: env TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID, else ~/.config/kreslene/telegram_token and telegram_chat_id.
Never print the token, never write it into the repository.
Limits: the public bot API accepts uploads up to 50 MB. A bigger video is not sent; a message says where it is instead
(exit code 3), unless TELEGRAM_API_URL points at a local Bot API server (up to 2000 MB).
"""
import json, mimetypes, os, subprocess, sys, tempfile, time, urllib.request, uuid

CFG = os.path.expanduser('~/.config/kreslene')
LIMIT = 49 * 1024 * 1024


def cred(env, fname):
    v = os.environ.get(env)
    if v: return v.strip()
    p = os.path.join(CFG, fname)
    if os.path.exists(p): return open(p).read().strip()
    sys.exit(f'Missing {env} (or {p}). Run _priprava/telegram-nastavenie.sh first.')


TOKEN, CHAT = None, None
def api():
    base = os.environ.get('TELEGRAM_API_URL', 'https://api.telegram.org').rstrip('/')
    return f'{base}/bot{TOKEN}/'


def call(method, fields=None, files=None, tries=3):
    fields = {k: str(v) for k, v in (fields or {}).items() if v is not None}
    if files:
        b = uuid.uuid4().hex; body = b''
        for k, v in fields.items():
            body += f'--{b}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode()
        for k, path in files.items():
            ctype = mimetypes.guess_type(path)[0] or 'application/octet-stream'
            body += (f'--{b}\r\nContent-Disposition: form-data; name="{k}"; filename="{os.path.basename(path)}"\r\n'
                     f'Content-Type: {ctype}\r\n\r\n').encode() + open(path, 'rb').read() + b'\r\n'
        body += f'--{b}--\r\n'.encode(); headers = {'Content-Type': f'multipart/form-data; boundary={b}'}
    else:
        body = json.dumps(fields).encode(); headers = {'Content-Type': 'application/json'}
    for k in range(tries):
        try:
            req = urllib.request.Request(api() + method, data=body, headers=headers)
            with urllib.request.urlopen(req, timeout=600) as r: return json.load(r)
        except urllib.error.HTTPError as e:
            err = e.read().decode(errors='replace')
            if e.code == 429 and k < tries - 1:
                time.sleep(json.loads(err).get('parameters', {}).get('retry_after', 5)); continue
            sys.exit(f'Telegram {method} failed: HTTP {e.code} {err[:300]}')
        except Exception as e:
            if k == tries - 1: sys.exit(f'Telegram {method} failed: {e}')
            time.sleep(3)


def text(msg):
    msg = msg.strip()
    while msg:   # split on paragraph / line boundaries under Telegram's 4096 limit
        cut = len(msg) if len(msg) <= 4000 else max(msg.rfind('\n\n', 0, 4000), msg.rfind('\n', 0, 4000), 2000)
        call('sendMessage', {'chat_id': CHAT, 'text': msg[:cut], 'disable_web_page_preview': 'true'}); msg = msg[cut:].strip()


def media(kind, path, caption=None, thumb=None):
    size = os.path.getsize(path)
    if size > LIMIT and 'TELEGRAM_API_URL' not in os.environ:
        text(f'📦 {os.path.basename(path)} má {size / 1048576:.0f} MB, čo je nad limitom Telegramu (50 MB). '
             'Nájdeš ho v chate Claude (a na PC v priečinku odovzdanie).')
        return 3
    method, field = {'video': ('sendVideo', 'video'), 'photo': ('sendPhoto', 'photo'), 'doc': ('sendDocument', 'document')}[kind]
    if kind == 'photo' and size > 9.5 * 1048576: method, field = 'sendDocument', 'document'
    extra, files = {}, {field: path}
    if kind == 'video':   # without width/height/duration Telegram shows a vertical video as a small square
        extra['supports_streaming'] = 'true'
        try:
            pr = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height:format=duration',
                                            '-of', 'json', path], capture_output=True, text=True, check=True).stdout)
            extra['width'], extra['height'] = pr['streams'][0]['width'], pr['streams'][0]['height']
            extra['duration'] = int(round(float(pr['format']['duration'])))
        except Exception as e:
            print('ffprobe failed, sending without size:', e, file=sys.stderr)
        th = make_thumb(path, thumb)
        if th: files['thumbnail'] = th
    call(method, {'chat_id': CHAT, 'caption': (caption or '')[:1000] or None, **extra}, files)
    return 0


def make_thumb(video, cover=None):
    """JPEG under 200 kB, max 320 px, from the cover if given, else from the video's frame at 0.5 s"""
    out = os.path.join(tempfile.gettempdir(), 'tg_thumb_' + os.path.basename(video) + '.jpg')
    src = ['-i', cover] if cover else ['-ss', '0.5', '-i', video]
    for q in (3, 6, 10):
        r = subprocess.run(['ffmpeg', '-v', 'error', '-y', *src, '-frames:v', '1', '-vf', 'scale=320:320:force_original_aspect_ratio=decrease',
                            '-q:v', str(q), out], capture_output=True)
        if r.returncode == 0 and os.path.exists(out) and os.path.getsize(out) < 200 * 1024: return out
    return None


def copybox(label, body):
    """one message: a bold header line + the text in a <pre> box (tap to copy in Telegram)"""
    import html
    body = body.strip()
    if not body: return
    if len(body) > 3800: text(label); text(body); return
    call('sendMessage', {'chat_id': CHAT, 'parse_mode': 'HTML', 'disable_web_page_preview': 'true',
                         'text': f'<b>{html.escape(label)}</b>\n<pre>{html.escape(body)}</pre>'})


def blocks(md_path):
    """owner, 2026-12-06: every piece is its own message. '## Platform' + '### Info|Názov|Popis|Tagy' sub-blocks:
    Info goes as a normal message, every other sub-block as a copy box with only the text to paste.
    Files without '### ' fall back to one message per '## ' block."""
    src = open(md_path, encoding='utf8').read()
    if '\n### ' not in src:
        cur = []
        for line in src.splitlines(True):
            if line.startswith('## ') and cur: text(''.join(cur)); cur = []
            cur.append(line.replace('## ', '', 1) if line.startswith('## ') else line)
        if ''.join(cur).strip(): text(''.join(cur))
        return
    plat, sub, cur = '', None, []
    def flush():
        body = ''.join(cur).strip()
        if sub is None or not body: return
        if sub.lower().startswith('info'): text(f'📌 {plat}\n{body}')
        else: copybox(f'{plat} · {sub.upper()}', body)
    for line in src.splitlines(True):
        if line.startswith('## '):
            flush(); plat, sub, cur = line[3:].strip(), None, []
        elif line.startswith('### '):
            flush(); sub, cur = line[4:].strip(), []
        elif not line.startswith('# '): cur.append(line)
    flush()


def package(folder):
    rc = 0; name = os.path.basename(os.path.normpath(folder))
    if not os.path.exists(os.path.join(folder, 'KONTROLA_OK')) and not os.environ.get('KRESLENE_SKIP_QA'):
        # owner, 2026-12-05: nothing reaches the phone before qa_check.py has passed
        text(f'⚠️ {name}: neposielam, video neprešlo kontrolou kvality (chýba KONTROLA_OK). Agent ho musí opraviť.')
        return 4
    text(f'🎬 Nové video: {name}')
    names = sorted(os.listdir(folder))
    pics = [os.path.join(folder, f) for f in names if f.lower().endswith(('.png', '.jpg', '.jpeg'))]
    cover = next((p for p in pics if any(w in os.path.basename(p).lower() for w in ('cover', 'obal', 'vertical'))), pics[0] if pics else None)
    for f in names:
        p = os.path.join(folder, f)
        if f.lower().endswith('.mp4'): rc = max(rc, media('video', p, f, thumb=cover))
    for p in pics: rc = max(rc, media('photo', p, os.path.basename(p)))
    if os.path.exists(os.path.join(folder, 'popisy.md')): blocks(os.path.join(folder, 'popisy.md'))
    return rc


def main():
    global TOKEN, CHAT
    a = sys.argv[1:]
    if not a: print(__doc__); return
    TOKEN, CHAT = cred('TELEGRAM_BOT_TOKEN', 'telegram_token'), cred('TELEGRAM_CHAT_ID', 'telegram_chat_id')
    cap = a[a.index('--caption') + 1] if '--caption' in a else None
    cmd = a[0]
    if cmd in ('text', 'error'):
        msg = open(a[2], encoding='utf8').read() if len(a) > 2 and a[1] == '-f' else ' '.join(x for x in a[1:] if x != '--caption')
        text(('⚠️ CHYBA: ' if cmd == 'error' else '') + msg); return
    if cmd in ('video', 'photo', 'doc'): sys.exit(media(cmd, a[1], cap, thumb=a[a.index('--thumb') + 1] if '--thumb' in a else None))
    if cmd == 'blocks': blocks(a[1]); return
    if cmd == 'package': sys.exit(package(a[1]))
    sys.exit(f'unknown command {cmd}')


if __name__ == '__main__':
    main()
