from cs1robots import *
create_world()
a = Robot()
a.set_pause(.1)
a.set_trace('blue')
def run():
    for i in range(9):
        a.move()
def turnRight():
    for i in range(3):
        a.turn_left()

if a.front_is_clear():
 for i in range(9):
     a.move()
else:
  a.turn_left()
  run()




