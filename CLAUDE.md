# kreslene-videa

Daily cartoon explainer videos for three YouTube/Instagram/TikTok channels. The owner uploads by hand: never publish anything.
Never render videos unless the owner explicitly says so (a scheduled run that the owner set up counts as explicit).

## Channels (config/channels.json)
- `en` Get New Infos: English explainers, Google voice `en-US-Chirp3-HD-Charon`
- `sk` Naučíme sa: Slovak explainers, Google voice `sk-SK-Chirp3-HD-Puck`
- `animals` StoryBox Shorts: no narration, kids' animal games (e.g. "Guess the Animal!"), music only

## Setup in a fresh workspace
1. `bash setup.sh` (Python packages, Twemoji icons, fallback voices, brand music)
2. The Google TTS key goes in `~/.config/kreslene/google_tts_key` (never in git). The owner provides it; the network allowlist must include `texttospeech.googleapis.com`.
3. End cards are regenerated once per workspace: `for c in sk en animals; do for f in long short; do python3 endcard.py $c $f; done; done`

## Daily package (what the owner expects)
1. Topic, hook and title with the YouTube skills: `yt-script` (5 hooks scored with hookscore.py, keep the best) and
   `youtube-agent` → yt-package `title.py`. Prefer "Why ...?" topics; never invent numbers or sources.
2. One script per language (EN written first, SK translated naturally), ~25 sentences, in `videos/<slug>_<lang>/script.json`.
3. `python3 voice.py videos/<slug>_<lang> --lang <lang>` (Google voices by default).
4. Scenes: one generator for both languages, anchored on sentence numbers (see `examples/tickle_scenes.py` style:
   punch words, emoji stickers, lists, arrows, bars, counters, bursts; a new visual every 2-3 s; mascot on the right).
5. `python3 render.py videos/<slug>_<lang> --out long_raw.mp4` (16:9), then
   `python3 assemble.py long ...` and `python3 assemble.py short ... --from 0 --to <end of the hook part> --title "..."`.
   The Short is cut from the long video (rendered once).
6. Animals: generator like `examples/animals_scenes.py`, `silent: true`, native long (16:9, ~4.5 min) and short (9:16).
7. Hand over: the 6 mp4 files plus, per platform (YouTube, Instagram, TikTok), title, description, hashtags and a suggested posting time.
   Descriptions credit icons: "Icons: Twemoji (CC-BY 4.0)".

## Engine files
voice.py (TTS + word timings), render.py (cairo renderer, scenes.json format), assemble.py (end cards, Shorts),
endcard.py, brand.py (channel music and sting), dereverb.py (for Piper fallback), audio/ (synth, MIT).
