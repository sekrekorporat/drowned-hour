## THE DROWNED HOUR · Chapter 3 "The Gala" (Night 3), part C: Pier Nine, 01:00-03:00.
## Tamsin's second bowl (BE10 Terminal Hunger on the third skipped bowl of Nights 1-3), the lighterman's echo at 02:02
## (one optional step-in, and the current that carries a step-in down the funnel: BE08 Waterlogged at drowned >= 5),
## Ione and Tamsin on the pier together, Sorin partly learns he holds the hour, and the split at 03:00 (route lock).

default dh_drowned_before = 0
default dh_lock_seen = False

screen padlock_ticket():
    zorder 50
    frame:
        xalign 0.5 yalign 0.40 xsize 680 ypadding 22 xpadding 36
        background Frame("gui/namebox.png", 20, 9, 44, 9)
        vbox:
            spacing 8
            text "ROUTE TICKET · SHORELINE · LOCKED" font "fonts/IBMPlexMono-Regular.ttf" size dh_tsz(18) color "#3a2a10"
            text "Finish Undertow to open this crossing." font "fonts/CormorantGaramond-SemiBold.ttf" size 32 color "#1a1406"
            text "Every crossing goes both ways, eventually." font "fonts/CormorantGaramond-Italic.ttf" size dh_tsz(22) color "#4a3a20"

label ch3_booth_return:
    $ retry_label = None
    scene bg booth at bgc
    camera at cam_slowpush(1.0, 1.06, 20.0)
    with slowfade
    show screen clock("01:05")
    play amb "audio/sfx/amb_rain_harbour.ogg" fadein 3.0 volume 0.4
    play music "audio/music/booth_night.ogg" fadein 4.0 volume 0.5
    "The relief clerk is a boy from the Customs House with a cold and a library book. He has sold one ticket in four hours, to a drunk, and he has written it up in the ledger in a hand so neat it looks engraved."
    rel "There was a gentleman. About half eleven. Grey coat. He asked after his seat on Saturday. I said I didn't have the book for Saturday and he said that was quite all right, you'd know."
    sor "Did you let him in?"
    rel "In? Into the booth? Why would I let him into the booth?"
    sor "No reason. Good man. Go home."
    "He goes, sneezing, up the gantry steps with his book. I put the kettle on the stove and my hands round the kettle, and the cold in them doesn't move."
    show btamsin tired at bust_right with dissolve
    "Tamsin comes in five minutes later, out of the dark, still in her mother's green dress with my good coat over it, carrying a tin pail with a lid."
    t "Mama sent the late pot. She says you looked thin at the barge and she won't have it said that a man died on her account of being thin."
    "She takes the lid off. Noodles in the brown broth, a second egg, the green onions. The steam goes up past the departure board and fogs the 01:30 to the Stockade."
    jump ch3_noodles2_beat

label ch3_noodles2_beat:
    $ retry_label = "ch3_noodles2_beat"
    scene bg booth at bg_still
    camera at cam_reset
    show btamsin at bust_right
    t "Eat them. I mean it."
    $ menu_key = "ch3_noodles2"
    menu:
        "Eat them. All of them. Drink the broth from the bowl.":
            jump ch3_noodles2_eat
        "\"Later. I can't, Tam. Not tonight.\"":
            $ noodles_skipped += 1
            if noodles_skipped >= 3:
                jump be10
            jump ch3_noodles2_skip

label ch3_noodles2_eat:
    $ retry_label = None
    "I eat them, the second egg first, the way I did at nine when nobody could stop me. I drink the broth from the bowl, which Abena would slap my hand for, and Tamsin watches me with the face of an accountant watching a column come out."
    show btamsin grin at bust_right
    t "Good. Now you're a man with a future. I'll tell her you ate everything and said something nice about the star anise."
    sor "The star anise was very good."
    t "Too late, I've already made it up."
    jump ch3_booth_talk

label ch3_noodles2_skip:
    $ retry_label = None
    "I put the lid back on the pail. Tamsin watches me do it, and doesn't say anything, and that's worse than anything she could have said."
    t "That's two, Sorin. If you skip a third, I'm telling Mama, and Mama will come down here herself."
    sor "I know."
    t "She'll bring the big ladle."
    jump ch3_booth_talk

