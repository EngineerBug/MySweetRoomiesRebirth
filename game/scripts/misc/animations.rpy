image mouth_default = "images/characters/mouths/mouth_default.png"
image mouth_opening = "images/characters/mouths/mouth_opening.png"
image mouth_open = "images/characters/mouths/mouth_open.png"

transform character_speaking(times=5):
    repeat times
        "mouth_default"
        pause 0.05
        "mouth_opening"
        pause 0.05
        "mouth_open"
        pause 0.1
        "mouth_opening"
        pause 0.05
        "mouth_default"