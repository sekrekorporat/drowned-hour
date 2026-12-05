# THE DROWNED HOUR: sample scene (Prologue, "Night Zero", excerpt)

Target style: dense first person, sensory, rhythmic, short paragraphs that hit like a beat. Staging notes in **[CAM] / [MUSIC] / [SFX] / [UI]** lines are for the build, not shown to the player.
Revised once (rev 2): the courier's look now lands on Sorin's past self (guilt hook), the warm-coin rule is seeded, the echo-duration rule is fixed, and the action beat is tightened.
≈ 2,350 words.

---

**Pier Nine. 02:40.**

[UI: ADV box. BG pier9_booth_night (rain_fg layer on). Slow push 1.00→1.04 over 20 s.]
[MUSIC: `booth_night`, solo piano, very soft. AMB `amb_rain_harbour` on channel amb.]

The rain in Merrowgate does not fall. It arrives, sideways, salted, already tired, and lies down on everything.

I watch it lie down on the ticket booth window. Glass, then rain, then the canal, then the black, then more black that someone, somewhere, decided to call the sea. Twelve years ago the sea came up the river and sat down in the lower wards and never stood up again. The city learned to live on its second floors. I learned to sell tickets.

The fare board above my head is older than I am.

> NIGHT FERRY — PIER NINE TO STOCKADE QUAY
> LAST SAILING 03:30
> FARE: ONE SILVER, TWO COPPER, OR, AFTER MIDNIGHT, AS THE CLERK SEES FIT

The last line was added in pencil by my predecessor, a man called Dace who smelled of tar and peppermint and left the company the same week I joined it. He left me a kettle, a boathook in the corner and two rules, written on the inside of the cash drawer where only the clerk would see them.

*Don't look at the water after two.*

*Don't take a coin that's warm.*

He never said why. In the lower wards you don't ask why. You learn which stairs not to take at night and which songs not to whistle near the canals, and you keep your eyes on your tea.

I keep my eyes on my tea.

---

**02:51.**

[SFX: footsteps—NONE. Only rain.]

The courier comes over the Lampwick Bridge at a run.

I know he isn't real before I know anything else about him. It isn't that he's pale or wet, or that the rain passes through him like a rumour through a crowd. He's none of those things. He's solid and red-cheeked, with a satchel bouncing on his hip. What gives him away is the sound. His boots strike the bridge and the bridge says nothing back.

An echo.

Every death in this city leaves one: the last hour of a life, replayed every night at the place where it ended, for anyone unlucky enough to see it. Most people can't. I've been able to since I was seven, since the night of the High Water, when I drowned for an hour and came back owing something nobody has ever told me the price of.

I've seen a hundred of them. The old woman on Tallow Stair who falls every night at a quarter past one. The dockhand at the coal wharf who argues with no one until the argument wins. You don't touch them. You let them finish. You drink your tea.

The courier reaches the middle of the bridge and looks over his shoulder.

He has the face of a man who has realised that the footsteps behind him have stopped, and that this is worse.

"Hey," I say, to nobody, through glass.

He turns and looks straight at the booth. Straight at me.

Echoes don't do that.

[UI: choice tickets slide up from the bottom.]

▸ **Stay in the booth.** *(→ he dies on schedule; Sorin loses nothing and learns nothing; `forecast` +0; story continues to the reveal with fewer clues)*
▸ **Step into the echo.** ← *this sample*

---

I put my hand flat on the window. Cold. Then not cold. Then—

[CAM: hand-on-glass cut-in (crop of the booth sprite layer, 0.4 s) → `flash_white(0.08)` → hard cut.]
[UI: ADV → NVL "drift": text floats over the image in short lines, no box.]
[MUSIC: `booth_night` stops dead mid-bar (fadeout 0). `echo_layer` starts on channel echo: reversed piano, tape warble. `courier_run` stems start together on music_perc / music_str / music_lead at volumes 0.6 / 0.0 / 0.0.]
[SFX: `heartbeat_fast` loop on sfx2, fast enough to be slightly ahead of the text.]

—the booth is gone and I am running.

My lungs are somebody else's, and smaller than mine. My legs are somebody else's, and faster. In my satchel are eleven letters and a pear. I know about the pear the way you know about your own teeth.

Behind me, nothing.

That's the problem.

