# WHAT IS A SET IN PYTHON?

# A set is a built-in data type in Python used to store a collection of unique items.
# It is written using curly brackets {} or the set() function.

# FEATURES OF SET:
# - Unordered:
#   Items in a set do not have any fixed position or index.

# - Unindexed:
#   You cannot access items using index like you do in lists or tuples.

# - Immutable (but only items):
#   The set itself is mutable (you can add or remove items),
#   but the items inside must be immutable (e.g., you can't have lists inside a set).

# - No Duplicate Items:
#   Sets automatically remove duplicate values.

# - Mixed Data Types:
#   You can store different data types like int, str, float, etc.

# EXAMPLES:

# Creating a set with values
my_set = {1, 2, 3, 4, 5}
print(my_set)         # Output: {1, 2, 3, 4, 5}
print(type(my_set))   # Output: <class 'set'>

# Creating an empty set
s = set()
print(s)              # Output: set()
print(type(s))        # Output: <class 'set'>
