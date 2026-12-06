## THE DROWNED HOUR · Chapter 2 "Settling", part B: the shift.
## The Sodden bow again (clue 15); Ione at midnight explains the rules (Almanac pages 1 and 2) and why the forecast
## can't be killed early; the tidewarden bells (clue 19); the bite (gated on ione_trust); the oars at 02:00 (BE05).

label ch2_shift:
    camera at cam_reset
    scene bg canal_night at bgc
    show rain_far
    camera at cam_push(1.06, 14.0)
    with slowfade
    show screen clock("21:48")
    play amb "audio/sfx/amb_rain_harbour.ogg" fadein 3.0
    "The walk to Pier Nine takes eleven minutes if I go by the Tallow stair, and I go by the Tallow stair because it's the way I've always gone, and because tonight I want to look at it."
    "It's an ordinary stair. Twenty-two steps of green stone going down into the Cut, a rusted ring at the bottom for tying up, a high-water stripe halfway up the wall. Tomorrow night, if the {i}Gazette{/i}'s line holds, somebody will be standing at the foot of it."
    "On the far bank, the steps are full."
    show constable at sp_far(0.70) as sod1
    show cabman at sp_far(0.80) as sod2
    show courier at sp_far(0.88) as sod3
    "They are always there, the people on the drowned steps, though nobody else on the quay ever sees them: thirty or forty of them, men and women in clothes from before I was born, standing on the stone with the water to their ankles and never coming one step higher."
    "They don't look like echoes. Echoes do their hour and don't see you. These see me."
    "As I come level with them, they bow."
    camera at cam_pulse(1.04)
    play sound "audio/sfx/heartbeat.ogg" volume 0.6
    "All of them, together, a congregation rising. Not low. The small, exact bow a creditor's clerk gives across a counter to a man who is good for the money."
    $ clue(15)
    "I've had it every night since the autumn. I used to tip my hat back. Tonight I don't, and I notice that they wait, still bowed, until I've passed the last of them, and only then straighten, all at once, like a field of reeds when the wind drops."
    "There's an old woman at the front in a lock-keeper's coat with brass buttons. She keeps her eyes on me all the way down the quay."
    hide sod1
    hide sod2
    hide sod3
    with dissolve
    hide screen clock
    jump ch2_booth

label ch2_booth:
    scene bg booth at bgc
    show fg_window at fgpan(1.0)
    camera at cam_push(1.04, 18.0)
    with dissolve
    show screen clock("22:00")
    play music "audio/music/booth_night.ogg" fadein 3.0 volume 0.55
    "The booth smells of kerosene and wet wool and the tea from last night, which nobody has washed out of the pot, because nobody else works here."
    "Ruth's handwriting is on the shift sheet: {i}Night clerk to report any approach by persons unknown. Wardens on the half-hour. R.C.{/i} Underneath, smaller, in pencil: {i}Lock the booth door, Sorin. I mean it.{/i}"
    "I lock the booth door. I unlock it again, because the ten-forty from Gannet Lock still wants its tickets, and a locked booth is a booth with no reason to be on the pier."
    "Ten-forty: three tickets, a soldier and two schoolteachers. Eleven-ten: the market women with their empty baskets. Eleven-thirty: the drunk with the violin, who pays in coppers and plays me a jig through the glass, badly, and goes home happier than I've ever been."
    play sound "audio/sfx/bell_far.ogg"
    show tidewarden at sp_far(0.66) with dissolve
    "Wardens on the half-hour. Two of Ruth's tidewardens come down the boards in their oilskins, swinging the brass hand-bells that tell the stairs the water's level, and one of them raps on my glass."
    tw "All quiet, clerk?"
    sor "All quiet."
    tw "Captain says if you see the woman with the spear, you're to ring the pier bell and get under the counter. In that order."
    sor "What if I see the spear first?"
    "He doesn't laugh. He walks on up the pier, ringing, and the bell goes from stair to stair down the Cut, each warden answering the one before, until it's too far off to hear."
    hide tidewarden with dissolve
    "The clock over the booth says eleven fifty-eight. I put the kettle on."
    hide screen clock
    jump ch2_ione_rules

