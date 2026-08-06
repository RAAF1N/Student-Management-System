from database import load_students, save_students
from Display_Student import display_students
from Search_Student import search_student
from database import load_students, save_students
from Add_Student import add_student
from Update_Student import update_student
from Delete_Student import delete_student
from Sort_Student import sort_students

students = load_students()

while True:

    print("\n===== MENU =====")
    print("1. Display all students")
    print("2. Search student")
    print("3. Add student")
    print("4. Update student")
    print("5. Delete student")
    print("6. Sort by CGPA")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        display_students(students)

    elif choice == "2":
        search_student(students)

    elif choice == "3":
        add_student(students)

    elif choice == "4":
        update_student(students)

    elif choice == "5":
        delete_student(students)

    elif choice == "6":
        sort_students(students)

    elif choice == "7":
        save_students(students)
        print("Goodbye!")
        break

    else:
        print("Invalid choice.")