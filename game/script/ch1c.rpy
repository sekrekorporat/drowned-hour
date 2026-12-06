## THE DROWNED HOUR · Chapter 1, part C: Set piece ② "Pier Nine 02:00", the route-weight choice, dawn.
## Clues: 5 oars at 02:00, 6 "Still keeping your eyes on your tea, clerk?", 19 bells make Ione flinch,
## 8 Tamsin faints at dawn, forecast clearer. BE03 Unarmed.

transform tallied(x=0.5, z=0.8):
    xalign x yalign 1.0 zoom z
    matrixcolor TintMatrix("#39444a") * BrightnessMatrix(-0.25)
transform lunge(x0=0.9, x1=0.55):
    xalign x0 yalign 1.0
    easein 0.18 xalign x1
transform knocked:
    easeout 0.25 xoffset 260 yoffset 80 rotate 14 alpha 0.0
## SP2 peak: the lance levelled across the frame on a diagonal, head kept in frame
transform sp2_lunge:
    subpixel True rotate_pad False xanchor 0.5 yanchor 1.0 xpos 0.60 ypos 1.0 rotate -11 zoom 0.95
    easein 0.18 xpos 0.54
## a Tallied caught mid-fall (stays in the air for the held beat, then drops)
transform fall_mid(x=0.84):
    subpixel True rotate_pad False xanchor 0.5 yanchor 1.0 xpos x ypos 0.95 rotate 0 alpha 1.0 zoom 0.8
    easeout 0.22 xpos (x - 0.03) ypos 0.86 rotate -16

