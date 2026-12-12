# This file defines all the logic for misaki's sprite.
# In future will contain costume and hair-style logic ect.

image misaki_outfit_autumn = 'images/characters/misaki/outfits/misaki_outfit_autumn.png'

image misaki_head_default = 'images/characters/misaki/heads/misaki_head_default.png'

image misaki_eyes_default = 'images/characters/misaki/eyes/misaki_eyes_default.png'
image misaki_eyes_blinking = 'images/characters/misaki/eyes/misaki_eyes_blinking.png'
image misaki_eyes_closed = 'images/characters/misaki/eyes/misaki_eyes_closed.png'

image misaki_eyebrows_default = 'images/characters/misaki/eyebrows/misaki_eyebrows_default.png'

image misaki_eyes_blink:
    'misaki_eyes_default'
    pause 2.0
    'misaki_eyes_blinking'
    pause 0.1
    'misaki_eyes_closed'
    pause 0.15
    'misaki_eyes_blinking'
    pause 0.1
    'misaki_eyes_default'
    repeat

transform MISAKI_MOUTH_POSITION:
    xanchor 0.5
    yanchor 0.5
    xpos 0.69
    ypos 0.33

transform MISAKI_CENTER:
    xanchor 0.5
    yanchor 0.5
    xpos 0.5
    ypos 0.6
    zoom 0.65

transform MISAKI_LEFT:
    xanchor 0.1
    yanchor 0.5
    xpos 0
    ypos 0.7
    zoom 0.55

transform MISAKI_RIGHT:
    xanchor 0.9
    yanchor 0.5
    xpos 1.0
    ypos 0.7
    zoom 0.55

layeredimage Misaki:
    group outfit_group:
        attribute autumn_outfit default:
            'misaki_outfit_autumn'
    group head_group:
        attribute default_head default:
            'misaki_head_default'
    group mouth_group:
        attribute not_speaking default:
            'not_speaking' at MISAKI_MOUTH_POSITION
        attribute speaking:
            'speaking' at MISAKI_MOUTH_POSITION
    group eyes_group:
        attribute default_eyes default:
            'misaki_eyes_blink'
    group eyebrows_group:
        attribute default_eyebrows default:
            'misaki_eyebrows_default'