def add_student(students):
    sid = input("ID: ")
    name = input("Name: ")
    department = input("Department: ")
    cgpa = input("CGPA: ")

    student = {
        "Student_ID": sid,
        "Name": name,
        "Department": department,
        "CGPA": cgpa,
    }

    students.append(student)

    print("Student added successfully.")