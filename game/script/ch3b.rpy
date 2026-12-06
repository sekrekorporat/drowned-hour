## THE DROWNED HOUR · Chapter 3 "The Gala" (Night 3), part B: the Reckoners' Exchange, 21:00-01:00.
## The guest book (BE11 Guest Book; Tamsin's pencil with tamsin_bond >= 3), set piece ★5 The Gala Floor (Hester, Pell
## and one Crane in one room; clue 11 paid), Pell's question (BE09 Benefactor; the tower room with ione_trust >= 2,
## clue 12 echo), and the Exchange's chart: L1 answered, the funnel.

define gb = Character("BOOK CLERK", who_color="#1a1406")

label ch3_gala_door:
    scene bg harbour_night at bgc
    camera at cam_push(1.04, 16.0)
    with slowfade
    show screen clock("20:55")
    play amb "audio/sfx/amb_water.ogg" fadein 3.0 volume 0.4
    "Stockade Quay at five to nine, and every lamp on it is lit, which I have never seen. The cabs are three deep along the water. Somewhere a band is tuning up, a long way off and very high, as if the music were being kept on an upper shelf."
    "I have on my good coat, the one I was buried in last winter at my aunt's funeral, as Tamsin says. It smells of camphor. I've polished my boots with lamp-black and spit."
    show linus at sp_left with dissolve
    "Linus Faro is waiting for me on the quay with his collar up and a card stuck in his hatband that says PRESS, in case anyone should think he had been invited."
    li "Mr Hale. You look like a man going to his own hanging."
    sor "I've never been to a party."
    li "It's the same thing with better sandwiches. Your reply went in by my hand at five, as promised. I didn't read it."
    "He pats his pocket."
    li "I read it. It was very short."
    li "Listen. Whatever they've told you about this evening, it isn't a party. Half the money in Merrowgate is in that building tonight, buying and selling paper on the High Water. Tide bonds. They pay out when the city's old debt closes."
    sor "What old debt?"
    li "That's what I've been trying to find out for four years, Mr Hale. Every time I ask, a man in a violet armband buys me a drink and tells me I wouldn't understand the arithmetic."
    "He looks past me. His face changes."
    li "Well. Good evening, Miss Oduya."
    "He lifts his hat to someone behind me and goes up the steps ahead of us, to be thrown out of somewhere warm."
    hide linus with dissolve
    show btamsin at bust_right with dissolve
    "Tamsin has come along the quay in her mother's good dress, the dark green one with the jet buttons that Abena got married in. She has pinned the white lock under a comb, and the new strand beside it, and neither of them is staying."
    t "Don't say anything."
    sor "I wasn't going to."
    t "You were going to say something kind and I'd have to hit you. Come on. It's nine. Let's go and be looked at."
    stop amb fadeout 2.0
    hide screen clock
    jump ch3_guest_door

label ch3_guest_door:
    scene bg exchange_hall at bgc
    show chandelier_glow at chandelier_at
    camera at cam_push(1.05, 14.0)
    with slowfade
    show screen clock("21:05")
    play amb "audio/sfx/amb_gala.ogg" fadein 2.0 volume 0.55
    "Inside the doors, the warm hits me like a hand. I've spent four years in a booth with a stove the size of a hatbox. This room has a fire at each end that you could stable a horse in, and the light comes down off the chandeliers yellow and thick, as if it had been poured."
    "Just inside the doors, before you're allowed onto the Floor, there's a lectern with a book on it, and a clerk in a violet armband standing behind the book with a pen."
    show insert guest_book with insert_in
    play sound "audio/sfx/paper.ogg"
    "The book is as big as a church Bible. It's open at a page half full of names: a shipowner I've sold tickets to, two aldermen, a man who owns the rope-walk, all signed in the same black ink, all with the same little flourish under them, as if the pen had a habit of its own."
    hide insert guest_book with insert_in
    show btamsin at bust_right
    gb "Good evening. Mr Hale, isn't it? The Master of the Rolls mentioned you particularly. If you'd sign the book, sir, you'll be very welcome on the Floor."
    "He holds out the pen. It's the same kind of pen the runner had on the barge, a steel nib, full. I can feel Tamsin go still beside me in the green dress, a cat watching a door."
    jump ch3_guest_beat

