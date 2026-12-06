# THE DROWNED HOUR — round 3 reference comparison (LEAD 03 restart, 6 Dec 2026)

Ours: commit 1bb84b4 (game code 40bb7b3), LEAD's native shots at 1280x720 from a clean worktree
(`iter_03/shots/eval/`, 18 views, taken by the dropped run at 18:5x and reused). Reference: the same material as
round 2 (6 official store screenshots of the benchmark game in `refs/tsuki/`, 11 frames of a same-studio trailer for
the in-engine house style). Sheets: `iter_03/ref/<view>.jpg` (12, made with `iter_03/ref_sheets.py`), ours left,
reference right. Local only: `loop/iter_*/ref/` is gitignored; reference frames are for analysis and never enter the
repo or a build.

BLOCKER (unchanged, round 3 of 3): the benchmark's two English trailers on YouTube are age-gated for `viantu yt-dlp`
("Sign in to confirm your age"), so there is still no reference frame for the title menu, a choice screen, a
bad-end corner or an ending list; those views are judged on our side only. What would lift it: a signed-in
cookie file for yt-dlp from the owner, or 4 screenshots from anyone who owns the game. Not asked in the chat.

## Per view

### Title — `ref/title.jpg`
- MATCHES: one calm composed image, serif logo, "a Pier Nine story", a menu column on a panel that fades into the
  picture (round 2 ACTION done). Reads as a finished title.
- GAP: nothing moves except rain dots; the menu has no Almanac / Lost & Found count to pull a returning player in.
- ACTION: none this round.

### Dialogue (ADV) — `ref/dialogue.jpg`, `ref/dialogue2.jpg`
- MATCHES: the round-2 gap is closed in kind: one character at bust size (head about 25-30 % of frame height), a
  face with eyes, brow and mouth, a name plate, a 150 px text box with a soft top edge, period painting behind.
- GAP 1: the reference figure is painted (soft light, cloth folds, a rim light from the scene) and changes
  expression with the line; ours is flat-colour paper-cut vector with one pose and usually one expression for a
  whole scene (bust shows: Ione 16, Wren 14, Tamsin 7, Crane 4, Ruth 1).
- GAP 2: the bust ends in a hard horizontal cut at y=572 and the background shows below it; in the reference the
  figure runs out of the bottom edge. Visible whenever the text box is hidden (every choice screen).
- GAP 3 (`dialogue2`): the text is in the cabin under the deck (ch2a.rpy:72), the picture is the open harbour.
- ACTION (MUST 2): busts run to y=720 (or fade over >= 60 px); >= 12 expression changes inside scenes;
  `barge_cabin` interior. The rendering style itself goes to Parvez as a 4-option sheet (not the LEAD's choice).

### NVL drift — `ref/nvl.jpg`
- MATCHES: full-screen serif text over a darkened image; 14 full-frame inserts now exist and are used under the
  big beats (prologue 2, ch1b 1, ch1c 4, ch2a 2, ch2b 2, ch2c 3).
- GAP: at the fixed mark it is still one line over the empty wide harbour; inserts appear on about 1 NVL run in 3.
- ACTION (SHOULD 4): 0 NVL runs of >= 3 lines over a plain wide background in Nights 2-3.

### Choice — `ref/choice.jpg` (no reference frame)
- Ours: ticket buttons at 30 px, no say window behind them. At `pro_step` the round-2 mannequin stands behind
  the buttons; at Night 2 choices the bust shows its hard bottom cut.
- ACTION (MUST 2): no hard cut on a choice screen; no far mannequin behind a button band (hide or move to x <= 0.2).

### Timed choice — `ref/timed.jpg` (no reference frame)
- Ours: a gold countdown bar with "decide", two buttons; it reads as urgent. The scenery is flat rectangles 84 px
  wide for the bridge piers and a black band along the top; running out the clock takes the rewarded option.
- ACTION (MUST 2 + 3): drawn piers and ferry bow (brief `iter_04/visual/cur_timed_annotated.jpg`); default =
  "Hold her straight", stated on the bar.

### Set piece 1 peak — `ref/sp1.jpg`
- MATCHES: the close cut asked for in round 2 exists (`inserts/sp1_crane_close`), the wide shot keeps its layers.
- GAP: the frame holds two Cranes: a top-hat bust at the left and the faceless flat-brim far figure in the punt.
  The reference never shows the same person twice in a frame; here it reads as two different men.
- ACTION (MUST 2): one Crane design (top hat) in bust, far figure and close-up; far figure hidden or at
  alpha <= 0.35 while the bust speaks.

### Set piece 2 peak — `ref/sp2.jpg`
- MATCHES: the ghost Crane is gone; two close cuts exist (eyes + streak, barb + wrist); all hits sounded.
- GAP: the peak frame itself is still the round-2 tableau of small mannequins; the reference's action frame is a
  face and one streak of light filling the frame.
- ACTION: figures redrawn with the bust kit's curves at the same poses (brief `cur_sp2_annotated.jpg`); waits for
  the look pick, then SIDE A. Until then the two inserts carry the peak: hold each >= 1.2 s.

### Set piece 3 peak — `ref/sp3.jpg`
- MATCHES: a tilt-up, a figure on a bridge against the sky, a held beat before the choice.
- GAP (biggest of the round): the bridge is an etching that does not read as a bridge in one second; Crane is the
  round-2 mannequin floating in front of it (no parapet under his feet); a flat black band lies across the top;
  the bust Crane appears at the same time (QA w18). The reference's equivalent frame is its poster image.
- ACTION (MUST 2): parapet band at y=300-330 with Crane standing on it, arch readable in 1 s, ferry bow in the
  bottom 160 px, band removed (brief `cur_sp3_annotated.jpg`).

### The bite — `ref/bite.jpg`
- MATCHES: an insert of the bite exists; the text is the game's best page.
- GAP: the lead-in picture is a standing bust on the outdoor pier while the text has her kneel in the booth; the
  reference stages its bite as a sequence (approach, the mouth, the face after) in one place.
- ACTION (MUST 2): booth interior → Ione low in frame (head top y >= 250) → bite insert → her face with the
  colour back (brief `cur_bite_annotated.jpg`).

### Bad-end skit — `ref/skit.jpg` (no reference frame)
- Ours: Wren at bust size and visible, lantern, her waltz. The room is still the blurred title picture.
- ACTION: none this round (a counter background of its own stays on the list).

### Ending / lists — `ref/ending.jpg` (no reference frame)
- Ours: END OF NIGHT TWO card; Lost & Found list with an honest count and the milestone line; opens on phones.
- GAP: phone list text about 7 px ink, grey; plain text on black, no ticket art.
- ACTION (MUST 3): ink >= 10 px at 844x390, >= 7:1.

## The 3 biggest gaps (they become the MUSTs)
1. **Length and an answer.** The benchmark pays its first mystery off; ours has asked L1 for two nights. Night 3
   to the split, with the funnel answered and two set pieces. MUST 1.
2. **The peaks and the agreement of picture and text.** The reference's action frames are its best pictures and
   never contradict the sentence under them; ours show the same man twice, rectangles for a bridge, and a pier
   where the text says a booth. MUST 2.
3. **A whole shell.** Retry that forgets the sound, nav that runs into the title, 7 px lists on a phone, a timed
   choice that rewards waiting. Each is small; together they are what a player calls unfinished. MUST 3.
