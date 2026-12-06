## THE DROWNED HOUR · Chapter 4 "Low Water", part C: 01:40 to dawn.
## Back to Pier Nine along the Cut; Joss's echo at 02:02 (let her take it, or keep it for settling); the wet and dry
## rule spoken (knows_wet; Almanac page 4); at ione_trust >= 5 Sorin does the sum aloud and she says "Yes."; the dawn
## toll (pay it, or let her salt); the tag beside the RSVP card (clue 21, second planting: the same hand, whose he does
## not know); the hook at 05:55 (Pim at the window). End of Night Four (milestone M4).
## Night 4 must not say who hired Ione, what the contract is, or whose debt it is (that is Night 6).

label ch4c_start:
    $ retry_label = None
    show screen clock("01:44")
    scene bg canal_night at bgc
    show rain_far
    camera at cam_slowpush(1.0, 1.04, 16.0)
    with slowfade
    play amb "audio/sfx/amb_rain_harbour.ogg" fadein 3.0 volume 0.35
    "Eighty yards from the top of the Tallow stair to my window. I've walked it every night for two years and never counted it. Tonight I count it: a hundred and four steps, and Ione beside me, not making a sound on any of them."
    "The rain has come back. It falls on the Cut and on the sea-wall and on the backs of my hands, and it doesn't fall on her. It goes round her, the way water goes round a stone."
    show bione at bust_left with dissolve
    io "You're going to open the booth."
    sor "It's my shift. Ruth will have had a relief man in till one. After one there's nobody."
    io "Nobody's been taking tickets for an hour, then. Half the lower wards will have crossed for nothing."
    sor "Half the lower wards cross for nothing anyway. They just wait till I'm looking at the kettle."
    "That gets a sound out of her that is very nearly a laugh. It's the first since the lamp room."
    hide bione with dissolve
    scene bg booth at bgc
    camera at cam_reset
    with dissolve
    play sound "audio/sfx/door.ogg" volume 0.6
    play music "audio/music/booth_night.ogg" fadein 4.0 volume 0.4
    "The booth smells of stove and wet wool and the end of somebody else's tobacco. The relief man has left the punch on the wrong hook and the cash tin unlocked with fourpence in it and a note: {i}All quiet. Kettle's bust. F.{/i}"
    "The kettle isn't bust. You have to hold the lid down. Nobody ever believes me."
    "I light the stove. Ione sits on the high stool by the window with the lance across her knees, where Tamsin sits when she brings the noodles, and looks out at the pier."
    show bione soft at bust_left with dissolve
    io "This is a good window."
    sor "It looks at a pier."
    io "It looks at the whole pier and the steps and the deep-water end. Anyone who comes along those boards, you see them first. You'd have made a good lamp-keeper."
    "I put the kettle on and hold the lid down."
    jump ch4_joss

## ---------------- 02:02: Joss's echo ----------------
label ch4_joss:
    show screen clock("01:59")
    "At a minute to two the cold comes off the water in a sheet. I know it now. I've known it every night since Sunday."
    hide bione with dissolve
    show screen clock("02:02")
    show cabman as echo_joss at sp_far(0.62), ghost
    $ qa_mark("joss4")
    play sound "audio/sfx/steps_boards.ogg" volume 0.5
    "Joss comes along the boards from the gantry end in his lighterman's jacket and his soft old hat, with the boathook on his shoulder that isn't there. He walks to the deep-water end, by Bollard Nine, where the steps go down."
    "He stops at the top of the steps. He turns his head, the way he did last night, to look at the only warm light on the whole pier, which is my booth window. Which is me."
    "And then he goes on looking. Last night he looked for a breath and went down. Tonight he stands there, with his head turned, as if he were waiting for somebody to come out of the booth and say something."
    show bione hungry at bust_left
    show cabman as echo_joss at sp_far(0.62), far_dim
    with dissolve
    io "He's thinner than he was."
    sor "Echoes get thinner?"
    io "They wear out. Anything used every night wears out. Four more nights and he'll be a draught on the steps that makes the wardens turn their collars up. A week after that, nothing."
    "She's looking at him the way she looked at my wrist on the mud. Then she looks at the stove instead, very deliberately."
    io "I could take him, clerk. Now. He's ripe; it would hardly be a mouthful. I'd be at one, and I'd stay at one till Sunday."
    io "But then he's gone. Not settled. Not finished. Gone, the way the fencing-master went. And whatever he's waiting at the top of those steps to hear, nobody ever says it to him."
    sor "And if he stays?"
    io "Then he stays, and walks, and gets thinner, and you've got four nights to find out what he's waiting for and say it. That's settling. It's slow, and it's cold, and it's the only thing in this city that leaves the dead better off than it found them."
    "She says it without looking at me. She is holding the edge of the stool with both hands."
    $ menu_key = "ch4_joss"
    menu:
        "\"Leave him. I'll find out what he's waiting for.\"":
            jump ch4_joss_keep
        "\"Take him. You need it more than he does.\"":
            jump ch4_joss_take

