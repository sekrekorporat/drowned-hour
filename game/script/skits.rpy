## THE DROWNED HOUR · Lost & Found skits for the M1 bad ends.
## Wren (a lucid echo, 15 forever, in a lock-keeper's jacket three sizes too big) and Ballast the cat.
## Clue 17: "You can't save him by dying next to him." (BE01) / "There's always a next." (BE01, BE02).

define bal = Character("BALLAST", who_color="#1a1406")

## alpha/xoffset set here: the skit replaces bust_in_right before its fade-in has run, and Ren'Py carries the old
## transform's state (alpha 0, xoffset 40) into this one, which left Wren invisible in every skit (QA shot, round 3).
transform wren_bounce:
    xanchor 0.5 yanchor 1.0 xpos 0.78 ypos 572 alpha 1.0 xoffset 0
    easeout 0.12 yoffset -26
    easein 0.14 yoffset 0

label skit_BE01:
    show bwren at wren_bounce
    w "Ding ding! Welcome to Lost and Found, where the dead come to fill out paperwork!"
    sor "Why am I behind the counter— no. Why am I {i}on{/i} the counter?"
    w "Because you're property now, Mister Clerk. Item zero-zero-zero-one: one night clerk, slightly used, found sitting upright. Ballast, stamp him."
    play sound "audio/sfx/drawer.ogg"
    bal "Mrrp."
    sor "The cat has a rubber stamp."
    w "The cat has {i}seniority.{/i} Now. Do you know why you're here?"
    sor "I wanted to see who killed him."
    $ qa_mark("skit")
    w "You wanted to be a hero in somebody else's last minute! Very brave. Very drowned."
    w "Here's the rule, and I'm only saying it once, because ink is expensive: an echo is a {i}recording{/i}. When the recording ends, everything inside it ends too. Tourists included."
    sor "So I just leave him there?"
    $ renpy.music.set_volume(0.0, 0.3, channel="music")
    w "{cps=22}He's already there, Sorin. He's been there every night for six nights.{/cps}"
    w "{cps=22}You can't save him by dying next to him.{/cps}"
    $ clue(17)
    $ renpy.music.set_volume(1.0, 0.1, channel="music")
    show bwren delight at wren_bounce
    w "Ballast!"
    play sound "audio/sfx/drawer.ogg"
    w "Your claim ticket! Don't lose it. If you do, you'll have to die again for a replacement."
    sor "There'll be more of these?"
    w "Mister Clerk. There's always a next."
    return

label skit_BE02:
    show bwren at wren_bounce
    w "Ding ding! Oh, it's you again. Or for the first time. It's very hard to tell with you, you know. You've got that kind of face."
    sor "I took the coin."
    w "You took the coin! You took a warm coin from a cold hand, on a pier, after midnight, from a boy whose feet don't make any noise."
    w "In this city, Mister Clerk, we call that {i}a contract{/i}."
    sor "It was a tip."
    w "Nobody tips the night clerk. Ask Ballast. Ballast has worked here eleven years and nobody has tipped him once."
    bal "Mrrrp."
    w "Exactly."
    $ qa_mark("skit")
    w "Here's the thing about warm money. It's warm because it's still somebody's. They've only lent it to you. And what they charge in interest is {i}you{/i}, a little at a time, until one night a nice man says {i}come down to the water{/i} and your feet say yes before you do."
    sor "Who's the nice man?"
    w "Ooh, no, that's a later chapter. I'm not allowed to do later chapters. I get told off."
    sor "By whom?"
    w "By {i}later{/i}."
    show bwren delight at wren_bounce
    w "Ballast! Stamp!"
    play sound "audio/sfx/drawer.ogg"
    w "Give it back next time, Mister Clerk. One finger, the way he gave it. There's always a next."
    $ clue(17)
    return

