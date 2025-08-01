# Set operations
set_a = {1, 2, 3}
set_b = {3, 4, 5}

# Union
set_union = set_a | set_b
print(set_union)  # Output: {1, 2, 3, 4, 5}

# Intersection
set_intersection = set_a & set_b
print(set_intersection)  # Output: {3}

# Difference
set_difference = set_a - set_b
print(set_difference)  # Output: {1, 2}

# Symmetric Difference
set_symmetric_difference = set_a ^ set_b
print(set_symmetric_difference)  # Output: {1, 2, 4, 5}