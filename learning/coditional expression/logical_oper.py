# LOGICAL OPERATORS IN PYTHON

# Logical operators are used to combine multiple conditions in if statements.
# These operators return True or False based on the logic.

# Types of logical operators:
# - and : Returns True only if both conditions are True.
# - or  : Returns True if at least one condition is True.
# - not : Reverses the result (True becomes False, False becomes True).

# Example:

a = 5
b = 10

# Using 'and' operator: both conditions must be true
if a < b and b > 5:
    print("Both conditions are true")

# Using 'or' operator: at least one condition must be true
if a < b or b < 5:
    print("At least one condition is true")

# Using 'not' operator: reverses the result of the condition
if not a == b:
    print("a is not equal to b")
