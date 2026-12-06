# Reference comparison, round 4 (LEAD 04, 7 Dec 2026)

Sheets: `loop/iter_04/ref/<view>.jpg` (ours left, reference frame right; gitignored, analysis only; built by
`loop/iter_04/ref_sheets.py` from my own shots in `shots/eval/` and the frames cut for round 2 in `iter_02/ref/`).
Reference = Tsukihime -A piece of blue glass moon- as a craft benchmark. We compare staging, framing and how much of
the frame a person fills, never the drawing style, characters or layout to copy.

BLOCKER (unchanged for 4 rounds): the benchmark trailers are age-gated for yt-dlp on this machine, so there are still
no reference frames for a title menu, a choice screen, a bad-end corner or an ending list. Those views are compared
with the published description in research.md §8 only. No way round it without an account; not worth a paid route.

| View | MATCHES | GAP | ACTION (round 5) |
|---|---|---|---|
| title | finished frame: own rain-on-glass window, departure board, serif wordmark, 10 entries readable | no motion beyond rain; nothing changes after Night 3 is cleared | none this round |
| dialogue / dialogue2 | one face at bust size (≈ 45 % of frame height), readable expression, painted room behind | flat fills: no light from the scene on the figure (the lamp at right does not touch Tamsin); both shots are the same pose | SHOULD: one rim-light tint per scene (a multiply/add layer keyed to the bg), no redraw |
| gala7 (3 busts) | three named people in one frame, each a distinct shape (moustache, top hat, bun + glasses); the frame the text describes | Crane has no gold rim and a dark band over the lower face: he reads unfinished next to Pell and Hester; quick-menu row sits on the coats (y 631) | MUST 3: Crane bust fixed (band off, rim on); quick menu off during set-piece frames |
| gala1 | crowd of ~40 silhouettes in two depths under a lit ceiling: the room reads as full | front row = 6 identical seated-looking blocks, evenly spaced; reads as an audience, not a dance floor | SHOULD: 3 of the 6 front shapes replaced by pairs turned to each other (dancers), uneven spacing |
| nvl / lighter | text over a dark painted wide shot, legible | the lighterman's echo at 02:02 (the night's key ghost) is the round-2 mannequin at ~250 px, half transparent; the reference fills an NVL page with a close figure | MUST 3: the echo gets an insert (close: hat, jacket collar, the turned head), as the bite did |
| bite | kneeling insert → bite insert → booth → Ione after: a held close-up at the peak, which is how the reference stages an intimate beat | none worth a round | none |
| choice / timed | choice box readable; timed bar with the default named ("hold her straight in 2…") | timed scene: the text says Ione clings to the bow rail, the picture is an empty arch (QA) | MUST 3: the *Constance* bow + Ione on the timed frame |
| sp1 | Crane's entrance is a bust at face distance over the lamps | same Crane band; bollard shadow blobs | with gala7 |
| sp2 | diagonal action frame: two figures, lance line, gantry foreground, red eyes; still our strongest action still | figures remain round-2 paper-cut mannequins; awaits Parvez's look pick | BLOCKED on the look pick (msg 38708); no redraw |
| sp3 | one Crane on the bridge coping over the arch (round-3 double fixed) | Crane's hat is cut off by the top edge (y < 0), he is 300 px tall and centred: no menace; the reference peak is a face filling the frame with a speed line | MUST 3: SP3 peak = a low-angle insert (boots on the coping, coat, hat against the lamp), full hat in frame |
| bell2 | the ledger line is drawn as light across the loft with a hand-written entry: our own device, reads at once | line 1 runs through Tamsin's eyes; line 4 lands under the quick-menu row (QA, y 600-690 after the push) | MUST 3: lines start at x ≥ 500 and end above y 540; quick menu hidden |
| bell6 | a drawn close-up of the bell swinging with rain streaks: a real peak image | none | none |
| skit | Wren at bust size in the booth, warm lamp, ticket name plate: reads as its own corner | same room and pose every time (11 skits) | SHOULD: 2 props that change per skit (the ticket on the counter, Ballast) |
| padlock / ending3 | the route lock is a ticket ("Finish Undertow to open this crossing"): clear and in-world | the lock covers both faces at the split | SHOULD: ticket at y ≥ 400 |
| chart (own view, no reference) | four pins, a red line, a circle on pier 9: the clue is on screen | pin spacing does not match the text (200/160/120/80 yd): pier 9 is drawn half a step from the last pin, not two steps | MUST 1: chart redrawn to the canon ledger |

## The three biggest gaps (they become round 5's MUSTs)
1. **The clue the mystery stands on is told three different ways** (text and chart): see eval.md "Prose, weakest 1".
2. **The story has stopped at a "thank you for playing" card with no route night behind it**: the reference's weight
   is in its route nights; we have 0 of 3 routes begun.
3. **Peaks still fall back to the small mannequin or an empty frame** in 4 places (SP3 peak, lighterman's echo, timed
   frame, ch3_holder booth scene on the pier picture) while the bite and the bell show the insert method works.
