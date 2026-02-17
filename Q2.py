def classify_number(num):
    if num > 0:
        return f"{num} is Positive"
    elif num < 0:
        return f"{num} is Negative"
    else:
        return f"{num} is Zero"

numbers = [10, -5, 0, 7, -2]

for n in numbers:
    print(classify_number(n))

