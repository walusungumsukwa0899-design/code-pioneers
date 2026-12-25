#1.ADDING STUDENTS TO THE LIST n

def addstudent():

    print("\n ===========ADD NEW STUDENTS=======")

    #COLLECTING INFORMATION
    studentID = input("Enter studentid number: ")
    name = input("Enter fullname: ")

    while True:

        try:

            age = int(input("Enter Age: "))

            if age > 0:
                break

            else:
                print("Age must be greater than zero")

        except ValueError:
            print("please enter a valid age number!")


    course = input("Enter coursename: ")

    #COLLECTING MARKS
    marks = []

    for i in range (1, 4):
        mark = float(input(f"Enter the mark {i}: "))
        marks.append(mark)

    #FINDING THE TOTAL
    total = 0

    for i in marks:
        total += i

    average = total /len(marks)

    #CREATE STUDENT DICTIONARY
    student = {"ID": studentID, "name": name, "age": age, "course": course, "marks": marks, "average": average}

    #ADD THE DICTIONARY TO STUDENT LIST
    students.append(student)

    print("\nstudent added successfully")
    print("Student Id: ", student["ID"])
    print("Student Name: ", student["name"])
    print("Age: ", student["age"])
    print("Student Average: ", student["average"])

    #VIEWING STUDENTS
def viewstudent():

    print("\n========ALL STUDENTS=========")
          
    if len(students) == 0:
        print("No student record found\n")
        return 

    for student in students:

        print("StudentId: ", student["ID"])
        print("Student name: ", student["name"])
        print("student age: ", student["age"])
        print("Marks: ", student["marks"])
        print("student: ", student["average"],"\n")

   #SEARCHING STUDENTS
def searchstudents():

    print("\n========SEARCH STUDENTS==========")


    searchid = input("Enter studentid: ") 
    found = False

    for student in students:

        if student["ID"] == searchid:

            print("Student found\n")
            print("\nStudentId: ", student["ID"])
            print("Student name: ", student["name"])
            print("student age: ", student["age"])
            print("Marks: ", student["marks"])
            print("student: ", student["average"])

            found = True
            break


    if found == False:
        print("Student not found")

    #UPDATE STUDENT
def updatestudent():

    print("\n=======UPDATE STUDENT========")

    searchid = input("EnteR studentID: ")
    found = False

    for student in students:

        if student["ID"] == searchid:
            print("Student found")

            new_name = input("Enter new student's name: ")
            new_age = int(input("Enter new age: "))
            new_course = input("Enter name of the course: ")

            student["name"] = new_name
            student["age"] = new_age
            student["course"] = new_course

            print("Student details updated successfully")

            found = True
            break

    if found == False:
        print("No student record found")

#DELETING STUDENT
def deletestudent():

    print("\n==========DELETE STUDENT========")

    searchid = input("Enter studentID: ")
    found = False

    for student in students:

        if student["ID"] == searchid:
            print("student found!")

            print("name: ", student["name"])

            student.remove(student)

            print("Student deleted successfully")

            found = True
            break

    if found == False:
        print("student not found!")

def calculateaverage(marks):
    total = 0

    for i in marks:
        total += i

    average = total/len(marks)

    return average

def highestaverage():

    if len(students) == 0:
        print("No student record was found\n")


    higheststudent = students[0]

    for student in students:

        if student["average"] > higheststudent["average"]:
            higheststudent = student

    print("==========TOP PERFORMING STUDENT========\n")
    print("StudentID: ", higheststudent["ID"])
    print("Student name: ", higheststudent["name"])
    print("average: ", higheststudent["average"])

#SAVING STUDENTS TO A FILE
def savestudent():

    file = open("Student.txt", "w")

    for student in students:

        file.write(f"\n{student['ID']}, {student['name']},{student['age']}, {student['course']},{student['marks']}, {student['average']}")

    file.close()

    print("student saved succefully\n")

def loadstudent():

    try:

        file = open("Student.txt", "r")

        for line in file:

            data = line.strip().split(",")

            if len(data) < 8:
                continue

            marks = [data[4].strip(("[]")),data[5].strip("[]"),data[6].strip("[]")]

            student = {"ID": data[0], "name": data[1], "age": int(data[2]), "course": data[3],"marks": data[4], "average": float(data[5])}

            students.append(student)

        file.close()

        print("Student records loaded successfully")

    except FileNotFoundError:

        print("No saved student record found")

    except ValueError:
        print("Error: Invalid data found in the file")

def countstudent():

    total = len(students)

    print("Total registered student: ", total)

def searchbyCourse():

    course_name = input("Enter the name of the course")

    found = False

    for student in students:

        if student["course"].lower() == course_name.lower():

            print("ID: ",student["ID"])
            print("Name: ", student["name"])
            print("Course: ", student["course"])
            print("Average: ", student["average"])

            print("student found")

            found = True
            break

        if found == False:
            print("coursename not Found")


#CALLING THE FUCTIONS IN LIKE THE MAIN

#LOAD STUDENTS FROM FILES

students = []

loadstudent()

while True:

    print("========STUDENT MANAGEMENT SYSTEM==========\n")

    print("1.Add student")
    print("2.View student")
    print("3.Search student")
    print("4.Update student")
    print("5.Delete student")
    print("6.Load students")
    print("7.Count student")
    print("8.Search by course")
    print("9.Show higheststudentss")
    print("10.Total registered students")
    print("11.Exiting the menu\n")

    choice = input("Enter your choice: ")

    if choice == "1":
        addstudent()

    elif choice == "2":
        viewstudent()

    elif choice == "3":
        searchstudents()

    elif choice == "4":
        updatestudent()

    elif choice == "5":
        deletestudent()

    #elif choice == "6":
    #    savestudent()

    elif choice == "6":
        print("Load students: ", loadstudent())

    elif choice == "7":
        countstudent()

    elif choice == "8":
        searchbyCourse()

    
    elif choice == "9":
        highestaverage()

    elif choice == "10":
        countstudent()

    elif choice == "11":
        savestudent()
        print("exiting the system")
        break

    else:
        print("Invalid input please try again")