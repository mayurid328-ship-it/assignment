# Function to remove duplicates based on 'id'
def remove_duplicates(data):
    seen_ids = set()
    unique_list = []
    
    for item in data:
        if item['id'] not in seen_ids:
            unique_list.append(item)
            seen_ids.add(item['id'])
    
    return unique_list


# Example
records = [
    {"id": 1, "name": "Rahul"},
    {"id": 2, "name": "Sneha"},
    {"id": 1, "name": "Rahul"},
    {"id": 3, "name": "Amit"},
    {"id": 2, "name": "Sneha"}
]

result = remove_duplicates(records)

print(result)