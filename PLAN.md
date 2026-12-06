# THE DROWNED HOUR: plan (v0.2, 6 Dec 2026)

Requested by Parvez (@haenemn), msgs 38054/38060/38062/38100. Plan only, no game code yet.
Engine: Ren'Py 8.6 (web export). Original IP. Tsukihime and Mahoyo are mood and craft references only (see research.md).
Plot canon = **iteration 6** in `plot_iterations.md` (v1–v6, each critiqued; v4–v6 added 6 Dec at Parvez's msg 38310 "make it more complex, refine for 3 iterations, make it comparable to tsukihime remake, and go"). Benchmark: research.md §8.

v0.2 changes: 6 factions, 15 named characters, 4 mystery layers with a 20-clue fair-play map, route lock A→B→C, 21 bad ends, 12 set pieces, 7 Almanac Pages, ~40 music cues, milestones re-sized to ~240k words, build⇄judge rubric (§14).

---

## 1. Title

**Proposed: THE DROWNED HOUR**

| Candidate | Steam | VNDB | Web | Note |
|---|---|---|---|---|
| **The Drowned Hour** | none | none | no game found | chosen |
| Pier Nine | none | none | – | backup |
| Low Tide Requiem | none | none | – | backup |
| Undertow Hour | none | none | – | – |
| Merrowgate | none | none | – | city name |
| Drowned Echo | taken (VR horror, app 4920380) | – | – | rejected |
| Tidewake | taken on Steam | – | – | rejected |
| Afterhour | many uses | – | – | rejected |

Checked 6 Dec 2026 with the Steam store search API, the VNDB API and a web search. **This is not a trademark search.**

## 2. Premise and themes

> Merrowgate drowned twelve years ago at 03:12. Since then every death replays its last hour as an *echo*, and the **Unclocked**, vampires who drink hours with blood, ride the night ferries because they cannot cross running water.
> Sorin Hale, the Pier Nine night clerk who was dead for one hour in the flood, can step inside echoes.
> One night he finds an echo of his own death, seven nights ahead, with an Unclocked woman holding the lance.

- **Theme question:** *What do we owe the dead?* The routes answer: let them finish (Ione), pay for them with yourself (Tamsin), never let them go (Pell). The True End: *the dead pay their own way, and the living get to stop paying.*
- **Motifs:** tickets and fares, ledgers and balance, tide tables, clocks stopped at 03:12, warm coins, the 6-note "tide going out" figure.
- **Tone:** night-city gothic. Dense first-person dread, intimate warmth (the noodle barge), set-piece action every chapter, dark comedy in the bad-end corner.

## 3. World rules (hard rules: never broken)

### Echoes
1. Every death in Merrowgate leaves an echo: the **last 60 minutes**, replayed nightly at the place of death, at the same clock time.
2. Only the *tide-marked* see them (Sorin; trained reckoners; the Unclocked smell them).
3. **Step-in:** Sorin touches the echo's edge and lives the hour in the dead person's body and senses. He cannot change what happens, and only perceives.
4. **Cost:** each step-in erases one hour of Sorin's own memory (`drowned` +1). At drowned 5+ his own life starts replaying like an echo (BE06).
5. **Overtime:** if he is still inside at the dead person's death minute, he dies for real (BE01).
6. **Settling vs wearing.** *Settling* = finishing the dead person's unfinished business in the living world, which lets the echo end gently (Sorin's way; it raises `wren_lucid` and the true-route count). *Wearing* = an Unclocked drinks the echo and borrows the dead person's skills for a night, which burns the echo forever (Ione's way).
7. No echoes past the old tide line (the High Water's reach). The mainland is clean.
8. Only one echo has ever shown a future: Sorin's.

### The Unclocked (vampires)
1. A person who dies badly in the city while the account is open may rise. Their heart is stopped on the death minute, and they carry their own **stopped watch** (a real object; destroy it and they finish dying).
2. They move through time only by **drinking hours**: a bite drains minutes out of the blood. Victims lose memory and wake exhausted. Drained dry, they die, and leave an echo the Unclocked cannot drink. Ione drinks those leftovers instead, which keeps her starving (`hunger`).
3. They **cannot cross running water unaided** (canals, the river, tidal channels). Ferries, bridges *built before the flood*, or being carried by a living person all work.
4. **Dawn toll:** every dawn each Unclocked owes one hour. Unpaid, they *salt*: they crystallise and stand still until fed.
5. They cast **no echo** and make **no footstep sound**. Warm coins (hours they pay with) stay warm.
6. Strength, speed and recovery scale with hours stored. Crane, the hoarder, is the strongest in the city.
7. Invitation rule (our twist): a vampire can board a vessel only with a **punched ticket**. The clerk's punch is a real power.

### Reckoning (magic)
1. Reckoners keep tide-ledgers. A **reckoning** moves time between accounts: slow a fall (borrow seconds from the future), hold water back (borrow the tide's hour), heal (age a wound a week), bind (lend an Unclocked a debt it must repay).
2. **Every sum balances.** Any shortfall is paid from the reckoner's own lifespan. Visible cost: slowed pulse, grey hair, lost birthdays. Tamsin has spent ~6 years.
3. Tools: a tide almanac, a brass slide rule, chalk lines or ledger lines drawn in the air (they glow sea-green), tuned bells (one note per account), salt for seals. Spoken sums are numeric, e.g. "Owed: four minutes. Paid: the fall of this stair."
4. The **Reckoners' Exchange** is a counting-house on Stockade Quay that trades hour-bonds. It is neutral, greedy and law-bound. It hired Ione.
5. A borrowed hour falls due on its 12th anniversary. Paying early or late *spills* (floods). Hence Night 7, 03:12.


### Added in v0.2 (plot v6)
6. **Contracts and signatures.** Moving a living person's time needs their signature (or a guardian's). A contract on a living account is **void if the account knows** (why Ione's contract dies in Route B).
7. **Interest.** An open account must be serviced yearly or it folds early. Tamsin has paid Sorin's interest since she was twelve (the grey strand).
8. **Holders and the funnel.** Only something that has died can hold an hour. A closing account pours into the nearest fresh echoes: Crane is drowning people near Pier Nine so the 03:12 hour pours into echoes he can drink.
9. **Wet and dry.** Unclocked drowned in the High Water (*the Sodden*) end the moment the account closes; Unclocked made later (*the Tally*) keep going on stored hours.
10. **Release.** A debt is released only by its creditors' signatures. The four thousand people shut outside the gates are the creditors (True End ritual: claim tickets).
11. Taking an Unclocked's **warm coin** as a gift Tallies you a little: you must answer its summons.

## 4. Cast (15 + cat) and factions

Full arcs: plot_iterations.md, Iteration 6. Placeholder silhouette colour in brackets.

| Character | Role | Placeholder |
|---|---|---|
| **Sorin Hale** (19) | narrator; Pier Nine night clerk; boathook; holds the hour without knowing | (no sprite, POV) |
| **Ione Marrick** (d. 22) | wet Unclocked dock diver, whaler's lance on a line; hired by the Exchange to kill him at 03:12 | navy, amber eyes |
| **Tamsin Oduya** (18) | apprentice reckoner, noodle barge, slide rule; secretly pays his interest | green scarf |
| **Augustin Pell** (54, looks 70) | Harbourmaster; shut the gates at 03:11 twelve years ago | black greatcoat, brass |
| **Wren Pell** (15 forever) | lucid echo; Lost & Found host; Sorin lives the life meant for her | pale blue, lantern |
| **Silas Crane** | leader of the Tally (dry Unclocked); the funnel | grey coat, no face |
| **Dace Marlowe** | Sorin's predecessor; an echo at 02:00 | tar-black oilskin |
| **Hester Vane** | Master of the Rolls, Reckoners' Exchange | violet |
| **Ruth Calloway** | deputy harbourmaster, tidewarden captain | oilskin yellow |
| **Mother Kell** | matriarch of the Sodden, old lock-keeper | sea-green, dripping |
| **Kofi Oduya** (14 forever) | Tamsin's brother, an echo on the barge stairs | green, faded |
| **Abena Oduya** | Tamsin's mother, noodle barge | orange apron |
| **Linus Faro** | night reporter, *Lampwick Gazette* | brown, notebook |
| **Pim** (11 forever) | Crane's child courier, warm coins | grey cap |
| **Maren Hale** (d.) | Sorin's mother; diverted the hour | (echo only) |
| *Ballast* | terminal cat | (CC0 photo) |

**Factions:** Reckoners' Exchange (Hester) · Harbourmaster's Office (Pell, Ruth) · the Sodden (Kell) · the Tally (Crane, Pim) · Pier Nine (neutral ground) · the street (Abena, Linus). Each route foregrounds two (A: Sodden + Tally; B: Exchange + Office; C: all).

## 5. Structure: whole-game route chart

![route chart](route_chart.png)  (source `route_chart.dot`, render `dot -Tpng route_chart.dot -o route_chart.png`)

**Common route** Prologue + Ch1–3 (Nights 0–3) → split at 03:00 on Night 3.
**Route lock (order matters):** first playthrough only **A "Undertow"** (Ione) is open; **B "Shoreline"** (Tamsin) opens after any A ending; **C "Lantern"** (Wren/Pell, true route) opens after A and B. Each route ends on the next one's question: A "who wrote the contract?" (blotted signature) → B "whose debt is it?" (Tamsin's sum: four thousand lines, unsigned) → C.
**Mystery layers:** L1 why are people drowning near Pier Nine? (the funnel, answered Ch3) · L2 who hired Ione? (the Exchange, A) · L3 who signed it? (Sorin, before he forgot; B) · L4 whose debt? (the drowned of Gannet Lock; C).

### Endings: 1 true · 5 normal · 21 bad · 1 secret = 28
- **TE "Morning Ferry"** (C; settled ≥ 5, wren_lucid = 5, ione_trust ≥ 6, tamsin_bond ≥ 6, knows_debt).
- **NE-A1 "Tide Closes"** · **NE-A2 "Two Tickets"** (ione_trust ≥ 8) · **NE-B1 "Mainland"** · **NE-B2 "Low Tide"** (tamsin_bond ≥ 8) · **NE-C1 "Ferryman"**.
- **Secret "Everything Claimed"** (all 21 claim tickets).
- **Bad ends** (each = a rule + a Lost & Found skit + a claim ticket): 01 Overtime · 02 Warm Coin · 03 Unarmed · 04 Curiosity · 05 After Two · 06 Punched · 07 Too Early · 08 Waterlogged · 09 Benefactor · 10 Terminal Hunger · 11 Guest Book · 12 Thirst · 13 Lance First · 14 Strangers · 15 Unbalanced · 16 Last Ferry, Alone · 17 Flood Tide · 18 Echo of an Echo · 19 Keystone · 20 Dry Land · 21 03:12. Triggers and rules: plot v6 table.

### Variables (Ren'Py `default`)
`ione_trust` 0–10 · `tamsin_bond` 0–10 · `wren_lucid` 0–5 · `pell_favor` 0–5 · `drowned` 0–6 · `forecast` 0–7 · `hunger` 0–5 · `settled` 0–6 · `noodles_skipped` 0–3 · `clues` (set of clue ids seen) · flags `has_hook`, `knows_contract`, `knows_debt`, `knows_tamsin_cost`, `took_warm_coin`, `ch1_choice` ("ione"/"tamsin").
Persistent: `cleared_A`, `cleared_B`, `endings` (set), `tickets` (set), `music_unlocked` (set), `almanac` (set).

## 6. Chapter outline (1 chapter = 1 night)

| Ch | Night | Title | Beats | Set piece | Words |
|---|---|---|---|---|---|
| Pro | 0 | Overtime | booth 02:40; courier echo; step-in; let go; the forecast (his corpse, Ione, 03:12, seven nights) | ① First Step-In | 5k |
| 1 | 1 | Warm Coins | barge breakfast (Abena, Tamsin, Gazette map, loop-twos, grey strand); Pell's office (03:11 watch, portrait, Ruth); shift (Sodden bow, Linus, Pim's warm coin, voice in canal, oars at 02:00); Crane's Night-7 ticket; Ione falls; fight; route-weight choice; dawn | ② Pier Nine 02:00 | 12k |
| 2 | 2 | Settling | third drowning; first settling (the baker); Ione's rules (Almanac 1–2); canal chase | ③ Canal Chase | 13k |
| 3 | 3 | The Gala | Tamsin reckons (Almanac 3); Exchange gala, ink RSVP; L1 answered; split at 03:00 | ④ Bell Stair, ⑤ Gala Floor | 15k |
| A | 4–7 | Undertow | lighthouse memory; Market of Last Hours; Linus Tallied; Tide-Wall duel; Pim betrays Crane; Almanac 4; blotted contract | ⑥ Market, ⑦ Tide-Wall, ⑫ | 55k |
| B | 4–7 | Shoreline | Dace's echo (the handwriting); contract voids, Ione hunted; Abena's ask; Kofi; interest; sea-wall; Almanac 5–6 | ⑧ Dace's Echo, ⑨ Sea-Wall, ⑫ | 55k |
| C | 4–8 | Lantern | Ruth + Gannet Lock logs; Maren's echo; Hester's bonds; settling the wards; Four Thousand Tickets; Almanac 7; 03:13 | ⑩ Logs, ⑪ Tickets, ⑫ full | 65k |
| BE | | 21 bad ends + skits | ~0.5–1k each | | 20k |

