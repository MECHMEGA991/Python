# Write a program to find the greatest of four number entered by the user

a=int(input("Enter a :"))
b=int(input("Enter b :"))
c=int(input("Enter c :"))
d=int(input("Enter d :"))

if(a>=b and a>=c and a>=d):
    print("a is greater")
elif(b>=c and b>=d):
    print("b is greater")
elif(c>=d):
    print("c is greater")
else:
    print("d is greater")

# 2. Write a program to find whether a student is pass or fail if it is required 40% and at least 33% in each subject to pass . Assume 3 subject and take marks from user

science=int(input("Enter Science marks :"))
maths=int(input("Enter Maths marks :"))
english=int(input("Enter English marks :"))

avg=(science+maths+english)/3

if(science>=33 and maths>=33 and english>=33 and avg>=40 ):
    print("Pass")
else:
    print("Fail")

# 3. A spam comment is defined as a text containing following keywords:
#" make a lot of money ","buy now","subscribe this ","click this". write a program to detect this spams

# [in] used when we want to know that a given word is in a line 

p1="make a lot of money"
p2="buy now"
p3="subscribe this"
p4="click this"

comment=input("Enter a comment : ")
if(p1 in comment or p2 in comment or p3 in comment or p4 in comment):
    print("Spam comment")
else:
    print("Not a spam comment")


# 4. Write a program whether a username contain less than 10 correct or not

username=input("Enter a username :")

length=len(username)

if(length>10):
    print(length)
    print("Invalid")
else:
    print(length)
    print("Valid")

# 5. Write a program which find whether a name is present on a list or not

li=["Rahul" , "Ramesh" , "harry", "Komal"]

name=input("Enter a name :")
if(name in li):
    print("Name present in the list")
else:
    print("Not present")

# 6. Write a program to calculate the grade of a student from his marks from the following scheme

marks=int(input("Enter the marks :"))

if(marks<=100 and marks>90):
    print("Ex")
elif(marks<=90 and marks>80):
    print("A")
elif(marks<=80 and marks>70):
    print("B")
elif(marks<=70 and marks>60):
    print("C")
elif(marks<=60 and marks>50):
    print("D")
elif(marks<=50 and marks>0):
    print("F")
else:
    print("Enter a valid marks")

# 7. write a program whether a post is talking about harry or not

post=input("Enter a post : ")

if("harry".lower() in post.lower()):  # it is imp u change all the lower case so any case u get to know harry keyword
    print("Yes post talking about harry")
else:
    print("Not talking")