"""Menu-driven student management system backed by SQLite."""
import database

database.create_table()


def print_students(record):
    print("=== Student Record ===")
    print(f"Student ID: {record[0]}")
    print(f"Student Name: {record[1]}")
    print(f"Student Age: {record[2]}")
    print(f"Student Course: {record[3]}")

def ask_age(message):
    while True:
        try:
            return int(input(message).strip())

        except ValueError:
            print("Invalid input. Please enter a valid age.")

print("===== Student Management System =====")

while True:
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit \n")

    user_choice = input("Enter your choice: ")

    if user_choice == "1":

        student_id = input("Enter student ID: ")
        if database.get_student(student_id):
            print("Student ID already exists.")
        else:
            student_name =  input("Enter student name: ")
            student_age = ask_age("Enter student age: ")
            student_course = input("Enter student course: ")
            database.add_student(student_id, student_name, student_age, student_course)
            print("Student added successfully.")

    elif user_choice == "2":

        all_students = database.get_all_students()

        if not all_students:
            print("No student record found.")

        else:
            for row in all_students:
                print_students(row)


    elif user_choice == "3":
        student_id = input("Enter Student ID: ")
        student = database.get_student(student_id)

        if student:
            print_students(student)
        else:
            print("Student not found.")

    elif user_choice == "4":

        student_id = input("Enter your student ID: ")
        if database.get_student(student_id):
            print("Choose to what you wanted to update.")
            print("1. Name")
            print("2. Age")
            print("3. Course")

            user_update = input("Enter your choice: ")

            if user_update == "1":
                new_name = input("Enter a new name: ").strip()
                database.update_student(student_id, "name", new_name)
                print("Student name updated successfully.")
            elif user_update == "2":
                new_age = ask_age("Enter a new age: ")
                database.update_student(student_id, "age", new_age)
                print("Student age updated successfully.")
            elif user_update =="3":
                new_course = input("Enter a new course: ")
                database.update_student(student_id, "course", new_course)
                print("Student course updated successfully.")
            else:
                print("Invalid choice. Please try again.")

        else:
            print("Student ID does not exist.")

    elif user_choice == "5":

        student_id = input("Enter your student ID: ")
        if database.get_student(student_id):
            student_del = input(
                "Are you sure you want to delete this student? "
                "(Enter 'Yes' to confirm or 'No' to cancel): "
            ).strip().lower()

            if student_del == "yes":
                database.delete_student(student_id)
                print("Student deleted successfully.")
            elif student_del == "no":
                print("Canceled.")
            else:
                print("Invalid confirmation. Please enter Yes or No.")
        else:
            print("Student ID does not exist.")

    elif user_choice == "6":
        print("Exiting Student Management System.")
        break

    else:
        print("Invalid choice. Please try again.")