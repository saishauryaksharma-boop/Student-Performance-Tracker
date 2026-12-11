
print("====================================")
print("     STUDENT PERFORMANCE TRACKER")
print("             VERSION 2.0")
print("====================================")

import json
import os

if os.path.exists("students.json"):
    with open("students.json", "r") as file:
        students = json.load(file)
else:
    students = []


def add_student():
    student_name = input("Enter student name: ")

    print("\nEnter marks out of 100")

    subjects = ["maths", "physics", "chemistry", "english", "computer_science"]
    marks = {}

    for subject in subjects:
        while True:
            try:
                score = float(input(f"{subject.replace('_', ' ').title()} marks (0-100): "))
                if 0 <= score <= 100:
                    marks[subject] = score
                    break
                print("Invalid marks! Enter marks between 0 and 100.")
            except ValueError:
                print("Please enter a number.")

    total = sum(marks.values())
    average = total / 5

    if average >= 90:
        grade = "A+"
    elif average >= 80:
        grade = "A"
    elif average >= 70:
        grade = "B"
    elif average >= 60:
        grade = "C"
    elif average >= 50:
        grade = "D"
    else:
        grade = "Needs Improvement"

    student = {
        "name": student_name,
        **marks,
        "total": total,
        "average": average,
        "grade": grade
    }

    students.append(student)

    with open("students.json", "w") as file:
        json.dump(students, file, indent=4)

    print("\nStudent added successfully!")


def view_class_report():
    print("\n====================================")
    print("          CLASS REPORT")
    print("====================================")

    if not students:
        print("No student records available.")
        return

    for student in students:
        print("\nStudent Name:", student["name"])
        print("Total Marks:", student["total"], "/ 500")
        print("Average:", student["average"])
        print("Grade:", student["grade"])
        print("------------------------------------")


def view_statistics():
    print("\n========== CLASS STATISTICS ==========")

    if students:
        class_average = sum(student["average"] for student in students) / len(students)

        print("Overall Class Average:", round(class_average, 2))
        print("Highest Average:", max(student["average"] for student in students))
        print("Lowest Average:", min(student["average"] for student in students))
    else:
        print("No student records available.")

    print("======================================")

def find_topper():
    if students:
        topper = max(students, key=lambda student: student["average"])

        print("\n========== CLASS TOPPER ==========")
        print("Topper Name:", topper["name"])
        print("Topper Average:", topper["average"])
        print("Topper Grade:", topper["grade"])
        print("==================================")
    else:
        print("No topper available.")



def export_class_report():
    with open("class_report.txt", "w") as file:
        file.write("STUDENT PERFORMANCE REPORT\n")
        file.write("===========================\n\n")

        for student in students:
            file.write("Student Name: " + student["name"] + "\n")
            file.write("Total Marks: " + str(student["total"]) + "/500\n")
            file.write("Average: " + str(student["average"]) + "\n")
            file.write("Grade: " + student["grade"] + "\n")
            file.write("---------------------------\n")

        if students:
            class_average = sum(
                student["average"] for student in students
            ) / len(students)

            file.write("\nClass Average: " + str(round(class_average, 2)) + "\n")
            file.write("Highest Average: " + str(max(s["average"] for s in students)) + "\n")
            file.write("Lowest Average: " + str(min(s["average"] for s in students)) + "\n")
        else:
            file.write("No student records available.\n")

    print("Class report exported successfully!")

def subject_toppers():
    print("\n========== SUBJECT-WISE TOPPERS ==========")

    subjects = {
        "Maths": "maths",
        "Physics": "physics",
        "Chemistry": "chemistry",
        "English": "english",
        "Computer Science": "computer_science"
    }

    for subject_name, subject_key in subjects.items():
        eligible_students = [
            student for student in students
            if subject_key in student
        ]

        if eligible_students:
            topper = max(
                eligible_students,
                key=lambda student: student[subject_key]
            )

            print("\nSubject:", subject_name)
            print("Topper:", topper["name"])
            print("Highest Marks:", topper[subject_key])
        else:
            print("\nNo marks available for", subject_name)



def subject_averages():
    print("\n========== SUBJECT-WISE CLASS AVERAGES ==========")

    subjects = {
        "Maths": "maths",
        "Physics": "physics",
        "Chemistry": "chemistry",
        "English": "english",
        "Computer Science": "computer_science"
    }

    for subject_name, subject_key in subjects.items():
        eligible_students = [
            student for student in students
            if subject_key in student
        ]

        if eligible_students:
            subject_average = sum(
                student[subject_key] for student in eligible_students
            ) / len(eligible_students)

            print("\nSubject:", subject_name)
            print("Class Average:", round(subject_average, 2))
        else:
            print("\nNo marks available for", subject_name)


