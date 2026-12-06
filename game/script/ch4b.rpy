## THE DROWNED HOUR · Chapter 4 "Low Water", part B: the Market of Last Hours, 23:30 to 01:40. Set piece 6.
## The Tallow basin drained to the mud; echo-sellers' lantern rows; the lamp-glasses (a Sodden stall of last hours);
## Mother Kell at the last stall (silent, far; the Sodden bow, third time); two Tallied thralls; Ione wears a dead
## fencing-master's hour (Wearing 1, no menu); the cost; the fog; the timed choice (6 s); BE12 Thirst, BE14 Strangers,
## BE08 (Night 4 text); up the Tallow stair: the tag on the glass (clue 21, first planting).
## Staging (spec §P2 set piece 6, 12 shots): 1 wide basin push 1.00->1.08 / 9 s; 2 seller planes drifting opposite
## ways 12 px/s; 3 lamp-glasses insert; 4 Kell far, bow; 5 Kell trims a wick; 6 thralls in; 7 the glass breaks;
## 8 ione_eyes_1 insert; 9 the double (market6); 10 three hits, flash + sound each; 11 the cost (bust); 12 fog + bell.

label ch4_market:
    $ retry_label = None
    $ dh_setpiece = True
    scene black with slowfade
    show screen clock("23:30")
    stop music fadeout 4.0
    play amb "audio/sfx/amb_water.ogg" fadein 4.0 volume 0.22
    play echo "audio/sfx/amb_gala.ogg" fadein 6.0 volume 0.25
    "We go down at half past eleven, by the Tallow stair, the one with the iron rail that ends four steps short of the bottom."
    "Below the last step there is no water. There is mud, black and shining, sloping away into the dark, and the smell that comes up off it is a hundred years old."
    scene bg market_low_water at bgc
    show market_lanterns at parallax3(1)
    camera at cam_push(1.08, 9.0)
    with slowfade
    $ qa_mark("market1")
    "And there is the market."
    "The whole floor of the Tallow basin, drained to its bones. Hulls lie on their sides on the mud where they sank, ribs showing, and between them, in long crooked rows, there are lanterns."
    "Not lamps. Lanterns: green-white, low, the colour of something seen through deep water. Hundreds of them."
    "They go away down the basin towards the sea-lock in rows that bend with the old channels, so that the whole thing looks like a street plan drawn in light on the bottom of the world."
    show echo_sellers_a at sellers_drift(1, 12.0)
    show echo_sellers_b at sellers_drift(-1, 12.0)
    with dissolve
    "Under the lanterns, people. Or the shapes that people leave. They move between the stalls without hurry, faint and green at the edges, and their feet leave no marks in the mud."
    "Some of them are selling. Most are only standing, the way the lighterman stood on the steps, looking at something nobody else can see."
    show bione at bust_left with dissolve
    io "Don't touch anything. Don't take anything you're offered. Don't tell anyone your name, and if anyone tells you theirs, forget it."
    sor "That's a lot of rules for a market that isn't there."
    io "It's a lot of market for a place with no rules. Walk on my left. Keep your hands in your pockets."
    "The noise is the strangest thing: a low continual murmur with no words in it at all, a crowd heard through a wall. It goes in at the ears and settles somewhere behind the breastbone."
    hide bione with dissolve
    "We walk between the rows. On the stalls, on boards laid across the mud, there are lamps: old ship's lamps, glass globes with brass caps, the kind they hung in the lighthouse I sat in this afternoon. Each one has a little light inside it, not a flame. Something that moves."
    show insert lamp_glasses with insert_in
    $ qa_mark("lamp_glasses")
    nvl clear
    nv "Every globe has a paper tag on a string, and every tag has a time on it, written in a hand that shakes."
    nv "{font=fonts/IBMPlexMono-Regular.ttf}04:10{/font} · a fencing-master's lesson, the last one, the one where the pupil finally touched him."
    nv "{font=fonts/IBMPlexMono-Regular.ttf}02:58{/font} · a girl on the river the winter it froze, skating out further than she'd been told."
    nv "{font=fonts/IBMPlexMono-Regular.ttf}23:15{/font} · a rigger in the topmast of the {i}Anne Pallister{/i}, with the whole harbour lit below him."
    nv "{font=fonts/IBMPlexMono-Regular.ttf}01:01{/font} · a pilot bringing a ship in through fog by the sound of one bell."
    nvl clear
    hide insert lamp_glasses with insert_in
    "Last hours. Each in its own glass, kept back from the water and sold here once a year to the only customers who can wear them."
    "I think of the cold room at the Tallow, of the warden's slate with the names on it, and I put my hands deeper in my pockets."

