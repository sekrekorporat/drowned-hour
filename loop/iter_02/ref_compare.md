# THE DROWNED HOUR — round 2 reference comparison (LEAD 02 restart, 6 Dec 2026)

Ours: commit b6b7660 (code bd07bb8), LEAD's own native shots at 1280x720 from a clean worktree
(`iter_02/shots/eval/`, 13 views). Reference: the 6 official store screenshots of the benchmark game
(`refs/tsuki/nin_01..06.jpg`, source in `refs/tsuki/SOURCE.txt`) and, for the in-engine house style
(full-screen text, close-up inserts, intertitles, action frames), 11 frames of a same-studio trailer already in
`refs/` (720p, fetched in round 1 with `viantu yt-dlp`). Sheets: `iter_02/ref/<view>.jpg`, ours left, reference
right (local only, `loop/iter_*/ref/` is gitignored; reference frames are for analysis and never enter the repo).

BLOCKER (unchanged from round 1, tried again today): the two English trailers of the benchmark game on YouTube
(5w27C_qeUEM, a3pt2XiG4LM) are age-gated: `viantu yt-dlp` stops at "Sign in to confirm your age". So there is still
no reference frame for the title menu, a choice screen, a bad-end corner or an ending list; those 4 views are judged
on our side only. What would lift it: a signed-in cookie file for yt-dlp from the owner, or 4 screenshots from
anyone who owns the game (title menu, choice, bad-end corner, gallery). Not asked in the chat by this run.

## Per view

### Title — `ref/title.jpg`
- MATCHES: one calm composed image (booth window, rain on glass, departure board), a serif logo, a quiet menu
  column at 26 px. Reads as a finished title card.
- GAP: the menu sits on a flat brown panel 210 px wide that cuts the picture with a hard gold line; the subtitle
  "M1 (Prologue + Chapter 1)" is build wording on the title; nothing moves except rain dots.
