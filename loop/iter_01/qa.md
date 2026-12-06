# QA 01 — THE DROWNED HOUR (PRELIMINARY, web play pending)

Status 12:17: code-level findings on origin/main d308db9 (= shipped game b22acc9 + STATUS commits). The live web play
(1280x800 + 390x844) and tools/check.sh on /work/vn-wt/qa01 are queued in heavyq (tickets vn-qa01, vn-qa01c) behind
7 other jobs. This file is replaced by the final version when they have run.

## Bugs so far (ranked)

1. **S1 · Lost & Found screen raises "Grid overfull." every time it opens.**
   game/systems/lostfound.rpy:82 `grid 2 14` = 28 cells, but ALL_ENDINGS (lostfound.rpy:12-16) has 7 main + 21 BE + "M1"
   = **29** entries. Ren'Py's Grid.add raises `Exception("Grid overfull.")` when children > cols*rows
   (SDK renpy/display/layout.py:545-547). Steps: title → Lost & Found (or in-game Esc → Lost & Found). Header also says
   "Endings reached: N / 28" while 29 are listed. Fix: `grid 2 15` (and allow_underfull True) or a vbox, header /29
   or drop "M1" from the list. Not caught by lint or check.sh (no test opens the Extras screens).
   Evidence: code + SDK source; web shot pending.
2. **S3 · "Extras → Lost & Found" / "Extras → Credits" point at a menu that does not exist.** The title menu has
   Lost & Found, Music Room, Credits as top-level buttons; there is no "Extras". Text at lostfound.rpy:61 (shown after
   every bad end) and options.rpy:34 (About). The M1 report also told Parvez "Extras → Music Room".
3. **S3 · Untested branches.** check.sh autoplays 6 paths, but two menu options are never played: prologue.rpy:164
   "Stay in the booth." (→ pro_stay → pro_forecast) and ch1b.rpy:180 option 3 "Say you're not hungry.". Add both to
   AUTOPATHS + expect.
4. **S3 · Continuity in the "Say you're not hungry" branch** (ch1b.rpy:201-226): she pushes the pot aside to keep
   warm, but the next lines say "Her chopsticks just stop halfway to the pot" and "She takes the empty pot and goes".
5. **S3 (suspected, needs an ear) · Music Room fight stems may keep playing into a new game.** Track 4 starts
   stem_perc/str/lead (lostfound.rpy:96-101, loop=True). `label start` only does `stop music` (prologue.rpy:20), so
   after Music Room → track 4 → Start the stems would play over the cold open. Fix: `$ fight_stop(0.5)` in label start.
