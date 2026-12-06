## THE DROWNED HOUR · Prologue "Overtime" (Night 0)
## Set piece ① First Step-In. Bad end 01. Clues planted: 1 drawer rules, 3 scorched cuff, 4 blank places,
## 5 Dace left the week I joined / oars, 7 "grief… finally", 11 "keeps proper time", 16 mother never found.

label main_menu:
    if DH_QA in MENU_MARKS:
        $ dh_qa_seed()
    if DH_AUTOPLAY or (DH_QA and DH_QA != "title" and DH_QA not in MENU_MARKS):
        return
    play music config.main_menu_music fadein 2.0 if_changed
    $ renpy.call_screen("main_menu")
    return

label start:
    if DH_QA == "menus":
        $ dh_qa_seed()
        show screen qa_menus_go
    if DH_AUTOPLAY:
        $ dh_autoskip = True
        $ _preferences.skip_unseen = True
        $ _preferences.skip_after_choices = True
        $ config.skip_delay = 1
        $ config.skipping = "fast" if DH_QA else "slow"
    stop music fadeout 1.5
    $ fight_stop(0.5)
    camera at cam_reset
    scene black
    if DH_AUTOPLAY in AUTOSTART or DH_START:
        # QA harness: start at a later night with the stats a Night 1 path would leave
        python:
            _dh_lbl, _dh_seed = AUTOSTART.get(DH_AUTOPLAY, (DH_START, _N1_IONE))
            for _k, _v in _dh_seed.items():
                setattr(store, _k, _v)
        jump expression _dh_lbl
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
    show fg_window at fgpan
    camera at cam_push(1.04, 20.0)
    with slowfade
    show screen clock("02:40")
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
    "At this hour Pier Nine belongs to me and the cat. The last of the night crowd went over on the 02:20: a pair of dockers asleep on each other's shoulders, a woman carrying a cake in a hatbox like a bomb."
    "The 03:00 is moored at the end of the boards with her lamps turned low, waiting for anyone who still needs to be somewhere."
    "Ballast is asleep on the ticket punch. Ballast is the terminal cat. He came with the booth, like the kettle and the rules, and he is the only one of the three that has ever bitten me."
    "My coat is hanging off the back of the chair to dry: green wool, brass ferry-company buttons, the left cuff scorched brown where I knocked it against the kettle in October."
    "I don't remember doing it. I remember that it was the kettle. That's not the same thing, but in this job you learn to take what the night gives you and not count the change."
    $ clue(3)

    "The boathook stands in the corner behind me, where Dace left it: an ash shaft taller than I am, gone dark and smooth where hands have held it, an iron hook and a spike at the business end, and the company's number burned into the wood under the collar. {i}P9{/i}."
    "Company Regulation Fourteen, framed on the wall above it, says the night clerk shall carry the boathook whenever he leaves the booth after dark."
    "I always thought it was about drunks. Pier Nine has a long history of men who believed they could step from the boards to a moving ferry, and a shorter history of men who could."
    "I've used the hook twice in a year: once for a lady's hat, once for Ballast, who has never forgiven either of us."
    "I take it with me when I lock up anyway. Regulation Fourteen. It's not as if anybody checks. It's that the walk home feels shorter with something in my hand that's taller than I am."
    "Across the canal, the lower wards are asleep on their second floors."
    "You can read the High Water on every house from here if you know how. A line of salt-stain at the height of a man's chest. Ground-floor windows bricked up, or boarded, or left open to the canal for the boats to tie up at."
    "Doors that open onto nothing, halfway up a wall, where a staircase used to come down to a street that isn't a street any more."
    "The lamplighters still do the canal lamps by hand, because the Office never found the money to run the gas back down to the water, so down here they still burn oil."
    "One of them goes past on the far towpath while I watch, a pole on his shoulder and a little lantern on the pole, and the lamps come on behind him one by one, as if he were sowing them."
    "He doesn't look at the water either. Nobody on the lower piers does, this winter. It's one of those things that has become a habit before anyone agreed to it."
    "In the window glass, over the canal, there's my own face: nineteen, tired, a collar that needs turning. Behind it, the clock on the booth wall, which I can read backwards without thinking about it now."
    "Twenty to three. Twenty minutes to the last sailing, and then the lamps, and the till, and the walk home."

    # ---- 02:44, the last fare ----
    show screen clock("02:44")
    play sound "audio/sfx/steps_boards.ogg"
    "At a quarter to three, footsteps on the boards. Real ones. The boards answer them, a hollow knock for every stride, the way they have answered every boot that ever came down Pier Nine."
    "I didn't know until this year that I listen for that. I do. It's the first thing I listen for."
    "A tidewarden comes out of the rain with her hood up and her bell held flat against her hip so it won't ring. Harbourmaster's Office: oilskin cape, brass whistle, a boathook over one shoulder like a fishing rod she has given up on."
    "She's young. Younger than me. The rain runs off the peak of her hood in a single silver string."
    tw "One for the three o'clock. Stockade Quay."
    sor "One silver, two copper."
    tw "Board says {i}as the clerk sees fit{/i}."
    sor "The clerk sees fit to charge one silver, two copper."
    "She snorts and counts it out onto the brass tray under the glass: a silver bit worn smooth as a pebble, and two coppers gone green at the edges."
    play sound "audio/sfx/coin.ogg"
    "I pick them up the way I pick up every coin after midnight. Not looking at them. Weighing them with the pads of my fingers."
    "Cold. Wet and cold, the way coins ought to be in December. I drop them in the drawer, on top of Dace's rule, and punch her ticket. Ballast opens one eye at the noise of the punch and shuts it again in disgust."
    tw "You're the clerk who never rings."
    sor "I'm the clerk who's never needed to."
    tw "Deputy Calloway's orders: anything on the water, you ring the booth bell three times and you stay in the booth. There's a bell on every booth on the lower piers, and only one that's never been pulled."
    show insert bell_rope with insert_in
    show insert_dim
    "She nods past me at it. A brass bell on an iron bracket above the window, its rope coming in through a hole in the frame and tied off on a cleat by my elbow so the wind can't play it."
    hide insert_dim
    hide insert bell_rope with insert_in
    "There's verdigris on the knot. I've never touched it."
    tw "Deputy Calloway's orders, from this week. Anyone on the boards after midnight sees anything they don't like the look of, they pull that rope and keep pulling. Someone'll come."
    sor "Anything?"
    tw "Anything."
    "She says it carefully, like someone handing over a parcel that somebody else has wrapped."
    sor "This is about the courier."
    "It was in the {i}Lampwick Gazette{/i} last week, at the bottom of page three, under a notice about the price of lamp oil. {i}Young man drowned at the Lampwick landing. Believed to have slipped.{/i}"
    "I read it on the noodle barge at breakfast. I thought: the Lampwick landing is just across the water from me. Then I thought about my noodles."
    tw "It's about the stairs. Office wants the canal stairs walked every hour till dawn, and there aren't enough of us to walk them, so here I am, walking them. And here I am going home."
    tw "Slipped, the Gazette said. Lot of people slipping this winter."
    "She doesn't say anything else, and she doesn't need to. In the lower wards you don't ask why, and you especially don't ask a tidewarden, in case she tells you."
    "She looks out past me at the canal: the black water, the bridge, the empty landing on the far side."
    tw "Don't know how you stand it. Sitting out here all night, looking at that."
    sor "I don't look at it. I keep my eyes on my tea."
    "She laughs, short and surprised, and the bell at her hip gives one small chink before she can catch it. We both go still. Nothing answers."
    tw "Good tea?"
    sor "Terrible."
    tw "Best kind."
    play sound "audio/sfx/steps_boards.ogg"
    "She takes her ticket and goes down the boards to the 03:00, and her steps knock all the way to the gangplank, every one of them answered."
    "The ferryman hands her down under the awning. Her lamp goes into the cabin and turns small and gold behind the steamed glass. The ferry rocks once under her weight and settles, and I pour another cup, and that's the last fare of the night."
    "I sell forty a night, give or take. You'd think I'd remember them. I remember the coins."

    # ---- 02:51, the courier ----
    show screen clock("02:51")
    stop music fadeout 4.0
    "At nine minutes to three, the rain changes key."
    "I can't tell you how. It's the kind of thing you only notice when you've listened to it every night for a year. A note drops out. The harbour holds its breath, very slightly, like someone who has heard a step on the stair."
    camera at cam_whip(-420, 0.5)
    play sound "audio/sfx/whoosh.ogg"
    scene bg canal_night at bgc
    show rain_far
    show courier at sp_far(0.38) as courier_far
    show rain_near
    with dissolve
    "The courier comes over the Lampwick Bridge at a run."
    "I know he isn't real before I know anything else about him. It isn't that he's pale or wet, or that the rain passes through him like a rumour through a crowd. He's none of those things. He's solid and red-cheeked, with a satchel bouncing on his hip."
    "What gives him away is the sound. His boots strike the bridge and the bridge says nothing back."
    "An echo."
    "Every death in this city leaves one: the last hour of a life, replayed every night at the place where it ended, at the time it happened, for anyone unlucky enough to see it. Most people can't. I've been able to since I was seven, since the night of the High Water."
    "I've seen a hundred of them. The old woman on Tallow Stair who falls every night at a quarter past one."
    "The dockhand at the coal wharf who argues with no one until the argument wins. A girl on the Sluice Bridge who drops a lantern at four and spends the next ten minutes looking for it."
    "You don't touch them. You let them finish. You drink your tea."
    "The courier reaches the middle of the bridge and looks over his shoulder."
    "He has the face of a man who has realised that the footsteps behind him have stopped, and that this is worse."
    sor "Hey."
    "I say it to nobody, through glass, as people talk to photographs."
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
    show fg_window at fgpan
    with dissolve
    "I stay where I am. It's what the rules are for."
    "I lift my cup and keep my eyes on my tea, and across the canal a young man with eleven letters in his satchel runs out of bridge, and out of stairs, and out of time."
    "I don't watch the end. I've seen enough ends."
    "When I look up again at three minutes past three, the landing is empty, and the rain has found its old note, and something has changed that I can't name, the way a room changes when somebody in it has stopped pretending to be asleep."
    "He looked at me. Echoes don't look at anyone. I tell myself that twice and believe it neither time."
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
    show rain_far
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
    nvl clear
    nv "Eleven letters for Marrow & Sons, bonded, every flap sealed in green wax. Two for the Exchange on Stockade Quay. One for a chandler on Saltpan Row. One for a widow on Heron Stair who tips in barley sugar and calls me {i}young Mercury{/i}, which I had to look up."
    nv "Bonded means that if a letter goes astray they take it out of my wages, and if I'm late they take it out of my pride. I've been bonded since the spring. I have never once been late."
    nv "The watch was my father's. It gains nothing and loses nothing. I set it every morning by the Exchange bell, and every morning it's already right, and every morning that pleases me more than it should."
    nv "The pear is from the fruit woman under the arcade, who gives one to the night boy because I remind her of somebody. I was saving it for the last stair."
    $ stem("str", 0.8, 1.5)
    nv "He was there at the arcade. Tall, in a grey coat, with a voice like a clerk reading out a sum."
    nv "{i}Excuse me. Would you have the time?{/i}"
    nv "And I laughed, and checked my watch, and he said {i}thank you{/i} very politely and took my wrist—"
    nvl clear
    nv "My wrist hurts."
    show cut_wrist at cutin(0.45, -1)
    with redflash
    play sound "audio/sfx/line.ogg" volume 0.6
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
    play sound "audio/sfx/whoosh.ogg"
    scene bg pier_nine at bgc
    show rain_far
    show rain_near
    show fg_lamp at fgpan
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
    show ferry_lamps at lampsdrift
    show rain_far
    show water_line at waterdrift(470)
    show sp1_reflect at reflect_bob(0.40, 500)
    show sp1_punt at punt_bob(0.40, 505)
    show lamp_glow at glow_at(0.325, 0.135, 0.8)
    show rain_near
    show fg_bollards at fgpan
    camera at cam_tilt_up(300, 2.4)
    with flash
    play sound "audio/sfx/impact.ogg"
    nv "On the water below the stairs, a punt. In it, under his own lamp, the grey coat."
    camera at shake_small
    play sting "audio/music/sting_count.ogg"
    with vpunch
    nv "He poles closer slowly.{w=0.6} There's no hurry.{w=0.6} The water makes no sound under him either."
    nvl clear
    show insert sp1_crane_close with insert_in
    play sound "audio/sfx/line.ogg" volume 0.6
    pause 1.0
    hide insert sp1_crane_close with insert_in
    window show
    camera at cam_slowpush(1.0, 1.10, 14.0)
    show bcrane smile at bust_in_left
    $ qa_mark("sp1")
    cr "Thank you. For waiting."
    camera at cam_pulse(1.05)
    play sound "audio/sfx/heartbeat.ogg"
    cr "It's so rare, these days, to meet a man who keeps proper time."
    $ clue(11)
    hide bcrane with dissolve
    jump pro_choice_hold

