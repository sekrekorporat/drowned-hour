## THE DROWNED HOUR · Chapter 4 "Low Water" (Night 4, Route A "Undertow"), part A: 03:00 to dusk.
## The pier at 03:00 (Tamsin and Ione, one exchange not about him), the first clean morning in nine (no body; Linus's
## column; the lowest tide of the year), the lamp room of the dead lighthouse where Ione sleeps out the day (her one
## warm memory: clue 20, first planting; the wick rhyme at ione_trust >= 3), and the price of the Market of Last Hours.
## Canon: plot_iterations.md Iteration 6 (Route A), PLAN §3. Nothing here says who hired Ione or whose debt it is.

label ch4_start:
    $ retry_label = None
    $ hunger = max(hunger, 3)
    camera at cam_reset
    scene black
    show screen chapter_card("NIGHT FOUR", "Low Water", "three nights")
    play amb "audio/sfx/amb_rain_harbour.ogg" fadein 3.0 volume 0.35
    pause 3.5
    hide screen chapter_card with slowfade
    stop music fadeout 8.0
    jump ch4_gangway

label ch4_gangway:
    scene bg pier_nine at bgc
    show rain_far
    show ferry_lamps
    camera at cam_slowpush(1.0, 1.04, 14.0)
    with dissolve
    show screen clock("03:01")
    "The {i}Constance{/i} does not go astern at once. Mr Kemp has seen a woman in a good coat standing on the boards with her shoes in her hand, and Mr Kemp has daughters."
    "He leans on the wheel and looks at the sky, which is a thing he does when he wants the world to think he is reading the weather."
    show bione at bust_left with dissolve
    io "We go now, clerk. Before the gala sends its answer."
    sor "What answer?"
    io "You left a party early, with the guest of honour's favourite clock in your pocket. Somebody will send a boy to ask why. I'd rather the boy found an empty pier."
    "She stands at the top of the gangway with one hand on the rope rail. My ticket is punched; the little circle of card is somewhere down between the boards. She still hasn't stepped onto the deck."
    show btamsin tired at bust_right with dissolve
    "Tamsin comes down the boards to the foot of the gangway, my coat to her knees and her shoes hanging from two fingers. She doesn't look at me. She looks up the gangway, at Ione."
    t "You don't sleep at the barge."
    io "No."
    t "You don't sleep at all, then?"
    io "In the day. Somewhere high, with a door that shuts."
    t "Mama leaves the stove in all night. There's a bench by it nobody uses. It isn't high and the door doesn't shut, but it's warm, and nobody asks questions before breakfast."
    "Ione looks at her for a long moment, the way she looks at the water when she can't decide whether it is running."
    io "Warm isn't much use to me."
    t "It's not for you. It's so I know where to bring the soup if you don't come."
    "Something happens to Ione's mouth that is not quite a smile. She takes her hand off the rope and holds it out, palm down, over the gap between the gangway and the boards."
    "Tamsin puts her own hand under it, not touching, a finger's width of cold air between them."
    io "Your hands are as cold as mine."
    t "Mine come back."
    io "Then mind they do."
    "That's all. They take their hands away. I've known Tamsin since we were six and I couldn't tell you what was just agreed, only that I wasn't part of it and it was not about me."
    show btamsin at bust_right
    t "Sorin."
    sor "Tam."
    t "Where are you going? Not the boat. After."
    $ menu_key = "ch4_tell"
    menu:
        "Tell her: the sea-wall, then wherever Ione goes tomorrow night.":
            jump ch4_tell_yes
        "Tell her nothing. Ione's places are Ione's to tell.":
            jump ch4_tell_no

label ch4_tell_yes:
    $ tamsin_bond += 1
    sor "The sea-wall. Then wherever she goes tomorrow night. I don't know where that is yet. When I know, you'll know."
    "Tamsin nods once, the way she nods at a sum that has come out."
    if ch1_choice == "tamsin":
        t "You came and found me once. On the barge stairs, after the gantry, when you could have gone anywhere. I'm only collecting."
        sor "That isn't how debts work."
        t "It's how mine work."
    else:
        t "Good. Then I'll know which water to stand next to."
    "Up the gangway, Ione says nothing. But she moves her hand on the rope a little, to make room."
    jump ch4_crossing

