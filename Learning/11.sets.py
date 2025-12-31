# Sets is a collection of non - repetitive elements.
# Sets are mutable 
# Inside set elements are immutable

s={}  # Empty Dictionaries
s={1,5,6,8,6 , "Harry"}  # Sets

print(type(s))

e=set() # Empty set 
print(type(e))

print(s)

# Properties 

# Sets are unordered 
# Sets are Unindexed
# There is no way to change items in sets
# Sets cannot contain duplicate values 

# Methods

e.add(5)
e.add(8)
e.add(2)
e.add(9)
e.add(1)

print(e)

print(len(e))
e.remove(8)
print(e)

e.pop()
print(e)

# e.clear()
# print(e)

e2={8,2,6,9}
e3=e.union(e2)
print(e3)

e4=e.intersection(e2)
print(e4)

print(e)