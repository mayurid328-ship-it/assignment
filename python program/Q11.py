# Function to sort list of tuples by score (descending)
def sort_by_score(data):
    # Sort using sorted() based on second element (score)
    sorted_list = sorted(data, key=lambda x: x[1], reverse=True)
    
    # Print using loop
    for item in sorted_list:
        print(item)
    
    return sorted_list

# Example
records = [(101, 75), (102, 90), (103, 60), (104, 85)]

result = sort_by_score(records)
