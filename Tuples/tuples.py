#immutable (cannot be changed)
my_tuple = (1, 2, 3, 4, 5)
print("Original tuple:", my_tuple)
# my_tuple[1] = 10  # This will raise a 
print(my_tuple[2])
#empty tuple
empty_tuple = ()
print("Empty tuple:", empty_tuple)
#single element tuple
single_element_tuple = (42,)
print("Single element tuple:", single_element_tuple)
print("Type of single_element_tuple:",type(single_element_tuple))
print("index of 3 in my_tuple:", my_tuple.index(3))
print("Count of 2 in my_tuple:", my_tuple.count(2))