label ch4_kell:
    show screen clock("23:52")
    "At the far end of the row, where the basin floor dips towards the old sea-lock, there's a stall that is different from the rest."
    show kell at kell_far(0.82)
    with dissolve
    "A woman sits behind it on a crate. She is old, and very still, and she's wet through: her shawl is dark with it and her hair is plastered flat, and there is a little pool on the mud around her feet that doesn't run away."
    "She is the only thing in the market that is properly lit. Her lamp is real oil, a real flame, turned down low."
    "As we come near, she lifts her head and looks at Ione, and then at me. Then she bows."
    "Not a nod. A bow from the waist, slow, sitting down, with one hand flat on her breastbone and the other out to the side, palm up, the way the wardens bow to a coffin going past on a barge."
    $ clue(15)
    "I've seen it twice before. Seven of them on the drowned steps across the Cut the first night, from the waist, a funeral bow."
    "A whole congregation of them the second night, small and exact, a clerk's bow across a counter. Now this one, slow and open-handed, and meant for me. The Sodden bow to the ones the water owes."
    "Ione stops dead beside me. She doesn't bow back. She stands there with the lance grounded and her face doing nothing at all."
    "The old woman's eyes stay on me. She is waiting for something."
    $ menu_key = "ch4_bow"
    menu:
        "Bow back, the way she did: hand on the breastbone, the other open.":
            jump ch4_bow_yes
        "Look away. Ione said not to give anyone anything.":
            jump ch4_bow_no

label ch4_bow_yes:
    $ bowed_to_kell = True
    "I take my hands out of my pockets. I put the right one flat on my chest, and hold the left one out, palm up, and bend from the waist as far as I can without falling on the mud."
    "When I straighten up, the old woman is still looking at me. Something in her face has changed, a door left on the latch."
    "Beside me, Ione lets out a breath she didn't need."
    jump ch4_wick

label ch4_bow_no:
    "I look away, at the hulls, at the lanterns, at anything. When I look back the old woman has lowered her eyes to her lamp, and whatever she was waiting for, she has stopped waiting for it."
    "Ione's hand closes on my sleeve for a second, then lets go. I can't tell whether that was thanks or disappointment."
    jump ch4_wick

label ch4_wick:
    "The old woman reaches into her shawl and takes out a pair of scissors, long-bladed, the kind they use on lamp-wicks. She opens the little door in the side of her lamp and trims the wick, and the flame jumps up clear and steady."
    "Her hands are brown and broad. Across the back of the left one there's a white scar, long and puckered, the kind a gaff hook makes."
    $ clue(20)
    "She trims, and she hums. No words. A tune that goes up and round and comes down on the fourth line and stays there."
    if heard_rhyme:
        "I know it. I heard it this afternoon, under Ione's breath, in a glass room on the sea-wall. {i}One for the bar and two for the quay.{/i} The same tune, the same fall on the fourth line, the same hands."
        "I look at Ione. Ione is looking at the old woman's hands, and her face is the face of someone looking in a mirror that has started to show the wrong room."
    else:
        "A lamp-keeper's tune, a counting tune. I don't know it. But Ione's mouth is moving with it, silently, the way your feet move to a dance you were taught as a child."
    io "Mother."
    "It isn't a name. It's a title, the kind you give a woman who keeps a lock or a light. Ione says it the way you say grace."
    "The old woman says nothing at all. She closes the little door on her lamp. She does not look at Ione again."
    show bione soft at bust_left with dissolve
    io "She's the one I came to see. She won't speak to me. She never has. But she bowed to you, clerk, and she trimmed the wick, and that's more than she's done for anyone in twenty years."
    sor "Who is she?"
    io "Someone who kept a light. Leave it."
    hide bione with dissolve

