from cs1robots import *
load_world("worlds/harvest2.wld")
hubo = Robot(avenue=6, street = 1)
def right():
    for i in range(3):
        hubo.turn_left()
hubo.turn_left()