label ch2_ione_rules:
    show screen clock("00:04")
    play sound "audio/sfx/kettle.ogg" volume 0.6
    "When I turn round with the cups, there's a woman sitting on the ticket counter on the outside of the glass, with her back to me and her boots hanging over the boards."
    "I didn't hear her come. Nobody ever hears her come."
    scene bg pier_nine at bg_still
    camera at cam_push(1.08, 12.0)
    with dissolve
    show bione at bust_in_right
    io "You made two cups."
    sor "I always make two. The second one's for the ten-forty, who never wants it."
    io "Liar."
    "She takes it, though. She holds it with both hands and doesn't drink, just holds it, for the heat. Her face in the lamplight is the face from the gantry, all bone and patience, with the two long teeth hidden behind a mouth that has learned to keep them hidden."
    "On the cord round her neck, the brass watch with the starred glass. Its hands still say eleven minutes past three."
    if ch1_choice == "ione":
        io "You came after me last night. After the gantry. Nobody's done that in a while."
        sor "You dropped your watch on the girder. I thought you'd want it back."
        io "I didn't drop it."
        io "I wanted to see if you'd pick it up, or pocket it. You picked it up and held it out on your open hand, flat, a man feeding a horse. Sit down, clerk. I'll tell you what you've been walking past."
    else:
        io "You ran to the barge last night. Good. You should do that more."
        io "But you've been to the Gazette board, and you've got that face. The face people get before they do something brave and stupid. So sit down, clerk, and I'll tell you what you've been walking past, and then you can decide how stupid to be."
    "I sit down on my side of the glass. She talks. I'm a clerk, so I write it down."
    show insert almanac_page with insert_in
    show insert_dim
    play sound "audio/sfx/paper.ogg"
    "{i}Every death in this city leaves an echo,{/i} she says, {i}an hour long, replayed every night where it happened, at the same time on the clock.{/i} Only the tide-marked see them. The Office trains its reckoners to. Her kind can smell them, the way you smell bread."
    "{i}You can step into one,{/i} she says. {i}You know that. It costs you an hour of yourself, every time. Stay in past the minute they died and you die with them. You know that too.{/i}"
    "{i}There are two ways an echo ends. Somebody settles it, as you did today with your baker. Or somebody wears it.{/i}"
    sor "Wears it."
    io "Drinks it. Like a coat. You put on a dead woman's hour and you can do what she could do. Play her piano. Pick her locks. Swim, if she could swim. The echo's gone for good after. Nobody can settle it, ever."
    $ almanac_unlock(1)
    hide insert_dim
    hide insert almanac_page with insert_in
    io "Crane wears them. He's worn hundreds. That's why he can do what he does."
    sor "And you?"
    "She looks at the tea."
    io "I don't wear the dead. I'd rather be hungry."
    show bione hungry at bust_right
    "Then she tells me what she is, plainly, a doctor who has been asked for the truth and thinks you can take it."
    io "One. While the account is open, some people who die badly don't finish. The heart stops on the minute. The rest of us goes on, carrying the watch that stopped with us. Break the watch and we finish dying, all at once, as we were meant to."
    sor "The account. What account?"
    io "Later. Two. No breath, no footsteps, no echo of our own. Running water stops us unless we're carried: a ferry, a bridge built before the flood, a living back. No vessel without a punched ticket. Warm coins are our money."
    io "Three. Every dawn costs an hour. If we can't pay it, we salt."
    "She doesn't explain {i}salt{/i}, and I find I don't want her to."
    sor "How do you pay?"
    io "Minutes. Out of the blood. A bite takes minutes out of a living person. A sip out of a cup. They don't miss them. Usually."
    $ almanac_unlock(2)
    "She says it to the cup, and puts the cup down very carefully on the counter, untouched."
    show bione at bust_right
    jump ch2_forecast_talk

