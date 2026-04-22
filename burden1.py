from cs1robots import *
load_world("worlds/burden1.wld")
hubo = Robot()
hubo.set_trace("blue")
hubo.set_pause(0.4)

def right():
    for i in range(3):
        hubo.turn_left()
        
#this code drives hubo from its home to collect all the beepers from the bottom right corner
for i in range(3):
    hubo.move()
hubo.turn_left()
for i in range(4):
    hubo.move()
right()
for i in range(3):
    hubo.move()
right()
for i in range(4):
    hubo.move()
hubo.turn_left()
for i in range(7):
    hubo.move()
while hubo.on_beeper():
    hubo.pick_beeper()

    
#this code returns hubo to position 4,5
hubo.turn_left()
hubo.turn_left()
for i in range(7):
    hubo.move()
right()
for i in range(4):
    hubo.move()
hubo.turn_left()
for i in range(3):
    hubo.move()
hubo.turn_left()
hubo.move()
hubo.turn_left()
for i in range(2):
    hubo.move()
right()

#this one makes hubo to distribute beepers evenly in the house
while not hubo.get_pos() == (4,5):
    hubo.drop_beeper()
    hubo.move()
    if not hubo.front_is_clear():
        hubo.drop_beeper()
        if hubo.facing_north():
            if hubo.get_pos()==(1,5):
                right()
                hubo.move()
                hubo.drop_beeper()
                break
            else:
                hubo.turn_left()
                hubo.move()
                hubo.turn_left()
        else:
            right()
            hubo.move()
            right()
            
#return hubo to its initial position            
right()
for i in range(4):
    hubo.move()
right()
hubo.move()
right()
right()


