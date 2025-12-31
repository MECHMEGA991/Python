# VIRTUAL ENVIRIONMENT
# An environment which is same as the system interpreter but is isolated from the other
# Python environments on the system.

# how to activate virtual Environment


# Pip freeze panda

# "pip freeze" all the install packages shows
#  To get all the install packages in text file write:
#  pip freeze > reuirnment.txt

# Lambda Functions

def square(n):
    return n*n

# print(square(5))

# By using lambada as a variable

# square=lambda x:x*x
# print(square(5))

# Join Methods

# l=["Harry","Ramesh","Rahul"]

# final="::".join(l)

# print(final)

# Map filter & Reduce

# Map Example
l=[1,2,3,4,5]
square= lambda x: x*x

sqlist=map(square,l)
print(list(sqlist))

# Filter

def even(n):
    if(n%2==0):
        return n
    return False

onlyeven=filter(even,l)

print(list(onlyeven))

# Reduce
from functools import reduce

def sum(a,b):
    return a+b

mul=lambda x,y:x*y
print(reduce(sum,l))     
print(reduce(mul,l))     