label ch3_booth_talk:
    show btamsin at bust_right
    show screen clock("01:30")
    "The 01:30 goes out on time, the {i}Constance{/i}, with three passengers and old Mr Kemp at the wheel. I punch three tickets. I watch her lamps go away toward the Stockade until the rain takes them."
    "When I turn round, Tamsin is sitting on the stool by the stove with her shoes off and her stockinged feet on the fender, looking at the departure board, and not at me."
    sor "Tam. Mrs Vane said: only something that has died can hold an hour."
    t "Mrs Vane says a great many things. She's paid to."
    sor "And she said the account closes where its holder stands, and that the only one on Pier Nine every night at three is me."
    t "She also said the oysters were honest. Did you believe that?"
    sor "I ate one. It was fine."
    t "Well, then."
    "She's trying to make me laugh. I can hear her trying, and I can hear what it costs her, and I don't laugh."
    sor "You said you knew some of it."
    t "I know some of it."
    sor "Tell me the some."
    show btamsin tired at bust_right
    "She takes a long time. She takes her pencil out from behind her ear, and looks at it, and puts it back."
    t "I've been doing a sum since I was twelve. Every year. It's not mine. I said I'd keep it for someone, and I've kept it. That's all I'll say, and I'm only saying it because you'll find out anyway and I'd rather you found out from me that I didn't lie to you."
    t "I didn't lie to you. I just didn't say. There's a difference, in my trade. There's all the difference."
    sor "Whose sum?"
    t "Ask me again on Saturday."
    "She says it the way Ione said it on the first night, almost to the word. I think they'd both hate to know that."
    jump ch3_pier_two

label ch3_pier_two:
    stop music fadeout 3.0
    scene bg pier_nine at bgc
    show rain_far
    camera at cam_push(1.05, 18.0)
    with slowfade
    show screen clock("01:52")
    play amb "audio/sfx/amb_rain_harbour.ogg" volume 0.45
    "At eight minutes to two I go out onto the boards, because that's where I'm supposed to be at two, and Tamsin comes with me in my coat."
    "The pier in the rain is the pier in the rain. The lamps on their posts, the bollards, the black water pushing at the piles. Bollard Nine at the end, which I don't look at."
    show bione at bust_left with dissolve
    "Ione is on the pier steps. Not on the gantry, where she's spent every night I've known her, a shape against the sky. On the steps, at the bottom, with the water touching the heels of her boots, as if she'd come up out of it."
    io "Clerk. Reckoner."
    show btamsin at bust_right with dissolve
    t "Leech."
    io "That's fair."
    "They look at each other across eight feet of wet boards. Neither of them moves. It's the first time I've had both of them on my pier at once, and I find that I'm standing exactly between them, as if somebody had measured it."
    io "You went to the Exchange."
    sor "You were at the window."
    io "I was. Crane was in that room. I can't go into that room; it's dry and it's warm and it's full of clocks. I watched him the whole time he was near you. If he'd put a hand on you I'd have come through the glass."
    t "That's touching. Is it in your contract?"
    "Ione doesn't look at me. She looks at Tamsin, a long level look, like someone reading the small print on a ticket they've already bought."
    io "You read it on me."
    t "On Monday morning. And every morning since."
    io "Then you know I can't tell you what's in it."
    t "I know you can't. I'm telling him that you can't. That's different."
    show bione soft at bust_left
    io "It is."
    "The rain comes down between them. I've watched this pier for four years and I've never seen it so still."
    io "He's finished, you know. Crane. He won't drown anyone tonight."
    sor "How do you know?"
    io "Because he has what he wanted. Four fresh echoes, down the Cut, one a night, the nearest at the foot of this pier. They'll stay fresh till Sunday. That's a ring, clerk. He's drawn his ring round the place, and now he waits for Saturday."
    t "Like a man laying a table."
    io "Like a man laying a table. Yes."
    jump ch3_lighterman

