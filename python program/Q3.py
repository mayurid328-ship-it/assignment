# Create a list of 10 numbers
numbers = [12, 45, 7, 89, 23, 56, 91, 34, 18, 67]

# Assume the first number is the maximum
maximum = numbers[0]

# Loop through the list
for num in numbers:
    if num > maximum:
        maximum = num

# Print the maximum value
print("The maximum number is:", maximum)