[CAM: `run_shake`: BG xoffset ±6 px at 0.18 s period; zoom 1.00→1.06 over 3 s. Rain_fg speeds up 2×.]
[MUSIC: music_str 0.0→0.7 over 1.5 s.]

He was there at the arcade. Tall, in a grey coat, with a voice like a clerk reading out a sum. *Excuse me, would you have the time?* And I laughed, and checked my watch, and he said *thank you* very politely and took my wrist—

My wrist hurts.

[CAM: `cutin("wrist", side="left")`: close-up strip, desaturated red; 2 small punctures above a watch strap. Hold 1.2 s.]

Two neat marks above the watch strap. Around them the skin is not bleeding. It's *draining*, the way a tide goes out. I can feel minutes leaving me. Not blood. Minutes. A slack grey hollowness where the last quarter of an hour ought to be, like a page torn out of a ledger.

I run.

The bridge ends at the canal stair. Below it the water is running hard toward the harbour, and I know (the courier knows, from a story his grandmother told him in a kitchen that smelled of bread) that *they can't cross running water, they can't, they can't.* So I take the stairs three at a time and throw myself at the old ferry landing, where a boat is always moored. Always—

There is no boat.{w=0.8}

[MUSIC: all `courier_run` stems → 0.0 in 0.2 s. `echo_layer` → 0.3. Only rain.]
[SFX: `heartbeat_fast` stops on the `{w}`.]

Across the water there is a booth. A light. A clerk with a kettle, his head bent over a cup, not looking at the water.

Oh.

[CAM: `whip(0.0, 1.0)`: BG xalign 0.0→1.0 in 0.25 s, easeout. Pier Nine seen from across the canal; tiny Sorin silhouette in the booth window, head down. Hold 1.0 s.]

It's me.

Not tonight's me. Me six nights ago, on the night this really happened, following Dace's rule like a good clerk. The courier wasn't looking at me just now. He was looking at *him*: the last light on the canal, the last ferry of the night moored on the wrong side of the water, and a man in a green coat who never once looked up.

I didn't look up. I remember that night. I remember the tea.

On the stairs above, the grey coat.

[CAM: tilt up (BG yalign 1.0→0.6, 0.6 s). `crane_silhouette` fades in at the top of the frame, 30% scale, no face. `flash_white(0.06)`.]
[MUSIC: `sting_count` (low clarinet + pizzicato, three notes) on channel sting, one note per `{w}` below.]

He comes down slowly.{w} There's no hurry.{w} His footsteps make no sound either.{w}

"Thank you," he says, pleasantly. "For waiting. It's so rare, these days, to meet a man who keeps proper time."

The courier's watch says 02:59.

The courier died at three. I know that the way I know about the pear.

[UI: choice tickets, slightly trembling (ATL jitter 1 px).]

▸ **Let go.** → *continue (correct path, below)*
▸ **Hold on. I want to see his face.** → **BAD END 01**

---

## BAD END 01: "Overtime"

I hold on.

It seems very important, with a clarity that doesn't feel like mine, that *someone* sees his face. The courier never did. He'll die not knowing, every night, forever. If I stay one second longer—

The man in the grey coat takes the courier's wrist again, gently, the way you would lift a teacup.

I see his face.

[CAM: `freeze_desat`: everything freezes; saturation 1.0→0.0 over 1.5 s.]
[UI: `{cps=12}` from here; the last line uses `{nw}`.]
[MUSIC: every channel stops. One harbour bell, very far away.]

I would describe it to you. But at three o'clock the courier's watch stops, and the courier's heart stops, and an echo cannot tell the difference between the man it remembers and the man who happens to be wearing it.

They found the night clerk of Pier Nine in his booth at dawn. He was sitting upright with a cold cup of tea in his hand, two small marks on his wrist, and no water in his lungs at all.

The kettle was still warm.

*Echo: night clerk, Pier Nine. Replays nightly, 02:00 to 03:00.*

*He spends the first fifty-one minutes drinking tea.*

*He never looks up.*

[UI: title card "BAD END 01 — OVERTIME" in ticket type; stamp animation "UNCLAIMED".]

---

### LOST & FOUND: Unclaimed Endings · Skit 01