def rank_students():
    print("\n========== STUDENTS RANKED BY AVERAGE ==========")

    if students:
        ranked_students = sorted(
            students,
            key=lambda student: student["average"],
            reverse=True
        )

        for position, student in enumerate(ranked_students, start=1):
            print(
                position,
                student["name"],
                "- Average:",
                student["average"]
            )
    else:
        print("No student records available.")


def search_student():
    print("\n========== STUDENT SEARCH ==========")

    search_name = input("Enter student name to search: ")

    for student in students:
        if student["name"].lower() == search_name.lower():
            print("\nStudent Found!")
            print("Name:", student["name"])
            print("Total Marks:", student["total"])
            print("Average:", student["average"])
            print("Grade:", student["grade"])
            return

    print("Student not found!")


def update_student():
    print("\n========== UPDATE STUDENT MARKS ==========")

    update_name = input("Enter student name to update: ")

    for student in students:
        if student["name"].lower() == update_name.lower():
            print("Student found:", student["name"])

            new_average = float(input("Enter new average marks (0-100): "))

            if not 0 <= new_average <= 100:
                print("Invalid average! Enter marks between 0 and 100.")
                return

            student["average"] = new_average
            student["total"] = new_average * 5

            if new_average >= 90:
                student["grade"] = "A+"
            elif new_average >= 80:
                student["grade"] = "A"
            elif new_average >= 70:
                student["grade"] = "B"
            elif new_average >= 60:
                student["grade"] = "C"
            elif new_average >= 50:
                student["grade"] = "D"
            else:
                student["grade"] = "Needs Improvement"

            with open("students.json", "w") as file:
                json.dump(students, file, indent=4)

            print("Student record updated successfully!")
            return

    print("Student not found!")


def delete_student():
    print("\n========== DELETE STUDENT RECORD ==========")

    delete_name = input("Enter student name to delete: ")

    for student in students:
        if student["name"].lower() == delete_name.lower():
            students.remove(student)

            with open("students.json", "w") as file:
                json.dump(students, file, indent=4)

            print("Student record deleted successfully!")
            return

    print("Student not found!")

def show_performance_chart():
    import matplotlib.pyplot as plt

    if not students:
        print("No student records available to display.")
        return

    names = [student["name"] for student in students]
    averages = [student["average"] for student in students]

    plt.figure(figsize=(9, 5))
    plt.bar(names, averages)

    plt.title("Student Performance Comparison")
    plt.xlabel("Students")
    plt.ylabel("Average Marks")
    plt.ylim(0, 100)

    plt.tight_layout()
    plt.show()


def login():
    print("\n========== STUDENT TRACKER LOGIN ==========")

    correct_username = input("Set your username: ")
    correct_password = input("Set your password: ")

    for attempt in range(3):
        username = input("Enter username: ")
        password = input("Enter password: ")

        if username == correct_username and password == correct_password:
            print("\nLogin successful! Welcome.")
            return True
        else:
            print("\nIncorrect username or password.")

    print("\nToo many failed attempts. Access denied.")
    return False

def main_menu():
    while True:
        print("\n========== STUDENT PERFORMANCE TRACKER ==========")
        print("1. Add Student")
        print("2. View Class Report")
        print("3. View Class Statistics")
        print("4. Find Class Topper")
        print("5. Subject-wise Toppers")
        print("6. Subject-wise Class Averages")
        print("7. Rank Students")
        print("8. Search Student")
        print("9. Update Student")
        print("10. Delete Student")
        print("11. Show Performance Chart")
        print("12. Export Class Report")
        print("13. Exit")

        choice = input("\nEnter your choice (1-13): ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_class_report()
        elif choice == "3":
            view_statistics()
        elif choice == "4":
            find_topper()
        elif choice == "5":
            subject_toppers()
        elif choice == "6":
            subject_averages()
        elif choice == "7":
            rank_students()
        elif choice == "8":
            search_student()
        elif choice == "9":
            update_student()
        elif choice == "10":
            delete_student()
        elif choice == "11":
            show_performance_chart()
        elif choice == "12":
            export_class_report()
        elif choice == "13":
            print("Thank you for using Student Performance Tracker!")
            break
        else:
            print("Invalid choice! Please enter a number from 1 to 13.")


if login():
    main_menu()
else:
    print("Program closed.")
