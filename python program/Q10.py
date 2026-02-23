# Define two sets of numbers
set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7, 8}

# Union (all unique elements from both sets)
union_set = set1.union(set2)

# Intersection (common elements)
intersection_set = set1.intersection(set2)

print("Union:", union_set)
print("Intersection:", intersection_set)

# Print differences using loop
print("Difference (set1 - set2):")
for item in set1:
    if item not in set2:
        print(item)

print("Difference (set2 - set1):")
for item in set2:
    if item not in set1:
        print(item)