## THE DROWNED HOUR · Chapter 3 "The Gala" (Night 3), part A: day and dusk.
## The fourth drowning and the line of pins that ends at Pier Nine (clue 10, third time), the noodle barge (BE10 Terminal
## Hunger is in ch3c, on the third skipped bowl; clue 16 re-planted by Abena), the Exchange's invitation in ink (clue 18), and
## set piece ★4 The Bell Stair: Tamsin reckons in front of him (clue 9 paid when tamsin_bond >= 3; Almanac page 3).

define hv = Character("HESTER VANE", who_color="#1a1406", what_color="#e6dcf0")
define run = Character("EXCHANGE RUNNER", who_color="#1a1406")
define lig = Character("THE LIGHTERMAN", who_color="#1a1406", what_color="#cfe7ee", what_italic=True)
define rel = Character("RELIEF CLERK", who_color="#1a1406")

label ch3:
    $ retry_label = None
    camera at cam_reset
    scene black
    show screen chapter_card("NIGHT THREE", "The Gala", "four nights")
    play music "audio/music/main_theme.ogg" fadein 2.0 volume 0.7
    pause 3.5
    hide screen chapter_card with slowfade
    stop music fadeout 3.0
    play amb "audio/sfx/amb_room.ogg" fadein 3.0
    window show
    nvl clear
    nv "I wake before the chandler starts on his bells, which has not happened since I took this room."
    nv "The count first. Name. Date. The way home. My mother's voice. The seven times table. The colour of Tamsin's scarf."
    nv "Then the new things, the ones I have started keeping in a column of their own, as Tamsin keeps a column for debts that are not hers. A summer on the chandler's roof: gone. Abena's ferry tune: gone. A violinist's wet collar in my fist: there, cold, still in my fingers."
    nv "Four nights."
    play sound "audio/sfx/bell_far.ogg" volume 0.6
    nv "I get up and put my boots on, and go down to look at the water. Some mornings it has something to say. Under the floor, the chandler starts on his bells."
    nvl clear
    stop amb fadeout 2.0
    jump ch3_gazette

label ch3_gazette:
    scene bg street_rain at bgc
    camera at cam_push(1.05, 16.0)
    with slowfade
    show screen clock("13:40")
    play amb "audio/sfx/amb_water.ogg" fadein 3.0 volume 0.5
    "The early {i}Gazette{/i} is under its stone on the chandler's board. There is a boy standing in front of it reading with his lips, and when he sees me he steps aside, because I am the clerk from the pier and everyone on this street knows which pier."
    show insert gazette with insert_in
    show insert_dim
    play sound "audio/sfx/paper.ogg"
    "{font=fonts/IBMPlexMono-Regular.ttf}{size=24}{color=#d9b26a}FOURTH FROM THE WATER · TALLOW STAIR{/color}{/size}{/font}"
    "A sailmaker. Fifty-two, a widower, two girls at the ragged school on Ship Lane. He went down the Tallow stair at twenty to four this morning in his shirtsleeves, his palm-iron still strapped to his hand, as if he'd got up mid-seam."
    "Twenty to four. We had pulled the violinist out of that same water at ten to three, and gone home, and left the stair standing there with nobody on it."
    "L. Faro writes that the constable who found him says the dead man had a half-crown in his waistcoat pocket, and that it was \"warmer than it had any business being.\" So Linus says it after all. The editor must have been asleep."
    hide insert_dim
    hide insert gazette with insert_in
    "Under the column, no map today. Somebody has decided the map was alarming the lower wards."
    "I don't need the map. I can do it with my eyes shut. The Lampwick landing. The Stockade steps. Cooper's Stair. Tallow."
    "I take the paper this time. The boy watches me fold it, and says nothing, and goes on standing in the rain with his lips moving over the place where the column was."
    stop amb fadeout 2.0
    hide screen clock
    jump ch3_chart