label ch4_thralls:
    show screen clock("00:20")
    hide kell with dissolve
    $ fight_start()
    $ stem("perc", 0.0, 0.1)
    $ stem("str", 0.0, 0.1)
    $ stem("lead", 0.0, 0.1)
    $ stem("perc", 0.8, 1.5)
    "The murmur of the market changes. It doesn't get louder. It gets thinner, the way a crowd goes quiet at the back first."
    show thrall_a at thrall_at(0.2)
    show thrall_b at thrall_at(0.78, True)
    with dissolve
    play sound "audio/sfx/steps_boards.ogg" volume 0.6
    "Two men are coming up the row between the stalls. They walk where they have been told to walk. Grey coats, buttoned to the neck. Their faces are pleasant and empty, and they don't blink often enough."
    "On each of their lapels, where a warden wears his badge, there is a small brass tally-disc with a number punched in it."
    show bione at bust_left with dissolve
    io "Tallied. Crane's. He's lent them an hour or two of something to make them walk, and he'll take it back with interest."
    sor "What do they want?"
    io "What's in my coat. What's on my wrist. What you are, if they've been told what you are. They'll find out at the end of the row which one of those it was."
    "The first of them stops at a stall and picks up a glass, and the seller, a faint green shape with no face, lets him take it without a sound. He reads the tag. He puts it in his pocket."
    io "They're buying fights. Every hour on this mud with a blade or a fist in it. Somebody wants an army for the seventh."
    "The second one has seen us. He touches his companion's sleeve. They both turn their heads at the same time, the same distance, like two dolls on one string."
    hide bione with dissolve
    "Ione steps out in front of me, into the open mud between the rows. She looks at the stall beside her, at one glass on it. Tag: {font=fonts/IBMPlexMono-Regular.ttf}04:10{/font}."
    "She picks it up without asking and without paying, and the seller does not stop her, and I understand that this, too, is a kind of paying."

label ch4_wear1:
    $ stem("str", 0.8, 0.5)
    show ione guard at sp_center
    with dissolve
    play sound "audio/sfx/glass.ogg"
    with flash
    "She breaks the glass in her fist."
    show cut_eyes at cutin(0.42, 1)
    play sound "audio/sfx/whoosh.ogg" volume 0.7
    if DH5_HAS["ione_eyes_1"]:
        show insert ione_eyes_1 with insert_in
    "For one moment her eyes are the wrong shape. Narrower. Older. A man's eyes, grey, measuring, set in her face."
    if DH5_HAS["ione_eyes_1"]:
        hide insert ione_eyes_1 with insert_in
    $ n4_wear()
    $ stem("lead", 0.9, 0.3)
    "Then she moves, and it isn't her moving."
    hide ione
    show ione lunge as ione_main at wear_lunge(0.52)
    show ione lunge as ione_ghost at ghost_offset(0.52)
    play sound "audio/sfx/whoosh.ogg"
    with flash_white
    $ qa_mark("market6")
    "She doesn't hold the lance as a whaler holds it any more. She holds it as a fencer holds a sword: point low, hand light, weight on the back foot, and a faint grey second Ione moves a breath behind her, finishing each step she starts."
    play sound "audio/sfx/clang.ogg"
    camera at cam_pulse(1.05)
    with flash
    "The first Tallied man comes in with a short iron bar. She doesn't parry. She steps off the line, an inch, and the bar goes past her ear, and the butt of the lance taps his wrist as it passes, almost politely."
    "The bar falls in the mud. He looks at his hand. It doesn't seem to be his any more."
    play sound "audio/sfx/impact.ogg"
    camera at shake_small
    with flash
    "The second comes from her blind side. She turns on the ball of one foot, the grey double turning a moment after, and puts the lance point in the hollow of his shoulder, not deep, exactly as deep as a lesson."
    "{i}Touché{/i}, someone says, a long way off, in a voice that isn't hers. An old man's voice, pleased."
    play sound "audio/sfx/clang.ogg"
    camera at cam_whip(-380, 0.3)
    with flash
    "The first one has the bar again. She takes it off him with a twist that I don't see, only hear, and lays the flat of the lance across the side of his head, and he sits down in the mud and stays there."
    "The tally-disc on his lapel has gone dark. The second one takes his friend under the arms and they go away up the row, between the stalls, not running, as if they had remembered an appointment."
    hide ione_ghost with dissolve
    $ stem("lead", 0.0, 2.0)
    $ stem("perc", 0.3, 2.0)
    "Ione stands in the middle of the mud with the lance held foil-fashion, point down. She stays so for a long breath. Then her hand changes on the shaft, and it's a whaler's lance again, and she looks down at it as if she'd never seen one."
    hide ione_main
    show bione hungry at bust_left
    with dissolve
    io "Clerk. What was his name? The man in the glass."
    sor "There wasn't a name. Only the time. Ten past four."
    io "I knew it a moment ago. I knew how he took his tea. I knew the name of the boy who finally touched him."
    "She shuts her eyes."
    io "That's gone now. And something of mine went with it. I don't know what. I'll find out when I reach for it."
    "She says it the way you'd say you'd lost a glove. I can see her checking, the way I check after a crossing: her name, the lance, the tide. Something else, smaller, that she doesn't tell me."
    io "There. That's what wearing costs. One stranger's hour gone out of the world, and a piece of me paid for the privilege. Now you've seen it."
    if ione_trust >= 4:
        io "Ask me tomorrow what went. If I can't tell you, you'll know it was something I'd have wanted to keep."
        sor "And if you can?"
        io "Then it was something I'd forgotten anyway, and it's no loss."
    else:
        "She turns away before I can answer, and wipes the lance-head clean on the mud."

