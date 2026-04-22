from cs1robots import *
load_world("worlds/harvest3.wld")
hubo = Robot()
hubo.set_trace("blue")
def pick():
    if hubo.on_beeper():
        hubo.pick_beeper()
    else:
        hubo.move()
def pick2():
    if hubo.on_beeper():
        hubo.pick_beeper()

def right():
    for i in range(3):
        hubo.turn_left()
hubo.turn_left()
def one():
    while hubo.front_is_clear():
        pick()
    pick2()
    right()
    hubo.move()
    right()

    while hubo.front_is_clear():
        pick()
    pick2()
    hubo.turn_left()
    hubo.move()
    hubo.turn_left()

for i in range(3):
    one()
while hubo.front_is_clear():
        pick()





