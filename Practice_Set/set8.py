# 1. Write a program using function to convert Celcius to Fahrenite

def convert(c):

    return (9/5)*c+32

n=int(input("Enter the celcius : "))
print(f"Fahrenite = {convert(n)} F")

# 2. How do you prevent a python print() function to print a new line at the end
# ANS. By using end="" we can prevent an extra line 
print(10,end="")  
print(20,end="")

# 3. Write a recursive funtion to calculate the sum of first n natural no.

def sum(n):
    if(n==0):
        return 0
    
    return n+sum(n-1)

n=int(input("Enter a number = "))
print(sum(n))

# 4. write a python function to print the first n line of the following given pattern

# ***
# **
# *

def patt(n):
    for i in range(n,0,-1):
        print("*"*i)

# patt(n)

# 5. write a program to convert inches to cms

def convert(i):
    return i*2.54

inch=int(input("Enter the inches = "))
print(f"Inches into cms {convert(inch)} cm")


# 6. write a python function to remove a given word in list and strip it at same time


def remove(word,l):
    n=[]
    for item in l:
        if not(item == word):
            n.append(item.strip(word))
    return n

list=["hello" , "hi" , "wow" , "nice"]
print(remove("hello",list))

# 7. Write a python funtion to print multiplication table of given number

def table(n):
    for i in range(1,11):
        print(f"{n} X {i} = {n*i}")

table(n)