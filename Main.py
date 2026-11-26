
from Student import Avg, max, min, get_status

# Get student information
name = input("Enter student name: ")

count = int(input("How many grades do you want to enter? "))

grades = []

for i in range(count):
    grade = float(input(f"Enter grade {i + 1}: "))
    grades.append(grade)

# Calculate student results
average = Avg(grades)
maximum = max(grades)
minimum = min(grades)
status = get_status(average)

# Show the results
print("\nStudent:", name)
print("Avg =", average)
print("Max =", maximum)
print("Min =", minimum)
print("Status =", status)
