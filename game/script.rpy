define narrator = Character("", window_background="gui/textbox.png") 
# define aoi = Character("Aoi", window_background="gui/textboxP.png", what_prefix="\"", what_suffix="\"")
# define aki = Character("Aki", window_background="gui/textboxP.png", what_prefix="\"", what_suffix="\"")
# define ren = Character("Ren", window_background="gui/textboxP.png", what_prefix="\"", what_suffix="\"")
# define mitsuka = Character("Mitsuka", window_background="gui/textboxP.png", what_prefix="\"", what_suffix="\"")
# define sayaka = Character("Sayaka", window_background="gui/textboxP.png", what_prefix="\"", what_suffix="\"")
# define misaki = Character("Misaki", window_background="gui/textboxP.png", what_prefix="\"", what_suffix="\"")

default misaki = CharacterContainer("Misaki", MISAKI_CENTER)
default aoi = CharacterContainer("Aoi", AOI_CENTER)
default mitsuka = CharacterContainer("Mitsuka", MITSUKA_CENTER)
default ren = CharacterContainer("Ren", REN_CENTER)
default aki = CharacterContainer("Aki", AKI_CENTER)
default sayaka = CharacterContainer("Sayaka", SAYAKA_CENTER)

init python:
    # We define this here so that we don't have to repeatedly specify the bg and text area
    def sceneSet(background, transition=False):
        renpy.scene()
        renpy.show(background, at_list=[top])
        renpy.show("tb textarea", layer='dialogue-box')

label start:

    jump debug
    return
