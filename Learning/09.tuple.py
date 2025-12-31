# A Tuple is a collection data type used to store multiple values in a single variable
# Same as list but a major diffrence that they are immutable means do not change under () simple brackets

# tup=(1)  # In this its shows its a integer

tup=(1,) # Its shows the type is tuple 

print(type(tup)) 

tup=(1,45,76,45,"rohan","Rahul","False")

# tup[0]=5 it cant change because its immutable // ERROR

print(tup)

print(tup.count(45))
print(tup.index(45)) # First Occurence

tup2=(56,"Harry",880) 
print(tup+tup2)  # Cocantentaion '+' Operator

print(len(tup))  # Length of tuple 




