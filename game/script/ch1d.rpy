## THE DROWNED HOUR · Chapter 1, part D: the day walk home (between the Office and the shift) and Ruth's statement
## (after the second forecast, before dawn). Foreshadowing only, no numbered clues: the children's game "Gates"
## (someone always shouts a minute early → Pell's 03:11), the Exchange's bond board, warm money on two drowned men
## (the funnel near Pier Nine), Ruth's rule vs Dace's rule.

label ch1_day:
    camera at cam_reset
    scene bg quay_day at bgc
    camera at cam_push(1.05, 18.0)
    with slowfade
    show screen clock("09:40")
    play amb "audio/sfx/amb_water.ogg" fadein 3.0 volume 0.5
    "By day Merrowgate pretends it was never drowned."
    "The Customs Stair lets out onto Stockade Quay among fish-carts and coal lighters and clerks in good boots, and the sun, when there is sun, lies on the water as if it were something you could drink."
    "You have to know where to look. The high-water line runs along every wall in the lower wards at the height of a tall man's hat, a brown stripe no limewash will cover."
    "Above it the city is ordinary. Below it, every door was hung twelve years ago in the same month by the same three carpenters, and you can tell, because they all stick in the same weather."
    "I walk under the stripe the whole way home. Most people in the lower wards do. We learned to stoop before we learned to stop noticing."
    camera at cam_whip(-300, 0.5)
    play sound "audio/sfx/whoosh.ogg"
    "Halfway along the quay, a gang of children is playing Gates."
    "Every child in the lower wards knows Gates. One of them is the Harbourmaster."
    "He stands on a bollard with his arms out like a lock-gate, and the others run up and down the quay, and he counts slowly to twelve, and on twelve he shouts {i}shut!{/i} and brings his arms down."
    "Whoever is on the wrong side of the bollards when the arms come down has to lie flat on the stones and be drowned until the next round."
    "A girl in a docker's jacket is the Harbourmaster this morning. She counts. {i}Nine. Ten. Eleven.{/i}"
    "{i}Shut!{/i}"
    "The runners scream at her. {i}That's not fair! You have to wait for twelve! You always do that!{/i}"
    "Four of them lie down on the wet stones anyway, because that's the rule, and stare up at the gulls with their arms crossed on their chests, very solemn, drowned."
    "The girl on the bollard shrugs. {i}Everybody shouts at eleven,{/i} she says. {i}My nan says that's how it really went.{/i}"
    "I don't stop. You don't stop for Gates. But I think about Pell's watch with its hands at eleven past three, and I find I'm walking faster."
    camera at cam_push(1.1, 10.0)
    "At the head of the quay the Reckoners' Exchange sits on its pilings like a bank that wandered into the sea and decided to stay. Granite steps, a bell tower, brass doors polished by a century of hands that were never once wet."
    "On the wall beside the doors there is a long black board, and on it, in chalk, a clerk on a ladder is writing the morning's prices for hour-bonds, the way the fish market writes up herring."
    "{font=fonts/IBMPlexMono-Regular.ttf}{size=24}{color=#d9b26a}LOWER WARDS · HIGH WATER ISSUE · 12-YR · CALLED{/color}{/size}{/font}"
    "Most of the lines say {i}held{/i}, or {i}traded{/i}, or a figure. One line, near the top, says {i}called{/i}, and the clerk on the ladder has drawn a little box round it, as a schoolboy boxes a sum he's proud of."
    "I don't know what it means. Tamsin would. I make a note to ask her and then, with the particular cowardice of the tired, I make a note not to."
    "A woman in violet stands on the top step of the Exchange reading a ledger, with a clerk holding an umbrella over her although it isn't raining. She looks up as I pass under the stripe on the opposite wall."
    "She doesn't look at me the way people look at a ferry clerk. She looks at me the way Tamsin looks at a column of figures that won't come out."
    "Then she turns a page."

    # ---- his room ----
    scene black with slowfade
    hide screen clock
    play amb "audio/sfx/amb_room.ogg" fadein 3.0
    nvl clear
    nv "I live above a chandler's on Wick Street, in a room exactly as wide as my bed, with a window that looks at a wall."
    nv "The chandler sells rope and lamp oil and the little brass bells the wardens carry. All day, through the floor, I can hear him testing them, one after another, as if he were trying to find the one note that would wake somebody up."
    nv "I take my boots off. I lie down in my coat. I do what I always do, after."
    nvl clear
    nv "I count what's left."
    nv "It's like checking your pockets after a crowd. You start with the big things: your name, the date, which way is home. Then you go through the small ones, one at a time, turning each one over to make sure it's still the right shape."
    nv "My mother's voice saying my name: there. The smell of the booth stove. The seven times table. The colour of Tamsin's scarf. The words to the ferry hymn, all four verses, even the bad one."
    nv "What I had for dinner last night: nothing. Not a blank, exactly. A smooth place, like the patch on a wall where a picture hung for a long time."
    nvl clear
    nv "I lie there and press on the smooth place."
    nv "Somebody gave me that dinner. Somebody sat across from me while I ate it. I can feel the shape of the chair being full."
    nv "If the hour had been mine alone I don't think I'd mind so much. But nothing in this city is ever only yours. Every hour I lose, I lose a piece of somebody else, too, and they don't know. They'll mention it one day: {i}you remember, the night we had the fish{/i}, and I'll smile and say yes."
    nv "That's the real price of the step-in. Not the hour. The lying afterward."
    nvl clear
    play sound "audio/sfx/bell_far.ogg" volume 0.6
    nv "Downstairs the chandler rings a bell, one clean note, and holds it until it dies."
    nv "Somewhere between that note and the next one, I sleep."
    nvl clear
    stop amb fadeout 3.0
    jump ch1_shift

