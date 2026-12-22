name = str(input("Enter name:"))
location = str(input("Enter Location"))
age = int(input("Enter the age:"))
def display_info(name, location,age):
    return print(f"Name:{name} \nLocation:{location} \nage:{age}")
display_info(name, location,age)  
#Building a class
class StudentDetails:
    def _init_(self,name,location,age):
        self.name =name
        self.location = location
        self.age = age
StudentDetails.__name__
print(type(StudentDetails))
print("khant".capitalize)