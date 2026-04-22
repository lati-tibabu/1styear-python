from cs1robots import *
load_world("worlds/harvest3Mod.wld")
hubo = Robot()
hubo.set_trace('blue')

def right():
    for i in range(3):
        hubo.turn_left()

hubo.move()
while not hubo.get_pos() == (1,6):
    if hubo.front_is_clear():
        if not hubo.on_beeper():
            hubo.move()
        else:
            while hubo.on_beeper():
                hubo.pick_beeper()
            hubo.move()
    else:
        if hubo.get_pos()[0]==1:
            right()
            hubo.move()
            right()
        else:
            while hubo.on_beeper():
                hubo.pick_beeper()
            hubo.turn_left()
            hubo.move()
            hubo.turn_left()
