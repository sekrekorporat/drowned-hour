## THE DROWNED HOUR · Chapter 1, part B: the shift (23:00–01:55).
## Clues: 15 Sodden bow, 10 Linus's map (again), 14 memorial half-crown, 9 Tamsin stares at the bollard,
## 8 cold hands (again), 11 Crane wants the 03:00 on the seventh, 3 cuff (again). BE02 Warm Coin, BE04 Curiosity.

label ch1_shift:
    camera at cam_reset
    scene bg street_rain at bgc
    show rain_far
    camera at cam_push(1.06, 14.0)
    with slowfade
    show screen clock("22:50")
    play amb "audio/sfx/amb_rain_harbour.ogg" fadein 3.0
    "I sleep through the day as I'd sleep on a ferry: badly, and with one ear open for the bell."
    "At ten to eleven I walk down to Pier Nine along the Tallow Cut, with my coat buttoned to the throat and the scorched cuff turned under so the dockers won't laugh at it."
    $ clue(3)
    "Kettle in October. I tell myself so every time I turn it under. It is beginning to sound like a prayer."
    scene bg canal_night at bgc
    show rain_far
    camera at cam_whip(500, 0.6)
    with dissolve
    play sound "audio/sfx/steps_boards.ogg"
    "The wardens are already out. Ruth keeps her word. Two oilskins to a stair, a lantern and a brass hand-bell each, standing at the top of every flight of steps that goes down into the canal."
    "They nod to me. I nod back. We are all employees of the night."
    "And on the far side of the Cut, on the old water-steps that go down into the canal and keep going, are the others."
    camera at cam_push(1.18, 5.0)
    "There are seven of them tonight. Sometimes there are three, sometimes a dozen."
    "They stand on the drowned steps in water to their shins, very still, in clothes that were old twelve years ago: a docker's smock, a shawl, a lock-keeper's coat with brass buttons gone green."
    "They never come up out of the water. They never come closer than the water."
    "The wardens on our side don't see them. I've watched the wardens look straight across the Cut and go on talking about the price of coal."
    "As I pass, the seven of them bow."
    play sting "audio/music/sting_count.ogg"
    "All together, from the waist, the slow formal bow you give at a funeral to the family of the dead."
    $ clue(15)
    "They have done it every night since the autumn. I have never once bowed back. I don't know what I'd be agreeing to."
    "I keep walking. I keep my eyes on the boards."

    # ---- the booth, Linus ----
    camera at cam_reset
    scene bg booth at bgc
    show rain_glass
    camera at cam_push(1.04, 20.0)
    with slowfade
    show screen clock("23:40")
    play music "audio/music/booth_night.ogg" fadein 3.0
    play sound "audio/sfx/kettle.ogg"
    "Ballast is on the punch. The kettle is on the ring. The 23:20 has gone over with a full deck: theatre crowd, shift change at the gasworks, a man with a goat."
    "I don't look at the bollard at the end of the boards. I've been not looking at it since I arrived."
    show linus at sp_center with dissolve
    li "One to Stockade Quay, return. I'm not going to Stockade Quay. I just want to stand in your lee."
    "Linus Faro of the {i}Lampwick Gazette{/i} leans on my window with rain running off the brim of his hat and a notebook already open in his hand."
    "He's about twenty-five, all elbows and ink, with the kind of face that's always slightly out of breath even when standing still."
    sor "You drew a map of my pier in the paper."
    li "I drew a map of {i}the{/i} pier. You're on it by coincidence. Did you see him? The courier?"
    "I punch his ticket. Ballast resents it."
    sor "I see a lot of people."
    li "Tobias Wend. Twenty. Bonded courier, Marrow & Sons. Found on the Lampwick landing seven nights ago with two marks on his wrist and no water in his lungs." 
    li "Coroner wrote {i}drowned{/i}. You know what a drowned man has in his lungs, Mr Hale?"
    sor "Water."
    li "{i}Water.{/i} Two of them now. Not one with a drop of canal in him. And the second a stair closer to you than the first."
    "He turns the notebook so I can see it. The same curve as in the paper, but in pencil, with times written beside each cross in a small furious hand: {i}02:58. 03:00.{/i} Below them the line goes on in dots, past Cooper's, past Tallow, with no crosses yet and room left for them."
    $ clue(10)
    li "Both just before three. And here's the bit the editor cut. The Stockade steps are a hundred and sixty yards from this window. The Lampwick landing is two hundred." 
    li "Forty yards a time. Cooper's next, then Tallow, then {i}your{/i} water-steps."
    "He taps the anchor on his map with the end of his pencil. Tap. Tap. Like someone knocking politely on a door."
    "Under the map there's a list, ruled off in columns like a ferry manifest. Two names. Two ages. Two trades."
    "{i}Tobias Wend, courier, 20. Albert, lighterman, 44.{/i} And below the ruled line, on its own, in older pencil: {i}Rope-walk girl, 17. ?{/i} The girl has no name, only a question mark, and the question mark has been gone over so many times the pencil has cut through the page."
    sor "Who's she?"
    li "Not one of these. She went in last winter, off the rope-walk wharf, in the ordinary way. Water in her lungs. Nobody's claimed her, so she's still in the cold room at Tallow."
    li "I go and stand there on my way to work. Somebody ought to. I keep her on the page so I don't forget she isn't on the list."
    "He says it lightly, as if it were the weather, and turns the page before I can see his face."
    li "I went to your Office. The Harbourmaster's. Deputy Calloway gave me four minutes and a cup of tea I wasn't allowed to drink."
    li "She said, and I wrote it down: {i}The Office does not comment on the deaths of private citizens on public stairs.{/i}"
    sor "That sounds like Ruth."
    li "Then she put a chain across the top of the Stockade steps and a warden at the bottom. You don't chain a stair for an accident, Mr Hale. You chain it for a habit."
    "He says {i}habit{/i} with relish, the way other men say {i}scandal{/i}, and writes it in the margin before it can get away. The margin is full of them: good lines saved for later, for the column the editor will cut."
    li "So I'm asking. As one night worker to another. Have you seen anything on the water?"
    "{i}Don't look at the water after 2:00.{/i}"
    sor "It's not two yet."
    "Linus looks at me for a long moment, then laughs, one bark through the nose, and writes something down."
    li "That's the best non-answer I've had all week. I'll be on the Sluice Bridge till four if you change your mind. Look for the hat."
    hide linus with dissolve
    "He goes off into the rain with his collar up, and I watch the hat bob away along the boards, and I think: {i}that is a man who would step into the water just to find out how cold it is.{/i}"
    "The Sluice Bridge is the oldest thing on the lower wards."
    "The High Water took every other bridge between here and the Tallow basin and left that one standing: grey stone on grey stone, with the old sluice gates rusted shut underneath and a toll-house nobody has collected a toll from in twelve years."
    "The dockers have a saying about it. {i}Anybody can cross the old bridge.{/i} They say it as a joke about the toll. I've never asked what else they mean by it, and nobody's ever laughed quite enough for it to be only a joke."
    "I like him. I wish I didn't. It's easier when they're strangers."

    # ---- Pim's warm coin ----
    show screen clock("00:20")
    stop music fadeout 3.0
    play amb "audio/sfx/amb_rain_harbour.ogg" volume 0.6
    "At twenty past midnight, the rain changes key again."
    "Nobody comes over the bridge. Nobody comes along the boards. There's simply, all at once, someone at the window: a small someone, standing on tiptoe to see over the counter."
    show pim at sp_center with dissolve
    "A boy of ten or eleven, swamped in a grey gentleman's overcoat that drags on the wet boards behind him. The sleeves are rolled six times. The collar comes up past his ears."
    "His face is very clean. That's what I notice. In the rain, on the lower wards, at midnight, a boy's face as dry as a page."
    pim "What time's the last boat, mister?"
    sor "Three o'clock."
    pim "Every night?"
    sor "Every night."
    pim "Even Saturday?"
    sor "Especially Saturday. It's the anniversary. There'll be a crowd going over to the memorial."
    pim "He'll be glad. He likes a crowd."
    "He smiles. He has very small, very even teeth."
    "His boots, I notice, make no sound on the boards when he shifts his weight. The rain goes into the shoulders of the grey coat and doesn't make them darker."
    "I keep my hands where they are, flat on the counter, and my voice where it is, flat in my throat."
    sor "Do you want a ticket?"
    pim "Not tonight. I'm only looking at the boat. He wanted to know which boat."
    play sound "audio/sfx/coin.ogg"
    "He reaches up out of the enormous sleeve and puts a coin on the counter, and slides it across to me with one finger."
    pim "For your trouble."
    show insert coin_palm with insert_in
    show insert_dim
    play sound "audio/sfx/coin.ogg"
    "It's a half-crown, but not the ordinary kind. The face is the sea-wall, not the old king. Around the rim: {b}HIGH WATER MEMORIAL{/b}. On the reverse, in tiny raised numerals, {b}03:12{/b}."
    hide insert_dim
    hide insert coin_palm with insert_in
    $ clue(14)
    "They struck them for the tenth anniversary. Nobody spends them; people keep them in drawers."
    "I touch it with the tip of one finger."
    "It's warm. Not warm from a pocket. Warm the way a hand is warm. Warm the way something is warm that ought, by every rule of the night, to be as cold as the rain."
    "{i}Don't take a coin that's warm.{/i}"
    jump ch1_coin_choice

