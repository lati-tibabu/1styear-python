
## andalus2.py
```python
#code_file_name: andalus2.py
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
hubo.turn_left()
while not hubo.on_beeper():
    if not hubo.right_is_clear():
        hubo.move()
        if not hubo.front_is_clear() and not hubo.facing_north():
            hubo.turn_left()
    else:
        right()
        hubo.move()
    if not hubo.front_is_clear() and not hubo.right_is_clear() and not hubo.left_is_clear():
        turn_around()
        hubo.move()
        right()
        hubo.move()

```

## andalus.py
```python
#code_file_name: andalus.py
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

```
## BlockedWall.py
```python
#code_file_name: BlockedWall.py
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





```
## burden1.py
```python
#code_file_name: burden1.py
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



```
## concatenator.sh
```python
#code_file_name: concatenator.sh
for file in *; do
	if [ -f "$file" ]; then
		echo "```
        ## allcodes.txt
```python
#code_file_name: $file" >> allcodes.txt
		cat "$file" >> allcodes.txt
		echo "" >> allcodes.txt
	fi
done

```
## crea6tsifiohfo.py
```python
#code_file_name: crea6tsifiohfo.py
from cs1robots import *
create_world()
edit_world()
save_world("worlds/trial.wld")

```
## creating_World2.py
```python
#code_file_name: creating_World2.py
from cs1robots import *
create_world()
edit_world()
save_world("inverted_hurdles.wld")

```
## creating_World.py
```python
#code_file_name: creating_World.py
from cs1robots import *
load_world("worlds/newspaper.wld")
edit_world()
save_world("worlds/newspaperMod.wld")

```
## creatingWorld.py
```python
#code_file_name: creatingWorld.py
from cs1robots import *
load_world("ex1.wld")
hubo = Robot()

hubo.set_trace("blue")
hubo.set_pause(0.1)

def turn_right():
    for i in range(3):
        hubo.turn_left()

hubo.turn_left()
hubo.move()
turn_right()
hubo.move()
for i in range(4):
    hubo.turn_left()
    hubo.move()
    turn_right()
    hubo.move()
    hubo.move()
    hubo.turn_left()
    hubo.move()
    hubo.turn_left()
    hubo.move()
    hubo.move()
    turn_right()
    turn_right()

```
## dict.py
```python
#code_file_name: dict.py
a = [1,2,3,4]
#print(a[1])

#a = [0:1, 1:2, 2:3, 3:4]

thisDict = {"brand": "Ford", "model": "Mustang", "year": 1964}

print(thisDict)

#thisDict["model"] = "TOYOTA"
#print(thisDict)

print(len(thisDict))


Car2 = {
    "brand": "TOYOTA",
    "electronic": False,
    "year": 2023,
    "color": ["red", "white", "blue"]
    }

print(Car2["color"][1])


print(type(Car2))
print(type(a))

Olympic = [[1, "US", 46, 29, 29, 104],
 [2, "US", 46, 29, 29, 104],
 [3, "US", 42, 29, 29, 104],
 [4, "US", 46, 29, 29, 104]
 ]

print(Olympic[2][2])

countries = ["US", "Germany", "China", "GB", "Italy"]

Gold = [45, 63, 29, 12, 19]
Silver = [23, 10, 38, 91, 19]
Bronze = [10,31, 19, 11, 49]






```
## excell.py
```python
#code_file_name: excell.py
from cs1robots import *
load_world("worlds/frank18.wld")
hubo = Robot()

```
## first.py
```python
#code_file_name: first.py
from cs1robots import *
create_world()
hubo = Robot()
hubo.move()
for i in range(3):
    hubo.move()
    

```
## gdsbs_harvest3.py
```python
#code_file_name: gdsbs_harvest3.py
from cs1robots import *
load_world("worlds/newspaper.wld")
edit_world()
save_world("worlds/newspaper2.wld")


```
## global.py
```python
#code_file_name: global.py
x = 10
y = 10 # this will be overridden if the value of y is changed as global

def calculate(a, b=5, c=3):
    # y = 9  # scope of y is local
    global y # scope of y is global
    x = y%b/a**c+y/b
    y-=x # => y = y-x => y = 10-2 here y is changed
    return y

print "default x ", x

print "default Y ", y

calculate(6) # => calculate(a= 6, b= 5, c= 3)

# y has been changed to 8

print "changed Y ", y

print calculate (3, 6) # calculate (a = 3, b = 6, c = 3)

# scope
# precedence

```
## gsbs.py
```python
#code_file_name: gsbs.py
from cs1robots import *
load_world("worlds/harvest2.wld")
hubo = Robot(avenue=6, street = 1)
def right():
    for i in range(3):
        hubo.turn_left()
hubo.turn_left()


```
## har.py
```python
#code_file_name: har.py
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



```
## harvest1.py
```python
#code_file_name: harvest1.py
from cs1robots import *
load_world("worlds/harvest3.wld")
hubo = Robot(beepers = 10)
hubo.set_trace("blue")

def right():
    for i in range(3):
        hubo.turn_left()
        
hubo.move()
while not hubo.get_pos() == (1,6):
    if hubo.front_is_clear():
        if not hubo.on_beeper():
            hubo.drop_beeper()
        hubo.move()
    elif hubo.get_pos()[0] == 1:
        for i in range(2):
            right()
            hubo.move()
    else:
        if not hubo.on_beeper():
            hubo.drop_beeper()
            hubo.turn_left()
            hubo.move()
            hubo.turn_left()
        else:
            hubo.turn_left()
            hubo.move()
            hubo.turn_left()
#hubo.drop_beeper()

```
## harvest2.py
```python
#code_file_name: harvest2.py
from cs1robots import *
load_world("worlds/harvest2.wld")
hubo = Robot(avenue=6, street=2, orientation="N")
hubo.set_trace("blue")
hubo.set_pause(0.1)
def pick():
    if hubo.on_beeper():
        hubo.pick_beeper()
def right():
    for i in range(3):
        hubo.turn_left()  
def run_n_pick():
    pick()
    hubo.move()
    right()
    hubo.move()
    hubo.turn_left()
def moven(n):
    for i in range(3):
        for i in range(n):
            run_n_pick()
        hubo.turn_left()    
for i in range(5,1,-1):
    moven(i)
hubo.move()
hubo.move()
pick()

```
## harvest3Mod.py
```python
#code_file_name: harvest3Mod.py
from cs1robots import *
load_world("worlds/harvest3Mod.wld")
hubo = Robot()
hubo.set_trace('blue')

def right():
    for i in range(3):
        hubo.turn_left()

hubo.move()
while not hubo.get_pos() == (1,6):
    if hubo.front_is_clear():
        if not hubo.on_beeper():
            hubo.move()
        else:
            while hubo.on_beeper():
                hubo.pick_beeper()
            hubo.move()
    else:
        if hubo.get_pos()[0]==1:
            right()
            hubo.move()
            right()
        else:
            while hubo.on_beeper():
                hubo.pick_beeper()
            hubo.turn_left()
            hubo.move()
            hubo.turn_left()

```
## harvest3.py
```python
#code_file_name: harvest3.py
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






```
## hubo.py
```python
#code_file_name: hubo.py
from cs1robots import *
#create_world()
load_world("worlds/harvest1.wld")
hubo = Robot()
hubo.set_trace("blue")
hubo.set_pause(0.01)
def collect():
    while hubo.front_is_clear():
        if hubo.on_beeper():
            hubo.pick_beeper()
        else:
            hubo.move()
def turn_right():
    for i in range(3):
        hubo.turn_left()

def pick_it():
    if hubo.on_beeper():
        hubo.pick_beeper()
    else:
        hubo.move()

#collect()
#hubo.turn_left()
#hubo.pick_beeper()
#hubo.move()
#hubo.turn_left()
#collect()
#collect()
#turn_right()
#hubo.move()
#turn_right()
#collect()
#collect()
#hubo.turn_left()
#hubo.pick_beeper()
#hubo.move()
#hubo.turn_left()
#collect()
#collect()
#turn_right()
#hubo.move()
#turn_right()
#collect()

def collectn(n):
    for i in range(n):
        pick_it()
collectn(11)
hubo.turn_left()
collectn(10)
hubo.turn_left()
collectn(11)
hubo.turn_left()
collectn(4)
hubo.turn_left()
collectn(10)
hubo.turn_left()
collectn(6)
hubo.turn_left()
collectn(7)
hubo.turn_left()
collectn(4)
hubo.turn_left()
collectn(7)
hubo.turn_left()
collectn(2)
hubo.turn_left()
collectn(4)

```
## Input_User.py
```python
#code_file_name: Input_User.py
Name = raw_input("Enter your name: ")
print Name, " Welcome to our program"

```
## inverted_hurdles.py
```python
#code_file_name: inverted_hurdles.py
from cs1robots import *
load_world("inverted_hurdles.wld")
hubo = Robot()
hubo.set_trace("blue")
hubo.set_pause(0.3)


```
## list.py
```python
#code_file_name: list.py
a = [5,34, 2, 32]

print(a)

```
## loops.py
```python
#code_file_name: loops.py
# for loop
# while loop

for i in range(5):
    print i + 1

i = 0
while i < 5:
    print i
    i=i+1

```
## mil.py
```python
#code_file_name: mil.py
from cs1robots import *
create_world()
hubo= Robot()
hubo.set_pause(0.2)
hubo.set_trace("green")
"""
def turn_right():
    for i in range(3):
        hubo.turn_left()
def run():
    for i in range(9):
        hubo.move()
for i in range (4):
     hubo.front_is_clear():
        run()
        hubo.turn_left()
"""
edit_world()
save_world("Milll.wld")


```
## mn.py
```python
#code_file_name: mn.py
from cs1robots import *
load_world("worlds/rain1.wld")
h = Robot(avenue=3,street=6, beeper=6)
def turn_right()
  for i in range(3):
      hubo.move()
    turn_right()
while not hubo.on_beeper():
    if right_is_clear()
    hubo.drop

```
## myVVS.py
```python
#code_file_name: myVVS.py

```
## newspaperModifies.py
```python
#code_file_name: newspaperModifies.py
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

```
## newspaper.py
```python
#code_file_name: newspaper.py
from cs1robots import *
load_world("worlds/newspaper.wld")
hubo = Robot(beepers=10)
hubo.set_trace("blue")

def right():
    for i in range(3):
        hubo.turn_left()

```
## newspaperss.py
```python
#code_file_name: newspaperss.py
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




    



```
## newss.py
```python
#code_file_name: newss.py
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
 

```
## output1.py
```python
#code_file_name: output1.py
n = 3
while n != 1:
    print "*" * n
    if n % 2 == 0:
        n = n/2
    else:
        n = n * 1 + 1

```
## parityCheck.py
```python
#code_file_name: parityCheck.py
def parity_checker(num):
    if num % 2 == 0:
        print "even"
    else:
        print "odd"
parity_checker(3)


```
## pattern.py
```python
#code_file_name: pattern.py
for i in range(5, 1, -1):
    print (5-i)*" ", (i * " a")


```
## Pattern_to_While.py
```python
#code_file_name: Pattern_to_While.py
i = 0
while(i<7):
    print "*" * i
    i+=1

```
## rain1.py
```python
#code_file_name: rain1.py
from cs1robots import *
load_world("worlds/rain1.wld")

hubo = Robot(avenue=3, street=6, beepers=10)
hubo.set_trace("blue")
hubo.set_pause(2)

def right():
    for i in range(3):
        hubo.turn_left()
right()
hubo.drop_beeper()
hubo.move()
while not hubo.on_beeper():
    if hubo.right_is_clear():
        hubo.drop_beeper()
        
    if hubo.front_is_clear():
        hubo.move()
    else:
        hubo.turn_left()
right()
hubo.move()
hubo.turn_left()
hubo.turn_left()

```
## rain2.py
```python
#code_file_name: rain2.py
from cs1robots import *
load_world("worlds/rain2.wld")
hubo = Robot(avenue=3, street=6, beepers=10)
hubo.set_trace("blue")
hubo.set_pause(0.1)

def right():
    for i in range(3):
        hubo.turn_left()
hubo.turn_left()
hubo.drop_beeper()
hubo.move()
while not hubo.on_beeper():
    if hubo.left_is_clear():
        hubo.drop_beeper()
        #if hubo.carries_beepers():
            #hubo.drop_beeper()
    if hubo.facing_north() and hubo.left_is_clear():
        hubo.turn_left()
    if hubo.front_is_clear():
        hubo.move()
    else:
        right()
hubo.turn_left()
hubo.move()
right()
right()

```
## rain2Solved.py
```python
#code_file_name: rain2Solved.py
from cs1robots import *
load_world("worlds/rain2.wld")
hubo = Robot(avenue=3, street=6, beepers=10)
hubo.set_trace("blue")
hubo.set_pause(0.1)

def right():
    for i in range(3):
        hubo.turn_left()
hubo.turn_left()
hubo.drop_beeper()
hubo.move()
while not hubo.on_beeper():
    if hubo.left_is_clear():
        hubo.drop_beeper()
    if hubo.facing_north() and hubo.left_is_clear():
        hubo.turn_left()
    if hubo.front_is_clear():
        hubo.move()
    else:
        right()
hubo.turn_left()
hubo.move()
right()
right()

```
## rectangle_volume.py
```python
#code_file_name: rectangle_volume.py
# define the formula as a function

def calculate_volume(width, height, length):
    return width * length * height

# take input from user

width = int(raw_input("Enter width: "))
length = int(raw_input("Enter length: "))
height = int(raw_input("Enter height: "))

# print the result

volume = calculate_volume(width, height, length)

print "The volume is ", volume

```
## returnandprint.py
```python
#code_file_name: returnandprint.py
# function
# return
# debugging
# bug and error


def add(a, b):
    return a + b

a = add(4,5)

print a



```
## testnov16.py
```python
#code_file_name: testnov16.py
import math # math module is imported

#def two_point_dstnc(x1,x2,y1,y2):
#    result = (x2-x1)**2+(y2-y1)**2
#    result = math.sqrt(result)
#    return result

while(True):    
    x1 = int(raw_input("input x1: "))
    x2 = int(raw_input("input x2: "))
    y1 = int(raw_input("input y1: "))
    y2 = int(raw_input("input y2: "))

    x = x2-x1
    x_squared = x**2

    y = y2-y1
    y_squared = y**2

    d_squared = x_squared + y_squared

    d = math.sqrt(d_squared)
    print "The distance between these two points is: ", d




```
## Two_point_distance.py
```python
#code_file_name: Two_point_distance.py
import math
x1 = int(raw_input("x1 = "))
y1 = int(raw_input("y1 = "))
x2 = int(raw_input("x2 = "))
y2 = int(raw_input("y2 = "))

a = (x2-x1)+(y2-y1)
b = math.sqrt(a)
print "Distance between two point is ", b

```
## worldofBurden.py
```python
#code_file_name: worldofBurden.py
from cs1robots import *
create_world(streets=8, avenues=14)
edit_world()
save_world("worlds/burden1.wld")
```

