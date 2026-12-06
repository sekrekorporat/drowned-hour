## THE DROWNED HOUR · Prologue "Overtime" (Night 0)
## Set piece ① First Step-In. Bad end 01. Clues planted: 1 drawer rules, 3 scorched cuff, 4 blank places,
## 5 Dace left the week I joined / oars, 7 "grief… finally", 11 "keeps proper time", 16 mother never found.

label main_menu:
    if DH_AUTOPLAY or (DH_QA and DH_QA != "title"):
        return
    play music config.main_menu_music fadein 2.0 if_changed
    $ renpy.call_screen("main_menu")
    return

label start:
    if DH_AUTOPLAY:
        $ dh_autoskip = True
        $ _preferences.skip_unseen = True
        $ _preferences.skip_after_choices = True
        $ config.skip_delay = 1
        $ config.skipping = "fast" if DH_QA else "slow"
    stop music fadeout 1.5
    camera at cam_reset
    scene black
    pause 1.0
    jump prologue

label prologue:
    # ---- cold open: the High Water, as an old print ----
    window hide
    scene bg high_water at bgc
    camera at cam_push(1.06, 14.0)
    with slowfade
    play amb "audio/sfx/amb_rain_harbour.ogg" fadein 3.0
    nvl clear
    nv "Twelve years ago the sea came up the river at night."
    nv "It came quietly. That is the part nobody believes. No wall of water, no roar. The canals simply stood up out of their beds, one stair at a time, and walked into the lower wards like guests who had been invited and were only a little early."
    nv "At three in the morning the harbour bells began to ring and did not stop."
    nv "At twelve minutes past three, the water stopped."
    nv "It stood in the streets for an hour, held like a breath, while the sea-walls closed. Then it went out. Forty thousand people lived. The city put up a memorial with the time on it in brass, and every year on the anniversary the bells ring once, at 03:12, and everybody stands still."
    nvl clear
    nv "My mother went out into the water that night to help with the gates. They never found her."
    nv "I was seven. I drowned for an hour."
    nv "Then I came back, owing something nobody has ever told me the price of."
    nvl clear
    pause 0.6
    camera at cam_reset
    scene black with slowfade
    show screen chapter_card("PROLOGUE · NIGHT ZERO", "Overtime", "Pier Nine, the lower wards of Merrowgate")
    pause 3.2
    hide screen chapter_card with dissolve

    # ---- the booth, 02:40 ----
    scene bg booth at bgc
    show rain_far
    show rain_glass
    camera at cam_push(1.04, 20.0)
    with slowfade
    show screen clock("02:40")
    show screen placeholder_note
    play music "audio/music/booth_night.ogg" fadein 3.0
    window show

    "The rain in Merrowgate does not fall. It arrives, sideways, salted, already tired, and lies down on everything."
    "I watch it lie down on the ticket booth window. Glass, then rain, then the canal, then the black, then more black that someone, somewhere, decided to call the sea."
    "Twelve years ago the sea came up the river and sat down in the lower wards and never quite stood up again. The city learned to live on its second floors. I learned to sell tickets."
    "The fare board above my head is older than I am."
    "{font=fonts/IBMPlexMono-Regular.ttf}{size=24}NIGHT FERRY · PIER NINE TO STOCKADE QUAY{p}LAST SAILING 03:00{p}FARE: ONE SILVER, TWO COPPER, OR, AFTER MIDNIGHT, AS THE CLERK SEES FIT{/size}{/font}"
    "The last line was added in pencil by my predecessor, a man called Dace who smelled of tar and peppermint and left the company the same week I joined it."
    $ clue(5)
    "He left me a kettle, a boathook in the corner and two rules, written on the inside of the cash drawer where only the clerk would see them."
    play sound "audio/sfx/drawer.ogg"
    "{i}Don't look at the water after 2:00.{/i}"
    "{i}Don't take a coin that's warm.{/i}"
    "The ink has gone brown. The 2 has a little loop at its foot, like a boat riding at anchor. Dace wrote his twos that way, I suppose. I've looked at that loop so many nights that I've started to see it in the rain."
    $ clue(1)
    "He never said why. In the lower wards you don't ask why. You learn which stairs not to take at night and which songs not to whistle near the canals, and you keep your eyes on your tea."
    "I keep my eyes on my tea."
    "It's good tea, for the record. Strong, cheap, stewed to the colour of the canal at noon. The kettle sits on a ring by my knee and ticks as it cools, and between the ticks there is the rain, and between the rain there is the long patient sound of the harbour breathing."
    "At this hour Pier Nine belongs to me and the cat. The last of the night crowd went over on the 02:20: a pair of dockers asleep on each other's shoulders, a woman carrying a cake in a hatbox like a bomb. The 03:00 is moored at the end of the boards with her lamps turned low, waiting for anyone who still needs to be somewhere."
    "Ballast is asleep on the ticket punch. Ballast is the terminal cat. He came with the booth, like the kettle and the rules, and he is the only one of the three that has ever bitten me."
    "My coat is hanging off the back of the chair to dry: green wool, brass ferry-company buttons, the left cuff scorched brown where I knocked it against the kettle in October."
    "I don't remember doing it. I remember that it was the kettle. That's not the same thing, but in this job you learn to take what the night gives you and not count the change."
    $ clue(3)

    # ---- 02:51, the courier ----
    show screen clock("02:51")
    stop music fadeout 4.0
    "At nine minutes to three, the rain changes key."
    "I can't tell you how. It's the kind of thing you only notice when you've listened to it every night for a year. A note drops out. The harbour holds its breath, very slightly, like someone who has heard a step on the stair."
    camera at cam_whip(-420, 0.5)
    scene bg canal_night at bgc
    show rain_far
    show courier at sp_far(0.38) as courier_far
    with dissolve
    "The courier comes over the Lampwick Bridge at a run."
    "I know he isn't real before I know anything else about him. It isn't that he's pale or wet, or that the rain passes through him like a rumour through a crowd. He's none of those things. He's solid and red-cheeked, with a satchel bouncing on his hip."
    "What gives him away is the sound. His boots strike the bridge and the bridge says nothing back."
    "An echo."
    "Every death in this city leaves one: the last hour of a life, replayed every night at the place where it ended, at the time it happened, for anyone unlucky enough to see it. Most people can't. I've been able to since I was seven, since the night of the High Water."
    "I've seen a hundred of them. The old woman on Tallow Stair who falls every night at a quarter past one. The dockhand at the coal wharf who argues with no one until the argument wins. A girl on the Sluice Bridge who drops a lantern at four and spends the next ten minutes looking for it."
    "You don't touch them. You let them finish. You drink your tea."
    "The courier reaches the middle of the bridge and looks over his shoulder."
    "He has the face of a man who has realised that the footsteps behind him have stopped, and that this is worse."
    sor "Hey."
    "I say it to nobody, through glass, the way you talk to a radio."
    camera at cam_push(1.2, 1.2)
    "He turns and looks straight at the booth. Straight at me."
    play sting "audio/music/sting_count.ogg"
    "Echoes don't do that."

    $ menu_key = "pro_step"
    $ qa_mark("choice")
    menu:
        "Step into the echo.":
            jump pro_step_in
        "Stay in the booth.":
            jump pro_stay

