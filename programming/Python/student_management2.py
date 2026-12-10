#Now this is a more advanced version of the student management system
student = []
while True:
    name = str(input("Enter the student name:"))
    if name.lower() == "exit":
            break
    course = str(input("Enter the student course:"))
    year = int (input("Enter the student year:"))
    math = float(input("Enter the marks obtained in Math:"))
    english = float(input("Enter the marks obtained in English:"))
    computer = float(input("Enter the marks obtained in computer:"))
    total = english + computer + math
    average = total/3
    if average >= 80:
        grade = "A"
    elif average >= 65:
        grade = "B"
    elif average >= 50:
        grade = "C"
    elif average >= 35:
        grade = "D"
    else:
        grade = "F"
    student.append({
        "name": name,
        "course": course,
        "year": year,
        "math": math,
        "english": english,
        "computer": computer,
        "total": total,
        "average": average,
        "grade": grade
    })
    print(f"This is the display of the students perfomance")
    for s in student:
        print(f"Name: {s['name']},\nCourse: {s['course']},\nYear: {s['year']}, \nGrade: {s['grade']}")