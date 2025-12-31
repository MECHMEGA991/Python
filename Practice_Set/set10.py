# Create a class “Programmer” for storing information of few programmers working at Microsoft.

# class Programmer:

#     def __init__(self,name,language,salary):
#         self.name=name
#         self.language=language
#         self.salary=salary

#     def getinfo(self):
#         print("Name = ",self.name)
#         print("Language = ",self.language)
#         print("Salary = ",self.salary)
#         print()

# info=[]

# n=int(input("Enter No. of Programmer = "))

# for i in range(n):
#     print(f"Enter Details {i+1}")
#     name=input("Enter name : ")
#     language=input("Enter Language known : ")
#     salary = int(input("Enter the salary : "))
#     print()

#     details=Programmer(name,language,salary)

#     info.append(details)

# for p in info:
#     p.getinfo()
    
        
# Write a class “Calculator” capable of finding square, cube and square root of a number.

# class calculator:

#     def __init__(self,a):
#         self.a=a

#     def getinfo(self):
#         print("Square = ",self.a**2)
#         print("Cube = ",self.a**3)
#         print("Square root = ",self.a**0.5)

# n=int(input("Enter a Number : "))

# no = calculator(n)
# no.getinfo()

    
# Create a class with a class attribute a; create an object from it and set ‘a’ directly using ‘object.a = 0’. Does this change the class attribute?

# class rand :
#     a=10

# obj = rand()
# obj.a=0

# print(rand.a) # 10 un changed
# print(obj.a) # 0

# No, setting object.a = 0 does NOT change the class attribute.
# It creates a new instance (object) attribute with the same name.

# Add a static method in problem 2, to greet the user with hello.

# class calculator:
    
#     def __init__(self,a):
#         self.a=a

#     @staticmethod
#     def greet():
#         print("Hellow")

#     def getinfo(self):
#         print("Square = ",self.a**2)
#         print("Cube = ",self.a**3)
#         print("Square root = ",self.a**0.5)

# n=int(input("Enter a Number : "))

# no = calculator(n)
# no.greet()
# no.getinfo()

# Write a Class ‘Train’ which has methods to book a ticket, get status (no of seats) and get fare information of train running under Indian Railways.

# class train :

#    def __init__(self,trainNo):
#        self.trainNo=trainNo

#    def book(self,fro, to):
#         print(f"Your Indina train Train No. {self.trainNo} from {fro} to {to} is booked")
   
#    def status(self):
#        print(f"Your Train {self.trainNo} is running on time")
   
#    def fare(self,fare):
#        print(f"Your Total fare is {fare}")
   
# t=train(101)

# t.book("Rampur" ,"kanyakumari")
# t.status()
# t.fare(5500)
    
# Can you change the self-parameter inside a class to something else (say “harry”). Try changing self to “slf” or “harry” and see the effects.

# Yes we can change the name but we write self as it covection and easy for universal
class greet:
    def gree(sel,name):
        print(name)

g=greet()
g.gree("Harry")