label ch1_statement:
    camera at cam_reset
    scene bg booth at bgc
    show rain_glass
    camera at cam_push(1.04, 16.0)
    with slowfade
    show screen clock("03:41")
    play amb "audio/sfx/amb_rain_harbour.ogg" fadein 2.0 volume 0.7
    play sound "audio/sfx/door.ogg"
    "Ruth Calloway takes statements the way other people take soundings: quickly, without fuss, and with the clear expectation that the bottom is further down than you think."
    show bruth at bust_in_right
    "She hangs her sou'wester on the hook where Dace's used to hang, pours herself a cup from the pot I made and didn't drink, and sits on the stool with her notebook on her knee and her pencil already moving."
    ru "From the top, Mr Hale. Leave out what you think. Give me what you saw."
    "So I give her what I saw. Some of it."
    "A woman fell from the gantry. Three men came for her. She fought them with a whaler's lance. One of them went into the water; the other two walked away up the boards."
    "She went up the iron and away. I rang the bell three times, as you said, and then I took the boathook from its corner by the door and went out."
    "I don't tell her about the voice under the boards. I don't tell her about the thing by Bollard Nine that wears my coat. You can't put that in a notebook. You can't put it in a {i}city{/i}."
    ru "The three men. Marks on the wrists, you said."
    sor "Like a bracelet pulled too tight. And the one who went in didn't drown. He went under and stayed under, but he didn't drown."
    "Her pencil stops. It's the first time I've ever seen it stop."
    ru "I'll tell you something that isn't in the Gazette, and you'll keep it in the booth."
    ru "Two men have died in sight of this pier in six nights. Your courier, and a lighterman off the Stockade on Tuesday. The coroner wrote both of them up as drowned. Neither had a drop of the canal in him. Both had marks on the wrist like you say."
    ru "And both had money in their pockets that was warm when we found them. Warm, Mr Hale, after a night on the stones in December."
    "The rain fills the pause. On the stove, the kettle ticks."
    ru "There's a name on the Office books we don't say on the boards. You'll have heard it tonight, I think, by the look of you."
    sor "Grey coat."
    ru "If you see the grey coat, you don't speak to it. You ring the booth bell three times and you stay in the booth. Three times, Mr Hale, and you stay."
    "She writes something, underlines it twice, and turns the notebook so I can't see the page. Then she looks round the booth: the kettle, the window, the tide-ledger, the drawer where Dace kept his rule."
    ru "Dace Marlowe sat in this booth eleven years and never once wrote me a report."
    sor "He had a rule."
    ru "I know his rule. {i}Don't look at the water.{/i} He taught it to every clerk he ever trained, and he trained a lot of them, because they kept leaving."
    ru "Here's mine. {i}Write it down.{/i} Everything you see out there that you can't explain, you write it in the back of the tide-ledger, with the time, and you leave it in the drawer. I'll read it on my rounds. Nobody else will."
    sor "Even if it sounds mad?"
    ru "Especially if it sounds mad. Mad things are the only ones nobody else writes down."
    "She finishes her tea in one swallow, the way wardens do."
    ru "The Harbourmaster has asked me for two wardens on every stair in the ward this week. In twelve years he has never asked me for anything. He won't say why. He says {i}it's the anniversary{/i}, as if that were a reason and not a date."
    "She stands and takes her hat off the hook. At the door she stops, the way Tamsin stops at windows."
    ru "That boathook is Office property, Mr Hale."
    sor "I'll put it back."
    ru "You'll keep it by your hand until the week's out, and that's an order from the deputy harbourmaster. Lock the door behind me."
    hide bruth with dissolve
    play sound "audio/sfx/door.ogg"
    "I lock the door behind her."
    "Then I take down the tide-ledger and turn it over, and open it from the back, where the pages are clean."
    "I write the time. {i}03:12.{/i} I write {i}Bollard Nine.{/i}"
    "I sit with the pencil over the page for a long time."
    "In the end I write: {i}Six nights.{/i} And I put it in the drawer, on top of Dace's rule, where it fits exactly."
    stop amb fadeout 3.0
    hide screen clock
    jump ch1_dawn
