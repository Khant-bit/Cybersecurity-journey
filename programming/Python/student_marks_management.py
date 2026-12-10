#From the basics now i am introducing data management
#I am developing a simple python program that is allowing a user to enter student information, record marks,calculate averages and determine academic performance
name = str(input("Enter the student name:"))
course = str(input("Enter the student course "))
math = float(input("Enter the marks obtained Math:"))
english = float(input("Enter the marks obtained in English:"))
total = math + english
average = total/2
print(f"{name} of course {course}")
if average >= 80:
    print(f"A - Excellent")
elif average >= 65:
    print(f"B - Good")
elif average >= 45:
    print(f"C - Average")    
elif average >= 35:
    print(f"D - Pass")
else:
    print(f"resit")    