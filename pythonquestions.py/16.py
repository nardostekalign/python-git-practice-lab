grades = {
    "John": "A",
    "Sara": "B",
    "Musa": "A"
}

reversed_grades = {}

for name, grade in grades.items():
    if grade in reversed_grades:
        reversed_grades[grade].append(name)
    else:
        reversed_grades[grade] = [name]

print(reversed_grades)