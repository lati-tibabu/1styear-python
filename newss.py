from cs1robots import *
load_world("worlds/newspaper.wld")
hubo=Robot()
hubo.set_trace("blue")
hubo.set_pause(0.1)
def right():
    hubo.move()
    hubo.turn_left()
    hubo.move()
    for i in range(3):
        hubo.turn_left()
    hubo.move()
    
for i in range(4):
    right()
hubo.move()
 