label ch4_row_beat:
    $ retry_label = None
    $ stem("str", 0.6, 1.0)
    show screen clock("00:41")
    "The market has gone quiet around us. The faint green shapes have drawn back from the open mud. Away down the row, at the end where the two Tallied men went, there's movement: more grey coats, four or five of them, coming back."
    io "He's sent the rest. We can't do that again for each one."
    "She's swaying. The hunger has her by the back of the neck; I can see it in the way her eyes keep going to my wrist and then dragging away."
    io "Choose, clerk. There's a rigger's hour on that stall, eleven at night in a topmast with the harbour under him. I could go up the hulls with it and be out of the basin before they reach us. Or I take your wrist, and I'm strong enough to walk through them."
    if crane_knows:
        io "And we can't simply run. You showed the coin at the gate. Every one of them knows which way we'll go."
    else:
        io "Or we simply run, and hope the mud's kind."
    $ menu_key = "ch4_row"
    menu:
        "\"Wear the rigger's hour. Get us up the hulls.\"":
            jump ch4_row_wear
        "Hold out your wrist. \"Take what you need.\"":
            jump ch4_row_bite
        "\"Neither. We run.\"" if not crane_knows:
            jump ch4_row_run

label ch4_row_wear:
    $ n4_wear()
    play sound "audio/sfx/glass.ogg"
    with flash
    "She breaks the second glass. The rigger's hour goes over her, and she shivers once."
    "She goes up the side of the nearest hull rib by rib, and pulls me after her by the collar, and then we're running along a keel thirty feet above the mud with the lanterns going by below us, a lit street seen from a roof."
    "She knows where every rib is. She knows which plank will hold. She's laughing, a young man's laugh, in a topmast with all the harbour lit below him, on the last night of his life."
    "At the end of the keel she stops laughing. It goes out of her face all at once."
    io "Two."
    "She says nothing else about it. I don't ask what went with him."
    jump ch4_fog

label ch4_row_bite:
    $ n4_bite()
    $ ione_trust += 1
    play sound "audio/sfx/heartbeat.ogg"
    show cut_eyes at cutin(0.42, -1)
    "She takes my wrist the way you take a cup somebody has filled for you without being asked: carefully, with both hands."
    "The cold goes in. An hour goes out. A Wednesday, I think, with rain, and somebody laughing in the next room. Then it's gone, and I'm standing on the mud with one hand on her shoulder to keep upright."
    io "Thank you."
    "She says it to my wrist, not to me. Then she straightens, and the colour is back in her eyes, the old amber, and she walks up the row at the grey coats without slowing."
    "They part for her. Not one of them lifts a hand. I walk behind her through the gap and I can feel their pleasant empty faces turning, all together, to watch us go."
    jump ch4_fog

