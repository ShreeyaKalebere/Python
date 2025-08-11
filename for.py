# Input: n
n = int(input("Enter the value of n: "))

print("\nNatural numbers from 1 to", n, ":")
for i in range(1, n + 1):
    print(i, end=' ')

print("\n\nEven numbers from 1 to", n, ":")
for i in range(1, n + 1):
    if i % 2 == 0:
        print(i, end=' ')

print("\n\nOdd numbers from 1 to", n, ":")
for i in range(1, n + 1):
    if i % 2 != 0:
        print(i, end=' ')
# Input: n
n = int(input("Enter the value of n: "))

# Squares of natural numbers
print("\n\nSquares of the first", n, "natural numbers:")
for i in range(1, n + 1):
    print(f"{i}² = {i**2}")
