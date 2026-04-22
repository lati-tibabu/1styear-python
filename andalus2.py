from cs1robots import *
load_world("worlds/andalus.wld")
hubo = Robot()
hubo.set_trace('blue')
hubo.set_pause(0.01)

def right():
    for i in range(3):
        hubo.turn_left()
        
def turn_around():
    for i in range(2):
        hubo.turn_left()
hubo.turn_left()
while not hubo.on_beeper():
    if not hubo.right_is_clear():
        hubo.move()
        if not hubo.front_is_clear() and not hubo.facing_north():
            hubo.turn_left()
    else:
        right()
        hubo.move()
    if not hubo.front_is_clear() and not hubo.right_is_clear() and not hubo.left_is_clear():
        turn_around()
        hubo.move()
        right()
        hubo.move()