label ch4_row_run:
    $ n4_neither()
    if has_hook:
        "We run. The grey coats come after us between the stalls, and they're faster on the mud than we are, and at the end of the row there's the sea-lock wall, sheer and slimed, twelve feet high."
        play sound "audio/sfx/clang.ogg"
        camera at shake_small
        "I've still got Ione's hook in my coat, the boat-hook head from the gantry. I throw it the way the lightermen throw a line, and it bites on the coping, and we go up the rope hand over hand with the first of them grabbing at my boots."
        "At the top she sits down on the wall, breathing hard for someone who doesn't need to breathe, and looks at me. I've done something unexpected and slightly rude."
        io "You kept that."
        sor "You didn't ask for it back."
    else:
        $ forecast += 1
        "We run. The grey coats come after us between the stalls, and they're faster on the mud than we are, and the only way out is the old channel, where the water is still knee-deep and black."
        play sound "audio/sfx/splash.ogg"
        camera at shake_small
        "We go in. The cold takes my legs to the knee and then to the thigh, and the current pulls, and for a moment I see the forecast flicker on the black water ahead: my own face, upturned, with lantern-light on it."
        "Then we're out on the far side, on the mud, and the grey coats have stopped at the edge of the channel. Wet is a door they haven't been given the key to."
    "Ione is hungrier than she was. I can see it. She keeps her hands in her own pockets now."
    jump ch4_fog

## ---------------- the fog and the timed choice (menu 6) ----------------
label ch4_fog:
    $ stem("perc", 0.0, 3.0)
    $ stem("str", 0.4, 3.0)
    show screen clock("01:01")
    play sound "audio/sfx/bell_far.ogg" volume 0.6
    "Then the fog comes in off the sea, all at once, the way it does on low-water nights, and the market goes out."
    jump ch4_fog_beat

label ch4_fog_beat:
    $ dh_setpiece = True
    $ retry_label = "ch4_fog_beat"
    $ n4_snap()
    $ dh_drowned_before = drowned
    $ dh5_timed_snap = (worn, drowned, hunger)
    scene bg market_low_water at bgc
    show fog_wall
    camera at cam_reset
    with dissolve
    "White. Everything white and wet and close. I can't see my own hands. I can hear the grey coats somewhere behind us, walking without hurry, the way men walk when they know where the door is."
    play sound "audio/sfx/bell_far.ogg" volume 0.45
    "And far off, out past the sea-lock, a bell. One stroke, then nothing, then one stroke."
    show bione hungry at bust_left
    io "Clerk. I can't see. Tell me what to do, and be quick."
    $ dh_timed = 6.0
    $ dh_timed_default = 0
    $ dh_timed_label = "stand still and listen"
    $ qa_mark("timed4")
    $ menu_key = "ch4_fog"
    menu:
        "Stand still and listen.":
            jump ch4_fog_listen
        "\"The pilot's hour. Wear it. Find the channel.\"":
            jump ch4_fog_pilot
        "\"Take my wrist again. Then we run.\"":
            jump ch4_fog_wrist

label ch4_fog_listen:
    $ n4_neither()
    $ n4_timeout_check()
    $ retry_label = None
    "I stand still. I put my hand on her arm, and she lets me, and we stand there in the white with the grey coats walking somewhere near and the bell going, once, and once, and once."
    if bowed_to_kell:
        "Then, to the left, very low, a light. Real oil. A real flame, turned up. It doesn't move. It waits."
        "We go to it. The old woman is standing on the mud with her lamp held at the height of her head, the way a keeper holds a lamp at a door, and when we reach her she turns without a word and walks, and we walk behind her, and the fog closes behind us."
        "She brings us to the foot of the Tallow stair. Then she lowers the lamp, and bows once, and goes back into the white, and I don't see her go."
    else:
        $ forecast += 1
        "Nothing comes. The bell goes, and goes. In the end I take us towards it, because it's the only thing in the world that has a direction."
        play sound "audio/sfx/splash.ogg" volume 0.6
        "We wade the old channel to the waist, cold enough to stop the heart, and in the black water, for one stroke of the bell, I see my own face looking up at me, eyes open, very calm."
        "Then the stair, and the iron rail that ends four steps short of the bottom, and my hands on it."
    jump ch4_be12_check

