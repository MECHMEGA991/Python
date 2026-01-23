# 1. Write a program to input name, marks and phone number of a student and format it using the format function like below:

name=input("Enter Your name = ")
no=int(input("Enter Your Mobile No. = "))

s="The name of the student is {}, his marks are 72 and phone number is {}".format(name,no)

print(s)

# 2. A list contains the multiplication table of 7. write a program to convert it to vertical string of same numbers.

li=[i*7 for i in range(1,11)]
# print(li)

final="\n".join(str(i) for i in li)
print(final)

# 3. Write a program to filter a list of numbers which are divisible by 5.

l=[5,25,64,14,10]
def fun(n):
    if(n%5==0):
        return n
    return False

div_5=filter(fun,l)

print(list(div_5))

# 4. Write a program to find the maximum of the numbers in a list using the reduce function.

from functools import reduce
li=[25,64,33,77,15,99]


def max(a,b):
    if(a>b):
        return a
    else:
        return b
    
print(reduce(max,li))

# 5. Explore the ‘Flask’ module and create a web server using Flask & Python

from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello_world():
    return "<p>Hello, World!</p>"

app.run()