label ch4_joss_keep:
    if hunger <= 3:
        $ ione_trust += 1
        "Ione lets out a breath that she doesn't need, and takes her hands off the stool."
        io "Good. I hoped you'd say that. I didn't want to be the one who said it."
        "Down at the deep-water end, Joss turns his head back to the water, and goes down the steps, and the cold goes out of the air."
        "I write it in the back of the ticket book, under the stub of the last fare: {i}Joss. 02:02. Bollard Nine. Turns to look at the booth. Waiting for something.{/i}"
    else:
        "Ione doesn't answer. She sits for a moment longer with her hands on the stool, looking at Joss. Then she gets up."
        io "Then I can't sit here. Not with him there and me the way I am. I'll be on the wall."
        "She goes out of the booth without the door making a sound, and along the boards past Joss without looking at him, and away into the rain towards the sea-wall."
        "Joss turns his head back to the water, and goes down the steps."
        "I write it in the back of the ticket book: {i}Joss. 02:02. Bollard Nine. Turns to look at the booth. Waiting for something.{/i} My hand isn't steady."
        "She comes back at half past three, with her hair dry in the rain and her eyes no better, and sits on the stool again. Neither of us mentions it."
    jump ch4_wetdry

label ch4_joss_take:
    $ ch4_fed_joss = True
    $ hunger = max(0, hunger - 2)
    $ ione_trust -= 1
    "She looks at me for a long moment. She is waiting for me to take it back. I don't."
    io "As you say, clerk."
    "She goes out of the booth and along the boards. Joss is still standing at the top of the steps with his head turned. She stands in front of him, between him and my window, so that what he's looking at is her."
    play sound "audio/sfx/whoosh.ogg" volume 0.6
    show cabman as echo_joss at sp_far(0.62), fade_out_sp
    "Then she breathes in. That's all. One breath, the first I've seen her take, and Joss goes into it like smoke into a flue."
    hide echo_joss
    "There's nothing at the top of the steps. There'll be nothing there tomorrow night, or any night. Whatever he was waiting to hear, he isn't waiting any more."
    "Ione comes back up the boards with the colour in her face and her eyes the old amber, and she doesn't look at me, and she sits on the stool."
    io "Rum and tobacco. And his mother's kitchen, on a Sunday, with the door open to the yard. And under all of it, he was looking at your window because he thought somebody in it had called his name."
    io "That's gone now. Nobody will ever know who."
    "I don't write anything in the ticket book. There's nothing to write."
    jump ch4_wetdry