label ch2_forecast_talk:
    scene bg pier_nine at bg_still
    show bione at bust_right
    "Then I ask the question I've been holding since the bollard."
    sor "The thing in my coat. The forecast. If it's coming in five nights, can you kill it first? Tonight. Before it's finished."
    "She shakes her head before I've finished the sentence."
    io "It isn't a thing. It's an hour, waiting to happen. It's {i}your{/i} hour."
    io "An hour's like a full glass. You can drink it, or you can wait for it to be poured. If you smash it before it's poured, it doesn't go away, clerk. It goes everywhere. Early or late, it spills."
    sor "Spills on what?"
    io "On whatever's nearest. On this pier. On the people at the foot of the Tallow stair, and the Cooper's Stair, and all the stairs above it." 
    "The {i}Gazette{/i}'s dotted line, walking down the Cut, one stair a night. Like water in a funnel, I think, faster the closer it gets to the neck."
    io "So no. I don't kill it early. I wait for it, and I'm standing in the right place when it comes, with the lance, and the line, and—"
    play sound "audio/sfx/bell_far.ogg"
    show bione hungry at bust_right
    camera at shake_small
    "Up the pier, the half-hour bell. One of Ruth's wardens, ringing for the stairs."
    "Ione flinches."
    "Not a small flinch. Her whole body goes tight, as if somebody had struck a tuning fork inside her ribs, and her hand goes to the watch on its cord and closes round it. The next stair answers, and she flinches again. Then the next."
    $ clue(19)
    "I count six bells down the Cut. She flinches at every one, and at the last she has her eyes shut."
    sor "They hurt you."
    io "They {i}count{/i} me."
    "She opens her eyes and doesn't explain that either."
    show bione at bust_right
    jump ch2_bite

label ch2_bite:
    scene bg booth at bg_still
    camera at cam_push(1.1, 6.0)
    show bione hungry at bust_right
    # round 4 (SOUND 03 fallback): the bite is not under the booth loop
    stop music fadeout 3.0
    play echo "audio/music/echo_layer.ogg" fadein 3.0 volume 0.4
    show screen clock("00:51")
    "She's shaking again. It's the gantry shake, the not-cold one, and this time she doesn't hide it, because she's been talking for an hour and there's nothing left over to hide it with."
    "Every dawn costs an hour, she said. If they can't pay, they salt."
    "I think about tomorrow's dawn coming up over the Cut, and the woman on the other side of the glass not being able to pay for it."
    "My cuff is already up. I don't remember doing that."
    io "Put your cuff down."
    sor "You'll salt."
    io "I've been hungry before. Put it {i}down{/i}, clerk."
    $ retry_label = None
    $ menu_key = "ch2_bite"
    menu:
        "Unlock the booth door and hold out your wrist.":
            jump ch2_bite_give
        "Ask her first what it will cost you.":
            $ ione_trust += 1
            jump ch2_bite_ask

label ch2_bite_ask:
    sor "Tell me what it costs. Not minutes. What it {i}costs.{/i} Then I'll decide."
    "That stops her shaking for a moment. She looks at me with something close to surprise. Nobody has taken off his hat to her in a very long time."
    io "Nobody asks."
    io "Minutes, from you. You've got a lot of them. But when I drink from someone, I get the last thing in the blood. Whatever you were doing, the last tune you hummed, the last face you looked at kindly. It comes to me and it doesn't stay with you."
    io "I'll take as little as I can. I won't take any face. That's the deal I can offer. It's not a good one."
    sor "It's better than the Tally's."
    io "Everything is better than the Tally's."
    jump ch2_bite_give

