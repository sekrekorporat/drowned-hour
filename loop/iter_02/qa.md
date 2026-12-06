# QA 02 — THE DROWNED HOUR (web play 14:40–15:19, check.sh after)

Build played: the SHIPPED web build https://sekrekorporat.github.io/drowned-hour/ (gh-pages 637e619 = game commit bd07bb8;
clean worktree /work/vn-wt/qa02 at origin/main 10ca92a). Headless Chromium (SwiftShader) through Playwright, real mouse
clicks, keys and touch taps, inside heavyq ticket `vn-qa02`. Route: `iter_02/qa_brief.md` (LEAD 01), items 1–6.
Evidence: `iter_02/qa_work/shots/` (w* = 1280x800 desktop, m* = touch 844x390 / 390x844 / 820x1180), `console.log`
(last page only), `out.txt` (every command with time and the audio-channel probes). Driver: `qa_work/driver.py`.
check.sh on the clean worktree: ALL OK (end of this file).

## Bugs (ranked)

1. **S1: on a phone, every scrolling menu screen crashes (regression of round 2).**
   - Steps: touch device at 844x390 → Start → quick menu "Menu" → Lost & Found (or Music Room, Credits, History,
     Preferences) → "An exception has occurred".
     `DynamicImage 'gui/phone/scrollbar/vertical_[prefix_]bar.png': could not find image`; Preferences instead fails on
     `gui/phone/button/radio_[prefix_]foreground.png`. Rollback on the error page gets back into the story.
   - So on phones the ending list, Music Room, Credits, History and Preferences can't be reached at all (the same
     screens are opened from the title, so the title menu is hit too).
   - Evidence: `m06_lostfound_844.png`, `m07`, `m08`, `m11_music_844.png`, `m12_credits_844.png`,
     `m13_prefs_844.png`, `m14_history_844.png`, `console.log`.
   - Cause: `game/systems/phone.rpy` (a3b4bcb) now inserts the `small`/`phone` variants on touch screens. The
     small-variant styles in `game/screens.rpy` (~1613–1623 and the button/bar/slider ones) load from `gui/phone/…`,
     but `game/gui/phone/` only holds textbox.png, nvl.png, overlay/ and button/choice_*. Missing: `scrollbar/*`,
     `slider/*`, `bar/*`, `button/check_*`, `button/radio_*`.
   - Fix: copy those folders from `game/gui/` into `game/gui/phone/` (or point the small styles at `gui/`).
   - Test gap: check.sh opens lostfound/musicroom/credits only in the native desktop layout, and the web shots at
     844x390 were dialogue + title only. Add a web check at 844x390 touch that opens lostfound, musicroom, credits,
     preferences, history and fails on "An exception".

2. **S2: phone game menu: the nav list runs into the title and into Return.**
   - Steps: 844x390 touch, in game → "Menu". "History" is drawn over the "Save" page title (y≈33–46), and "About"
     and "Return" sit on top of each other (y≈344 and 361). The save slots' "empty slot" text renders ~6 px.
   - Evidence: `m05_menu.png`. Desktop shows the same squeeze, milder: History starts 20 px under the title (`w12_save.png`).
   - Suspected: `game/screens.rpy` screen navigation / game_menu (11 entries in game); `gui.navigation_spacing` and
     the small-variant nav text size in `game/gui.rpy`.

3. **S3: Music Room track 4 keeps playing on the title, and the title theme doesn't come back.**
   - Steps: title → Music Room → "4. Pier Nine, 02:00" → Return. On the title the three fight stems are still playing
     at full volume (channels 10–12 = pier_fight_perc/str/lead, volume 1.0) and the music channel is empty.
   - Brief item 3 itself passes: Start then stops the stems (only amb_rain_harbour plays).
   - Evidence: `w05_track4.png`, `w06_title_after_fight.png`, `out.txt` 14:43:48 and 14:44:15 (audio probes).
   - Suspected: `game/systems/lostfound.rpy` screen music_room (no `on "hide"` that calls `fight_stop` and plays
     `config.main_menu_music` again when in the main menu).