label pro_stay:
    camera at cam_reset
    scene bg booth at bgc
    show rain_far
    show rain_glass
    with dissolve
    "I stay where I am. It's what the rules are for."
    "I lift my cup and keep my eyes on my tea, and across the canal a young man with eleven letters in his satchel runs out of bridge, and out of stairs, and out of time."
    "I don't watch the end. I've seen enough ends."
    "When I look up again at three minutes past three, the landing is empty, and the rain has found its old note, and something has changed that I can't name, the way a room changes when somebody in it has stopped pretending to be asleep."
    "He looked at me. Echoes don't look at anyone. I tell myself that twice and believe it neither time."
    "And because I'm already not keeping my eyes on my tea, I look at the pier instead. Which is how I see it."
    $ forecast = 0
    jump pro_forecast

label pro_step_in:
    # ======== SET PIECE ① FIRST STEP-IN ========
    camera at cam_reset
    scene bg booth at bgc
    show rain_glass
    "I put my hand flat on the window."
    show cut_hand at cutin(0.55, 1)
    play sound "audio/sfx/glass.ogg"
    "Cold.{w=0.4} Then not cold.{w=0.4} Then—"
    stop music
    stop amb
    scene white
    pause 0.08
    window hide
    scene bg canal_night at bgc
    show rain_near
    camera at cam_run
    with flash
    play echo "audio/music/echo_layer.ogg" volume 0.6
    $ fight_start()
    $ stem("perc", 0.7, 0.2)
    play sound "audio/sfx/heartbeat.ogg" loop
    nvl clear
    nv "—the booth is gone and I am running."
    nv "My lungs are somebody else's, and smaller than mine."
    nv "My legs are somebody else's, and faster."
    nv "In my satchel are eleven letters and a pear. I know about the pear the way you know about your own teeth."
    $ qa_mark("nvl")
    nvl clear
    nv "Behind me, nothing."
    nv "That's the problem."
    $ stem("str", 0.8, 1.5)
    nv "He was there at the arcade. Tall, in a grey coat, with a voice like a clerk reading out a sum."
    nv "{i}Excuse me. Would you have the time?{/i}"
    nv "And I laughed, and checked my watch, and he said {i}thank you{/i} very politely and took my wrist—"
    nvl clear
    nv "My wrist hurts."
    show cut_wrist at cutin(0.45, -1)
    with redflash
    pause 0.6
    nv "Two neat marks above the watch strap. Around them the skin is not bleeding. It's {i}draining{/i}, the way a tide goes out."
    nv "I can feel minutes leaving me. Not blood. Minutes. A slack grey hollowness where the last quarter of an hour ought to be, like a page torn out of a ledger."
    $ stem("lead", 0.9, 1.0)
    nvl clear
    nv "I run."
    nv "The bridge ends at the canal stair. Below it the water is running hard toward the harbour, and I know (the courier knows, from a story his grandmother told him in a kitchen that smelled of bread) that {i}they can't cross running water, they can't, they can't.{/i}"
    nv "So I take the stairs three at a time and throw myself at the old ferry landing, where a boat is always moored."
    nv "Always—"
    nvl clear
    $ stem("perc", 0.0, 0.2)
    $ stem("str", 0.0, 0.2)
    $ stem("lead", 0.0, 0.2)
    stop sound
    camera at cam_reset
    nv "There is no boat.{w=0.8}"
    $ renpy.music.set_volume(0.3, 1.0, channel="echo")
    nvl clear
    camera at cam_whip(-700, 0.28)
    scene bg pier_nine at bgc
    show rain_far
    with hardcut
    nv "Across the water there is a booth. A light. A clerk with a kettle, his head bent over a cup, not looking at the water."
    nv "Oh."
    nvl clear
    nv "It's me."
    nv "Not tonight's me. Me six nights ago, on the night this really happened, following Dace's rule like a good clerk."
    nv "The courier wasn't looking at me just now. He was looking at {i}him{/i}: the last light on the canal, the last ferry of the night moored on the wrong side of the water, and a man in a green coat who never once looked up."
    nv "I didn't look up. I remember that night. I remember the tea."
    nvl clear
    $ fight_stop(0.2)
    scene bg canal_night at bgc
    show rain_far
    camera at cam_tilt_up(300, 2.4)
    show crane at sp_far(0.52)
    with flash
    nv "On the stairs above, the grey coat."
    play sting "audio/music/sting_count.ogg"
    nv "He comes down slowly.{w=0.6} There's no hurry.{w=0.6} His footsteps make no sound either."
    $ qa_mark("sp1")
    nvl clear
    window show
    cr "Thank you. For waiting."
    cr "It's so rare, these days, to meet a man who keeps proper time."
    $ clue(11)
    jump pro_choice_hold