## ---------------- the wet and the dry ----------------
label ch4_wetdry:
    show screen clock("03:40")
    hide echo_joss
    show bione soft at bust_left
    "Towards four the rain stops. The pier is empty. The kettle has boiled twice and I've made tea both times and she's held the cup both times, for the warmth, she says, though there isn't any warmth in her for it to go to."
    sor "Can I ask something?"
    io "You've asked a hundred things this week."
    sor "The men on the mud. The grey coats. Crane's. They were Unclocked too?"
    io "No. They were living men with a borrowed hour in them. Crane's the Unclocked. Crane, and me, and a few others you'll be lucky not to meet."
    sor "But he isn't the same as you."
    "She puts the cup down on the sill."
    io "No. He's dry. I'm wet."
    "She says it plainly, a thing anybody would know: the state of the tide."
    io "Wet means the water took you. You went in, and you didn't come out the way you went in. Dry means you died with your feet on the ground, in a bed or a street or a counting-house, and got up anyway."
    io "The wet end when the account closes. Whatever kept us here gets paid, or written off, and that's the end of us: back into the water, all at once, like a bucket emptied off a pier."
    io "The dry go on. Account or no account. They just go on, buying hours, for as long as there are hours to buy."
    $ knows_wet = True
    $ almanac_unlock(4)
    sor "And the old woman on the mud? Mother, you called her."
    io "Every lock and light on this coast had a mother once. Somebody who kept it, and kept the ones who passed it, and counted them home. She kept Gannet Lock before the High Water. Now there's no lock, and she keeps the Sodden instead."
    sor "She didn't say a word."
    io "The Sodden don't speak to the ones they're owed. They bow, and they wait. If you bowed back, she'll remember it. If you didn't, she'll remember that."
    "I don't ask which of those Ione is. She didn't bow, on the mud. And the old woman didn't look at her again."
    "I think about Crane on the gala floor, with his grey glove and his pleasant voice, going on. Thirty years. A hundred. Buying hours from boys on the pier with warm coins, for as long as there are boys and coins."
    "And then I think about the other half of it."
    if ione_trust >= 5:
        "I do the sum the way Tamsin taught me, on my fingers, under the edge of the counter, so she won't see. It comes out the first time. I do it again anyway."
        sor "You're wet."
        io "I am."
        sor "Wet ends when the account closes. Whatever account you're here for, whatever you're doing on my pier with that lance, the night it's finished, you're finished."
        sor "So the better I help you, the sooner you're gone."
        "She looks at me over the cup. It's a long look. It has the lamp room in it, and the market, and the mud."
        io "Yes."
        "That's all she says. She doesn't say {i}don't{/i}, or {i}it's all right{/i}, or {i}I'm sorry{/i}. She says yes, the way you say a time when somebody asks it, and then she picks up the cup again and holds it for the warmth that isn't there."
        "I don't stop helping her. I want to say that, here, for the record: I knew, and I didn't stop."
    else:
        "Wet ends when the account closes. I start the sum and I don't finish it. I put it down somewhere at the back of my head, where I keep the smooth places, and I don't look at it."
        io "You've gone quiet, clerk."
        sor "I'm tired."
        io "You are. Drink your tea."
    jump ch4_dawn

## ---------------- the dawn toll (menu 9) ----------------
label ch4_dawn:
    show screen clock("05:18")
    stop music fadeout 6.0
    play amb "audio/sfx/amb_water.ogg" fadein 4.0 volume 0.3
    "The first grey comes up over the Stockade at eighteen minutes past five, a line of it under the cloud, thin as the line under a sum."
    show bione hungry at bust_left
    "Ione puts the cup down. She stands up, and the lance comes up with her, and she goes to the door, and then she stops, with her hand on the frame, and doesn't go through it."
    io "Dawn costs, clerk. You remember."
    sor "An hour, or you salt."
    io "I can get to the lighthouse before the sun's on the stair. I'll pay it there, out of what I've got, or I won't, and I'll salt. It's been done. I'm still here."
    io "Or you can pay it. One hour. A dull one."
    "She doesn't ask. She says it the way the fares are painted on the board outside: there it is, and you can read it or not."
    $ menu_key = "ch4_dawn"
    menu:
        "Hold out your wrist. \"Take a dull one.\"":
            jump ch4_dawn_pay
        "\"You said you've salted before. Go. Get up the stair.\"":
            jump ch4_dawn_salt

label ch4_dawn_pay:
    $ drowned += 1
    $ ione_trust += 2
    play sound "audio/sfx/heartbeat.ogg" volume 0.5
    show cut_eyes at cutin(0.42, 1)
    "She takes it at the door, with the grey light coming in round her. It's quick. A Tuesday, I think, or a Monday: rain, a ledger, Ruth's voice through the partition asking for the date."
    "When she lets go, there's a smooth place, and she's looking at it as if she could see it, too."
    show bione soft at bust_left
    io "That was a good dull one. Thank you."
    io "Sleep. You've four hours before the bells. Don't spend them looking at the ceiling."
    "Then she's out of the door and along the boards and gone, and the first gull of the morning comes down on Bollard Nine, now that the place is empty."
    jump ch4_tag

label ch4_dawn_salt:
    $ hunger = min(5, hunger + 1)
    "She nods. Just once, as if I'd said the fare."
    "She goes out of the door and along the boards, quickly but not running, and at the end of the pier she turns, the way Joss turned, to look at the booth window."
    "I see the light come over the Stockade and touch the end of the pier, and touch her. Her shoulders go stiff. She puts a hand to her wrist, where the cuff of her coat is."
    "When she takes the hand away, there's white on the cuff. A crust of it, fine and sparkling, the white you see on a sea-wall at low water when the sun's been on it. Salt."
    "Then she's gone round the corner of the sea-wall, and the white stays in my eyes like a match flame after the match is out."
    jump ch4_tag

