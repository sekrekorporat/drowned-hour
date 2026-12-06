## THE DROWNED HOUR · Chapter 2 "Settling" (Night 2), part A: the afternoon after.
## The third drowning in the Gazette (clue 10 again), Tamsin after the faint (clue 8 again), the forecast told or kept
## (BE07 Too Early when tamsin_bond < 3), and the first settling: the baker's last loaf (clue 4 again, settled +1,
## drowned +1, one named hour of Sorin's own memory).

define am = Character("AMOS PENHALLOW", who_color="#1a1406", what_color="#cfe7ee", what_italic=True)
define bet = Character("BET PENHALLOW", who_color="#1a1406")
define jo = Character("JORY", who_color="#1a1406")
define oar = Character("THE OARSMAN", who_color="#1a1406", what_color="#bfe0d8", what_italic=True)

label ch2:
    $ retry_label = None
    camera at cam_reset
    scene black
    show screen chapter_card("NIGHT TWO", "Settling", "five nights")
    play music "audio/music/main_theme.ogg" fadein 2.0 volume 0.7
    pause 3.5
    hide screen chapter_card with slowfade
    stop music fadeout 3.0
    play amb "audio/sfx/amb_room.ogg" fadein 3.0
    window show
    nvl clear
    nv "I wake at two in the afternoon with my boots on and the chandler testing bells under the floor."
    play sound "audio/sfx/bell_far.ogg" volume 0.6
    nv "For a while I lie still and do the count. Name. Date. The way home. My mother's voice. The seven times table. The colour of Tamsin's scarf."
    nv "Tamsin on the deck of the barge, folding sideways off her crate, the slide rule ringing. That one's there. I wish it weren't."
    nv "Five nights."
    nvl clear
    stop amb fadeout 2.0
    jump ch2_gazette

label ch2_gazette:
    scene bg street_rain at bgc
    camera at cam_push(1.05, 16.0)
    with slowfade
    show screen clock("14:20")
    play amb "audio/sfx/amb_water.ogg" fadein 3.0 volume 0.5
    "The afternoon {i}Gazette{/i} is pinned to the board outside the chandler's, under a stone, because the wind off the Cut takes everything that isn't."
    show insert gazette with insert_in
    show insert_dim
    play sound "audio/sfx/paper.ogg"
    "{font=fonts/IBMPlexMono-Regular.ttf}{size=24}{color=#d9b26a}THIRD MAN FROM THE WATER · COOPER'S STAIR{/color}{/size}{/font}"
    "They found him at nine this morning, at the foot of the Cooper's Stair, standing upright on the bottom step in four feet of water with his hands at his sides. A lighterman. The one who went in off Pier Nine at two minutes past two."
    "He had been standing there all night, the {i}Gazette{/i} says, like a man at a tram stop, waiting. He had a half-crown in his waistcoat pocket. Linus doesn't say it was warm. Linus doesn't have to."
    "Under the column there's the map again: the lower wards in fine black line, the Cut running through them, the stairs marked like the rungs of a ladder."
    "Three ink dots. The Lampwick landing, a week ago. The Stockade steps, on Tuesday. Cooper's Stair, last night."
    "Someone (Linus, or his compositor, who drinks) has joined them with a dotted line, and the line doesn't wander. It walks down the Cut one stair at a time, toward the bottom of the map, where a little square is labelled {i}Pier 9{/i}."
    $ clue(10)
    hide insert_dim
    hide insert gazette with insert_in
    "I read the distances off the scale bar. Two hundred yards. A hundred and sixty. A hundred and twenty."
    "The next stair down from Cooper's is the Tallow stair, and the one after that is my pier."
    "I don't take the paper. I put the stone back on it, carefully, and close the door on it in my head."
    hide screen clock
    jump ch2_barge

