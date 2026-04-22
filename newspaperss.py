from cs1robots import *
load_world("worlds/newspaper2.wld")
hubo = Robot(color="Red")

def right():
    for i in range(3):
        hubo.turn_left()    

def step():
    hubo.turn_left()
    hubo.move()
    right()
    hubo.move()
    hubo.move()

hubo.move()
hubo.pick_beeper()
step()
for i in range(3):
    hubo.pick_beeper()

step()
for i in range(1):
    hubo.pick_beeper()
step()
for i in range(2):
    hubo.pick_beeper()
step()
for i in range(7):
    hubo.drop_beeper()




    


