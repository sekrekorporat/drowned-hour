## THE DROWNED HOUR · Chapter 2 "Settling", part C: Crane comes, and set piece ③, the canal chase.
## The ferry as a moving bridge (Sorin at the tiller, Ione across the gap), Crane on the arcade roofs and the old
## pre-flood bridge, a timed choice, BE06 Punched, the violinist at the Tallow stair, dawn and the end of Night 2.

define vio = Character("THE VIOLINIST", who_color="#1a1406", what_color="#cfe7ee", what_italic=True)

label ch2_crane_comes:
    scene bg pier_nine at bgc
    show fg_lamp at fgpan(1.0)
    camera at cam_push(1.05, 14.0)
    with dissolve
    show screen clock("02:31")
    play amb "audio/sfx/amb_rain_harbour.ogg" fadein 2.0
    "At half past two, the man in the grey coat comes down the pier with his hat in his hand."
    show bcrane smile at bust_in_left
    "He walks in the middle of the boards, where the lamps are, so that I'll see him all the way. His shoes make no sound. He stops at the glass and taps it with one gloved knuckle, twice, politely, as a gentleman taps on the door of a lady's carriage."
    cr "Good morning, Mr Hale. I hope I don't intrude on the tea."
    sor "The next ferry isn't till four."
    cr "Oh, I'm not travelling tonight. I told you. The seventh. The 03:00. I only came to ask after my seat."
    "His face is pleasant and ordinary, a face for the back pew, and the eyes in it are the colour of the water under the pier."
    cr "And to say that I'm afraid I'll be busy for the next half hour, on the Tallow stair, and I'd be grateful if you'd keep your friend on the gantry from coming to watch. She's very rude when she watches."
    sor "What's on the Tallow stair?"
    cr "Tonight's appointment."
    "He says it the way Ruth says {i}the half-past bell{/i}: a thing that happens, on time, whether you like it or not."
    cr "Your violinist, as it happens. The one who plays so badly. He took a coin from a friend of mine last month to pay his rent, and tonight he's going to walk down twenty-two steps into the Cut and stand on the bottom until it's done."
    cr "It's nothing personal. The water has to go somewhere, Mr Hale. It goes down the stairs. Every sum balances."
    "He puts his hat back on. He touches the brim."
    cr "Five nights. Do keep proper time."
    hide bcrane with dissolve
    "Then he isn't on the pier. He's on the roof of the bonded warehouse across the Cut, a grey shape against the lamps, and then he's on the next roof along, going north, toward the Tallow stair, faster than a man can run."
    play sound "audio/sfx/impact.ogg"
    camera at cam_whip(500, 0.35)
    "Something lands on the boards beside the booth: Ione, off the gantry, forty feet, without a sound except the lance."
    show bione hungry at bust_right
    io "He's going along the arcades. They're older than the flood. He can run them all the way to the Tallow stair."
    sor "And you can't."
    io "The Cut's between us. Running water. I'd have to go round by the Lampwick bridge. I'd get there in time to watch."
    "She says it with her teeth together. Across the Cut, the grey shape is already three roofs off."
    "Tied up at the foot of the pier steps is the night ferry: the old steam launch {i}Constance{/i}, with her boiler banked and her lamp lit, waiting for the four o'clock. I've sold tickets for her every night for a year."
    "I've watched her pilot bring her in and out a thousand times. Dace taught me the tiller when I was nine, on the Sunday boat, because he said every clerk should know how the thing works that he sells tickets for."
    sor "Ferries don't stop you."
    io "Ferries need tickets."
    "I'm already reaching under the counter for the punch."
    show insert punch with insert_in
    show insert_dim
    play sound "audio/sfx/clang.ogg"
    "One single, Pier Nine to the Tallow stair. I punch it, clean, through the date. The little brass jaws close on the card with the sound they've made ten thousand times, and for the first time in my life I feel what it means: {i}you may come aboard.{/i}"
    hide insert_dim
    hide insert punch with insert_in
    "I hold it out through the hatch. Ione looks at it, and at me."
    io "Do you know what you've just done?"
    sor "Sold a ticket. It's my job."
    "She takes it. Her fingers close on the card as if it were warm."
    hide screen clock
    jump ch2_chase