label ch2_barge:
    scene bg barge_morning at bgc
    camera at cam_push(1.04, 18.0)
    with slowfade
    show screen clock("15:05")
    play music "audio/music/noodle_barge.ogg" fadein 3.0 volume 0.5
    "The {i}Patience{/i} is quiet at this hour. The breakfast crowd has gone to bed and the supper crowd hasn't woken. Abena is scrubbing the big pot with sand and saying nothing to it."
    show abena at sp_right with dissolve
    ab "She's below. She's doing sums. She says she's doing sums because she's well, and she's well because she's doing sums, and if I say one more word she'll do them on the roof in the rain."
    "Abena looks at me over the pot. It's the look from this morning, the one I couldn't read. I still can't, but I know now that it has a number in it."
    ab "Go down. Take her this. Make her eat it in front of you."
    "She puts a bowl in my hands. Rice, an egg, ginger, too much of everything. A bowl for someone you've decided is ill whether she likes it or not."
    hide abena with dissolve
    scene bg barge_cabin at bg_still
    camera at cam_push(1.1, 10.0)
    with dissolve
    show btamsin at bust_in_left
    $ qa_mark("dialogue2")
    "The cabin under the deck is the size of a cupboard and has two ledgers open on every flat surface. Tamsin sits cross-legged on her bunk with the slide rule in her teeth and a blanket round her shoulders, and she looks up at me like I'm a sum that has come out wrong."
    t "If Mama sent you with food, I've eaten."
    sor "She said you'd say that."
    t "Then she also said I'm lying, and you can both go and boil."
    "I sit on the step and hold out the bowl, and after a long, offended moment she takes it."
    "The grey thread above her ear is not a thread now. It's a lock, the width of my finger, white from the root. When she lifts the spoon her hand is the colour of the inside of a shell."
    $ clue(8)
    t "It's nothing. It's the season. Reckoners go grey early, everyone at the Office has it, I told you."
    sor "You fainted."
    t "I {i}skipped supper.{/i} We've established this. It's been entered in the record."
    "On the ledger by her knee there's a long column of figures in her small square hand. I can't read reckoner's notation, but I know a balance when I see one, and the bottom line of this page has been rubbed out so many times that the paper has gone thin as skin."
    $ menu_key = "ch2_morning"
    menu:
        "Take the pencil and work the column with her.":
            $ tamsin_bond += 1
            "I take the pencil out of her hair, which she hates, and the ledger off her knee, which she hates more, and I start adding the column from the bottom up, the way Dace taught me to check a tide-table."
            t "You can't read it."
            sor "I can add. You're carrying a seven that isn't there."
            "She looks. She swears, in her mother's language, the word Abena uses when the gas goes out."
            "We work it together for half an hour. I add; she tells me what the numbers are, and won't tell me what they're {i}for{/i}."
            "The bowl empties without either of us noticing. At the end the bottom line comes out to something she stares at for a long time, and then closes the book on."
            t "Thank you."
            "She says it to the cover of the ledger, not to me. But her shoulders have come down from round her ears, and when she hands the pencil back her fingers are a little warmer."
        "Leave the ledgers. Ask her what the Gazette map means.":
            "I tell her about the map outside the chandler's: three dots, one dotted line, a hundred and twenty yards."
            "She doesn't ask me which map. She reaches under her pillow and takes out the same page, torn from the morning's paper, with a fourth dot already pencilled in at the foot of the Tallow stair."
            t "It's not a curve. Curves are what Linus sees because he's a journalist and he wants a story. It's a {i}funnel{/i}. Water in a funnel goes faster the closer it gets to the neck."
            sor "And the neck is my pier."
            t "The neck is something {i}on{/i} your pier. I don't know what."
            "She says it to the paper, not to me, and I know her well enough to know when Tamsin Oduya is lying by leaving things out. She's very good at it. She learned it from the same ledgers."
    "Up on deck Abena is singing to the pot, an old ferry song with a tune that goes down and down and then, at the end of every verse, lifts. I find I'm humming it."
    t "Sorin."
    t "You were on the pier last night. Ruth told Mama the wardens came down at a run. Mama told me in the voice she uses for funerals. What did you see?"
    "There's the question. Six words, and under them a ledger rubbed so thin you could read through it."
    "I could tell her. I could tell her about the thing by Bollard Nine that wears my coat, and the date that changes on its wrist, and Ione with the lance. Tamsin is the only person in the city who might know what it means."
    "And Tamsin is sitting in a blanket at three in the afternoon with a white lock in her hair, eating rice her mother made her eat."
    $ retry_label = "ch2_tell_beat"
    jump ch2_tell_beat

