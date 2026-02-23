# 1. Define a tuple of fruits
fruits = ("Apple", "Banana", "Cherry", "Apricot", "Blueberry", "Mango", "Avocado")

print("Fruits starting with 'A' or 'B':")

# 2. Use a for loop to iterate through the tuple
for fruit in fruits:
    # 3. Check if the fruit starts with 'A' or 'B' (case-sensitive)
    if fruit.startswith(('A', 'B')):
        print(fruit)