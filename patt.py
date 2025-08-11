n = int(input("Enter a number: "))

for i in range(n,1):
    line = ''.join(chr(ord('A') + j) for j in range(i))
    print(line)
