# List of (x, y) coordinates
points = [(2, 3), (-1, 4), (-3, -2), (4, -5), (0, 2), (3, 0)]

# Dictionary to count quadrants
quadrant_count = {
    "Q1": 0,
    "Q2": 0,
    "Q3": 0,
    "Q4": 0,
    "Axis": 0
}

# Loop with tuple unpacking
for x, y in points:
    if x > 0 and y > 0:
        quadrant_count["Q1"] += 1
    elif x < 0 and y > 0:
        quadrant_count["Q2"] += 1
    elif x < 0 and y < 0:
        quadrant_count["Q3"] += 1
    elif x > 0 and y < 0:
        quadrant_count["Q4"] += 1
    else:
        quadrant_count["Axis"] += 1   # Points on X or Y axis

# Print result
print("Quadrant Counts:")
for quadrant, count in quadrant_count.items():
    print(quadrant, ":", count)