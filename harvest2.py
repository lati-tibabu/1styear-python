from cs1robots import *
load_world("worlds/harvest2.wld")
hubo = Robot(avenue=6, street=2, orientation="N")
hubo.set_trace("blue")
hubo.set_pause(0.1)
def pick():
    if hubo.on_beeper():
        hubo.pick_beeper()
def right():
    for i in range(3):
        hubo.turn_left()  
def run_n_pick():
    pick()
    hubo.move()
    right()
    hubo.move()
    hubo.turn_left()
def moven(n):
    for i in range(3):
        for i in range(n):
            run_n_pick()
        hubo.turn_left()    
for i in range(5,1,-1):
    moven(i)
hubo.move()
hubo.move()
pick()