label ch1_fight:
    # ======== SET PIECE ② PIER NINE 02:00 ========
    camera at cam_reset
    scene bg booth at bgc
    show rain_glass
    show screen clock("02:00")
    play amb "audio/sfx/amb_rain_harbour.ogg" volume 0.8
    play sound "audio/sfx/oars.ogg"
    "At two o'clock exactly, out on the black water past the end of the pier, someone begins to row."
    "I've heard the oars every night since I took the booth. The creak of a rowlock, the dip, the long pull. Nobody rows on the harbour at two in the morning. Nobody living."
    "{i}Don't look at the water after 2:00.{/i}"
    "I have never looked. Not once, in a year. Whatever is out there rowing toward Pier Nine every night at two has done it without me."
    $ clue(5)
    "Tonight I'm reaching to turn the lamp down, so I won't be tempted, when something falls out of the sky onto my pier."
    play sound "audio/sfx/impact.ogg"
    camera at shake_big
    scene bg pier_nine at bgc
    show rain_far
    show rain_near
    with flash
    play sound "audio/sfx/impact.ogg"
    pause 0.3
    camera at cam_tilt_up(-260, 1.6)
    scene bg gantry at bgc
    show rain_far
    show rain_near
    show fg_gantry at fgpan
    with hardcut
    "Above Pier Nine stands the old coal gantry, sixty feet of rusted iron and rope that hasn't moved a cargo since the High Water. Something came off the top of it."
    "{i}Someone.{/i}"
    camera at cam_reset
    scene bg pier_nine at bgc
    show rain_far
    show ione guard at sp_center
    show rain_near
    show fg_lamp at fgpan
    with flash
    play sting "audio/music/sting_count.ogg"
    "She lands crouched, one hand flat on the boards, the boards cracking under it in a star. The rain goes white where it hits her."
    "A whaler's lance as long as she is tall, barbed at the head, a coil of tarred line running from its butt to her hip."
    "A diver's canvas jacket, torn at the shoulder, patched with older patches. Her skin is the colour of a pearl that's been underwater a long time."
    show cut_eyes at cutin(0.32, -1)
    play sound "audio/sfx/line.ogg" volume 0.6
    "And her eyes, when she lifts her head, are the same low amber I saw over the body by Bollard Nine."
    "It's her. The woman from the forecast. The woman who will stand over me in six nights with that lance, looking down at my body as if it were the end of a very long sentence."
    "Right now, she doesn't look at me at all. She looks back up at the gantry."
    io "{i}Stay in your box, clerk.{/i}"
    "Her voice is hoarse, rusty with disuse. It is not at all what I expected. It sounds tired."

    $ fight_start()
    $ stem("perc", 0.85, 0.1)
    play sound "audio/sfx/steps_boards.ogg"
    show cabman at tallied(0.15, 0.85) as t1 behind rain_near with dissolve
    show constable at tallied(0.86, 0.82) as t2 behind rain_near with dissolve
    "They come down the gantry stairs after her: three men. A cabman in a caped coat. A tidewarden constable with his bell still on his belt. A thin clerk in sleeve-garters, with his pen behind his ear."
    "Living men. Their boots ring on the iron. Their breath smokes. But their faces have the slack, listening look of men walking in their sleep toward a bell only they can hear."
    show insert cuff_marks with insert_in
    show insert_dim
    "On each of their wrists, above the cuff, two small marks."
    hide insert_dim
    hide insert cuff_marks with insert_in
    show cut_wrist at cutin(0.55, 1)
    "Tallied. I've heard the dockers use the word as a curse. I never knew it was a description."
    $ stem("str", 0.8, 0.6)
    show crane tip at sp_far(0.88) as crane_far behind t2 with dissolve
    "And across the Cut, on the far bank, beyond the running water he can't cross without a boat, a man in a grey coat stands under a lamp with his hands folded on the head of a cane, watching, the way you'd watch a game of chess in a park."
    cr "Miss Marrick. You're trespassing on my clerk."

    camera at cam_run
    show speedlines
    play sound "audio/sfx/whoosh.ogg"
    show cabman at lunge(0.15, 0.4) as t1
    "The cabman goes for her first."
    play sound "audio/sfx/clang.ogg"
    show cut_barb at cutin(0.62, -1)
    with flash
    camera at shake_small
    play sound "audio/sfx/boom.ogg" volume 0.5
    "She meets him with the butt of the lance, not the barb (even now, even starving, she's choosing the blunt end), and he folds over it with a sound like a dropped sack."
    show cabman at knocked as t1
    play sound "audio/sfx/impact.ogg"
    "The second one, the constable, catches the line."
    "He hauls. She's light, so much lighter than she should be, a girl made of rain and hunger, and the line snaps taut and drags her toward the edge of the pier, toward the black running water."
    $ stem("lead", 0.9, 0.4)
    "She digs in. The boards splinter under her heels. Her teeth are bared; they're very white, and two of them are longer than the others."
    "She's losing. I can see it from the booth. Whatever's in her that lets a woman fall sixty feet and land on her feet is running down like a clock, and the third man, the clerk in sleeve-garters, is walking up behind her with something glinting in his hand."
    "A pen-knife. A clerk's knife, for sharpening quills."
    "{i}Ring the bell three times. Stay in the booth.{/i}"
    play sound "audio/sfx/bell_far.ogg"
    "I ring the bell three times. Then I'm out of the booth."
    "I don't remember deciding. I'll think about that later, a great deal."
    jump ch1_hook_choice

label ch1_hook_choice:
    $ retry_label = "ch1_hook_choice"
    camera at cam_reset
    scene bg pier_nine at bgc
    show rain_far
    show crane tip at sp_far(0.88) as crane_far
    show constable at tallied(0.86, 0.82) as t2
    show ione guard at sp_center
    show rain_near
    show fg_lamp at fgpan
    if not renpy.music.is_playing(channel="stem_perc"):
        $ fight_start()
        $ stem("perc", 0.85, 0.1)
        $ stem("str", 0.8, 0.1)
    "Twenty yards of wet boards between the booth and her. The clerk is ten yards behind her. Dace's boathook stands in the corner by the door, where it always stands: eight feet of ash with an iron hook and spike, for fending off and pulling in."
    $ menu_key = "ch1_hook"
    menu:
        "Grab the boathook on the way out.":
            jump ch1_hook_take
        "No time. Just run.":
            jump be03

