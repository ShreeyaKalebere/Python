my_dict = {"name": "John", "age": 25}
print(my_dict)

person = {"name": "Alice", "age": 22}
print("Name:", person["name"])
print("Age:", person.get("age"))

person = {"name": "Bob"}
person["age"] = 30
print(person)

person = {"name": "Sam", "age": 28}
person.pop("age")
print(person)

student = {"name": "Sara", "marks": 90}
for key, value in student.items():
    print(key, ":", value)