label ch3_chart:
    scene bg booth at bgc
    camera at cam_slowpush(1.0, 1.08, 18.0)
    with slowfade
    show screen clock("14:10")
    play amb "audio/sfx/amb_water.ogg" fadein 2.0 volume 0.3
    play sound "audio/sfx/door.ogg"
    "The booth in daylight is a different room. The stove is cold, the drawer is shut, the departure board is only a board with chalk on it. The window looks out on a grey harbour full of ordinary boats doing ordinary work."
    "On the wall beside the board there's the Company's harbour chart, under glass, with the ferry routes in red ink and the stairs of the Cut marked as little ladders. Dace pinned it up. I have never once looked at it."
    "I take the glass down. I find the brass pins in the drawer, the ones we use for the notice of sailings, and I put one in for every name in the {i}Gazette{/i}."
    play sound "audio/sfx/drawer.ogg"
    show insert map_pins with insert_in
    $ qa_mark("chart")
    "One at the Lampwick landing. One at the Stockade steps. One at Cooper's Stair. One at the Tallow stair."
    "Four brass heads in a row along the Cut, a week apart at the top and a night apart at the bottom, as close together as the stitches on a hem when the needle starts to hurry."
    "I lay the scale rule along them. They are not near a line. They are on it. If I go on pushing the rule along the chart, past Tallow, the next ladder it touches is a small square at the bottom of the Cut with a figure nine printed inside it."
    $ clue(10)
    hide insert map_pins with insert_in
    "Two hundred yards. A hundred and sixty. A hundred and twenty. Eighty, last night. Whoever is doing this is walking the drownings toward the place where I sit every night with my tea."
    "I don't know why. I write it on the back of a ticket in pencil: {i}why here.{/i}"
    "Then I put the glass back on the chart, with the pins under it, so that the next clerk will find them and wonder."
    stop amb fadeout 2.0
    hide screen clock
    jump ch3_barge

label ch3_barge:
    scene bg barge_morning at bgc
    camera at cam_push(1.04, 18.0)
    with slowfade
    show screen clock("15:20")
    play music "audio/music/noodle_barge.ogg" fadein 3.0 volume 0.5
    "The {i}Patience{/i} is busy for once. A gang of coal-heavers off the Stockade lighters have taken the whole of the long bench, and Abena is serving them with the big ladle and an expression of great tenderness and no mercy at all."
    show btamsin at bust_right
    "Tamsin is at the end of the counter with her ledger, in a blanket she is pretending is a shawl. The white lock in her hair has been pinned under a comb. It doesn't stay."
    t "You look like a man who read the paper."
    sor "I pinned it."
    t "You what?"
    sor "On the chart in the booth. Four pins. They make a line, Tam. It runs down the Cut, and it ends at my pier."
    "She doesn't say anything clever. She takes the pencil from behind her ear and turns to a clean page and draws the Cut from memory in six strokes, with the stairs on it, and the four places, and the square at the bottom."
    show btamsin grin at bust_right
    t "Huh."
    sor "That's all? Huh?"
    t "It touches the nine. Forty yards a stair, and it touches the nine. I've thought something like it since yesterday. Things go down the Cut, Sorin, they don't come up it. I just don't know what's being sent."
    show btamsin at bust_right
    "Abena puts a bowl down in front of me hard enough to make a point. Noodles, the brown broth with the star anise in it, a soft egg, the green onions she cuts so thin you can read through them."
    show babena at bust_left
    ab "Eat. Then talk about dead people. Not the other way round."
    jump ch3_noodles_beat

label ch3_noodles_beat:
    $ retry_label = None
    "I look at the bowl. I have a sailmaker's two girls in my head, and a row of brass pins, and my stomach is a fist."
    $ menu_key = "ch3_noodles"
    menu:
        "Eat. Abena is watching.":
            jump ch3_noodles_eat
        "Push the bowl back. \"I'm not hungry.\"":
            $ noodles_skipped += 1
            jump ch3_noodles_skip

label ch3_noodles_eat:
    $ retry_label = None
    "I eat. It's hard for the first three mouthfuls and then it isn't, because Abena's broth has been on the stove since before I was born and it knows what it's doing."
    show babena at bust_left
    ab "Good. You eat like a man with a future. Keep it up."
    show btamsin grin at bust_right
    t "She charges extra for futures."
    ab "I charge {i}exactly{/i} for futures. A bowl today, a bowl tomorrow. Everybody pays the difference in the end. It's very sound reckoning."
    show btamsin at bust_right
    jump ch3_abena

