# Function to return unique elements using set
def get_unique_elements(lst):
    unique_set = set(lst)      # Convert list to set (removes duplicates)
    return list(unique_set)    # Convert set back to list

# Example
numbers = [1, 2, 3, 2, 4, 1, 5]
result = get_unique_elements(numbers)

print(result)