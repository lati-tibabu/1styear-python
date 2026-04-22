from cs1robots import *
load_world("worlds/rain1.wld")

hubo = Robot(avenue=3, street=6, beepers=10)
hubo.set_trace("blue")
hubo.set_pause(2)

def right():
    for i in range(3):
        hubo.turn_left()
right()
hubo.drop_beeper()
hubo.move()
while not hubo.on_beeper():
    if hubo.right_is_clear():
        hubo.drop_beeper()
        
    if hubo.front_is_clear():
        hubo.move()
    else:
        hubo.turn_left()
right()
hubo.move()
hubo.turn_left()
hubo.turn_left()
