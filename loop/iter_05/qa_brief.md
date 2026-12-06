# QA brief for round 5 (LEAD 04)

Test the pushed web build (gh-pages) and the pushed commit, as a player. Order by risk. Carried from QA 04 (its
file was still preliminary when the LEAD closed): items 1, 2 and 6.
1. **Phone, real taps, 844x390:** from Start, tap through to the first choice with a stopwatch. How many seconds,
   how many taps, does any tap do nothing? (Builder's smoke needed > 600 s for 60 lines in round 4.) Then save,
   load, rollback, a bad end, Try again, Lost & Found.
2. **Listen** after "Try again" on 3 bad ends with real clicks (BE06, BE10, one of the new BE12/BE14): the same
   music and ambience as before the choice, at the same level? Round 4 proved the channel state only.
3. **The drowning ledger, read as a note-taking player:** write down every body, stair, time and distance from
   Night 1 to Night 4 as the text gives them. Any two lines that disagree with each other or with the chart
   picture = S2. Canon table: `iter_05/spec.md` Package 1.
4. **Night 4 from the split** (`?path=n4s` to reach it, then real clicks): the lighthouse, the market (is anyone on
   screen twice? does the double-image read as a power and not as a bug?), the three ways to feed or not feed
   Ione: reach BE12 and BE14 on purpose, try to reach BE08 through bites. Is it clear from the text alone why you
   died? Let the timed menu run out: it must take "Stand still and listen" and say so on the bar.
5. **Picture vs text**, Nights 3-4, line by line in: Bell Stair (0 ledger ink over Tamsin's face or under the text
   box; is line 4 shown only when she pays?), the bridge peak (whole hat in frame), the lighterman's echo, the
   timed frame (Ione on the bow), ch3_holder (booth, not pier), Crane's bust (no band).
6. **Not tested in round 4:** Night 1 past the prologue on web; the full Night 3 from Start; touch drag on every
   list at 844x390; save in Night 3 or 4, reload the page, load: same line, picture, music; Music Room: every
   track starts and stops (the new gala piece if it landed).
7. `tools/check.sh` on the worktree while another Ren'Py is running by hand: is that other process still alive
   afterwards? (Round 4's check.sh killed every Ren'Py on the machine.)
8. Feel: where did you get bored in Night 4, where were you lost, which picture looked unfinished next to the others.
Report in `iter_05/qa.md` with shots in `iter_05/shots/qa/`, severities S1-S3, each claim with its shot or log
line, and the list of what you could not test. Write the final file early and add to it; a preliminary file at
the LEAD's minute 35 costs the round your findings.
