# super method is used to access the method of super class in the derived class

class employee:
    a=1
    def __init__(self):
        print("Constructor of employee")

class programmer(employee):
    b=2
    def __init__(self):
        print("Constructor of programmer")


class manager(programmer):
    c=3
    def __init__(self):
        super().__init__()
        print("Constructor of manager")

o=employee()
print(o.a,o.b) # It gives error because we cant access programmer class in employee
print(o.a)

o=programmer()
print(o.a,o.b)

o=manager()
print(o.a,o.b,o.c)

# class Method :- A class method is a method which is bound to the class and not the object of the class
# @classmethod decorator is used to create a class method

class employee:
    a=1

    @classmethod
    def show(cls):
        print(f"The class attribute of a is {cls.a}")

e=employee()
e.a=45

e.show()

# Property Decorators :- 


class employee:
    a=1

    @classmethod
    def show(cls):
        print(f"The class attribute of a is {cls.a}")

    @property
    def name(self):
        return f"{self.fname} {self.lname}"
    
    @name.setter
    def name(self, value):
        self.fname=value.split(" ")[0]
        self.lname=value.split(" ")[1]


e=employee()


e.name="Harry sharma"
print(e.fname,e.lname)

# Property:
# A property allows a method to be accessed like an attribute.

# Getter:
# A method used to get the value of an attribute.

# Setter:
# A method used to set or modify the value of an attribute with validation.


# 🔹 Why use property, getter, and setter?

# To protect data (encapsulation)
# To validate values before setting them
# To control how attributes are read or modified

# 🔹 Basic Idea

# Getter → gets (reads) the value
# Setter → sets (changes) the value
# Property → makes methods behave like attributes


class Student:
    def __init__(self, marks):
        self._marks = marks   # protected variable

    @property
    def marks(self):
        return self._marks   # getter

    @marks.setter
    def marks(self, value):
        if value < 0:
            print("Marks cannot be negative")
        else:
            self._marks = value