label ch2_tell_beat:
    scene bg barge_cabin at bg_still
    camera at cam_reset
    show btamsin at bust_left
    $ menu_key = "ch2_tell"
    menu:
        "Keep the forecast to yourself. Tell her about the fight only.":
            jump ch2_kept
        "Tell her everything: the forecast, the date, Ione.":
            if tamsin_bond >= 3:
                jump ch2_told
            jump be07

label ch2_kept:
    "I give her the pier and keep the bollard."
    "The woman from the gantry. The lance and the line. The men who walked away up the boards in voices like sleepwalkers. The grey coat under the lamp. I tell it the way Ruth taught me, leaving out what I think."
    "She listens with the spoon in her mouth. When I've finished she takes it out and points it at me."
    t "You've left something out."
    sor "Several things. I left out how badly I made the tea."
    t "Sorin."
    sor "When I know what it is, I'll tell you. I promise. In ink, if you like."
    "She looks at me a long time. Then she nods, once, a reckoner's nod: the sum's been entered, the column isn't closed."
    t "In ink. I'm holding you to that. Every sum balances."
    jump ch2_settle_talk

label ch2_told:
    show btamsin grin at bust_left
    "So I tell her. All of it, the bollard and the coat and the boots to the sky, the date on the wrist, seven nights and then six. Ione's face over me, and the look on it that isn't hate."
    "She doesn't interrupt once. Tamsin, who interrupts the tide."
    "When I stop she sets the bowl down on the ledger, very carefully, so the rice won't spill on the figures."
    show btamsin -grin at bust_left
    t "Five nights."
    sor "Five nights."
    t "Then we have five nights, and that is a long time in sums. Pell held the whole sea for one hour. I can hold a clerk for five nights."
    "She says it lightly. Her hands aren't light at all. She has taken my wrist to find the pulse, and she's counting under her breath, and whatever she's counting makes her face go still."
    t "Don't tell anyone else. Not Ruth. Not Pell. {i}Especially{/i} not Pell. Promise me."
    sor "Why not Pell?"
    t "Because Pell has a room in the Clock Tower that nobody's ever seen the inside of, and I don't want to find out who it's for."
    "She lets go of my wrist and picks up the pencil, and on the inside cover of the ledger, where nobody would look, she writes a small date and draws a box round it, as the clerk on the Exchange ladder did."
    $ tamsin_bond += 1
    t "There. Now it's in my books too. You're not doing this alone, you idiot. Nobody does sums alone. That's how you get them wrong."
    jump ch2_settle_talk

label be07:
    hide screen clock
    $ store.retry_label = "ch2_tell_beat"
    "So I tell her. All of it: the bollard, the coat, the boots, the date on the wrist, Ione standing over me with the lance."
    "Tamsin doesn't say anything. She puts the bowl down. She pulls the ledger back onto her knee and opens it to a clean page, and she starts to write, fast, in figures I can't read."
    sor "Tam. What are you doing?"
    t "Moving it."
    "The pencil doesn't stop. The lines she draws on the page begin to glow at the edges, sea-green, the colour of the water under the Lampwick lamps."
    t "A forecast is just an account that hasn't closed. Accounts can be moved. You borrow from the next one along. You {i}pay the difference.{/i}"
    play sound "audio/sfx/bell_far.ogg"
    "Somewhere in the cabin a note sounds that has no bell to make it. The air goes cold and close, as before a storm."
    camera at shake_small
    play sound "audio/sfx/heartbeat.ogg"
    "I see the white in her hair spread, root to tip, like ink running the wrong way up a blotter."
    sor "Tamsin, stop—"
    t "Owed: five nights. Paid—"
    "She doesn't finish the sum. Her hand opens. The pencil rolls along the ledger and off the edge and onto the boards, and it's the loudest thing I have ever heard."
    "Her eyes are open. She's smiling a little, the way she does when a column comes out."
    "Her pulse under my fingers is slow, and slower, and then it's the slowest thing in the world."
    "Up on deck, Abena has stopped singing."
    call badend("BE07")
    return

