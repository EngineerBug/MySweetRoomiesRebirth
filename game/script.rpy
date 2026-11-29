define none = Character("", window_background="gui/textbox.png") 
define aoi = Character("Aoi", window_background="gui/textboxP.png", what_prefix="\"", what_suffix="\"")
define aki = Character("Aki", window_background="gui/textboxP.png", what_prefix="\"", what_suffix="\"")
define ren = Character("Ren", window_background="gui/textboxP.png", what_prefix="\"", what_suffix="\"")
define mitsuka = Character("Mitsuka", window_background="gui/textboxP.png", what_prefix="\"", what_suffix="\"")
define sayaka = Character("Sayaka", window_background="gui/textboxP.png", what_prefix="\"", what_suffix="\"")
define misaki = Character("Misaki", window_background="gui/textboxP.png", what_prefix="\"", what_suffix="\"")

transform AKI_CENTER:
    xalign 0.5
    yalign -0.5
    zoom 0.8

init python:
    # We define this here so that we don't have to repeatedly specify the bg and text area
    def sceneSet(background, transition=False):
        renpy.scene()
        renpy.show(background, at_list=[top])
        renpy.show("tb textarea", layer='dialogue-box')

label start:
    jump debug
    return
