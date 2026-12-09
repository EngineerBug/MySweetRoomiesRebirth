# This file defines all the logic for aoi's sprite.
# In future will contain costume and hair-style logic ect.

# CURRENTLY LOOKS LIKE REN - TODO: update texture and positioning

image aoi_outfit_default = 'images/characters/aoi/outfits/aoi_outfit_default.png'

image aoi_head_default = 'images/characters/aoi/heads/aoi_head_default.png'

image aoi_eyes_default = 'images/characters/aoi/eyes/aoi_eyes_default.png'
image aoi_eyes_blinking = 'images/characters/aoi/eyes/aoi_eyes_blinking.png'
image aoi_eyes_closed = 'images/characters/aoi/eyes/aoi_eyes_closed.png'

image aoi_eyebrows_default = 'images/characters/aoi/eyebrows/aoi_eyebrows_default.png'

image aoi_body_default = 'images/characters/aoi/bodies/aoi_body_default.png'

image aoi_eyes_blink:
    'aoi_eyes_default'
    pause 2.0
    'aoi_eyes_blinking'
    pause 0.1
    'aoi_eyes_closed'
    pause 0.15
    'aoi_eyes_blinking'
    pause 0.1
    'aoi_eyes_default'
    repeat

transform AOI_MOUTH_POSITION:
    xanchor 0.5
    yanchor 0.5
    xpos 0.72
    ypos 0.5

transform AOI_CENTER:
    xanchor 0.5
    yanchor 0.5
    xpos 0.5
    ypos 0.8
    zoom 0.5

transform AOI_LEFT:
    xanchor 0
    yanchor 0.5
    xpos -0.05
    ypos 0.7
    zoom 0.4

transform AOI_RIGHT:
    xanchor 1.0
    yanchor 0.5
    xpos 1.0
    ypos 0.7
    zoom 0.4

layeredimage Aoi:
    group body_group:
        attribute default_body default:
            'aoi_body_default' 
    group outfit_group:
        attribute default_outfit default:
            'aoi_outfit_default'
    group head_group:
        attribute default_head default:
            'aoi_head_default'
    group mouth_group:
        attribute not_speaking default:
            'not_speaking' at AOI_MOUTH_POSITION
        attribute speaking:
            'speaking' at AOI_MOUTH_POSITION
    group eyes_group:
        attribute default_eyes default:
            'aoi_eyes_blink'
    group eyebrows_group:
        attribute default_eyebrows default:
            'aoi_eyebrows_default'
