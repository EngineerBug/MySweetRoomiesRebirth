init python:
    class CharacterContainer:
        def __init__(self, name, default_position, sprite_name=None):
            character_options = {
                "window_background": "gui/textboxP.png",
                "what_prefix": "\"",
                "what_suffix": "\"",
            }
            self.character = Character(name, callback=animate_mouth(name), **character_options)
            self.unknown_character = Character("???", callback=animate_mouth(name), **character_options)
            self.no_mouth_character = Character(name, callback=animate_mouth(name, False), **character_options)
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

        # For during the prologue so the sprites speak
        # TODO: move to prologue
        def say_as_unknown(self, dialogue):
            renpy.say(self.unknown_character, dialogue)

        # Does not move the sprite's mouth when the character says nothing, e.g. '...'
        def speak_without_mouth(self, dialogue):
            renpy.say(self.no_mouth_character, dialogue)