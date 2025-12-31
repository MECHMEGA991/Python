# create a class(2-d Vector) and use it to create another class representing a 3-D vector

# class twoDvector:

#     def __init__(self,i,j):
#         self.i=i
#         self.j=j

#     def show(self):
#         print(f"{self.i}i + {self.j}j")
# class threeDvector(twoDvector):

#     def __init__(self,i,j,k):
#         super().__init__(i,j)
#         self.k=k

#     def show(self):
#         print(f"{self.i}i + {self.j}j + {self.k}k")


# a=twoDvector(1,2)
# b=threeDvector(1,2,3)

# a.show()
# b.show()
    
# Create a class ‘Pets’ from a class ‘Animals’ and further create a class ‘Dog’ from ‘Pets’. Add a method ‘bark’ to class ‘Dog’.

# class animals:
#     pass
        

# class Pets(animals):
#     pass

# class dog(Pets):
#     @staticmethod
#     def bark():
#         print("Bauu Bauu")

# a=dog()
# a.bark()

# Create a class ‘Employee’ and add salary and increment properties to it.
# Write a method ‘salaryAfterIncrement’ method with a @property decorator with a setter
# which changes the value of increment based on the salary

# class Employee:
#     salary = 234
#     increment = 80

#     @property
#     def salaryafterincrement(self):
#         return self.salary + self.salary * (self.increment / 100)

#     @salaryafterincrement.setter
#     def salaryafterincrement(self, new_salary):
#         self.increment = ((new_salary / self.salary) - 1) * 100


# e = Employee()
# e.salaryafterincrement = 280.0
# print(e.increment)

# Write a class ‘Complex’ to represent complex numbers, along with overloaded operators ‘+’ and ‘*’ which adds and multiplies them.

class complex:
    def __init__(self,r,i):
        self.r=r
        self.i=i

    def __add__(self,c2):
        return complex(self.r+c2.r,self.i+c2.i)
    
    def __str__(self):
        return f"{self.r} + {self.i}i"
c1=complex(1,2)
c2=complex(3,4)

print(c1+c2)

#  Write a class vector representing a vector of n dimensions. Overload the + and * operator which calculates the sum and the dot(.) product of them.

# class vector
        