label ch3_lighterman:
    show screen clock("02:01")
    play echo "audio/music/echo_layer.ogg" fadein 2.0 volume 0.5
    "At a minute to two the cold comes off the water in a sheet."
    "I know this one. I've seen it every night since Sunday, and every night since Sunday I've kept my eyes on my tea."
    hide bione
    hide btamsin
    with dissolve
    show screen clock("02:02")
    show cabman as echo_lig at sp_far(0.62), ghost
    $ qa_mark("lighter")
    play sound "audio/sfx/steps_boards.ogg" volume 0.5
    "A man comes along the boards from the gantry end. A big man in a lighterman's jacket and a tall old hat gone soft with rain, with a boathook over his shoulder that isn't there, walking as men walk when somebody has called them by name from a long way off."
    "He passes the booth. He passes me. He doesn't look at me; echoes never look. He walks to the edge of the pier at the deep-water end, by Bollard Nine, where the steps go down into the black."
    "Two minutes past two. He went in off this pier on Sunday night, and they found him in the morning, standing upright on the bottom of the Cooper's Stair, a hundred and twenty yards away, with his hands at his sides."
    show bione at bust_left
    show cabman as echo_lig at sp_far(0.62), far_dim
    io "Don't."
    show btamsin at bust_right
    t "He might as well look. He's seen everything else tonight."
    "I'm not going to step in. I'm going to keep my eyes on my tea. And then the lighterman stops at the top of the steps and turns his head, slowly, not toward me. Toward the booth. Toward the lit window, where the kettle is."
    "Echoes never look. I've told myself that for four years. He's looking."
    hide bione
    hide btamsin
    with dissolve
    jump ch3_stepin_beat

label ch3_stepin_beat:
    $ retry_label = "ch3_stepin_beat"
    $ dh_drowned_before = drowned
    scene bg pier_nine at bg_still
    show rain_far
    camera at cam_reset
    # the echo stands clear of the choice buttons (x <= 0.20) while the menu is up
    show cabman as echo_lig at sp_far(0.16), ghost
    $ menu_key = "ch3_stepin"
    menu:
        "Keep your eyes on the booth window. Let him go down the steps.":
            jump ch3_stepin_no
        "Step in. Find out what he's looking at.":
            jump ch3_stepin_yes

label ch3_stepin_no:
    $ retry_label = None
    show cabman as echo_lig at sp_far(0.62), ghost
    "I keep my eyes on the lit window of my own booth. On the kettle, on the stove, on the departure board with the 03:00 chalked at the bottom in my hand."
    show cabman as echo_lig at sp_far(0.62), fade_out_sp
    play sound "audio/sfx/splash.ogg" volume 0.5
    "Behind me there's a sound, not loud, a heavy man going into deep water without struggling. Then only the rain."
    hide echo_lig
    stop echo fadeout 3.0
    show bione soft at bust_left with dissolve
    io "Good."
    show btamsin at bust_right with dissolve
    t "He was looking at the booth."
    io "They all are. Every echo on the Cut. They have been for a week."
    "She says it to the water, very quietly. Tamsin doesn't say anything. Neither of them says what the booth has in it, at two in the morning, every morning, which is me."
    jump ch3_holder

label ch3_stepin_yes:
    "I go to him. Three steps across the boards, before Ione can catch my collar or Tamsin can say my name. The edge of the echo is cold and unbroken, the skin on milk."
    camera at cam_push(1.25, 3.0)
    play sound "audio/sfx/glass.ogg"
    "I put my hand on his shoulder."
    scene bg harbour_night at bgc
    show insert_dim
    with flash
    play sound "audio/sfx/impact.ogg"
    camera at cam_drown
    $ drowned += 1
    "Then I'm big. I'm heavy in the shoulders and my hands are rope-hard and there's a taste of rum and tobacco at the back of my mouth that isn't mine. My name is Joss. I've worked the lighters off the Stockade since I was fourteen."
    "I took a half-crown off a little man in a bowler hat a month ago, for carrying a crate I never saw the inside of. It was warm. I spent it on drink and forgot it."
    "And tonight, at two, somebody I can't see called my name from the end of Pier Nine in a pleasant voice, and I got up from my bench at the Cooper's Stair and walked here, because when a warm coin calls you, you go."
    "{i}Down you go, Mr Joss. Thank you.{/i}"
    "I'm at the top of the steps. The water is black and very still. And Joss, with his last minute in the world, turns his head, because there's a light on behind him, a warm one, the only warm light on the whole pier."
    "He looks at the booth window. And through his eyes, I see what every drowned thing on the Cut has been leaning toward all week, as plants on a sill lean at the glass:"
    "Not the booth. Not the kettle. Something sitting in the booth, at the place on the stool where I sit, something the dead can see and I can't. A weight. A held breath. An hour, sitting on my stool, waiting."
    "{font=fonts/IBMPlexMono-Regular.ttf}{size=24}{color=#d9b26a}−1 hour   (drowned [drowned]){/color}{/size}{/font}"
    "Something goes out of me as I see it: the smell of the chandler's shop, where my mother bought her thread. Gone, as a tooth goes. And under my feet, Joss's feet, the water starts to pull."
    "Not down. Along. Up the Cut, toward the next stair, where there's another wound in the night as fresh as this one: a sailmaker at the Tallow stair, twenty to four. The current runs between them like water between two buckets, and it wants to take me with it."
    jump ch3_current_beat

