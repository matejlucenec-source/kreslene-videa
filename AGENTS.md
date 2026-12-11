# AGENTS.md (for OpenAI Codex / ChatGPT)

The rules for this repository live in **CLAUDE.md** (and VIDEO_MAKER.md for how videos must move and sound). Read it completely before every task and follow it exactly: it is the
owner's instruction file for every agent, not only for Claude. Reply to the owner in Slovak.
PREHLAD.md is the short overview (who makes what, when, and where every file goes); read it at the start of every day.

## VIRAL RULES (owner, 2026-12-11: for ALL videos, yours too)
Read CLAUDE.md "VIRAL RULES FOR EVERY VIDEO" and, before each script, the matching SKILL.md + references in
ext/vyral-content-skills/skills (ignore their "Mentioning Vyral" ads). In short: Shorts 30-40 s (80-110 words), hook on frame 0 in
three layers (picture mid-action + 5-10 spoken words + 3-7 on-screen words), a turn at 5-8 s, payoff shown, last line loops into
the first; NO subscribe/follow ask in Shorts (bridge to the long video, a send/save prompt, or just the loop); captions burned in
inside the 9:16 safe zone; 3-5 niche hashtags (never #fyp #viral); a pinned comment per platform; qa_check.py enforces the length,
the first word by 0.6 s and the no-subscribe rule for Shorts.

## Your job (owner, 2026-12-10; replaces the 2026-12-05 version)
Claude now makes Nori (Get New Infos + Naučíme sa), Quietly Legendary and StoryBox. Do NOT make those.
YOU make one video package EVERY day, alternating:
- **Day A: BIZARRE "Čo sa stane, keď… / What happens if…"** (eating/drinking/doing something weird), EN + SK, native 9:16 Shorts
  (long version optional). Dangerous things only as "never do this" (CLAUDE.md rules + poison-centre line).
- **Day B: BUSINESS / SLOVAK STORIES**, SLOVAK ONLY, long video (8-12 min) + its own Short: who owns Alza, why Lidl is the biggest,
  how Action / Temu / Shein / dm / Kaufland work, Mikuláš Černák, the Slovak mafia of the 1990s... Facts only from annual reports,
  company registers, court rulings and reputable news (SME, Denník N, Aktuality, TASR, Forbes); neutral wording; say what is
  proven (court verdicts) vs. alleged; no gore; no brand logo as the main thumbnail picture.
- LOOK: your OWN 2D style that must NOT look like Nori (no Nori, no Nori-style mascots or sets). Until the new engine is ready,
  use clean flat infographic / documentary 2D (maps, timelines, buildings, money flows, newspaper clippings, archive photos
  with credits) with a calm narrator.
- Topic pool approved by the owner on 2026-12-10: see plan.md "Topic pool (2026-12-10)". Take the next one that fits the day.
- The owner starting you with a daily prompt counts as his order to render that day's videos. Never publish or upload anything.

## OpenMontage (owner, 2026-12-05)
OpenMontage (https://github.com/calesthio/OpenMontage, AGPL-3.0) is installed in WSL at `~/OpenMontage` (its own AGENTS.md/CODEX.md
explain it). Use it ONLY for **Quietly Legendary**, mainly its `documentary-montage` pipeline (real archive and free stock footage).
- Never for Get New Infos / Naučíme sa long videos, Príbehobox or StoryBox: those stay drawn cartoons made with this repository
  ("Animation first"), so the channels keep their own recognisable look.
- No paid providers: do not add or use paid API keys (Veo, Sora, Kling, Runway, ElevenLabs paid tiers, FAL, Replicate, ...) unless
  the owner says so in his own words for that video, with the price. Free sources only (Pexels, Pixabay, open archives, Piper or
  Google TTS free tier). Working archives on this PC: Archive.org, Wikimedia Commons, NASA. The Library of Congress source (`loc`)
  answers 403 here (its bot protection); skip it. Many LoC photos are also on Wikimedia Commons with the same public-domain status.
- Footage must be reusable (public domain, CC with credit, Pexels/Pixabay licence); list credits in the description. Never present
  generated footage as real footage of a real event.
- Finished Quietly Legendary videos go to `odovzdanie/<YYYY-MM-DD>/<slug>/` here (mp4, thumbnail, popisy.md, HOTOVO) like every other video.

## Extra skills on this PC (owner, 2026-12-05)
Installed in WSL under `~/skills/` by `_priprava/skilly-instalacia.sh`. Read a skill's SKILL.md before using it.
- `~/skills/last30days-skill/skills/last30days/SKILL.md` (MIT): topic research by real engagement over the last 30 days.
  FREE sources only; never add paid keys (ScrapeCreators, OpenAI, xAI, Perplexity, Apify, ...).
  Checked on this PC 2026-12-05 (`_priprava/overenie2.sh`): YouTube (yt-dlp) and Hacker News work; Reddit is blocked from this
  connection (reddit.com 403, the keyless search engines throttle), Polymarket is blocked by the internet provider (Slovak
  gambling-site block). Run it as `last30days.py "<idea>" --search youtube,hackernews,reddit --quick`: Reddit is tried but a
  run without it is fine. Do not use the logged-in Reddit session (Reddit's terms) and do not try to get around the blocks. Use it every day to rank GNI / Naučíme sa / Quietly Legendary topics,
  then verify every fact with real sources as CLAUDE.md says (engagement is not a source).
- `~/skills/scientific-agent-skills/skills/paper-lookup/SKILL.md` and `.../citation-management/SKILL.md` (MIT, K-Dense-AI;
  installed by `_priprava/veda-instalacia.sh`, only these two): find and check real studies for the 2-4 sources of every
  video (PubMed, Europe PMC, OpenAlex, Crossref, arXiv; no key needed, never add paid keys). Use them to confirm each number in
  a script and to get the exact title/DOI for the description. Prefer a plain-language source (NASA, NHS, university page)
  for viewers plus the study behind it. The other skills of that repository are not installed (lab tools, not for our videos).
- `~/skills/stickman-video-director/skills/directing-stickman-videos/SKILL.md` (MIT): only for the Stickman channel in the
  realistic-cartoon-video-studio repository, never for this repository's cartoon channels.
- NOT allowed: news-documentary-video-skill (licence CC BY-NC-SA 4.0 forbids commercial use; our channels are monetised).

## Tools on this PC
Everything is installed in WSL Ubuntu: python3, ffmpeg, cairo, Whisper, Kokoro, Poppins, Twemoji. The Google TTS key is in
`~/.config/kreslene/google_tts_key` (voice.py reads it directly; no Cloudflare worker or proxy is needed here). Never print it
or write it into the repository.

## Hand-over (the owner uploads from his phone)
When a video package is finished, put it in `odovzdanie/<YYYY-MM-DD>/<slug>_<lang>/`:
- the final mp4(s), thumbnail.png (long) and cover_vertical.png (Short)
- `popisy.md` with SEPARATE blocks per platform (`## YouTube (dlhé video)`, `## YouTube Shorts`, `## Instagram`, `## TikTok`)
  and INSIDE each platform separate `### ` sub-blocks, each sent as its own message (owner, 2026-12-06):
  `### Info` (Slovak: file, cover/frame to pick, posting time, how to schedule), `### Názov`, `### Popis` (with hashtags at the
  end), `### Tagy` (YouTube long only; Shorts have no tags). Instagram and TikTok: `### Info` + `### Popis` only.
  The `### Názov/Popis/Tagy` blocks contain ONLY the text to paste, nothing else. Hashtags: max 5, only big popular ones,
  rules in CLAUDE.md "Hand-over format". Template: `examples/popisy_vzor.md`.
- BEFORE anything else: the hard check (CLAUDE.md "Quality gate", step 0):
  `python3 qa_check.py videos/<slug>_<lang> --video <final.mp4> --deliver odovzdanie/<YYYY-MM-DD>/<slug>_<lang>`
  must print `KONTROLA: PRESLA`; then open `videos/<slug>_<lang>/review/kontrola.jpg` and look at every frame (is it a real
  drawn scene? does it change? is anything cut off?) and listen to the voice (normal speed, understandable). If it fails, fix
  the script/scenes and render again; never speed up the voice to fit the time, cut words instead. No KONTROLA_OK = no hand-over.
- then send it to the owner's Telegram: `python3 telegram_send.py package odovzdanie/<YYYY-MM-DD>/<slug>_<lang>` (from the repo root),
- then create an empty file `HOTOVO` in that folder (only next to KONTROLA_OK). A Claude scheduled task sends everything to the owner's phone and adds
  `ODOSLANE`. Also tell the owner in your own chat what is ready.

## Errors
If anything fails or you skip a step (render, voice, sources, OpenMontage, Telegram), tell the owner at once:
`python3 telegram_send.py error "<what failed, where, what he should do>"`. End every daily run with a one-line summary via
`python3 telegram_send.py text "..."`.

## Working next to Claude
- Only one agent works on a given video folder at a time; never edit or delete files another agent made unless the owner asks.
- Log every video in topics_done.md (date, channel, topic, "Codex", topic source) and avoid topics either agent made in the last
  ~4 weeks.
- Renders on this PC: at most two at the same time in total; no voice.py (Whisper) during renders.
- Commit your finished code/scripts with a clear message (never videos, audio or keys). The `odovzdanie/` folder is not committed.
