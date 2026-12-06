# THE DROWNED HOUR loop (project file of the GAME LOOP STANDARD)

**Roles, agent count, models, effort, the usage gate, hand-offs, launcher text, watchdog and state.json are in
/work/gameloop/STANDARD.md. Read it first; it wins over anything here.** Set up 6 Dec 2026 by the M1 build job for
Parvez (@haenemn, manager), msg 38310 ("make it more complex, refine for 3 iterations, make it comparable to
tsukihime remake, and go"). Copied from /work/unfired/loop/LOOP.md and cut down to this project.

Project key for gate.py / watchdog.py: `drowned-hour`. Heavy-queue name: `vn-<marker>`.

## Project facts
- For: Parvez (@haenemn, manager). Thread "Sekre – The Drowned Hour" **38063**; request msg 38310; plan msg 38157.
  Tag @haenemn. Development answers are neutral (no Mahiru voice, no stickers). Money in S$; spend nothing.
- Parvez's standing asks: an ORIGINAL vampire VN (hour-drinking Unclocked, ledger/reckoning magic, still bites and
  blood) whose craft is comparable to the Tsukihime remake (benchmark: research.md §8; targets: PLAN.md §7).
  FREE art only (CC0 / own procedural / public domain) — paid art or AI needs William's OK. Every music cue is
  provisional until Parvez says keep or redo by ear (PLAN.md §8); metrics are only a regression alarm.
- Originality: Type-Moon is a craft reference only. The banned-term list (research.md §7) is enforced by
  `tools/check.sh` and must stay clean: no Type-Moon names or terms, no signature knife, no seeing death, no church
  hunters.
- Canon: plot v6 in plot_iterations.md; PLAN.md v0.2 (chapters, set pieces, endings, clue map); SPEC.md is the truth
  for what is BUILT; HANDOFF.md says how to build/test; STATUS.md is the running log.
- Plan + rubric (10 x 0-5) + fixed views: /work/vn/PLAN.md §14. Read it every run.
- State: /work/vn/loop/state.json. Round files: /work/vn/loop/iter_NN/. Directives from Parvez:
  iter_NN/haenemn_<msg>.md (they beat the LEAD).
- Repo: /work/vn (GitHub sekrekorporat/drowned-hour), branch **main**. Worktrees: /work/vn-wt/<marker>.
  `refs/` (reference frames from trailers) is gitignored analysis material: never commit it, never put it in a build.
- Round limit: `max_iterations` in state.json. Stop: `touch /work/vn/loop/OFF`.
- Progress drop: /work/vn/progress/post.py (:25/:55, thread 38063, tags @haenemn). Off: /work/vn/progress/OFF.
- Heavy steps (web build, native shots, Playwright) use `/work/pale-atlas-ops/heavyq vn-<marker> -- <command>` so
  all game projects wait in the same line. Ren'Py SDK: /work/vn/tools/renpy-8.6.2-sdkarm (relink via ~/.setup.sh if
  the machine was rebuilt; download again from renpy.org if missing).

## BUILDER specifics (STANDARD section 4)
- Work in /work/vn on main. Read `iter_NN/spec.md`, the previous eval.md, `iter_NN/haenemn_*.md` and Parvez's newest
  messages in the thread: `grep -h "Sekre – The Drowned Hour" /record/transcript/$(date +%F).txt | grep haenemn | tail -30`
- Script rules (HANDOFF.md): every menu has `$ menu_key = "..."` before it with index 0 the safe/main option; every
  bad end is `call badend("BEnn")` + a `skit_BEnn` label; new paths go into AUTOPATHS in game/systems/core.rpy;
  each new clue gets `$ clue(n)` where PLAN's clue map puts it.
- Tests: `/work/pale-atlas-ops/heavyq vn-<marker> -- /work/vn/tools/check.sh` (lint, banned terms, clue grep, scripted
  playthrough of EVERY path to its ending; must print ALL OK).