label pro_choice_hold:
    $ retry_label = "pro_choice_hold"
    camera at cam_push(1.14, 6.0)
    scene bg canal_night at bgc
    show rain_far
    show crane at sp_far(0.52)
    if not renpy.music.is_playing(channel="echo"):
        play echo "audio/music/echo_layer.ogg" volume 0.3
    "The courier's watch says 02:59."
    "The courier died at three. I know that the way I know about the pear."
    $ menu_key = "pro_hold"
    menu:
        "Let go.":
            jump pro_let_go
        "Hold on. I want to see his face.":
            jump be01

label be01:
    "I hold on."
    "It seems very important, with a clarity that doesn't feel like mine, that {i}someone{/i} sees his face. The courier never did. He'll die not knowing, every night, forever. If I stay one second longer—"
    "The man in the grey coat takes the courier's wrist again, gently, the way you would lift a teacup."
    "I see his face."
    camera at cam_desat
    stop echo
    play sound "audio/sfx/bell_far.ogg"
    "{cps=14}I would describe it to you. But at three o'clock the courier's watch stops, and the courier's heart stops, and an echo cannot tell the difference between the man it remembers and the man who happens to be wearing it.{/cps}"
    camera at cam_reset
    scene bg booth at bgc
    show rain_glass
    camera at cam_desat
    with slowfade
    "They found the night clerk of Pier Nine in his booth at dawn. He was sitting upright with a cold cup of tea in his hand, two small marks on his wrist, and no water in his lungs at all."
    "The kettle was still warm."
    "{i}Echo: night clerk, Pier Nine. Replays nightly, 02:00 to 03:00.{/i}"
    "{i}He spends the first fifty-one minutes drinking tea.{/i}"
    "{cps=10}{i}He never looks up.{/i}{/cps}"
    call badend("BE01")
    return

