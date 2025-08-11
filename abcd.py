# Input string from user
s = input("Enter a string: ")

# Print the pattern
for i in range(len(s), 0, -1):
    print(s[:i])
