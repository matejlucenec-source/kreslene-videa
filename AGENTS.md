# AGENTS.md (for OpenAI Codex / ChatGPT)

The rules for this repository live in **CLAUDE.md**. Read it completely before every task and follow it exactly: it is the
owner's instruction file for every agent, not only for Claude. Reply to the owner in Slovak.
PREHLAD.md is the short overview (who makes what, when, and where every file goes); read it at the start of every day.

## Your job (owner, 2026-12-05)
- EVERY day: **Get New Infos** (EN) + **Naučíme sa** (SK): one topic, long video 8-10 min + 16:9 thumbnail + its own native
  9:16 Short + cover, in both languages (CLAUDE.md: "Topics come from data", "Animation first", "Shorts, first second",
  "Every video, no exceptions", "Quality gate"). Use web search for topic research (no vidIQ here).
- EVERY day: **Quietly Legendary** (true stories, heroes, eerie real events). If it is already made in the
  realistic-cartoon-video-studio repository (DAILY_CHATGPT.md), keep making it there; stills.py here is an extra option.
- 2026-12-05 only: today's **Príbehobox** ("Čo ak...?" / "What if...?" Shorts, SK + EN). From 2026-12-06 Claude makes Príbehobox
  and StoryBox; do not make those.
- The owner starting you with a daily prompt counts as his order to render that day's videos. Never publish or upload anything.

## Tools on this PC
Everything is installed in WSL Ubuntu: python3, ffmpeg, cairo, Whisper, Kokoro, Poppins, Twemoji. The Google TTS key is in
`~/.config/kreslene/google_tts_key` (voice.py reads it directly; no Cloudflare worker or proxy is needed here). Never print it
or write it into the repository.

## Hand-over (the owner uploads from his phone)
When a video package is finished, put it in `odovzdanie/<YYYY-MM-DD>/<slug>_<lang>/`:
- the final mp4(s), thumbnail.png (long) and cover_vertical.png (Short)
- `popisy.md` in Slovak with SEPARATE blocks per platform: `## YouTube (dlhé video)`, `## YouTube Shorts`, `## Instagram`,
  `## TikTok`; each block has title (where the platform has one), description with sources and hashtags inside, tags (YouTube),
  which cover/frame to pick, posting time.
- then create an empty file `HOTOVO` in that folder. A Claude scheduled task sends everything to the owner's phone and adds
  `ODOSLANE`. Also tell the owner in your own chat what is ready.

## Working next to Claude
- Only one agent works on a given video folder at a time; never edit or delete files another agent made unless the owner asks.
- Log every video in topics_done.md (date, channel, topic, "Codex", topic source) and avoid topics either agent made in the last
  ~4 weeks.
- Renders on this PC: at most two at the same time in total; no voice.py (Whisper) during renders.
- Commit your finished code/scripts with a clear message (never videos, audio or keys). The `odovzdanie/` folder is not committed.