label ch4_tell_no:
    $ ione_trust += 1
    sor "I can't. They aren't my places."
    "Tamsin looks at me, and then at Ione, and does a sum I can see her doing: two numbers, a line under them, and an answer she dislikes and accepts."
    if ch1_choice == "tamsin":
        t "You came and found me once. On the barge stairs. Don't make me come and find you. I'm worse at it than you are."
    else:
        t "Fine. Then come back by the same water you went out on. I'll be on the barge."
    "Ione inclines her head to her, a small exact bow, the kind you give across a counter. Tamsin returns it without thinking, and then looks annoyed that she did."
    jump ch4_crossing

label ch4_crossing:
    show screen clock("03:04")
    show btamsin tired at bust_right
    t "Eat something on the boat."
    hide btamsin with dissolve
    "Ione steps down onto the deck. I follow her."
    play sound "audio/sfx/bell_far.ogg" volume 0.5
    "Mr Kemp rings the bell and takes her astern, and the lamps of Pier Nine go backwards into the rain: the booth window last, warm, with nobody in it, and on the boards a small figure in a long coat, not waving."
    scene bg harbour_night at bgc
    show rain_far
    camera at cam_slowpush(1.0, 1.05, 18.0)
    with slowfade
    play sound "audio/sfx/oars.ogg" volume 0.25
    "The crossing to the Stockade is nine minutes. I have done it a thousand times as a passenger and never once looked at the water, because the water was something under the boat."
    "Tonight I look. The harbour is black and full and very still, and the tide is going out of it, one long slow breath."
    show bione soft at bust_left with dissolve
    io "It'll go further than this tomorrow. Further than it's gone all year."
    sor "How do you know?"
    io "I can feel it pulling at my feet. The dead are mostly water, clerk. We know where it's going."
    sor "How long have you been... feeling it?"
    io "I was twenty-two when the water came. I've been twenty-two since. Long enough to learn the tides, not long enough to like them."
    "At the Stockade steps she goes up ahead of me and doesn't wait. At the top she stops under the last lamp and speaks without turning round."
    io "The old lighthouse on the sea-wall. The one with no lamp. Come at four tomorrow, when the sun's off the stair. Bring nothing that ticks."
    hide bione with dissolve
    "Then she's gone along the wall, and the lamp she was under swings a little, though she didn't touch it."
    "I walk home up Wick Street with the sky going grey over the chandler's roof. I don't remember the stairs. I remember the key in the door, and then I remember nothing until the bells."
    stop amb fadeout 3.0
    jump ch4_barge