- Fixed shots: `nohup /work/pale-atlas-ops/heavyq vn-<marker> -- /work/vn/tools/qa_native.sh /work/vn/loop/iter_NN/shots/dev > ~/.tmp/vn_<marker>_shots.log 2>&1 &`
  (native 1280x720, one Ren'Py launch per view; poll the log; open every shot with view_image) and web shots with
  `python3 tools/webqa/dh_web.py <url> <outdir> <mark:path:WxH[:mobile]> ...` (see HANDOFF.md; local
  build: serve /tmp/dh-web/site with `python3 -m http.server`) at 1280x800 and 390x844; ~5 min per view under SwiftShader.
- Ship: `tools/release_web.sh` (web build -> gh-pages). Every 2-3 rounds: `gh release create` with the web zip.
  Every asset gets a CREDITS.md line (source + licence) and appears in Extras → Credits.
- Commit + push to origin main before the hand-off.
- Hand-off: `python3 /work/gameloop/gate.py drowned-hour judge`, then one LAUNCHER per agent (STANDARD section 9,
  NAME = THE DROWNED HOUR, LOOP = /work/vn/loop).

## LEAD specifics (STANDARD section 6)
- Worktree: `git -C /work/vn fetch -q origin && git -C /work/vn worktree add -f /work/vn-wt/leadNN origin/main`
  (the SDK is not in git: run the worktree with `/work/vn/tools/renpy-8.6.2-sdkarm/renpy.sh /work/vn-wt/leadNN`;
  check.sh takes the project root as $1); remove the worktree at the end.
- Reference: Tsukihime -A piece of blue glass moon- as a CRAFT benchmark (research.md §8: length, route structure,
  bad ends + teaching corner, staging, lore density, cast). Compare against the published facts and our own trailer
  frames in refs/ (analysis only). eval.md has "Benchmark check" (our numbers vs the targets) and "Check of
  Parvez's asks" (one line per ask with evidence).
- Prose is judged by reading: quote the 3 weakest and 3 strongest passages with file:line in eval.md.
- Text checks are measured: smallest text height in px at 390x844 and its contrast.
- Last round: final report in thread 38063 replying to msg 38310, tagging @haenemn.

## QA specifics (STANDARD section 7)
Worktree /work/vn-wt/qaNN at origin/main. Play the SHIPPED web build (https://sekrekorporat.github.io/drowned-hour/)
at 1280x800 and 390x844 with real clicks/keys (Playwright on $CHROMIUM; Ren'Py web takes 2-3 min to start under
SwiftShader): title → start → advance → a choice → save → load → rollback → skip → Extras (Lost & Found, endings,
music room, credits). Plus tools/check.sh on the worktree. Report overlaps, clipped or unreadable text, dead buttons.

## SOUND specifics (STANDARD section 8)
Music M1 (6 cues + stems, rendered with sfizz from CC0/CC-BY samples, music_src/) is provisional until Parvez says
keep or redo (asked in the M1 report; do not ask again while that ask is open on the waiting board). Check loop
seams, loudness (-16 LUFS target for music, effects not drowning dialogue), and which scenes have no sound.
Free routes only.

## CHECKS (STANDARD §13, v1.1 6 Dec 2026, Parvez msg 38609) — for every job that starts after 6 Dec 19:00
Findings: /work/gameloop/research/eval_drowned-hour.md. Parvez's VN rules above are unchanged.
- **Rig = tools/check.sh + webqa:** add (a) every screen/menu opened in the SHIPPED web build at 1280x800, 390x844 and
  844x390 (eval 2: 5 menu screens crashed on phones while autoplay was 8/8 green); (b) every staged sound call
  resolves to a real file that plays (eval 2: 16 of 34 staged hits silent). Results in `iter_NN/rig.txt`.
- **Smoke play:** the web build at 1280x800 and 390x844 with real clicks: title → start → a choice → save → load →
  rollback → Extras → quit.
- **Audition (SOUND):** cue clips for Parvez only through the open M1 ask (don't re-ask while it is on the board).
- **Options sheet:** character looks (eval 2: figures read as small mannequins) go to Parvez as 4 numbered options.
- Scope note from the eval (Parvez decides): reach one complete ending before widening.
