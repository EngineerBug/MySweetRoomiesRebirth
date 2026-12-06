# This is part of a future solution to control how many times charecters open and close their mouths while speaking.

# This funciton is passed to the callback argument of the Charecter() function.
init python:
    def animate_mouth(tag):
        def callback(event, interact=True, **kwargs):
            if not interact:
                return
            if event == 'show':
                renpy.show(tag + ' speaking')
            elif event in ('slow_done', 'end', 'interact_done'):
                renpy.show(tag + ' not_speaking')
        return callback

