def get_grade(student_grades, student_name):
    try:
        return student_grades[student_name]

    except KeyError:
        return "Student not found in the system"


student_grades = {
    "John": 85,
    "Sara": 92,
    "Fraol": 78
}

name = input("Enter student name: ")

print(get_grade(student_grades, name))