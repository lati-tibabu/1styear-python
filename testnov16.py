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



