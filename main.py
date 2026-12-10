import csv
import os
import numpy as np

# Project Configuration

FILE_NAME = "students.csv"

SUBJECTS = [
    "Python",
    "Mathematics",
    "DataScience",
    "ComputerNetworks",
    "PowerBI"
]


# Create CSV File

def create_file():

    if not os.path.exists(FILE_NAME):

        with open(FILE_NAME, "w", newline="") as file:

            writer = csv.writer(file)

            writer.writerow(
                ["Roll_No", "Name"] + SUBJECTS
            )


# Load Student Records

def load_students():

    students = []

    try:

        with open(FILE_NAME, "r", newline="") as file:

            reader = csv.DictReader(file)

            for row in reader:

                try:

                    student = {
                        "roll": row["Roll_No"],
                        "name": row["Name"],
                        "marks": [
                            int(row[subject])
                            for subject in SUBJECTS
                        ]
                    }

                    if len(student["marks"]) == 5 and all(
                        0 <= mark <= 100
                        for mark in student["marks"]
                    ):
                        students.append(student)

                    else:
                        print("Invalid record skipped.")

                except (ValueError, KeyError, TypeError):
                    print("Corrupted record skipped.")

    except FileNotFoundError:

        print("Student file not found.")

    except PermissionError:

        print("Permission denied while reading file.")

    return students


# Save Student Records

def save_students(students):

    try:

        with open(FILE_NAME, "w", newline="") as file:

            writer = csv.writer(file)

            writer.writerow(
                ["Roll_No", "Name"] + SUBJECTS
            )

            for student in students:

                writer.writerow(
                    [
                        student["roll"],
                        student["name"]
                    ] + student["marks"]
                )

        print("Data saved successfully!")

    except (OSError, PermissionError) as error:

        print("File saving error:", error)


# Add New Student

def add_student(students):

    try:

        roll = input("Enter Roll Number: ").strip()

        if not roll:
            print("Roll Number cannot be empty.")
            return

        for student in students:

            if student["roll"] == roll:

                print("Roll Number already exists!")
                return

        name = input("Enter Student Name: ").strip()

        if not name:
            print("Name cannot be empty.")
            return

        marks = []

        for subject in SUBJECTS:

            mark = int(
                input(f"Enter {subject} Marks (0-100): ")
            )

            if mark < 0 or mark > 100:

                print("Marks must be between 0 and 100.")
                return

            marks.append(mark)

        student = {
            "roll": roll,
            "name": name,
            "marks": marks
        }

        students.append(student)

        save_students(students)

        print("Student Added Successfully!")

    except ValueError:

        print("Invalid Input! Enter numeric marks.")

    except KeyboardInterrupt:

        print("\nInput cancelled.")


# Display All Students

def display_students(students):

    if not students:

        print("No Student Records Found.")
        return

    print("\n------ STUDENT RECORDS ------")

    for student in students:

        total = sum(student["marks"])

        percentage = total / len(SUBJECTS)

        print("\nRoll Number:", student["roll"])

        print("Name:", student["name"])

        print("Subject Marks:", student["marks"])

        print("Total Marks:", total)

        print("Percentage:", round(percentage, 2), "%")


# Search Student

def search_student(students):

    roll = input("Enter Roll Number to Search: ").strip()

    for student in students:

        if student["roll"] == roll:

            print("\nStudent Found!")

            print("Name:", student["name"])

            print("Marks:", student["marks"])

            return

    print("Student Not Found!")


# Update Student Marks

def update_student(students):

    roll = input("Enter Roll Number to Update: ").strip()

    for student in students:

        if student["roll"] == roll:

            try:

                marks = []

                for subject in SUBJECTS:

                    mark = int(
                        input(f"Enter New {subject} Marks: ")
                    )

                    if mark < 0 or mark > 100:

                        print("Marks must be between 0 and 100.")
                        return

                    marks.append(mark)

                student["marks"] = marks

                save_students(students)

                print("Student Marks Updated Successfully!")

                return

            except ValueError:

                print("Please Enter Valid Marks.")

                return

    print("Student Not Found!")


# Delete Student Record

def delete_student(students):

    roll = input("Enter Roll Number to Delete: ").strip()

    for student in students:

        if student["roll"] == roll:

            students.remove(student)

            save_students(students)

            print("Student Record Deleted Successfully!")

            return

    print("Student Not Found!")


# Student Marks Analysis Using NumPy

def analyze_students(students):

    if not students:

        print("No Data Available for Analysis.")

        return

    marks_array = np.array(
        [student["marks"] for student in students]
    )

    total_marks = np.sum(marks_array, axis=1)

    percentages = total_marks / len(SUBJECTS)

    print("\n------ STUDENT ANALYSIS ------")

    print("Total Students:", len(students))

    print("Class Average:", round(np.mean(percentages), 2), "%")

    print("Highest Percentage:", round(np.max(percentages), 2), "%")

    print("Lowest Percentage:", round(np.min(percentages), 2), "%")

    highest_index = np.argmax(percentages)

    lowest_index = np.argmin(percentages)

    print(
        "Topper:",
        students[highest_index]["name"]
    )

    print(
        "Lowest Scorer:",
        students[lowest_index]["name"]
    )

    print("\nSubject-wise Average Marks:")

    for i, subject in enumerate(SUBJECTS):

        average = np.mean(marks_array[:, i])

        print(subject, ":", round(average, 2))

    passed = np.all(marks_array >= 40, axis=1)

    print("\nPassed Students:", np.count_nonzero(passed))

    print("Failed Students:", len(students) - np.count_nonzero(passed))


# Main Menu

def main():

    create_file()

    students = load_students()

    while True:

        print("\n================================")

        print(" STUDENT MARKS MANAGEMENT SYSTEM ")

        print("================================")

        print("1. Add Student")

        print("2. Display Students")

        print("3. Search Student")

        print("4. Update Student Marks")

        print("5. Delete Student")

        print("6. Analyze Student Marks")

        print("7. Exit")

        try:

            choice = int(input("\nEnter Your Choice: "))

            if choice == 1:

                add_student(students)

            elif choice == 2:

                display_students(students)

            elif choice == 3:

                search_student(students)

            elif choice == 4:

                update_student(students)

            elif choice == 5:

                delete_student(students)

            elif choice == 6:

                analyze_students(students)

            elif choice == 7:

                print("Thank You for Using the System!")

                break

            else:

                print("Invalid Choice! Try Again.")

        except ValueError:

            print("Please Enter a Valid Menu Number.")

        except (EOFError, KeyboardInterrupt):

            print("\nProgram Terminated.")

            break


# Program Execution

if __name__ == "__main__":

    main()