Total ≈ **240k words** (Tsukihime remake ≈ 330–460k EN-equivalent across 2 routes; we aim for ~60–70% with 3 routes, see research.md §8).

### Set pieces (12)
① First Step-In · ② Pier Nine 02:00 · ③ Canal Chase · ④ The Bell Stair · ⑤ The Gala Floor · ⑥ Market of Last Hours · ⑦ Tide-Wall Duel · ⑧ Dace's Echo · ⑨ Sea-Wall Reckoning · ⑩ Gannet Lock Logs · ⑪ Four Thousand Tickets · ⑫ 03:12 (ending-specific).

### Almanac Pages (7)
Our own diagram device (a ledger page drawn on screen, unlocked into an extras gallery): 1 Echoes · 2 The Unclocked · 3 Reckoning · 4 Wet and Dry · 5 Signatures · 6 Interest · 7 The 03:12 Sum.

## 7. Milestones (word targets aligned to the benchmark)

| M | Content | Words | Bad ends | Set pieces | Music cues |
|---|---|---|---|---|---|
| **M1** | Prologue + Ch1, ticket UI, Lost & Found, ending list, music room | ~17k | BE01–04 (+BE10 gag later) | ①② | 6 |
| M2 | Ch2–3 + split | ~28k | 05–11 | ③④⑤ | +8 |
| M3 | Route A | ~55k | 12–14 | ⑥⑦⑫a | +7 |
| M4 | Route B | ~55k | 15–17 | ⑧⑨⑫b | +7 |
| M5 | Route C + TE + Everything Claimed | ~65k | 18–21 | ⑩⑪⑫ | +8 |
| M6 | polish, flowchart screen, art pass, translation? | edit | | | +4 |