label ch2_chase:
    stop amb fadeout 1.0
    $ fight_start()
    $ stem("perc", 0.6, 0.3)
    scene black
    show bg arcades at chase_bg
    show ferry_lamps at chase_lamps
    show chase_arcade at chase_pillars
    show ferry_bow at bow_bob
    show rain_far
    camera at cam_run
    with flash
    play sound "audio/sfx/whoosh.ogg"
    show screen clock("02:38")
    $ qa_mark("sp3_1")
    "The {i}Constance{/i} comes off the pier steps with a shove of her bow and a hiss from her boiler, and the Cut opens in front of us like a street at night: black water, lamps on either bank, the arcades going by on the left in a long colonnade of stone."
    show insert tiller with insert_in
    play sound "audio/sfx/clang.ogg"
    "The tiller is a brass-shod bar as long as my arm, and it fights me. I remember Dace's hand over mine on the Sunday boat: {i}don't steer the boat, son, steer the water.{/i}"
    hide insert tiller with insert_in
    $ stem("str", 0.8, 1.5)
    show bione at bust_right
    io "Faster."
    sor "This is a ferry. She's for schoolteachers."
    io "Then teach her something."
    "I open the throttle. The {i}Constance{/i} puts her nose down and her stern up, and the bow wave goes out from under us white, slapping the steps of every stair we pass: the Lampwick, the Stockade, the Cooper's."
    hide bione with dissolve
    camera at cam_whip(-420, 0.3)
    play sound "audio/sfx/whoosh.ogg"
    "Up on the arcade roofs, keeping pace with us, a grey shape runs the parapet, light as a cat."
    show crane leap at leap_arc1
    play sound "audio/sfx/whoosh.ogg"
    "Crane jumps the gap at Fuller's Court, thirty feet, with his coat-tails flying and one hand on his hat."
    show crane leap at leap_arc2
    play sound "audio/sfx/impact.ogg"
    camera at shake_small
    "He lands on the next roof without a sound. He's wearing someone, I realise: some drowned roofer or steeplejack whose hour he drank. He runs like a man who has run on roofs all his life, because somebody did."
    hide crane
    $ stem("lead", 0.85, 1.0)
    show bione hungry at bust_right
    io "Get me alongside. Close. Under the arcade."
    sor "The arches are lower than the funnel."
    io "Then duck."
    $ dh_setpiece = True
    show arch_wipe at arch_pass
    $ qa_mark("sp3_2")
    play sound "audio/sfx/whoosh.ogg"
    camera at cam_pulse(1.06)
    "We go under the first arch with a foot to spare and the smoke from the funnel rolling back over us, black and hot and full of sparks. Then the second. Then the third. The arcade pillars go by like the teeth of a comb."
    hide arch_wipe
    "Between the fourth and fifth, the {i}Constance{/i}'s side scrapes the arcade steps, iron on stone, a long shriek."
    play sound "audio/sfx/clang.ogg"
    camera at shake_big
    "And Ione goes."
    "She runs up the gunwale, off the bow, across the yard of open water between the ferry and the steps (and while the ferry is touching both, the Cut isn't running water any more, it's a floor), and up the arcade stair in four strides, and onto the parapet."
    show cut_eyes at cutin(0.30, 1)
    play sound "audio/sfx/line.ogg" volume 0.6
    "For half a second, in the lamplight, I see her face: no breath, no hurry, eyes fixed on the grey coat ahead of her like a heron's on a fish."
    hide bione
    "Then she's running the roofs too."
    jump ch2_chase_arch