label ch1_coin_choice:
    $ retry_label = "ch1_coin_choice"
    scene bg booth at bgc
    show rain_glass
    show pim point at sp_center
    show screen clock("00:21")
    "The boy waits. He has a lot of patience, for a child. It's the patience of something that has never once in its life been hungry for long."
    $ menu_key = "ch1_coin"
    menu:
        "Push the coin back across the counter.":
            jump ch1_coin_back
        "Keep it. It's only a coin, and he's only a boy.":
            jump be02

label be02:
    hide screen clock
    "It's a coin. He's a child. A tip is a tip, and the rules on the drawer are the rules of a man who smelled of peppermint and left."
    sor "Thank you."
    "I put it in my waistcoat pocket. It sits there over my heart like a second, smaller one, and beats."
    pim "{i}You're welcome,{/i} mister."
    hide pim with dissolve
    "He goes, and I don't see him go."
    play sound "audio/sfx/heartbeat.ogg" loop
    camera at cam_push(1.15, 8.0)
    "The coin stays warm all night. By one it's the warmest thing in the booth. By half past, the kettle seems cold beside it."
    "By two I can hear it. Not a sound, exactly: a voice, very courteous, in the place behind my breastbone where I keep the things I'd never say out loud."
    cr "Would you have the time?"
    "I look at my watch. I tell it the time. I don't remember deciding to."
    cr "Thank you. Come down to the water, would you? There's a good man."
    stop sound
    camera at cam_drown
    scene bg pier_nine at bgc
    show rain_near
    with dissolve
    "I go down to the water."
    "I go down the water-steps, one, two, past the line where the stone turns green, and the rain on my face becomes the canal on my face."
    "The seven figures on the far steps stop bowing and stand up straight, and one of them, the lock-keeper with the green buttons, opens his mouth to call out a warning that never reaches me."
    "On the far bank a man in a grey coat lifts his hat."
    "The coin in my pocket is still warm when they find me. It's the only part of me that is."
    camera at cam_reset
    call badend("BE02")
    return

