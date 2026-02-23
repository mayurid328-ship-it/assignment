# Create an empty list
multiplication_table = []

# Nested for loops from 1 to 10
for i in range(1, 11):
    for j in range(1, 11):
        if i <= 10 and j <= 10:   # using if condition
            multiplication_table.append((i, j, i*j))

# Print the list of tuples
print(multiplication_table)