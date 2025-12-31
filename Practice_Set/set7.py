# 1. Write a program to print multiplication table of a given number using for loop

table=int(input("Enter a number :"))

for i in range(1,11):
    print(f" {table} * {i} = {table*i} ")
 
# 2. Write a program to greet all the person names stored in a list 'l' and which starts with s
l=["Harry" ,"Soham", "Sachin", "Rahul"]

for name in l:
    if(name.startswith("S")):
        print(f"Hello {name}")
    


# 3. Attempt problem 1 using while loop
# n=int(input("Enter a number :"))


# Write a program to find whether a no. is prime or not

n=int(input("Enter a number :"))
for i in range(2,n):
    if(n%i==0):
        print("Not Prime Number")
        break
else:
    print("prime no")
        

# 5. write a program to find the sum of n natural no. using for loops

n=int(input("Enter a number :"))
sum=0
for i in range(1,n+1):
    sum+=i
print(f"Sum = {sum}")    

print(f"Sum = {n*(n+1)/2}")

# 6. write a program to calculate factorial ofa a given no. using for loop

n=int(input("Enter a number :"))
fact=1
for i in range(1,n+1):
    fact*=i
print("Factorial = ",fact)

# 7. Write a program to print following star pattern
"""
     *
    ***
   ***** for n = 3
"""
n=int(input("Enter a number :"))

for i in range(1,n+1):
    print(" "*(n-i),end="")
    print("*"*(2*i-1),end="")
    print("")

for i in range(1,n+1):
    print(" "*(n-i) + "*"*(2*i-1))

for i in range(1,n+1):
    for j in range(1,(n-i+1)):
        print(" ",end="")
    
    for k in range(2*i-1):
        print("*",end="")
    print("")

# ✅ Rule of thumb:

# Use + when you want precise control and no extra space
# Use , when extra spaces don’t matter or you want Python to separate items automatically

# 8. write a program to print the following star pattern :
"""
    *
    **
    *** for n = 3

"""
for i in range(1,n+1):
    print("*"*(i))

for i in range(1,n+1):
    for j in range(i):
        print("*",end="")
    print()



# 8. write a program to print the following star pattern :
"""
    ***
    * *
    *** for n = 3
"""
for i in range(1,n+1):
    for j in range(1,n+1):
        if(i==1 or i==n or j==1 or j==n):
            print("*",end="")
        else:
            print(" ",end="")
    print()
# 9. write a program to print multiplication table of n using for loops in reversed order

for i in range(10,0,-1):
    print(f"{n} X {i} = {n*i}")

for i in range(10,0,-1):
    print(f"{n} X {11-i} = {n*(11-i)}")



# Write a program of right aligned triangle

#    *
#   **
#  ***

for i in range(1,n+1):
    print(" "*(n-i)+"*"*(i))

for i in range(1,n+1):
    for j in range(n-i):
        print(" ",end="")
    for k in range(i):
        print("*",end="")
    print()

# Inverted of left aligned triangle

# ***
# **
# *

for i in range(n,0,-1):
    for j in range(i):
        print("*",end="")
    print()

for i in range(n,0,-1):
    print("*"*(i))

# Inverted of right aligned triangle

# ***
#  **
#   *

for i in range(n,0,-1):
    for j in range(n-i,0,-1):
        print(" ",end="")
    for k in range(i):
        print("*",end="")
    print()

n = int(input("Enter a number :"))
for i in range(n,0,-1):
    print(" "*(n-i) + "*" * i )

