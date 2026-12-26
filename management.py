print( "====Student Management System=====")
print("1.Add a student")
print("2.view all student")
print("3.search by student id")
print("4.update student information")
print("5.Delete a student")
print("6.calculate students average")
print("7.Find student with the largest average")
print("8.Save records to afile")
print("9.Load saved records")
print("10.Exit")

import json
students = []

while True:
 choice = input("Enter your choice :")

 if choice == "1":

    number = int(input("Enter number of student:"))

    for i in range(number):
     
         student_id = input("Enter student id:")

         name = input("Enter student name :")

         age =int (input("Enter student age :"))

         course = input("Enter student course :")

         marks = []

         for j in range(3):
           mark = int(input("Enter marks :"))
           marks.append(mark)

         student = {
        "id": student_id,
        "name":name,
        "age" : age,
        "course": course,
        "mark":marks

    }
 
         students.append(student)
 elif choice == "2":
     print(students)

 elif choice == "3":
    student_id = input("Enter student id to search")
    for i in students:
       if student ["id"] == student_id:
          print(student)
          break
       
 elif choice == "4":
    student_id = input("Enter student id to UPDATE")
    for i in students: 
     if student ["id"] == student_id:
        student["name"] = input("Enter new name:")
        student["age"] = int(input("Enter new age:"))
        student["course"] = input("Enter new course:")
        new_marks = []

        for mark in range(3):
           mark = int(input("Enter new marks:"))
           new_marks.append(mark)

        student["marks"] =new_marks   

 elif choice == "5":      
  student_id = input("Enter student id to delete")
  for i in students:
    if student ["id"] == student_id:
       print(student)
       break

 elif choice == "6": 
    for i in students:
       total = 0

       for mark in ["marks"]:
          total = total = mark
       average = total / 3
       print(average)  

 elif choice == "7":
    for i in students:
           total = 0
    
           for mark in ["marks"]:
              total = total = mark
           average = total / 3

           highest_average = student[0]

           for i in  students:
              if i > student[0]:
                 highest_average = i
                 print(i)

 elif choice == "8":
    with open("students.json","w")as file:
     json.dump(students,file)

 elif choice == "9":     
  with open("students.json","r")as file:
     students=json.load(file)
   

 elif choice == "10":
    print("exit")
    break

       