## ---------------- morning: the first clean morning in nine ----------------
label ch4_barge:
    scene bg barge_morning at bgc
    camera at cam_push(1.04, 16.0)
    with slowfade
    show screen clock("11:20")
    play amb "audio/sfx/amb_water.ogg" fadein 3.0 volume 0.45
    $ renpy.music.set_volume(1.0, 0.0, "music")  # round 5: undo Night 3 end card swell before the next track
    play music "audio/music/noodle_barge.ogg" fadein 3.0 volume 0.45
    "The {i}Patience{/i} is quiet. The coal-heavers have gone back to their lighters and the long bench is empty, and Abena is scrubbing the counter with the slow strength she uses when she is thinking about something she won't say."
    "Tamsin's stool is at the end of the counter, turned upside down on the boards. That means at work, in Abena's language. Upside down on the counter means sick. Upside down on the floor means don't ask."
    show babena at bust_right with dissolve
    ab "You're late and you look like a drowned dog, and you've got that girl's coat smell on you, the cold one."
    sor "Good morning, Abena."
    ab "Sit. Eat. Talk after."
    play sound "audio/sfx/kettle.ogg" volume 0.6
    "She puts a bowl in front of me. Brown broth, star anise, a soft egg. I eat, because the rule is to eat, and because a man who skips Abena's noodles three times faints on his own booth floor, and I've had that explained to me."
    "The {i}Gazette{/i} is folded under the sugar tin, where she keeps it when she means me to read it and not to know she meant it."
    show gazette_n4 with insert_in
    play sound "audio/sfx/paper.ogg"
    "No headline about the stairs. The front page is the price of coal and a cab horse that went into the Tallow basin and was got out again, alive, by six men and a crane. Page three: shipping. Page four: nothing."
    "I read it twice to be sure. Nobody went down a stair last night. Nobody was found standing in four feet of water with a warm coin in his pocket."
    "The first clean morning in nine."
    "At the bottom of page four, in the box where they put him when the editor wants him small:"
    "{font=fonts/IBMPlexMono-Regular.ttf}{size=24}THE NIGHT DESK · L. FARO{p}No body this morning. Your correspondent walked every stair from the Lampwick to the Tallow at four and found nothing but wardens and rain.{/size}{/font}"
    "{font=fonts/IBMPlexMono-Regular.ttf}{size=24}A habit does not stop on its own. Somebody has decided to wait. Your correspondent would like to know what for.{/size}{/font}"
    hide gazette_n4 with insert_in
    sor "He's right."
    show babena worried at bust_right
    ab "He's always right. That's why the editor keeps him at the bottom of page four. A paper that was right on the front every day would have nobody left to sell to."
    "She stops scrubbing. She folds the cloth into a square and then into a smaller square, which is what she does before she says something she's practised."
    ab "Tamsin was home at five. She didn't sleep. She sat by the stove with her book and did sums, and twice she put the pencil down and looked at her hand, the left one, as if it had been somewhere without her."
    ab "Then she went to the Office with her hair still down. She never goes out with her hair down."
    sor "I'm sorry."
    ab "I didn't ask you to be sorry. I asked you, without asking, whether my daughter is going to come back from this with all her birthdays."
    "There's no answer I can give that she'd believe, so I don't give one. Abena looks at me over the folded cloth for a long time and then, slowly, unfolds it."
    show babena at bust_right
    ab "Eat your egg. You always leave the egg till last, like it's going to run away."
    "I eat the egg. On the shelf behind her, between the soy and the jar of dried shrimp, there is a tide table nailed to the post, the cheap kind the Office prints every December, with Abena's pencil marks all over it."
    ab "You looked at that the way Tamsin looks at it. Don't."
    sor "What's tonight?"
    "She doesn't have to look. She has kept a barge afloat on this water for forty years."
    ab "Tonight is the lowest water of the year. Full moon, wind off the land, and the spring tide going out like a man leaving a debt. The Tallow basin will drain right down to the mud by midnight. You'll see hulls on the bottom that haven't seen air since the High Water."
    ab "My mother wouldn't let us out on low water nights. She said the market comes up when the water goes down."
    sor "What market?"
    ab "There's no market. It's a thing grandmothers say to keep children off the mud."
    "She takes my empty bowl and puts it in the tub, and then she stands with her back to me, both hands flat on the counter."
    show babena worried at bust_right
    ab "And if there were a market, nobody who went to it ever said what they bought."
    hide babena with dissolve
    stop music fadeout 3.0
    jump ch4_lamp

