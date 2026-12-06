# QA brief for round 4 (LEAD 03)

Test the pushed web build (gh-pages) and the pushed commit, as a player. Order by risk:
1. **Every bad end, then "Try again from the last choice"** (BE01-BE07 and the new BE08-BE11), desktop web
   1280x800: after the retry, is the same music playing as before the choice, the same ambience (rain / water /
   room), the right clock, the right figures? Listen, do not only read variables. Round 3 lost all sound here.
2. **Night 3 from Start** (through Nights 1-2, about 2 h in total; skip read text on the second pass): the Bell
   Stair (do the green lines, the bell tones and the text arrive together? is the 2 s silence a silence?), the
   guest book, the gala floor (is anyone on screen twice? do three busts fit at 1280 and on a phone?), Pell's
   question, the map room. Is the funnel answer fair: could you have guessed it from the Gazette pins? Reach
   BE09, BE10, BE11 on purpose; try to reach BE08 (how many step-ins did it take?).
3. **Picture vs text**, Nights 2-3: note every line where the picture shows another place, pose or person than
   the sentence (round 3: cabin, the bite, the baker's loaf, the oarsman). Check the bite sequence and the bridge
   peak frame by frame: one Crane, a bridge you can read, no black band.
4. **Timed choice**: let it run out (it must take "Hold her straight" and say so on the bar), answer in the last
   second, roll back across it.
5. **Not tested for three rounds:** Night 1 past the prologue on web (pier fight, forecast at dawn); tablet
   820x1180 and a 700 px desktop window (the game must show, not the rotate card); touch drag on every list at
   844x390; rollback across 3 different choices; Night 1 retries.
6. **Phone 844x390 touch:** Lost & Found, Almanac (3 pages), save slots, History: smallest text you can read
   without zooming, in px of ink; any overlap. Desktop game menu: does the nav column touch the title?
7. Save in Night 3, reload the page, load: same line, picture, music. Music Room: every track starts and stops.
8. Feel: where did you get bored, where were you lost, which picture looked unfinished next to the others.
Report in `iter_04/qa.md` with shots in `iter_04/shots/qa/`, severities S1-S3, each claim with its shot or log
line, and the list of what you could not test.