label ch4_fog_pilot:
    $ n4_wear()
    $ n4_timeout_check()
    if worn >= 3:
        jump be14
    $ retry_label = None
    play sound "audio/sfx/glass.ogg"
    with flash
    "She breaks the pilot's glass. For one stroke of the bell she stands with her head on one side, listening, a pilot on a bridge."
    "Then she takes my hand and walks straight into the white, and I follow, and the bell is on our right and then behind us, and every step lands on something firm."
    "At the foot of the Tallow stair she lets go of me and stands very still, counting something on her fingers, the way I count after a crossing."
    io "Still here. Still here."
    jump ch4_be12_check

label ch4_fog_wrist:
    $ n4_bite()
    $ n4_timeout_check()
    if drowned >= 5:
        jump be08_n4
    $ retry_label = None
    play sound "audio/sfx/heartbeat.ogg"
    show cut_eyes at cutin(0.42, 1)
    "I hold it out in the fog without being able to see her, and her cold hands find it."
    "A morning goes. A morning with frost on the booth window and my breath on the glass. I feel it go the way you feel a tooth come out: a pull, then a smooth place."
    "Then we run, into the white, and she's strong enough now to carry me when I fall, and I fall twice. At the foot of the Tallow stair she puts me down on the step."
    jump ch4_be12_check

## ---------------- BE12 check: a starving Unclocked does not choose ----------------
label ch4_be12_check:
    if hunger >= 5:
        jump ch4_be12_beat
    jump ch4_stair

label ch4_be12_beat:
    $ retry_label = "ch4_be12_beat"
    $ n4_snap()
    scene bg market_low_water at bgc
    show fog_wall
    camera at cam_reset
    show bione hungry at bust_left
    with dissolve
    play sound "audio/sfx/heartbeat.ogg"
    "At the foot of the stair Ione sits down on the bottom step, and doesn't get up."
    "She is the wrong colour now, not grey but white, the white of salt on a cuff. Her hands shake on the lance. Her eyes have gone past amber into something flat and pale, and they are on my wrist, and they don't drag away."
    io "Clerk. I'm at five. Do you understand me? At five I don't choose any more."
    io "Give me your wrist now, while I'm still the one asking. Or go up the stair without me and don't look back."
    $ menu_key = "ch4_be12"
    menu:
        "Kneel and give her your wrist.":
            jump ch4_be12_feed
        "\"Not tonight. You'll hold till dawn.\"":
            jump be12

label ch4_be12_feed:
    $ n4_bite()
    $ retry_label = None
    play sound "audio/sfx/heartbeat.ogg" volume 0.6
    "I kneel on the wet step and give it to her. She takes it carefully. It hurts her more than me."
    "An evening goes. I don't know which. When she lets go her hands have stopped shaking."
    io "Don't wait so long again. I'm not always this polite."
    jump ch4_stair

