import random

# Generate 20 random numbers (1–100)
numbers = []
for _ in range(20):
    numbers.append(random.randint(1, 100))

print("Random Numbers:", numbers)

# Use set to get unique numbers
unique_numbers = set(numbers)
print("Unique Numbers:", unique_numbers)

# Use dictionary to calculate frequency
frequency = {}

for num in numbers:
    if num in frequency:
        frequency[num] += 1
    else:
        frequency[num] = 1

print("Frequency:", frequency)

# Find most common number
most_common = None
max_count = 0

for num, count in frequency.items():
    if count > max_count:
        max_count = count
        most_common = num

print("Most Common Number:", most_common)
print("Appeared:", max_count, "times")