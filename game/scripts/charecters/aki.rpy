# This file defines all the logic for Aki's sprite.
# In future will contain costume and hair-style logic ect.

image Aki_body_default = "images/characters/aki/bodies/aki_body_default.png"

image Aki_head_default = "images/characters/aki/heads/aki_head_default.png"

image Aki_mouth_default = "images/characters/aki/mouths/aki_mouth_default.png"

image Aki_eyes_default = "images/characters/aki/eyes/aki_eyes_default.png"

image Aki_eyebrows_default = "images/characters/aki/eyebrows/aki_eyebrows_default.png"

layeredimage Aki:
    group body_group:
        attribute body default:
            "Aki_body_default"
    group head_group:
        attribute head default:
            "Aki_head_default"
    group mouth_group:
        attribute mouth default:
            "Aki_mouth_default"
    group eyes_group:
        attribute eyes default:
            "Aki_eyes_default"
    group eyebrows_group:
        attribute eyebrows default:
            "Aki_eyebrows_default"