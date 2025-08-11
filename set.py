# Creating a set
print("1\n")
my_set = {1, 2, 3, 4}
print("Set:", my_set)
print("2\n")
fruits = {"Papaya", "Pineapple"}
fruits.add("Banana")
print("After adding:", fruits)
print("3\n")
numbers = {1, 2}
numbers.update([3, 4, 5])
print("Updated set:", numbers)
print("4\n")
colors = {"red", "Black", "Pink"}
colors.remove("red")  # gives error if not present
print("After remove:", colors)
print("5\n")
numbers = {1, 2, 3}
removed = numbers.pop()
print("Removed:", removed)
print("Remaining:", numbers)
print("6\n")
s = {1, 2, 3}
s.clear()
print(s)  # set()
print("7\n")
A = {1, 2, 3}
B = {3, 4, 5}
print("Union:", A | B)
print("Intersection:", A & B)
print("Difference:", A - B)
print("Symmetric Difference:", A ^ B)
print("8\n")
A = {1, 2}
B = {1, 2, 3}
print("A is subset of B?", A.issubset(B))
print("B is superset of A?", B.issuperset(A))
