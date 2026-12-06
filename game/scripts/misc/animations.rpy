image mouth_default = "images/characters/mouths/mouth_default.png"
image mouth_opening = "images/characters/mouths/mouth_opening.png"
image mouth_open = "images/characters/mouths/mouth_open.png"

image speaking:
    'mouth_default'
    pause 0.25
    'mouth_opening'
    pause 0.05
    'mouth_open'
    pause 0.15
    'mouth_opening'
    pause 0.05
    'mouth_default'
    repeat

image not_speaking:
    'mouth_default'

# TODO: fix or replace
# transform parameterisedSpeaking(mouth_texture='mouth_default', mouth_count=0):
#     repeat mouth_count:
#         mouth_texture
#         pause 0.25
#         'mouth_opening'
#         pause 0.05
#         'mouth_open'
#         pause 0.15
#         'mouth_opening'
#         pause 0.05
#         mouth_texture