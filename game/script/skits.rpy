## THE DROWNED HOUR · Lost & Found skits for the M1 bad ends.
## Wren (a lucid echo, 15 forever, in a lock-keeper's jacket three sizes too big) and Ballast the cat.
## Clue 17: "You can't save him by dying next to him." (BE01) / "There's always a next." (BE01, BE02).

define bal = Character("BALLAST", who_color="#1a1406")

transform wren_bounce:
    xalign 0.82 yalign 1.0
    easeout 0.12 yoffset -26
    easein 0.14 yoffset 0

label skit_BE01:
    show wren deadpan at wren_bounce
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
    show wren delight at wren_bounce
    w "Ballast!"
    play sound "audio/sfx/drawer.ogg"
    w "Your claim ticket! Don't lose it. If you do, you'll have to die again for a replacement."
    sor "There'll be more of these?"
    w "Mister Clerk. There's always a next."
    return

label skit_BE02:
    show wren deadpan at wren_bounce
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
    show wren delight at wren_bounce
    w "Ballast! Stamp!"
    play sound "audio/sfx/drawer.ogg"
    w "Give it back next time, Mister Clerk. One finger, the way he gave it. There's always a next."
    $ clue(17)
    return

label skit_BE03:
    show wren deadpan at wren_bounce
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
    show wren delight at wren_bounce
    w "Anyway! The rule. Never step between them empty-handed. Not between the Tallied and their sum, not between the lady with the spear and her dinner."
    w "Ballast, stamp him. Gently. He's had a night."
    play sound "audio/sfx/drawer.ogg"
    bal "Mrp."
    return

label skit_BE04:
    show wren deadpan at wren_bounce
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
    show wren delight at wren_bounce
    w "Ballast! Stamp, please! A big one!"
    play sound "audio/sfx/drawer.ogg"
    bal "{i}Mrrrrp.{/i}"
    w "Keep your eyes on your tea, Mister Clerk. Just for that one minute. Then you can look at anything you like."
    return