4. **S3: booth clock still covers the departure board, and the board drifts off-screen (QA 01 #5, still open).**
   - The 02:40/02:44 clock sits on the "PIER NINE" header of the fare board in every booth shot.
   - The `bgc` drift slides the board out of frame: at the moment of `w19_loaded_game.png` only "20 / 00 / 40" of the
     times are visible. The board is a story prop (03:00 LAST BOAT).
   - The clock still shows 02:51 over BE01's grey dawn aftermath ("The kettle was still warm.").
   - Evidence: `w09_c12.png`, `w10_c37.png`, `w15_back2.png`, `w19_loaded_game.png`, `w25_be_a.png`, `m02_dialogue_844.png`.
   - Suspected: `game/systems/core.rpy` screen clock (xalign .97 yalign .04) and `bgc` on `bg booth`; the badend path in
     `game/script/prologue.rpy`.

5. **S3: "Try again from the last choice" loses the clock (QA 01 #6, still open).**
   - Steps: pro_hold → "Hold on. I want to see his face." → BE01 → skit → "Try again from the last choice". Back at
     pro_choice_hold the clock is gone (it showed 02:51 before the bad end).
   - Evidence: `w24_hold.png` (clock) vs `w30_retry.png`, `w31_retry_letgo.png` (no clock).
   - Suspected: `label badend` (`hide screen clock`) in `game/systems/lostfound.rpy`; `pro_choice_hold` in
     `game/script/prologue.rpy` does not show it again.

6. **S3: choice buttons cover the figures' heads.**
   - pro_step: the top of the courier's cap touches box 2 (`w20_choice.png`).
   - pro_hold: Crane's face and chest sit under both boxes (`w23_sp1zone.png`, `w24_hold.png`, `w31_retry_letgo.png`).
   - be_after: Wren's head is behind "Return to the title" (`w28_be_d.png`, `w29_be_e.png`).
   - The choice band is fixed at y≈228–391 (of 720), which is exactly where a standing figure's head is at SPZ 0.66.
   - Suspected: `game/screens.rpy` screen choice (ypos/yalign) or per-menu placement in `dh_menu`.

7. **S3: figures cut by the frame (brief item 5).**
   - Crane's hat crown is cut by the top edge in SP1 and at pro_hold (`w23`, `w24`, `w30`, `w31`).
   - With no text box up (choice screens), the courier's legs and Wren's feet run under the quick menu, and its labels sit on
     top of them (`w20_choice.png`, `w29_be_e.png`).
   - Suspected: Crane's transform in the SP1 block of `game/script/prologue.rpy` (low camera + slow push 1.10); SPZ in
     `game/systems/core.rpy`.

8. **S3: phone quick menu sits on the text box's bottom rule.**
   - At 844x390 the labels "Back · Skip · Auto · Menu" are 8 px of ink (rows 379–386), the box's gold bottom line runs
     through their baseline, and they are 3 px from the screen edge.
   - Taps work: "Back" still rolled back with the tap 11 px above the label (`m03_tap_back_offset11.png`,
     `m04_tap_back_exact.png`). So this is look and comfort, not a dead button.
   - Evidence: `m02_dialogue_844.png` (bottom strip).
   - Suspected: `game/screens.rpy` quick_menu touch variant (~1544) / small `quick_menu` ypos in `game/gui.rpy`.

9. **S3: the rotate card also blocks tablets and narrow windows.**
   - `@media (orientation: portrait) and (max-width: 900px)` shows "Turn your phone sideways" on an 820x1180 tablet
     (`m17_tablet_portrait_820.png`), where the stage would render at 0.64 (dialogue ≈ 19 px), and on any desktop
     window that is taller than wide and under 900 px. It can't be dismissed (tap does nothing, `m16_portrait_tap.png`).
   - On the 390x844 phone it is correct: card text 30 / 20 / 18 px (`m15_portrait_390.png`). Its Georgia font
     falls back to a generic serif on Linux/Android.
   - Suspected: `tools/web/rotate_hint.html` (use max-width ≈ 600 px or a "play anyway" tap).

10. **S3: a speaker with no figure.**
    - In the booth scenes the TIDEWARDEN talks for many lines ("It's about the stairs…", `w15_back2.png`), and "she
      looks out past me", but no figure is shown. Round 2 drew 26 figures, but none of them is the tidewarden.
    - Suspected: `game/script/prologue.rpy` booth block (no `show`), `tools/art/make_fig.py` (no tidewarden figure).

## Passed (brief items)
- 1: Lost & Found opens from the title with 0 endings (`w02`) and from the in-game menu with 1 ending + 1 ticket
  (`w32`). PageDown scrolls to the ticket rule "No. 01 When the watch in the echo reaches the minute: LET GO." (`w33`).
  Music Room opens (`w04`). The header now counts 28 endings and the grid crash is gone (desktop). **Fails on phones (#1).**
  Not reached: the state with >= 2 endings unlocked from real play (only BE01 was earned in this run).
- 2: 844x390 touch: the `small` layout is active (quick menu Back · Skip · Auto · Menu). Dialogue ink height 15 px
  (rows 289–303) ≈ 16 px em, as dev.md says. Portrait 390x844 shows the full-screen card. Quick-menu tap boxes are
  forgiving (#8).
- 3: fight stems stop when Start begins a game (`out.txt` 14:44:15). The Return-to-title case fails (#3).
- 4: both branches are now autoplay paths (`pro_booth`, `ch1_nothungry`) in check.sh.
- 5: no "PLACEHOLDER" text in any of the ~50 shots. Backgrounds seen (prologue night city, booth, canal) are period
  pictures with no modern objects. Head/feet cuts: #7.
- 6 (web): save to slot 1 → advance 3 → Back ×2 (rolls back correctly) → Skip (skips seen text and stops at the
  first unseen line) → Load slot 1 restores the exact saved line (`w13`, `w14`, `w15`, `w16`, `w17b`, `w18b`, `w19`).
- BE01 flow: Hold on → bad end card → Wren skit → claim ticket → "Try again" lands on the line before the choice; the
  ending is filed in Lost & Found.
- Not tested this run: Night 1 (ch1a–d) on the web build (SP2, forecast), sound by ear, the native build beyond check.sh.

## Feel notes (vs the Tsukihime remake)
1. **Choices.** The remake's choices sit in a band that leaves the speaking character's face clear. Ours land on the
   face at all three choices played (#6), at the most dramatic moment (Crane at the punt). Moving the band up (choice
   ypos ≈ 0.12) or letting the figure step aside would fix the biggest staging loss.
2. **Who is talking.** In the remake you almost always see the person you're talking to, with an expression change
   on key lines. Our first ~60 clicks of the prologue are a narrator over empty backgrounds, then the tidewarden speaks
   unseen (#10). The first figure shows up only at the first choice. One tidewarden figure in the booth, plus a pose
   change on her last line, would carry the opening.
3. **HUD.** The remake keeps the screen clean except for the text. Our clock is a good idea (the hour matters), but
   right now it covers the board, drifts against it, and stays on in scenes where time has moved on (#4, #5). Showing it
   only in timed scenes, and placing it clear of the board (or on it, as the board's own clock), would make it a
   storytelling device instead of an overlay.

## check.sh on the clean worktree (/work/vn-wt/qa02, origin/main 10ca92a)
**ALL OK** (15:19–15:24, rc 0; full log `qa_work/check_qa.log`): lint ok (16,143 words), banned terms ok, clues ok,
8/8 autoplay paths reach their endings, the 3 title-menu screens open, 0 exceptions. Note: all of this runs in the
native DESKTOP layout, which is why bug #1 (phone layout only) passes it.