**M1 acceptance:** every path reaches its ending in the scripted test; lint clean; banned-term grep clean; clues 1–8 and 10–17 planted (clue grep); web + native screenshots of title, dialogue, choice, ①, ②, a skit, at 1280×800 and 390×844.

## 8. Music plan (Parvez reviews every track by ear; metrics are only a regression alarm)

**Core palette:** intimate and dry. Solo piano, one cello, nylon guitar, harmonium, celesta, frame drum, sparse strings. One close voice at most, and **no fake choirs** (PALE ATLAS lesson).
**Main theme ("the tide going out"):** a 6-note descending figure (D–C–A–G–F–D, minor). It appears in every character theme, reharmonised.

| Leitmotif | Character | Instruments |
|---|---|---|
| Tide figure (main) | Sorin / the city | solo piano, low strings |
| "Fresh" | Ione | cello + natural harmonics; fight version: frame drums + spiccato strings + the cello driving |
| "Almanac" | Tamsin | nylon guitar + harmonium; reckoning version: tuned bells counting in 5/4 |
| "Lost Property" | Wren | detuned celesta waltz (toy-piano variant for the skits) |
| "Memorial" | Pell | harmonium/organ + brass chorale + harbour bell on 03:12 |
| "Count" | Crane / Unclocked | low clarinet + pizzicato ticking; rests where a heartbeat should be |
| Echo layer | step-ins | reversed piano, tape warble, bowed glass, clock ticks (runs under any cue) |