label ch2_bite_give:
    play sound "audio/sfx/door.ogg"
    "I unlock the booth door. The cold comes in with the rain, and she doesn't."
    "She waits on the threshold the way the people on the drowned steps wait at the waterline, for long enough that I understand she's waiting to be asked."
    $ dh_setpiece = True
    $ qa_mark("bite_1")
    sor "Come in, then. Before the one o'clock boat sees."
    show bione hungry at bust_center
    camera at cam_push(1.1, 2.5)
    show insert ione_kneel with insert_in
    $ qa_mark("bite")
    $ qa_mark("bite_2")
    "She kneels on the boards of the booth, so that her head is lower than my hand, and takes my wrist in both of hers. Her fingers are cold all the way through, river-cold, cold the way stone is in a crypt."
    "She turns my hand over and looks at the blue lines under the skin, and her face does something I've never seen a face do: it looks grateful and ashamed at once, completely, with nothing held back."
    show insert bite with insert_in
    show insert_dim
    play sound "audio/sfx/heartbeat.ogg"
    camera at cam_pulse(1.06)
    pause 2.0
    $ qa_mark("bite_3")
    if ione_trust >= 1:
        "It doesn't hurt the way I thought it would. There's a pressure, then a cold that goes in at a point and spreads, ink in water, and I feel my pulse turn round and go the other way, toward her."
        "She drinks the way you drink from a stream with your hands: carefully, so as not to muddy it. She stops long before she has to. I feel the moment she makes herself stop, a pull and then a letting go, like a fish deciding not to take the hook."
        $ hunger = max(0, hunger - 2)
    else:
        "It hurts. It hurts the way a cold key hurts when you grip it too long, and then worse, a hard cold pull that goes right up my arm into my shoulder, and the pulse in my wrist turns round and goes the wrong way, toward her, fast."
        "She takes too much. I can feel it: the minutes going, a whole handful of them, spilling. I can feel her know it, and try to stop, and not stop, and then stop, all at once, with a sound like someone surfacing from deep water."
        $ hunger = max(0, hunger - 3)

    hide insert_dim
    hide insert bite
    with insert_in
    $ qa_mark("bite_4")
    play sound "audio/sfx/heartbeat.ogg" volume 0.5
    "And something goes with the blood."
    "This afternoon, on the deck of the {i}Patience{/i}, Abena was singing to the pot."
    "An old ferry song, a tune that went down and down and lifted at the end of every verse, and I was humming it on the way to the towpath and on the way to the pier and while I made the tea."
    "I try to hum it now, and there's nothing. I remember that there was a tune. I remember that I liked it. The notes have gone over to her side of the glass."
    show bione after at bust_center
    $ qa_mark("bite_5")
    camera at cam_reset
    "She sits back on her heels. There's colour in her face, faint, the colour of a lamp seen through fog. Her hands have stopped shaking."
    "Under her breath, without seeming to know it, she is humming a tune that goes down and down, and lifts."
    io "Thank you."
    $ dh_setpiece = False
    io "That's a good song. Whoever sang it to you liked you a great deal."
    sor "Abena. Tamsin's mother. She sings it to the pot."
    io "Then don't let her stop."
    "She stands, and she's herself again: tall, still, faintly offended by the weather. She steps back out into the rain and pulls the booth door shut behind her and leans on the counter outside the glass, and none of it happened, and she's only waiting for the one o'clock boat."
    if ione_trust >= 1:
        io "You asked first. I won't forget that. I don't forget much; it's the one thing I've got plenty of."
    else:
        io "Next time, clerk, you ask me what it costs before you hold out your arm. If you hand a hungry woman a whole loaf, she'll eat the whole loaf. That's not a compliment to either of you."
    hide screen clock
    jump ch2_oars

label ch2_oars:
    scene bg booth at bgc
    show fg_window at fgpan(1.0)
    camera at cam_push(1.05, 20.0)
    with dissolve
    show screen clock("01:58")
    stop music fadeout 4.0
    stop echo fadeout 3.0
    "Ione has gone up onto the gantry to watch the Cut. She says she'll see Crane coming a mile off. She says it as if she has never once been wrong about that."
    "It's two minutes to two. I pour the tea."
    "The drawer under the counter has the rules in it: a sheet of booth paper in a tidy clerk's hand, pinned to the wood with four rusted tacks, older than me. I've never needed to read them. I read them anyway, every night, like a prayer you say for the shape of it."
    "{font=fonts/IBMPlexMono-Regular.ttf}{size=24}{color=#d9b26a}After 2:00, keep your eyes on your tea.{/color}{/size}{/font}"
    show screen clock("02:00")
    play sound "audio/sfx/oars.ogg"
    "At two o'clock exactly, out on the black water past the end of the pier, I hear oars."
    "Long, slow strokes. The knock of wooden oars in iron rowlocks, the drip off the blades between strokes. It comes from the harbour side, where nobody should be rowing at two in the morning in December, and it comes closer."
    "I have heard it every night since I took this job."
    "I've never looked."
    $ retry_label = "ch2_oars"
    $ menu_key = "ch2_oars"
    menu:
        "Keep your eyes on your tea.":
            jump ch2_oars_tea
        "Look up, just once.":
            jump ch2_oars_look