label ch3_current_beat:
    $ menu_key = "ch3_current"
    menu:
        "Let go. Now, while you still know which way the pier is.":
            jump ch3_current_letgo
        "Let the current carry you to the next fresh echo. See the funnel from inside.":
            $ drowned += 1
            if drowned >= 5:
                jump be08
            jump ch3_current_on

label ch3_current_on:
    scene bg canal_night at bgc
    show insert_dim
    with flash
    play sound "audio/sfx/whoosh.ogg" volume 0.5
    camera at cam_drown
    "The current takes me. It's not like falling. It's like being poured: from one cup to the next, from Joss to a man at a sailmaker's bench with a palm-iron strapped to his hand, at the top of the Tallow stair, at twenty to four."
    "His name was Peter. His girls are asleep upstairs. Somebody is calling him by name from the bottom of the stair, and he puts down the seam he was sewing and goes."
    "{font=fonts/IBMPlexMono-Regular.ttf}{size=24}{color=#d9b26a}−1 hour   (drowned [drowned]){/color}{/size}{/font}"
    "Another place goes smooth in me: the way to the ragged school, where Abena took me to learn my letters. I knew it this morning."
    "And I can see the shape of it now, from inside. The four stairs, Lampwick, Stockade, Cooper's, Tallow, like four buckets set in a line down the Cut, every one of them tipped a little toward the bottom, toward the pier, toward the warm window, toward the stool."
    "It isn't a line. Tamsin was right on the barge. It's a funnel. And I'm at the narrow end of it, and I always have been."
    jump ch3_current2_beat

label ch3_current2_beat:
    $ menu_key = "ch3_current2"
    menu:
        "Let go. Go back up the funnel to the pier, to the two of them.":
            jump ch3_current_letgo
        "Go on, up to the Stockade steps. One more stair and you'll see who's pouring.":
            $ drowned += 1
            if drowned >= 5:
                jump be08
            jump ch3_current_letgo

label ch3_current_letgo:
    $ retry_label = None
    hide insert_dim
    play sound "audio/sfx/heartbeat.ogg"
    camera at cam_reset
    scene bg pier_nine at bgc
    with flash
    play sound "audio/sfx/impact.ogg"
    stop echo fadeout 2.0
    show screen clock("02:09")
    "I let go. I come up out of the funnel the way you come up from the bottom of the harbour, with no air and no sense of which way is up, and someone has me by the collar."
    show bione at bust_left with dissolve
    io "Breathe. Clerk. Breathe."
    show btamsin tired at bust_right with dissolve
    t "Do the count. Do the count, Sorin, out loud, now."
    sor "Sorin Hale. Tuesday night; Wednesday, now. The way home is up the gantry and left at the chandler's. My mother's voice. Seven sevens are forty-nine. The scarf is red."
    t "And?"
    "I reach for the chandler's shop, where my mother bought her thread, and there's a smooth place, still warm."
    sor "And I've lost something. It doesn't matter."
    io "It always matters."
    "Ione lets go of my collar. Her hand stays a moment on my shoulder, cold through the coat, and then it's gone."
    sor "They're all looking at the booth. All the echoes on the Cut. Not at me. At the stool. There's something on the stool."
    "Tamsin shuts her eyes. Ione looks at the water. Neither of them asks what I saw."
    jump ch3_holder

