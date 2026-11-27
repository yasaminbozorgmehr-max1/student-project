from student.grades import average_grade, max_grade, min_grade
from student.status import student_status


name = input("Enter student name: ")
number_of_grades = int(input("Enter number of grades: "))
grades = []

for i in range(number_of_grades):
    grade = float(input(f"Enter grade {i + 1}: "))
    grades.append(grade)

average = average_grade(grades)

print(f"\nStudent: {name}")
print(f"Avg = {average:.1f}")
print(f"Max = {max_grade(grades)}")
print(f"Min = {min_grade(grades)}")
print(f"Status = {student_status(average)}")