label ch1_coin_back:
    "I push it back. One finger, the way he gave it."
    sor "Company rules. No tips."
    hide cut_coin
    "For a second, something in that small dry face is not a child's at all. It's older than the bridge. It's doing a sum."
    "Then it's a boy again, and he shrugs inside the great grey coat and sweeps the coin back up his sleeve."
    pim "Suit yourself, mister. He said you might."
    pim "He said you were a proper one."
    hide pim with dissolve
    "When I look up again he's gone. There are no wet footprints on the boards."
    "There's a ring on the counter where the coin lay: a faint round mark in the varnish, as if a cup of something hot had stood there for an hour."
    play music "audio/music/booth_night.ogg" fadein 4.0 volume 0.8

    # ---- Tamsin's noodles ----
    show screen clock("01:05")
    "Tamsin comes at five past one with a covered pot in a string bag and her slide rule behind her ear, slipping in under the booth's side door the way she has since we were children and I was not allowed visitors."
    show btamsin grin at bust_in_left
    t "Late rush. Six dockers and a bishop. Don't ask about the bishop."
    "She sets the pot on the counter and lifts the lid, and the booth fills with steam and ginger and pork, and for a minute it's just a booth on a pier, and there's no curve on any map."
    t "Eat it while it's hot. Mama says you're getting thin. Mama says it like it's a moral failing."
    $ menu_key = "ch1_noodles"
    menu:
        "Eat with her and talk about nothing.":
            $ tamsin_bond += 1
            "We eat out of the same pot with two pairs of chopsticks, the way we did when we were twelve and thirteen and the barge was the only warm place in the ward."
            "She tells me about the bishop after all. It's a very good story. I laugh hard enough to wake Ballast, who bites me."
            "Then, because she's Tamsin, she tells me the Office gossip: who has been seen leaving the Exchange by the back stair, which warden is courting which lock-keeper's daughter, how Pell sent back his lunch three days running and ate nothing but tea."
            t "And a clerk came over from the Rolls yesterday, from the Exchange, in a violet armband, asking to see the staff file for Pier Nine. Your file."
            sor "Mine? What for?"
            t "He didn't say. Pell came out of his office and sent him away himself, which he never does. Pell doesn't send people away. He has people for that."
            "She says it as gossip, lightly, with her mouth full. But she's watching me over the chopsticks while she says it, the way you watch a sum to see if it moves."
            "She steals the last piece of pork from my side of the pot and eats it with enormous satisfaction, and for ten minutes the curve on Linus's map is just a line in a newspaper and nobody I know has ever drowned."
            "When the pot is empty she leans on the counter beside me and looks out at the boards."
        "Eat, and ask about the grey in her hair.":
            $ tamsin_bond += 1
            "We eat out of the same pot. Halfway down, I reach over and touch the braid above her left ear, where the grey thread is."
            sor "That's new."
            t "It's a reckoner's thread. Everybody at the Office has them. Pell's got a whole head of them, look at him."
            sor "Pell's fifty-four."
            t "Pell's {i}very{/i} good at sums."
            "She takes my hand away from her hair, gently, and holds it a moment too long. Her fingers are colder than the night."
            $ clue(8)
            t "Every sum balances, Sorin. Eat your noodles."
            "When the pot is empty she leans on the counter beside me and looks out at the boards."
        "Say you're not hungry.":
            $ noodles_skipped += 1
            sor "I ate before I came."
            t "Liar. You ate {i}yesterday{/i} before you came."
            "She puts the lid back on with a little more force than it needs and pushes the pot into the corner by the kettle, to keep warm, for later, for when I come to my senses."
            t "I'll tell Mama you're on a diet. She'll put the prices up to punish you."
            "Then she leans on the counter beside me and looks out at the boards, pointedly not at me."
    "And she stops."
    camera at cam_push(1.2, 3.0)
    "It's a small thing. She doesn't gasp, doesn't point. Her hand just stops on the lid of the pot, and her eyes go down the length of the pier to the end of the boards."
    "To Bollard Nine. Exactly to the place where, last night at 03:12, I watched myself lie in the rain."
    $ clue(9)
    "It's only one o'clock. There's nothing there now. Just a squat iron post with a ring of wet rope."
    sor "What is it?"
    t "Nothing."
    "She says it too fast. Then, carefully, lightly, testing ice:"
    t "Sorin. If you wanted a week off, just this week, I could square it with Pell. He likes you. He'd find somebody for the booth."
    sor "Why would I want a week off?"
    t "Because it's the anniversary. Because you look like a lamp somebody's turned down." 
    t "Because I'm asking."
    "I think of the anchor on Linus's map, and the curve closing like a hand. I think of the boy's dry face, and the warm coin. I think: {i}if I'm not here, whatever is coming to Pier Nine will find the light off, and something else will be standing in it.{/i}"
    sor "Somebody has to keep the kettle on."
    "Tamsin looks at me for a long moment. Then she laughs, not lightly at all."
    t "You and Pell. You should get matching hats."
    t "I'll be on the barge. If anything happens, anything, you ring that bell three times and you {i}run{/i} to the barge, do you hear me? Not toward it. Away."
    sor "Ruth said ring and stay in the booth."
    t "Ruth isn't your friend. I am."
    hide btamsin with dissolve
    "She takes the pot and goes. I watch her small lantern all the way along the boards and up the Tallow stair. She doesn't look back at the bollard. She very carefully doesn't."

    # ---- the voice in the canal ----
    jump ch1_voice_beat