## ---------------- he holds the hour (partly) ----------------
label ch3_holder:
    scene bg booth at bgc
    with dissolve
    play amb "audio/sfx/amb_rain_harbour.ogg" fadein 2.0 volume 0.35
    show screen clock("02:40")
    show bione at bust_left
    show btamsin at bust_right
    "We go back into the booth, the three of us, which it was never built for. Ione stands by the door, where the warm can't quite reach her; Tamsin takes the stool by the stove. I sit on my own stool: nothing, an ordinary stool. Whatever the dead see on it, I can't."
    sor "Say it, then. One of you."
    io "Say what?"
    sor "An account closes where its holder stands. Only something that has died can hold an hour. And every night at three, the only thing standing on this pier is me."
    sor "So I'm holding it. Whatever it is. Whatever's coming up the Cut on Saturday, it's coming to me, because I'm holding it."
    "Nobody says I'm wrong."
    "That's the thing I notice. Tamsin, who has corrected my arithmetic since we were six. Ione, who never lets a thing go by her. Neither of them says, {i}don't be stupid, clerk{/i}."
    show btamsin tired at bust_right
    t "You're holding something. That's true."
    show bione soft at bust_left
    io "It isn't all of it."
    sor "Then what's the rest?"
    "They look at each other. It's the second time tonight, and this time it's not a duel. It's two people deciding, without words, which of them gets to be the one who doesn't say."
    io "The rest is yours to remember. Not ours to tell. If we tell you, it breaks."
    t "For once in her life, she's right."
    "I put my hands round the kettle. It's gone cold. The departure board says the 03:00 to the Stockade in my own hand, the twos with their little loops at the foot, the way I've always written them."
    "Four nights. And I'm holding something, and I'm alive enough to drink tea, and only something that has died can hold an hour. I put those three things side by side on the counter, and they don't add up, and I leave them there."
    jump ch3_split

## ---------------- 03:00, the split ----------------
label ch3_split:
    scene bg pier_nine at bgc
    show rain_far
    show ferry_lamps
    camera at cam_slowpush(1.0, 1.06, 16.0)
    with dissolve
    show screen clock("02:58")
    play music "audio/music/main_theme.ogg" fadein 4.0 volume 0.5
    play sound "audio/sfx/oars.ogg" volume 0.3
    "At two minutes to three the {i}Constance{/i} comes back in out of the rain, with Mr Kemp at the wheel and no passengers, and noses up against the pier with a sigh of old fenders."
    "She'll lie here till the 03:00. Five minutes of a moored ferry with her lamps lit and her gangway down, the only boat in the harbour going anywhere at that hour."
    show bione at bust_left with dissolve
    io "There are things I can show you on the water. Things in the Sodden's wards, under the old town, that nobody living has seen since the High Water. If you want the rest of it, clerk, the rest is out there."
    show btamsin at bust_right with dissolve
    t "And there are things I can read in the Rolls, on dry land, that nobody in that building wants a reckoner to read. If you want the rest of it, it's written down. It's all written down. Somebody wrote it."
    "Mr Kemp rings the ferry bell once: three minutes. Ione is on the steps with the water at her heels. Tamsin is on the boards with my coat round her and her shoes in her hand."
    io "I'm not going to ask you twice."
    t "I am. I'll ask you as many times as it takes. But I'd rather not have to."
    show screen clock("03:00")
    play sound "audio/sfx/bell_far.ogg" volume 0.6
    "The 03:00 is due. I have the punch in my hand."
    $ dh_lock_seen = False
    jump ch3_split_menu

label ch3_split_menu:
    $ menu_key = "ch3_split2" if dh_lock_seen else "ch3_split"
    menu:
        "Take the 03:00 with Ione. (Route A: Undertow)":
            jump ch3_route_a
        "Stay on dry land with Tamsin. (Route B: Shoreline, locked)":
            jump ch3_split_locked

label ch3_split_locked:
    show screen padlock_ticket with dissolve
    $ qa_mark("padlock")
    play sound "audio/sfx/paper.ogg"
    "{i}Not on this crossing. The Shoreline opens once the Undertow has been sailed to its end.{/i}"
    hide screen padlock_ticket with dissolve
    show btamsin grin at bust_right
    t "Go on, then. I'll be here. I've waited longer than this for worse."
    $ dh_lock_seen = True
    jump ch3_split_menu

