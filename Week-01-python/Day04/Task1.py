def calculate_average(marks):
    total = sum(marks)
    average = total / len(marks)
    return average


def calculate_grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 75:
        return "B"
    elif avg >= 60:
        return "C"
    else:
        return "D"


def process_students(student_data):
    report = {}

    for student, marks in student_data.items():
        avg = calculate_average(marks)
        grade = calculate_grade(avg)

        report[student] = {
            "Average": avg,
            "Grade": grade
        }

    return report


students = {
    "Bhanu": [85, 90, 88],
    "Rahul": [70, 60, 75],
    "Priya": [],
    "Kiran": [98, 95, 99]
}

result = process_students(students)

for name, details in result.items():
    print(name, details)
