# SPEC — THE DROWNED HOUR, version 0.4: Prologue + Nights 1-4 (the truth; update this first)

Engine: Ren'Py 8.6.2, 1280×720, web (GitHub Pages) + desktop. Story canon: plot_iterations.md v6 / PLAN.md v0.2.

## Content in M1
| Part | File | Contents |
|---|---|---|
| Prologue "Overtime" (Night 0) | game/script/prologue.rpy | cold open (High Water, NVL), booth 02:40, courier echo, choice step in / stay, ★1 First Step-In (NVL drift, camera run, cut-ins, fight stems), choice let go / hold (BE01), the forecast at Bollard Nine, title card |
| Ch1 A, morning | game/script/ch1a.rpy | noodle barge (Abena, Tamsin, loop-twos, grey strand, Gazette map), Harbourmaster's Office (Ruth, bells, Pell, watch 03:11, portrait) |
| Ch1 day | game/script/ch1d.rpy (ch1_day) | walk home along Stockade Quay by day (the children's game "Gates": someone always shouts at eleven; the Exchange bond board, "12-YR · CALLED"; the woman in violet), his room on Wick Street, counting what the step-in took |
| Ch1 B, shift | game/script/ch1b.rpy | Sodden bow, Linus at the window, Pim's warm coin (BE02), Tamsin's noodles (3 options), the voice under the pier (BE04), Crane books the 03:00 on the seventh |
| Ch1 C, 02:00 | game/script/ch1c.rpy | ★2 Pier Nine 02:00 (Ione falls, Tallied, Crane across the water, boathook choice BE03, bells), route-weight choice (Ione on the gantry: Tallied + warm money, the stopped watch on a cord, no footstep, no breath-smoke / Tamsin on the barge stairs: the ledger with S. HALE and the seventh night circled), forecast clearer, Ruth's statement (ch1d.rpy ch1_statement: two "drowned" men with warm money, Dace's rule vs Ruth's rule "write it down"), dawn faint, end card |
| Skits | game/script/skits.rpy | Lost & Found skits BE01–BE04 (Wren + Ballast), each teaches one rule |
| Systems | game/systems/core.rpy, lostfound.rpy | characters, camera/ATL kit, fight stems, QA/autoplay harness, bad-end flow, claim tickets, Lost & Found / Music Room / Credits screens |

Word count (Ren'Py lint): ~16,100 words in ~830 blocks. PLAN target for M1 was ~17k: **short by ~1k**, mostly the prologue (see HANDOFF).

## Content added after M1 (rounds 2-5)
| Part | File | Contents |
|---|---|---|
| Night 2 "Settling" | game/script/ch2a.rpy, ch2b.rpy, ch2c.rpy | barge morning + cabin, the baker's settling (BE05), the Gazette, the bite in the booth (inserts ione_kneel / bite, ione_after), ★3 the chase over the old bridge (timed choice "Hold her straight", default on timeout; Crane on the parapet; BE06, BE07), end card → Night 3 |
| Night 3 "The Gala" (round 4) | game/script/ch3a.rpy, ch3b.rpy, ch3c.rpy | chart of the drownings (clue 10), noodles (3rd skip → BE10 later), Abena (16), the RSVP (18), ★4 the Bell Stair (Tamsin's reckoning: four ledger lines, the falling bell, the white strand, Almanac page 3; clue 9 if tamsin_bond ≥ 3), the guest book (BE11), ★5 the Exchange gala floor (Hester Vane, Pell, Crane; clue 11), Pell (BE09; tower option clue 12), the chart table (the funnel), the booth return (BE10), the lighterman's echo 02:02, the current (BE08), the holder, the split 03:00 (Route A Undertow; Route B Shoreline locked), END OF NIGHT THREE |
| Night 4 "Low Water" (round 5, Route A) | game/script/ch4a.rpy, ch4b.rpy, ch4c.rpy, game/systems/kit5.rpy | ch4a: the gangway at 03:00 (Tamsin and Ione, one exchange not about him; tell Tamsin or not), the crossing (Ione: "twenty-two when the water came"), the first clean morning (no body; the Gazette, Linus's Night Desk box), Abena and the lowest water of the year, the lamp room of the dead lighthouse (Ione's one warm memory: "I kept this lamp thirty winters", clue 20; the wick rhyme at ione_trust ≥ 3), the price of the gate (his hour / her hunger / Pim's warm coin if kept → crane_knows). ch4b: ★6 the Market of Last Hours (drained Tallow basin, lantern rows, echo-sellers, the lamp-glasses 04:10 / 02:58 / 23:15 / 01:01; Mother Kell far and silent, the Sodden bow a third time, bow back or look away; she trims the wick humming the rhyme, clue 20 again; two Tallied thralls; Ione wears the fencing-master's hour with a double, three hits; the cost; menu wear / bite / run; the fog and a 6 s timed choice: stand still (default) / pilot's hour (worn ≥ 3 → BE14) / wrist (drowned ≥ 5 → BE08); BE12 at hunger ≥ 5; up the Tallow stair, the tag "Settled." in the RSVP card's hand, clue 21). ch4c: the booth; Joss's echo at 02:02 (keep for settling / let her take it); the wet and the dry (Almanac page 4; at ione_trust ≥ 5 Sorin says the sum, she says "Yes."); the dawn toll (pay / she salts); the tag beside the RSVP card (clue 21 again); 05:55 Pim: "Mr Crane has called in Mr Faro's account"; END OF NIGHT FOUR (milestone M4) |
| Skits | game/script/skits.rpy | BE01-BE12 and BE14, one rule each |
| Round 4 systems | game/systems/kit4.rpy, qarig.rpy | doubles check (far figure + bust of one person at a say line), Bell Stair ATL; screen rig (DH_QA=rig) and smoke-play watch (DH_QA=smoke) |

Bad ends: BE01 Overtime · BE02 Warm Coin · BE03 Unarmed · BE04 Curiosity · BE05 After Two · BE06 Punched · BE07 Too Early · BE08 Waterlogged · BE09 Benefactor · BE10 Terminal Hunger · BE11 Guest Book · BE12 Thirst · BE14 Strangers (names in game/systems/lostfound.rpy BADENDS). Every one has "Try again from the last choice", which restores the clock and the music / ambience / echo / stems of that choice.

New choices (round 4): ch3_noodles (eat / skip) · ch3_rsvp (Linus / pen) · ch3_guest (wet hands / sign → BE11 / let Tamsin sign, bond ≥ 3) · ch3_pell (nothing / tell → BE09 / lie / the tower, trust ≥ 2) · ch3_noodles2 (eat / skip → BE10 at 3 skips) · ch3_stepin, ch3_current, ch3_current2 (drowned ≥ 5 → BE08) · ch3_split (Ione / Shoreline locked).

New choices (round 5, Night 4): ch4_tell (tell Tamsin: bond+1 / don't: trust+1) · ch4_hands (let her finish: trust+1 / ask whose hands: trust−1) · ch4_price (his hour: drowned+1 / her hunger+1 / Pim's coin if took_warm_coin: crane_knows) · ch4_bow (bow back: bowed_to_kell / look away) · ch4_row (wear: worn+1 hunger−1 / bite: hunger−2 drowned+1 trust+1 / run if not crane_knows: hunger+1, hook or forecast+1) · ch4_fog (timed 6 s, default stand still: hunger+1, Kell's lantern if bowed_to_kell else forecast+1 / pilot's hour: worn ≥ 3 → BE14 / wrist: drowned ≥ 5 → BE08) · ch4_be12 (at hunger ≥ 5: feed her / "Not tonight" → BE12) · ch4_joss (keep for settling: trust+1 if hunger ≤ 3, else she leaves till 03:30 / let her take it: hunger−2 trust−1) · ch4_dawn (pay: drowned+1 trust+2 / she salts: hunger+1). Night 4 starts with hunger = max(hunger, 3); the Night 3 end card is now a milestone (N3) that runs on into Night 4.
New variables (round 5): worn, knows_wet, crane_knows, bowed_to_kell, heard_rhyme, ch4_fed_joss, ch4_price, dh_setpiece (hides the quick menu in set pieces).

## The drowning ledger (canon)
Round 5 (LEAD 04 MUST 1): Nights 1-3 had told this three ways. This table is the truth; `tools/ledgercheck.py game` (a step
of check.sh, also in `quick`) fails on any line that disagrees.

| # | Who | Went in | Found | Night | Yards from the Pier Nine booth |
|---|---|---|---|---|---|
| 1 | Tobias Wend, 20, bonded courier, Marrow & Sons | Lampwick Bridge, 02:58 | Lampwick landing | 7 nights before Night 1 | 200 |
| 2 | Albert, 44, lighterman, liked eels | off the Stockade, about 03:00 | Stockade steps | the Tuesday before Night 1 | 160 |
| 3 | Joss, lighterman, tall soft hat | off Pier Nine, 02:02 | foot of Cooper's Stair, standing upright | Night 1 (found 09:00 on Night 2's morning) | 120 |
| 4 | Peter, 52, sailmaker, widower, two girls | Tallow stair, 03:40 | Tallow stair | Night 2 (read on Night 3's morning) | 80 |

Order of stairs going down the Cut toward the pier: Lampwick, Stockade, Cooper's, Tallow, Pier Nine; 40 yards apart.
Counts by morning: Night 1 = 2 dead (Gazette: SECOND DROWNING), Night 2 = 3, Night 3 = 4. Night 4's morning: no body
(the first clean morning in nine). Not on the ledger: the rope-walk girl, 17, drowned last winter in the ordinary way
(water in her lungs), unclaimed in the cold room at Tallow; Linus keeps her below the ruled line so he doesn't forget
she isn't on it. Chain + warden (Ruth, Night 1): the Stockade steps.

## QA flags (round 5)
- Night 4 autoplay paths (seeded at ch4_start with _N3_IONE / _N3_LOW): n4s, n4_bites, n4_coin, n4_timeout → M4; be12 → BE12; be14 → BE14. check.sh also checks TIMEOUT_CHECK n4, clues 1-21 (20 and 21 twice), the drowning ledger, the textbox fit (tools/wrapcheck.py) and runs in its own folder (DHCHECK_OUT, default /tmp/dhcheck.<pid>), killing only its own processes.
- New marks: lamp4, market1, lamp_glasses, market6, timed4, tag4, joss4, tag4b, ending4, joss_peak, bells_1..bells_4 (strip:bells).

## QA flags (round 4)
- Autoplay paths (tools/check.sh): Night 1 main_ione, main_tamsin, pro_booth, ch1_nothungry, be01-be04; Night 2 n2_main, n2s, n2_tamsin, n2_ask, n2_timeout, be05-be07; Night 3 n3_main (Night 1 → 3 in one run), n3s, n3_low_bond, n3_tamsin, n3_tower, be08-be11. check.sh also asserts RETRY sound per bad end, TIMEOUT_CHECK, doubles 0, staged hits sounded, credits index, title + phone game-menu screens.
- Native fixed views: `tools/qa_native.sh <outdir>` (marks now include chart, bell2, bell6, gala1, gala7, lighter, padlock, ending3).
- Screen rig: `?qa=rig` / `DH_QA=rig` + `tools/webqa/dh_rig.py BASE OUT rig.txt` (every title, game-menu and in-game screen x 1280x800, 844x390 touch, 390x844 touch: OK / EXCEPTION / OVERLAP / SMALL).
- Smoke play: `?qa=smoke` + `tools/webqa/dh_smoke.py BASE OUT smoke.txt` (real clicks / taps: title → Start → choice → save → load → rollback → BE01 → Try again → Lost & Found, Music Room, Credits → title).

## Choices (menu_key → index 0 is always the safe/main option)
pro_step (step in / stay) · pro_hold (let go / hold → BE01) · ch1_coin (give back / keep → BE02) · ch1_noodles (eat / ask about the grey / skip: noodles_skipped+1) · ch1_voice (ignore / answer → BE04) · ch1_hook (take hook / run → BE03) · ch1_after (Ione: ione_trust+1 / Tamsin: tamsin_bond+1; sets ch1_choice).

## Variables carried to Ch2
drowned, forecast, ione_trust, tamsin_bond, noodles_skipped, has_hook, ch1_choice, clues (set of planted clue numbers: 1–17 and 19), persistent.tickets/endings.

## Audio
Music (game/audio/music; 7 cues in the Music Room): booth_night, main_theme, noodle_barge, echo_layer, pier_fight_perc/str/lead (synchronised stems), sting_count, bad_end, wren_waltz. SFX (game/audio/sfx): 18 procedural effects.

## QA flags
- Native: env `DH_AUTOPLAY=<path>` (main_ione, main_tamsin, be01–be04) plays a path unattended; `DH_QA=<mark>` stops at a mark and saves `DH_OUT/<mark>.png`. Marks: title, choice, nvl, sp1, forecast, dialogue, sp2, choice2, ending, skit.
- Web: `?path=<path>&qa=<mark>`; logs `DH QA_READY <mark>` to the browser console (tools/webqa/dh_web.py waits for it).
- Test entry: `tools/check.sh` (lint, banned terms, clue check, autoplay of all six paths).
