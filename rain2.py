from cs1robots import *
load_world("worlds/rain2.wld")
hubo = Robot(avenue=3, street=6, beepers=10)
hubo.set_trace("blue")
hubo.set_pause(0.1)

def right():
    for i in range(3):
        hubo.turn_left()
hubo.turn_left()
hubo.drop_beeper()
hubo.move()
while not hubo.on_beeper():
    if hubo.left_is_clear():
        hubo.drop_beeper()
        #if hubo.carries_beepers():
            #hubo.drop_beeper()
    if hubo.facing_north() and hubo.left_is_clear():
        hubo.turn_left()
    if hubo.front_is_clear():
        hubo.move()
    else:
        right()
hubo.turn_left()
hubo.move()
right()
right()
