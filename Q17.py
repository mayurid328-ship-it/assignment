# Nested dictionary {class: {student: [grades]}}
school = {
    "ClassA": {
        "Rahul": [80, 75, 90],
        "Sneha": [88, 92, 85]
    },
    "ClassB": {
        "Amit": [70, 65, 60],
        "Priya": [95, 90, 93]
    }
}

# Function to find class average using nested (recursion-like) loops
def find_class_average(data):
    class_averages = {}

    for class_name, students in data.items():   # Loop 1 → classes
        total = 0
        count = 0

        for student, grades in students.items():  # Loop 2 → students
            for grade in grades:                  # Loop 3 → grades
                total += grade
                count += 1

        class_averages[class_name] = total / count

    return class_averages


# Call function
averages = find_class_average(school)

print("Class Averages:")
for cls, avg in averages.items():
    print(cls, ":", round(avg, 2))