label ch3_guest_beat:
    $ retry_label = "ch3_guest_beat"
    scene bg exchange_hall at bg_still
    show chandelier_glow at chandelier_at
    camera at cam_reset
    show btamsin at bust_right
    $ menu_key = "ch3_guest"
    menu:
        "Show him your hands. \"I'm sorry, my hands are wet from the quay.\"":
            jump ch3_guest_wet
        "Take the pen and sign.":
            jump be11
        "Let Tamsin sign for both of you." if tamsin_bond >= 3:
            jump ch3_guest_pencil

label ch3_guest_wet:
    $ retry_label = None
    "I hold up my hands. They are, in fact, wet; there's no towel on a ferry pier and the rail of the quay stair was running with rain."
    sor "I'm so sorry. I'd ruin your page. Is there somewhere I could dry them?"
    gb "There's a cloakroom, sir, to the left. But the book—"
    sor "I'll come straight back."
    "I don't come straight back. I go to the cloakroom, and dry my hands very thoroughly on a towel with the anchor-and-scales embroidered on it, and come out on the far side, onto the Floor, where the clerk at the lectern can see me and can't leave his book."
    show btamsin grin at bust_right
    t "That was cowardly."
    sor "Thank you."
    t "It wasn't a compliment. It was a very good cowardly. Mama would be proud."
    jump ch3_floor

label ch3_guest_pencil:
    $ retry_label = None
    "Tamsin steps up to the lectern before I can move, and takes a stub of pencil out of the bodice of her mother's dress, and smiles at the clerk a smile I have seen her use on coal merchants."
    show btamsin at bust_right
    t "Miss T. Oduya and guest."
    "She writes it on the line, in pencil, small, in the hand she uses for sums she doesn't trust. Then she licks her thumb and smudges the {i}and guest{/i} until you couldn't swear to it in court."
    gb "Miss Oduya, the book is customarily signed in ink—"
    t "And I'm customarily allergic to it. You'll find there's nothing in the house rules against pencil. I've read them. They're on the back of the invitation, in very small type."
    "The clerk looks at the pencil, and at Tamsin, and at the queue of shipowners forming behind us. He lets us through."
    t "Pencil can be rubbed out. A guest isn't a name. Remember that, if anyone asks you what you signed tonight: you didn't."
    $ tamsin_bond += 1
    jump ch3_floor

