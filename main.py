
import csv
import os

# Initial Student Records
students = [
    {
        "roll_no": 1101,
        "Name": "Rohit",
        "Branch": "Data Science",
        "Python": 89,
        "SQL": 85,
        "Excel": 98,
        "PowerBi": 99
    },
    {
        "roll_no": 1102,
        "Name": "Mohit",
        "Branch": "Data Science",
        "Python": 81,
        "SQL": 89,
        "Excel": 94,
        "PowerBi": 96
    }
]

subjects = ["Python", "SQL", "Excel", "PowerBi"]

FILE_NAME = "students.csv"


# Save Student Records
def save_students():
    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["roll_no", "Name", "Branch"] + subjects
        )
        writer.writeheader()
        writer.writerows(students)


# Load Student Records
def load_students():
    global students

    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            reader = csv.DictReader(file)
            students = []

            for row in reader:
                row["roll_no"] = int(row["roll_no"])

                for subject in subjects:
                    row[subject] = int(row[subject])

                students.append(row)


# Calculate Total Marks
def total_marks(student):
    return sum(student[sub] for sub in subjects)


# Calculate Average
def average(student):
    return total_marks(student) / len(subjects)


# Calculate Percentage
def percentage(student):
    return (total_marks(student) / 400) * 100


# Check Result
def check_result(student):
    for subject in subjects:
        if student[subject] < 40:
            return "Fail"

    return "Pass"


# Calculate Grade
def grade(student):
    if check_result(student) == "Fail":
        return "F"

    avg = average(student)

    if avg >= 90:
        return "A+"
    elif avg >= 80:
        return "A"
    elif avg >= 70:
        return "B+"
    elif avg >= 60:
        return "B"
    elif avg >= 50:
        return "C"
    elif avg >= 40:
        return "D"
    else:
        return "F"


# Display One Student
def display_student(student):
    print("\n" + "=" * 40)
    print("       STUDENT PERFORMANCE RECORD")
    print("=" * 40)

    print("Roll Number:", student["roll_no"])
    print("Name:", student["Name"])
    print("Branch:", student["Branch"])

    for subject in subjects:
        print(subject + " Marks:", student[subject])

    print("-" * 40)
    print("Total Marks:", total_marks(student))
    print("Average:", round(average(student), 2))
    print("Percentage:", round(percentage(student), 2), "%")
    print("Result:", check_result(student))
    print("Grade:", grade(student))
    print("=" * 40)


# Add New Student
def add_student():
    print("\n--- Add New Student ---")

    roll_no = int(input("Enter Roll Number: "))

    for student in students:
        if student["roll_no"] == roll_no:
            print("Roll Number Already Exists!")
            return

    name = input("Enter Student Name: ")
    branch = input("Enter Branch: ")

    new_student = {
        "roll_no": roll_no,
        "Name": name,
        "Branch": branch
    }

    for subject in subjects:
        marks = int(input(f"Enter {subject} Marks: "))

        if marks < 0 or marks > 100:
            print("Marks must be between 0 and 100!")
            return

        new_student[subject] = marks

    students.append(new_student)
    save_students()

    print("Student Added Successfully!")


# Display All Students
def display_all_students():
    if not students:
        print("No Student Records Found!")
        return

    for student in students:
        display_student(student)


# Search Student
def search_student():
    roll_no = int(input("Enter Roll Number: "))

    for student in students:
        if student["roll_no"] == roll_no:
            display_student(student)
            return

    print("Student Not Found!")


# Update Student Marks
def update_student():
    roll_no = int(input("Enter Roll Number: "))

    for student in students:
        if student["roll_no"] == roll_no:

            print("\nStudent Found:", student["Name"])

            print("1. Update Python Marks")
            print("2. Update SQL Marks")
            print("3. Update Excel Marks")
            print("4. Update PowerBi Marks")
            print("5. Update All Marks")

            choice = input("Enter Your Choice: ")

            if choice in ["1", "2", "3", "4"]:
                subject = subjects[int(choice) - 1]

                marks = int(input(f"Enter New {subject} Marks: "))

                if 0 <= marks <= 100:
                    student[subject] = marks
                else:
                    print("Invalid Marks!")
                    return

            elif choice == "5":
                for subject in subjects:
                    marks = int(input(f"Enter {subject} Marks: "))

                    if not 0 <= marks <= 100:
                        print("Invalid Marks!")
                        return

                    student[subject] = marks
            else:
                print("Invalid Choice!")
                return

            save_students()
            print("Student Record Updated Successfully!")
            return

    print("Student Not Found!")


# Delete Student
def delete_student():
    roll_no = int(input("Enter Roll Number: "))

    for student in students:
        if student["roll_no"] == roll_no:
            students.remove(student)
            save_students()

            print("Student Record Deleted Successfully!")
            return

    print("Student Not Found!")


# Find Class Topper
def find_topper():
    if not students:
        print("No Student Records Found!")
        return

    topper = max(students, key=percentage)

    print("\nClass Topper:")
    display_student(topper)


# Sort Students by Percentage
def sort_students():
    if not students:
        print("No Student Records Found!")
        return

    sorted_students = sorted(
        students,
        key=percentage,
        reverse=True
    )

    print("\n--- Students Ranking ---")

    for rank, student in enumerate(sorted_students, start=1):
        print(
            rank,
            student["Name"],
            "-",
            round(percentage(student), 2),
            "%"
        )


# Main Menu
def main():

    load_students()

    while True:

        print("\n")
        print("=" * 45)
        print("     STUDENT PERFORMANCE RECORD SYSTEM")
        print("=" * 45)

        print("1. Add New Student")
        print("2. Display All Students")
        print("3. Search Student")
        print("4. Update Student Marks")
        print("5. Delete Student")
        print("6. Find Class Topper")
        print("7. Sort Students by Percentage")
        print("8. Exit")

        print("=" * 45)

        choice = input("Enter Your Choice: ")

        if choice == "1":
            add_student()

        elif choice == "2":
            display_all_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            update_student()

        elif choice == "5":
            delete_student()

        elif choice == "6":
            find_topper()

        elif choice == "7":
            sort_students()

        elif choice == "8":
            print("Thank You For Using Student Performance System!")
            break

        else:
            print("Invalid Choice! Please Try Again.")


# Run Project
if __name__ == "__main__":
    main()
