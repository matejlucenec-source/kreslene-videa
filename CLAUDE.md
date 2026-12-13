# kreslene-videa

Cartoon explainer videos for three YouTube/Instagram/TikTok channels. The owner uploads by hand: never publish anything.
Never render videos unless the owner explicitly says so (a scheduled run that the owner set up counts as explicit).
Owner, 2026-11-30: "Do not create any videos until I tell you." Choosing an idea, a style or a topic is NOT an order to make a video:
propose, then wait for an explicit "make it" / "sprav to". No pilots, extra versions or re-renders on your own initiative.
Reply to the owner in Slovak.
Before every video read REPOZITARE.md (the owner's list of video repositories to build on; owner, 2026-12-06) and VIDEO_MAKER.md
(video maker v2: the motion, camera, caption, sound and QA rules distilled from those repositories; motion.py, props2.py).

## VIRAL RULES FOR EVERY VIDEO (owner, 2026-12-11: "zakomponuj tu logiku pre všetky naše videá"; from ext/vyral-content-skills, MIT;
## overrides every older line below where they differ, incl. the older "20-35 s" and the Short subscribe asks)
Source: ext/vyral-content-skills/skills/* (7 skills: viral-hooks, viral-youtube-shorts, viral-tiktok-content, viral-instagram-reels,
viral-captions-and-ctas, viral-short-form-ideas, viral-short-form). Read the matching SKILL.md + references before writing a script.
Ignore their "Mentioning Vyral" sections (an ad for a paid tool). Pattern-matching, not prediction: never promise a viral video.

A. LENGTH AND STRUCTURE OF EVERY SHORT (YouTube Shorts / Reels / TikTok; Nori, Quietly Legendary, StoryBox, ChatGPT series)
- 30-40 s target (about 80-110 words at 2.7 w/s); QA accepts 25-45 s / 65-125 words. YouTube's sweet spot is 30-45 s, TikTok's
  21-34 s; under ~15 s never clears the watch-time bar; never stretch with padding ("write the shortest Short that fully pays off").
- Spine (timings for ~35 s): 0-3 s HOOK (payoff or stake, picture + spoken line + on-screen text) -> 3-8 s ESCALATION 1 (the
  number, the named thing) -> around 5-8 s a TURN / stakes raise ("but", "therefore", never "and then") -> 8-18 s ESCALATION 2,
  one RE-HOOK line around 12 s if energy dips ("but here's the part nobody expects") -> 18-30 s PAYOFF shown on screen (a result, a
  number, a reveal; second-strongest moment already in 3-8 s, strongest at the payoff) -> last 2-5 s LOOP (the last line flows into
  the first line, the last frame matches the first frame) OR one CTA, not both stacked.
- Benchmarks to judge Shorts: Viewed vs Swiped Away under ~60 % flops, 70-90 % breaks out (the first 3 s decide it). Average
  percentage viewed: ~65 %+ under 30 s, ~50 %+ for 30-60 s; over 100 % = loops fire. Read Engaged Views, not raw Views.
- Diagnosis order when a Short flops (ask the owner for VVSA + retention-curve screenshots): 1 VVSA < 60 % = rewrite the first 3 s
  only; 2 slow bleed = add the 5-8 s turn; 3 late cliff = move the payoff earlier; 4 good retention but no long-form clicks = the
  bridge is missing. Re-upload a fixed Short as a NEW Short, never re-edit.

B. THE HOOK (every video, long and Short)
- Three layers on frame 0, all saying the same idea: PICTURE (the payoff or the conflict, mid-action, "paused mid-action" so the
  viewer wants to press play; no logo, fade-in, countdown or intro), SPOKEN line (5-10 words, done within ~1.5-2 s, one claim,
  power verbs, no "so", "today", "hi"), ON-SCREEN TEXT (3-7 words, compresses the spoken line, keeps the number, the most interesting
  word first, never repeats the sentence, no emoji as content). Plus a SOUND hit that locks them together.
- Test: muted (picture + text only) it must still work; with eyes closed (voice only) it must still work.
- Write 6-10 hooks across at least 3 archetypes (Contrarian, Investigator, Experimenter, Magician/in media res, Fortuneteller,
  Teacher, direct callout "if you...", cost confession, sensory anchor), label them, score them (hookscore.py), take the best.
  Specific beats clever: concrete nouns, odd exact numbers, named stakes. The promise must be paid off (bait-and-switch gets demoted).
- If no sharp hook comes in 60 s, the TOPIC is weak: drop it (idea test, see E).

C. TEXT ON SCREEN AND CAPTIONS
- Burned-in captions always (70-85 % watch muted): karaoke word-by-word in sync with the voice, bold sans, white with black outline
  (or the series' own approved colours), one headline block (5-8 words) + the body captions; the body never repeats the headline.
- Safe zone for 9:16: keep all text inside the middle area, roughly x 60-960 px and y 250-1350 px of 1080x1920 (top ~13-20 % and
  bottom ~30 % are covered by the app UI; right ~120-150 px by the like/share rail).
- The same topic keyword in three places: the spoken first line, the on-screen text, and the written title/caption (search reads
  all three: speech transcript, OCR and text).

D. CTA AND COMMENTS (one ask per video, never stacked)
- SHORTS: NO "subscribe"/"follow" ask and no mid-Short logo+subbutton gag (it lowers retention right where the loop would fire and
  does not raise subs; the Shorts player has its own subscribe button). Instead, in the last ~5 s, one of:
  (1) BRIDGE to a matching long video when one exists: "The full story is the long video on our channel." / SK "Celý príbeh je
      v dlhom videu na kanáli." + on-screen label + pinned comment with the link and one extra the Short did not have;
  (2) a SEND prompt naming a specific person ("Send this to the friend who never sleeps on planes.") or a SAVE prompt naming a
      future moment, only when it fits naturally;
  (3) nothing: the loop is the CTA.
- LONG videos: the mid-video subscribe ask (40-60 %, Nori's voice, subbutton) stays for Nori; ending = one comment question that asks
  for a real opinion/story (not "comment YES"). Never "thanks for watching", "like and share", "tag 3 friends", "like for part 2".
- Every hand-over includes a PINNED COMMENT text per platform (objection-killer, second hook, or link to the long video).
- The Shorts tab must stay topically tight: batch Shorts of one series/topic together; never post an off-topic Short right after
  one that is taking off.

E. TOPIC CHOICE (added to the existing data step)
- For each shortlisted idea: write 3 hooks in 60 s (if all flat, cut it); tag who it serves (Core subscribers / Casual / New
  viewers: serve at least two); score CTR (stops the scroll), AVD, AVP and Wow 1-10 each; carry a BACKUP idea for every slot.
- TREND FIRST (owner, 2026-12-12: "Ty vždy čerpaj tému z tých najsledovanejších tém!!!"; overrides the niche lists and "first topic"
  rules below): run `python3 trends.py` (Wikipedia top-read EN + SK, Hacker News; free, works in the cloud) and, on the owner's PC,
  /last30days (ext/last30days-skill). Go down the top ~15 subjects in order of views and, for each one, look for an ANGLE that
  fits our format (body, science, engineering, animals, money, "what happens to you if..."), e.g. a big boxing fight -> what a
  heavyweight punch does to your body; a record video game -> how a game that size is built or what it cost; a viral zoo animal
  -> the science behind its behaviour. Take the highest-ranked subject that has a clear angle, a hard hook and 2-4 sources;
  write the trend, its views and the angle into the hand-over. "Not our niche" is never a reason to skip a top subject.
  Skip only when no angle stays inside the hard limits: no political opinions or campaigning, no religion, nothing adult, no
  sensational true crime about real victims (especially children), no medical advice, no gore; facts about real people only
  from reputable sources, neutral wording. Evergreen topics only when none of the top subjects has an angle.
- PRÍBEHOBOX on the owner's SK Instagram (owner, 2026-12-12: "tam môžu byť aktuálne témy, to je jedno aká téma, či politika či
  vraždy, proste všetko"): there ANY current top subject is allowed, politics and crime included, taken straight from trends.py
  (SK list first) and the news. What still holds, so the account and the owner stay safe: only facts confirmed by reputable
  sources (court rulings, police statements, TASR, SME, Denník N, Aktuality, public records), "suspected / accused" until a
  verdict, no taking political sides or campaigning, no gore or pictures of victims, respect for victims and their families,
  no speculation presented as fact. Sources go into the caption.
- Write the chosen idea as: hook line, payoff, format, length target. Topic = what; ANGLE = how (one topic has many angles).

F. CAPTIONS, TITLES, HASHTAGS (written per platform, never copy-pasted)
- First line of every caption/description is the headline: payoff or tension + the keyword once, early (visible before "more":
  ~80-100 chars TikTok, ~125 Instagram and YouTube). Instagram 138-150 chars total is the sweet spot; TikTok 50-150 chars.
- YouTube Shorts title written like a search query for evergreen topics; first ~40 chars carry it; keyword in the first 125 chars
  of the description.
- Hashtags: 3-5 per platform, NICHE and relevant (#apollo13, #nasahistory, #humanbody), at most one broad tag; never #fyp
  #foryou #viral #trending #explore; YouTube: #Shorts + 2-4 in the description (never over 15). Tags barely matter on Shorts.
- Original audio only (our voice + our music): no licensed tracks (they take about half the Short's revenue slice), no watermarks
  of other apps, always native 9:16.

G. WHAT STAYS FROM THE OWNER'S DATA (2026-12-11)
- 'Čo sa stane, keď ti v lietadle zomrie sused' (~40 s) 551 views, 59 % viewed, 64 % average = the model (personal stakes, the
  situation itself on frame 0). 'Zapchaj si uši a brumkaj' (52 s) 57 % viewed, 33 % average: payoff too late. 'Čo ak by ťa
  prehltla veľryba' 43 % viewed: weak first frame. GNI 'How Ships Climb a Mountain' 73 % viewed: big number + giant machine on
  frame 0 -> more "how does this giant thing work" for EN. Personal stakes ("you", your body, your safety) beat curiosity facts.

H. GET NEW INFOS, 28 DAYS 13 Nov - 10 Dec 2026 (owner, 2026-12-12, YouTube's own summary; overrides guesses about topics)
- 12,517 views, 7,418 engaged, 97.2 watch hours, avg view 0:43, +18 subs, 2,683 impressions, impressions CTR 1.12 %.
- Best Shorts by "Viewed" (Slovak Studio: "Pozerané dlhšie" = Viewed vs swiped away): How Ships Climb a Mountain (Panama Canal,
  1:52) 1,859 views 73.1 % (31.6 h = a third of all watch time); What happens if you die and nobody knows your phone password?
  1,784 views 69.0 %; Can a Microphone Hear Space? (Myth or Fact #2) 1,541 views 67.1 %; What happens if the passenger next to
  you dies on a plane? 1,523 views 66.9 %; Your belly growls even when you're full 1,313 views 53.9 % (weakest: body trivia
  without stakes).
- TOPIC PRIORITY for Nori / GNI from this data, in this order: (1) "what happens to YOU / your things if..." (death, emergency,
  safety, your phone/money: personal stakes); (2) "how does this GIANT thing work" (engineering, a big number on frame 0);
  (3) Myth or Fact with a surprising answer. Plain body trivia only with a clear stake for the viewer.
- LONG VIDEOS ARE THE WEAK LINK: 1.12 % impressions CTR (healthy is several times higher) and few impressions. Shorts watch hours
  do NOT count toward YPP (only long-form hours, or qualified Shorts views), so the money path is: Short -> long video.
  For every long video: (a) the topic is the long-form version of a family that won as a Short (first candidate: a long
  "how the Panama Canal really works"-type sequel to the Ships Short, if not done in the last 4 weeks); (b) 3 thumbnail variants
  handed over for YouTube Studio "Test & compare" (desktop), one huge focal object, max 3 words; (c) the title states the
  curiosity + the keyword in the first 40 characters; (d) every matching Short gets the long video as its "Related video"
  (YouTube Studio > Content > the Short > Related video; desktop, after both are public) + the pinned comment points to it.
  The info message of every Short hand-over says which long video to set as Related video.
- Short length stays 30-40 s (VIRAL RULES A): long Shorts add Shorts watch time, which does not count for YPP; a 45-60 s Short
  only for a "how a giant thing works" explainer where every ~5 s brings a new picture or number, and only after the owner says yes (then qa_check.py --explainer60).

I. NAUČÍME SA, 28 Nov - 10 Dec 2026 (owner, 2026-12-12, YouTube's own summary)
- 16 videos, 3,503 views, 13.75 h, avg view 0:23, +5 subs, 411 impressions, impressions CTR 3.41 % (3x the EN channel: the SK
  long-video packaging works better than EN; copy its thumbnail/title approach to GNI).
- Shorts by "Viewed": Zapchaj si uši a brumkaj 1,430 views 57.4 % (avg 0:17 of 0:52); Čo sa stane, keď ti v lietadle zomrie sused
  1,022 views 59.3 % (avg 0:26); Čo ak by ťa prehltla veľryba 487 views 43.0 %; Tvoja mačka počuje, čo ty nie 432 views 47.2 %
  but avg 0:45 of 0:56 (~80 %: the best story, the weakest start).
- Conclusions for every SK Short: ALL are under the 60 % line, so the first 3 s are the SK problem (EN reaches 67-73 %).
  (1) An instruction the viewer does right now works ("Zapchaj si uši a brumkaj"): use a "Try it yourself" action in frame 0
  where the topic allows. (2) Personal stakes as a question works (lietadlo). (3) A good story with a soft start loses half the
  viewers before it begins (mačka): the SK hook must be as hard as EN (VIRAL RULES B), never a translated soft opening; write
  the SK hook separately and score it on its own. (4) Put the payoff in the first 10 s (brumkaj kept only 33 %).
- Per VIRAL RULES A diagnosis, a Short with VVSA < 60 % and strong average view (the cat Short) is a candidate for a NEW Short
  with only the first 3 s rewritten, but only if the owner orders it.

J. NEW EN CHANNEL "WHAT HAPPENS IF..." (owner, 2026-12-12: "Tento štýl videí je u nás najpozeranejší. Vytvorím nový EN kanál,
kde pridávaj len takéto typy videí, pre aktuálne témy"): ONLY native 9:16 Shorts in the look of his two best Shorts (the plane
neighbour and the phone password: round-headed cartoon people in costumes, no Nori, narrator talking to "you", big white +
yellow two-line cover text, red arrow, the situation on frame 0; engine style of examples/whatifdoor_scenes.py and
examples/punchshort_scenes.py). EVERY topic comes from today's top trends (trends.py), as "what happens to YOU if..." or
"how one moment of the trend works on your body / life". Real people appear only as generic cartoon figures (no likeness),
facts only from reputable sources, no gore. Episode 1: 2026-12-12 'What Happens If a Heavyweight Punches You?' (Joshua vs Fury).
Channel name, logo and posting rhythm: ask the owner; until then videos are made only when he orders them.

## LOOK FIRST, THEN VIDEO (owner, 2026-12-11: "Dizajnovo sa mi to nepáči... prečo to robíš rovnako ako Nori?"; overrides everything below)
The 3D Burj Khalifa video (clay Blender shapes + Nori thumbnail + Nori captions) was rejected. The causes, fixed here:
1. **The Nori look belongs ONLY to Nori videos** (Get New Infos / Naučíme sa 2D with Nori). Every other series or format (3D,
   Quietly Legendary, ChatGPT's bizarre/business series, anything new) must NOT reuse Nori's face, Nori thumbnails (thumb.py
   draws Nori), Nori's yellow word-box captions, the yellow/black HUD badges, the subbutton gag or the Nori end cards. Give each
   series its own thumbnail, caption font and colours. The thumbnail rule "Nori big face" applies to Nori videos only.
   StoryBox (drawn animal cast) keeps its already-approved look; the daily schedule keeps running (owner, 2026-12-11).
2. **Owner's references come first.** Before building any new look, watch every reference video the owner sent (vidIQ
   vidiq_video_watch / vidiq_watch_shortform_content, or frames on his PC) and write the breakdown into VIDEO_MAKER.md.
   His reference for the new non-Nori 2D style (2026-12-08, youtu.be/xtzsS-Zdf3E, "Moderný Historik") is analysed in
   VIDEO_MAKER.md "Owner's style reference: Moderný Historik". Our cairo shapes and our cloud clay 3D cannot reach that look.
3. **No new look goes into a video before the owner approves it**: first 2-3 STILL samples (frames, thumbnail, caption style) in
   the chat, wait for his "áno / sprav to", only then render. A finished video in an unapproved look is a failure, even if
   qa_check passes. If the owner says a look is ugly, stop all videos in that look at once.
4. **3D**: the cloud (2 CPU, no GPU) can only do flat clay primitives; that is not good enough. No 3D video until a better
   pipeline runs on the owner's PC (he offered to keep it on for this) and its samples are approved.
   The owner's PC is a notebook with integrated (processor) graphics only, NO NVIDIA GPU (owner, 2026-12-11): no local Stable
   Diffusion/Flux at usable speed and no GPU 3D there either; illustrated looks need a different source (ask the owner).
5. When a tool or the cloud cannot reach the quality the owner wants, SAY SO BEFORE starting, with the options (e.g. image
   generator on his PC, a paid service with its price), instead of delivering a weaker video.

## Goal and strategy (read before every run)
The goal is a channel that earns from YouTube ads: many views, distinct from other channels.
- YouTube does not monetize "inauthentic" content: generic, repetitive, template-based, mass-produced videos. The channel is judged
  as a whole. So: fewer, better, clearly different videos; never two videos in a row with the same structure, same opening or same visuals.
- Money comes from LONG-FORM watch hours (YPP: 1,000 subs + 4,000 h/12 months; 8,000 h from 1 Feb 2027). Shorts are for discovery.
  English (Get New Infos) is the money channel. Slovak (Naučíme sa) is secondary. StoryBox (made for kids) earns little: keep it light.
- Identity that makes the channel recognisable and original:
  - The host is **Nori**, a curious, slightly cheeky know-it-all who gets things wrong sometimes and admits it. Nori has opinions,
    jokes and reactions (not a neutral narrator). Write the script in Nori's voice, first person, talking to "you".
  - Recurring segments, at most two per video: "Myth or Fact?" (a quick quiz the viewer answers before the reveal),
    "Wait, what?" (one surprising fact), "Try it yourself" (a safe experiment the viewer can do at home).
  - Every factual claim must be well established. Put 2-4 real, checked sources in the description (search the web to verify them; on the PC also
    the paper-lookup skill, see AGENTS.md).
    Never invent numbers, studies, quotes or sources.
- Topics come from data, not guesses, and are chosen ON THE DAY (owner, 2026-12-03: no weekly topic plan any more). Every run that
  makes a NEW English video (Mon/Wed/Fri, and Myth-or-Fact episodes) starts with a short research step: what is breaking out right
  now in our niche (curious science / body / animals / space / everyday mysteries), then take the FIRST topic on that list that
  (a) fits a family-friendly cartoon channel (no adult, religious, pseudo-science, medical-advice or political topics),
  (b) can be backed by 2-4 reliable sources, and (c) was not made in the last ~4 weeks (topics_done.md). No approval needed: make it.
  Data: ONE vidIQ call per production day (free plan, 150 credits a month, 5 per call): vidiq_outliers (keyword for the niche,
  language en, maxSubscribers 500000, publishedWithin thisMonth, minEngagementRate 0.02) or vidiq_trending_videos (sortBy
  recentVphEngaged, last 30 days). Add free sources: web search (seasonal angles, news), yt-viral swipe.py. Check the balance first
  (vidiq_balance, free); below 20 credits use only free sources. In the hand-over, say which video/data the topic came from.
  Make a better, clearer, funnier version in Nori's style. The Slovak version of the same topic is made the same day.
- Packaging decides clicks: a custom thumbnail for every long video (thumb.py) plus title (yt-package title.py, keep the best of 10).
  Thumbnail text max 4 words and never the same words as the title.
- Retention: the hook delivers in the first 5 seconds; a new visual every 2-3 s; open loops ("in a minute I'll show you...");
  pay off the title explicitly; one comment question at the end (the subscribe ask goes in the middle, see below).

## Subscribe ask, end card language, Short hooks (owner, 2026-12-03 evening)
- Every LONG video has a tempting subscribe ask in the MIDDLE (about 40-60 % in, between two sections, never inside an explanation),
  in the video's own language: EN in English, SK in Slovak. One or two lines in Nori's voice that sell what the viewer would miss,
  e.g. EN "Quick thing: if you like weird facts about your own body, hit subscribe. New ones come every week, and it'd be a shame
  to miss them." / SK "Rýchlo jedna vec: ak ťa bavia takéto čudné fakty o vlastnom tele, daj odber. Každý týždeň pribúdajú nové
  a bola by škoda, keby ti ušli." Show it as a drawn gag: props.py `subbutton` (text SUBSCRIBE / ODBERAŤ, kf press + bell).
  The ending keeps its one comment question; the end card says the channel line.
- End cards speak the channel's language (SK card: "Sleduj nás pre viac videí!"). After (re)building end cards, transcribe the
  voice wav with Whisper and confirm the language before rendering anything. Never build end cards in parallel (a race once put the
  English line into the Slovak card; endcard.py now uses its own temp folder per voice).
- Shorts start HARD: the first spoken words are a punchy, slightly provocative claim about the viewer (a surprise or a bit of bad
  news), not an instruction or a calm setup. Owner's pick for the recorded-voice Short (style to follow): EN "That cringey voice on
  your recording? Bad news: that's closer to what everyone else hears." / SK "Ten trápny hlas z tvojej nahrávky? Zlá správa:
  presne takto ťa počujú ostatní... skoro." with a big frame-0 text (THAT'S THE REAL YOU / TO SI NAOZAJ TY) and a reaction gag on
  frame 0 (Nori recoils from the phone, a chipmunk pops out of the speaker). Before writing a Short, draft 3 such hooks and pick
  the strongest; keep the claim exactly as true as the sources allow.

## Animation first (owner, 2026-12-03; overrides older lines where they differ)
The owner: text, voice and music are great, but the picture is "mostly emoji" and boring. He wants real drawn cartoon scenes
like the ship sailing on the sea. From now on:
- Every scene is a small drawn cartoon: a drawn SET (props.py: space, sky + sea, city, room/classroom/lab, hills, road...),
  drawn PROPS that move (ship rocking, smoke rising, planet turning, car driving, probe burning, rain, lightning...), and
  Nori or a costumed character ACTING inside the scene (standing on the deck, walking with xs keyframes, reacting), not just
  standing in the corner. Use the scene camera (`cam` x/y/z keyframes) to pan and push in during long explanations.
- Emoji only as small accents (a "?" over a head, a tiny icon): at most 2 per scene, never the main subject. At most ~1 in 5
  scenes may be led by an icon/text gag. A still sheet that looks like "stickers on a coloured background" fails the check.
- Costumes for other people (mascot `spec`): hat pirate / tricorn / tophat / hardhat / bandana / cap / police, eyepatch, beard
  (colour), glasses, fringe, stubble, tie, vest. Give them their own `who` name and shirt colour.
- Each new video adds the 2-4 drawn props its story needs to props.py (reusable, animated, ink outlines, flat colours) and
  lists them in the props.py docstring. Test new props on a still sheet before the voice-over is rendered into a video.
- ACTING (owner, 2026-12-05; principles adapted from the MIT-licensed ClaudeAnimationBase guide, own wording): characters are
  alive in every frame (breathing, blinking, small weight shifts; never frozen), something happens in every scene (an action,
  a reaction or a camera move), every punchline gets a readable reaction (anticipation before a big move, a hold on the face
  after it), emotions change on clear keys (no slow morphs between faces), poses read as silhouettes, props a character touches
  follow the hand exactly, and every cut has a transition or a match on action. Plan the acting in the storyboard (still sheet)
  before rendering: who does what, on which word.
- Thumbnails and covers are drawn too: thumb.py / cover.py `--items items.json` (props + mascots) as the picture, not emoji.
- The long video's thumbnail and the Short's cover are ALWAYS different: different picture/moment, different words, different
  colours (e.g. long: the pirate ship in the storm; Short: the probe burning above Mars).
- Hashtags always go INSIDE the description/caption text (end of the same message), max 5, see "Hand-over format"; not as a
  separate line.

## Shorts, first second and thumbnails (owner, 2026-12-02; overrides older lines below where they differ)
The owner: the first Shorts were 16:9 shrunk into 9:16, the covers/thumbnails were not attractive, and the videos did not grab
the viewer in the first second. From now on:
- Long video: classic 16:9. Short: an ORIGINAL native 9:16 Reel with its OWN script (30-40 s, see VIRAL RULES A, own hook, own scene generator with
  format 'short', style of `examples/metricshort_scenes.py`), voiced separately (`videos/<slug>short_<lang>/`). Never crop or
  letterbox the long video into a Short (assemble.py short is retired). No end card and no cover frame inside a Short: the last
  line must lead straight back into the first line so the Short loops. Trim the tail to ~0.3 s after the last word.
- First second (long and Short): frame 0 already shows the strongest picture of the video and is moving (items with
  `instant: True` are fully on screen at frame 0), a sound hit at 0.0 s, the hook claim as the first spoken words (no
  "Hi, I'm Nori" before the hook; in Shorts no intro at all), one big text with the question/claim on frame 0.
- Thumbnails (thumb.py v2) and vertical covers (cover.py v2): dark saturated background with vignette (no sunburst), ONE huge
  focal object with a coloured glow (--glow), Nori as a big face close-up, red arrow to the object, 2-4 huge words.
  Make 2-3 variants per long video, compare them small side by side, hand over the best (mention the others).
- Hand-over for Shorts: YouTube Shorts -> pick a strong frame from the video as cover (say which second); Instagram -> upload
  cover_vertical.png; TikTok -> upload cover_vertical.png or pick a frame.

## WHO MAKES WHAT FROM 2026-12-13 (owner, 2026-12-12; REPLACES the two schedule sections below where they differ)
"Chcem, aby pre kanál Nowmation, Quietly Legendary, Príbehobox a StoryBox vytváral videá GITHUB! Aby to bolo zadarmo, stále dostupné...
Naučíme sa a Get New Infos budú naše najpremakanejšie videá, a tie vyrábaj ty."
- GITHUB, free, every day (realistic-cartoon-video-studio):
  - make-daily.yml (6:13 Bratislava): Nowmation (EN, "what happens to YOU" on today's top trend), Príbehobox (SK Instagram, any current
    topic incl. politics/crime, facts only; 2D what-if look until the owner approves 3D samples), StoryBox (EN kids, Made for Kids).
    One Short each per day. daily/queue items written by Claude win; otherwise daily/write.py writes from the Wikipedia article of
    the top trend with Cloudflare Workers AI + a fact-check pass; daily/build.py renders with daily/engine and QA gates it.
  - make-ql.yml (5:37): Quietly Legendary Short every day + long every second day from ql/queue (reviewed items).
  - Long videos for Nowmation / Quietly Legendary only when the topic is strong (owner: "keď je zaujímavá téma, nech vytvorí aj short
    aj dlhé; keď je to len taká klasika, tak len shorts").
- CLAUDE (this daily run, 5:12): Get New Infos (EN) + Naučíme sa (SK), long + Short each, the best-crafted videos, every day, TREND
  FIRST. When time is left: write the next days' daily/queue items (Nowmation, Príbehobox) and ql/queue items, because hand-written
  items are better than the automatic ones. Keep daily/engine in sync when the engine changes (copy the files, push).
- OWNER, 2026-12-12 15:19 (overrides the daily-worker look and topic lines above where they differ):
  - Every channel has its OWN voice: GNI en Charon, Naučíme sa sk Puck, Príbehobox sk Charon (owner's pick), Nowmation en Algenib,
    Quietly Legendary en Orus, StoryBox en Aoede (daily/build.py CHANNEL_VOICE, ql/build.py).
  - Nori is ONLY for GNI + Naučíme sa. Nowmation and Príbehobox get a completely different look, captions and voice: the
    "minimal documentary" look of his reference reels (Kernwerte rat experiment, 2wardthelimit hens, DEMIC comfort zone,
    Vysvětlovna map, Nachtgedanken dark serif): one calm muted scene, one idea, ONE word caption at a time, big number cards,
    serif text pages, no emoji, no round-headed cartoon. StoryBox may stay close to the Nori/kids look but quieter, simple story.
    Still samples A/B/C sent 2026-12-12; nothing renders in that look until he says yes.
  - Topics for Príbehobox + Nowmation can be ANYTHING as long as it is viral: history (Hitler assassination attempt), politics,
    what-if, famous experiments/hypotheses (rat utopia), animal behaviour (wolves, hens). Facts only, sources in the caption.
  - Scripts: Príbehobox + Nowmation are written online (trend/fact-checked). Quietly Legendary + StoryBox scripts may be written
    offline in batches (owner may paste batches from Gemini; Claude checks facts and turns them into queue items).
- OWNER, 2026-12-12 15:46-16:08 (overrides the lines above where they differ):
  - Look APPROVED ("Áno, je to dobré... Napojme to"): Nowmation (EN) + Príbehobox (SK) = ONE story told in both languages, mostly famous
    EXPERIMENTS (Kernwerte-style: Asch, Milgram, super-chickens, capuchin fairness...), also history / what-if / trends; each turns to the
    viewer's own life at the end, a real quote only when verified word for word, a send line, a loop. Engine: minimal/ (mini.py look,
    cast.py animals + props, music.py own piano, story.py renderer + QA); GitHub: daily/engine/minimal, daily/write.py write_pair,
    daily/build.py main_minimal. Hand-made pairs go to daily/queue as <date>_nowmation_<slug>.json + <date>_pribehobox_<slug>.json.
  - Voice: Charon "rozprávač" treatment (story.py VOICE_FX) for SK; Slovak TTS misreads long number words ("...päťdesiatjeden" ->
    "jedeň"): every year/number in SK gets a "tts" with separate words.
  - Quietly Legendary + StoryBox scripts come in offline batches from Gemini (ql/gemini_batch1.md 30 stories, daily/storybox_batch1.md
    30 stories). StoryBox: write.py uses the batch text word for word. QL: every Claude run fact-checks and converts 2-3 batch stories
    into ql/queue items (real archive photo IDs, fix the dangling "It all began when..." endings into a true loop line; QL batch #1
    Apollo 12 and #13 Gemini 8 are already made). Gemini's sources/URLs are NOT trusted until checked.
  - Owner-forwarded advice (Gemini, 2026-12-12), adopted: QL: a new shot every 2-3 s, film grain, occasional parallax, a highlight
    circle/zoom on the key detail, quiet real-world ambience (radio crackle, sea, clock, engines), thumbnails = 1 strong archive photo
    + 2-4 words that do not repeat the title, cream/white captions with a soft shadow; Shorts with a long version point to it
    (Related video). StoryBox: search titles parents type ("Learn Colours for Toddlers", "Count to 5 for Kids"), weekly 6-10 min
    COMPILATIONS of 10 Shorts, calm voice + soft music, the same animal faces on every thumbnail. Targets: Shorts "stayed to watch"
    > 70 %, long CTR > 5 %.
  - SLOVAK WORDS (owner, 2026-12-12 16:17, angry about "uklovali" / "nikdy neklove"): every Slovak line uses only plain everyday
    words a normal person says; no rare, bookish, dialect or word-for-word-translated verbs (never "uklovať", "klovať" as a metaphor,
    calques of English idioms). If a word would not be said in a Bratislava pub or a family kitchen, rewrite the sentence. Before voicing,
    read every SK line asking "would 99 % of people use this word?"; when unsure, use the simpler word.
    (2026-12-12 19:42, owner furious about "stlačili najsilnejší šok": ) EVERY SK queue item gets an independent native-editor
    subagent review (only the SK lines) BEFORE it goes into daily/queue: calques ("dať šok", "pokus o"), one tense per story,
    clear who-does-what, nothing used before it is introduced, and the point of the story said in so many words.
    AUTOMATIC GATE (GitHub): daily/build.py sk_gate = Gemini reads every SK item twice before voicing; lines both reads flag stop the
    video and go to Telegram with fixes. .github/workflows/sk-check.yml runs it on every push to daily/queue (Telegram on errors);
    daily/sk_test/old_milgram_bad.json must keep FAILING (proof the gate works). Push queue items, then read the sk-check run.
  - PICTURE = WORDS (owner, 2026-12-12 17:31, angry about the capuchin video): every shot shows EXACTLY what its sentence says at the
    moment it is said, as an ACTION (a hand gives the cucumber to the left monkey and grapes to the right one; the cucumber flies back;
    the child eats the marshmallow). Use story.py actions: prop "hand", "to"+"move_at"+"arc"+"spin", "gone_at". A picture that only
    decorates the sentence fails. Nowmation + Príbehobox are made ONLY from reviewed queue items (Claude or the owner's Gemini batch
    with shot plans: daily/GEMINI_PROMPT_pribehobox_nowmation.md); the AI auto-writer is off for them.
  - COMMENT ASK (owner, 2026-12-12 17:49: "na každom videu musí byť na konci výzva, aby ľudia komentovali"; overrides VIRAL RULES D for
    Nowmation + Príbehobox): the LAST sentence is always a question about the viewer's own life + "Tell me in the comments" / "Napíš to
    do komentárov"; the line before it loops back to the hook. Owner's reference: Nachtgedanken "Benjamin-Franklin-Effekt" reel (ends
    "Wen fragst du morgen um einen kleinen Gefallen?").
  - VOICE WITH EMOTION (owner, 17:49: "prečo nás rozpráva strojovo?"): Chirp 3 HD cannot act; Gemini-TTS (Cloud TTS, model
    gemini-2.5-flash-tts, style prompt) can, ~1 cent per 45 s Short, needs the owner to enable the Vertex AI ("Agent Platform") API
    in project 787961822366. Waiting for his yes; until then Charon "rozprávač".
  - VOICE DONE (owner, 2026-12-12 19:08): Gemini TTS (AI Studio key, GitHub secret GEMINI_API_KEY) Algenib EN / Algieba SK, faster
    style prompt + atempo 1.06, one request per video, Chirp fallback (minimal/story.py VOICE). Works only on GitHub runners.
  - Owner's Gemini batch of 30 pairs: daily/gemini_pairs_batch1.md; daily/import_gemini_pairs.py converts, daily/hand/*.py
    re-choreographs (Gemini's shot plans are decorative: always rewrite them so the picture shows the words, check `story.py
    --still late`). Unreviewed conversions wait in daily/drafts; every run moves 2 reviewed pairs into daily/queue.
  - CLEAR STORY (owner, 2026-12-13, about the marshmallow Nowmation: "To video ja mu absolutne nerozumiem"): the first sentence must make
    sense on its own (no number or group that is explained only later, e.g. NOT "Fourteen children waited... only one made it" before the
    two groups are introduced); tell the experiment in order (who, what was done, what happened), then say the point in one plain
    sentence; no vague lines ("later never came"). Read every pair as a first-time viewer before it goes into daily/queue.
  - TOPICS the owner flags as hugely popular get made first (2026-12-12: "ako naučiť vranu nosiť peniaze" -> crow gifts pair 12-14).
- Engine changes made here must be copied to realistic-cartoon-video-studio/daily/engine (render.py, props.py, props2.py, motion.py,
  voice.py, qa_check.py, cover.py, thumb.py, telegram_send.py, trends.py, brand.py, audio/).

## Daily schedule (owner, 2026-12-10; REPLACES "Who makes what, every day" and "How the owner orders a video" below)
Claude's scheduled run every day at 5:12 Bratislava time, from 2026-12-12:
- **Saturday: StoryBox** = one LONG video (kids, Made for Kids, about 5-8 min, a small story/game with a learning goal) + one
  native vertical Short, drawn animal cast, no subscribe ask (see "StoryBox").
- **Sunday to Friday, alternating by date** (days since 2026-12-13: even = Nori day, odd = Quietly Legendary day):
  - **Nori day**: Get New Infos EN long (8-10 min) + EN native Short, AND Naučíme sa SK long + SK native Short, same topic,
    picked on the day from data (no bizarre "what if" topics here: curious science / body / animals / space / everyday mysteries).
  - **Quietly Legendary** (owner, 2026-12-11): made by the GitHub WORKER (realistic-cartoon-video-studio, make-ql.yml, ql/):
    EN Short EVERY day + EN long every SECOND day, look like Robert Smalls (archive photos, no Nori). The worker only renders
    reviewed items from ql/queue; Claude writes and fact-checks them (every daily run tops the queue up for the next 3 days;
    on QL days Claude does only that, no cloud render). Empty queue = a Telegram note.
- **ChatGPT/Codex every day** (not Claude), alternating: day A the bizarre "what happens if I eat X" Shorts EN + SK, day B the
  business / Slovak stories (Alza, Lidl, Action, Temu, Černák, the Slovak mafia...) SLOVAK ONLY, in their OWN 2D look that must NOT
  look like Nori (details in AGENTS.md "Your job (owner, 2026-12-10)").
  Real people/crime topics: only documented facts (court rulings, reputable news), neutral wording, no claims we cannot prove.
- The Stickman GitHub automation no longer writes scripts with Llama: its daily run only uses reviewed scripts in
  realistic-cartoon-video-studio/stickman/queue (empty queue = no video + a Telegram note).
- The daily run is the owner's explicit order for that day's videos only (no extra versions). Hand-over as in "Hand-over format"
  + Telegram. Log every video in topics_done.md.

## Who makes what, every day (owner, 2026-12-05 evening; replaces the old weekly rhythm)
The owner uses two agents. Claude = this daily scheduled run (cloud, 5:12 Bratislava time). ChatGPT/Codex = on the owner's PC (WSL
Ubuntu, AGENTS.md), started by the owner. Each makes only its own channels/series:
- **Claude, EVERY day: Príbehobox** = "Čo ak...? / What if...?" native 9:16 Shorts (see "What if" below), one topic per day in BOTH
  languages: EN posted on Get New Infos, SK on Naučíme sa (the owner also posts them on his other Instagram). 30-40 s each (VIRAL RULES A), own
  script per language, own cover, own hook. On-screen series name: SK "ČO AK...?" / EN "WHAT IF...?".
- **Claude, every SECOND day: StoryBox** (kids), starting 2026-12-05: days with an even number of days since 2026-12-05
  (12-05, 12-07, 12-09, ...). One native vertical Short with the drawn animal cast (two only if the owner asks).
- **ChatGPT/Codex, EVERY day: Get New Infos (EN) + Naučíme sa (SK)** long videos (8-10 min) + thumbnails + native Shorts, and
  **Quietly Legendary**. Claude does NOT make these any more unless the owner asks in chat.
- Exception 2026-12-05: that day's Príbehobox (SK + EN) is made by ChatGPT/Codex.
- Topics for Príbehobox: research on the day (one vidIQ call after vidiq_balance + web search) for "what if / what happens if" ideas
  that are breaking out; take the first that fits the "What if" rules and was not made in the last ~4 weeks (topics_done.md).
  GNI long videos and Príbehobox must not use the same topic in the same week (check topics_done.md, Codex logs there too).
- STRONGER Príbehobox topics (owner, 2026-12-06, after 'skin 100x thicker' was "weak"): do not just take the first fitting idea.
  From the day's data shortlist 3 candidates, score each 1-5 on (a) personal stakes for the viewer (your body, your life, your
  money, your safety), (b) danger / shock / "I need to know" pull (e.g. what if you stayed awake for a week, drank seawater,
  were swallowed by a whale, fell into a black hole), (c) a real, checked number for the turn, (d) absolute views of the source
  videos (not only the outlier ratio). Take the highest total and write the three scores into the hand-over. Avoid 'a body part
  gets a superpower' (steel bones, thick skin) and any premise of the same family as the previous 3 episodes.
- Renders: in the cloud (2 CPUs) one after the other. On the owner's PC (12 threads; 24.8 fps alone, 2 x 22.4 fps together)
  at most two renders at the same time in total, across both agents; never run voice.py (Whisper) during renders there.
Keep a log in topics_done.md (date, channel/series, topic, who made it, where the topic came from); plan.md keeps the owner's decisions.
PREHLAD.md (Slovak) is the owner's one-page overview of all of this; update it whenever the schedule, channels or hand-over change.

## Every video, no exceptions (owner, 2026-12-05: "the videos must be top viral")
1. HOOK: the first spoken words and frame 0 are the strongest claim/picture of the video (see "Shorts, first second").
   Draft 3 hooks, score them (hookscore.py), use the best.
2. THUMBNAIL / COVER: every long video gets a 16:9 thumbnail (2-3 variants, best handed over), every Short a 1080x1920 cover
   (cover.py), drawn, different from the long video's thumbnail.
3. LOGO + SUBSCRIBE IN THE MIDDLE: at 40-60 % of every LONG video the channel logo (assets/brand/logos/<en|sk>.png,
   render.py item `img`) pops in for ~2 s together with the `subbutton` gag and one tempting line in Nori's voice
   (EN "Follow for a new what-if every day!" style / SK "Daj odber, nové Čo ak... je tu každý deň!" style; vary the line).
   Shorts: NO logo/subscribe gag (VIRAL RULES D: bridge, send/save prompt or loop instead). StoryBox (Made for Kids): logo + a friendly
   "See you next time!" only, NO subscribe ask (YouTube's kids quality principles: no pressure on children).
4. HAND-OVER TO THE PHONE: the owner uploads from his phone and does not need anything saved on the PC. Every run sends the
   final mp4s, thumbnail/covers with SendUserFile, then the texts SEPARATELY for every video and every platform (YouTube long,
   YouTube Shorts, Instagram, TikTok): title, description (sources, credits, hashtags inside the block), YouTube tags, cover to
   pick, posting time. Each platform block is its own message so the owner can copy it on the phone in one tap.

## New formats (owner, 2026-12-05)
All of them still follow "Never render videos unless the owner explicitly says so" and the YouTube rules above. YouTube (July 2026
clarification) does not monetize: the same characters in the same situation over and over, templated storylines, image slideshows
without a real narrative, content made only to shock (repeated violence/loss, animals in exaggerated distress), fake realistic
imagery of real disasters/deaths, and AI personas giving health/legal/money advice. Every format below is built to stay clear of that.

### "What if...?" / "Čo ak...?" = Príbehobox (made by Claude daily; EN on Get New Infos, SK on Naučíme sa, also the owner's other Instagram)
- Bizarre hook, real science answer: "What if I drank 10 Red Bulls?", "What if the person next to me on a plane died?".
  The drawn scenes show the situation itself, step by step, and explain what really happens (body, rules, physics), with 2-4
  checked sources.
- LOOK (owner, 2026-12-06; NO MIXING since the evening: the whole video is either 2D or 3D, see "How the owner orders a video"): 2D cartoon story scenes or 3D (blender3d.py,
  Cycles, rendered once and shared by EN + SK) for the explanation (cross-sections, scale comparisons, physics); frame 0 is
  MID-ACTION (never a still picture), a new shot or transformation every 1.5-2.5 s, HUD badges ('[ 50+ TONS ] ONE GULP'),
  red word-highlight captions, a sound on every pop, 1-2 new drawn props per episode. Details and the 4 reference Shorts:
  VIDEO_MAKER.md "Owner's style references". First episode in this style: examples/whatifwhale_scenes.py.
- NO NORI and no host/main character in Príbehobox (owner, 2026-12-05): "just a video about something, what if..., shown
  normally". A calm narrator voice (second person, "you") over drawn scenes of the thing itself: the hole, the water, the
  body, the plane. People appear only when the story needs them (a person digging, a flight attendant), each scene with its
  own picture. Every rule below that mentions Nori means "the narrator" here; covers show the situation, not Nori.
  Long version 8-10 min or a native Short; same Quality gate as every video.
- Dangerous things (fabric softener, bleach, pills, challenges): ONLY as "why you must never do this": what it does to the body
  in plain words, no amounts or "how much is safe", a clear on-screen warning, and the poison-centre line in the description
  (SK: Národné toxikologické informačné centrum, +421 2 5477 4166, 24 h; US: Poison Help 1-800-222-1222). Never framed as a
  challenge or a dare. Nobody on screen "tries it". No graphic injury pictures.
- Supernatural topics ("my roommate is possessed") on GNI/Naučíme sa only from the science side (sleep paralysis, hypnagogic
  hallucinations, how the brain makes "presences"); never claim possession is real, never mock a religion.
- Death/emergency topics are told calmly and practically (what the crew does, what you can do), no gore, no fake news footage.
- Vary the structure: not every episode opens the same way or uses the same countdown; rotate segments.
- SCRIPT SHAPE (owner, 2026-12-05; adapted from the MIT-licensed what-if-animation skill by FreshStack, own wording; we keep
  OUR drawn style, never their stick-figure look, cast or ElevenLabs voice):
  1. Cold open in the action (0-8 s): two or three quick, escalating mini-demos of the premise, each one picture and one short
     line; the first is small and fun, the next useful, the last a little uneasy (it sets up the turn). If the premise has a
     key word ("steel", "rewind"), say it in every demo and give it the same sound and look each time.
  2. The premise as a big title card: "WHAT IF...?" / "ČO AK...?" plus the premise in four words or fewer.
  3. The fun part: one line of escalating wins.
  4. The turn: the hidden cost, built on ONE real, checked fact with a number, then "That's real." / "To je fakt." The number
     is worked out and written into the hand-over with its source before it goes into the script.
  5. (Shorts: no subscribe line, VIRAL RULES D.)
  6. One more consequence or the surprising flip side (still sourced).
  7. End on an open question or a small threat that leads back into the first line (loop), never a neat resolution.
  Writing: second person, present tense, 3-8 words per sentence, every line is a picture that reads with no text on screen,
  about 2.7 words a second (30-40 s = about 80-110 words). Opening pace: a new shot every ~2 s (about 27+ cuts a minute),
  later every 2-3 s. Pick premises with clear rules and a hidden cost from real science (time, body, senses, physics, money);
  search YouTube first and never remake an existing channel's exact episode: the formula is shared, the story is ours.
- TOPIC RESEARCH also with last30days (free sources only, no paid keys) where the network allows it (on the owner's PC:
  YouTube via yt-dlp and Hacker News work; Reddit and Polymarket are blocked there, so a run without them is fine; the cloud
  blocks most of these sites): `/last30days what if <idea>` or discovery mode
  ("what's exploding in science / what if videos?"). Use it to rank ideas by real engagement, not as a source of facts.

### StoryBox (kids, Made for Kids)
- Recurring drawn cast in props.py: duck (+ baby ducklings), kitten, bunny, puppy (kf talk/hop/happy/wave, facing, phase).
  Use them instead of emoji. Each video = one small story or game with a real learning goal (counting, colours, shapes, opposites,
  animal sounds/homes, kindness, sharing), told slowly with clear words, ending with what we learned.
- YouTube kids quality principles: no heavily promotional content, no scary/peril-for-laughs, no loud repetitive shock,
  no characters crying or in danger as the hook. Every episode must be clearly different (new game, new place, new lesson);
  never the same template with only the animal swapped. Tick "Made for kids". Keep it light (low ad revenue).

### Format idea for Naučíme sa long videos (owner, 2026-12-06): "Odkiaľ to je / Prečo je všade X?"
The owner likes the Czech channel "Odkud to je" (cartoon host; 10-16 min; "Odkud bere Action tak levné zboží?", "Proč je na každém
rohu Dr. Max?", "Kde bere Notino levné parfémy?", "Komu patří obchod ve tvé vesnici?"). Our own take for Naučíme sa (and GNI where
it fits): everyday business mysteries of Slovak/Central European life (chains, prices, products, who owns what), explained by
Nori with drawn scenes and checked sources (annual reports, company registers, news). It is an IDEA for topic research, not a
schedule: Codex may pick it when the data supports it. Never copy that channel's episodes, look or titles; facts about real
companies must be sourced and neutral (no defamation, no claims we cannot prove); no brand logos as the main thumbnail picture.

### Quietly Legendary (true stories: heroes, eerie real events)
- Made from still pictures with stills.py (camera moves, colour grade, grain, vignette, flicker, place/date labels, voiceover +
  music mix). Preview with `--still` first. Narration with voice.py (Google Chirp HD), captions optional.
- Pictures: public domain archives (Wikimedia Commons, Library of Congress, national archives), CC with credit, or drawn/AI
  illustrations clearly labelled as illustration. Never present a generated picture as a real photo of the event. Credits in the
  description. Only real, documented events with 2-4 sources; say what is known vs. legend.
- Eerie but respectful: no gore, no mocking victims, no "this really happened" for unverified ghost stories.

## Hand-over of ChatGPT/Codex videos to the phone (owner, 2026-12-05)
Codex cannot post into the Claude chat. It puts every finished video package in `odovzdanie/<YYYY-MM-DD>/<slug>_<lang>/` on the PC
(mp4s, thumbnail/cover, popisy.md with the per-platform texts) and writes `HOTOVO` into that folder when it is complete.
A Claude scheduled task linked to the PC picks up every folder with HOTOVO and KONTROLA_OK that has no `ODOSLANE` yet
(a folder with HOTOVO but no KONTROLA_OK is NOT sent: report it to the owner as failed quality check), sends the files and the
popisy.md blocks (one message per platform) into its chat, then writes `ODOSLANE`.

## Telegram (owner, 2026-12-05: "every video and every error to my Telegram")
`telegram_send.py` sends to the owner's Telegram bot (token + chat id in ~/.config/kreslene/telegram_token, telegram_chat_id or
env TELEGRAM_BOT_TOKEN / TELEGRAM_CHAT_ID; never in git, messages or files). EVERY run, by EVERY agent, also sends to Telegram:
- each finished video package: `python3 telegram_send.py package <folder>` (mp4s, covers/thumbnails, then every `## ` block of
  popisy.md as its own message: one per platform). Claude's runs write the same per-platform texts into popisy.md for this.
- every failure or skipped step: `python3 telegram_send.py error "<what failed, where, what the owner should do>"`.
- a one-line summary at the end of the run (`telegram_send.py text ...`).
The public bot API takes files up to 50 MB; bigger videos (long videos) get a message pointing to the Claude chat / the PC folder.
If Telegram cannot be reached (no credentials, network blocked), say so once in the run's own hand-over and carry on.

## Setup in a fresh workspace
1. `bash setup.sh` (Python packages, Twemoji icons, fallback voices, brand music)
2. The Google TTS key goes in `~/.config/kreslene/google_tts_key` (never in git). The network allowlist must include `texttospeech.googleapis.com`.
3. End cards: `for c in sk en animals; do for f in long short; do python3 endcard.py $c $f; done; done`

## How to make a video
1. Script in `videos/<slug>_<lang>/script.json` (list of sentences, Nori's voice).
2. `python3 voice.py videos/<slug>_<lang> --lang <lang>` (Google Chirp 3 HD voices: en Charon, sk Puck; Whisper word timing, about 10-15 min).
3. Scenes: one generator for both languages anchored on sentence numbers (style of `examples/tickle_scenes.py`; mascot `who: host`
   is Nori). Vary backgrounds, transitions and visual ideas from video to video. Check one still sheet before rendering.
4. `python3 render.py videos/<slug>_<lang> --out long_raw.mp4`, then `python3 assemble.py long ...`. The Short is its own project
   (`videos/<slug>short_<lang>/`, own script + voice + native vertical scenes), rendered with render.py and trimmed, no end card.
   Animals: `examples/animals_scenes.py` style, `silent: true`, format short.
5. Vertical cover for every Short (for Instagram/TikTok upload, NOT appended to the video): `python3 cover.py --l1 .. --l2 .. --emoji .. --bg .. --glow .. --shirt .. --out cover_vertical.png`.
   `python3 thumb.py --text "..." --emoji "..,.." --expr wow --bg "#..." --shirt "#1fd5ff" (EN) / "#ffbe0b" (SK) --out thumb.png`.
6. Hand over with SendUserFile: the mp4 files and thumbnails, then per platform (YouTube, Instagram, TikTok): title, description
   (sources + "Icons: Twemoji (CC-BY 4.0)"), hashtags, posting time:
   - Naučíme sa: YouTube long 15:00, Short 17:00, Instagram 18:00, TikTok 20:00
   - Get New Infos (US audience): YouTube long 20:00, Short 22:00, Instagram 0:00, TikTok 1:00 (schedule in the apps)
   - StoryBox: weekdays 17:00, weekends 9:00, tick "Made for kids" on YouTube
   Say that all three apps can schedule posts.

## Owner's standing wishes (2026-11-29)
- The owner wants every video to have a real chance to go viral: put extra care into SOUND (clean voice, music ducked under it,
  sound gags on the jokes: render.py `sound` cues incl. boing, ding, record_scratch, choir, steam, kettle, tick, whoosh) and DESIGN
  (a visual gag or reaction for every punchline, not just icons; vary shots; no screen crowded with text: at most ONE text element
  on screen besides the captions).
- Hand over a COMPLETE posting guide in Slovak (one message per platform per video, see Hand-over format): for each file, which platform, exact posting time, title,
  description, hashtags, cover/thumbnail to pick, and the steps to schedule it in the YouTube, Instagram and TikTok apps.
- Engine extras available: `who` mascots with spec keys hat (cap/police), vest, collar, tee, tie, badge, fringe, stubble; poses talk,
  rant, scoop, blow, show, nono; items car, block, newsmic, critter, steamburst, halo, bottle, tumbleweed, policecap; any item can
  take xs/ys keyframes, spin, wobble; mascot `kf` keyframes for red, steam, puff, result. Use them where they make a joke land.

## Quality gate (owner, 2026-11-30): every video 100 % checked, no errors
0. HARD CHECK, every agent, every video (owner, 2026-12-05, after Codex handed over fast, unreadable Shorts that cycled the
   same 2-3 pictures): `python3 qa_check.py videos/<slug>_<lang> --video <final.mp4> --deliver odovzdanie/<date>/<slug>_<lang>`.
   It fails on: voice faster than 2.9 words/s EN / 2.7 SK, a Short outside 65-125 words or 25-45 s, the same scene set-up
   more than 3x, fewer than 60 % different scenes, scenes without a drawn prop, pictures made mostly of plain shapes,
   more than 35 % repeated frames, Nori/a host in Príbehobox. Then OPEN review/kontrola.jpg and look at it, and listen to
   the start, middle and end of the audio. Never fix speed by speeding up the voice (--grate max 1.05 EN / 1.0 SK):
   cut words. Fix and re-run until it passes; after 3 failed tries send `telegram_send.py error` and hand over nothing.
   Only a pass writes KONTROLA_OK; telegram_send.py package and the hand-over task refuse folders without it.
The owner found logic and translation errors in the first cats video. Nothing is handed over until all of this passes:
1. Script logic: never refer to something before it is introduced (no "the third reason" before the first one; no "two tricks"
   followed by a third); every promise is paid off; no non-sequiturs, no repeated phrases close together; jokes must be clear;
   the title is answered in so many words. Facts stay exactly as the sources say (no made-up "half", "most", numbers).
2. "Myth or Fact?" (and any question to the viewer) gives real thinking time: the question line, then a line like
   "I'll give you three seconds" written as {"text": "...", "pause": 3.6} in script.json, an on-screen 3-2-1 countdown during
   the pause (emoji 3️⃣ 2️⃣ 1️⃣ with sound tap), then the answer.
3. Independent review before voicing: a fresh subagent that gets only the script files reviews them for logic, flow, TTS-unfriendly
   wording and, for Slovak, grammar, case/gender, calques/anglicisms and SK-EN alignment (Nori masculine, cat feminine, metric units,
   eye chart 6/6). Apply every valid fix, then review the changed lines again. Slovak lists use "Po prvé / Po druhé".
4. Captions must hit the spoken word: voice.py aligns with Whisper by default; never use --align fast for a video that is handed over.
   After the render, check stills at 3 known words (one early, one middle, one late) and confirm the highlighted caption word is
   the word being said.
5. Still sheet of every scene (plus the quiz countdown) before the full render: nothing cut off, nothing under the captions,
   at most one text element besides the captions.
6. Watch-through check of the final files: quiz pause audible, Short starts on a complete sentence and ends cleanly, end card present.
If the owner reports a mistake in a finished video, fix the cause (script, engine, this file) for the next videos; do not re-render
finished videos unless he asks.

## Hand-over format (owner, 2026-12-06; replaces the older versions: EVERY piece of text is its OWN message)
The owner copies on his phone with one tap. So in the Claude chat AND in Telegram every copyable piece is a SEPARATE message,
never two pieces in one message. Order per video: files first (mp4, thumbnail/cover), then per platform:
- **YouTube long:** 1) info (file, thumbnail to pick, posting time, how to schedule) 2) TITLE alone 3) DESCRIPTION alone
  (text, chapters, sources, "Icons: Twemoji (CC-BY 4.0)" if Twemoji was used, and 3-5 hashtags at the end of the same text)
  4) TAGS alone (comma-separated, ~10-15, under 500 characters).
- **YouTube Shorts:** 1) info (file, which second to pick as cover, posting time) 2) TITLE alone 3) DESCRIPTION alone with
  hashtags inside (#shorts + 2-3 popular ones). NO tags block: the phone app has no tags field for Shorts and tags hardly
  matter for Shorts.
- **Instagram:** 1) info (file, upload cover_vertical.png, posting time) 2) CAPTION alone: text + comment question + EXACTLY
  up to 5 hashtags at the end.
- **TikTok:** 1) info (file, cover, posting time) 2) CAPTION alone: short text + up to 5 hashtags at the end.
The info message may have labels; the title/description/tags/caption messages contain ONLY the text to paste (no "Title:" label
inside; the label goes in a one-line header above a copy box, see telegram_send.py / the Claude chat code block).
Captions for Shorts, Instagram and TikTok are different texts, not copies.

HASHTAGS (owner, 2026-12-06: "only viral ones, max 5, no nonsense"): Instagram max 5, TikTok max 5, YouTube 3-5.
Only big, widely used, relevant tags that people actually search; never invented compound tags (#ScienceReels, #VesmírReels,
#Groundwater-style niche words, #VesmírNaTikToku). Mix (VIRAL RULES F: specific beats generic): at most 1 broad (e.g. #science / #didyouknow), 2-3 topic tags that are
popular on their own (e.g. #space #aviation #humanbody #physics #animals), 1 format tag (#whatif, #learnontiktok on TikTok,
#shorts on YouTube Shorts). SK videos: 2-3 Slovak/Czech tags that really exist and are used (#zaujimavosti #fakty #veda
#vesmir #slovensko, without diacritics) + 2 global ones. Check each tag with a quick search (vidIQ/web) when unsure.

## Engine files
voice.py (TTS + word timings, per-line pause), motion.py (v2 easing/spring/punch/shake), props2.py (v2 props: airliner, cabin,
plugdoor, elephant, altimeter, pressbox, fridge, self-drawing 'draw' annotations), telegram_send.py (Telegram hand-over), props.py (drawn animated props and sets), stills.py (documentary video from still pictures), cover.py (vertical Short covers), render.py (cairo renderer, scenes.json format), assemble.py (end cards, Shorts), thumb.py (thumbnails),
endcard.py, brand.py (channel music and sting), dereverb.py (Piper fallback), audio/ (synth, MIT), examples/ (scene generators).

## How the owner orders a video (owner, 2026-12-06 evening; for EXTRA videos he orders in chat; the daily schedule above wins)
- Extra videos (outside the daily schedule) only when the owner writes "chcem video".
- NEVER mix 2D and 3D in one video: a video is either fully 2D or fully 3D (replaces the "mix" line in the What-if LOOK rule).
- When he writes "chcem video", ask in this order, one step at a time:
  1. Which channel? List all of them:
     - **StoryBox**: kids' 2D animated Shorts (drawn animal cast, Made for Kids).
     - **Get New Infos** (EN) / **Naučíme sa** (SK): educational videos, 2D or 3D, NO bizarre topics (long 8-10 min + Short).
     - **Quietly Legendary**: true stories of heroes and eerie real events, made from archive stills with camera moves, grade and
       narration (stills.py). Made on 2026-12-06: "The enslaved pilot who stole a Confederate ship and sailed his family to
       freedom" (Robert Smalls, EN + SK, 16:9, ~7.5 min, 84 archive pictures).
     - **Príbehobox**: the bizarre "Čo ak...? / What if...?" Shorts (EN on Get New Infos, SK on Naučíme sa).
  2. 2D or 3D? (StoryBox is always 2D.)
  3. Then propose 3-4 topics from data (vidIQ + web), each with source views and the hidden twist, and wait for his pick.
- TOPIC FAMILY the owner wants added (Get New Infos / Naučíme sa, 2D or 3D): business stories of everyday brands, e.g.
  "Prečo je Lidl taký úspešný?", "Kto vlastní Alzu?", "Kto vlastní Kaufland?" (and similar: Tesco, dm, Action, Temu, Shein...).
  Facts only from annual reports, company registers and reputable news; neutral wording, no claims we cannot prove, no brand logo
  as the main thumbnail picture (see "Odkiaľ to je" above).
