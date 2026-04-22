from cs1robots import *
load_world("worlds/harvest3.wld")
a = Robot(beepers=6)
a.set_trace("blue")
a.set_pause(456)

def right():
    for i in range(3):
        a.turn_left()
def move_n_drop():
    for i in range(5):
        if a.on_beeper():
            a.move()
        else:
            a.drop_beeper()
            if a.front_is_clear():
                a.move()
            else:
                a.turn_left()
for i in range(3):
    a.move()
    move_n_drop()
    a.turn_left()
    a.move()
    a.turn_left()
    move_n_drop()
    a.move()
    right()
    a.move()
    right()