## ======== SET PIECE ★5 THE GALA FLOOR (10 shots) ========
label ch3_floor:
    # shot 1: wide, chandelier glow + two crowd planes drifting at 12 and 24 px/s
    hide btamsin
    scene bg exchange_hall at bgc
    show chandelier_glow at chandelier_at
    show crowd_far at crowd_drift_far
    show crowd_near at crowd_drift_near
    camera at cam_slowpush(1.0, 1.05, 24.0)
    with slowfade
    show screen clock("21:40")
    play music "audio/music/main_theme.ogg" fadein 3.0 volume 0.5
    play amb "audio/sfx/amb_gala.ogg" fadein 1.0 volume 0.6
    $ qa_mark("gala1")
    "The Floor of the Exchange is where the city keeps its money when it wants the money to be seen. The ceiling is so high the chandeliers have weather of their own; there's a haze up there, gold, from the candles and the breath of four hundred people."
    "Everyone is moving. Nobody is going anywhere. The crowd goes round the Floor in two slow currents, one near the walls and one in the middle, people turning toward each other and away, and the talk comes up off them like steam off a pot."
    "I hear the word {i}bonds{/i} nine times between the cloakroom and the first pillar. I hear {i}Saturday{/i} six times. I hear {i}the High Water{/i} once, and then the man who said it laughs, and the woman he said it to doesn't."
    # shot 2: Hester enters frame right, violet accent
    show bhester smile at bust_in_right
    play sound "audio/sfx/glass.ogg" volume 0.4
    "A woman comes through the crowd toward me as if it weren't there. Tall, in grey silk with a high collar, a violet ribbon at her throat, violet stones in her ears. Her hair is the colour of iron and done up very plainly, and she is the only person in the room who isn't holding a glass."
    hv "Mr Hale. I'm so glad. Hester Vane; I keep the Rolls here. I sent you a card."
    sor "You sent me a pen."
    show bhester at bust_right
    hv "I did. Most people like a good pen. You've come to the Floor without signing the book, I'm told. That's all right. Nobody's ever done it before, but I'm sure it's all right."
    "She says it pleasantly. She looks at my face while she says it, as a jeweller looks at a stone she hasn't decided the price of."
    hv "Enjoy the evening. Eat something; the oysters are honest. We'll talk later, you and I. There's a chart I'd like to show you."
    hide bhester with dissolve
    # shot 3: Pell at the far pillar, brass watch chain
    show bpell at bust_left with dissolve
    "Across the Floor, at the far pillar, there's a man who isn't moving with either current. Black greatcoat, buttoned to the throat, brass buttons, a brass watch chain across his chest. A grey moustache, a face that looks seventy and isn't."
    "Harbourmaster Augustin Pell. I've stood in front of his desk twice in my life, both times to be told off. He's looking at me now as he looked at me then: like a ledger entry that doesn't add up."
    "He doesn't wave. He lifts one finger off the head of his stick, half an inch, and puts it down again. {i}Later.{/i}"
    hide bpell with dissolve
    # shot 4: one Crane, crossing the floor between them (bust only)
    stop music fadeout 1.5
    play sound "audio/sfx/heartbeat.ogg" volume 0.5
    show bcrane at bust_in_left
    "And there, in the gap the crowd has left between the Master of the Rolls and the Harbourmaster, as if the room had made it for him: a grey coat, beautifully cut. A grey hat in a grey glove. A pleasant face, smooth and patient."
    "He's crossing the Floor toward me, at an ordinary walking pace, and nobody looks at him. Not because they can't see him. Because they've decided not to."
    show bcrane smile at bust_center with move
    cr "Mr Hale. They let you in. I did hope."
    "My mouth has gone dry. There are four hundred people within shouting distance and every one of them is holding a glass of something and talking about bonds."
    sor "You're a guest here?"
    cr "I'm a client. A very old client. Mrs Vane and I have done business since before you could walk. Would you care to dance? No? Quite right. Neither would I."
    # shot 5: the band starts; the camera drifts 40 px with the music
    play music "audio/music/main_theme.ogg" fadein 1.0 volume 0.5
    camera at cam_drift40(8.0)
    "At the end of the Floor the band starts a slow set, strings and a harp, and the two currents of the crowd fall into step with it. The whole room sways a little, left and right, a moored boat in a swell."
    cr "I've watched you three nights now. You're very good at your job. You punch the tickets you should and you don't punch the ones you shouldn't. You keep your eyes on your tea."
    cr "Mostly."
    # shot 6: the gloved hand offered
    show insert gala_gloves with insert_in
    play sound "audio/sfx/coin.ogg" volume 0.5
    "He holds out his hand. Grey kid glove, a pearl button at the wrist. Palm up, as you'd offer to help a lady down from a cab. There's a coin in it. A half-crown, warm; I can feel the warm off it from here."
    cr "For your trouble on Monday night. You were very kind to have me aboard."
    "I keep my hands in my pockets. I keep them there so hard the seams creak."
    hide insert gala_gloves with insert_in
    # shot 7: the three in one frame, for exactly one line (busts at x 0.2 / 0.5 / 0.8)
    show bpell at bust_at(0.2)
    show bcrane at bust_at(0.5)
    show bhester at bust_at(0.8)
    with dissolve
    $ qa_mark("gala7")
    "For a moment, without anybody arranging it, the three of them are in one line across the Floor: the Harbourmaster at his pillar, the gentleman in grey in front of me, the Master of the Rolls by the band, each one looking at me, as if I were a sum the three of them had been set to do."
    hide bpell
    hide bhester
    with dissolve
    # shot 8: Crane pays clue 11
    show bcrane at bust_center
    cr "You still don't know what you are, do you."
    sor "A ferry clerk."
    show bcrane smile at bust_center
    cr "Yes. And a very good one. You keep proper time, Mr Hale; I said so on Sunday night. You keep it better than any clock in this room. You've been keeping it for twelve years, and you didn't even know you were winding it."
    cr "It comes due on the seventh. At three in the morning, when the tide is all the way in. I'll be on the 03:00, as I told you, with my ticket. And you'll be holding something that was never yours to hold."
    $ clue(11)
    sor "What am I holding?"
    cr "Ask Mrs Vane. She'll show you the chart. She loves the chart."
    # shot 9: every clock in the hall strikes; Ione at a high window, once
    show screen clock("22:00")
    play sound "audio/sfx/bell_far.ogg"
    camera at cam_pulse(1.03)
    "Every clock in the Exchange strikes ten at once. There must be fifty of them, on the pillars, over the doors, on the chains across the waistcoats of four hundred people, and they all strike together, so close together it is one enormous note."
    show bione soft at bust_window
    "And in the second of the first stroke, high up in the dark of the tall windows over the band, outside the glass: a pale face, a dark coat, looking in. Ione."
    "Then she's gone, and the clocks are still striking, and Crane is looking at the window too, with his head on one side, as a man looks at weather."
    cr "She's very rude when she watches."
    hide bione
    hide bcrane with dissolve
    # shot 10: Sorin alone under the chandelier
    stop music fadeout 4.0
    camera at cam_reset
    "When the tenth stroke is done, he's gone. The crowd has closed over the gap where he was, and the band has started something else, and a waiter is offering me an oyster on a silver plate."
    "I stand under the biggest chandelier in Merrowgate with my hands in my pockets and nobody to talk to, and I think: he's been watching me for three nights. And for twelve years, I've been winding something."
    "I take the oyster. Abena would want me to eat."
    hide screen clock
    jump ch3_pell

