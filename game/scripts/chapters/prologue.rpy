define unknown_character = Character("???", window_background="gui/textboxP.png", what_prefix="\"", what_suffix="\"") #Prologue girl (before their names are known)
define player = Character("I", window_background="gui/textbox.png", what_prefix="\"", what_suffix="\"")
define player_thought = Character("I", window_background="gui/textbox.png", what_prefix="(", what_suffix=")") # I's thoughts

label prologue:
    $ sceneSet("bg prologue_1")
    play music maintheme
    narrator "\"Welcome to your new life living in a girls only share-house!!!\""
    narrator "Our hero has lost his home and has been taken in by a girls only share-house."
    narrator "What kind of girls will he be able to meet there...?"

    $ sceneSet("bg prologue_2")
    narrator "His new life, being surrounded by 6 beautiful women, is about to begin!"
    narrator "Living with the beautiful girls together, interesting things may happen..."

    $ sceneSet("bg prologue_3")
    narrator "As they gradually come to accept him, boundaries will start to disappear..."
    narrator "Will he be able to find true love?"

    $ sceneSet("bg prologue_title_1")
    narrator "This is the story of young love set inside a dream-like share-house."
    narrator "Won't you come along for the ride?"

    $ sceneSet("bg black")
    narrator "..."

    $ sceneSet("bg prologue_title_2")
    narrator "My Sweet Roomies!"

    stop music
    $ sceneSet("bg black")
    narrator "..."

    $ sceneSet("bg school_cafeteria_morning")
    narrator "One bright spring day..."

    play music aoi1
    narrator "I'm inside a college cafeteria. Everything is calm, until..."
    $ aoi.show()
    $ aoi.say_as_unknown("A truck smashed into your room!?")
    player "N-not so loud!"
    $ aoi.say_as_unknown("Are you for real?")
    narrator "The girl with the loud mouth is Aoi Mizusawa."
    narrator "She's an upperclassman and one of my best friends."
    $ aoi.say("You, you're okay, right?")
    $ aoi.hide()
    player "I'm okay, but..."
    $ aoi.show()
    $ aoi.say("Yeesh... Your story's like straight out of a manga or something.")
    player "You said it..."
    $ aoi.hide()
    player_thought "Hm...?"
    narrator "Suddenly, two other girls appear in front of me."

    play music aki1
    $ aki.show()
    unknown_character "..."
    $ aki.hide()
    $ ren.show()
    unknown_character "... ..."
    $ ren.hide()
    player_thought "Those two... Everybody at this school knows who those two are...!"
    $ aki.show()
    $ aki.say("Aoi... What are you up to? Who's the guy?")
    narrator "That girl's no other than Aki Momohara."
    narrator "She's so cute! There isn't a single guy in the school who doesn't know her name."
    $ aki.hide()
    $ ren.show()
    $ ren.say("Yeah... Who's this?")
    narrator "And that would be Ren Kiryu. She has curves that won't quit and a brain to boot."
    narrator "She's beyond the reach of any normal guy."
    $ ren.hide()
    
    play music aoi1
    $ aoi.show()
    $ aoi.say("Hm? Something wrong?")
    player "Huh? Oh, no... It's nothing."
    narrator "I take my eyes off the other girls and continue my story."
    $ aoi.hide()
    player "Ahh... Where am I going to live now...?"
    narrator "Then..."
    $ aoi.show()
    $ aoi.say("...")
    player "...Hm?"
    narrator "Aoi just stares at my face for a few moments."
    $ aoi.say("Hmm... I bet you'd be okay there!")
    $ aoi.say("Leave it to me! I know just the place! I'll introduce you!")
    player "What do you mean by that?"
    $ aoi.hide()
    
    $ sceneSet("bg famille_front_outside_morning")
    play music common
    $ aoi.show()
    narrator "After my classes are over, I meet up with Aoi, and she starts to lead me somewhere."
    $ aoi.say("Here we are! Check it out!")
    player "...!?"
    narrator "After walking for a bit, she points out a house that looks like summer villa."
    player "Here!? How the heck am I going to afford a place like this?"
    $ aoi.say("Don't worry! Just come inside!")

    $ sceneSet("bg famille_livingroom_light")
    narrator "Dumbfounded, I'm led into the living room."
    $ aoi.say("Wait here, okay?")
    player "W-wait!"
    $ aoi.hide()
    player_thought "She's gone..."
    narrator "I'm left behind in a strange house without the faintest clue of what's happening."
    player_thought "Hm...?"
    narrator "Then, a large glass window with some tools lying next to it catches my eye."
    player_thought "What's that all about? Are some sort of renovations going on here...?"
    player "Hey... What the!?"
    play music mitsuka1
    narrator "On the other side of that window, a cute girl squatting next to a flower bed."
    
    $ sceneSet("bg famille_garden_morning")
    $ mitsuka.show()
    unknown_character "～♪ ～♪"
    unknown_character "What should I make for supper tonight?"
    narrator "Just then, she turns her head towards me."
    unknown_character "...Huh?"
    player "Hm?"
    unknown_character "!?!"
    narrator "With a shocked look on her face, she falls flat on her butt."
    stop music
    unknown_character "Th-th-th, thi, thief...!?"
    play music kensou
    player_thought "Whaaaaa!?"
    player "N-no! You've got it all wrong...!"
    $ mitsuka.hide()

    $ sceneSet("bg famille_livingroom_light")
    $ aki.show()
    $ aki.say("What's wrong, Mitsuka?")
    narrator "Someone else enters the living room."
    player "Hey, aren't you...?"
    $ aki.say("!?")
    narrator "It's Aki Momohara from school."
    $ aki.say("Y-you! Just what are you doing here!?")
    player "Me? N-nothing... I... Wh-wh-what are you doing!?"
    $ aki.say("Stay there, you pervert!")
    narrator "Before I can say anything else, she comes at me with a broom!"
    $ aki.say("Take this!")
    player "Whoa! Whaaa!!!"

    $ sceneSet("bg famille_front_inside_light")
    $ aki.show()
    narrator "She marches towards me."
    narrator "Seeing the fire in her eyes, I run for the door..."
    narrator "*Click!*"
    unknown_character "I'm home! ...Huh?"
    narrator "*Crash!*"
    player "Whoa!?"
    unknown_character "Eek!"
    narrator "I bump into someone and we fall through the door."
    player "Wha...? Yikes!!!"
    narrator "I jump to my feet."
    player "I-I'm so sorry!"
    narrator "I notice the girl standing in front of me has dyed-brown hair."
    player_thought "Another girl? Where did she come from...?"
    unknown_character "Uh, hey? Aren't you Aoi's friend...?"
    narrator "Just then..."
    $ aki.show()
    $ aki.say("I'm not going to let you get away, you pervert!")
    player "Whaaa!"
    player "I-I-I'm sorry! I didn't mean anything!"
    $ mitsuka.show()
    unknown_character "Huh? Oh..."
    narrator "Reminded of the danger that was approaching, I make a break for it."
    player_thought "Where can I go!? ...Oh!"
    narrator "I see another door out of the corner of my eye."
    player_thought "Let's try over there!"
    narrator "*Whoosh!*"

    $ sceneSet("bg famille_restroom_light") # TODO add Ren
    stop music
    $ ren.say("... ...")
    player "...Uh?"
    narrator "In front of me stands a girl with silky white skin,"
    narrator "black hair, dripping wet with a towel wrapped around her."
    player "Re-Re-Ren!?"
    $ ren.say("!")
    player "Ack! This is the...!"
    narrator "*Smack!*"

    $ sceneSet("bg famille_livingroom_light")
    narrator "A few minutes later..."
    narrator "After getting smacked more than I can count, I find myself surrounded by 6 girls."
    play music common
    $ aoi.say("I'm sorry! I forgot to explain!")
    $ aoi.say("You see, this place is called 'Famille,' and it's a share-house for girls.")
    player "Really..."
    narrator "That would explain why I keep running into only girls around here."
    narrator "I know who Aoi, Ren, and Aki are, but..."
    player "Uh, umm... Sorry about earlier..."
    $ mitsuka.say("Oh, um... No, it's okay...")
    narrator "This is Mitsuka Ibuki, the one only high schooler living here."
    narrator "The girl standing next to her, with the dyed-brown hair, lets out a chuckle."
    sayaka "So I don't get an apology, hmm?"
    player "Oh! I'm so sorry for running into you, Sayaka!"
    sayaka "Hehe! I was just kidding, you know!"
    narrator "The girl with the mischievous smile is Sayaka Shimono."
    narrator "When I think about where I've seen her before, I realize it was with Aoi at school."
    player_thought "I haven't seen her around lately. I guess they live together, though..."
    $ misaki.say("Hehe! What a disaster, huh?")
    player "Yeah..."
    narrator "All the girls give me a smile."
    narrator "This one is Masaki Fujinaga, the landlady."
    player_thought "Wow! Even the landlady is a looker!"
    $ aoi.say("Hey! Since everyone's here, why don't you introduce yourself?")
    player "Uh, alright. Well..."

