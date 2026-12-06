# Video maker v2: the best of the owner's repositories + our Nori engine (2026-12-06)

Read this before every video (Claude and Codex). It is our own wording of ideas taken from the repositories in REPOZITARE.md.
Code is ours; nothing is copied from non-commercial repos (Vibha claude-video-effects = PolyForm Noncommercial,
appariciojunior video-editor-skills = CC BY-NC: ideas only). MIT repos (claude-video-2, video-use, explainer-video-skills,
claude-video, product-launch-video, editly, revideo, manim, moviepy) may be reused with credit.

## Architecture (decided 2026-12-06)
- Core renderer stays **render.py + props.py (pycairo)**: Nori, props, sets, scene generators keep working, no browser, no
  downloads at render time, runs the same in the cloud and on the PC.
- **motion.py** (new): one easing/spring/camera library used by every keyframe (ideas: Revideo timingFunctions/spring,
  Remotion spring, Manim rate_functions, editly easings).
- **Manim CE** (MIT, optional, Cairo renderer, no LaTeX): self-drawing diagrams, counters and graphs as transparent clips.
- Remotion/Revideo/editly/MoviePy: reference only (rebuilding the cartoon engine in TypeScript is not worth it; MoviePy is
  slower than what we have).

## Motion rules (claude-video-2 references/motion-craft.md, product-launch-video, editly)
- Moves last 8-18 frames; big camera moves 0.8-1.2 s. Stagger 2-3 frames between items. Hold a finished state >= 0.6 s.
- Landings ease-out (expo/cubic), exits ease-in and shorter than the landing. Overshoot max ~4 % (pops may use back-out).
  Never linear motion on something the eye follows.
- Something changes at least every 1 s (every 0.5-1 s in the first 3 s). No shot shorter than 0.3 s, no flashes.
- Camera: slow drift always on (sine, 6-12 s); punch-in 1.08-1.15x in ~0.18 s on the key word (number, punchline), then hold;
  zoom in on a detail and come back; parallax: background 0.3x, foreground 1.2x of the camera move. Max zoom 2x.
- "See then hear": the picture lands 0.1-0.2 s BEFORE its word (Whisper timestamps). Never reveal two new things at once.
- The turn: hold the "before" 0.7-1 s, then crash the "after" in with overshoot + colour flash + sound hit.
- Living line: outlines "boil" slightly every 2 frames; props draw themselves on (outline first, then fill) over 0.4-0.5 s;
  arrows and circles draw themselves toward the focal prop.
- Transitions are motivated, never random: whip/push in the direction the story moves (0.3-0.5 s, expo), iris for a reveal,
  zoom-through for "go inside", match cut when the same object stays in place. Each transition gets a whoosh.

## Captions (video-use helpers, Remotion template-tiktok)
- 1-3 words per chunk, UPPERCASE optional, never on screen under 0.35 s; the spoken word pops (1.15 -> 1.0 spring) and is coloured.
- 9:16 safe area: no text in the top 12 % (0-230 px) or bottom 18 % (1575-1920 px); key subject around y 960.

## Story and pacing (explainer-video-skills, product-launch-video, what-if-animation)
- One core idea per video; one analogy carried through every scene.
- Crescendo: never open on the biggest number; build to ONE climax number, shown largest and held longest.
- Storyboard row per scene before rendering: VO / VISUAL / KEY MOTION / TRANSITION + the exact word it lands on / CAPTION.
- Hook = the viewer's own stakes; the subject is on screen within 1 s; captions burned in (most views are muted).

## Sound (video-use SKILL.md)
- About 8 effects per 18 s, each tied to a visible event, placed on its attack; whooshes on transitions, a low hit on the turn.
- Music ducked 12-15 dB under speech; final loudness about -14 LUFS / -1 dBTP; 30 ms fades at every cut.

## QA (claude-video-2 pacing_check/loop_check, claude-video frames.py, product-launch-video critics)
- qa_check.py also measures pacing from pixels (dead gaps, shots under 0.3 s) and the loop seam of Shorts.
- Harsh critic: a fresh subagent scores ~12 stills 1-10 (composition, motion, readability, idea); fix the worst until all >= 8,
  max 3 passes. When qa_check fails: STOP and report to the owner (owner, 2026-12-06), repair only on his order.

## Research helpers
- bradautomates/claude-video (MIT): "watch" a reference video (frames on scene changes + transcript) to study what the top
  Shorts do; never copy their episode.
- last30days, vidIQ (one call a day), paper-lookup for sources (see AGENTS.md).

## Owner's style references for Čo ak / What if (2026-12-06, analysed with vidIQ watch)
The owner: "our What-if / bizarre-explainer videos must look like these" (Nori long videos stay as they are).
1. youtube.com/shorts/hPNpjXvzJv0 (E-6B wire plane, 76 s): semi-realistic 3D, clay/CAD shading, no outlines, real sky/haze;
   physics-simulated cable, x-ray/wireframe cutaways, HUD badges ("[ 4.5 MI ] ALONG THE WIRE"), continuous camera through scales,
   shots 1.5-3.5 s, change every 1-2 s, radar-sweep wipes, whip pans; engineering puzzle -> step-by-step solution; loops.
2. youtube.com/shorts/xAojVWydccM (SK "Čo sa stane, keď zomrieš... tvoj telefón", 46 s): flat 2D vector, thick black outlines,
   stick bodies with big oval heads, saturated colours, checkered floors, detailed simple interiors; puppet/cut-out rig,
   pose-to-pose snaps, sweat drops, pixel-dissolve FX; FULL-SCREEN UI MOCKUPS (phone lock screen, calendar, bank vault) between
   cartoon shots; hard cuts every 1.5-3.5 s; 1-3 word captions; real case study (QuadrigaCX) + practical tip + follow CTA.
3. instagram.com/reel/DgmXRfJtyZK (SK "Predstav si, že by všetky zvieratá...", 53 s): same flat 2D look; frame 0 = shocked
   character in a busy scene with bubbles popping; 18+ hard cuts in 52 s; punch zoom-ins on punchlines; vignette darkening for the
   dark twist; red word-highlight box on captions; SFX on EVERY pop (whoosh, ding, alert, slide whistle, applause); escalating
   scenarios -> dark twist -> comment question.
4. youtube.com/shorts/JhbE8_nvLs4 (PL well, 97 s): 3D cross-section of ground + house, things fall in and snap together,
   particles/fluids (dirt, water, gravel), arrows for pressure/flow, constant vertical camera travel and macro zooms,
   a failure -> fix micro-loop every ~3 s, frame 0 = mid-action (excavator bucket throws dirt at the camera).
Common rules we adopt: frame 0 is MID-ACTION (never a still picture), the hook sentence is spoken over movement; a new shot or
transformation every 1.5-2.5 s; mix cartoon acting with full-screen diagrams/UI/cross-sections; every pop has a sound; captions
1-3 words with the spoken word highlighted; micro-loops problem -> fix; end on a question for comments.
Engine notes: Blender (bpy 5.3) runs in the cloud: Cycles 16 samples 1080x1920 ~18 s/frame on 2 CPUs (540x960 ~4-5 s),
Workbench ~1.5 s/frame (flat clay), EEVEE unusable without a GPU (~106 s/frame).