label ch2_oars_tea:
    "I keep my eyes on my tea."
    "The oars come level with the end of the pier. They stop."
    "For the length of three breaths there's no sound but the rain on the booth roof and the creak of the boards, and the feeling I sometimes get on the Exchange ladder of somebody standing just behind my shoulder, reading what I'm writing."
    "Then the oars start again, and go on past, and fade into the harbour toward the sea wall."
    "The tea has gone cold in the cup. I drink it anyway, all of it, because it seems important to finish something."
    hide screen clock
    jump ch2_crane_comes

label ch2_oars_look:
    "I look up."
    scene bg harbour_night at bgc
    camera at cam_push(1.15, 6.0)
    with dissolve
    play sound "audio/sfx/oars.ogg"
    show dace at sp_far(0.88) as oarsman with dissolve
    "There's a rowing boat out past the end of the pier, a small clinker-built boat of the old Harbour Company type, painted black or so wet it looks black. One man at the oars with his back to me, in a tar-black oilskin with the hood up."
    "He rows as a clerk adds a column: steady, careful, every stroke the same as the last."
    "He doesn't turn round. But the boat stops, level with the pier, and the man at the oars sits very still with his blades held flat above the water, dripping, as if he's waiting for something."
    "I feel the edge of an echo, the cold unbroken surface of it, from forty yards away."
    $ menu_key = "ch2_follow"
    menu:
        "Look away. Go back to the tea.":
            jump ch2_oars_tea_late
        "Go down the pier steps toward him.":
            jump be05

label ch2_oars_tea_late:
    scene bg booth at bgc
    show fg_window at fgpan(1.0)
    with dissolve
    "I look down. It takes a great deal of doing. A boot coming out of mud."
    "The oars start again and go on past. When they've faded, I find my hands are flat on the counter on either side of the cup, pressing down, and there's a cold patch on the back of my neck that takes a long time to warm."
    "I've broken the oldest rule in the drawer, and nothing has happened. I don't believe that for a second."
    hide screen clock
    jump ch2_crane_comes

label be05:
    hide screen clock
    $ store.retry_label = "ch2_oars"
    play sound "audio/sfx/steps_boards.ogg"
    "I go out of the booth and down the pier, past Bollard Nine, to the iron steps at the end where the ferries tie up."
    scene bg harbour_night at bgc
    show dace at sp_center as oarsman
    with dissolve
    "The boat is waiting at the bottom step with its oars shipped. The oarsman still has his back to me. His oilskin is old Harbour Company issue, the kind they stopped making before I could walk, and there's a clerk's pencil behind his ear, a stub of it, chewed."
    "I know that pencil. I know the way it's been chewed."
    sor "Hello?"
    "He doesn't turn. He lifts one hand off the oar and points, without looking, to the empty seat in the stern."
    "I step down into the boat. It doesn't rock. It should rock; I'm not a light man and I've stepped into enough boats. It sits on the water as still as a drawing of a boat."
    play sound "audio/sfx/oars.ogg"
    "He rows. Out past the end of the pier, out past the ferry lamps, out into the open harbour where the sea wall is a long black line and the water is very cold and very deep."
    "Halfway to the wall, he ships his oars again, and turns round."
    camera at cam_push(1.3, 1.5)
    play sound "audio/sfx/heartbeat.ogg"
    "There's no face under the hood. There's water. A hood full of black water, holding its shape, the way a jug holds the shape of what's poured into it, and in the water, very far down, a small light like a lamp seen from the bottom of a well."
    oar "{i}Should've kept your eyes on your tea, son.{/i}"
    "It's a kind voice. It's the kindest voice I've ever heard."
    "The boat isn't a boat. It never was. I'm sitting on the surface of the harbour with nothing under me, and I can feel the cold of the water coming up through the seat of my trousers, through my coat, through me, and I don't go down. I just get colder."
    oar "{i}It's not rowing for you. It never was. You were supposed to let me go past.{/i}"
    play sound "audio/sfx/splash.ogg"
    camera at shake_small
    "Then the surface gives, all at once, the way ice gives, and the last thing I see as the water closes over me is the tar-black oilskin, rowing on toward the wall without me, steady and careful, every stroke the same as the last."
    camera at cam_reset
    call badend("BE05")
    return
