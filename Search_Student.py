def search_student(students):
    sid = input("Enter student ID: ")

    for student in students:
        if student["Student_ID"] == sid:
            print("\nStudent found")
            print(
                f"ID: {student['Student_ID']}, "
                f"Name: {student['Name']}, "
                f"Department: {student['Department']}, "
                f"CGPA: {student['CGPA']}"
            )
            return

    print("Student not found.")