def display_students(students):
    print("\n===== STUDENT LIST =====")

    for student in students:
        print(
            f"ID: {student['Student_ID']}, "
            f"Name: {student['Name']}, "
            f"Department: {student['Department']}, "
            f"CGPA: {student['CGPA']}"
        )