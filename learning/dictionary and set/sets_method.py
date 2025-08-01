#set
# Set is a collection of non-repetitive elements.
# Sets are unordered, unchangeable, and do not allow duplicate values.
# Sets are written with curly brackets, and they have no keys or values.
# Create a set syntax
my_set = {1, 2, 3, 4, 5}

print(my_set)  # Output: {1, 2, 3, 4, 5}


#adding an element to a set
my_set.add(6)
print(my_set)  # Output: {1, 2, 3, 4, 5, 6}

#removing an element from a set
my_set.remove(3)  # Raises KeyError if the element is not found
print(my_set)  # Output: {1, 2, 4, 5, 6}

#discarding an element from a set
my_set.discard(4)  # Does not raise an error if the element is not found
print(my_set)  # Output: {1, 2, 5, 6}

#clearing a set
my_set.clear()  # Removes all elements from the set
print(my_set)  # Output: set()

#copying a set
my_set = {1, 2, 3}
my_set_copy = my_set.copy()
print(my_set_copy)  # Output: {1, 2, 3}