## ---------------- afternoon: the lamp room of the dead lighthouse ----------------
label ch4_lamp:
    scene bg lighthouse_lamp at bgc
    camera at cam_slowpush(1.0, 1.05, 22.0)
    with slowfade
    show screen clock("16:05")
    play amb "audio/sfx/amb_water.ogg" fadein 3.0 volume 0.3
    play music "audio/music/booth_night.ogg" fadein 4.0 volume 0.4
    "The lighthouse on the sea-wall has been dark since before I was born. They built the new light on the breakwater and left this one to the gulls and the tide-wardens' children, who dare each other up the stair and never go higher than the second landing."
    "There are a hundred and six steps. The last twenty are iron, and they ring when you climb them, and I climb them very slowly so as not to wake anything."
    "The lamp room is round and made of glass and weather. In the middle stands the old lens, taller than a man, its prisms dull with salt, and through it the sea and the harbour and the whole of Merrowgate are broken into a hundred small bright copies of themselves."
    "Ione is sitting on the floor on the far side of the lens, where the sun can't reach, with her back against the iron and the lance across her knees."
    show bione hungry at bust_left with dissolve
    $ qa_mark("lamp4")
    "She doesn't look up. She is paler than I've seen her, the grey of paper that has been wet and dried. Her eyes, when she does look up, are the wrong colour: not amber, but amber with the light gone out behind it, as a lamp is when the oil is low."
    io "You came at four."
    sor "You said four."
    io "People don't, usually. They come at five, to show they had a choice."
    "She moves the lance an inch so I can sit. The floor is warm from the day. She isn't."
    sor "You're hungry."
    io "I'm always hungry. Today I'm also counting."
    sor "Counting what?"
    io "The ships. It's what this room is for."
    "She nods at the glass. Out past the breakwater there are four sails, a steam collier with a black smudge over her, and a pilot cutter coming in on the ebb with her mainsail reefed."
    io "Six. Seven with the cutter. There used to be a woman here who could count them in the dark by their lights alone. She'd stand where you're sitting, with a pair of scissors, trimming the wick, and say them over like beads."
    "Her voice has changed. It's lower, and slower, and a long way off."
    io "It's the one warm thing I've got, clerk. Everything else in me is the water and the cold and what I've drunk since."
    io "But I've got this room, in the evening, with the lamp just lit, and a woman's hands trimming the wick, brown hands, with a scar across the back of the left one from a gaff hook."
    io "And her voice, counting. And the oil smell. And the feeling, under all of it, that as long as she keeps the lamp, nobody out there is lost."
    io "I kept this lamp thirty winters. I know every prism by its crack."
    $ clue(20)
    "I hear it and I don't hear it, the way you don't hear a wrong note until the bar after."
    "Ione is twenty-two. She told me so this morning on the {i}Constance{/i}, in the voice she uses for facts: {i}I was twenty-two when the water came, and I've been twenty-two since.{/i}"
    "Twenty-two years old, and thirty winters in this room. The sum doesn't come out. I sit very still with it, the way Tamsin sits with a column that won't balance."
    $ retry_label = None
    $ menu_key = "ch4_hands"
    menu:
        "Say nothing. Let her finish the memory.":
            jump ch4_hands_finish
        "\"Whose hands are they, Ione? They aren't yours.\"":
            jump ch4_hands_ask

label ch4_hands_ask:
    $ ione_trust -= 1
    sor "Whose hands are they? You're twenty-two. They aren't yours."
    show bione at bust_left
    "It's a door closed on someone's fingers. I see it land. She doesn't move, but everything about her that was soft a moment ago goes back behind the lens."
    io "They're the ones I've got."
    sor "Ione—"
    io "You've seen what I live on. Hours, clerk. Other people's. I don't get to choose which ones keep me warm."
    "She stands up in one movement and goes round to the seaward side of the lens, where I can see only the shape of her through the prisms, broken into twenty pale women, none of them looking at me."
    "I've done what I came here not to do. I sit with it."
    jump ch4_dusk

label ch4_hands_finish:
    $ ione_trust += 1
    "I say nothing. I look at the ships, and let her look at them, and after a while she goes on without looking at me, which is a kind of trust."
    io "She sang it to them. The ones out there. As if they could hear her through the glass."
    if ione_trust >= 3:
        $ heard_rhyme = True
        "She says it under her breath, not quite singing, the words fitted to the slow turn a lamp makes when it's working:"
        "{i}One for the bar and two for the quay,{/i}"
        "{i}three for the lighters that come in from sea,{/i}"
        "{i}four for the Cut where the drowned bells ring,{/i}"
        "{i}and the last for the boat that the tide will bring.{/i}"
        "When she's finished she sits very still. She has put something down that she has carried a long way, and she didn't know where else to leave it."
        io "I don't know who taught it to me. I know I'd die for it. I've already died, so it's an easy thing to say."
        sor "It's a good rhyme."
        io "It's a working rhyme. It tells you how many lights to look for. If you count four and there should be five, you go down and ring the bell."
    else:
        "She stops. She was going to say something else, and I watch her decide not to, and fold it away somewhere I can't follow."
        io "That's all there is. A woman and a lamp. It isn't much to live on."
    jump ch4_dusk