label skit_BE03:
    show bwren at wren_bounce
    w "Ding ding! Item zero-zero-zero-three: one night clerk, very brave, completely unarmed. Contents: one heroic impulse, slightly perforated."
    sor "I was trying to help her."
    w "You were! It was lovely! It was the most romantic thing anyone's done on Pier Nine since the ferryman's wedding in '09, when the bride fell in."
    w "And then a man with a pen-knife put a full stop in you."
    sor "There wasn't time to get the hook."
    w "There's {i}always{/i} time to get the hook. It's by the door. It's been by the door for a year. Do you know why it's by the door?"
    sor "For fending off."
    $ qa_mark("skit")
    w "For {i}this{/i}. Somebody put it there for exactly this. Somebody who knew that one night you'd run out of that box without thinking, and wanted you to have something in your hands when you did."
    sor "Dace?"
    w "{i}Somebody.{/i}"
    "She says it like a door she's holding shut with her foot."
    show bwren delight at wren_bounce
    w "Anyway! The rule. Never step between them empty-handed. Not between the Tallied and their sum, not between the lady with the spear and her dinner."
    w "Ballast, stamp him. Gently. He's had a night."
    play sound "audio/sfx/drawer.ogg"
    bal "Mrp."
    return

label skit_BE04:
    show bwren at wren_bounce
    w "Ding— oh."
    "She stops. The toy piano stops with her, mid-bar."
    w "Oh, Mister Clerk. That one wasn't fair, was it."
    sor "It was her voice."
    w "I know."
    w "That's what they do, the ones who've worn an echo. They keep bits. A laugh. A way of walking. A voice calling somebody in from the street." 
    w "And they use it like a key, on whoever it fits."
    sor "Then she's somewhere. Her echo. Somebody heard it."
    $ qa_mark("skit")
    "Wren looks at me for a long moment. She has a lock-keeper's jacket three sizes too big for her, and the sleeves are rolled six times, and she suddenly looks fifteen and very tired of being fifteen."
    w "Here's the rule. Echoes repeat. They're the past. The past doesn't know you're listening, so the past never, ever says your name."
    w "If something in the dark says your name, it isn't the past. It's something that's hungry {i}now{/i}."
    w "Don't answer."
    "The toy piano starts up again, too loud, too fast."
    show bwren delight at wren_bounce
    w "Ballast! Stamp, please! A big one!"
    play sound "audio/sfx/drawer.ogg"
    bal "{i}Mrrrrp.{/i}"
    w "Keep your eyes on your tea, Mister Clerk. Just for that one minute. Then you can look at anything you like."
    return

## ---------------- Night 2 bad ends (round 3) ----------------

label skit_BE05:
    show bwren at wren_bounce
    w "Ding ding! Item zero-zero-zero-five: one night clerk, found floating, face down, halfway to the sea wall. Contents: one cup of tea, undrunk. A tragedy in two parts."
    sor "He pointed at the seat. He wanted me in the boat."
    w "He wanted you to {i}let him go past.{/i} Everybody's boat looks like it has a seat in it, Mister Clerk, if you stare at it long enough."
    sor "He had a pencil behind his ear. Chewed. I know somebody who chewed his pencils like that."
    "Wren's toy piano stops. She looks at the drawer under the counter, the one with the rules pinned inside it, and doesn't say anything for a while."
    $ qa_mark("skit")
    w "Lots of people chew pencils."
    w "Here's the rule, and it was in your drawer the whole time, in very nice handwriting: after two, keep your eyes on your tea. What rows past at two o'clock isn't rowing {i}for{/i} you. It's rowing for itself, every night, and it's got a long way to go."
    w "Whoever wrote that rule wrote it for you, you know. Specially. People don't pin rules in drawers for strangers."
    show bwren delight at wren_bounce
    w "Ballast, stamp him! Wet ink, wet clerk, it's all the same to you."
    play sound "audio/sfx/drawer.ogg"
    bal "Mrrp."
    return

label skit_BE06:
    show bwren at wren_bounce
    w "Ding ding! Item zero-zero-zero-six: one night clerk, emptied, very politely. Contents: nothing at all from the night of the second. Not even the tea."
    sor "It was a valid ticket. The regulations say—"
    w "The regulations were written by the living, for the living, about people who make noise when they walk on a deck."
    sor "I punched hers. Ione's. That was fine."
    w "That was {i}you deciding.{/i} You looked at her and you decided she could come into your boat. It's the same as opening your front door. That's all a punch is. That's all it's ever been."
    $ qa_mark("skit")
    w "Here's the rule: a punched ticket is an invitation. Punch only for the ones you'd let into your house."
    w "On a pier, he has to be careful. On a vessel, with a ticket, he's a passenger. And there's nothing in this city that can put a paying passenger off a boat, Mister Clerk. Not a lance. Not a lady. Not you."
    "She leans on the counter, the jacket sleeves sliding down over her hands."
    w "He said thank you, didn't he. He always says thank you."
    show bwren delight at wren_bounce
    w "Ballast! Stamp! And then wash your paw, he touched it."
    play sound "audio/sfx/drawer.ogg"
    bal "Mrp."
    return

