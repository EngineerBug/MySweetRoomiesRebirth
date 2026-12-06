# This file defines all the logic for sayaka's sprite.
# In future will contain costume and hair-style logic ect.

image sayaka_outfit_autumn = 'images/characters/sayaka/outfits/sayaka_outfit_autumn.png'

image sayaka_head_default = 'images/characters/sayaka/heads/sayaka_head_default.png'

image sayaka_eyes_default = 'images/characters/sayaka/eyes/sayaka_eyes_default.png'
image sayaka_eyes_blinking = 'images/characters/sayaka/eyes/sayaka_eyes_blinking.png'
image sayaka_eyes_closed = 'images/characters/sayaka/eyes/sayaka_eyes_closed.png'

image sayaka_eyebrows_default = 'images/characters/sayaka/eyebrows/sayaka_eyebrows_default.png'

image sayaka_eyes_blink:
    'sayaka_eyes_default'
    pause 1.7
    'sayaka_eyes_blinking'
    pause 0.05
    'sayaka_eyes_closed'
    pause 0.15
    'sayaka_eyes_blinking'
    pause 0.05
    'sayaka_eyes_default'
    repeat

transform SAYAKA_MOUTH_POSITION:
    xanchor 0.5
    yanchor 0.5
    xpos 0.34
    ypos 0.21
    zoom 0.7

transform SAYAKA_CENTER:
    xanchor 0.5
    yanchor 0.5
    xpos 0.5
    ypos 0.7
    zoom 0.9

transform SAYAKA_LEFT:
    xanchor 0.1
    yanchor 0.5
    xpos 0
    ypos 0.7
    zoom 0.8

transform SAYAKA_RIGHT:
    xanchor 0.9
    yanchor 0.5
    xpos 1.0
    ypos 0.7
    zoom 0.8

layeredimage Sayaka:
    group outfit_group:
        attribute autumn_outfit default:
            'sayaka_outfit_autumn'
    group head_group:
        attribute default_head default:
            'sayaka_head_default'
    group mouth_group:
        attribute not_speaking default:
            'not_speaking' at SAYAKA_MOUTH_POSITION,
        attribute speaking:
            'speaking' at SAYAKA_MOUTH_POSITION,
    group eyes_group:
        attribute default_eyes default:
            'sayaka_eyes_blink'
    group eyebrows_group:
        attribute default_eyebrows default:
            'sayaka_eyebrows_default'