# Research: what makes Tsukihime (2021) and Mahoyo work, and how we do it in Ren'Py

Reference only. We copy *craft* (pacing, staging, structure), never names, terms, lore, art, music or UI text. Banned-term list at the end.

## Sources
- 4Gamer interview with Nasu Kinoko, Koyama Hirokazu and Tsukuri Monoji about *Mahoutsukai no Yoru* (2012), English translation on Tsukikan: https://tsukikan.com/misc/4gamer-interview-with-mahou-tsukai-no-yoru-staff (original: https://www.4gamer.net/games/115/G011514/20120511075/)
- RPGSite, *Tsukihime -A piece of blue glass moon-* review: https://www.rpgsite.net/review/16013-tsukihime-a-piece-of-blue-glass-moon-review
- Nintendo Life review: https://www.nintendolife.com/reviews/switch-eshop/tsukihime-a-piece-of-blue-glass-moon · Nintendo World Report: https://www.nintendoworldreport.com/review/68051
- nookgaming walkthrough (bad-end count, choice structure): https://nookgaming.com/tsukihime-a-piece-of-blue-glass-moon-walkthrough-guide/
- ANN review of *Witch on the Holy Night*: https://www.animenewsnetwork.com/review/game/nintendo-switch-playstation-4/witch-on-the-holy-night/.193326
- RPGSite *Witch on the Holy Night* review: https://www.rpgsite.net/review/15232-witch-on-holy-night-review · Siliconera: https://www.siliconera.com/review-witch-on-the-holy-night-is-enchanting/
- Giant Bomb user review ("more like a motion comic"): https://giantbomb.com/witch-on-the-holy-night/3030-37065/user-reviews/2200-32204/
- OpenCritic aggregate: https://opencritic.com/game/14122/view
- TV Tropes, Multiple Endings / Visual Novels: https://www.tvtropes.org/pmwiki/pmwiki.php/MultipleEndings/VisualNovels
- Reference video: Mahoyo PV02 (YouTube KVmyDtQ9Pr0), downloaded at 480p for frame study only → /work/vn/refs (frames + contact sheets; not redistributed).
- Ren'Py 8.6.2 documentation (bundled in the SDK `doc/`: atl, 3dstage, layeredimage, nvl_mode, audio, audio_filters, text tags, cli).

## 1. Prose (both games)
- **Dense first person**, present-feeling past tense, with the narrator's personality *in the syntax*: sentences restart, repeat, self-correct, and use one-word paragraphs as beats. Reviews of the 2021 remake's localisation praise how it kept the author's "eccentric sentence structure" and the text presentation at critical moments (RPGSite).
- **Sensory anchoring** before events: weather, temperature, smell, light. Ordinary detail first, so the uncanny lands harder.
- **Rhythm = presentation.** Key lines are isolated, shown one per screen, sometimes enlarged, and the text speed changes. The page is part of the drama.
- **Daily life vs night**: long, warm, funny daytime scenes (school, meals, banter) build attachment that the night scenes then threaten. Both games spend real time on the mundane; critics call Mahoyo's pacing slow, with uneven chapter lengths (OpenCritic roundup, Siliconera), so we keep the contrast but cap daily-life scenes at about 2.5k words per chapter.
- **Our take:** Sorin's voice is a clerk's. He counts and itemises, uses fares and ledgers as metaphors, and has a dry wit. Short beat paragraphs come at turns. See sample_scene.md.

## 2. Pacing
- Nasu in the 4Gamer interview, on Mahoyo: the aim was something like Hollywood, with *a small climax every five minutes*.
- Tsukihime structure: days as chapters, each night ending on a hook; long common route, then the route split.
- **Our take:** 1 chapter = 1 night, each with (a) a warm daytime scene, (b) an echo or step-in, (c) a set piece or reveal, (d) a cliffhanger at the next forecast update. That is roughly a beat every 1.2–1.5k words.

## 3. Route structure and bad ends
- Tsukihime remake (Near Side): two heroine routes; the **main endings unlock in sequence**; there are **many bad endings** (one guide counts 21 dead ends plus 3 story endings, nookgaming), some caused by choices several chapters back; there is a **flowchart** to jump back to scenes (praised for convenience, called unwieldy on small screens), and an option to skip already-read scenes. Reviewers report about 40 h for 100% (RPGSite).
- **Comedic help corner tradition:** after a bad end, an optional fourth-wall comedy skit hosted by a heroine explains what went wrong and how to avoid it ("Teach Me, Ciel-sensei!" in Tsukihime, a tradition since the 2000 original). Completing all of them gives a final bonus.
- **Our own take (original):** *LOST & FOUND, Unclaimed Endings.* Wren, the drowned girl, runs the ferry company's lost-property office and files Sorin's corpse as lost property. Ballast the terminal cat stamps it. Every skit ends with a **claim ticket** (an in-world object that fits our ticket motif) carrying the actual hint, stamped UNCLAIMED. All 18 tickets unlock "Everything Claimed". The difference from the reference: the host is a ghost character with her own arc, so the joke has a sad undertow that pays off in the True End, and the format is a lost-property counter rather than a classroom lesson.
- Lessons we adopt: bad ends must **teach a rule** (every bad end in PLAN.md names its rule); add **"skip to next choice"** and a flowchart that works on a phone (big nodes, scroll); and each bad end should be reachable in under 10 minutes from a save via the flowchart.

