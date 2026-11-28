# This file defines all the logic for Aoi's sprite.
# In future will contain costume and hair-style logic ect.

image Aoi_body_default = "images/characters/aoi/bodies/aoi_body_default.png"

image Aoi_head_default = "images/characters/aoi/heads/aoi_head_default.png"

image Aoi_mouth_default = "images/characters/aoi/mouths/aoi_mouth_default.png"

image Aoi_eyes_default = "images/characters/aoi/eyes/aoi_eyes_default.png"

image Aoi_eyebrows_default = "images/characters/aoi/eyebrows/aoi_eyebrows_default.png"

layeredimage Aoi:
    group body:
        attribute body:
            "Aoi_body_default"
            xpos 0
            ypos 0
    group head:
        attribute head:
            "Aoi_head_default"
            xpos 0
            ypos 0 
    group mouth:
        attribute mouth:
            "Aoi_mouth_default"
    group eyes:
        attribute eyes:
            "Aoi_eyes_default"
    group eyebrows:
        attribute eyebrows:
            "Aoi_eyebrows_default"