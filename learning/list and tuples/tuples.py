# TUPLES IN PYTHON

# A tuple is a collection which is ordered and unchangeable.


# What is a Tuple in Python?

# A tuple is a built-in data type in Python that is used to store a collection of items.
# It is written using round brackets () and items are separated by commas.

# Features of a Tuple:
# - Ordered: Items have a fixed order (indexed starting from 0)
# - Immutable: You CANNOT change, add, or remove items after creation
# - Allows duplicates: Same value can appear more than once
# - Can store multiple data types: int, float, string, etc.

# Example:
my_tuple = (1, 2, "hello", 3.14, 1)
print(my_tuple)


a = () #  enempty tuple
b =(1,) # tuple with one item
c = (1, 2, 3) # tuple with multiple items

print(type(a))  # Output: <class 'tuple'>
print(type(b))  # Output: <class 'tuple'>   
print(type(c))  # Output: <class 'tuple'>

my_tuple = ("apple", "banana", "cherry")
print(my_tuple)