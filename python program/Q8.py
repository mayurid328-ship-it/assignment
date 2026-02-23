# Function to reverse a list
def reverse_list(lst):
    reversed_list = []
    
    # Using slicing to iterate from last to first
    for item in lst[::-1]:
        reversed_list.append(item)
        
    return reversed_list

# Example
numbers = [1, 2, 3, 4, 5]
result = reverse_list(numbers)

print("Original List:", numbers)
print("Reversed List:", result)