[BG: a cramped office stacked with umbrellas, single gloves, a birdcage, a ship's wheel. A brass bell on the counter. Sign: LOST PROPERTY · MERROWGATE FERRY CO. · CLAIMS 9–5 (THE DEAD: ANY TIME).]
[MUSIC: `wren_toy`: Wren's waltz on a toy piano, a little too fast.]
[UI: ADV, comedic sprite bounces allowed here only.]

**WREN:** Ding ding! Welcome to Lost and Found, where the dead come to fill out paperwork!
**SORIN:** Why am I behind the counter— no. Why am I *on* the counter?
**WREN:** Because you're property now, Mister Clerk. Item zero-zero-zero-one: one night clerk, slightly used, found sitting upright. Ballast, stamp him.
[SFX: *thunk.*]
**BALLAST:** Mrrp.
**SORIN:** The cat has a rubber stamp.
**WREN:** The cat has *seniority.* Now. Do you know why you're here?
**SORIN:** I wanted to see who killed him.
**WREN:** You wanted to be a hero in somebody else's last minute! Very brave. Very drowned. Here's the rule, and I'm only saying it once, because ink is expensive: an echo is a *recording*. When the recording ends, everything inside it ends too. Tourists included.
**SORIN:** So I just leave him there?
**WREN:** *(quietly, one line only, the toy piano stops)* He's already there, Sorin. He's been there every night for six nights. You can't save him by dying next to him.
*(The toy piano starts again, too loud.)*
**WREN:** Ballast!
[SFX: *thunk.*]
**WREN:** Your claim ticket! Don't lose it. If you do, you'll have to die again for a replacement.

[UI: ticket graphic slides in.
`CLAIM No. 01 — "When the watch in the echo reaches the minute: LET GO."` — stamped **UNCLAIMED**.]

**SORIN:** There'll be more of these?
**WREN:** *(patting a ledger as thick as a mooring post)* Mister Clerk. There's always a next.

---

## Correct path: "Let go."

I let go.

It's the hardest thing I have ever done with my hands, and my hands aren't even in it. The courier falls away from me like a coat slipping off a hook: eleven letters, a pear, a grandmother's story that turned out to be true. The cold of the window comes back into my palm and I'm in the booth, and the kettle is ticking as it cools.

[CAM: reverse white flash; BG pier9_booth_night; push-out 1.06→1.00.]
[UI: NVL → ADV.]
[MUSIC: `echo_layer` fades out over 3 s; `booth_night` restarts from the bar it stopped on.]

02:59.

Across the canal, on the landing with no boat, the courier stands and waits for the minute he has waited for every night for six nights. I don't watch. I owe him that much, and I owe him more than that, and I don't know yet how much more.

I lose something, though. I always do.

I reach for what I had for dinner and find a smooth, blank place where it used to be, like a stair that isn't there in the dark. An hour of mine has gone into the water to pay for a few minutes of his. That's the price. It has always been the price.

[UI: tiny notification in ticket type, bottom right: "−1 hour (drowned 1)".]

I pour the tea away. I don't look at the water.

I look at the pier instead, which is how I see it.

Bollard Nine, at the end of the boards, where the night ferry ties up. Someone is lying beside it.

I know he isn't real before I know anything else. The rain goes into his coat and doesn't come out. His boots point at the sky. And he's wearing my coat: the green one with the brass ferry-company buttons, and the left cuff I scorched on the kettle in October.

Above him stands a woman with a lance.

It's a whaler's lance, long and barbed, with a coil of line at her hip. Her hair is plastered black against her neck. Her eyes, even through the rain, are the amber of a lamp turned down low. And she's looking down at him, at *me*, with an expression I have never seen on anyone's face, and I have seen a great many faces in their last hour.

It looks like grief.

It looks like *finally*.

[CAM: `cam_push(1.25, 6.0)` on the bollard, ease. `ione_echo` sprite (silhouette + amber eye highlights) at 50% alpha with ATL flicker 0.5↔0.3, irregular.]
[MUSIC: `booth_night` → 0 over 2 s.]

The echo shivers at its edges the way they all do. In the shiver I read the time off the dead man's wrist. My wrist. My watch, the cheap one with the scratched face.

03:12.

And beneath it, the date. That is the part that matters, the part an echo of the dead should never, ever be able to show.

Seven nights from now.

[CAM: hold. Title card fades over the frozen echo: **THE DROWNED HOUR**.]
[MUSIC: `main_theme`: solo piano, the six-note descending figure once, unaccompanied, with the last note left hanging.]
[SFX: far off, across the drowned wards, a harbour bell strikes. Once.]

*(End of sample.)*
