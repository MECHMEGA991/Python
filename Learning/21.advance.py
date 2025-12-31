# # Walrus Operator (:=) introduced in python 3.8
# # Known as assignment expression

# if(n:= len([1,2,3,4,5]))>3:
#     print(f"Length is too long {n} elements , expected <=3")

# # Types defination
# # it tell the tpye of variable
# n : int= 5

# name :str="Harry"

# def sum(a:int,b:int)->int:
#     return a+b

# from typing import list , tuple , Dict, Union

# # List of integer
# number: list[int] =[1,2,3,4]

# # Tuple of a string and an integer
# person: tuple[str, int] = ("Alice", 30)

# # Dictionary with string keys and integer values
# scores: Dict[str, int] = {"Alice": 90, "Bob": 85}

# # Union type for variables that can hold multiple types
# identifier: Union[int, str] = "ID123"
# identifier = 12345 # Also valid

# # These annotations help in making the code self-documenting and allow developers to understand the data structures used at a glance.

# # Match case 

# def http_status(status):
#     match status:
#         case 200:
#             return "OK"
#         case 404:
#             return "Not Found"
#         case 500:
#             return "Internal server Error"
#         case _:
#                 "Unknown Status"

# print(http_status(404))

# # Merging of two Dictionaries

# dict1={1:"Hello" , 2:"Hi"}
# dict2={3:"Yo" , 4 : "Hola"}

# merged=dict1|dict2
# print(merged)

# # Open Multiple file using with

# with(
#      open("file.txt","r") as f,
#      open("file2.txt","r") as g
# ):
#      content1=f.read()
#      content2=g.read()

# # global.py

# a=89 
# def fun():
#      global a # it changes the global variable 
#      a=3
#      print(a)

# print(a)
# fun()

# Enumerate Function

l=[3,85,99,24]

# index=1
# for i in l:
#     print(f"In index {index} is {i}")
#     index+=1

for index , i in enumerate(l):
    print(f"In index {index} is {i}")


# List Comprehensions

mylist=[1,2,9,5,3,5]

# squaredlist=[]

# for item in mylist:
#     squaredlist.append(item*item)

squaredlist=[i*i for i in mylist] # List comprehensions

print(squaredlist)