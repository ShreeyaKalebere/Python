n = int(input("Enter a number: "))

for i in range(1, n + 1):
    line = ''.join(chr(ord('A') + j) for j in range(i))
    print(line)
