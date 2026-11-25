def calculate_grade(marks):
    if marks >= 90:
        return "A Grade"
    elif marks >= 75:
        return "B Grade"
    elif marks >= 50:
        return "C Grade"
    else:
        return "Fail"

name = input("Enter student name: ")
marks_list = []

for i in range(1, 6):
    mark = int(input("Enter subject marks: "))
    marks_list.append(mark)

total = sum(marks_list)
average = total / 5

print("\nStudent Name:", name)
print("Total Marks:", total)
print("Average:", average)
print("Grade:", calculate_grade(average))