## ---------------- the tag beside the card (clue 21, second planting) ----------------
label ch4_tag:
    show screen clock("05:41")
    hide bione with dissolve
    "I should sleep. Instead I take the tag out of my waistcoat pocket and lay it on the counter under the lamp, and dry it with my sleeve."
    "{i}Settled.{/i} Slanting copperplate, the capital S with its little loop at the top."
    "Then, because something in me has been tugging at a thread since the Tallow stair, I take out the invitation. The gala card, violet-edged, a bit bent now. I've kept it in the ticket drawer since Tuesday because it seemed wrong to throw away something so expensive."
    play sound "audio/sfx/drawer.ogg" volume 0.6
    show insert rsvp_card with insert_in
    $ qa_mark("tag4b")
    "In the corner, in a clerk's copperplate: {i}RSVP, signature in ink, please.{/i}"
    "The S of {i}Signature{/i} has a little loop at the top of it."
    $ clue(21)
    "I put the tag beside it. The same slant. The same pressure on the downstroke. The same loop on the S, drawn the way a good teacher draws it on a slate for a child: up, round, and a small flourish back, like a hook on a line."
    "Somebody at the Exchange wrote my invitation. Somebody with the same hand wrote {i}Settled{/i} on a tag at the Market of Last Hours, on the bottom of a drained basin, and tied it to an empty glass."
    "I don't know who. There must be twenty clerks on the Floor of the Exchange, all taught to write by the same masters. I sit with the two pieces of paper side by side under the lamp and I can't put a name to the hand."
    "That's the kind of thing I used to be able to do."
    hide insert rsvp_card with insert_in
    "I put them both in the ticket drawer, under the cash tin, and shut it."
    "Then I open the ticket book at the back, where I keep the things that aren't fares, and write the night down while I still have it."
    "The stair, the mud, the lanterns, the four tags, the old woman's scar, the two grey coats and the brass discs on their lapels, the fog, the bell."
    "Joss at 02:02. The wet and the dry. The tag and the card."
    "It takes a page and a half. When I read it back, there are already two places where I can't remember writing what's written, though it's my hand. I leave them. Somebody should know what happened here, even if it isn't me."

## ---------------- 05:55: the hook ----------------
label ch4_hook:
    show screen clock("05:55")
    play sound "audio/sfx/steps_boards.ogg" volume 0.4
    "At five to six there's a tap on the window."
    show pim at sp_right with dissolve
    "Not a knock. A tap, with one finger. It's Pim, Crane's boy, in his too-big coat with the rain still on it, standing on tiptoe on the boards so his face comes up over the sill."
    "He's holding a ticket against the glass. A ferry ticket, one of mine, with the punch-hole through it, clean and round."
    pim "Morning, Mr Hale."
    sor "We don't open till six."
    pim "I'm not crossing. I'm delivering. Mr Crane said to bring you this and say a thing, and then come away and not wait for an answer."
    "He taps the ticket against the glass, once, so I'll look at it properly. On the back, in pencil, in a large careful hand that is not copperplate at all, someone has written a name."
    pim "Mr Crane has called in Mr Faro's account."
    "He says it carefully, a boy who has been made to learn a message by heart."
    sor "Mr Faro. Linus Faro? The {i}Gazette{/i}?"
    pim "I don't know, Mr Hale. I only know the words. Mr Crane says you'll know what they mean, and he says you're to have a good breakfast."
    "Then he takes the ticket away from the glass and puts it in his pocket, and turns, and walks off up the pier with his hands in his coat, whistling something I almost know."
    hide pim with dissolve
    "{i}No body this morning. A habit does not stop on its own. Somebody has decided to wait.{/i}"
    "Somebody has stopped waiting."
    "I look at the clock. Two minutes to six. The first ferry is the six-forty, and Linus Faro takes it every morning from the Stockade side with his collar up and a bun in his pocket, because the crossing, he says, is the only quiet hour he gets."
    "I put the kettle on, and hold the lid down, and wait for the six-forty."
    jump ch4_end

label ch4_end:
    window hide
    $ renpy.music.set_volume(1.0, 0.0, "music")
    stop amb fadeout 3.0
    scene black with slowfade
    play music "audio/music/noodle_barge.ogg" fadein 3.0 volume 0.45
    show screen chapter_card("END OF NIGHT FOUR", "Next: Night Five", "Thank you for playing.")
    $ qa_mark("ending4")
    pause 6.0
    hide screen chapter_card with slowfade
    $ be_found = len([x for x in (persistent.tickets or set()) if x.startswith("BE")])
    $ dh_ending("M4")
    centered "{size=34}THE DROWNED HOUR{/size}{p}{size=24}Prologue · Nights One to Four{p}Bad ends found: [be_found] / 13 in this build. Visit the Lost & Found from the title screen.{p}Night Five continues in the next update.{/size}"
    return
