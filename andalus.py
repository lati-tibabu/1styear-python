from cs1robots import *
load_world("worlds/andalus.wld")
hubo = Robot()
hubo.set_trace('blue')
hubo.set_pause(0.01)

def right():
    for i in range(3):
        hubo.turn_left()
        
def turn_around():
    for i in range(2):
        hubo.turn_left()
def move_two():
    for i in range(2):
        hubo.move()
    
hubo.turn_left()
move_two()

right()
hubo.move()
right()
move_two()

hubo.turn_left()
while hubo.front_is_clear():
    hubo.move()
    
hubo.turn_left()
hubo.move()
turn_around()
hubo.move()
right()
hubo.move()
right()

move_two()

right()
hubo.move()
turn_around()
hubo.move()
right()
hubo.move()
hubo.turn_left()
for i in range(2):
    hubo.move()
right()
hubo.move()
right()
for i in range(3):
    hubo.move()
right()
hubo.move()
hubo.turn_left()
hubo.move()
hubo.pick_beeper()
