num = input("Enter a number: ")
start = 0
end = len(num) - 1
while start < end:
    if num[start] != num[end]:
        print(f"{num} is not a palindrome.")
        break
    start += 1
    end -= 1
else:
    print(f"{num} is a palindrome.")
