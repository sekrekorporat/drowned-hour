## THE DROWNED HOUR · Chapter 1 "Warm Coins" (Night 1), part A: morning.
## Clues: 2 loop-twos, 3 cuff (again), 4 blank places, 8 grey strand / cold hands, 10 Gazette map,
## 12 Pell's watch 03:11, 13 portrait with lock key, 16 mother never found (again), 19 tidewarden bells.

label ch1:
    $ retry_label = None
    camera at cam_reset
    scene black
    show screen chapter_card("CHAPTER ONE · NIGHT ONE", "Warm Coins", "six nights to the anniversary")
    pause 3.2
    hide screen chapter_card with dissolve

    scene bg barge_morning at bgc
    camera at cam_push(1.05, 18.0)
    with slowfade
    play music "audio/music/noodle_barge.ogg" fadein 2.5
    play amb "audio/sfx/amb_water.ogg" fadein 2.0 volume 0.6
    window show

    "Breakfast in the lower wards is served at the hour other people call the end of the night."
    "Abena Oduya's noodle barge is moored under the Lampwick Bridge with its stove lit and its shutters propped open, and by six it smells of ginger and charcoal and the particular hopeful steam of a pot that has been going since before the rain began."
    "The barge is called the {i}Patience{/i}. Everyone calls it the barge. The menu is chalked on a slate by the gangplank and has not changed in twelve years except for the prices, which change every morning according to a system Abena says is very scientific."
    "Today a bowl of pork-bone broth costs {i}one copper, or a true story.{/i}"
    show abena at sp_right with dissolve
    ab "You look like a drowned man who has been told off for it."
    "I sit down on the crate that has been my crate since I was fourteen."
    sor "Good morning, Mrs Oduya."
    ab "It's a morning. I'll allow it's yours. True story or copper?"
    "The true story would be: {i}last night I watched myself die at twelve minutes past three, and the date on my wrist was a week from now.{/i}"
    "I put a copper on the counter."
    ab "Cowardice. Noted."
    "She ladles. She has arms like mooring ropes and a laugh you can hear from the Sluice Bridge, and she has fed me more often than anyone alive. The blank places in me are many and smooth, but she isn't in any of them. I've checked."
    $ clue(4)
    hide abena with dissolve

    show btamsin at bust_in_left
    t "He paid in coin? Mama, check his temperature."
    "Tamsin Oduya drops down on the crate beside mine with a stack of ledgers under one arm and a brass slide rule behind her ear."
    "She is eighteen, an apprentice reckoner at the Harbourmaster's Office, and the cleverest person on any boat in Merrowgate, which she would tell you herself if you let her, and which would be annoying if it weren't true."
    "Her hair is up in a crown of braids with an office pencil skewered through it. There is a thread of grey in the braid over her left ear, fine as fishing line, that I don't remember being there in the summer."
    $ clue(8)
    t "You've got the face."
    sor "I have a face."
    t "You've got {i}the{/i} face. The one where you've seen something on the water and you're going to pretend you haven't for three days, and then you'll tell me all at once on a Thursday."
    sor "It's Sunday."
    t "So I've got until Thursday. Good. I've got a sum due Wednesday."
    $ qa_mark("dialogue")
    "She takes my receipt from the counter (I sign for breakfast on the days I'm short, which is most days) and squints at it."
    play sound "audio/sfx/paper.ogg"
    t "You write your twos like a little boat at anchor. Look at that. Who taught you to do that?"
    sor "Dace. They're on the drawer in the booth, the rules. I've stared at them so long I picked it up."
    t "Dace wrote twos like a heron with a broken neck. I've seen the shift book."
    t "{i}You{/i} write them like that. You always have."
    "I look at the loop at the foot of the 2."
    "I don't remember always having. That isn't the same as not having. It's just another smooth place."
    $ clue(2)
    sor "Then I must have taught myself."
    t "Clever of you."
    "She hands it back. Her fingers brush mine. They're cold, cold the way the river is in March, though she has been sitting by the stove."
    $ clue(8)
    sor "Your hands are freezing."
    t "My hands are reckoner's hands. Every sum balances, and the balance comes out of somewhere." 
    t "Today it came out of my fingers. Tomorrow, my temper. Eat your broth."
    "She says it the way she says everything about her work: lightly, so you won't ask the follow-up question."
    "I eat my broth."

    # ---- the Gazette ----
    play sound "audio/sfx/paper.ogg"
    "A boy goes along the quay shouting the {i}Lampwick Gazette{/i}, and Abena buys one for the barge, because she says a kitchen without a newspaper is a kitchen without a fire."
    show abena ladle at sp_right with dissolve
    ab "Another one on the stairs."
    "She lays it on the counter between our bowls."
    "{font=fonts/IBMPlexMono-Regular.ttf}{size=24}SECOND DROWNING IN SIX NIGHTS{p}Body of a lighterman recovered from the Stockade steps. Police say misadventure. Our Night Correspondent asks: whose misadventure?{/size}{/font}"
    "Under the headline someone has printed a little map of the lower wards: the canals in black ink, the stairs as tiny ladders, and two crosses in pencil, as if the compositor had added them at the last minute."
    "The landing below the Lampwick Bridge, where a courier with eleven letters ran out of boat."
    "The Stockade steps, where a lighterman who liked eels went in on Tuesday and came out on Wednesday, still holding his cap."
    "I've walked these canals every night for a year. I don't need the dotted line the Night Correspondent has drawn through the two crosses and on down the Cut, past Cooper's and Tallow, but he's drawn it anyway, a neat curve like a hand closing."
    "It ends at a square with a little anchor in it."
    "{i}Pier Nine{/i}."
    $ clue(10)
    t "That's you."
    sor "That's the ferry company."
    t "That's {i}you{/i}, Sorin. You're the ferry company from eleven to six."
    ab "It's that Faro boy. He'd print a map of my stockpot if he thought it was moving."
    ab "Police say the poor souls slipped. In the rain. Two in six nights." 
    ab "I've lived on this water forty years. Nobody slips on the Stockade steps. They've got a rail."
    "Tamsin isn't looking at the map. She is looking at the anchor, very hard, as if it were a sum that wouldn't come out."
    t "It's the anniversary on Saturday."
    "She says it to her bowl."
    "Twelve years. The bells will ring once at 03:12 and the whole city will stand still for the minute the water stopped. Abena will close the barge and go up to the memorial with flowers for Kofi, Tamsin's brother, who was fourteen."
    "And my mother, who went out to help with the gates and was never found, will get no flowers, because nobody knows where to put them."
    $ clue(16)
    "That's what the High Water was. It wasn't the dead. Merrowgate knows how to bury its dead. It was the ones who were simply {i}gone{/i}, the ones the water kept."
    hide abena with dissolve
    t "Are you coming to the Office? Pell wants the tide-ledger signed for the week, and Ruth wants your manifest, and I want somebody to carry these."
    "She drops the ledgers into my lap."
    sor "Those are three different wants."
    t "Reckoner. I balance them."
    stop music fadeout 3.0

    # ---- Harbourmaster's Office ----
    scene black with dissolve
    play sound "audio/sfx/door.ogg"
    scene bg office at bgc
    camera at cam_push(1.05, 16.0)
    with slowfade
    stop amb fadeout 2.0
    play music "audio/music/booth_night.ogg" fadein 3.0 volume 0.5
    "The Harbourmaster's Office stands at the top of the Customs Stair, on the last ground the High Water never reached."
    "Everything in it is brass, or green, or both. Brass tide-gauges on the walls, their needles trembling. Green ledgers in green cases."
    "A brass orrery of the moon and the tides, which nobody is allowed to touch and which Tamsin touches every morning on her way past, for luck."
    "There are bells, too: a row of small brass hand-bells on a rack by the door, each one tagged with a ward. The tidewardens carry them on their rounds. Tamsin says the bells are tuned, and that the tuning matters. She has never told me what for."
    $ clue(19)
    show ruth write at sp_right with dissolve
    ru "Hale. Manifest."
    "Deputy Harbourmaster Ruth Calloway holds out a hand without looking up from her desk. She is a broad, grey-eyed woman in a tidewarden's oilskin who has never in my hearing said a sentence longer than it needed to be."
    "I give her the manifest. She reads it the way other people read letters from home."
    ru "Two sailings after midnight. Light."
    sor "It rained."
    ru "It always rains. That's not why."
    "She taps the {i}Gazette{/i} folded on her blotter: the map, the crosses, the curve."
    ru "From tonight it's two wardens to a stair, not one, from midnight till the light. Bells."
    ru "If you see anything on the water, Hale, you ring the booth bell three times and you stay in the booth."
    sor "What would I see?"
    "She looks up at me then, properly, for perhaps a whole second."
    ru "If I knew, I'd have told you what to look for."
    hide ruth with dissolve

    show pell at sp_center with dissolve
    p "Mr Hale. Come in, come in. Miss Oduya has been bullying you again."
    "Harbourmaster Augustin Pell is fifty-four years old. I know that because the {i}Gazette{/i} printed his birthday last spring, under a picture of him cutting a ribbon on the new sea-wall."
    "He looks seventy. He looks like a man who has been left out in the weather for a long time and has chosen not to mind."
    "His hair is white, his coat is the same green as the ledgers, and the hand he offers me is warm and dry and steady as a gauge."
    "He saved the city. Everyone knows that. On the night of the High Water he worked the great reckoning that held the tide for one hour while the sea-walls closed, and forty thousand people lived who should have drowned."
    "The memorial says so, in brass."
    p "You're pale. Night work, or something on the water?"
    "Pell knows I see echoes. He's the only one at the Office who does, apart from Tamsin. He was the one who found me the job at Pier Nine, a year ago, when I came back from my last apprenticeship with no references and a gap in my memory the size of a season."
    "I think about telling him about the forecast. I think about the woman with the lance, and the word {i}finally{/i}."
    "Instead I tell him about the courier."
    sor "The courier on the Lampwick landing, the one in the {i}Gazette{/i}. His echo started six nights ago. He looked at me, sir. Straight at the booth."
    "Pell's face doesn't change, but something behind it sits down very carefully."
    p "Did he."
    p "Echoes don't look at anyone, Mr Hale. They are records. The last hour, written on the water, read aloud each night until the ink fades." 
    p "If one seemed to look at you, it was because, in life, he was looking at the place where you sit."
    "That's what I'd worked out myself, inside the echo, with the courier's lungs. It still makes my skin crawl to hear it in Pell's calm voice."
    sor "He was looking at the light. The booth was the last light on the canal."
    p "Then you have done him a kindness by being there. Most nights, that is all this city asks of us: to be the light somebody runs toward."
    play sound "audio/sfx/kettle.ogg"
    "He takes out his pocket watch to check the time against the tide-clock on the wall. It's an old silver hunter with the lid worn smooth by his thumb."
    show cut_watch at cutin(0.4, 1)
    "The hands aren't moving."
    "They stand at {b}eleven minutes past three{/b}. Not twelve. Eleven. I'd have thought a man who saved the city at 03:12 would at least stop his watch at the right minute."
    $ clue(12)
    "Pell sees me looking. He closes the lid gently."
    p "It keeps the only time I need, Mr Hale."
    "Behind his desk there is a small portrait in a brass frame, the only thing in the room that isn't a gauge or a ledger. A girl of about fifteen in a lock-keeper's jacket three sizes too big for her, grinning, holding up a brass key as long as her forearm as if she'd won it at a fair."
    $ clue(13)
    "I've never asked who she is. In this city you don't ask about portraits on desks. Half of them are of people the water kept."
    p "Sign the tide-ledger, if you would. And Mr Hale."
    p "It is a restless week. The anniversary stirs the water. Keep to your booth. Keep the kettle on." 
    p "Whatever runs toward your light, let it run. You needn't run back."
    "It is the same advice as Dace's drawer, in better handwriting."
    "I sign the ledger. My twos ride at anchor at the foot of the page."
    hide pell with dissolve
    show tamsin arms at sp_left with dissolve
    t "Well?"
    sor "He told me to keep the kettle on."
    t "He tells everyone that. He told the {i}sea-wall committee{/i} that." 
    t "Go home, Sorin. Sleep. I'll bring noodles to the booth tonight, after one, when Mama's done the late rush."
    sor "You don't have to."
    t "I know I don't. That's what makes it a gift and not a debt."
    "She says it lightly. Everything she says, she says lightly. But she stands at the window after I go, and when I look back from the bottom of the Customs Stair she's still there, a small figure behind the brass and the green, looking down the water toward Pier Nine."
    stop music fadeout 3.0
    jump ch1_day
