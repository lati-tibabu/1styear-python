from cs1robots import *
load_world("worlds/harvest3.wld")
hubo = Robot(beepers = 10)
hubo.set_trace("blue")

def right():
    for i in range(3):
        hubo.turn_left()
        
hubo.move()
while not hubo.get_pos() == (1,6):
    if hubo.front_is_clear():
        if not hubo.on_beeper():
            hubo.drop_beeper()
        hubo.move()
    elif hubo.get_pos()[0] == 1:
        for i in range(2):
            right()
            hubo.move()
    else:
        if not hubo.on_beeper():
            hubo.drop_beeper()
            hubo.turn_left()
            hubo.move()
            hubo.turn_left()
        else:
            hubo.turn_left()
            hubo.move()
            hubo.turn_left()
#hubo.drop_beeper()