## ---------------- Pell takes him aside ----------------
label ch3_pell:
    scene bg exchange_hall at bgc
    show chandelier_glow at chandelier_at
    show crowd_far at crowd_drift_far
    camera at cam_push(1.08, 12.0)
    with dissolve
    show screen clock("22:30")
    play amb "audio/sfx/amb_gala.ogg" volume 0.35
    show bpell at bust_left with dissolve
    "At half past ten the Harbourmaster finds me by the oysters, and takes my elbow in a grip like a mooring line, and walks me to the far pillar, where the band is loud enough that nobody will hear us."
    p "Hale."
    sor "Sir."
    p "You didn't sign the book."
    sor "No, sir."
    show bpell stern at bust_left
    p "Good. That's the first sensible thing anybody under thirty has done in this building tonight."
    "He takes out his watch. Brass, old, a dent in the case. He doesn't open it. He holds it shut in his palm, the way some men hold a stone in a pocket for luck."
    p "The man in grey. He spoke to you."
    sor "He offered me a coin. I didn't take it."
    p "Good. Second sensible thing."
    p "Listen to me, Hale. I've kept the harbour twelve years. In that time I've buried more people than a parish priest. I don't intend to bury you. Something is coming up the Cut toward your pier, one stair a night, and the people in this room are betting on what happens when it gets there."
    p "So I'm asking you, as the man who signs your wages: is there anything you know that I ought to? Anyone who's been near your pier at night that you haven't told Ruth about?"
    "I think of Ione at the window, outside the glass. Of Tamsin on the Bell Stair saying {i}she carries paper{/i}. Of Pell's grip on my elbow, which hasn't let go."
    jump ch3_pell_beat