label be03:
    hide screen clock
    "No time. I run."
    camera at cam_run
    "I run at the clerk with my bare hands, as if he were a man about to step off a roof, and I get there."
    play sound "audio/sfx/impact.ogg"
    camera at shake_big
    "I get my arms around him from behind. He's thin. I'm stronger than him. For one second, I'm winning."
    "Then he turns his head and looks at me with nobody behind his eyes, and across the water, Crane says, quite gently:"
    cr "Ah. Now you're in the way of the sum."
    $ fight_stop(0.1)
    play sound "audio/sfx/whoosh.ogg"
    with redflash
    camera at cam_desat
    "The clerk's little knife is for sharpening quills. It turns out it'll do for other things."
    "I sit down on the boards. It doesn't hurt yet. Ione is looking at me with an expression I recognise, because I saw it last night, on the forecast, six nights early."
    "{i}Grief.{/i}"
    "Not {i}finally{/i}. Not yet. This is the wrong night, and she knows it, and I watch her know it."
    io "{i}You stupid, stupid—{/i}"
    "That's the last thing. It's a fair review."
    camera at cam_reset
    call badend("BE03")
    return

label ch1_hook_take:
    $ has_hook = True
    play sound "audio/sfx/door.ogg"
    "I grab the boathook on the way past. Eight feet of wet ash. It's heavier than I remember, and lighter than it should be, the way things are when your blood's up."
    camera at cam_whip(-600, 0.3)
    show speedlines
    show constable at lunge(0.86, 0.6) as t2
    "I don't go for the clerk. I go for the line."
    play sound "audio/sfx/line.ogg"
    "The hook catches the tarred rope between Ione and the constable, and I twist it the way Dace showed me to pull in a mooring line in a gale, and I {i}heave.{/i}"
    camera at shake_big
    play sound "audio/sfx/impact.ogg"
    "The constable comes off his feet. He's a big man and the line is wet and the boards are wetter, and the pier simply isn't there under him any more."
    play sound "audio/sfx/splash.ogg"
    show constable at knocked as t2
    show spray_burst
    with flash
    play sound "audio/sfx/impact.ogg"
    "He goes into the canal with a splash like a dropped piano."
    "The line goes slack. Ione's free."
    $ stem("lead", 1.0, 0.2)
    hide speedlines
    camera at cam_slowpush(1.0, 1.04, 6.0)
    hide crane_far
    $ dh_setpiece = True
    show ione lunge at sp2_lunge
    show courier fall at fall_mid(0.16) as t3 behind ione
    show fg_gantry at fgpan
    "She doesn't waste it."
    show insert sp2_eyes_streak with Dissolve(0.12)
    play sound "audio/sfx/whoosh.ogg"
    pause 1.3
    hide insert sp2_eyes_streak with Dissolve(0.12)
    "She turns on her heel in one movement, the lance swinging round on its line like the hand of a clock, and the clerk with the knife is suddenly holding nothing, and then he's sitting on the boards holding his wrist, looking very surprised."
    show insert sp2_barb_wrist with Dissolve(0.12)
    play sound "audio/sfx/clang.ogg"
    pause 1.3
    hide insert sp2_barb_wrist with Dissolve(0.12)
    show cut_barb at cutin(0.5, 1)
    play sound "audio/sfx/clang.ogg"
    with flash
    "The barb stops one inch from his throat."
    "It stays there, perfectly still. She's breathing hard. Her lips are pulled back from those two long teeth. The pulse in the clerk's neck jumps against the iron, and I see her look at it."
    "I see her {i}want{/i} it. I see her decide not to."
    $ qa_mark("sp2")
    $ dh_setpiece = False
    io "Go home."
    hide spray_burst
    hide t3 with dissolve
    "She says it to the clerk, quietly. Then, louder, without taking her eyes off him, across the water:"
    io "{i}Your men are leaking, Crane.{/i}"
    show crane tip at sp_far(0.14) as crane_far with dissolve
    cr "They're borrowed. I'll return them."
    "Crane hasn't moved. Rain on his hat brim; none on his shoulders. He smiles across the running water at me (at {i}me{/i}, not at her), the way you smile at a clock that has just struck an hour you'd been waiting for."
    cr "The boathook. Very good, Mr Hale. You've been taught."
    sor "By a man who left the company."
    cr "Yes. He did, didn't he."

    # ---- the bells ----
    $ stem("lead", 0.0, 1.5)
    play sound "audio/sfx/bell_far.ogg"
    "From the Tallow stair, then from Cooper's, then from the bridge: bells. The tidewardens, answering my three rings, one stair after another, coming down the Cut at a run with their lanterns swinging."
    show ione guard at sp_center
    hide fg_gantry
    with dissolve
    show ione at shake_small
    play sound "audio/sfx/boom.ogg" volume 0.5
    "Ione flinches."
    "It's not the flinch of a fugitive hearing the police. It's lower in her than that. As each bell rings she shudders, the way a glass shudders when a note is sung at it, as if the sound were going through her and finding something to rattle."
    $ clue(19)
    cr "Saturday, then. The 03:00."
    cr "Keep my seat warm, clerk."
    hide crane_far with dissolve
    "And he's not under the lamp any more. The two men still on their feet (the cabman's up again, swaying) turn as one and walk away up the boards, past the wardens, who stop them and ask their names and get the right answers, given in a slow, polite, faraway voice."
    $ fight_stop(3.0)
    "It's over in less time than it takes the kettle to boil. My hands won't open on the boathook. I look at them and tell them to, one finger at a time, and they don't listen."
    play music "audio/music/booth_night.ogg" fadein 4.0 volume 0.5
    camera at cam_push(1.15, 6.0)
    show ione -guard at sp_center
    with dissolve
    "Ione straightens. She coils the line, hand over elbow, the way a sailor does. She doesn't look at me until it's coiled."
    "Then she does."
    "It's a very short look. It goes over my face like a hand over a familiar wall in the dark, finding the gas-tap exactly where it expects it."
    io "Still keeping your eyes on your tea, clerk?"
    $ clue(6)
    "I've never seen her before last night. I'd swear to that in front of Pell, in front of the Exchange, in front of the sea."
    "But she says it like someone repeating a joke you made once, together, a long time ago."
    sor "Do I know you?"
    "Something closes in her face. Not a door. A lock."
    io "No."
    io "Go back in your box. Six nights. Stay out of the water."
    hide ione with dissolve
    play sound "audio/sfx/whoosh.ogg"
    "And she's going, up the iron of the gantry, hand over hand, faster than anything that size should climb, the lance slung across her back on its line. The wardens' lanterns arrive at the foot of the pier just as her boots vanish over the top girder."
    "I'm left holding the boathook. The bell is still swinging on its bracket over the booth door."
    jump ch1_after_choice

