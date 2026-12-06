# QA brief for round 3 (LEAD 02)

Test the pushed web build (gh-pages) and the pushed commit, as a player. Order by risk:
1. **Phone, touch, 844x390** (the round 2 crash): from the title open Lost & Found, Music Room, Credits, About,
   Help, Preferences, Load; in game open the menu and visit History, Save, Load, Preferences, the Almanac. Scroll
   each list by drag. Any "An exception" screen is S1. Check that titles and nav do not overlap and note the
   smallest text you can still read.
2. **Night 2 from Start on desktop web** (1280x800): play to the end card once choosing with thought, once
   choosing the opposite. Time each night. Reach BE05, BE06, BE07 on purpose, read the skits, use "Try again from
   the last choice" each time (clock back? music right? figure state right?). Let the timed choice run out once
   and answer it once in the last second. Does the bite scene land (picture, sound, text agree)?
3. **Night 1 on web past the prologue**, not tested in round 2: SP2 (pier fight) and the forecast at dawn; the new
   close cuts; the bust figures (any head cut by the top edge, any figure hidden by the box or by choice buttons?).
4. **Tablet 820x1180 and a narrow desktop window (700 px)**: the game must show, not the rotate card. Portrait
   phone 390x844: the card.
5. **Music Room**: play track 4, press Return: is the title music back and are the fight stems silent? Preferences:
   Music / Sound / Ambience sliders work, no Voice slider.
6. Save in Night 2, reload the page, load: same line, same picture, same music. Rollback across a choice and
   across the timed choice. Skip through Night 1 into Night 2.
7. Feel: where did you get bored, where were you lost, where did the picture and the text disagree. First 60
   clicks of the prologue: is there a figure to look at now?
Report in `iter_03/qa.md` with shots in `iter_03/shots/qa/`, severities S1-S3, and the list of what you could not
test.