label ch2_chase_arch:
    show screen clock("02:44")
    $ stem("perc", 0.9, 0.5)
    "Ahead the Cut bends, and at the bend the arcade ends. The two of them are on the last stretch of roof, Crane five strides ahead, Ione gaining."
    "Past the bend there's open water on both sides, nothing to run on, and the low black mouth of the Fuller's arch coming at us at twelve knots."
    "If I swing the {i}Constance{/i} in to the bank, Ione can come back aboard off the end of the roof. If I hold her straight, we go under the arch with the funnel and pray."
    io "{i}Sorin!{/i}"
    $ dh_timed = 5.0
    # round 4 (LEAD 03 proof check): running out of time holds her straight (index 1), not the rewarded bank option
    $ dh_timed_default = 1
    $ dh_timed_label = "hold her straight"
    $ qa_mark("timed")
    $ qa_mark("sp3_3")
    $ menu_key = "ch2_timed"
    menu:
        "Throw the tiller over. Put the bow on the bank for her.":
            jump ch2_timed_bank
        "Hold her straight under the Fuller's arch.":
            jump ch2_timed_straight

label ch2_timed_bank:
    play sound "audio/sfx/clang.ogg"
    camera at cam_whip(-380, 0.3)
    "I throw the tiller over with my whole weight. The {i}Constance{/i} heels so far that the cups in the cabin go over, and her bow hits the bank at the end of the arcade with a crunch that I feel in my teeth."
    if DH5_HAS["constance_bow_ione"]:
        show constance_bow_ione with dissolve
    "Ione comes off the end of the roof without breaking stride and lands on the foredeck. The bow comes off the bank, and we're straight again, in the middle of the Cut, with the arch going by overhead and Crane somewhere above us, out of sight."
    io "Good. Now go."
    $ ione_trust += 1
    jump ch2_bridge

label ch2_timed_straight:
    play sound "audio/sfx/boom.ogg" volume 0.5
    camera at shake_big
    "I hold her straight. The Fuller's arch takes the top off the funnel with a bang like a gun, and a shower of sparks and soot comes down over the deck, and for a moment I can't see anything at all."
    if DH5_HAS["constance_bow_ione"]:
        show constance_bow_ione with dissolve
    "When I can, Ione is clinging to the bow rail, where she landed off the end of the roof, having jumped for a ferry that wasn't coming to meet her."
    "Her face is black with soot. She looks at me as if she'd like to throw me in the Cut, and then she laughs, once, without breath."
    io "You held her straight."
    sor "You said faster."
    io "I'll say it more carefully next time."
    jump ch2_bridge

label ch2_bridge:
    $ dh_timeout_check()
    $ stem("str", 1.0, 1.0)
    scene bg old_bridge at bgc
    show bridge_parapet
    show ferry_bow at bow_bob
    show rain_far
    camera at cam_tilt_up(240, 2.4)
    with dissolve
    play sound "audio/sfx/whoosh.ogg"
    show screen clock("02:47")
    "Past the bend there's only one thing left between us and the Tallow stair: the Old Bridge, four hundred years of black stone, the one bridge on the Cut the flood didn't take."
    show crane bridge at on_bridge
    "And on it, in the middle of the parapet, with his hat back on, stands Crane."
    $ qa_mark("sp3")
    $ qa_mark("sp3_4")
    "He's not running any more. He's waiting for us, as a man waits on a platform. The {i}Constance{/i} will pass right under him."
    "If he steps down onto her deck, there is nothing Ione can do about it, because on a vessel, with a ticket, he's a passenger, and passengers can go where they like."
    show crane bridge at on_bridge, far_dim
    # round 5 (P3 item 3): SP3's peak is the full-frame low shot of Crane on the coping for his two lines
    if DH5_HAS["sp3_crane_low"]:
        show insert sp3_crane_low with insert_in
    else:
        show bcrane smile at bust_left
    $ qa_mark("sp3_5")
    cr "Mr Hale! A single to the Tallow stair, if you please. I'll pay on board."
    "He holds out a card over the parapet: one of my tickets, from my booth, sold to somebody on some night I don't remember. The date is blank. It hasn't been punched."
    "My ticket punch is on its cord round my wrist. I don't remember putting it there."
    cr "It's quite proper. It's a valid ticket. You can't refuse a man with a valid ticket. It's in the regulations, I believe. Ruth would tell you."
    if DH5_HAS["sp3_crane_low"]:
        hide insert sp3_crane_low with insert_in
        show bcrane smile at bust_left
    show bione hungry at bust_right
    io "Sorin. Don't."
    $ retry_label = "ch2_bridge"
    $ menu_key = "ch2_punch"
    menu:
        "Refuse. Keep your hands on the tiller.":
            jump ch2_refuse
        "Reach up and punch his ticket.":
            jump be06