## ---------------- up the Tallow stair: the tag (clue 21, first planting) ----------------
label ch4_stair:
    $ retry_label = None
    $ dh_setpiece = False
    show screen clock("01:32")
    scene bg canal_night at bgc
    show rain_far
    camera at cam_tilt_up(240, 2.4)
    with dissolve
    play sound "audio/sfx/splash.ogg" volume 0.7
    camera at shake_small
    "The tide has turned. At the bottom of the Tallow stair the water is coming back, already over the last step and rising, and the market is going under behind us, lantern by lantern."
    "We go up. Ione first, me after, with my hand on the iron rail where it starts, four steps up. At the top she sits on the coping with her back against the bollard and her eyes shut."
    $ stem("str", 0.0, 4.0)
    stop echo fadeout 4.0
    "There's something in my coat pocket that wasn't there. A glass. A small one, empty now, cracked across. The pilot's, or the rigger's, or the fencing-master's, I don't know. One of the Tallied must have dropped it, or one of the sellers pushed it on me in the fog."
    show insert glass_tag with insert_in
    $ qa_mark("tag4")
    "It still has its tag on a string. Paper, a little damp. No time written on it. Only a word, in ink: {i}Settled.{/i}"
    "I know the hand. I don't know how I know it. A slanting copperplate, careful, the capital S drawn with a little loop at the top, the hand of somebody who was taught to write by a good teacher and never forgot."
    $ clue(21)
    "I've seen it somewhere this week. On something I held. I can't put the name to it. That's the kind of thing I used to be able to do."
    hide insert glass_tag with insert_in
    "I put the tag in my waistcoat pocket, with the ticket punch, and sit down on the coping next to Ione to wait for my legs to come back."
    $ fight_stop()
    jump ch4c_start

## ---------------- bad ends of Night 4 ----------------
## BE12 Thirst: a starving Unclocked does not choose. Restores hunger/worn/drowned to their values at the menu.
label be12:
    $ store.retry_label = "ch4_be12_beat"
    $ n4_restore()
    play sound "audio/sfx/heartbeat.ogg"
    camera at cam_red
    "I tell her no. I tell her she'll hold till dawn, that the light's only five hours off, that I'll sit with her."
    "She looks at me, and I watch her stop being the one asking."
    play sound "audio/sfx/impact.ogg"
    camera at shake_big
    "There isn't any pain. There's cold, all at once, everywhere, and then an hour goes, and another, and another, the way the market went under: lantern by lantern, row by row, all the way to the sea-lock."
    "When the tide comes up the Tallow stair it finds a clerk sitting on the bottom step with his back to the wall, quite comfortable, looking at nothing."
    "It finds nobody else. She's gone up the stair and along the wall, very fast, with her hand over her mouth."
    call badend("BE12")
    return

## BE14 Strangers: three hours worn in one night and nobody comes back.
label be14:
    $ store.retry_label = "ch4_fog_beat"
    $ n4_restore()
    play sound "audio/sfx/glass.ogg"
    with flash
    "She breaks the pilot's glass. She walks into the fog with her head on one side, listening, and she finds the channel, and she finds the stair."
    "At the top of it she turns round and looks at me. Politely. The way you look at a stranger who has followed you up a stair."
    show bione at bust_left with dissolve
    io "Do I know you, sir?"
    "Her voice is a man's voice, steady, used to giving orders on a bridge in bad weather. Then it's a girl's, very young, out of breath from skating. Then a rigger's, laughing. None of them is hers."
    "Three hours worn in a night. A fencing-master, a rigger, a pilot. They've gone on her like coats, one over another, and there's nobody left underneath to take them off."
    sor "Ione."
    io "Is that someone? I'm afraid I've never heard the name. Good night."
    "She goes along the wall into the fog, walking like a pilot, then like a skater, then like nobody at all."
    call badend("BE14")
    return

## BE08 Waterlogged, Night 4 text: the wrist again in the fog at drowned >= 5.
label be08_n4:
    $ store.retry_label = "ch4_fog_beat"
    $ n4_restore()
    $ store.drowned = store.dh_drowned_before
    scene bg harbour_night at bgc
    show insert_dim
    with flash
    play sound "audio/sfx/whoosh.ogg"
    camera at cam_drown
    "I hold out my wrist in the fog and she takes it, and the cold goes in, and keeps going."
    "A Tuesday. A Wednesday with rain. A morning with frost on the booth window. My mother's thread. The ferry song. The name of the first boat I ever sold a ticket for."
    play sound "audio/sfx/splash.ogg"
    camera at shake_small
    "When it stops I'm sitting on the Tallow stair with the tide coming up round my boots, and there's a woman with very cold hands holding my face and saying a word, over and over."
    "I'd like to know what it means. I've a feeling it was mine."
    call badend("BE08")
    return
