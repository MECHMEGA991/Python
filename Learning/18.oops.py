# Class is a bluprint for creating objects
# Object is an real life entities it is a instantation of class 

# Noun -> class -> Employee
# Adjective -> Attributes -> name , age , salary
# verbs     -> Methods -> getsalary() -> increment()

class Employee:
    # name="Harry"
    language="Py"
    salary=12000
    
harry=Employee()
harry.name = "Harry"
# harry.language="Java" # It preference first
print(harry.name , harry.language ,harry.salary)

rohan = Employee()
rohan.name = "Rohan roro"
print(rohan.name, rohan.language,rohan.salary)

# Here name is object arttributes and salary and language are class attributes as they directly belong to the class



