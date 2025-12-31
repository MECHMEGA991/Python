# Self parameter 
# self is a special parameter that refers to the current object of a class.
# We use self to refer to the current object so that instance variables and methods can be accessed inside a class.
# class employee:
#     language = "py"
#     salary = 120000

#     def getinfo(self):
#         print(f"Your language is {self.language} and Salary is {self.salary}")

#     def greet(self):
#         print("Good Morning")

# employee.name="Harry"

# harry=employee()
# # print(harry.name, harry.language, harry.salary)

# # harry.getinfo()  # calling a function
# employee.getinfo(harry)
# employee.greet(harry)

# Static Method
# A static method is a method that does not use instance or class variables and is defined using @staticmethod.
# To avoid self

class marks:
    @staticmethod
    def add(a,b):
        return a+b

# harry=marks()

print(f"Total marks ={marks.add(89,65)}")