label ch2_settle_talk:
    scene bg barge_cabin at bg_still
    show btamsin at bust_left
    "Before I go she makes me sit through a lecture, because Tamsin has never let me leave a room without one."
    t "You see them every night. The echoes. You told me once there's a man on the Sluice Row towpath you walk past every evening."
    sor "The baker. He carries a loaf. He slips at the bad step by the third bollard."
    t "And you walk past."
    sor "Everyone walks past. Nobody else can see him."
    t "There are two ways an echo ends, Sorin. One is that something drinks it. The other is that somebody finishes it."
    t "Every dead person had something they were in the middle of. A letter half written. A debt. A loaf. If somebody alive does the rest of it, the account closes. The echo doesn't have to play any more. We call it settling."
    sor "We?"
    t "Reckoners. The old ones. It's in the Almanac, at the back, where nobody reads." 
    "She looks at me over the bowl, and for a second she isn't eighteen and ill. She's the girl on the chandler's roof who used to make me count ferries until I fell asleep."
    t "It costs. You'd have to go in to find out what he wanted. You know what going in costs."
    sor "An hour."
    t "An hour of you. So choose your echoes carefully, clerk. You haven't got so many hours you can throw them at bakers."
    "She says it like a joke. She doesn't laugh, and neither do I."
    hide btamsin with dissolve
    stop music fadeout 3.0
    hide screen clock
    jump ch2_towpath

label ch2_towpath:
    scene bg bakery at bgc
    camera at cam_push(1.06, 14.0)
    with slowfade
    show screen clock("16:38")
    play amb "audio/sfx/amb_water.ogg" fadein 2.0 volume 0.6
    "The light goes early in December. By half past four the Sluice Row towpath is blue, and the lamps along the Cut are being lit one by one by a boy with a pole who whistles the same four notes at every lamp."
    "Penhallow's bakery is at the foot of Cooper's Stair, under the high-water stripe. The sign still says {i}A. PENHALLOW · BREAD · DAILY{/i} though it has been four years since there was an A. Penhallow to bake it."
    "At twenty to five, the door opens."
    show baker as echo_baker at Transform(xalign=0.62, yalign=1.0), ghost
    play echo "audio/music/echo_layer.ogg" fadein 1.5 volume 0.6
    "Nobody else on the towpath turns their head. A woman with a basket walks straight through the space where he is standing."
    "He's a broad man, floury to the elbows, in a cap and a long apron, and he comes out backwards, pulling the door shut with his hip, because both his hands are full."
    show insert loaf with insert_in
    show insert_dim
    "A loaf. A round cottage loaf with a cross cut deep in the top, wrapped in brown paper, with a word written on the paper in pencil that I can't read from here."
    hide insert_dim
    hide insert loaf with insert_in
    "He tucks it under his arm, checks the sky (it was raining four years ago too) and sets off up the towpath toward Sluice Row, walking fast: somebody is waiting for him, and dinner is getting cold."
    "In one hour he'll reach the third bollard, where the stones are broken and the water comes over at a spring tide. In one hour he'll slip, and go in, and the loaf will float for a while after he doesn't."
    "I know. I've watched it a hundred times from the other bank, on my way to the pier. I've watched it with my hands in my pockets."
    "Tamsin's voice in my head: {i}choose your echoes carefully.{/i}"
    $ retry_label = None
    $ menu_key = "ch2_baker"
    menu:
        "Step in. Find out who the loaf was for.":
            jump ch2_baker_in
        "Don't go in. Ask the living instead.":
            jump ch2_baker_ask

