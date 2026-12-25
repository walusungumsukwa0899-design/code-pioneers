
students = []

# 1. FUNCTION TO GET STUDENT DETAILS

def get_student_details():

    name = input("Enter full name: ")
    
    age = int(input("Enter age: "))

    courses = {}

    for i in range(3):

        course = input("Enter course name: ")

        mark = float(input("Enter mark for " + course + ": "))

        courses[course] = mark

    return {
        "name": name,
        "age": age,
        "courses": courses
    }


# 2. FUNCTION TO SEARCH FOR A STUDENT

def find_student(student_id):

    for student in students:

        if student["id"] == student_id:
            return student

    return None


# 3. FUNCTION TO ADD A STUDENT

def add_student():

    student_id = input("Enter student ID: ")

    if find_student(student_id) is not None:
        print("Student ID already exists!")
        return

    details = get_student_details()

    details["id"] = student_id

    students.append(details)

    print("Student added successfully!")


# 4. FUNCTION TO VIEW ALL STUDENTS

def view_students():

    if len(students) == 0:
        print("No students registered!")
        return

    for student in students:

        print("\nStudent ID:", student["id"])
        print("Name:", student["name"])
        print("Age:", student["age"])

        for course, mark in student["courses"].items():

            print(course, ":", mark)

        print("------------------------")


# 5. FUNCTION TO SEARCH BY STUDENT ID

def search_student():

    student_id = input("Enter student ID: ")

    student = find_student(student_id)

    if student is not None:

        print("\nStudent found!")
        print("ID:", student["id"])
        print("Name:", student["name"])
        print("Age:", student["age"])
        print("Courses:", student["courses"])

    else:
        print("Student not found!")


# 6. FUNCTION TO UPDATE STUDENT INFORMATION

def update_student():

    student_id = input("Enter student ID: ")

    student = find_student(student_id)

    if student is not None:

        print("Enter new student information:")

        details = get_student_details()

        student["name"] = details["name"]
        student["age"] = details["age"]
        student["courses"] = details["courses"]

        print("Student updated successfully!")

    else:
        print("Student not found!")


# 7. FUNCTION TO DELETE A STUDENT

def delete_student():

    student_id = input("Enter student ID: ")

    student = find_student(student_id)

    if student is not None:

        students.remove(student)

        print("Student deleted successfully!")

    else:
        print("Student not found!")


# 8. FUNCTION TO CALCULATE AVERAGE

def calculate_average(student):

    marks = student["courses"].values()

    average = sum(marks) / len(student["courses"])

    return average


def student_average():

    student_id = input("Enter student ID: ")

    student = find_student(student_id)

    if student is not None:

        average = calculate_average(student)

        print("Student:", student["name"])
        print("Average:", round(average, 2))

    else:
        print("Student not found!")


# 9. FUNCTION TO FIND HIGHEST AVERAGE

def highest_average():

    if len(students) == 0:
        print("No students registered!")
        return

    highest_student = students[0]

    for student in students:

        if calculate_average(student) > calculate_average(highest_student):

            highest_student = student

    print("Student with highest average:")
    print("Name:", highest_student["name"])
    print("ID:", highest_student["id"])
    print("Average:", round(calculate_average(highest_student), 2))


# 10. FUNCTION TO SAVE RECORDS TO A FILE

def save_records():

    try:

        with open("students.txt", "w") as file:

            for student in students:

                line = student["id"] + "|" + student["name"] + "|" + str(student["age"])

                for course, mark in student["courses"].items():

                    line += "|" + course + "|" + str(mark)

                file.write(line + "\n")

        print("Records saved successfully!")

    except OSError:
        print("Error saving records!")


# 11. FUNCTION TO LOAD RECORDS FROM A FILE

def load_records():

    try:

        loaded_students = []

        with open("students.txt", "r") as file:

            for line in file:

                data = line.strip().split("|")

                if len(data) != 9:
                    continue

                student = {
                    "id": data[0],
                    "name": data[1],
                    "age": int(data[2]),
                    "courses": {
                        data[3]: float(data[4]),
                        data[5]: float(data[6]),
                        data[7]: float(data[8])
                    }
                }

                loaded_students.append(student)

        students.clear()
        students.extend(loaded_students)

        print("Records loaded successfully!")

    except FileNotFoundError:
        print("No saved records found!")

    except (ValueError, OSError):
        print("Error loading records!")


# 12. MAIN MENU

def main():

    while True:

        print("\n===== STUDENT MANAGEMENT SYSTEM =====")

        print("1. Add a student")
        print("2. View all students")
        print("3. Search by student ID")
        print("4. Update student information")
        print("5. Delete a student")
        print("6. Calculate student's average")
        print("7. Find student with highest average")
        print("8. Save records to a file")
        print("9. Load records from a file")
        print("10. Exit")

        choice = input("Enter your choice: ")

        try:

            if choice == "1":
                add_student()

            elif choice == "2":
                view_students()

            elif choice == "3":
                search_student()

            elif choice == "4":
                update_student()

            elif choice == "5":
                delete_student()

            elif choice == "6":
                student_average()

            elif choice == "7":
                highest_average()

            elif choice == "8":
                save_records()

            elif choice == "9":
                load_records()

            elif choice == "10":
                print("Thank you for using the system!")
                break

            else:
                print("Invalid choice! Try again.")

        except ValueError:
            print("Invalid input! Please enter the correct information.")


# START THE PROGRAM

main()
