import csv
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_NAME = os.path.join(BASE_DIR, "students.csv")


def load_students():
    students = []

    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            students.append(row)

    return students


def save_students(students):
    with open(FILE_NAME, "w", newline="") as file:
        fieldnames = ["Student_ID", "Name", "Department", "CGPA"]

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()

        for student in students:
            writer.writerow(student)