def delete_student(students):
    sid = input("Enter ID: ")

    for student in students:
        if student["Student_ID"] == sid:
            students.remove(student)
            print("Deleted successfully.")
            return

    print("Student not found.")