label ch1_after_choice:
    $ retry_label = None
    "The wardens will want a statement. Ruth will want a report. In a minute the boards will be full of oilskins and questions."
    "But there's a minute first. Up on the gantry a shadow is moving along the top girder toward the warehouses, slowly. And at the far end of the Tallow stair the barge's lantern is still lit, where Tamsin said she'd be."
    $ menu_key = "ch1_after"
    $ qa_mark("choice2")
    menu:
        "Go after the woman with the lance.":
            $ ch1_choice = "ione"
            $ ione_trust += 1
            jump ch1_after_ione
        "Go and find Tamsin, like she asked.":
            $ ch1_choice = "tamsin"
            $ tamsin_bond += 1
            jump ch1_after_tamsin

label ch1_after_ione:
    camera at cam_reset
    scene bg gantry at bgc
    show rain_far
    camera at cam_tilt_up(260, 3.0)
    with dissolve
    play sound "audio/sfx/steps_boards.ogg"
    "I leave the boathook against the booth and climb."
    "The gantry stair is iron, slick with rain, and halfway up I understand that I'm doing the stupidest thing I've ever done, including, possibly, last night. I keep climbing anyway. There's a question at the top, and I've spent a year not asking questions."
    show bione hungry at bust_in_right
    "She's sitting on the top girder with her back against the hoist-housing and the lance across her knees, sixty feet above the boards, with the whole drowned ward spread out below her in lamplight and rain."
    "She looks smaller up here. She looks starved."
    io "You don't listen."
    sor "I've been listening all year. It's very boring. You fell off this."
    io "I was pushed. There's a difference."
    "I sit down on the girder, not too close. The wind up here tastes of salt and coal."
    sor "You said six nights."
    "She doesn't answer for a long time. Below us the wardens are walking the boards with their lanterns, looking at the star-shaped crack where she landed."
    io "Echoes are the last hour of the dead. You know that. You see them."
    sor "Yes."
    io "So what do you call the last hour of someone who hasn't died yet?"
    "The rain gets into my collar. I don't move."
    io "You saw it. On the bollard. I saw you see it."
    sor "I saw you in it."
    "Her hands tighten on the lance. Her knuckles are white as salt."
    io "Then you know more than is good for you, and less than you need. That's the worst amount."
    io "Stay out of the water, clerk. Don't take coins. Don't answer voices. Don't climb things after women with spears."
    sor "Will you tell me why you were looking at me like that?"
    "She looks at me now, and for a second it's there again, the thing from the forecast, the thing that isn't hatred."
    io "Ask me on the seventh night."
    sor "Who pushed you?"
    io "Somebody who knew I'd be up here. That's a short list." 
    "She glances at me sideways, a quick lamp-flash of amber."
    io "You're not on it. You'd have to be a great deal more interesting."
    sor "The men on the pier. The ones who didn't drown."
    io "Tallied. They took his money. Warm money." 
    "She says it the way the dockers say {i}consumption{/i}, as if the word itself were catching."
    io "Take a coin from him and you take a string with it. When he pulls, you come. They'll walk into the canal for him and stand on the bottom until he says they can come up. Some of them he forgets to call."
    "I think about the bow from the drowned steps, every night since the autumn. I think about the coin Pim held out to me, warm as a hand."
    sor "And you? Whose money do you take?"
    "For a moment I think she's going to hit me with the butt of the lance. Instead she laughs, once, without any breath behind it at all."
    io "Better money than his. Colder."
    "I've brought nothing up with me except the tea flask, which is in my coat pocket though I don't remember putting it there. I unscrew the cap and hold it out along the girder."
    sor "It's stewed. It's still hot."
    "She looks at the steam coming off it as if it were a language she used to speak."
    io "No."
    sor "You're shaking."
    io "It's cold up here. You'll have noticed."
    "It isn't the cold. I've sold enough tickets to men coming off the night ferries with the drink going out of them to know the difference between cold and wanting."
    "Then the wind swings round, and blows from me to her, and she goes completely still."
    "Not the stillness of someone resting. The stillness of a heron over shallow water."
    camera at cam_push(1.12, 2.0)
    "Her eyes don't go to my face. They go to my wrist, where the cuff has ridden up and my watch is ticking, loud in the quiet between the bells."
    io "What {i}are{/i} you?"
    sor "A clerk."
    io "Clerks smell of ink and wet wool. You smell like—"
    "She stops. Her lip has drawn back from those two long teeth without her meaning it to, the way your mouth waters at a bakery door."
    io "Like a clock somebody's wound too tight. Like the minute before a bell."
    "She turns her whole face away into the wind, deliberately, as a hungry child turns from a shop window when she has no money and knows it."
    io "Put your cuff down."
    "I put my cuff down."
    io "And put that tea away. It's insulting."
    camera at cam_reset
    "I put the tea away. My hand is not quite steady either, and for once it isn't from the cold."
    "Below us, a warden's bell. Then another, one stair along. She flinches at each as though it had been rung inside her skull."
    "I notice other things, because I'm a clerk and noticing is all I'm paid for. She came up the gantry on the warehouse side, not the canal side, though the canal side is shorter."
    "When she shifts on the girder, the iron doesn't ring. Her breath doesn't smoke in the cold, and mine does."
    show insert watch_stopped with insert_in
    show insert_dim
    "And when she leans forward, something swings out of her collar on a cord: a watch, cheap brass, the glass starred like ice on a puddle. Its hands aren't moving. Before I can read them she closes her fist round it."
    hide insert_dim
    hide insert watch_stopped with insert_in
    "She sees me see it. She doesn't put it away."
    io "Go home, clerk. Sleep in the day like a sensible animal."
    "Then the bells start up again below, one stair after another, the wardens calling the all-clear, and she shudders with every one of them, and I watch her go down the far side of the gantry into the dark of the warehouses like water finding its level."
    hide bione with dissolve
    jump ch1_forecast2

