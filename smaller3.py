a = int(input("Enter value for a: "))
b = int(input("Enter value for b: "))
c = int(input("Enter value for c: "))

if a <= b and a <= c:
    print("a is the smallest",a)
elif b <= a and b <= c:
    print("b is the smallest",b)
else:
    print("c is the smallest",c)
