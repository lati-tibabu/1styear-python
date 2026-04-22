from cs1robots import *
load_world("worlds/newspaperMod.wld")
hubo = Robot()
hubo.set_pause(0.05)
def right():
    for i in range(3):
        hubo.turn_left()
def turn_around():
    for i in range(2):
        hubo.turn_left()
while not hubo.get_pos()==(10,5):
    if hubo.front_is_clear():
        hubo.move()
    else:
        hubo.turn_left()
        hubo.move()
        right()
    while hubo.on_beeper():
        hubo.pick_beeper()
while hubo.carries_beepers():
    hubo.drop_beeper()
turn_around()

while not hubo.get_pos()==(1,1):
    if not hubo.left_is_clear():
        hubo.move()
    else:
        hubo.turn_left()
        hubo.move()
        right()
turn_around()