label ch3_noodles_skip:
    $ retry_label = None
    "I push the bowl back an inch. Abena looks at the inch with deep personal offence."
    show babena worried at bust_left
    ab "Not hungry. Not hungry, he says, with his face the colour of the tablecloth."
    t "Let him be, Mama."
    ab "I'll let him be when he's dead. Then he can be not hungry all day."
    "She doesn't take the bowl. She leaves it in front of me, steaming, an argument she intends to win later."
    if noodles_skipped >= 2:
        show btamsin at bust_right
        t "That's two, you know. Sunday night at the booth, and now."
        sor "You're counting my dinners?"
        t "I count everything. It's a sickness. A man who won't eat can't keep his count, Sorin, and you need yours."
    jump ch3_abena

label ch3_abena:
    hide btamsin with dissolve
    show btamsin tired at bust_right
    "The coal-heavers pay and go, all at once, leaving the bench and the smell of wet wool. Abena comes and leans her arms on the counter in front of us and looks at her daughter's white lock, and at me, and back."
    show babena worried at bust_left
    ab "You read about the sailmaker."
    sor "Yes."
    ab "Two girls. Ragged school. I know the mother's sister."
    "She is quiet for a moment."
    ab "They'll want to bury him on Saturday. At least they've got him to bury."
    "She says it to the broth pot, not to us. Then she picks up a cloth and wipes the counter that is already clean."
    ab "Your mother, Sorin. We never found her to bury. Twelve years, and I still look at every gate."
    $ clue(16)
    hide babena with dissolve
    "She doesn't wait for me to answer. She never does, when it's my mother. She goes back to her pot and starts singing to it under her breath, and the tune is one I don't know, and I know that I used to."
    show btamsin at bust_right
    t "Don't look like that. She's said it every year since we were seven."
    sor "I know."
    "I do know. I just don't know why, this year, it sounds like a clue."
    jump ch3_invite

label ch3_invite:
    show screen clock("15:40")
    play sound "audio/sfx/steps_boards.ogg"
    "A boy comes down the barge steps in a blue coat with a violet armband, the colour of the Exchange, and stands on the deck with the air of somebody who has never been on a boat and doesn't intend to start."
    run "Mr Sorin Hale? Night clerk, Pier Nine?"
    sor "Yes."
    run "With the compliments of the Master of the Rolls."
    "He holds out an envelope on a little silver tray. He has carried a silver tray through the lower wards in the rain, and kept it dry. The Exchange must pay very well."
    show insert rsvp_card with insert_in
    play sound "audio/sfx/paper.ogg"
    "Heavy card, edged in violet. Engraved, not printed: the Exchange's anchor-and-scales, a date (tonight), a place (the Floor of the Exchange, Stockade Quay), a time (nine o'clock), and in the corner, in a clerk's copperplate:"
    "{font=fonts/IBMPlexMono-Regular.ttf}{size=24}{color=#d9b26a}RSVP, signature in ink, please.{/color}{/size}{/font}"
    $ clue(18)
    "There is a second, smaller card behind it, from the Harbourmaster's Office, in Ruth Calloway's square hand: {i}Relief clerk at Pier Nine 21:00 to 01:00. Go. R.C.{/i}"
    hide insert rsvp_card with insert_in
    "The runner holds out a pen. It's a good pen, with a steel nib, full."
    run "If you would sign the reply, sir. The Master of the Rolls likes to know who is coming."
    t "That's a lot of trouble for one ferry clerk."
    run "The Master of the Rolls takes trouble over everyone, miss. She's sent one for you too. It's at your mother's door."
    $ menu_key = "ch3_rsvp"
    menu:
        "\"Tell her I'll come. Linus can carry the written answer.\"":
            jump ch3_rsvp_linus
        "Take the pen and sign the reply card.":
            jump ch3_rsvp_pen

