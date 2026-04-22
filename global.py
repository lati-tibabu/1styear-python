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