label ch2_baker_ask:
    "I don't go in. I've paid for one stranger's hour this week already."
    "Instead I go into the bakery, where a young man with a burn scar on his forearm is sweeping flour into a dustpan, and I ask him who Amos Penhallow used to carry bread to of an evening."
    jo "His sister. Up on Sluice Row. Every night at closing, rain or snow, the last loaf of the day. She's still up there. Never comes down." 
    jo "I'd take her one, but she won't open the door to me. She says I bake it wrong."
    "I buy the last loaf. He cuts the cross into it for me, deep, the Penhallow way, and wraps it, and doesn't ask why."
    "On Sluice Row an old woman opens her door two inches on the chain. I hold out the bread. She looks at it for a long time, and then at me, and then she takes it, and thanks me as she would thank any stranger, and shuts the door."
    "When I get back to the towpath the baker is walking toward the third bollard with his loaf under his arm, exactly as always. He doesn't look up. He doesn't know there was ever any other bread."
    play sound "audio/sfx/splash.ogg"
    "He slips. He goes in. The paper floats."
    "Whatever he was carrying wasn't only bread. I didn't know what the rest of it was, so I couldn't carry it for him."
    hide echo_baker with dissolve
    stop echo fadeout 2.0
    "I write it in the back of the tide-ledger that night, under {i}Bollard Nine{/i}: {i}Penhallow. Sluice Row. Not settled. Ask him next time.{/i}"
    hide screen clock
    jump ch2_shift

label ch2_baker_in:
    "I cross the Cut by the footbridge and fall in behind him on the towpath. Close enough to touch."
    camera at cam_push(1.25, 3.0)
    play sound "audio/sfx/glass.ogg"
    "The echo's edge feels the way the surface of the canal looks: cold, unbroken, waiting. I put my hand on it."
    scene bg bakery at bgc
    show insert loaf
    show insert_dim
    with flash
    play sound "audio/sfx/impact.ogg"
    camera at cam_drown
    nvl clear
    nv "Then I'm warm. I'm warm to the bone, an oven-warmth, the heat of a man who has stood at the bake since four in the morning, and my arms ache in a place I've never had an ache, and the loaf under my elbow is still hot through the paper."
    nv "My name is Amos. My knees hurt. I've had a good day: the new oven draws at last, after a month of smoking out the whole stair, and I want to tell her. I've been wanting to tell her since noon."
    nv "{i}Bet will want to hear about the oven.{/i} That's the thought. It's the whole of the thought. It sits in me like the warmth."
    nvl clear
    nv "I feel my hand (his hand) go to the paper and check the word written on it, a habit, a hand on a pocket for a key. I read it through his eyes."
    nv "{i}BET. The oven's fixed. Come down Sunday.{/i}"
    nv "That's what was unfinished. Not the bread. The bread's just the envelope."
    $ drowned += 1
    nvl clear
    nv "And as I read it, I feel something leave me."
    nv "It goes as a tooth goes, a pull and then a space. I know what it was because I watch it go: the chandler's roof, the summer Tamsin and I were fourteen, the night she taught me the ferry game. Lying on the warm leads, counting the night boats out of the harbour, a copper for every one with a green lamp. She won eleven coppers. I remember that she won eleven coppers."
    nv "Then I don't. There's the sentence, and nothing behind it."
    nvl clear
    hide insert_dim
    hide insert
    play sound "audio/sfx/heartbeat.ogg"
    camera at cam_reset
    scene bg bakery at bgc
    with flash
    play sound "audio/sfx/impact.ogg"
    show screen clock("16:52")
    "I let go at eight minutes to five, on the towpath, on my knees, with a lamplighter's boy staring at me from the next lamp."
    "{font=fonts/IBMPlexMono-Regular.ttf}{size=24}{color=#d9b26a}−1 hour   (drowned [drowned]){/color}{/size}{/font}"
    "I do the count, kneeling there, because I can't not."
    "There's the new place, smooth and still warm. A roof and a summer and a number I have just told myself and can't feel."
    "And beside it, there's another."
    "Older. Cold. A smooth place the size of a whole night, sitting next to the new one like a long-healed scar beside a fresh cut. I have never stepped into any echo in October. I'd swear to it. But the place where October should be is wiped flat."
    $ clue(4)
    "I get up. My knees are wet. I have forty-eight minutes, and the baker has a forty-eight minute walk."
    jump ch2_baker_run