label ch3_rsvp_linus:
    sor "Tell her I'll come. I'll send a written reply with Mr Faro of the {i}Gazette{/i}; he's going that way at five."
    run "The Master of the Rolls prefers—"
    sor "Mr Faro writes a beautiful hand."
    "The runner looks at the pen, and at me, and at Tamsin, who has not looked up from her ledger and is somehow still the most frightening person on the barge."
    run "Very good, sir."
    "He goes up the steps with his tray. Tamsin waits until his shoes have gone along the quay before she says anything."
    show btamsin at bust_right
    t "Good. Whatever you do tonight, you don't put your name in ink on anything that woman hands you."
    sor "It's a party invitation."
    t "Never in ink. Pencil, if you have to. Pencil can be rubbed out. Ink is a signature, and a signature is yes."
    "She says it so plainly that I don't argue, which is how I know she's frightened."
    jump ch3_dusk

label ch3_rsvp_pen:
    "I take the pen. It's heavier than it looks and the nib is wet. I turn the card over to the reply side, where there's a line, and under the line, small: {i}the undersigned will attend.{/i}"
    "I have the nib on the card when Tamsin's hand comes down on mine, flat, and stays there."
    show btamsin at bust_right
    t "Never in ink."
    sor "Tam—"
    t "Never. In. Ink."
    "She takes the pen out of my fingers and holds it out to the runner, handle first, very politely, the way you return a knife."
    t "He'll come. He'll send word with Mr Faro of the {i}Gazette{/i}. Thank the Master of the Rolls for the pen."
    "The runner takes it back. For a second his face isn't a boy's face; it's a clerk's face, reckoning what this has cost him. Then he bows and goes."
    sor "What was that?"
    t "That was me keeping you from signing your name to something you didn't read. The reply side has six lines of small print under the fold. I could see them through the card."
    t "Pencil, if you have to. Pencil can be rubbed out. Ink is a signature, and a signature is yes."
    jump ch3_dusk

label ch3_dusk:
    hide btamsin with dissolve
    stop music fadeout 3.0
    play amb "audio/sfx/amb_water.ogg" fadein 3.0 volume 0.4
    "She closes the ledger. She looks at the sky over the sea wall, which is already going the colour of an old bruise, the way it does in December at a quarter past four."
    show btamsin at bust_right
    show screen clock("16:15")
    t "Come with me. Before your shift. Before the party. There's something you should see me do, and you should see it before anyone in a violet armband tells you what it is."
    sor "Where?"
    t "The Bell Stair."
    hide screen clock
    jump ch3_bell_stair

