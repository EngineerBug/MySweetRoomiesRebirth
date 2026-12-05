# This file defines all the logic for mitsuka's sprite.
# In future will contain costume and hair-style logic ect.

# CURRENTLY LOOKS LIKE REN - TODO: update texture and positioning

image mitsuka_outfit_autumn = 'images/characters/ren/outfits/ren_outfit_autumn.png'

image mitsuka_head_default = 'images/characters/ren/heads/ren_head_default.png'

image mouth_default = 'images/characters/mouths/mouth_default.png'
image mouth_opening = 'images/characters/mouths/mouth_opening.png'
image mouth_open = 'images/characters/mouths/mouth_open.png'

image mitsuka_eyes_default = 'images/characters/ren/eyes/ren_eyes_default.png'
image mitsuka_eyes_blinking = 'images/characters/ren/eyes/ren_eyes_blinking.png'
image mitsuka_eyes_closed = 'images/characters/ren/eyes/ren_eyes_closed.png'

image mitsuka_eyebrows_default = 'images/characters/ren/eyebrows/ren_eyebrows_default.png'

image mitsuka_eyes_blink:
    'mitsuka_eyes_default'
    pause 2.0
    'mitsuka_eyes_blinking'
    pause 0.1
    'mitsuka_eyes_closed'
    pause 0.15
    'mitsuka_eyes_blinking'
    pause 0.1
    'mitsuka_eyes_default'
    repeat

transform MITSUKA_MOUTH_POSITION:
    xanchor 0.5
    yanchor 0.5
    xpos 0.36
    ypos 0.22
    zoom 0.7
    rotate 10

transform MITSUKA_CENTER:
    xanchor 0.5
    yanchor 0.5
    xpos 0.5
    ypos 0.65
    zoom 0.9

transform MITSUKA_LEFT:
    xanchor 0.1
    yanchor 0.5
    xpos 0
    ypos 0.65
    zoom 0.8

transform MITSUKA_RIGHT:
    xanchor 0.9
    yanchor 0.5
    xpos 1.0
    ypos 0.65
    zoom 0.8

layeredimage Mitsuka:
    group outfit_group:
        attribute autumn_outfit default:
            'mitsuka_outfit_autumn'
    group head_group:
        attribute default_head default:
            'mitsuka_head_default'
    group mouth_group:
        attribute default_mouth default:
            'speaking' at MITSUKA_MOUTH_POSITION
    group eyes_group:
        attribute default_eyes default:
            'mitsuka_eyes_blink'
    group eyebrows_group:
        attribute default_eyebrows default:
            'mitsuka_eyebrows_default'