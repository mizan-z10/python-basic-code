
# ---------------------------------------
# PYTHON BASICS: MODULE, PIP, COMMENT, VARIABLE
# ---------------------------------------

# ✅ What is a COMMENT?
# A comment is used to explain code. It is ignored by Python during execution.
# Comments start with a hash symbol (#)

# Example:
# This is a comment
print("Hello, Python!")  # This line prints a message

# ✅ What is a VARIABLE?
# A variable is used to store data in memory.
# You can use variables to hold numbers, text, etc.

name = "Mizan"
age = 15
print("Name:", name)
print("Age:", age)

# ✅ What is a MODULE?
# A module is a file with Python code (functions, variables, etc.) that you can use in your program.
# Python has built-in modules like math, random, etc.
# You can also install external modules like pyjokes.

# Example using built-in module:
import math
print("Square root of 16 is:", math.sqrt(16))

# ✅ What is pip?
# pip is a package manager for installing external Python modules.
# Example (run in terminal or command prompt, not in Python):
# pip install pyjokes

# ✅ Using external module 'pyjokes'
import pyjokes
print("Here's a joke for you:")
print(pyjokes.get_joke())  # Prints a random funny joke

# ✅ Summary:
# - Comments: Start with #
# - Variables: Used to store data
# - Modules: Code files you can import (like math, pyjokes)
# - pip: Tool to install modules (e.g., pip install pyjokes)
# - pyjokes: An external module to get random jokes
# - Always remember to use comments to explain your code for better understanding