## ---------------- dusk: the market and the price of the gate ----------------
label ch4_dusk:
    show screen clock("17:40")
    show bione hungry at bust_left
    "The sun goes down behind the Stockade while we sit there, and the glass goes from gold to copper to the blue of a bruise. Out on the flats the tide has gone so far that the mud shows in long silver ribs, and the gulls walk on it."
    io "Abena told you about the market."
    sor "She said there wasn't one."
    io "Good. She's a sensible woman. Write that down somewhere, in case you meet another."
    "She takes the lance off her knees and leans it against the lens, and starts to wind the line round her forearm in neat flat turns, the way the lightermen do."
    io "Once a year the Tallow basin goes dry. The Sodden come up out of the old wards with what they've kept: last hours, in glass. A fencing-master's last hour."
    io "A girl skating on the river the winter it froze. A pilot bringing a ship in through fog. They sell them by the minute to the ones like me."
    sor "You buy them."
    io "I wear them. You've seen the bite. That's eating. Wearing is different: I break the glass and the hour goes on me like a coat, and for the length of it I know what the dead knew. I can fence. I can skate. I can find a channel in the dark."
    io "And when it's done the hour is gone. Not settled. Not finished. Gone, out of the world, as if the man never had it. And a little of me goes with it, and I don't get to choose which little."
    "She says it plainly, a woman stating a price at a stall."
    sor "Why go, then?"
    io "Because I'm at three, clerk, and going up. Because Crane's people will be on the mud tonight, buying anything with a fight in it before the seventh."
    io "And because there's someone at the last stall I have to see, and she won't come to the surface for me on any other night."
    sor "Who?"
    io "Someone who won't speak to you. Don't take it personally. She doesn't speak to anyone."
    "She finishes winding the line and tucks the end under."
    io "The gate costs. It always costs. The Sodden don't take money."
    sor "What do they take?"
    io "An hour of somebody's. Yours, or mine. Or a warm coin, if you're carrying one, because a warm coin is a door already open, and they'll let you through it for nothing."
    io "But a warm coin has a string on it, and the other end of the string is in a grey glove."
    $ menu_key = "ch4_price"
    menu:
        "\"I'll pay. Take an hour of mine.\"":
            jump ch4_price_mine
        "\"You pay it. I'll owe you.\"":
            jump ch4_price_hers
        "Show her Pim's half-crown. \"There's a door already open.\"" if took_warm_coin:
            jump ch4_price_coin

label ch4_price_mine:
    $ drowned += 1
    $ ch4_price = "mine"
    io "You've paid four already this week."
    sor "Then five is a round number."
    "She looks at me as if I'd said something in a language she used to speak."
    io "Choose the hour, then. Before the gate chooses it for you. A dull one. A Tuesday."
    "I choose a Tuesday. I don't know which Tuesday. That's the point."
    jump ch4_market

label ch4_price_hers:
    $ hunger = min(5, hunger + 1)
    $ ch4_price = "hers"
    io "I'll owe it to myself, then. I'm used to that."
    "She says it lightly. But she puts her hand flat against the cold glass of the lens for a moment, and I see her eyes go one shade paler."
    jump ch4_market

label ch4_price_coin:
    $ crane_knows = True
    $ ch4_price = "coin"
    "I take it out of my waistcoat pocket. The half-crown, warm as a hand, with the sea-wall on its face. I didn't give it back. I don't remember deciding not to."
    show bione at bust_left
    io "Ah."
    "Just that. Then she closes my fingers over it with her cold ones."
    io "Keep it in your fist at the gate. Don't spend it. Show it. And clerk, from the moment you show it, he knows where you are."
    jump ch4_market

default ch4_price = ""