label ch1_after_tamsin:
    camera at cam_reset
    scene bg canal_night at bgc
    show rain_far
    camera at cam_push(1.08, 10.0)
    with dissolve
    play sound "audio/sfx/steps_boards.ogg"
    "I leave the boathook against the booth and run. Not toward it. Away. Like she said."
    "The Tallow stair is full of wardens coming down. I go up through them. At the top, the barge's lantern is lit on its pole, swinging in the wind."
    "She isn't on the barge. She's on the barge stairs, the stone steps that go down from the quay to where the {i}Patience{/i} is moored, sitting on the third step from the bottom with her knees drawn up and her slide rule in her hands."
    show tamsin at sp_left with dissolve
    "She's talking to the step below her. To nobody."
    t "…just a bit longer. Just till the spring. I'll be good, I'll do all the sums, I'll—"
    "She hears me and stops, and turns, and her face does something complicated and then becomes Tamsin's face again, bright and cross."
    t "I said {i}run{/i}. You ran. Oh, you actually listened. Mama, he listened, it's a miracle."
    "Abena isn't there. The barge is dark. She's saying it to the step."
    sor "Who were you talking to?"
    t "Myself. Reckoners talk to themselves. It's how we carry the ones."
    "She puts her hand on the step below her, flat, gently, as if on someone's shoulder, to say {i}wait here a minute{/i}."
    "There's nothing on the step. There never has been, not for me. But she leaves her hand there."
    t "I heard the bell. I heard three, and I came out, and I couldn't make my legs go down to the pier. I sat here and didn't move. Some friend."
    sor "You'd have been in the way. There was a woman with a spear."
    t "A {i}what{/i}?"
    "I tell her. Not everything: not the forecast, not the voice under the boards. The fall, the three men with marks on their wrists, the grey coat on the far bank, the barb an inch from a throat."
    "She listens the way she listens to Pell: perfectly still, doing sums behind her eyes."
    t "Crane."
    sor "You know him?"
    t "Everybody at the Office knows {i}of{/i} him. He lends money to people who can't pay it back. Then they pay." 
    t "Sorin, if he's asked for you by name—"
    "She stops. She takes my hand. Hers is so cold it's like holding a key."
    t "Six nights. Whatever happens, you come here for breakfast every morning. Every single one. That's not a gift. That's a debt. You owe me six breakfasts."
    sor "Is that how reckoning works?"
    t "That's how {i}I{/i} work."
    "She opens her ledger on her knee, under the lantern, and writes something in it, small and quick, and closes it before I can see."
    "I see anyway. A year of ferry ledgers teaches you to read upside down by bad light. My name, in her square capitals: {b}S. HALE{/b}. A figure I can't make out. And a date I can, because it's circled twice."
    "The seventh night."
    "I don't ask. She wouldn't tell me, and I'd lose the six breakfasts, and I find I want them more than I want to know."
    "Instead I sit down on the step above hers, which is wet, and which I deserve."
    "From here you can see the whole Tallow basin: the barges moored nose to tail, the lamp on the {i}Patience{/i}, the black water sliding out under the Tallow bridge toward the sea-wall. Twelve years ago it came in the other way."
    "Kofi used to sit on these stairs. Not on Tamsin's step; on the bottom one, with his boots in the water, which Abena said would rot his feet off and which he did every day of his life to prove her wrong."
    "He was fourteen. He taught me to skip stones off that step, and to whistle with two fingers, and a word in Twi that I learned years later should never be said in front of anybody's mother."
    "He had Tamsin's laugh, or she has his. I've never worked out which way round it goes."
    "That's most of what I have of him. The rest belongs to the night of the High Water, and to her, and she has never once told it, and I have never once asked."
    t "You're thinking about him."
    sor "I'm thinking about the step."
    t "Same thing."
    "She doesn't look at the bottom step. She's very careful not to, the way she was careful on the pier not to look at the bollard."
    t "He'd be twenty-six. He'd have a terrible moustache. Mama would hate it."
    sor "He'd grow it to make her hate it."
    t "He'd wax the ends. He'd write to the {i}Gazette{/i} about it."
    "She laughs, and it's his laugh, and the lantern swings on its pole, and for half a second something moves on the bottom step that is only the light on the wet stone."
    "Only the light. I'd know. Echoes are the one thing in this city I'm any good at, and there has never been one on these stairs."
    "So I don't know why, for half a second, it looked like a boy with his boots in the water. Or why Tamsin, who didn't look, said {i}hush{/i} under her breath at exactly the same moment."
    sor "Tamsin. Your hands are cold."
    t "My hands are always cold. It's the sums. You carry the ones and they're heavy, and something has to give, so it's the circulation. Ask any reckoner. We all wear gloves in August."
    "She tucks the slide rule into her sleeve and stands, and brushes off the step, carefully, the step below hers too, as if somebody were sitting on it whose coat she didn't want to dirty."
    t "Mama will kill me if she finds me out here. Go back to your booth. The wardens will want a statement and Ruth Calloway will want it written in ink."
    t "And Sorin?"
    t "If anybody gives you anything this week, anything, a coin, a cup of tea, a light for your pipe, you bring it to me first. I'll tell you what it costs."
    hide tamsin with dissolve
    jump ch1_forecast2

