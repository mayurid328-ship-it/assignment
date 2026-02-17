# Create a dictionary of {name: age}
people = {
    "Rahul": 20,
    "Sneha": 17,
    "Amit": 25,
    "Priya": 16,
    "Karan": 18
}

# Loop using items() to print adults (age >= 18)
for name, age in people.items():
    if age >= 18:
        print(name, "is an adult")
