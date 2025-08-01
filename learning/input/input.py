# INPUT () FUNCTION IN PYTHON
# The input() function is used to take input from the user.
# Note: input() always returns data as a string by default.

# Taking a string input
a = input("Enter a number: ")  # Takes input from user and stores in variable 'a'
print("You entered (as string):", a)  # Prints the input as string

# Converting input to integer using int()
# It's a good practice to use try-except to avoid errors if the user enters non-numeric data
try:
    a = int(a)  # Try to convert input to integer
    print("You entered an integer:", a)
except ValueError:
    print("Invalid input. Please enter a valid integer.")

# Taking and converting input to float
b = input("Enter a float number: ")  # Takes input from user
try:
    b = float(b)  # Convert input to float
    print("You entered a float:", b)
except ValueError:
    print("Invalid input. Please enter a valid float.")