## ======== SET PIECE ★4 THE BELL STAIR (10 shots) ========
label ch3_bell_stair:
    # shot 1: wide, two busts
    scene bg bell_stair at bgc
    camera at cam_slowpush(1.0, 1.06, 20.0)
    with slowfade
    show screen clock("16:50")
    play amb "audio/sfx/amb_rain_harbour.ogg" fadein 3.0 volume 0.35
    show btamsin at bust_left
    "The Bell Stair is the old signal tower at the end of the chandlers' row, from the days before the sea wall, when they rang the tide in and out by hand. A hundred and twelve steps of worn stone go up inside it, round and round, to the bell loft."
    "There are still bells in the loft. Nobody rings them. They hang from their beams in the half dark like fruit nobody has picked, black iron and green bronze, a dozen of them, every size from a handbell to a cart."
    "Tamsin climbs ahead of me. She stops twice, on the fortieth step and on the eightieth, with her hand on the wall. She doesn't say anything and neither do I."
    t "Reckoners come here to practise. The bells are tuned. A tuned bell holds a note, and a note is a length of time that knows exactly how long it is. Good for checking your sums against."
    sor "You've been coming here."
    t "Since I was twelve."
    "She says it to the bells. Then she takes off her gloves, and puts them in her pocket, and turns to face the loft, where the biggest bell hangs on a beam that has been black with damp since before either of us was born."
    "Under it, a coil of rope has gone green. Something in the beam makes a small sound, a creak with a crack inside it."
    t "Stand there. By the rail. Don't move, whatever happens."
    sor "What's going to happen?"
    t "That beam's been going for a year. Tonight it goes. I read it last week. I could have told the chandlers. I didn't, because I wanted you here when it did."
    sor "Tamsin—"
    t "Hush. Watch my hands."
    $ dh_setpiece = True
    # shots 2-5: four ledger lines, each with a bell tone
    stop music fadeout 1.0
    show dust_motes
    # round 5 (P3 item 2): a gentler push (was 1.1) so no ledger ink goes under the text box (y 540)
    camera at cam_push(1.04, 9.0)
    show btamsin reckon at bust_left
    "She lifts her right hand and draws a line in the air, level with her eyes, left to right, slowly, as you'd rule a margin."
    show ledger_line_1 at ledger_reveal(1.2)
    play sound "audio/sfx/bell_far.ogg"
    $ qa_mark("bell2")
    $ qa_mark("bells_1")
    "It stays there. {w=0.6}A line of sea-green light, ruled across the dark of the loft, faintly glowing at its edges, with something written along it in a small sloping hand that I can't read."
    show ledger_line_2 at ledger_reveal(1.2)
    play sound "audio/sfx/bell_far_089.ogg"
    $ qa_mark("bells_2")
    "A second line, under the first. {w=0.6}Somewhere above us, without anybody touching it, a bell answers: one note, lower."
    show ledger_line_3 at ledger_reveal(1.2)
    play sound "audio/sfx/bell_far_075.ogg"
    $ qa_mark("bells_3")
    "A third. {w=0.6}Lower still. The air in the loft has gone cold and close, the way it does before thunder, and the rain on the slates has stopped sounding like rain."
    # round 5 (P3 item 2): line 4 ("Paid") is not written until she pays, below
    play sound "audio/sfx/bell_far_067.ogg"
    "Her hand rules a fourth line, and nothing is written on it yet. {w=0.6}The fourth note is so low I feel it in the stair under my boots more than I hear it."
    t "Owed: one bell. Weight, fourteen hundredweight. Height, sixty feet. Time to the floor, two seconds."
    t "Wanted: twenty."
    # shot 6: the falling bell, slowed
    play sound "audio/sfx/clang.ogg"
    camera at shake_small
    "The beam breaks."
    show insert bell_falling at bell_fall_zoom
    with insert_in
    play sound "audio/sfx/whoosh.ogg" volume 0.5
    $ qa_mark("bell6")
    "{cps=8}The great bell comes off its pin and falls, mouth down, straight at the floor of the loft, where I am standing by the rail.{/cps}"
    "{cps=8}And it falls so slowly. It falls as a leaf falls in still air. I can see the green on its lip, and a date cast into the bronze, and a spider's thread trailing up from the crown, holding nothing.{/cps}"
    "{cps=10}Tamsin's hands are moving. Her lips are moving. She is doing a sum in the air, fast, figures I've never seen, and the four lines of light are drawing tighter, the way a net draws in, around the falling bell.{/cps}"
    t "{cps=10}Move, Sorin.{/cps}"
    "{cps=10}I move. Two steps along the rail, which is all the room there is, while a ton of bronze comes down through the air beside me slower than snow.{/cps}"
    hide insert bell_falling with insert_in
    # shot 7: the price (ledger line 4 appears with it)
    show btamsin reckon at bust_left
    show ledger_line_4 at ledger_reveal(1.2)
    play sound "audio/sfx/bell_far_067.ogg" volume 0.5
    $ qa_mark("bells_4")
    t "Paid: my next birthday."
    # shot 8: the white strand
    show insert white_strand with insert_in
    play sound "audio/sfx/glass.ogg" volume 0.4
    "In the green light I watch it happen. One strand of her black hair, above her left ear, goes white from the root to the tip, quickly, a fuse burning the wrong way."
    hide insert white_strand with insert_in
    # shot 9: silence
    hide ledger_line_1
    hide ledger_line_2
    hide ledger_line_3
    hide ledger_line_4
    $ dh_setpiece = False
    hide dust_motes
    stop amb fadeout 1.0
    stop sound fadeout 0.5
    window hide
    pause 2.0
    window show
    # shot 10: the bell lands softly
    play sound "audio/sfx/bell_far.ogg" volume 0.3
    play amb "audio/sfx/amb_rain_harbour.ogg" fadein 4.0 volume 0.25
    camera at cam_reset
    "The bell lands on the boards of the loft with no more noise than a hat put down on a table, and rocks once, and is still."
    "It gives out a note when it settles. Very soft. The lowest of the four."
    show btamsin tired at bust_left
    "Tamsin puts her hand on the rail beside mine. Her fingers are cold all the way through. She's smiling, the way she does when a column comes out."
    t "That's reckoning. That's all it is. Every sum balances. You want twenty seconds that the world wasn't going to give you, and the world says fine, and takes them from somewhere."
    sor "From you."
    t "From the reckoner. That's the rule. There's nowhere else for it to come from."
    $ almanac_unlock(3)
    if tamsin_bond >= 3:
        jump ch3_bell_told
    jump ch3_bell_hidden

