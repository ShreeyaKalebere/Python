
my_list = [1, 2, 3]
my_list.append(4)
print("After append:", my_list)
my_list.extend([5, 6])
print("After extend:", my_list)
my_list.insert(2, 99)
print("After insert:", my_list)
my_list = [1, 2, 3, 4, 5]

my_list.remove(3)
print("After remove:", my_list)
popped_element = my_list.pop(1)
print("After pop:", my_list, "| Popped element:", popped_element)
my_list.clear()
print("After clear:", my_list)


my_list = [5, 2, 9, 1, 7]

my_list.sort()
print("After sort (ascending):", my_list)

my_list.sort(reverse=True)
print("After sort (descending):", my_list)
my_list.reverse()
print("After reverse:", my_list)

my_list = [1, 2, 3, 2, 4, 2]
index = my_list.index(2)
print("Index of first occurrence of 2:", index)

count = my_list.count(2)
print("Count of 2:", count)

copied_list = my_list.copy()
print("Copied list:", copied_list)

