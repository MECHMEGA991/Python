class employee:
    company="ABC"
    name="Harry"
    def show(self):
        print(f"The name of employee is {self.name} and salary is {self.name}")

# This is using normal copy of all item of one class from another

class programmer:
    company="ABC infos"

    def show(self):
        print(f"The name of employee is {self.name} and salary is {self.salry}")

    def language(self):
        print(f"The employee {self.name} know language {self.lan}")


# Using inheritence it makes easiy to copy or inherited one class methods and attributes from one to another

class programmer(employee):

    company="Abc infos"

    def language(self):
        print(f"The employee {self.name} know language {self.lan}")

a=employee()
b=programmer()

print(a.company,b.company)

# There are three types of Inheritance 

# 1. single Inheritance : One base class and one derived class
# 2. Multiple Inheritance  : Two base class and one derived class
# 3. Multilevel Inhertance : 

# Multiple Inheritance

class student:
    name="Default name"

    def showname(self):
        print(f"Your name is {self.name}")

class marks:
    english=85
    hindi=55

    def showmark(self):
        print(f"Your marks in English {self.english} and in Hindi = {self.hindi}")

 
class total(student , marks): #Inherits all the attributes and method of student and marks 

    def avg(self):

        # Call base class methods
        self.showname()  # Inherits first base class methods
        self.showmark()
        print("Your total marks is ",self.english+self.hindi)


s1=total()
s1.avg()

    
# Multi level Inheritance

# super() is a built-in function that is used in a child (derived) class to call methods or constructors of its parent (base) class.

class base1():

    a=10
    def show_a(self):
        print("First number is ", self.a)

class base2(base1):

    b=10
    def show_b(self):
        print("second number is ",self.b)

class derived(base2):


    def show_t(self):
        super().show_a()
        super().show_b()
        print("Total is ",self.a+self.b)

no=derived()

no.show_t()