label ch2_refuse:
    $ dh_setpiece = False
    sor "Booth's closed, sir. Ticket office opens at four."
    "Crane's face doesn't change. His hand with the ticket in it stays out over the parapet, palm up, for a coin he knows will drop."
    cr "Oh, well done."
    "The {i}Constance{/i} passes under the bridge with a hollow roar of steam against stone. When we come out the other side, he's no longer on the parapet."
    hide crane
    "He's on the far end of the bridge, walking off it, unhurried, toward the Tallow stair by the long way round, because there's no roof to run between here and there and nothing older than the flood except the stair itself."
    hide bcrane
    "We've got two minutes on him."
    jump ch2_tallow

label be06:
    hide screen clock
    $ store.retry_label = "ch2_bridge"
    "It's a valid ticket. He's right about the regulations; I've read them. I reach up as we pass under him, and he leans down, and I take the card and put it in the jaws of the punch."
    show insert punch with insert_in
    play sound "audio/sfx/clang.ogg"
    "The brass jaws close. {i}You may come aboard.{/i}"
    hide insert punch with insert_in
    play sound "audio/sfx/impact.ogg"
    camera at shake_big
    hide crane
    "He steps down onto the foredeck of the {i}Constance{/i} the way a gentleman steps down from a cab. The deck doesn't dip under him."
    "Ione is already moving, the lance coming round, and he catches the shaft in one gloved hand without looking at it, as if someone had passed him an umbrella."
    cr "Ah ah. I'm a passenger. You'll find I'm entitled to every consideration."
    "Then he does something with his wrist, and the lance goes over the side, and Ione goes after it, into the running water, and doesn't come up."
    hide bione
    show bcrane smile at bust_center
    "He comes aft to the tiller. He takes his hat off. Up close, in the boiler-light, his eyes are the colour of the water under the pier, all the way down."
    cr "Thank you for having me aboard, Mr Hale. You're very kind. Everyone always is."
    play sound "audio/sfx/heartbeat.ogg"
    camera at cam_push(1.12, 1.0)
    "He puts one hand on my wrist, over the ticket punch, as a doctor takes a pulse, and he drinks: not from the blood, from the hour."
    "I feel my whole night go out of me, the tea and the bell and the baker's loaf and the violin, every minute of it, poured, the way you'd pour off the top of a bottle of milk."
    cr "Only tonight's. I'll keep the rest for the seventh. I did say. I always keep proper time."
    "The last thing I see is the Tallow stair going by on the right, and on it, walking down into the water one step at a time with his violin under his arm, a man who played me a jig."
    camera at cam_reset
    call badend("BE06")
    return

