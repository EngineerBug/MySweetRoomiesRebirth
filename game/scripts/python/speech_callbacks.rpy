# This is part of a future solution to control how many times charecters open and close their mouths while speaking.

init python:
    # This funciton is passed to the callback argument of the Charecter() function.
    # Args:
    #   tag - the name string of the dialogue charecter, e.g. 'aoi' or 'misaki' 
    #   enabled - bool - if the characters mouth should move
    def animate_mouth(tag, enabled=True):
        def callback(event, interact=True, **kwargs):
            if not interact:
                return
            if event == 'show':
                mouth_state = 'speaking' if enabled else 'not_speaking'
                renpy.show(tag + ' ' + mouth_state)
            elif event in ('slow_done', 'end', 'interact_done'):
                renpy.show(tag + ' not_speaking')
        return callback
