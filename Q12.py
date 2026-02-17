# Dictionary of {student: [grades]}
students = {
    "Rahul": [80, 75, 90],
    "Sneha": [88, 92, 85],
    "Amit": [70, 65, 60],
    "Priya": [95, 90, 93],
    "Karan": [78, 82, 80]
}

# New dictionary to store averages
averages = {}

# Compute averages using loop
for student, grades in students.items():
    total = 0
    for grade in grades:
        total += grade
    avg = total / len(grades)
    averages[student] = avg

# Sort students by average (descending)
sorted_students = sorted(averages.items(), key=lambda x: x[1], reverse=True)

# Print top 3 students
print("Top 3 Students:")
for i in range(3):
    print(sorted_students[i])