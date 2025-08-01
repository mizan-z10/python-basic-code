# What is a List in Python?

# A list is a built-in data type in Python that is used to store a collection of items.
# It is written using square brackets [] and items are separated by commas.

# Features of a List:
# - Ordered: Items have a fixed order (they are indexed starting from 0)
# - Mutable: You can change, add, or delete items
# - Allows duplicates: Same value can appear multiple times
# - Can store multiple data types: int, float, string, etc.

# Example:
my_list = [1, 2, "hello", 3.14, 1]
print(my_list)





fruit_list = ["apple", "banana", "cherry"]
print(fruit_list)

friend_list = ["Alice", "Bob", "Charlie", 44, 4343.45, "David"]
print(friend_list[0])

friend_list[0] = "Eve"
print(friend_list)
print(friend_list[0:3])