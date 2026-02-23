# List of dictionaries {item: price}
cart = [
    {"item": "Shoes", "price": 60},
    {"item": "T-shirt", "price": 25},
    {"item": "Bag", "price": 30}
]

# Calculate total amount
total = 0
for product in cart:
    total += product["price"]

print("Total before discount:", total)

# Apply 10% discount if total > 100
if total > 100:
    discount = total * 0.10
    total -= discount
    print("Discount applied: 10%")
else:
    print("No discount applied")

print("Final Total:", total)