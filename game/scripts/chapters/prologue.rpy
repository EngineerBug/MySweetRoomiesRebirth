define pG = Character("???", window_background="gui/textboxP.png", what_prefix="\"", what_suffix="\"") #Prologue girl (before their names are known)
define i = Character("I", window_background="gui/textbox.png", what_prefix="\"", what_suffix="\"")
define it = Character("I", window_background="gui/textbox.png", what_prefix="(", what_suffix=")") # I's thoughts

label prologue:
    $ sceneSet("bg prologue_1")
    play music maintheme
    none "\"Welcome to your new life living in a girls only share-house!!!\""
    none "Our hero has lost his home and has been taken in by a girls only share-house."
    none "What kind of girls will he be able to meet there...?"

    $ sceneSet("bg prologue_2")
    none "His new life, being surrounded by 6 beautiful women, is about to begin!"
    none "Living with the beautiful girls together, interesting things may happen..."

    $ sceneSet("bg prologue_3")
    none "As they gradually come to accept him, boundaries will start to disappear..."
    none "Will he be able to find true love?"

    $ sceneSet("bg prologue_title_1")
    none "This is the story of young love set inside a dream-like share-house."
    none "Won't you come along for the ride?"

    $ sceneSet("bg black")
    none "..."

    $ sceneSet("bg prologue_title_2")
    none "My Sweet Roomies!"

    stop music
    $ sceneSet("bg black")
    none "..."

    $ sceneSet("bg school_cafeteria_morning")
    none "One bright spring day..."

    play music aoi1
    none "I'm inside a college cafeteria. Everything is calm, until..."
    show none
    pG "A truck smashed into your room!?"
    i "N-not so loud!"
    pG "Are you for real?"
    none "The girl with the loud mouth is Aoi Mizusawa."
    none "She's an upperclassman and one of my best friends."
    aoi "You, you're okay, right?"
    hide none
    i "I'm okay, but..."
    show none
    aoi "Yeesh... Your story's like straight out of a manga or something."
    i "You said it..."
    hide none
    it "Hm...?"
    none "Suddenly, two other girls appear in front of me."

    play music aki1
    show Aki at AKI_CENTER
    pG "..."
    hide Aki
    show Ren at REN_CENTER
    pG "... ..."
    hide Ren
    it "Those two... Everybody at this school knows who those two are...!"
    show Aki at AKI_CENTER
    aki "Aoi... What are you up to? Who's the guy?"
    none "That girl's no other than Aki Momohara."
    none "She's so cute! There isn't a single guy in the school who doesn't know her name."
    hide Aki
    show Ren at REN_CENTER
    ren "Yeah... Who's this?"
    none "And that would be Ren Kiryu. She has curves that won't quit and a brain to boot."
    none "She's beyond the reach of any normal guy."
    hide Ren
    
    play music aoi1
    show none
    aoi "Hm? Something wrong?"
    i "Huh? Oh, no... It's nothing."
    none "I take my eyes off the other girls and continue my story."
    hide none
    i "Ahh... Where am I going to live now...?"
    none "Then..."
    show none
    aoi "..."
    i "...Hm?"
    none "Aoi just stares at my face for a few moments."
    aoi "Hmm... I bet you'd be okay there!"
    aoi "Leave it to me! I know just the place! I'll introduce you!"
    i "What do you mean by that?"
    hide none
    
    $ sceneSet("bg famille_front_outside_morning")
    play music common
    none "After my classes are over, I meet up with Aoi, and she starts to lead me somewhere."
    aoi "Here we are! Check it out!"
    i "...!?"
    none "After walking for a bit, she points out a house that looks like summer villa."
    i "Here!? How the heck am I going to afford a place like this?"
    aoi "Don't worry! Just come inside!"

    $ sceneSet("bg famille_livingroom_light")
    none "Dumbfounded, I'm led into the living room."
    aoi "Wait here, okay?"
    i "W-wait!"
    it "She's gone..."
    none "I'm left behind in a strange house without the faintest clue of what's happening."
    it "Hm...?"
    none "Then, a large glass window with some tools lying next to it catches my eye."
    it "What's that all about? Are some sort of renovations going on here...?"
    i "Hey... What the!?"
    play music mitsuka1
    none "On the other side of that window, a cute girl squatting next to a flower bed."
    
    $ sceneSet("bg famille_garden_morning")
    pG "～♪ ～♪"
    pG "What should I make for supper tonight?"
    none "Just then, she turns her head towards me."
    pG "...Huh?"
    i "Hm?"
    pG "!?!"
    none "With a shocked look on her face, she falls flat on her butt."
    stop music
    pG "Th-th-th, thi, thief...!?"
    play music kensou
    it "Whaaaaa!?"
    i "N-no! You've got it all wrong...!"

    $ sceneSet("bg famille_livingroom_light")
    show Aki at AKI_CENTER
    aki "What's wrong, Mitsuka?"
    none "Someone else enters the living room."
    i "Hey, aren't you...?"
    aki "!?"
    none "It's Aki Momohara from school."
    aki "Y-you! Just what are you doing here!?"
    i "Me? N-nothing... I... Wh-wh-what are you doing!?"
    aki "Stay there, you pervert!"
    none "Before I can say anything else, she comes at me with a broom!"
    aki "Take this!"
    i "Whoa! Whaaa!!!"

    $ sceneSet("bg famille_front_inside_light")
    show Aki at AKI_CENTER
    none "She marches towards me."
    none "Seeing the fire in her eyes, I run for the door..."
    none "*Click!*"
    pG "I'm home! ...Huh?"
    none "*Crash!*"
    i "Whoa!?"
    pG "Eek!"
    none "I bump into someone and we fall through the door."
    i "Wha...? Yikes!!!"
    none "I jump to my feet."
    i "I-I'm so sorry!"
    none "I notice the girl standing in front of me has dyed-brown hair."
    it "Another girl? Where did she come from...?"
    pG "Uh, hey? Aren't you Aoi's friend...?"
    none "Just then..."
    show Aki at AKI_CENTER
    aki "I'm not going to let you get away, you pervert!"
    i "Whaaa!"
    i "I-I-I'm sorry! I didn't mean anything!"
    show none
    pG "Huh? Oh..."
    none "Reminded of the danger that was approaching, I make a break for it."
    it "Where can I go!? ...Oh!"
    none "I see another door out of the corner of my eye."
    it "Let's try over there!"
    none "*Whoosh!*"

    $ sceneSet("bg famille_restroom_light") # TODO add Ren
    stop music
    ren "... ..."
    i "...Uh?"
    none "In front of me stands a girl with silky white skin,"
    none "black hair, dripping wet with a towel wrapped around her."
    i "Re-Re-Ren!?"
    ren "!"
    i "Ack! This is the...!"
    none "*Smack!*"

    $ sceneSet("bg famille_livingroom_light")
    none "A few minutes later..."
    none "After getting smacked more than I can count, I find myself surrounded by 6 girls."
    play music common
    aoi "I'm sorry! I forgot to explain!"
    aoi "You see, this place is called 'Famille,' and it's a share-house for girls."
    i "Really..."
    none "That would explain why I keep running into only girls around here."
    none "I know who Aoi, Ren, and Aki are, but..."
    i "Uh, umm... Sorry about earlier..."
    mitsuka "Oh, um... No, it's okay..."
    none "This is Mitsuka Ibuki, the one only high schooler living here."
    none "The girl standing next to her, with the dyed-brown hair, lets out a chuckle."
    sayaka "So I don't get an apology, hmm?"
    i "Oh! I'm so sorry for running into you, Sayaka!"
    sayaka "Hehe! I was just kidding, you know!"
    none "The girl with the mischievous smile is Sayaka Shimono."
    none "When I think about where I've seen her before, I realize it was with Aoi at school."
    it "I haven't seen her around lately. I guess they live together, though..."
    misaki "Hehe! What a disaster, huh?"
    i "Yeah..."
    none "All the girls give me a smile."
    none "This one is Masaki Fujinaga, the landlady."
    it "Wow! Even the landlady is a looker!"
    aoi "Hey! Since everyone's here, why don't you introduce yourself?"
    i "Uh, alright. Well..."

