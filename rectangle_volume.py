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
