# __init__() is a special method which is first run as soon as the object is created
# __init__() is also known as constructor

class employee:
    language = "py"
    salary=120000

    def __init__(self,name,language): # Dunder method which is automatically called
        self.name=name
        self.language=language
        print("This is constructor")

    def getinfo(self):
        print(f"The language is {employee.language} and salary is {employee.salary}")
      
e1=employee("Harry","Java")  # Object is created 
print(e1.name,e1.language)
# harry.getinfo()