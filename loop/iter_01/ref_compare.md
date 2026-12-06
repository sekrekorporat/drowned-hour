# Round 1: reference comparison (LEAD)

Ours: commit b22acc9 (game content of origin/main d308db9), native 1280x720 shots of the same commit.
Reference: 6 official store screenshots of the benchmark game (source in `refs/tsuki/SOURCE.txt`, gitignored, analysis
only). Sheets: `iter_01/ref/<view>.jpg` (ours left, reference right).

BLOCKER for all views: the official trailers are age-gated on YouTube, so no reference frames of the title, the choice
UI, the text box or the ending list could be captured. The store set hides the text box. Views without a frame are
judged against PLAN.md §14 and research.md §8 instead, and say so.

## 1. Title (`ref/title.jpg`)
- MATCHES: one composed image (booth window, rain on glass, departure board), game name set in the story's own
  type, menu down the left. Reads as a finished title card.
- GAP: no reference frame (blocker above). Against our own plan: menu items are 22 px grey (#888) on dark, contrast ~5:1, and read as
  disabled, no version/ending progress, the board text is cropped at the right edge ("LAMPWI", "STOCKA").
- ACTION: SHOULD. Menu text >= 26 px with contrast >= 7:1, board not cropped, Lost & Found shows "n / 28" on the title once it opens.

## 2. Dialogue, ADV (`ref/dialogue.jpg`)
- MATCHES: text box position and a named speaker plate; one accent colour (brass).
- GAP (biggest of the round): the reference frame is a fully painted character in a pose that tells you who she is
  (leaning in, hands behind her back, eye contact) on a painted location with perspective depth. Ours is a flat
  pawn (circle + block + scarf), 0 poses, 0 face, 0 costume detail, standing in a daytime photo of a modern park
  canal with benches that the script calls a night noodle barge. Three texts overlap bottom left ("PIER NINE ·
  NIGHT FERRY · ADMIT ONE", "art: PLACEHOLDER", "PLACEHOLDER · Tamsin").
- ACTION: MUST 1 (figures) + MUST 2 (period backgrounds) + MUST 3 (overlaps). Numbers in `iter_02/spec.md`.

## 3. NVL drift (`ref/nvl.jpg`)
- MATCHES: full-screen prose over a darkened location is the right form for the drift passages; the Venice night
  canal is the best background we have (period, night, lamps, depth).
- GAP: the frame is ~70 % near-black; the text sits in the top-left corner with nothing composed behind it. The
  reference interior shows what "a room" means: warm key light from a window, 3 depth planes (curtain, desk,
  figure). Ours has 1 plane and no light source doing work.
- ACTION: MUST 2 (foreground prop layer + lamp glow on NVL scenes), SHOULD (NVL text block centred, 60-70 chars).

## 4. Choice (`ref/choice.jpg`)
- MATCHES: two short, in-voice options; clock stays visible, which is right for this game.
- GAP: no reference choice UI frame (blocker). Against our plan: an EMPTY text box is drawn under the choices
  (dead 185 px band), the ghost figure is cut by it, choices are 27 px on a band 410 px wide: small for touch.
- ACTION: MUST 3 (hide the say window while a menu is up; choice buttons >= 64 px tall, >= 600 px wide).

## 5. Set piece 1 peak (`ref/sp1.jpg`)
- MATCHES: nothing at the frame level. The writing of the scene is strong (see eval), the frame is not.
- GAP: reference peak = a composed action image: extreme close-up, diagonal blade streak, motion blur, one
  saturated colour, the face fills 60 % of the frame. Ours = one grey pawn standing face-on in the middle of the
  canal, no boat, no lamp, no hand, the name "CRANE" dark on dark. 0 depth layers, 0 particles, 0 shakes in the
  whole of SP1 (5 camera moves, 2 cut-ins, 541 words).
- ACTION: MUST 2. Peak shot must be a composed image (own-drawn): Crane on the punt under his lamp, low angle,
  rain layer in front, lamp glow, hand extended; >= 3 layers moving at different speeds.

## 6. Set piece 2 peak (`ref/sp2.jpg`)
- MATCHES: the fight has rhythm on paper: 11 camera moves, 4 cut-ins, 11 flashes, 4 shakes, 14 SFX, stems that
  come in by layer. That is the right toolbox.
- GAP: the peak frame is an oversized pawn with its head cut by the top edge, next to a grey pawn, in front of a
  dusk photo of a modern steel tug with radar and searchlights, clock reading 02:00. All 3 attackers are the same
  grey sprite. The lance is a 1 px line. Nothing in the frame says "woman who fell sixty feet and got up".
- ACTION: MUST 1 (Ione fight poses, 3 distinct Tallied) + MUST 2 (gantry/pier night background, restaged peak).

## 7. Bad-end skit (`ref/skit.jpg`)
- MATCHES: closest view to the reference in spirit: a host character, a prop (lantern), a joke in voice, a hint.
  The reference comic frame gets its warmth from a face; ours gets it from the writing.
- GAP: Wren is a blue pawn with two dots. The "PLACEHOLDER · Wren" label sits inside the text box. The room is
  the booth image dimmed, not a Lost & Found office.
- ACTION: MUST 1 (Wren figure with 2 expressions), SHOULD (own Lost & Found room: shelves of tagged objects).

## 8. Ending list (`ref/ending.jpg`)
- MATCHES: nothing to compare: the view cannot be opened.
- GAP: Lost & Found crashes on open ("Grid overfull": 29 entries in a 28-cell grid, `game/systems/lostfound.rpy`,
  found by QA, confirmed by reading the code and the SDK). The only "ending" shot is the end card. There is no qa
  mark for the list, so no test noticed.
- ACTION: MUST 3 (0 exceptions opening Lost & Found, Music Room, Credits; new qa marks so it stays tested).

## The 3 biggest gaps (become the MUSTs)
1. Characters are pawns: 0 poses, 0 faces, 0 costume, 3 enemies share 1 sprite. → MUST 1
2. The world is not one place: 7 of 10 backgrounds show modern objects or the wrong time of day; 0 depth layers;
   both set-piece peaks and the forecast image are not composed pictures. → MUST 2
3. The collection screen crashes and the text UI has overlaps, an empty box under choices and phone text of
   5-6 px. → MUST 3