label ch3_pell_beat:
    $ retry_label = "ch3_pell_beat"
    scene bg exchange_hall at bg_still
    show chandelier_glow at chandelier_at
    camera at cam_reset
    show bpell stern at bust_left
    $ menu_key = "ch3_pell"
    menu:
        "Say nothing. \"No, sir. Nothing I haven't told Ruth.\"":
            jump ch3_pell_nothing
        "Tell him: the Unclocked woman on the gantry carries a contract.":
            jump be09
        "Lie, badly. \"There's a cat. Ballast. He stamps things.\"":
            jump ch3_pell_lie
        "Ask him instead: \"What's the room at the top of the Clock Tower for?\"" if ione_trust >= 2:
            jump ch3_pell_tower

label ch3_pell_nothing:
    $ retry_label = None
    sor "No, sir. Nothing I haven't told Ruth."
    show bpell at bust_left
    "He looks at me for a long time. Long enough for the band to finish a piece and start another. Then he lets go of my elbow, one finger at a time."
    p "All right. You're a bad liar, Hale, but you're a loyal one, and I'll take loyal. Ruth has wardens on every stair from Tallow down. If you need them, ring."
    p "Three rings. You remember."
    sor "Three rings."
    jump ch3_chart_table

label ch3_pell_lie:
    $ retry_label = None
    sor "There's a cat. On the pier. Ballast. He stamps things."
    show bpell stern at bust_left
    p "A cat."
    sor "He's very— he stamps the tickets. With his feet. Paws. I didn't think it was worth a report."
    "The Harbourmaster looks at me with an expression I can only describe as a man watching a ship hit a pier very slowly."
    p "Hale, that is the worst lie I have heard in thirty years at sea, and I was once told by a first mate that a hundredweight of rum had evaporated."
    show bpell at bust_left
    p "Keep your secret. I'll find it out. Ruth has wardens on every stair from Tallow down. Ring if you need them. And feed the cat."
    $ pell_favor += 1
    jump ch3_chart_table

label ch3_pell_tower:
    $ retry_label = None
    sor "Sir. What's the room at the top of the Clock Tower for?"
    "On the second night, when the wardens' bells went down the Cut, Ione flinched, and looked up: not at the bells, at the Clock Tower, at one lit window under the face. I asked her what it was. {i}Pell's spare room,{/i} she said. {i}One chair. Ask him who it's for, if you ever want to see him frightened.{/i}"
    show bpell stern at bust_left
    "His hand closes on the watch. For a second he looks every one of the seventy years his face pretends to."
    p "Who told you there was a room?"
    sor "Someone who's seen the window lit."
    "He opens the watch. He doesn't mean to; his thumb does it on its own, the way your tongue goes to a bad tooth. The hands stand where they've always stood since I first saw them on his desk: eleven minutes past three."
    $ clue(12)
    "Not twelve. Eleven. I'd always thought it a clockmaker's carelessness. The way he's looking at it now, it was never careless in its life."
    p "It's a room for waiting in, Hale. That's all. It was built for one, and it's never been used, and I pray to God it never will be."
    show bpell at bust_left
    p "Don't go asking about it. Don't tell whoever told you that you asked. And on Saturday night, whatever happens, stay on your pier and ring if you need us."
    "He shuts the watch with a click and puts it away, and he's the Harbourmaster again, and I'm a clerk who's been told off."
    jump ch3_chart_table

