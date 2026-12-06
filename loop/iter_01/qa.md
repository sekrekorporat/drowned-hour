# QA 01 — THE DROWNED HOUR (final, web play done 13:01–13:44)

Build played: the shipped web build at https://sekrekorporat.github.io/drowned-hour/ (origin/main d308db9, game b22acc9).
Played in headless Chromium (SwiftShader) through Playwright, with real clicks and keys, at 1280x800 and 390x844.
Ran inside heavyq (ticket vn-qa01). Evidence is in `iter_01/qa_work/`: `shots/` (54 PNGs), `console.log` and `out.txt`.
No qa_brief existed for round 1, so I used the LOOP.md route: title → start → advance → choice → save → load → rollback → skip → Lost & Found / endings / music room / credits → fail state → quit.

## Bugs (ranked)

1. **S1: Lost & Found crashes every time it opens.**
   - Steps: title → Lost & Found → "An exception has occurred"; the console shows `Exception: Grid overfull.`
   - On that screen, Rollback raises the error again (loops). Ignore drops the player into the prologue cold open, because `label main_menu` returns.
   - The ending list, the main pillar of the meta-layer, cannot be reached at all.
   - Evidence: `shots/d02_lostfound.png`, `d03`, `d04`, `d05_after_ignore.png`, `console.log`.
   - Suspected file: `game/systems/lostfound.rpy:~82`. `grid 2 14` gives 28 cells, but ALL_ENDINGS has 29 entries (7+21+1). The header also says "/ 28".

2. **S2: the "art: PLACEHOLDER" corner box clips the first NVL line.**
   - Steps: prologue → set piece ① NVL page. The top of "I run." is cut off, and "—the booth is gone…" runs under the box.
   - Evidence: `shots/d30_c10.png`, `d28`, `d29`, `d31`.
   - Suspected file: `game/systems/core.rpy` screen placeholder_note (xpos 8, ypos 8) against the NVL window's top margin.

3. **S2: phone portrait (390x844) text cannot be read.**
   - The game scales to 0.305:
     - Dialogue: 29 px → ~8.8 px.
     - Quick menu: 14 px → ~4.3 px.
     - Main nav: 22 px → ~6.7 px.
     - Nav tap targets are ~13 px tall (guideline 44).
   - It works, and tap-to-start works. The injected "Turn your phone sideways" hint helps, but it renders in a fallback serif font.
   - Evidence: `shots/m01_title.png`, `m02_dialogue.png`.
   - Suspected files: `web/` presplash/hint injection; `game/gui.rpy` (no small-screen variant: `gui.variant`/`small` sizes unused).
   - Not tested: landscape 844x390 (the driver hit its 45-min timeout at 13:44).

4. **S3: sprite labels sit over the quick menu.**
   - The baked-in "PLACEHOLDER · Crane" / "PLACEHOLDER · Wren" text at the sprite's feet (y≈700) overlaps Auto/Save/Q.Save and Q.Load/Prefs.
   - Evidence: `shots/d31_c22.png`, `d40`, `d41`.
   - Suspected files: `game/images/sprites/*.png` (label drawn into the art, yalign 1.0).

5. **S3: clock overlap and wrong time.**
   - The clock (top-right) covers the "PIER NINE" timetable board header in the booth scenes. Evidence: `shots/d07_c18.png`, `d22_stay12.png`.
   - During pro_choice_hold the clock reads 02:51 while the text says "The courier's watch says 02:59". Evidence: `shots/d32_c34.png`, `d44`.
   - The 02:51 clock stays on screen into BE01's "at dawn" aftermath. Evidence: `shots/d35_be01_clock.png`.
   - Suspected files: `game/systems/core.rpy` screen clock (xalign .97 yalign .04) and the clock set calls in `game/prologue.rpy`.

6. **S3: "Try again from the last choice" loses the clock and placeholder screens.**
   - After BE01 → Try again, the clock and corner note are gone for the rest of the run. `badend` hides them, and `pro_choice_hold` doesn't show them again.
   - Evidence: `shots/d44_retry.png`, `d45_retry3.png`.
   - Suspected files: `game/systems/lostfound.rpy` label badend; `game/prologue.rpy` pro_choice_hold.