label skit_BE07:
    show bwren at wren_bounce
    w "Ding— no. No ding for this one."
    "The toy piano doesn't play. Ballast gets up from the counter and goes and sits in the corner, facing the wall."
    sor "I wanted her to know. She's the only one who could—"
    w "She {i}could{/i}. That's the trouble with reckoners, Mister Clerk. Tell a reckoner a sum that doesn't balance, and she'll balance it. She can't not. It's what she is."
    sor "She paid for it."
    w "She paid with what she had left. And she didn't have much left. Did you see her hair? Did you feel her hands? That girl's been paying for something for years, a little bit every night, and you handed her a bill she couldn't afford."
    $ qa_mark("skit")
    w "Here's the rule: rash reckoning kills. Never hand a reckoner a sum she can't afford. Wait till she's strong enough to carry it, and till she's not carrying it alone."
    "Wren looks at the claim ticket in her hand for a long time before she gives it to me."
    w "She'd forgive you, you know. That's the worst bit. Go back and be slower."
    show bwren delight at wren_bounce
    w "Ballast. Gently."
    play sound "audio/sfx/drawer.ogg"
    bal "{i}Mrp.{/i}"
    return

## ---------------- Night 3 (round 4) ----------------
label skit_BE08:
    show bwren sad at wren_bounce
    w "Name?"
    sor "..."
    w "That's what I thought. Sit down. No, the other chair; that one's for people who remember which chair is theirs."
    "Ballast climbs onto my knee and stares into my face, very close, the way a cat checks whether a fish is fresh."
    w "Every time you step into somebody's last hour, Mister Clerk, you pay for the door. One hour of yours, every time. You knew that. You did it five times anyway."
    sor "There was a current. It wanted to show me."
    w "Currents always want to show you. That's how they get you to the sea."
    $ qa_mark("skit")
    w "Here's the rule: step-ins cost memory. Count your hours like coppers, and when you get to the bottom of the jar, stop."
    show bwren at wren_bounce
    w "And here's a thing for free, because you won't remember it anyway. Some of those smooth places in you were there before your first step-in. Older ones. Somebody else's hand did those."
    "She puts the claim ticket in my top pocket and pats it flat."
    w "Write your name on it. In pencil. You'll want to check later."
    bal "{i}Mrp.{/i}"
    return

label skit_BE09:
    show bwren at wren_bounce
    w "Oh, you told {i}Pell?{/i}"
    sor "He asked. He's the Harbourmaster. He signs my wages."
    w "He signs everybody's wages. That's what makes him so frightening. He loves this city the way a man loves a pocket watch: enough to lock it in a drawer so it never gets scratched."
    "Wren takes a key out of her apron, a brass one, old, and turns it over in her fingers as if it were warm."
    w "He's got a room at the top of the Clock Tower. One chair. One window. One lock, on the outside. He built it twelve years ago for somebody he couldn't save, and he's been waiting ever since for somebody he could."
    sor "He said he wanted to keep me safe."
    w "He does! That's the problem! Safe is a cage with good tea."
    $ qa_mark("skit")
    w "Here's the rule: Pell will cage you. Don't hand him a reason. Whatever you know about the people on your pier, you keep it on your pier."
    show bwren delight at wren_bounce
    w "Also, never eat his pie. It's Ruth's. Ruth can't bake."
    play sound "audio/sfx/drawer.ogg"
    bal "{i}Mrp.{/i}"
    return

label skit_BE10:
    show bwren delight at wren_bounce
    w "Ding ding ding! Mister Clerk has died of {i}not having his dinner.{/i}"
    sor "I fainted."
    w "You fainted at two in the morning on a pier with a funnel at the end of it. In this city that's the same thing, only slower."
    "Ballast walks across the counter and puts one paw, very deliberately, on the empty noodle pail."
    show bwren at wren_bounce
    w "Do you know why Abena's noodles cost what they cost? A bowl a day, every day, for as long as you live. She told you. She charges exactly for futures. It's the only reckoning in Merrowgate that comes out in your favour, and you sent it back three times."
    sor "I wasn't hungry."
    w "Nobody's hungry the week they're going to die, Mister Clerk. That's how you can tell."
    $ qa_mark("skit")
    w "Here's the rule: eat. When somebody who loves you puts a bowl in front of you, that's the whole rule. Eat it."
    "She hands me the claim ticket. It has a broth stain on one corner, as if somebody had used it as a coaster."
    w "Ballast stamped it."
    bal "{i}Mrp.{/i}"
    return

