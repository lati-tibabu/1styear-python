from cs1robots import *
load_world("worlds/newspaper.wld")
hubo = Robot(beepers=10)
hubo.set_trace("blue")

def right():
    for i in range(3):
        hubo.turn_left()
