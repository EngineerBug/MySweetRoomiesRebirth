# This file defines all the logic for ren's sprite.
# In future will contain costume and hair-style logic ect.

# python:
#     CHARECTER_NAME = 'ren'

image ren_outfit_autumn = 'images/characters/ren/outfits/ren_outfit_autumn.png'

image ren_head_default = 'images/characters/ren/heads/ren_head_default.png'

image mouth_default = 'images/characters/mouths/mouth_default.png'
image mouth_opening = 'images/characters/mouths/mouth_opening.png'
image mouth_open = 'images/characters/mouths/mouth_open.png'

image ren_eyes_default = 'images/characters/ren/eyes/ren_eyes_default.png'
image ren_eyes_blinking = 'images/characters/ren/eyes/ren_eyes_blinking.png'
image ren_eyes_closed = 'images/characters/ren/eyes/ren_eyes_closed.png'

image ren_eyebrows_default = 'images/characters/ren/eyebrows/ren_eyebrows_default.png'

image ren_eyes_blink:
    'ren_eyes_default'
    pause 3.0
    'ren_eyes_blinking'
    pause 0.05
    'ren_eyes_closed'
    pause 0.1
    'ren_eyes_blinking'
    pause 0.05
    'ren_eyes_default'
    repeat

image ren_speaking:
    'mouth_default'
    pause 0.25
    'mouth_opening'
    pause 0.05
    'mouth_open'
    pause 0.15
    'mouth_opening'
    pause 0.05
    'mouth_default'
    repeat 3

transform REN_MOUTH_POSITION:
    xanchor 0.5
    yanchor 0.5
    xpos 0.36
    ypos 0.22
    zoom 0.7
    rotate 10

transform REN_CENTER:
    xanchor 0.5
    xpos 0.5
    yanchor 0.5
    ypos 0.7
    zoom 0.9

transform REN_LEFT:
    xanchor 0.1
    xpos 0
    yanchor 0.5
    ypos 0.7
    zoom 0.9

transform REN_RIGHT:
    xanchor 0.9
    xpos 1.0
    yanchor 0.5
    ypos 0.8
    zoom 0.9

layeredimage Ren:
    group outfit_group:
        attribute autumn_outfit default:
            'ren_outfit_autumn'
    group head_group:
        attribute default_head default:
            'ren_head_default'
    group mouth_group:
        attribute default_mouth default:
            'ren_speaking' at REN_MOUTH_POSITION
    group eyes_group:
        attribute default_eyes default:
            'ren_eyes_blink'
    group eyebrows_group:
        attribute default_eyebrows default:
            'ren_eyebrows_default'