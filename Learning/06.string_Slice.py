# string a datatype in python
# string is a sequence of characters enclosed with quotes
# Three ways to declare a string
# 1. a = 'Harry'
# 2. a = "Harry"
# 3. a = '''Harry'''

# String is immutable it means we cant change it after declaring ( U have to make new string )4

# Slicing in a string 

name="Harry"

sl=name[0:3] #start from 0 and go upto 3 characters excluding 3

char1=name[0] # Only single character needed

print(sl)
print(char1)

# Negative slicing 

name="Rahul"

sl=name[-4:-1]
sl=name[1:4]

print(name[:4]) # it means it start from 0:4
print(name[2:4])
print(name[2:4]) # it means it end at 4
print(sl)
print(sl)

# Slicing with Skip value

a="0123456789"
print(a[1:6:2])

