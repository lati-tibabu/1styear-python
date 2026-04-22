import math
x1 = int(raw_input("x1 = "))
y1 = int(raw_input("y1 = "))
x2 = int(raw_input("x2 = "))
y2 = int(raw_input("y2 = "))

a = (x2-x1)+(y2-y1)
b = math.sqrt(a)
print "Distance between two point is ", b
