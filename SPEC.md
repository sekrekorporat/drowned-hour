# SPEC — THE DROWNED HOUR, M1 (the truth; update this first)

Engine: Ren'Py 8.6.2, 1280×720, web (GitHub Pages) + desktop. Story canon: plot_iterations.md v6 / PLAN.md v0.2.

## Content in M1
| Part | File | Contents |
|---|---|---|
| Prologue "Overtime" (Night 0) | game/script/prologue.rpy | cold open (High Water, NVL), booth 02:40, courier echo, choice step in / stay, ★1 First Step-In (NVL drift, camera run, cut-ins, fight stems), choice let go / hold (BE01), the forecast at Bollard Nine, title card |
| Ch1 A, morning | game/script/ch1a.rpy | noodle barge (Abena, Tamsin, loop-twos, grey strand, Gazette map), Harbourmaster's Office (Ruth, bells, Pell, watch 03:11, portrait) |
| Ch1 B, shift | game/script/ch1b.rpy | Sodden bow, Linus at the window, Pim's warm coin (BE02), Tamsin's noodles (3 options), the voice under the pier (BE04), Crane books the 03:00 on the seventh |
| Ch1 C, 02:00 | game/script/ch1c.rpy | ★2 Pier Nine 02:00 (Ione falls, Tallied, Crane across the water, boathook choice BE03, bells), route-weight choice (Ione / Tamsin), forecast clearer, dawn faint, end card |
| Skits | game/script/skits.rpy | Lost & Found skits BE01–BE04 (Wren + Ballast), each teaches one rule |
| Systems | game/systems/core.rpy, lostfound.rpy | characters, camera/ATL kit, fight stems, QA/autoplay harness, bad-end flow, claim tickets, Lost & Found / Music Room / Credits screens |

Word count (Ren'Py lint): ~10,800 words in 609 blocks. PLAN target for M1 was ~17k: **short by ~6k** (see HANDOFF).

## Choices (menu_key → index 0 is always the safe/main option)
pro_step (step in / stay) · pro_hold (let go / hold → BE01) · ch1_coin (give back / keep → BE02) · ch1_noodles (eat / ask about the grey / skip: noodles_skipped+1) · ch1_voice (ignore / answer → BE04) · ch1_hook (take hook / run → BE03) · ch1_after (Ione: ione_trust+1 / Tamsin: tamsin_bond+1; sets ch1_choice).

## Variables carried to Ch2
drowned, forecast, ione_trust, tamsin_bond, noodles_skipped, has_hook, ch1_choice, clues (set of planted clue numbers: 1–17 and 19), persistent.tickets/endings.

## Audio
Music (game/audio/music): booth_night, main_theme, noodle_barge, echo_layer, pier_fight_perc/str/lead (synchronised stems), sting_count, bad_end, wren_waltz. SFX (game/audio/sfx): 18 procedural effects.

## QA flags
- Native: env `DH_AUTOPLAY=<path>` (main_ione, main_tamsin, be01–be04) plays a path unattended; `DH_QA=<mark>` stops at a mark and saves `DH_OUT/<mark>.png`. Marks: title, choice, nvl, sp1, forecast, dialogue, sp2, choice2, ending, skit.
- Web: `?path=<path>&qa=<mark>`; logs `DH QA_READY <mark>` to the browser console (tools/webqa/shot.py waits for it).
- Test entry: `tools/check.sh` (lint, banned terms, clue check, autoplay of all six paths).
