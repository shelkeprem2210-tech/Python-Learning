from student_tools import (
    calculate_total,
    calculate_average,
    find_highest,
    calculate_grade
)

marks = [85, 90, 78, 92, 88]

total = calculate_total(*marks)
average = calculate_average(*marks)
highest = find_highest(*marks)
grade = calculate_grade(average)

print("Total:", total)
print("Average:", average)
print("Highest:", highest)
print("Grade:", grade)