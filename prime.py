# Input: number to check
num = int(input("Enter a number: "))

# 0 and 1 are not prime numbers
if num <= 1:
    print(f"{num} is not a prime number.")
else:
    # Check for factors from 2 to sqrt(num)
    is_prime = True
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            is_prime = False
            break

    if is_prime:
        print(f"{num} is a prime number.")
    else:
        print(f"{num} is not a prime number.")