## ---------------- the Exchange's chart: L1, the funnel ----------------
label ch3_chart_table:
    hide bpell with dissolve
    scene bg exchange_hall at bgc
    show chandelier_glow at chandelier_at
    camera at cam_push(1.1, 14.0)
    with dissolve
    show screen clock("23:20")
    play amb "audio/sfx/amb_gala.ogg" volume 0.3
    show btamsin at bust_right
    "I find Tamsin by the fire at the south end, eating a sandwich with tremendous concentration. Before I can tell her about Crane, a clerk in a violet armband is at my elbow."
    gb "The Master of the Rolls asks if you'd step over to the chart table, sir. And the young lady."
    show bhester at bust_left with dissolve
    "At the end of the Floor, under the gallery, there's a long table with a green baize top, and on it, under glass, a harbour chart: the same Company chart that hangs in my booth, the ferry routes in red, the stairs of the Cut drawn as small ladders."
    show insert map_pins with insert_in
    "Somebody here has put pins in it. Four brass pins, in a line down the Cut. The Lampwick landing. The Stockade steps. Cooper's Stair. Tallow."
    "And a fifth pin, violet-headed, at the bottom of the Cut, in the little square with a figure nine in it."
    hide insert map_pins with insert_in
    hv "You've made one of these yourself. I can see it on your face. Most people need it explained to them twice."
    sor "Four drownings in a line. A week apart at the top, a night apart at the bottom. Walking down the Cut toward my pier."
    hv "Toward your pier, yes. Do you know what an echo is, Mr Hale? Not what it looks like. What it is."
    sor "The last hour of someone who died. Playing over."
    hv "An open wound in time. A fresh echo is soft, like a new-dug grave; the ground hasn't settled. If you pour anything near a fresh echo, it runs in. Water. Hours."
    show bhester smile at bust_left
    hv "Twelve years ago, on the night of the High Water, at twelve minutes past three, this city borrowed an hour. A very large hour, against a great many accounts. On Saturday night, at the same minute, the loan falls due and the account closes. When an account closes, everything in it pours out."
    t "Into the nearest fresh echoes."
    hv "Miss Oduya has been reading things she oughtn't. Yes. Into the nearest fresh echoes. And whoever is standing among those echoes with a cup can drink a whole city's hour at one swallow."
    sor "Crane."
    hv "Silas Crane, of the Tally. He's been ringing the place where the account will close with fresh drownings, one stair a night, so that on Saturday, when it pours, it pours into echoes he can reach."
    "I look at the violet pin. Tamsin is looking at it too. She has stopped eating the sandwich."
    sor "Why there? Why does it close at Pier Nine?"
    show bhester at bust_left
    hv "An account closes where its holder stands, Mr Hale. That's the first line of the Rolls. And only something that has died can hold an hour; that's the second."
    hv "Which is why it puzzles the Exchange so much, you see, that the one person who stands on Pier Nine every night at three o'clock is a perfectly healthy young man who drinks tea."
    "The fire cracks. The band is playing something with a harp in it. I can hear my own pulse in the ear nearest the fire."
    t "Mrs Vane. That's enough."
    hv "Is it? I thought it was rather a lot less than enough. I thought he might like to know what everyone in this room has paid money on."
    show bhester smile at bust_left
    hv "Think about it, Mr Hale. I'm in the Rolls Office every morning from nine. Bring a pen."
    hide bhester with dissolve
    "She goes. The crowd takes her back the way it takes everything, and the clerk at my elbow has gone too, and it's only Tamsin and me and the chart."
    show btamsin tired at bust_right
    sor "Tam. What does she mean, holder?"
    t "I don't know."
    sor "You're lying."
    t "I'm not lying. I don't know all of it. I know some of it, and the some I know isn't mine to say, and I'm not going to say it in this building with that woman's clerks reading our lips. Not here."
    t "Come on. Your relief goes off at one. Let's get you back to your pier, where at least the only thing listening is the water."
    hide btamsin with dissolve
    stop amb fadeout 3.0
    hide screen clock
    jump ch3_booth_return

