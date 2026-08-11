def sort_students(students):
    students.sort(
        key=lambda x: float(x["CGPA"]),
        reverse=True,
    )

    print("Students sorted.")