label ch3_route_a:
    hide btamsin with dissolve
    show bione soft at bust_left
    "I punch one ticket. My own. The punch goes through the card with a clean small sound, and the little circle of paper falls on the wet boards and is gone."
    io "Thank you for having me aboard, clerk."
    sor "That's what he said."
    io "I know. I meant it."
    show btamsin tired at bust_right with dissolve
    "Tamsin stands on the pier in my good coat and watches us go up the gangway. She doesn't wave. She takes the pencil from behind her ear and writes something on her palm, small, and closes her hand on it."
    t "Eat something on the boat."
    hide btamsin with dissolve
    play sound "audio/sfx/bell_far.ogg" volume 0.5
    "Mr Kemp rings the bell. The {i}Constance{/i} goes astern off the pier and turns her nose to the Stockade, and the lamps of Pier Nine go backwards into the rain, the booth window last, warm, with nobody in it."
    "Nobody I can see."
    window hide
    stop amb fadeout 3.0
    stop music fadeout 3.0
    scene black with slowfade
    play music "audio/music/main_theme.ogg" fadein 2.0 volume 0.6
    show screen chapter_card("END OF NIGHT THREE", "Next: Route A, “Undertow”", "Thank you for playing.")
    $ qa_mark("ending3")
    pause 6.0
    hide screen chapter_card with slowfade
    $ be_found = len([x for x in (persistent.tickets or set()) if x.startswith("BE")])
    $ dh_ending("N3")
    centered "{size=34}THE DROWNED HOUR{/size}{p}{size=24}Prologue · Night One · Night Two · Night Three{p}Bad ends found: [be_found] / 11 in this build. Visit the Lost & Found from the title screen.{p}Route A, Undertow, continues in the next update.{/size}"
    return

## ---------------- BE10 Terminal Hunger (the third skipped bowl of Nights 1-3) ----------------
label be10:
    $ store.retry_label = "ch3_noodles2_beat"
    $ store.noodles_skipped -= 1
    show btamsin at bust_right
    "Tamsin doesn't argue. She takes out her ledger, the small black one, and opens it at a page near the back, and turns it round so I can read it."
    "{font=fonts/IBMPlexMono-Regular.ttf}{size=24}{color=#d9b26a}S. HALE · NOODLES · Sun: not eaten · Tue (barge): not eaten · Tue (booth): ...{/color}{/size}{/font}"
    t "Every sum balances. You told me that once, before I told it to you. Three bowls you didn't eat. Three nights you didn't sleep. A man has a certain number of hours in him, Sorin, and you've been spending yours on worry and paying for none of them."
    sor "Tam, I'm fine."
    t "You're grey. You've been grey since the barge. Mama would say you're the colour of yesterday's broth."
    show btamsin tired at bust_right
    play sound "audio/sfx/heartbeat.ogg"
    camera at shake_small
    "I stand up to say something reasonable, and the booth tips. The kettle goes past my eye, very slowly, the departure board turns on its side, and the floor comes up and puts its cheek against mine."
    "I hear Tamsin say my name, and then say a word I've never heard her say, and then shout for her mother up the whole length of the pier, which is ridiculous, because her mother is a mile away in bed."
    "At two minutes past two I'm lying on the boards of my own booth with my eyes open, too weak to lift my head, and I watch the lighterman come along the pier and go down the steps into the black water, and I can't even keep my eyes on my tea."
    "The last thing I think, very clearly, is that the noodles are still in the pail, and still warm, and that Abena is going to be furious."
    call badend("BE10")
    return

## ---------------- BE08 Waterlogged (drowned >= 5 after a step-in) ----------------
label be08:
    $ store.retry_label = "ch3_stepin_beat"
    $ store.drowned = store.dh_drowned_before
    scene bg harbour_night at bgc
    show insert_dim
    with flash
    play sound "audio/sfx/whoosh.ogg"
    camera at cam_drown
    "I let the current take me, and it takes me, and it doesn't stop."
    "Joss. Peter. A lighterman off the Stockade whose name was Albert and who liked eels. A courier with a pear in his satchel. I pour from cup to cup up the Cut, and every cup takes a little of me to pay for the pouring."
    "My mother's thread. The ragged school. The summer on the roof. The ferry song. The name of the first boat I ever sold a ticket for. My mother's voice."
    play sound "audio/sfx/splash.ogg"
    camera at shake_small
    "I let go at last. I come up on the pier on my hands and knees, with the rain on my neck, and somebody has me by the collar, and somebody else is saying a word over and over, very close to my face."
    show btamsin tired at bust_right
    t "Sorin. Sorin. Sorin."
    "It's a nice word. I don't know what it means."
    "I do the count, because something in me knows there is a count. Name: there's a smooth place. Date: smooth. The way home: smooth, and smooth, and smooth, a whole beach of it, wet and flat and shining, all the way to the sea."
    "The woman holding my collar has a cold hand and very sad eyes. I don't know her either. I'd like to. I'd like to know why she looks at me as if this had happened before."
    call badend("BE08")
    return
