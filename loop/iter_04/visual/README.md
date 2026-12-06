# Round 4 visual briefs (LEAD 03)

Annotated current shots (made by `brief.py` from `iter_03/shots/eval/`); the numbers are the target.
| brief | what is wrong today | target (numbers) | who |
|---|---|---|---|
| `cur_sp3_annotated.jpg` | round-2 Crane floats over an etching that does not read as a bridge; flat black band on top; bust Crane shown at the same time | drawn parapet band at y=300-330 with Crane standing ON it (feet within 4 px of the band top), arch readable in 1 s, ferry bow in the bottom 160 px, `arch_wipe` band not resting on screen, one Crane | SIDE A draws `fx/bridge_parapet.png`, `sprites/crane_bridge.png`; MAIN wires |
| `cur_timed_annotated.jpg` | piers are `Solid` rectangles 84 px wide; bow is 3 rectangles; timeout takes the rewarded option | `fx/chase_piers.png` 2560x720 strip with 3 different stone piers + arch springers, seamless at x=0/2560; `fx/ferry_bow.png` 1280x200 (rail, lamp, bell, wet deck); timeout = "Hold her straight" and the bar says so | SIDE A draws; MAIN wires + fixes the default |
| `cur_sp2_annotated.jpg` | peak is still the round-2 mannequins | NOT this round (waits for the look pick, msg 38708). Round 4 only: hold each of the 2 close inserts >= 1.2 s at the peak | MAIN |
| `cur_dialogue2_annotated.jpg` | text is in the cabin under the deck, picture is the open harbour | `bg/barge_cabin.jpg` (+ `_wide`): low ceiling, bunk or table, one lamp; mean luminance 25-50; pre-1910 CC0 record or own drawing | SIDE A; MAIN wires at ch2a.rpy:72 |
| `cur_bite_annotated.jpg` | standing bust on the outdoor pier while the text kneels in the booth; a QA notify overlay in the shot | `bg booth` → `inserts/ione_kneel.jpg` (or the bust with head top at y >= 250) → `inserts/bite.jpg` → `bust/ione_after.png` (colour back in the face) ; no notify overlay in release builds | SIDE A draws 2 files; MAIN wires at ch2b.rpy:136-200 |
| `cur_sp1_annotated.jpg` | two Cranes: top-hat bust + flat-brim faceless far figure | one design (top hat, grey coat) on bust, far sprite and close-up; far figure hidden or alpha <= 0.35 while the bust is showing | SIDE A redraws `sprites/crane*.png` hats; MAIN wires |

New scenes of Night 3 (no current shot): the shot lists are in `iter_04/spec.md` Package 2 (★4 Bell Stair, ★5 Gala
Floor) with the file names SIDE A delivers in Package 5.

Look direction: NOT decided here. The 4-option sheet is `iter_04/options/look_options.jpg` (posted for Parvez as
msg 38708, board item 2214). Until he picks, everything new is drawn in the current paper-cut kit (option 1).