label pro_choice_hold:
    $ retry_label = "pro_choice_hold"
    camera at cam_push(1.14, 6.0)
    scene bg canal_night at bgc
    show ferry_lamps at lampsdrift
    show rain_far
    show water_line at waterdrift(470)
    show sp1_reflect at reflect_bob(0.40, 500)
    show sp1_punt at punt_bob(0.40, 505)
    show lamp_glow at glow_at(0.325, 0.135, 0.8)
    show rain_near
    show fg_bollards at fgpan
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
    hide screen clock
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
    show fg_window at fgpan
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
    "{font=fonts/IBMPlexMono-Regular.ttf}{size=24}{color=#d9b26a}−1 hour   (drowned [drowned]){/color}{/size}{/font}"
    "That's the price. It has always been the price. Most nights I can even tell myself it's fair."
    "I pour the tea away. I don't look at the water."
    jump pro_forecast

label pro_forecast:
    # ---- 03:04, closing up ----
    show screen clock("03:04")
    camera at cam_reset
    scene bg booth at bgc
    show rain_far
    show rain_glass
    show fg_window at fgpan
    with dissolve
    "The 03:00 has gone. I watch her lamps shrink down the harbour toward Stockade Quay until the rain closes over them like a lid."
    "Closing up takes eleven minutes. I know because I've done it three hundred and some nights, and Dace did it for eleven years before me, and nobody in all that time has found a way to make it take ten."
    "Takings out of the drawer. Silver in the canvas bag, copper in the leather one. Forty-one fares in the tide-ledger, in the column marked RECEIVED. One cake in a hatbox, not charged."
    play sound "audio/sfx/paper.ogg"
    "Then the column marked REMARKS, where the clerk writes down anything the Company ought to know about the night."
    "The pen hangs over it. The nib gathers a bead of ink and holds it, the way the harbour held its breath at nine minutes to three."
    "{i}02:51 to 02:59. A man who died on the Lampwick landing six nights ago looked at me tonight.{/i}"
    "I don't write that. The Company doesn't want to know it. Nobody wants to know it, which is a rule as well, the first one anybody in the lower wards ever learns."
    "{font=fonts/IBMPlexMono-Regular.ttf}{size=24}REMARKS: Rain. Nothing to report.{/size}{/font}"
    "The column above my entry says the same thing all the way up the page, night after night. {i}Rain. Nothing to report.{/i} It's the most honest lie on the harbour. Everybody who has ever sat in this chair has told it."
    "Ballast gets up, turns round twice on the ticket punch, and sits facing the window with his tail wrapped over his feet. His ears go flat."
    "He's looking at the pier."
    "Cats are supposed to see the drowned. Everybody's grandmother says so. In a year Ballast has never looked at a single echo. He looks at my sandwiches, at the kettle, at the door when it's time for his fish."
    "He has never looked at the water like this."
    "Lamp down. Kettle off the ring. Coat on: still damp at the shoulders, the scorched cuff stiff against my wrist."
    "The boathook out of its corner, because Regulation Fourteen says so and because the pier is long."
    "Last of all, the chain. There's one across the head of the boards when the ferries stop, so that nobody drunk walks off the end of Pier Nine looking for the 03:00. Someone has to go out in the rain and hook it, and the someone is me."
    play sound "audio/sfx/door.ogg"
    scene bg pier_nine at bgc, desat_bg
    show rain_far
    show rain_near
    with dissolve
    play sound "audio/sfx/steps_boards.ogg"
    "My boots on the boards. Every step answered."
    "I catch myself counting them, for no reason, like counting change twice in a strange shop."
    "The chain is cold and heavy and smells of the harbour. I hook it. I turn to go back to the booth."
    "And because Ballast was looking, I look at the pier."
    show screen clock("03:12")
    "Bollard Nine, at the end of the boards, where the night ferry ties up. Someone is lying beside it."
    "I know he isn't real before I know anything else. The rain goes into his coat and doesn't come out. His boots point at the sky."
    show forecast_comp at fc_drift(0.0, -80.0, 16.0)
    show rain_near
    show fg_bollards at fgpan
    with dissolve
    "And he's wearing my coat: the green one with the brass ferry-company buttons, and the left cuff I scorched on the kettle in October."
    play sting "audio/music/sting_count.ogg"
    show forecast_far at fc_drift(0.0, -40.0, 16.0) behind forecast_comp
    with dissolve
    "Above him stands a woman with a lance."
    "It's a whaler's lance, long and barbed, with a coil of line at her hip. Her hair is plastered black against her neck. Her eyes, even through the rain, are the amber of a lamp turned down low."
    show cut_eyes at cutin(0.3, 1)
    play sound "audio/sfx/line.ogg" volume 0.6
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
    jump ch1