label ch3_bell_told:
    show btamsin at bust_left
    "She sits down on the top step with her back to the wall. After a moment I sit down beside her. The bell sits in front of us, a third party to the conversation that has decided not to join in."
    t "My next birthday. That's the price for twenty seconds of a bell. A small sum. I've paid worse."
    sor "How much worse?"
    t "That's not what I brought you up here for."
    "She pulls her knees up and puts her arms round them, and looks at the bell, not at me."
    t "Reckoners read open accounts, Sorin. That's the other half of it. An account that hasn't closed shows up to us the way a lamp shows up in fog. We learn to see them."
    $ clue(9)
    t "When I stood on Pier Nine on Monday morning and stared at Bollard Nine like an idiot, you thought I was tired. I was reading it."
    sor "You saw it. The forecast."
    t "I saw a man lying on his back with his boots to the sky, and the date on his wrist. I've seen it every morning since. I didn't tell you because you hadn't told me, and you're allowed your own secrets."
    t "And I saw something else. Your Unclocked woman. She carries paper, Sorin. A contract, sealed, the kind the Exchange draws up. Somebody has bought an hour off some account, and she's been hired to collect it."
    sor "Whose account?"
    t "I can't read whose. I can't read who signed it, either. It's signed so badly it's as if whoever signed it didn't want to be found."
    sor "But you've got a guess."
    t "In my trade there are guesses you don't make out loud. Leave it there."
    "I think of Ione on the steps of the pier at dawn, with the lance on its line, looking at the place where Crane had been. {i}You let me aboard.{/i}"
    sor "She saved the violinist."
    t "I know. That's the bit that doesn't balance."
    jump ch3_bell_end

label ch3_bell_hidden:
    show btamsin grin at bust_left
    "She stands up too fast and has to hold the rail. When I put out a hand she waves it away, and does a little sum on her fingers, and laughs."
    t "Cheap. That was cheap. Don't look at my hair like that, it's rude."
    sor "What did it cost you?"
    t "Nothing you need to carry, clerk. A bell's a small sum."
    "She won't say more, and the strand of white hair above her ear says it for her."
    show btamsin at bust_left
    t "One other thing, and then we go and get you dressed for a party. Your Unclocked woman. I've seen her on the pier, and she carries paper: a contract, the Exchange kind. Somebody's bought an hour off some account, and hired her to collect it."
    sor "Whose?"
    t "I can't read it. Somebody signed it so badly they might as well not have signed it at all. And don't ask me to guess."
    jump ch3_bell_end

label ch3_bell_end:
    "Below us, in the town, the lamplighters are going round. I watch a light come on at the top of the Tallow stair, and then the next stair down, and the next."
    "There is nobody lighting the one at Pier Nine. It's my job. I always forget."
    show btamsin at bust_left
    t "Nine o'clock. Wear the good coat. And Sorin: no ink."
    hide btamsin with dissolve
    hide screen clock
    stop amb fadeout 2.0
    jump ch3_gala_door
