# Prehľad: kto čo robí, kedy a kam sa čo ukladá
Stav k 11. 12. 2026 (pridané pravidlá viralnosti: Shorty 30–40 s, hook v 1. zábere, bez výzvy na odber v Shortoch, pripnutý komentár; CLAUDE.md „VIRAL RULES“). Podrobné pravidlá: `CLAUDE.md` (pre všetkých) a `AGENTS.md` (pre ChatGPT/Codex). Ak sa niečo líši, platí CLAUDE.md.

## 1. Kanály a série (platí od 12. 12. 2026, rozhodnutie majiteľa 10. 12.)
| Kanál / séria | Jazyk | Čo to je | Kto robí | Kedy |
|---|---|---|---|---|
| **Get New Infos + Naučíme sa s Norim** | EN + SK | dlhé video 8–10 min + vlastný Short v každom jazyku (spolu 4 videá) | Claude | každý druhý deň (13. 12., 15. 12., …, okrem sobôt) |
| **Quietly Legendary** | len EN | skutočné príbehy z archívnych fotiek: dlhé + Short | Claude | v ostatné dni (14. 12., 16. 12., …, okrem sobôt) |
| **StoryBox** | EN | detské video so zvieratkami (Made for Kids): dlhé + Short | Claude | každú sobotu |
| **Bizarné „Čo sa stane, keď…“** | EN + SK | Shorty, vlastný 2D vzhľad, iný ako Nori | ChatGPT/Codex | každý druhý deň |
| **Firemné a slovenské príbehy** (Alza, Lidl, Action, Temu, Černák, mafia…) | len SK | dlhé + Short, vlastný 2D vzhľad | ChatGPT/Codex | každý druhý deň (striedavo s bizarnými) |
| **Stickman automatika** (GitHub) | EN + SK | Llama už nepíše scenáre; video vznikne len zo skontrolovaného scenára v `stickman/queue` | — | keď je scenár v zásobníku |

## 2. Denný časový plán (čas Bratislava)
| Čas | Čo sa deje | Kde |
|---|---|---|
| **5:12** | Claude: ranný beh (naplánovaná úloha „Denne Nori / Quietly Legendary / StoryBox (Claude)“): podľa dňa Nori EN+SK, Quietly Legendary EN alebo StoryBox → kontrola → render → pošle do chatu a do Telegramu | cloud Anthropicu |
| počas dňa | ChatGPT/Codex: Get New Infos + Naučíme sa + Quietly Legendary. Spúšťa ho majiteľ príkazom v Ubuntu: `cd /mnt/c/Users/inzer/Documents/kreslene-videa && codex` | PC majiteľa (WSL Ubuntu) |
| **17:47, 20:47, 23:47** | Claude: úloha „Odoslanie videi od ChatGPT do mobilu“ pozrie `odovzdanie/` na PC a nové hotové videá pošle do chatu | PC majiteľa (musí byť zapnuté, aplikácia Claude otvorená) |

