
# Write a program to store seven fruits in a list entered by the owner

fruits=[]

f1=input("Enter fruit name :")
fruits.append(f1)
f2=input("Enter fruit name :")
fruits.append(f2)
f3=input("Enter fruit name :")
fruits.append(f3)
f4=input("Enter fruit name :")
fruits.append(f4)
f5=input("Enter fruit name :")
fruits.append(f5)

print(fruits)

# write a program to store of 5 students marks in a stored manner  and display

marks=[]

s1=int(input("Enter the marks : "))
marks.append(s1)
s2=int(input("Enter the marks : "))
marks.append(s2)
s3=int(input("Enter the marks : "))
marks.append(s3)
s4=int(input("Enter the marks : "))
marks.append(s4)
s5=int(input("Enter the marks : "))
marks.append(s5)

print(marks)

# Check that a tuple cannot change in python

tup=(1,5,7,9,10)

tup[0]=87 # Error
print(tup)

# 4. write a program to sum a list with 4 numbers

list=[54,87,21,47]
print(sum(list)) # To perform sum used sum function

# 5. Write a program to count the no. of zero in a tuple 

list=(7,0,8,0,0,9)
no=list.count(0)
print(no)