**M1 cues (6 music + stinger + ambience):** `main_theme` (title, piano + low strings, tide figure) · `booth_night` (sparse piano) · `echo_layer` (reversed piano + glass, loop under anything) · `pier_fight` (3 synced stems: perc / strings / cello lead) · `noodle_barge` (nylon guitar + harmonium, 'Almanac') · `wren_waltz` (celesta, also Lost & Found) · `sting_count` (low clarinet 3-note) · `bad_end` (bell + drone) · ambience `amb_rain_harbour`.
**Full cue list (~40):** themes: main_theme, main_theme_piano, title_rain · Sorin: booth_night, tea_and_rain, blank_places · Ione: ione_fresh, ione_lighthouse, undertow_love · Tamsin: noodle_barge, almanac_count (5/4 bells), low_tide · Wren: wren_waltz, wren_toy, lantern · Pell: memorial, gate_0311 · Crane/Tally: sting_count, tallyman, funnel · Sodden: kell_lock, wet_hymn (solo voice) · Exchange: gala_quadrille, ledger_lines · action stems: courier_run, pier_fight, canal_chase, tide_wall, sea_wall · mystery: echo_layer, clue_motif, gazette_morning · finale: four_thousand, 0312, morning_ferry (major, TE only) · bad_end, lost_found_theme, ending_list · ambience: amb_rain_harbour, amb_booth, amb_canal, amb_gala.
**Adaptive layering in Ren'Py:** fight cues are rendered as **synced stems** (same length and tempo), played on extra channels (`music_perc`, `music_str`, `music_lead`) started together, then raised and lowered with `renpy.music.set_volume(vol, delay, channel)` as the action escalates. Stingers sit on a `sting` channel and fire on `{w}`-separated text beats. The echo layer runs on its own channel under any cue. Lowpass/filters via Ren'Py 8.2+ audio filters for "underwater" moments.
**Free production route (no paid generation):**
1. Compose as MIDI/score in the workspace and render with **sfizz** using **VSCO2 CE (CC0)**, **VCSL (CC0)** and **Salamander Grand (CC-BY 3.0, credited)**. This toolchain already works here (PALE ATLAS).
2. Ambience and textures: **Stable Audio Open Small** (local CPU ONNX, free; Stability AI Community License, non-commercial, which is fine for a free fan release; flag it if we ever sell) for rain, harbour and drones; plus CC0 field recordings (Freesound CC0 filter, Sonniss GDC bundles).
3. ACE-Step (HF Space) is blocked until a free HF token is set (/secret HF_TOKEN). Optional, not needed.
4. Fix one cue first (main theme), Parvez listens, then the rest.
**Optional paid (needs William's OK, not planned):** commissioning a composer, roughly S$150–400 per track (market estimate, not quoted).

## 9. VN action plan: set pieces, shot by shot (Ren'Py ATL)

(v0.2 numbering: ★1 = ①, ★2 = ②, ★3 = ③, ★4 = ④, ★5 = ⑥, ★6 = ⑫; ⑤⑦–⑪ get shot lists at M2–M5.)

Principle from Mahoyo's director (4Gamer 2012): *no two characters standing face-on talking*. Cut a few images into layers and move the camera; "before the swing, what are the surroundings like"; sound timing is tuned by hand. Our free-asset limit fits this perfectly: few images, heavy layering, programmatic FX.
Shared ATL kit (M1): `cam_push(z, t)`, `whip(x0, x1)`, `shake_small/big`, `flash_white(t)`, `freeze_desat`, `parallax3(bg, mid, fg)` via `camera` + `zpos`, `ghost_offset` (echo-wearing double image), `rain_fg` (foreground rain-on-glass layer), `cutin(part, side)` (close-up strip of eyes, hand or lance tip), `ticket_punch` (UI transition).

**★1 First Step-In (Prologue)** 9 shots: booth window (rain fg, slow push) → courier on bridge (whip from booth) → hand on glass (cut-in) → white 2f → run POV (BG shake ±6 px, zoom 1.00→1.06, NVL drift text) → wrist punctures (cut-in, red desaturated) → no boat (music drops out, `{w=0.8}`) → whip-pan to booth across canal (past clerk) → tilt up to the grey coat silhouette + flash + `sting_count` → choice.
**★2 Pier Nine, 02:00 (Ch1)** 14 shots: ferry lamps sway (fg parallax) → Crane's footsteps make no sound (SFX removed, `{cps=10}`) → Ione drops from the crane gantry (sprite y −400→0 easein 0.25 + shake_big) → lance line whip (diagonal speed-line overlay, cut-in on the barb) → Crane's hands (cut-in) → split screen diagonal: Ione / Crane → Sorin grabs the boathook (has_hook check) → hook catches Crane's coat → water spray (particles) → Crane can't step onto the moving ferry (running-water rule demonstrated) → Ione's eyes cut-in (amber) → "I'm keeping you fresh" (music: fight stems collapse to cello alone).
**★3 Canal Chase (Ch2)** 12 shots: ferry POV through flooded arcades (3-layer parallax scrolling, lamps passing) → Crane leaps boat to boat (sprite arcs via ATL spline) → Sorin steers the ferry as a moving bridge for Ione → timed choice (5 s) → arch passes overhead (black wipe fg) → Crane lands on an old pre-flood bridge (allowed) → the punch-ticket temptation (BE07).
**★4 The Bell Stair (Ch3, Tamsin)** 10 shots: Tamsin draws ledger lines (glowing green line overlays drawn with ATL crop reveal) → each line = bell tone (sync `{w}` to bell SFX) → a falling bell slowed (zoom-in, time-slow: `{cps=8}` + pitch-down SFX) → "Paid: my next birthday" → her hair: one strand turns white (cut-in) → silence → the bell lands softly.
**★5 Market of Last Hours (Route A)** 12 shots: a night market of echo-sellers (crowd silhouettes, lantern parallax) → Ione wears a dead fencer's echo (ghost_offset double sprite, alpha 0.4, lagging 0.1 s) → duel with two of Crane's thralls (cut-ins + flashes) → her eyes lose colour each time she wears one (cost shown).
**★6 03:12 (finale, all routes)** 16 shots: Clock Tower; two timelines overlaid (the forecast echo at 40% alpha over the live scene, drifting out of sync); the forecast and reality diverge at Sorin's choice; the surge held behind glass (water BG with a horizontal "wall" layer); the 03:12 bell, ending-specific; the TE shows 03:13 (clock hand tick, the only time the music resolves to major).

## 10. Art plan

**Free path (default):**
- Backgrounds: CC0 / public-domain photos (Openverse with `license=cc0,pdm`, Wikimedia Commons PD, Unsplash is NOT CC0, so avoid it) of canals, piers, rainy streets, clock towers and markets → processed to a painted look with ImageMagick (`-kuwahara`/`-paint` + edge-preserving blur, a teal + sodium-orange palette grade via CLUT, fog gradients, rain overlay) → cut into depth layers (fg/mid/bg) for parallax. About 8 for M1, ~35 for the full game.
- Sprites: **placeholders clearly marked PLACEHOLDER**: silhouettes with eye highlights and colour coding (Ione amber eyes, Tamsin a green scarf, Crane a grey coat), cut into parts so cut-ins and ATL work now and real art drops in later. Layered via `layeredimage` (pose/eyes/mouth).
- Effects: procedural (ATL, shaders): rain, ledger lines, particles, flashes, desaturation, ghost doubles.
- UI fonts: OFL (Cormorant Garamond, IBM Plex Sans Condensed / Plex Mono).
**Optional paid path (needs William's OK; not planned):** Sats4AI Seedream at 150 sats/image (1K): ~57 images (35 BG + 6 characters × ~3 poses + CGs) ≈ 8,550 sats ≈ **S$4.97** (rate 2,650 sats ≈ S$1.54, so 1 sat ≈ S$0.000581); about **S$10** with retries. Generated art must not imitate Type-Moon artists' styles. A human illustrator would be ~S$40–120 per sprite set (market estimate).

## 11. UI and text box

- **Ticket-stub motif:** the ADV box is a paper band with a perforated top edge and the nameplate as a punched ferry ticket (character colour). Choices are tickets that get punched (`ticket_punch` transition + punch SFX).
- **NVL "drift"** for monologue, echoes and set pieces: floating text without a box, short lines placed in the image (Mahoyo PV style), on a soft dark vignette. ADV for dialogue scenes. Switch per scene.
- Text effects: `{w}` beats synced to SFX, `{cps}` slow for dread, `{nw}` for interruptions, custom tags `{shake}` and `{drip}` (small per-letter wobble for echo voices).
- Menus: main menu = the booth window at night with live rain; Lost & Found = Wren's counter with claim tickets per bad end; **Ending List** with a 24-slot grid; **flowchart screen** (nodes = chapters, jump to any reached choice); music room; skip read + **"skip to next choice"**; rollback.
- Accessibility: text speed, font size, reduce flashes/shake toggle, captions for key SFX.

## 12. Tech stack and repo layout

Ren'Py 8.6.2 (SDK in /work/vn/tools/renpy-8.6.2-sdkarm, ARM64, web DLC installed). Python logic only for flags and screens. Lint plus a scripted playthrough test (Ren'Py `testcase`) before each push.
```
/work/vn/
  PLAN.md  plot_iterations.md  research.md  sample_scene.md  route_chart.{dot,png}  STATUS.md
  game/            (M1+) script/prologue.rpy ch1.rpy … badends.rpy lostfound.rpy
                   systems/vars.rpy atl_kit.rpy audio.rpy screens_ticket.rpy flowchart.rpy
                   images/bg/ images/sprites/ (placeholder/) audio/music/ audio/sfx/ fonts/
  tools/           renpy SDK, bg_paint.sh (photo→painted), stems render scripts, check.sh (lint + tests)
  music_src/       MIDI/score, render scripts (sfizz + CC0 SFZ)
  CREDITS.md  LICENSE  README.md  SPEC.md  HANDOFF.md
```
Repo: `sekrekorporat/drowned-hour` (create at M1), GitHub Pages for the web build.

## 13. Risks

| Risk | Mitigation |
|---|---|
| Prose quality is the whole game; the bar is "rival Tsukihime" | sample_scene.md is the bar; Parvez reviews every chapter; revise twice per chapter |
| Too close to Type-Moon | rules in plot_iterations.md Test 6; banned-term grep in check.sh (list in research.md) |
| Placeholder art looks cheap | heavy layering, painted CC0 BGs, silhouettes as a deliberate style; optional paid path |
| Music quality (PALE ATLAS "subpar instruments") | intimate palette, Parvez reviews one cue at a time |
| Scope (175k words) | milestone gates; M1 is a full self-contained taste |
| Web build performance (big audio) | OGG/Opus, streaming, lazy image loading via Ren'Py web progressive download |
| Shared box load (three game loops) | renders through heavyq, small batches |
| Licences (SAO non-commercial, CC-BY piano) | CREDITS.md + in-game credits; no commercial release without replacing SAO assets |


## 14. Build ⇄ judge rubric (gameloop standard §8; reference: Tsukihime -A piece of blue glass moon-)

10 criteria × 0–5 = /50, evidence per score (a shot path, a script line, a test log). 5 = holds up next to the Tsukihime remake in that criterion; 3 = a competent free VN; 1 = broken or missing.

| # | Criterion | What a 5 looks like |
|---|---|---|
| 1 | Prose | voice as tight as sample_scene.md; no filler; dread through rhythm, not adjectives |
| 2 | Mystery & fair play | clues planted twice before payoff (clue grep), no answer from nowhere |
| 3 | Set-piece staging | layered camera, flashes, shakes, cut-ins, hand-timed sound; never two sprites standing face-on |
| 4 | Characters | each named character wants something on screen; dialogue distinct by voice |
| 5 | Bad ends & Lost & Found | every BE teaches a rule; the skit is funny and plants lore |
| 6 | Music & sound | judged by Parvez by ear (metrics only as a regression alarm) |
| 7 | Visual presentation | backgrounds readable and moody; placeholders labelled; UI readable at 390×844 |
| 8 | UI / systems | ticket box, choices, Lost & Found, ending list, music room, skip/rollback, settings |
| 9 | Tech | lint clean, scripted playthrough of every path passes, web and native launch |
| 10 | Originality | banned-term grep clean; nothing that reads as a Type-Moon copy |

**Fixed views (shots each round):** title · dialogue (ADV) · NVL drift · choice · set piece ① peak · set piece ② peak · bad-end skit · ending list; at 1280×800 and 390×844 (web), 1280×800 (native).
Broken build or licence miss caps the total at 20. Parvez's directives (loop/iter_NN/haenemn_*.md) beat the LEAD.