label ch1_forecast2:
    camera at cam_reset
    scene bg pier_nine at bgc
    show rain_far
    show fg_window at fgpan(1.0)
    show screen clock("03:12")
    with slowfade
    stop music fadeout 3.0
    "I go back to the booth because it's my shift, and because the wardens need a statement, and because some part of me needs to see."
    "At twelve minutes past three, it's there again, by Bollard Nine."
    show forecast_far at Transform(alpha=0.7) behind fg_window
    show forecast_body at Transform(xalign=0.55, yalign=0.86, alpha=0.75) behind fg_window
    with dissolve
    play sting "audio/music/sting_count.ogg"
    "Me, in my green coat, in the rain, boots to the sky. Ione standing over me with the lance."
    camera at cam_push(1.3, 8.0)
    "It's clearer tonight. Last night it was a shape in a coat. Tonight I can see the scorched cuff, and the scratch on my watch-glass, and a bruise along my jaw that I don't have yet."
    "And my face. I can see my face."
    "I look peaceful. That's the worst part. I look like a man who has finished a long shift and finally been allowed to put his cup down."
    "The date on my wrist has changed by one. {cps=16}Six nights.{/cps}"
    $ forecast += 1
    "I stand at the window until the echo shivers out at the edges and goes, and then I make a fresh pot of tea, and I don't drink it."
    hide forecast_body
    hide forecast_far
    with dissolve
    hide screen clock
    jump ch1_statement