label pro_let_go:
    "I let go."
    "It's the hardest thing I have ever done with my hands, and my hands aren't even in it. The courier falls away from me like a coat slipping off a hook: eleven letters, a pear, a grandmother's story that turned out to be true."
    stop echo fadeout 3.0
    camera at cam_pull(1.06, 3.0)
    scene bg booth at bgc
    show rain_far
    show rain_glass
    with flash_long
    play music "audio/music/booth_night.ogg" fadein 3.0
    play amb "audio/sfx/amb_rain_harbour.ogg" fadein 2.0
    show screen clock("02:59")
    "The cold of the window comes back into my palm and I'm in the booth, and the kettle is ticking as it cools."
    "Across the canal, on the landing with no boat, the courier stands and waits for the minute he has waited for every night for six nights. I don't watch. I owe him that much, and I owe him more than that, and I don't know yet how much more."
    "I lose something, though. I always do."
    "I reach for what I had for dinner and find a smooth, blank place where it used to be, like a stair that isn't there in the dark. An hour of mine has gone into the water to pay for a few minutes of his."
    $ drowned += 1
    $ forecast += 1
    $ clue(4)
    "{font=fonts/IBMPlexMono-Regular.ttf}{size=20}{color=#d9b26a}−1 hour   (drowned [drowned]){/color}{/size}{/font}"
    "That's the price. It has always been the price. Most nights I can even tell myself it's fair."
    "I pour the tea away. I don't look at the water."
    "I look at the pier instead, which is how I see it."
    jump pro_forecast

label pro_forecast:
    show screen clock("03:12")
    camera at cam_reset
    scene bg pier_nine at bgc
    show rain_far
    with dissolve
    "Bollard Nine, at the end of the boards, where the night ferry ties up. Someone is lying beside it."
    "I know he isn't real before I know anything else. The rain goes into his coat and doesn't come out. His boots point at the sky."
    show forecast_body at Transform(xalign=0.55, yalign=0.86, alpha=0.6) with dissolve
    "And he's wearing my coat: the green one with the brass ferry-company buttons, and the left cuff I scorched on the kettle in October."
    play sting "audio/music/sting_count.ogg"
    show ione as ione_echo at Transform(xalign=0.66, yalign=1.0), ghost
    with dissolve
    "Above him stands a woman with a lance."
    "It's a whaler's lance, long and barbed, with a coil of line at her hip. Her hair is plastered black against her neck. Her eyes, even through the rain, are the amber of a lamp turned down low."
    show cut_eyes at cutin(0.3, 1)
    "And she's looking down at him, at {i}me{/i}, with an expression I have never seen on anyone's face, and I have seen a great many faces in their last hour."
    camera at cam_push(1.25, 6.0)
    "It looks like grief."
    "It looks like {i}finally{/i}."
    $ clue(7)
    stop music fadeout 2.0
    "The echo shivers at its edges the way they all do. In the shiver I read the time off the dead man's wrist. My wrist. My watch, the cheap one with the scratched face."
    "{size=40}03:12.{/size}"
    "And beneath it, the date. That is the part that matters, the part an echo of the dead should never, ever be able to show."
    $ qa_mark("forecast")
    "{cps=16}Seven nights from now.{/cps}"
    window hide
    play music "audio/music/main_theme.ogg" noloop
    play sound "audio/sfx/bell_far.ogg"
    hide screen clock
    scene black with slowfade
    camera at cam_reset
    show screen chapter_card("", "THE DROWNED HOUR", "")
    pause 5.0
    hide screen chapter_card with slowfade
    hide screen placeholder_note
    jump ch1