## 4. Mahoyo "VN action" presentation
From the 4Gamer interview (director Tsukuri Monoji, art Koyama Hirokazu, script Nasu Kinoko) plus PV02 frame study:
1. **Layout thinking from animation.** The director explains the "layout" approach: finished illustrations are **cut into parts and recomposed** with camera moves and paths. Rule: *no two characters standing face-on talking*. A dedicated in-house editing tool was built for this.
2. **Few images, programmatic motion.** One example animal is two images plus programmed motion blur, opacity cycling and bobbing. One battle venue had **no background art**: it was built from cut-and-pasted pieces, hue shifts, programmatically drawn seam lines, brightness, contrast and scale changes. Another battle was made from a single background.
3. **Sound is directing.** The director tuned BGM and SE timing and volume himself, and "before the swing", asked what the surroundings would be like (build-up, silence, then impact).
4. **Frame study (PV02):** floating text without a box (small at top-left, or centred like subtitles); extreme close-up crops of sprite parts (eyes, hands, objects); diagonal split compositions; desaturated or soft-blurred flashbacks; **foreground layers** (rain on glass, window frames) for depth; silhouettes against a coloured sky; glowing circles with particles and light streaks; white flashes; character name cards.
5. Reception: ANN and RPGSite praise the presentation; a Giant Bomb user review says it feels "closer to a motion comic" than a typical VN. That is the target feel.

**Why this fits us:** we can't pay for art, so Mahoyo's method (few images, cut into layers, moved by code, sold by sound timing) *is* our art strategy.

## 5. Technique → Ren'Py 8.6 mapping

| Technique | Ren'Py feature | Our use |
|---|---|---|
| Camera pan, push, tilt, whip | `camera` statement + ATL (`xalign`, `zoom`, `yalign`, warpers `easein/easeout`) | `cam_push`, `whip`, tilt in every set piece |
| Layered parallax depth | 3D stage: `camera` with `perspective True`, images at different `zpos` | BG cut into fg/mid/bg layers |
| Sprite motion, leaps, arcs | ATL `linear/ease`, `spline`, `knot`, `parallel`, `block`/`repeat` | Ione's drop, Crane's leaps |
| Cut-ins (close-up parts) | `Crop` / ATL `crop` on the sprite layer + `zoom`, shown in a strip with a mask | eyes, wrist, lance barb |
| Flashes, freeze, desaturate | ATL `matrixcolor` (BrightnessMatrix, SaturationMatrix), `Solid` + alpha | `flash_white`, `freeze_desat` |
| Screen shake | ATL `xoffset/yoffset` loops on the camera or master layer | `shake_small/big`, `run_shake` |
| Ghost double image | the same image twice, the second with alpha 0.4 and a delayed ATL | echo-wearing |
| Glow lines and circles | ATL `crop` reveal on line art, additive blend (`blend "add"`), particles via `SnowBlossom` / custom `Sprites` | ledger lines, bell rings |
| Boxless floating text | NVL mode with a custom `nvl` screen positioning lines freely, or `centered` / `text` displayables | "drift" mode |
| ADV box | `say` screen | ticket band |
| Text beats synced to sound | `{w=0.8}`, `{p}`, `{cps=10}`, `{nw}`, `{fast}`; voice/SFX on `{w}` via `renpy.sound.queue`, or custom text tags | stingers on beats |
| Custom per-letter effects | custom text tags (`config.custom_text_tags`) | `{shake}`, `{drip}` |
| Music changes mid-scene | `play music ... fadein/fadeout`, `queue`, `stop ... fadeout 0` | hard cuts at step-ins |
| Layered / adaptive music | extra channels via `renpy.music.register_channel`, started together; `renpy.music.set_volume(v, delay, channel)` to fade stems in and out | fight stems |
| Underwater / muffled | Ren'Py audio filters (`audio_filters`: Lowpass, Reverb, Delay…) on a channel | drowning moments |
| Timed choices | `screen` with `timer` + `Jump` | BE15, Canal Chase |
| Flowchart, ending list | custom screens + `persistent` sets | jump to reached choices |
| Skip read text | built in (`Skip`), plus "skip to next choice" via a custom action | QoL |

## 6. Ren'Py on this box (ARM64 Debian, headless)
- **Ren'Py 8.6.2 ARM SDK** (`renpy-8.6.2-sdkarm.tar.bz2`) downloaded to /work/vn/tools and extracted after installing `bzip2`, which was missing. The SDK ships `lib/py3-linux-aarch64`, so it runs natively here.
- `./renpy.sh the_question lint` → OK (about 6 s).
- **Web export:** web DLC (`renpy-8.6.2-web.zip`) installed; `./renpy.sh launcher web_build the_question --destination …` → OK, produced `index.html` + `game.zip` (11.9 MB), 585 files packaged.
- **ATL/audio probe** (`tools/atl_probe`, feasibility only): 3D-stage camera with `perspective` + `zpos` layers, camera shake, `matrixcolor` flash/desaturate, crop cut-in, extra music channels + `set_volume` stem fades, a custom text tag, NVL + `{w}`/`{cps}`/`{nw}` → **lint clean** (8.6.2, 6 Dec 00:46).
- Launch test (native under xvfb + web in headless Chromium/SwiftShader) is queued in heavyq as `vn-feas`. Result: see STATUS.md.

## 7. Banned terms (to grep in check.sh)
Names, places and terms from the reference works must never appear in our script or UI, e.g. Tsukihime, Mahoyo, Type-Moon, Shiki, Arcueid, Ciel, Aoko, Alice, Soujuurou, Akiha, Kohaku, Hisui, Roa, Nrvnqsr, Misaki, "Dead Apostle", "True Ancestor", "magus", "Mage's Association", "Burial Agency", "Mystic Eyes", "lines of death", "Reality Marble", "Magic Blue", "Sensei" corner titles, "Tatari". Also no knife-wielding narrator and no "seeing where things die" imagery.
