# Function to print even numbers from 1 to 20 using while loop
def print_even_numbers():
    num = 1
    while num <= 20:
        if num % 2 == 0:
            print(num)
        num += 1

# Call function
print_even_numbers()