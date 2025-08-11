
a = 10          # int
b = 3.14        # float
c = 2 + 3j      # complex


print(a) 
print(b)  
print(c)

print(type(a)) 
print(type(b))  
print(type(c))  

str="Shreeya" #String
print(str)
print(type(str)) 

my_list = [1, 2, 3]      # list
my_tuple = (1, 2, 3)     # tuple
my_range = range(1, 5)   # range

print(type(my_list))    
print(type(my_tuple))   
print(type(my_range))

print(my_tuple) 
print(my_range)  
print(my_list)

person = {"name": "Alice", "age": 25}
print(type(person)) 
print(person)

my_set = {1, 2, 3}
my_frozenset = frozenset([1, 2, 3])

print(type(my_set))        
print(type(my_frozenset))  
print(my_frozenset)
print(my_set)

is_valid = True
print(type(is_valid)) 
print(is_valid)



b = bytes(5)               
ba = bytearray(5)
mv = memoryview(bytes(5))

print(type(b))   
print(type(ba)) 
print(type(mv))  
print(b)
print(ba)
print(mv)