init python:
    class CharacterContainer:
        def __init__(self, name, default_position, sprite_name=None):
            self.character = Character(name, callback=animate_mouth(name), window_background="gui/textboxP.png", what_prefix="\"", what_suffix="\"")
            self.default_position = default_position
            if sprite_name == None:
                self.sprite = name
            else:
                self.sprite = sprite_name

        def show(self, position=None):
            if position == None:
                renpy.show(self.sprite, at_list=[self.default_position])
            else:
                renpy.show(self.sprite, at_list=[position])

        # def set_attribute(self, attribute):
        #     if attribute not in self.attributes:
        #         self.attributes.append(attribute)

        #     renpy.show(" ".join([self.sprite] + self.attributes))

        def hide(self):
            renpy.hide(self.sprite)

        def say(self, dialogue):
            renpy.say(self.character, dialogue)