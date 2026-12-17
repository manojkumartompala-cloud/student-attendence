# ============================================================
#              STUDENT GRADE CALCULATOR
# ============================================================

# Tuple: Stores fixed subject names
SUBJECTS = ("Python", "Mathematics", "English", "Physics", "Data Analytics")

# Dictionary: Stores all student records
students = {}


# ------------------------------------------------------------
# FUNCTION 1: Calculate grade based on average marks
# ------------------------------------------------------------
def calculate_grade(average):

    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "F"


# ------------------------------------------------------------
# FUNCTION 2: Calculate student results
# ------------------------------------------------------------
def calculate_result(marks):

    total = sum(marks)
    average = total / len(marks)

    highest = max(marks)
    lowest = min(marks)

    grade = calculate_grade(average)

    if lowest >= 40:
        status = "PASS"
    else:
        status = "FAIL"

    return total, average, highest, lowest, grade, status


# ------------------------------------------------------------
# FUNCTION 3: Add a new student
# ------------------------------------------------------------
def add_student():

    roll_no = input("\nEnter Student Roll Number: ").strip()

    if roll_no in students:
        print("Student already exists!")
        return

    name = input("Enter Student Name: ").strip()

    if name == "":
        print("Name cannot be empty!")
        return

    marks = []

    print("\nEnter marks for each subject (0-100):")

    # For loop: Collect marks subject by subject
    for subject in SUBJECTS:

        while True:

            try:
                mark = float(input(f"Enter {subject} marks: "))

                if 0 <= mark <= 100:
                    marks.append(mark)
                    break
                else:
                    print("Marks must be between 0 and 100.")

            except ValueError:
                print("Please enter a valid number.")

    # Dictionary: Store student information
    students[roll_no] = {
        "name": name,
        "marks": marks
    }

    print("\nStudent added successfully!")


# ------------------------------------------------------------
# FUNCTION 4: Display individual student result
# ------------------------------------------------------------
def display_student():

    roll_no = input("\nEnter Roll Number: ").strip()

    if roll_no not in students:
        print("Student not found!")
        return

    student = students[roll_no]

    name = student["name"]
    marks = student["marks"]

    total, average, highest, lowest, grade, status = calculate_result(marks)

    print("\n========== STUDENT RESULT ==========")

    print("Roll Number :", roll_no)
    print("Name        :", name)

    print("\nSubject-wise Marks:")

    # Loop through tuple and list together
    for i in range(len(SUBJECTS)):
        print(f"{SUBJECTS[i]:20} : {marks[i]}")

    print("------------------------------------")
    print("Total Marks :", total, "/", len(SUBJECTS) * 100)
    print("Average     :", round(average, 2))
    print("Highest     :", highest)
    print("Lowest      :", lowest)
    print("Grade       :", grade)
    print("Result      :", status)
    print("====================================")


# ------------------------------------------------------------
# FUNCTION 5: Display all students
# ------------------------------------------------------------
def display_all_students():

    if len(students) == 0:
        print("\nNo student records available!")
        return

    print("\n================ ALL STUDENTS ================")

    print(f"{'Roll No':12}{'Name':20}{'Average':12}{'Grade':10}{'Status'}")

    print("-" * 65)

    # Dictionary loop
    for roll_no, student in students.items():

        marks = student["marks"]

        total, average, highest, lowest, grade, status = calculate_result(marks)

        print(f"{roll_no:12}{student['name']:20}{average:<12.2f}{grade:10}{status}")

    print("=" * 65)


# ------------------------------------------------------------
# FUNCTION 6: Class performance analysis
# ------------------------------------------------------------
def class_analysis():

    if len(students) == 0:
        print("\nNo student records available!")
        return

    averages = []

    # Collect every student's average
    for student in students.values():

        result = calculate_result(student["marks"])
        averages.append(result[1])

    class_average = sum(averages) / len(averages)

    highest_average = max(averages)
    lowest_average = min(averages)

    passed = 0
    failed = 0

    # Count pass and fail students
    for average in averages:

        if average >= 40:
            passed += 1
        else:
            failed += 1

    total_students = len(students)

    pass_percentage = (passed / total_students) * 100

    print("\n========== CLASS PERFORMANCE ==========")

    print("Total Students :", total_students)
    print("Class Average  :", round(class_average, 2))
    print("Highest Average:", highest_average)
    print("Lowest Average :", lowest_average)
    print("Passed         :", passed)
    print("Failed         :", failed)
    print("Pass Percentage:", round(pass_percentage, 2), "%")

    print("=======================================")


# ------------------------------------------------------------
# FUNCTION 7: Find the class topper
# ------------------------------------------------------------
def find_topper():

    if len(students) == 0:
        print("\nNo student records available!")
        return

    topper_roll = ""
    topper_average = -1

    for roll_no, student in students.items():

        result = calculate_result(student["marks"])
        average = result[1]

        if average > topper_average:
            topper_average = average
            topper_roll = roll_no

    topper = students[topper_roll]

    print("\n========== CLASS TOPPER ==========")
    print("Roll Number :", topper_roll)
    print("Name        :", topper["name"])
    print("Average     :", round(topper_average, 2))
    print("Grade       :", calculate_grade(topper_average))
    print("==================================")


# ------------------------------------------------------------
# FUNCTION 8: Delete a student record
# ------------------------------------------------------------
def delete_student():

    roll_no = input("\nEnter Roll Number to delete: ").strip()

    if roll_no in students:

        del students[roll_no]

        print("Student record deleted successfully!")

    else:
        print("Student not found!")


# ------------------------------------------------------------
# MAIN PROGRAM: Menu-driven application
# ------------------------------------------------------------

def main():

    while True:

        print("\n")
        print("========================================")
        print("       STUDENT GRADE CALCULATOR")
        print("========================================")

        print("1. Add Student")
        print("2. Display Student Result")
        print("3. Display All Students")
        print("4. Class Performance Analysis")
        print("5. Find Class Topper")
        print("6. Delete Student")
        print("7. Exit")

        print("========================================")

        choice = input("Enter your choice (1-7): ")

        if choice == "1":

            add_student()

        elif choice == "2":

            display_student()

        elif choice == "3":

            display_all_students()

        elif choice == "4":

            class_analysis()

        elif choice == "5":

            find_topper()

        elif choice == "6":

            delete_student()

        elif choice == "7":

            print("\nThank you for using Student Grade Calculator!")
            break

        else:

            print("\nInvalid choice! Please select between 1 and 7.")


# Start the application
main()