label ch2_baker_run:
    play sound "audio/sfx/door.ogg"
    show screen clock("16:59")
    "The young man in the bakery has a burn scar on his forearm and flour to his eyebrows. He was Amos's apprentice. He doesn't say so; the scar says so, a baker's brand from a bad oven."
    jo "We're closing."
    sor "One loaf. A cottage loaf. Cut a cross in it, deep. The way he did."
    "He goes very still with the knife in his hand."
    jo "Who told you how he cut it?"
    sor "He did."
    "I don't know why I say it. It's the worst thing I could say. But Jory looks at me and something in his face gives, a crust under a thumb, and he cuts the cross deep without another word and wraps the loaf in brown paper."
    "I borrow his pencil. On the paper I write, in letters that are mine and not Amos's: {i}BET. The oven's fixed. Come down Sunday.{/i}"
    jo "The oven {i}is{/i} fixed. It was fixed the week he went in. He never got to say."
    jo "I bake in it every morning. It draws beautiful."
    camera at cam_whip(-400, 0.4)
    play sound "audio/sfx/whoosh.ogg"
    show screen clock("17:21")
    "Sluice Row is up the stair and across the old bridge. I run it. I haven't run anywhere since I was seven, and my lungs remind me why."
    scene bg street_rain at bgc
    with dissolve
    "Number nine is the narrow house with green shutters. The door has a chain and a woman behind it who opens it two inches."
    bet "If that's Jory with his bread, he can take it back down. He bakes it wrong."
    sor "It's not from Jory, Miss Penhallow. It's from Amos."
    "The door doesn't move for a long time."
    "Then the chain comes off."
    "She's small and very straight-backed, in black that has been black for four years. She takes the loaf from me in both hands, and she reads the paper, and her mouth moves as she reads it."
    bet "{i}The oven's fixed.{/i}"
    bet "He was always going on about that oven. It smoked out the whole stair. I told him a hundred times to get a man in."
    "She holds the loaf against her chest. She has been waiting four years to hold it. She doesn't ask how. People in the lower wards learned a long time ago not to ask the drowned how."
    bet "Sunday, he says. Well. I'll go down Sunday. I'll tell that boy his bread is wrong, and I'll stay for tea."
    "She shuts the door. I hear her put the loaf on the table, and pull out a chair, and sit."
    stop amb fadeout 2.0
    jump ch2_baker_settled

label ch2_baker_settled:
    scene bg bakery at bgc
    camera at cam_push(1.1, 10.0)
    with dissolve
    show screen clock("17:39")
    "I get back to the towpath with one minute left."
    show baker as echo_baker at Transform(xalign=0.5, yalign=1.0, alpha=0.55)
    "He's there. Broad back, cap, apron, the loaf under his arm, walking fast toward the third bollard, toward the broken stones and the black water slopping over them."
    "Every night for four years, at this step, he slips."
    camera at cam_push(1.25, 2.0)
    "Tonight he stops."
    "He stops one stride short of the broken stone, as if somebody had called his name from up the stair. He turns his head toward Sluice Row. He stands there with the rain coming down on him and not wetting him at all."
    "Then he takes the loaf out from under his arm and sets it on the bollard, very carefully: a parcel left on a step for someone who'll be down for it."
    show baker as echo_baker at Transform(xalign=0.5, yalign=1.0, alpha=0.55), fade_out_sp
    stop echo fadeout 4.0
    play amb "audio/sfx/amb_rain_harbour.ogg" fadein 3.0 volume 0.35
    "And he goes. Not into the water. He just thins, from the edges in, the way breath goes off a window, until there's nothing on the towpath but rain and the lamp and the loaf on the bollard."
    "And then not the loaf."
    "It's seventeen forty. In four years it is the first time that minute has passed on Sluice Row without anyone drowning in it."
    $ settled += 1
    $ wren_lucid += 1
    "{font=fonts/IBMPlexMono-Regular.ttf}{size=24}{color=#9fd6c0}settled: [settled]{/color}{/size}{/font}"
    "I stand there a long time. I lost a summer for this, and an old woman will go down to a bakery on Sunday and tell a young man his bread is wrong. It's the best trade I've ever made, and I'll never remember what I paid."
    hide screen clock
    jump ch2_shift