## 3. Kam sa čo ukladá
| Čo | Kde | Poznámka |
|---|---|---|
| Videá od Claude | cloud → **chat v aplikácii Claude** (mobil) | na PC sa nič neukladá |
| Videá od ChatGPT – pracovné súbory | PC: `Documents\kreslene-videa\videos\<názov>_<jazyk>\` | nekomitujú sa do gitu |
| Videá od ChatGPT – hotový balík | PC: `Documents\kreslene-videa\odovzdanie\<RRRR-MM-DD>\<názov>_<jazyk>\` | mp4 + `thumbnail.png` / `cover_vertical.png` + `popisy.md` + prázdny súbor `HOTOVO` |
| Označenie odoslaného balíka | ten istý priečinok, súbor `ODOSLANE` | zapíše ho Claude po odoslaní do mobilu |
| Doplnky pre ChatGPT: last30days (témy podľa Redditu, HN, Polymarketu – zadarmo), stickman (len kanál Stickman) | Ubuntu: `~/skills/` | žiadne platené kľúče |
| OpenMontage (len pre Quietly Legendary) | Ubuntu: `~/OpenMontage` (vo Windows `\\wsl$\Ubuntu\home\<meno>\OpenMontage`) | len bezplatné zdroje, žiadne platené kľúče |
| Kód, pravidlá, scenáre, generátory scén | GitHub `matejlucenec-source/kreslene-videa` + kópia na PC | Claude mení cez pull request, majiteľ ho zlúči (Merge) |
| Denník tém | `topics_done.md` | každé video: dátum, séria, téma, kto (Claude/Codex), odkiaľ téma |
| Rozhodnutia majiteľa | `plan.md` | |
| Google TTS kľúč | `~/.config/kreslene/google_tts_key` (v Ubuntu na PC aj v cloude) | **nikdy** do gitu, správy ani súboru |

## 3b. Telegram
Každé hotové video (do 50 MB), obaly, popisy pre každú platformu zvlášť, chybové hlásenia a krátke zhrnutie každého behu chodia aj do Telegramu (bot nastavený skriptom `_priprava/telegram-nastavenie.sh`). Videá nad 50 MB (dlhé videá) Telegram bot neprenesie: príde správa, že sú v chate Claude a na PC v `odovzdanie`.

## 4. Čo musí mať KAŽDÉ video
1. **Hook** v prvej sekunde: najsilnejší obraz + najsilnejšia veta (3 návrhy, skóre `hookscore.py`, vyberie sa najlepší).
2. **Náhľad/obal**: dlhé video 16:9 náhľad (2–3 varianty), Short obal 1080×1920; kreslené, nie emoji.
3. **V strede DLHÉHO videa logo + výzva na odber** (tlačidlo SUBSCRIBE / ODBERAŤ). V Shortoch výzva na odber NIE JE (od 11. 12., pravidlá z vyral content-skills): na konci odkaz na dlhé video alebo len slučka. StoryBox: len logo, bez výzvy (detský obsah).
4. **Kreslené scény** (Animation first): kulisa + pohyblivé rekvizity + Nori, ktorý hrá v scéne (v Príbehoboxe Nori NIE je: len rozprávač a nakreslená samotná situácia). Emoji len ako malý doplnok.
5. **Fakty so 2–4 overenými zdrojmi** v popise. Nič nevymyslené.
6. **Kontrola kvality**: nezávislá kontrola scenára, náhľad všetkých scén, titulky sedia so slovami, prezretie hotového videa. **Povinne pred odoslaním:** `qa_check.py` (rýchlosť hlasu, počet slov, rôznorodosť scén, kreslené rekvizity, opakujúce sa zábery, žiadny Nori v Príbehoboxe) + agent si pozrie `review/kontrola.jpg`. Kým neprejde (súbor `KONTROLA_OK`), nič nejde do Telegramu ani do mobilu.
7. **Odovzdanie do mobilu**: súbory + pre KAŽDÉ video a KAŽDÚ platformu samostatná správa (YouTube / Shorts / Instagram / TikTok): názov, popis so zdrojmi a hashtagmi vnútri, tagy, ktorý obal, čas zverejnenia.

## 5. Časy zverejnenia (zverejňuje majiteľ sám z mobilu)
| Kanál | YouTube dlhé | YouTube Short | Instagram | TikTok |
|---|---|---|---|---|
| Naučíme sa (SK) | 15:00 | 17:00 | 18:00 | 20:00 |
| Get New Infos (EN, US publikum) | 20:00 | 22:00 | 0:00 | 1:00 |
| StoryBox | – | pracovné dni 17:00, víkend 9:00 („Made for kids“) | rovnako | rovnako |

## 6. Čo nikto nesmie
- Nič zverejniť ani nahrať na sociálne siete (majiteľ nahráva sám).
- Renderovať videá bez príkazu (naplánované úlohy a „sprav to“ sú príkaz).
- Opakovať tému z posledných ~4 týždňov (`topics_done.md`), robiť dve videá po sebe s rovnakou štruktúrou.
- Robiť cudzie série: Claude nerobí GNI/Naučíme sa/Quietly Legendary, ChatGPT nerobí Príbehobox/StoryBox (ak majiteľ nepovie inak).
- Dvaja naraz v jednom priečinku videa; viac ako 2 rendery naraz na PC; Whisper (voice.py) počas renderov.
- Nebezpečné témy (aviváž, bielidlo, výzvy) inak než „prečo to nikdy nerob“ + číslo toxikologického centra (SK 02/54 77 41 66, US 1-800-222-1222).

## 7. Keď niečo nejde
- Video od ChatGPT neprišlo do mobilu → je PC zapnuté a aplikácia Claude otvorená? Je v balíku súbor `HOTOVO`? Alebo napíš Claudovi „pošli videá od ChatGPT“.
- Ranné video od Claude neprišlo → push notifikácia povie prečo; v aplikácii Claude je beh medzi naplánovanými úlohami.
- Zmena pravidiel → povedz Claudovi, upraví `CLAUDE.md`/`AGENTS.md` a pošle pull request na zlúčenie.

## Kto čo robí od 13. 12. 2026
| Kanál | Kto | Kedy | Čo |
|---|---|---|---|
| Get New Infos (EN) + Naučíme sa (SK) | Claude (ranný beh 5:12) | každý deň | dlhé video + Short, najpoctivejšie, téma z trendov dňa |
| Nowmation (EN) | GitHub zadarmo (6:13) | každý deň | Short „What happens if…“ k najčítanejšej téme dňa |
| Príbehobox (SK Instagram) | GitHub zadarmo (6:13) | každý deň | Short o najaktuálnejšej téme (aj politika, zločin – len fakty), zatiaľ 2D |
| StoryBox (EN, pre deti) | GitHub zadarmo (6:13) | každý deň | Short s kreslenými zvieratkami a jednou vecou na naučenie |
| Quietly Legendary (EN) | GitHub zadarmo (5:37) | Short denne, dlhé každý 2. deň | skutočné príbehy z archívnych fotiek |
GitHub píše scenáre sám cez bezplatnú Cloudflare AI z článku na Wikipédii (fakty skontroluje druhé kolo AI). Keď má Claude čas,
napíše scenáre dopredu ručne (lepšie). Čo neprejde kontrolou kvality, nepríde. Spustiť hneď: zmeň súbor daily/run_now v repozitári
realistic-cartoon-video-studio alebo GitHub → Actions → „Daily free Shorts“ → Run workflow.
