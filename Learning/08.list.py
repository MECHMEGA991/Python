# Python lists are containers to store a set of values of any data type.


list=["apple","aakash","rohan",7,False] 
print(list[4])

# A list can be indexed just like a string

l1=[7,9,"Harry"]

print(l1[0])
print(l1[1])
print(l1[2])

print(l1[0:2]) # Range based indexing

l1[0]="Change" # list can change which means they mutable unless string immutable means unchange
print(l1[0])

# In string by using fucntion new string made but in list it change existing list

l2=[2,7,9,5,3,1]
l2.sort()
print(l2)
l2.reverse()
print(l2)

l2.append(65)
print(l2)

l2.insert(3,7)
print(l2)

l2.pop(5)
print(l2)

l2.remove(7) # It will remove first occurence value if two more same no. value present
print(l2)




