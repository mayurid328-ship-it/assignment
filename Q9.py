# Given list of scores
scores = [75, 45, 60, 82, 30, 90, 58, 61]

# Initialize counters
passing = 0
failing = 0

# Using while loop
i = 0
while i < len(scores):
    if scores[i] >= 60:
        passing += 1
    else:
        failing += 1
    i += 1

# Print results
print("Passing students:", passing)
print("Failing students:", failing)