label ch2_tallow:
    scene bg canal_night at bgc
    show rain_far
    camera at cam_push(1.1, 6.0)
    with dissolve
    $ stem("lead", 0.6, 2.0)
    show screen clock("02:51")
    "The Tallow stair. Twenty-two steps of green stone going down into the Cut, and on the eighteenth, up to his waist in black water, the violinist."
    show cabman at Transform(xalign=0.66, yalign=1.0, alpha=0.9) as vio_fig
    "He's walking down. Slowly, one step a minute, a bather going into a cold sea. His violin is held up out of the water in both hands, carefully, like a child. His face is calm and empty and wet with rain."
    vio "{i}…have to go down. Have to go down. He paid my rent, he's a gentleman, I have to go down…{/i}"
    "I put the {i}Constance{/i}'s bow against the bottom of the stair. Ione goes over the rail before we touch."
    show bione at bust_right
    "She doesn't go for the man. She goes for the air above his head, where I can't see anything, and swings the lance through it, low and flat, as you'd cut a washing line."
    play sound "audio/sfx/line.ogg" volume 0.7
    camera at cam_pulse(1.06)
    "Something parts with a sound like a harp string snapping. The violinist stops on the nineteenth step with the water at his chest, and blinks, and looks down at the water as if he's never seen it before."
    vio "Oh. Oh, that's cold."
    "I've got him by the collar before he can think about it. He's a heavy man and he's wet through, and I haul him up the stair one step at a time with the violin held over both our heads, and I don't let go until we're on the quay."
    hide vio_fig with dissolve
    "He sits on the top step and shakes. In his waistcoat pocket there's a half-crown, warm as a hand. Ione takes it out with two fingers and throws it far out into the Cut, where it goes in without a splash."
    io "Don't take money from men in grey coats."
    vio "He was so polite."
    io "They always are."
    show screen clock("02:58")
    "On the far end of the Old Bridge, under a lamp, a man in a grey coat lifts his hat to us. Then he puts it back on and walks away, unhurried, into the lower wards, and the rain closes behind him."
    "Somewhere down the Cut, a warden's bell. Then the next stair. Ione flinches at each, and doesn't take her eyes off the place where Crane was."
    io "There'll be another. You know that. The water's coming down the stairs, and he only stood in front of it tonight to see what you'd do."
    sor "What did I do?"
    "She looks at the ticket in her hand, still punched through the date."
    io "You let me aboard."
    $ fight_stop(3.0)
    hide screen clock
    jump ch2_dawn

label ch2_dawn:
    scene bg harbour_night at bgc
    camera at cam_slowpush(1.0, 1.1, 20.0)
    with slowfade
    play amb "audio/sfx/amb_water.ogg" fadein 3.0 volume 0.5
    play music "audio/music/main_theme.ogg" fadein 4.0 volume 0.5
    "I take the {i}Constance{/i} back to Pier Nine at a schoolteacher's pace, with a hole in her funnel and a vampire on her foredeck and nobody to sell a ticket to."
    "At ten to six, with the sky going the colour of dishwater over the sea wall, Ione steps off onto the pier steps and turns."
    show bione at bust_center
    io "I'll pay for the dawn today. That's the first time in a while I've been able to say that."
    io "Don't go to the bollard this morning. I know you want to. Go home and sleep."
    "She's gone before I can answer, the way she always is, a tall shape going up the gantry ladder without a sound."
    hide bione with dissolve
    "I go to the bollard."
    "The thing in my coat is clearer every morning. The fog's gone from it now; it lies on its back by Bollard Nine with its boots to the sky and the rain going into its open eyes, and the eyes are mine, there's no point pretending any more."
    "On its wrist, the date in the little window has turned over in the night."
    "{font=fonts/IBMPlexMono-Regular.ttf}{size=24}{color=#d9b26a}Four nights.{/color}{/size}{/font}"
    "I do the count, standing over it. Name. Date. The way home. My mother's voice. The seven times table. The colour of Tamsin's scarf."
    "Then I try the ferry song, Abena's, the one that goes down and lifts, and there's nothing there but the shape of where it was."
    "I lost a summer yesterday, and a tune last night."
    "A baker's sister will go down to the bakery on Sunday, a violinist will play badly tomorrow on somebody's corner, and a woman who doesn't breathe will see one more dawn. I think I'd make every one of those trades again."
    "I think that's what frightens me."
    window hide
    stop amb fadeout 3.0
    stop music fadeout 3.0
    scene black with slowfade
    play music "audio/music/main_theme.ogg" fadein 2.0 volume 0.6
    show screen chapter_card("END OF NIGHT TWO", "Next: Night Three, “The Gala”", "")
    $ qa_mark("ending")
    pause 4.0
    hide screen chapter_card with slowfade
    $ dh_ending("N2")
    stop music fadeout 2.0
    jump ch3
