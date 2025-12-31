def avg(): # Function Definition
    a=int(input("Enter a number ="))
    b=int(input("Enter a number ="))
    c=int(input("Enter a number ="))

    average=(a+b+c)/3
    print(average)

# avg() # Function call

# for i in range(2):
#     avg()

# Write a program to greet user

def greet():
    name=input("Enter Your name = ")
    print(f"{name}, Have a good day")

# greet()

# Two types of function 
# 1> Built in funtion (already present in python) Eg. Print() , range(),len()
# 2> User-defined function ( defined by user ) in above avg(),greet()

# Function with arguments

def add(a ,b):
    print(a+b)

# c=int(input("Enter c value = "))
# d=int(input("Enter d value = "))
# add(c,d)

# function witb return

def add(a ,b):
    return a+b

# print(add(89,24))

# Default Parametes

def add(a,b, c=10):
    print(a+b+c)

add(2,5,20)

