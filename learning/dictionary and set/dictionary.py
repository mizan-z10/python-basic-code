# Dictionary is a collection of keys-value pairs. 

# It is unordered, changeable, and does not allow duplicates.
# Dictionaries are written with curly brackets, and they have keys and values.
# Create a dictionary syntax
marks = {
    "student1": 85,
    "student2": 90,
    "student3": 78
}

print(type(marks))  # Output: <class 'dict'>
print(marks)  # Output: {'student1': 85, 'student2': 90, 'student3': 78}

print("Marks of student1:", marks["student1"])  # Accessing value by key

# PROPERTIES OF PYTHON DICTIONARIES (Easy Explanation)

# 1. Unordered:
#    The items in a dictionary do not follow any fixed order (like a list).
#    Python 3.7+ keeps insertion order, but we still say "unordered" because it's not based on index.

# 2. Mutable:
#    You can change, add, or remove items after the dictionary is created.

# 3. Indexed (by keys):
#    Each value in a dictionary is accessed using a unique key, not a number index like in a list.

# 4. No Duplicate Keys:
#    You cannot have two items with the same key.
#    If you do, the last value will replace the earlier one.