- ACTION (SHOULD): panel to a left-to-right gradient that ends at alpha 0 (no rule); subtitle = "a Pier Nine story";
  1 slow layer (lamp flicker or the board's last line changing every 6 s).

### Dialogue (ADV) — `ref/dialogue.jpg`
- MATCHES: period painting as background, graded; one name plate; one text style; nothing stray on screen.
- GAP 1 (biggest of the round): camera distance. The reference stands 1 or 2 characters at bust to half-body
  size: head 30-45 % of frame height, a face that carries the line. Ours stands one full-length figure whose head
  is about 60 px of 720 (8 %), with two dots for eyes, rectangular torso and stick arms. At that size no line of
  dialogue has a face to land on.
- GAP 2: the text box is an opaque slab from y=532 to 720 (188 px, 26 % of the frame) and the figure's legs run
  down behind it; the reference lets the picture run to the bottom edge and keeps text on a soft vignette.
- ACTION (MUST 3): bust figures (head chin-to-crown >= 150 px at 1280x720, shoulders, collar, hair or hat shape,
  eyes + brow + mouth line, 2 expressions) for the 4 leads, shown cut at the chest by the box; text box <= 150 px
  with a 40 px fade at its top edge instead of the hard rule.

### NVL drift — `ref/nvl.jpg`
- MATCHES: full-screen text over a darkened image, top-left start, serif at a readable size.
- GAP: in the reference the image under the text is a chosen close-up (hands gripping a knee, a book, a door
  handle): the picture tells what the sentence is about. Ours is the same wide harbour background as the line
  before with one sentence in the corner. Close-ups exist only as 7 cut-in strips (1280x240, about 1 s
  each; `cutins/ione_eyes.png` is the best face drawing in the game); 0 full-frame inserts under NVL text.
- ACTION (MUST 3): an insert kit: >= 8 close-up images (coin on a cold palm, the ticket punch, a stopped watch,
  the bell rope in a fist, the lance barb, a wet cuff with two marks, noodle bowl and chopsticks, the Gazette
  column) used under NVL passages; >= 10 uses in Night 1 + Night 2.

### Choice — `ref/choice.jpg` (no reference frame)
- Ours: two ticket-shaped buttons, 30 px serif, no say window behind them (round 1 fault fixed).
- GAP (QA 02, confirmed on QA's web shots): the button band y=228-391 covers a figure's head when one is on screen
  (pro_step, pro_hold with Crane, be_after with Wren).
- ACTION (SHOULD): when a menu opens with a figure shown, the figure slides to x=0.22 and the buttons to
  xalign 0.68, or the band moves to the top third; 0 buttons over a head in the 8 menu screens.

### Set piece 1 peak (Crane arrives) — `ref/sp1.jpg`
- MATCHES: composed at last: punt, own lamp with an additive glow, ferry lamps drifting behind, water line and
  reflection, rain in two planes, low camera, name plate. >= 3 layers move.
- GAP: the reference's arrival shot is close: the character leans into the lens, eyes readable, 60 % of the
  frame. Crane is a pale coat-shaped block 45 % of frame height with dot eyes; nothing in the frame is frightening.
- ACTION (MUST 3): one bust close-up of Crane (hat brim shadow, only the lower face lit, the hand with the punch)
  as a cut inside SP1 at "Thank you. For waiting."; keep the wide shot for the approach.

### Set piece 2 peak (pier fight) — `ref/sp2.jpg`
- MATCHES: a diagonal lance across the frame, a Tallied mid-fall, girders in front, moon on the water, rain,
  stems under it. It reads as a fight.
- GAP: the reference's action frame is an extreme close-up: a face, one streak of light across the whole frame,
  saturated colour, speed. Ours is a wide tableau of two stick figures; the second, grey figure (`crane_far` at
  x=0.82, ch1c.rpy:80/112) stands exactly behind Ione's coat and reads as a ghost glued to her, its legs showing
  through the text box. 16 of 34 staged hits make no sound (SOUND 02).
- ACTION: move `crane_far` to x=0.10-0.18 under a lamp or hide it during the lunge (MUST 3, wiring half); 2 close
  cuts in the fight (Ione's eyes + lance streak full width; the barb through a wrist mark) (MUST 3, art half);
  every hit sounded (SOUND package).

### Bad-end skit — `ref/skit.jpg` (no reference frame)
- Ours: Wren in the booth with a lantern, deadpan face, her own waltz; reads as a different, lighter room.
- GAP: Wren stands low and small (head top at y=55 % of the frame, body behind the text box); the room is the
  title picture blurred; the retry loses the clock (QA 02).
- ACTION (SHOULD): Wren at bust size like the leads; a Lost & Found counter background of its own.

### Ending list (Lost & Found) — `ref/ending.jpg` (no reference frame)
- Ours: opens on desktop and native (round 1 crash fixed), honest count "4 / 28", claim tickets, rules shown.
- GAP: on a phone (touch, 844x390) this screen, Music Room, Credits, History and Preferences crash (QA 02 S1,
  confirmed in code: `game/gui/phone/` lacks scrollbar/slider/bar/check/radio images). The list is plain text on
  black: no ticket art, no room.
- ACTION (MUST 1): the 5 phone crashes and a test that opens them at 844x390 touch.

## The 3 biggest gaps (they become the MUSTs)
1. **Phones cannot open 5 menu screens** (crash). Not a look question, but it is the largest distance to a
   finished game and to how the requester is likely to open the link. MUST 1.
2. **One night only.** The benchmark is a long novel; ours stops at the end of Night 1 with no bite on the page.
   Night 2 with the first bite, set piece 3 and 3 new bad ends. MUST 2.
3. **Camera distance and faces.** Reference characters fill 60-100 % of the frame with a face; ours are 8 %-head
   mannequins in wide shots, and no NVL passage has a close-up under it. Bust figures for the leads, close cuts in
   the set pieces, an insert kit. MUST 3.