label skit_BE11:
    show bwren at wren_bounce
    w "Let me see your hand."
    "I hold it out. There's ink on the side of my finger, black, the steel-nib kind. It won't come off. Wren licks her thumb and rubs at it and it still won't come off."
    w "You signed a book at a party."
    sor "It was a guest book."
    w "It was a guest book with six lines of small print under the fold. Everything in that building has six lines of small print under the fold. The {i}oysters{/i} have small print."
    "Ballast sniffs my finger and sneezes."
    w "A signature is yes, Mister Clerk. It doesn't matter if you read it. It doesn't matter if you meant it. In Merrowgate your name in ink is your hand on the thing, and the Exchange keeps the hand."
    $ qa_mark("skit")
    w "Here's the rule: a signature is consent. Never put your name in ink on anything the Exchange hands you. Pencil, if you must. A smudge, if you're clever."
    show bwren delight at wren_bounce
    w "Or wet hands. Wet hands are very good. I've had wet hands for twelve years and nobody's made me sign anything."
    play sound "audio/sfx/drawer.ogg"
    bal "{i}Mrp.{/i}"
    return

label skit_BE12:
    show bwren sad at wren_bounce
    w "Sit down. No, on the crate. The chair's for customers who are still all there."
    "I sit on the crate. Ballast climbs into my lap, turns round twice and settles, heavy and warm, like a sandbag that has opinions."
    w "She asked you. Did you hear that part? She asked. Hungry ones don't ask, Mister Clerk. Hungry ones say {i}please{/i} once, very nicely, and then they stop saying anything."
    sor "She said she'd hold till dawn."
    w "She said that to be polite. Unclocked are always polite right up to the last minute. It's how you can tell it's the last minute."
    show bwren at wren_bounce
    w "I'll tell you a thing nobody tells clerks. Wearing echoes isn't greed. It's the only thing that's kept her out of the water this long. Every hour she wears is an hour she didn't have to take off somebody living."
    w "So when there's no hour on a shelf and no glass in her hand, there's only you. And you said no."
    $ qa_mark("skit")
    w "Here's the rule: a starving Unclocked doesn't choose. Feed her before she reaches five, or don't be there when she does."
    "Ballast yawns, enormously, and shows me every one of his teeth, and none of them is a good tooth."
    w "He's not hungry. He's showing you what the inside of a yawn looks like, so you'll know it next time."
    show bwren delight at wren_bounce
    w "Now give me back my crate. You're sitting on the thing I keep the spare buttons in, and they're all from drowned coats, and they don't like being sat on."
    play sound "audio/sfx/drawer.ogg"
    bal "{i}Mrp.{/i}"
    return

label skit_BE14:
    show bwren at wren_bounce
    w "Do you know who I am?"
    sor "Wren."
    w "Good. Do you know who you are?"
    sor "Sorin Hale. Night clerk. Pier Nine."
    w "Good. Now you're doing better than she is."
    "She takes a coat down from a peg on the wall. A good one, grey, with a dry patch on the shoulder where a lance would rest. She holds it up against herself and it reaches the floor."
    w "This came in this morning. Nobody's in it. It was handed in by a pilot, a skater and a man in a topmast, all talking at once, and none of them could say whose it was."
    show bwren sad at wren_bounce
    w "That's what wearing does. One hour is a coat. Two is a coat over a coat. Three, and there's nobody underneath any more to take them off."
    $ qa_mark("skit")
    w "Here's the rule: wearing burns the self. Three hours worn in one night, and nobody comes back."
    w "And here's a thing for nothing: the lighthouse she keeps going on about, the one with the lamp and the hands and the counting? That isn't hers either. It's the old lock-keeper's. She's been wearing it so long she thinks it fits."
    sor "Then what's hers?"
    w "That's the question, isn't it? Ask her before she spends it."
    show bwren delight at wren_bounce
    w "I'm keeping the coat. It's got very good pockets. Ballast has already been in one of them and found a fish bone and an opinion."
    play sound "audio/sfx/drawer.ogg"
    bal "{i}Mrp.{/i}"
    return