label ch1_dawn:
    # ---- dawn ----
    scene bg barge_morning at bgc
    camera at cam_push(1.05, 14.0)
    with slowfade
    play music "audio/music/noodle_barge.ogg" fadein 3.0 volume 0.6
    play amb "audio/sfx/amb_water.ogg" volume 0.5
    "Breakfast in the lower wards is served at the hour other people call the end of the night."
    "The {i}Patience{/i} smells of ginger and charcoal. The slate says {i}one copper, or a promise.{/i} Abena ladles. I pay with a promise; she accepts it, which frightens me more than anything that happened on the pier."
    "On the next crate a lighterman is reading the six o'clock {i}Gazette{/i}, and he has folded it back to the inside page, so that the column faces me across the steam. I know whose it is before I read the byline. Nobody else at the {i}Gazette{/i} uses that many semicolons."
    "{font=fonts/IBMPlexMono-Regular.ttf}{size=24}{color=#d9b26a}THE NIGHT DESK · L. FARO{/color}{/size}{/font}"
    "{i}At two o'clock this morning, on the lower Lampwick, a woman fell sixty feet from the coal gantry at Pier Nine, and got up again.{/i}"
    "{i}Your correspondent did not see it. Your correspondent was on the Sluice Bridge, as advertised, in the hat, as advertised, and saw nothing but rain; he is told this is a lesson about advertising.{/i}"
    "{i}Three wardens saw the aftermath. One ferry clerk saw the whole of it. None of them will say a word in print, which, in this ward, is as good as a signed statement.{/i}"
    "{i}One man went into the canal off Pier Nine at two minutes past two; two more walked away and gave their names to the wardens in voices like sleepwalkers.{/i}"
    "{i}The tidewardens dragged until half past three. They found a boot, a dead dog, and a great deal of silt. They did not find the man.{/i}"
    "{i}Perhaps he can swim. Perhaps he is swimming still.{/i}"
    "{i}Meanwhile the Office does not comment, the Exchange does not comment, and the coroner, a kind man, has run out of ways to write the word drowned.{/i}"
    "{i}The anniversary is in six nights. The city will ring its bells at 03:12 and stand still for one minute. Your correspondent suggests that this year, during that minute, we all look at the water.{/i}"
    "I read it twice. He's left me out. Not {i}a ferry clerk{/i}: one ferry clerk, no name, no pier but the one everyone knows. It's the kindest thing anybody's done for me in a year, and it's also, I realise, a message. {i}I know you saw. I'm not printing it. Yet.{/i}"
    "The lighterman turns the page to the racing, and the column folds away into the herring prices."
    show tamsin at sp_left with dissolve
    "Tamsin comes down the gangplank with her ledgers, on time, braids up, pencil through them, the grey thread bright in the morning light."
    t "Breakfast one of six. Good. You're learning."
    "She sits down on her crate. She opens her mouth to say something rude about my hair."
    camera at shake_small
    play sound "audio/sfx/boom.ogg" volume 0.5
    stop music
    "And she folds."
    "Not dramatically. She just tips sideways off the crate, and the ledgers go everywhere, and the slide rule rings on the deck."
    show tamsin at Transform(xalign=0.18, yalign=1.0, yoffset=120, rotate=-8, alpha=0.8) with dissolve
    show abena at sp_right with dissolve
    ab "{i}Tamsin!{/i}"
    "I catch her head before it hits the deck. Her skin is cold, the deep cold of the canal in March, and her pulse under my fingers is slow, so slow, like a clock somebody forgot to wind."
    "Then her eyes open, and she's furious."
    t "I'm fine. I skipped supper. Sums on an empty stomach, it's very stupid, Mama, stop looking at me like that."
    "Abena isn't looking at her like {i}that{/i}. She's looking at her like someone reading a figure in a ledger that she has been dreading for a long time and has finally, today, seen in ink."
    "Then she looks at me. And there's a question in it I can't answer, because I don't know yet what it's asking."
    ab "Eat your breakfast, Sorin."
    $ clue(8)
    "I eat my breakfast."
    "Six nights."
    window hide
    stop amb fadeout 3.0
    stop music fadeout 3.0
    scene black with slowfade
    # Night 1 ends here: the M1 milestone is still logged (the 8 Night 1 test paths stop at it).
    $ dh_milestone("M1")
    jump ch2
