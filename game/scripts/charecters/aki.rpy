# This file defines all the logic for Aki's sprite.
# In future will contain costume and hair-style logic ect.

image Aki_outfit_default = "images/characters/aki/outfits/aki_outfit_default.png"

image Aki_head_default = "images/characters/aki/heads/aki_head_default.png"

image mouth_default = "images/characters/mouths/mouth_default.png"
image mouth_opening = "images/characters/mouths/mouth_opening.png"
image mouth_open = "images/characters/mouths/mouth_open.png"

image Aki_eyes_default = "images/characters/aki/eyes/aki_eyes_default.png"
image Aki_eyes_blinking = "images/characters/aki/eyes/aki_eyes_blinking.png"
image Aki_eyes_closed = "images/characters/aki/eyes/aki_eyes_closed.png"

image Aki_eyebrows_default = "images/characters/aki/eyebrows/aki_eyebrows_default.png"

image Aki_eyes_blink:
    "Aki_eyes_default"
    pause 3.0
    "Aki_eyes_blinking"
    pause 0.05
    "Aki_eyes_closed"
    pause 0.1
    "Aki_eyes_blinking"
    pause 0.05
    "Aki_eyes_default"
    repeat

image Aki_speaking:
    "mouth_default"
    pause 0.25
    "mouth_opening"
    pause 0.05
    "mouth_open"
    pause 0.15
    "mouth_opening"
    pause 0.05
    "mouth_default"
    repeat 3

layeredimage Aki:
    group outfit_group:
        attribute default_outfit default:
            "Aki_outfit_default"
    group head_group:
        attribute default_head default:
            "Aki_head_default"
    group mouth_group:
        attribute default_mouth default:
            "Aki_speaking"
    group eyes_group:
        attribute default_eyes default:
            "Aki_eyes_blink"
    group eyebrows_group:
        attribute default_eyebrows default:
            "Aki_eyebrows_default"