label ch1_voice_beat:
    $ retry_label = "ch1_voice_beat"
    camera at cam_reset
    scene bg booth at bgc
    show rain_glass
    show screen clock("01:34")
    stop music fadeout 3.0
    play amb "audio/sfx/amb_water.ogg" volume 0.7
    "At half past one, the canal says my name."
    "It comes up from under the boards, under the booth, from the black water lapping at the piles. A woman's voice, a little hoarse, a little out of breath, the way your mother sounds calling you in from the street when it's getting dark."
    vo "Sorin?"
    camera at cam_push(1.3, 4.0)
    play sting "audio/music/sting_count.ogg"
    vo "Sorin, love. The gate's stuck. I can't hold it on my own. Come and help me with the gate."
    "I know that voice."
    "I haven't heard it in twelve years. I couldn't have described it yesterday if you'd paid me. But it's in me the way the courier's pear was in him, under thought, under memory, under all the smooth places."
    vo "{i}Sorin.{/i} Please. The water's coming."
    "Echoes repeat. I know that."
    "Every echo in this city is a record playing back the last hour of someone's life, and my mother's last hour, wherever it is, was twelve years ago at three in the morning, at a gate somewhere in the lower wards that nobody has ever been able to name to me."
    "It wasn't half past one under Pier Nine. And it didn't have my name in it. She didn't know I'd be listening."
    $ menu_key = "ch1_voice"
    menu:
        "Keep your eyes on your tea.":
            jump ch1_voice_ignore
        "Answer her.":
            jump be04