## ---------------- BE11 Guest Book ----------------
label be11:
    $ store.retry_label = "ch3_guest_beat"
    "I take the pen. It's only a guest book. Everyone else has signed it. I put the nib to the line under the rope-walk man's name, and I sign: {i}S. Hale, Pier Nine.{/i}"
    play sound "audio/sfx/paper.ogg"
    "The ink goes into the paper and keeps going. It sinks the way rain sinks into dry sand, and where my name was there's a faint warm brown mark, like a scorch."
    show btamsin at bust_right
    t "Sorin. Oh, Sorin, no."
    show bhester smile at bust_left with dissolve
    "Hester Vane is at the lectern. I didn't see her cross the Floor. She has the book turned toward her, and she's reading the small print at the foot of the page, the lines I took for the printer's name."
    hv "{i}The undersigned, being of sound mind and an open account, assigns to the Reckoners' Exchange all hours held by him, in consideration of the hospitality of the house.{/i}"
    hv "The oysters are very good tonight, Mr Hale. I hope you'll think it a fair price."
    play sound "audio/sfx/bell_far.ogg"
    camera at shake_small
    "Somewhere very deep down in me, under the count, under my name and the date and the way home, something comes loose. It doesn't hurt. It goes out of me, as the tide goes out under a moored boat, and leaves me sitting on the mud."
    "Every clock in the Exchange stops. I hear them stop. Fifty clocks, at five past nine."
    t "You can't. He didn't read it. You can't—"
    hv "A signature is consent, Miss Oduya. You of all people know that. Your mother's daughter."
    "Hester closes the book. She tucks it under her arm, as you'd carry a parcel home from market. Behind her the band is still playing, and nobody on the Floor has noticed that their watches have stopped, and the last thing I see clearly is Tamsin's face, as white as her lock."
    call badend("BE11")
    return

## ---------------- BE09 Benefactor ----------------
label be09:
    $ store.retry_label = "ch3_pell_beat"
    sor "There's an Unclocked woman. On the gantry above my pier. She's been there every night. She carries a contract, sir. Tamsin read it on her."
    show bpell stern at bust_left
    "His hand tightens on my elbow until I feel the bones in it."
    p "A contract. On the gantry above you. For three nights."
    sor "She's saved my life twice—"
    p "That's what they do, Hale. They keep the stock in good condition until the day of sale."
    "He lets go of my elbow. Then he takes it again, more gently, which is worse."
    p "Ruth."
    show bruth stern at bust_right with dissolve
    "Ruth Calloway is at my other side. I didn't see her come. Two tidewardens in oilskins are behind her, at a respectful distance, with their bells muffled in their pockets."
    ru "Sir."
    p "Mr Hale isn't going back to Pier Nine tonight. He's coming with us to the Tower. Find him a blanket; it's cold up there."
    sor "Sir, my shift—"
    p "Your shift is covered until Sunday. You'll thank me on Sunday."
    play sound "audio/sfx/door.ogg"
    scene black with slowfade
    "The room at the top of the Clock Tower is round, and stone, and has one chair in it, and one window, high up, that looks at the back of the great clock face. The numerals are backwards from in here. The hands go the wrong way."
    "There's a lock on the door on the outside. There's a blanket. Someone has brought up a tray with a pie on it and a pot of tea, and it's good tea, and I sit in the one chair and drink it."
    play sound "audio/sfx/bell_far.ogg"
    camera at shake_small
    "At three in the morning on Saturday night, four nights from now, I'll be sitting in this chair. I know that, the way you know the bottom step in the dark. I'll be sitting here, and the 03:00 will leave Pier Nine without its clerk."
    "And whatever was supposed to close at my feet will close somewhere else, somewhere nobody's ready for. The only thing in this room built for one is the chair, and the one is me."
    call badend("BE09")
    return
