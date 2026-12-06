# QA brief for round 2 (from LEAD 01)

Priority order for QA 02, on the shipped web build and in a clean worktree:
1. Open Lost & Found, Music Room and Credits from the title AND from the in-game menu, with 0 and with >= 2 endings
   unlocked. Round 1 shipped a crash here ("Grid overfull") that no test caught. Scroll the list to its end.
2. Phone: 844x390 landscape and 390x844 portrait with touch emulation. Measure the rendered text height of the
   dialogue, the name plate, the quick menu and a choice button (targets: >= 16 px dialogue, >= 12 px others,
   rotate card in portrait). Tap every quick-menu button with a 44 px finger box.
3. Music Room → play the fight track → Start a new game: do the stems stop? (suspected bleed in round 1)
4. The two branches no autoplay covered in round 1: prologue "Stay in the booth.", ch1b noodles option 3.
5. New art: any sprite whose head or feet are cut, any label text left on screen, any background with a modern
   object or the wrong time of day for the line being read. Shoot every background once with its first line.
6. Finish what QA 01 could not (heavy queue was jammed): save → load → rollback → skip on the web build.