label be04:
    hide screen clock
    sor "Mum?"
    "It comes out of me all at once. I'm on my knees on the booth floor, with my face to the gap in the boards where the canal breathes."
    "The water goes quiet. Listening."
    vo "There you are."
    camera at cam_desat
    play sound "audio/sfx/splash.ogg"
    "And the voice is still hers, exactly hers, every hoarse breath of it, but it's coming from something that's wearing her the way you'd wear a borrowed coat: a little loose at the shoulders, the sleeves rolled up."
    "Something that has tasted her last hour, somewhere, once, and kept the voice as a souvenir."
    "Hands come up between the boards. They are very cold. They take my wrists gently, as a nurse would, and they pull."
    "The boards are old. I go through them like a letter through a slot."
    scene deepwater
    with flash
    play sound "audio/sfx/impact.ogg"
    "The last thing I hear, in the black, is the voice, still calling my name, patiently, to the next one."
    camera at cam_reset
    call badend("BE04")
    return

label ch1_voice_ignore:
    "I pick up my cup."
    "My hands shake so badly the tea slops onto the counter, onto Ballast, who looks at me with deep contempt and moves two inches to the left."
    vo "Sorin? Love?"
    "I keep my eyes on my tea."
    "The voice calls three more times. The fourth time it says {i}Sorin{/i} a little wrong, the stress on the wrong half, like someone reading a name off a list."
    "The fifth time it doesn't bother with her voice at all."
    vo "{i}Pity.{/i}"
    "And then just the water, lapping at the piles."
    "I don't cry. I'm nineteen and I'm on shift. But I sit there a long time with the cold tea in my hands, and I think: {i}something under the pier knows what she sounded like. Something has heard her. Somewhere, her hour is still being played.{/i}"
    "For twelve years I've been told she was simply gone. Gone is a door. This was a voice through it."
    play music "audio/music/booth_night.ogg" fadein 4.0 volume 0.6

    # ---- Crane at the window ----
    show screen clock("01:52")
    "At eight minutes to two, a gentleman comes to the window to book a ticket."
    show crane offer at sp_center with dissolve
    stop music fadeout 2.0
    "Tall. A grey coat, beautifully cut, darkened at the shoulders by no rain at all. A grey hat, which he lifts. A face like a pleasant clerk's, smooth and patient, with eyes the colour of a ledger's lined paper."
    "I've seen him before. I've seen him from the bottom of a stair, through the eyes of a boy with a pear in his satchel. I've seen him take a wrist like a teacup."
    play sound "audio/sfx/heartbeat.ogg" loop volume 0.5
    cr "Good evening. You keep a fine light here. One sees it from all over the water."
    "My hand is on the bell pull. Three rings. Stay in the booth. Ruth's voice. Tamsin's: {i}run.{/i}"
    "I don't ring. I don't know why I don't. Perhaps because he hasn't done anything yet but be polite, and the night has taught me that politeness is a contract, and you read a contract to the end before you tear it up."
    sor "Where to, sir?"
    cr "Stockade Quay. The 03:00 sailing."
    cr "Not tonight, I'm afraid. On the seventh night. The anniversary."
    "He says {i}anniversary{/i} the way some men say {i}dessert{/i}."
    sor "The advance office opens at nine. Upstairs at the Customs House."
    cr "Ah. I'm not much of a morning man."
    "He smiles at that. Then he leans in, just a little, until his breath ought to fog the glass. It doesn't."
    cr "I'll pay on the night, then. Hold the seat for me, would you, Mr Hale? You strike me as a man who keeps proper time."
    $ clue(11)
    "He knows my name. Of course he does. I sign the tide-ledger every week, and somewhere in this city there are men who'd sell a harbour clerk's name for a lot less than a warm coin."
    "That isn't what makes the back of my neck go cold."
    "What makes it go cold is how he's looking at me. Not as a man looks at a clerk. As a man looks at a clock he's been waiting on for a very long time, when the long hand is almost at the top."
    cr "Thank you. For waiting."
    "He touches his hat."
    stop sound
    hide crane with dissolve
    "He walks back along the boards toward the Lampwick Bridge, and his footsteps make no sound, and the wardens on the stair don't turn their heads as he passes, and on the far side of the Cut, on the drowned steps, the seven figures in the water do not bow to him."
    "They turn, all together, to watch him go. The way you'd watch a dog you didn't trust."
    jump ch1_fight