7. **S3: "Extras →" wording points to a menu that doesn't exist.**
   - The text says "Extras → Lost & Found" and "Extras → Credits", but the nav has Lost & Found, Music Room and Credits at the top level.
   - Evidence: `shots/d51_about.png`.
   - Suspected files: `game/systems/lostfound.rpy:61`, `game/options.rpy:34`.

8. **S3: untested branches, plus a continuity slip in one of them.**
   - check.sh AUTOPATHS never play "Stay in the booth." (`prologue.rpy:164`) or ch1b "Say you're not hungry." (`ch1b.rpy:180`, option 3).
   - I played Stay in the booth on the web and it runs fine through pro_forecast. Evidence: `shots/d21_stay.png`, `d22_stay12.png`.
   - The "not hungry" branch (`ch1b.rpy:201-226`) pushes the pot aside, then says "chopsticks stop halfway to the pot" and "takes the empty pot". I found this by reading the code; I did not play it.
   - Suspected file: `game/systems/core.rpy` AUTOPATHS.

9. **S3: M1 counts as a claim ticket.**
   - The M1 ending adds "M1" to persistent.tickets, so "Claim tickets: N / 21" can over-count, and the Lost & Found header total mixes the two kinds.
   - Found by reading the code; I could not play it because of bug 1.
   - Suspected files: `game/ch1c.rpy:~432`, `game/systems/lostfound.rpy`.

10. **S3 (suspected): Music Room stems may carry into a new game.**
    - Track 4 starts the looping fight stems, but `label start` only does `stop music` (`prologue.rpy:20`), so the stem channels may keep playing.
    - I could not check this by ear in headless.
    - Fix idea: `$ fight_stop(0.5)` in label start.

Minor issues (not ranked):
- Stray dark dotted marks at x≈975 inside each choice button (`shots/d20_c45.png`, `d32_c34.png`).
- The empty textbox stays under choices, and sprites show through it.
- Preferences shows a Voice Volume slider, but the game has no voice.

## What works (verified on web)

- Title and Start.
- Save to slot 1 with thumbnail (`d12`); Load with confirm (`d16`–`d18`).
- Rollback via Back (`d14`); Skip skips seen text and stops at unseen (`d15`).
- Q.Save / Q.Load with confirm (`d26`, `d27`).
- History (`d24`), Preferences (`d25`) and the Ren'Py web ☰ menu (`d23`).
- Both prologue choices.
- BE01 fail state: Wren skit, then Try again / Return to title, and Try again works (`d36`–`d43`).
- Main Menu confirm (`d46`, `d47`).
- Music Room: 7 tracks plus Stop (`d48`, `d49`).
- Credits (`d50`), About (`d51`), Help (`d52`).
- Console: only the Grid-overfull exceptions, `FS.syncfs operations in flight` warnings and the `DH ENDING - BE01` log line.
- Menu dissolves took 5–13 s, but that comes from SwiftShader, not the game.

## Feel notes (against the Tsukihime remake as a craft benchmark)

1. **Meta-layer.** The remake's ending/scene list is something players can browse anytime, and it rewards failure. Ours is meant to do the same with Lost & Found plus the Wren skits, but the list crashes. The bad-end skit itself (Wren, "Try again" choice) already feels close to the Teach-Me-Ciel-sensei payoff.
2. **Pacing and presence.** The prologue booth hour took about 90+ clicks to reach the first choice. Long stretches have no sprite on screen (Tidewarden speaks without one), and choices sit over an empty textbox. The remake keeps a face, a CG or camera motion on screen nearly all the time.
   - Set piece ① (camera plus NVL staging) is the strongest moment, but the placeholder label intrudes on it.
3. **Reward drip.** In the remake, the music room and gallery fill up as you hear and see things. Ours unlocks all 7 tracks from the start, so the Music Room gives no sense of discovery. Unlocking on first play is cheap and fits the "lost & found" theme.

## Coverage notes

- tools/check.sh was not re-run by QA. The heavy queue was jammed (about a 50-min wait). The build job reported ALL OK on b22acc9 (same game commit), and the LEAD re-checked lint and banned terms by hand (see eval.md).
- Not tested: landscape 844x390; ch1b/ch1c beyond the prologue (Lost & Found crash plus time box); audio by ear.
- The time box was overrun because of the queue wait (12:10 → 12:59).
