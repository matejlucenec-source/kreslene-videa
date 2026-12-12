# Repozitáre od majiteľa (2026-12-06) — čítať pred každým videom (Claude aj Codex)

Majiteľ chce, aby sme z nich poskladali vlastný bezplatný „video maker“ na krajšie náučné videá a Shorty.
Licenciu každého overiť pri prvom použití (kanály sú speňažené: bez licencie alebo s NC licenciou = nepoužiť kód, iba nápady).
Žiadne platené API kľúče bez výslovného súhlasu majiteľa s cenou.

| Repo | Na čo | Licencia (overiť) |
|---|---|---|
| https://github.com/remotion-dev/remotion | videá v React/TypeScript, plynulé animácie, titulky, šablóny | Remotion License: zadarmo pre jednotlivca / firmu do 3 ľudí |
| https://github.com/midrender/revideo | ako Motion Canvas/Remotion, render cez API, animované vysvetľovačky | MIT |
| https://github.com/manimCommunity/manim | matematické/vedecké animácie (grafy, schémy, vzorce) | MIT |
| https://github.com/Zulko/moviepy | strih, skladanie, efekty v Pythone | MIT |
| https://github.com/mifi/editly | deklaratívny strih z JSON (prechody, titulky) | MIT |
| https://github.com/browser-use/video-use | AI strih/tvorba videa cez agenta | overiť |
| https://github.com/bradautomates/claude-video | Claude skill na tvorbu videí | overiť |
| https://github.com/ItsssssJack/claude-video-2 | Claude skill na tvorbu videí | overiť |
| https://github.com/zhuyansen/awesome-claude-video-skills | zoznam Claude video skillov (zdroj nápadov) | overiť |
| https://github.com/topics/claude-video-effects?l=python | GitHub téma: Python efekty pre Claude | — |
| https://github.com/Vibha-Ramprakash/claude-video-effects | video efekty pre Claude | overiť |
| https://github.com/EveryInc/product-launch-video | skill na promo/launch video (štýl pohybovej grafiky) | overiť |
| https://github.com/iart-ai/explainer-video-skills | skill na vysvetľujúce videá | overiť |
| https://github.com/appariciojunior/video-editor-skills | skill na strih videa | overiť |

Ďalšie, už zapísané v AGENTS.md: OpenMontage (len Quietly Legendary), last30days, paper-lookup, what-if-animation (FreshStack),
ClaudeAnimationBase.


## Pravidlá pre virálne Shorts/Reels/TikTok (pridané 2026-12-11)
| https://github.com/vyralcontent/content-skills | 7 skillov zo štúdia 200 000 virálnych videí: háčiky, YouTube Shorts (VVSA, slučky), Reels, TikTok, titulky a výzvy | MIT (kópia v ext/vyral-content-skills) |
| AgriciDaniel/claude-youtube (MIT) | ext/claude-youtube | YouTube growth skill: channel audit, Shorts package (hook, visual change every 3 s, loop, VVSA >= 60 % check, long-form bridge), thumbnails, SEO metadata (Shorts title 4-6 words / 20-40 chars, keyword first; first 125 chars of the description), analytics diagnosis. Note: it calls 30-45 s a "dead zone" (13 s or 60 s); our rule stays 30-40 s from the owner's data and vyral (CLAUDE.md A, H). Added 2026-12-12. |
| mvanhorn/last30days-skill (MIT) | ext/last30days-skill | What people are talking about right now: Reddit, X, YouTube, TikTok, HN, Polymarket, GitHub, web, ranked by engagement. In the cloud only HN works (Reddit, Google Trends and Google News are blocked); on the owner's PC also YouTube via yt-dlp. Added 2026-12-12. |
| trends.py (ours) | trends.py | Free daily scan from the cloud: Wikipedia top-read articles EN + SK (yesterday) + Hacker News top. Run it in every topic step; take a trending subject only when it fits the niche rules (no politics, crime, celebrities, adult). Added 2026-12-12. |
