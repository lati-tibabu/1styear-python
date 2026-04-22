from cs1robots import *
#create_world()
load_world("worlds/harvest1.wld")
hubo = Robot()
hubo.set_trace("blue")
hubo.set_pause(0.01)
def collect():
    while hubo.front_is_clear():
        if hubo.on_beeper():
            hubo.pick_beeper()
        else:
            hubo.move()
def turn_right():
    for i in range(3):
        hubo.turn_left()

def pick_it():
    if hubo.on_beeper():
        hubo.pick_beeper()
    else:
        hubo.move()

#collect()
#hubo.turn_left()
#hubo.pick_beeper()
#hubo.move()
#hubo.turn_left()
#collect()
#collect()
#turn_right()
#hubo.move()
#turn_right()
#collect()
#collect()
#hubo.turn_left()
#hubo.pick_beeper()
#hubo.move()
#hubo.turn_left()
#collect()
#collect()
#turn_right()
#hubo.move()
#turn_right()
#collect()

def collectn(n):
    for i in range(n):
        pick_it()
collectn(11)
hubo.turn_left()
collectn(10)
hubo.turn_left()
collectn(11)
hubo.turn_left()
collectn(4)
hubo.turn_left()
collectn(10)
hubo.turn_left()
collectn(6)
hubo.turn_left()
collectn(7)
hubo.turn_left()
collectn(4)
hubo.turn_left()
collectn(7)
hubo.turn_left()
collectn(2)
hubo.turn_left()
collectn(4)
