# Function to check if a number is prime
def is_prime(n):
    if n < 2:
        return False
    
    i = 2
    while i * i <= n:   # check up to square root
        if n % i == 0:
            return False
        i += 1
    
    return True


# Find primes from 1 to 100
primes = set()

for num in range(1, 101):
    if is_prime(num):
        primes.add(num)

print("Prime Numbers:", primes)

# Store primes in dictionary grouped by digit sum
prime_dict = {}

for prime in primes:
    digit_sum = sum(int(d) for d in str(prime))
    
    if digit_sum in prime_dict:
        prime_dict[digit_sum].append(prime)
    else:
        prime_dict[digit_sum] = [prime]

# Print primes grouped by digit sum
print("\nPrimes Grouped by Digit Sum:")
for digit_sum, prime_list in sorted(prime_dict.items()):
    print("Digit Sum", digit_sum, ":", sorted(prime_list))