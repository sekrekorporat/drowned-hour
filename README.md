# THE DROWNED HOUR

An original gothic visual novel set in the drowned harbour city of Merrowgate, made with Ren'Py 8.6.
Sorin Hale, night clerk at Pier Nine, can step into the last hour of the dead. One night he finds his own death
replaying a week early, with a woman holding a whaler's lance over his body.

**This is M1, the first playable build:** Prologue "Overtime" + Chapter One "Warm Coins" (~13,000 words),
two set pieces, one route-weight choice, four bad ends with Lost & Found skits, seven original music cues (the fight cue in three stems) plus a sting.
Character art is **placeholder** (silhouettes, labelled on screen); backgrounds are painted from CC0 photographs.

- Play in the browser: https://sekrekorporat.github.io/drowned-hour/ (first load takes a while; desktop or landscape phone recommended)
- Downloads: see Releases.

## Controls
| Action | Mouse / touch | Keyboard |
|---|---|---|
| Advance | left click / tap | Enter, Space |
| Choose | click / tap a choice | arrows + Enter |
| History (rollback) | mouse wheel up | Page Up |
| Skip seen text | — | hold Ctrl, or Tab to toggle |
| Hide text box | middle click | H |
| Menu (save, load, settings) | right click / two-finger tap | Esc |
| Auto-forward | quick menu "Auto" | A |

## Extras (title screen)
- **Lost & Found**: claim tickets from bad ends. Every bad end teaches one rule of the city.
- **Music Room**, **Credits**.

## Running from source
1. Install the Ren'Py 8.6.2 SDK.
2. Open this folder as a project in the launcher, or run `renpy.sh /path/to/drowned-hour`.

## Tests
`tools/check.sh` runs Ren'Py lint, a banned-term check, a clue check and an automatic playthrough of every M1 path
(two main paths and four bad ends), each of which must reach its ending. `tools/check.sh quick` skips the playthroughs.

## Documents
- `PLAN.md` — full game plan (v0.2), routes, endings, set pieces, milestones, rubric.
- `plot_iterations.md` — plot v1 → v6 with critiques. `research.md` — craft benchmark.
- `SPEC.md` — what M1 contains (the truth). `HANDOFF.md` — how to continue. `CREDITS.md` — every asset.
