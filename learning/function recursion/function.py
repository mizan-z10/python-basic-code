
# -------------------------------
# FUNCTION IN PYTHON (DEFINITION + CALL)
# -------------------------------

# ✅ What is a Function?
# A function is a block of code that runs only when it is called.
# It helps you avoid repeating code and makes your program more organized.

# ✅ FUNCTION DEFINITION:
# You define a function using the 'def' keyword followed by the function name and parentheses ().

def avg():
    # This function takes 3 numbers from the user and calculates their average
    
    a = int(input("Enter your first number: "))   # Takes first number as input
    b = int(input("Enter your second number: "))  # Takes second number
    c = int(input("Enter your third number: "))   # Takes third number

    average = (a + b + c) / 3  # Calculate average of 3 numbers
    print("The average is:", average)  # Output the result

# ✅ FUNCTION CALL:
# To use (or run) the function, you call it by its name followed by ()

avg()  # Calling the function to run its code
# ✅ Summary:
# - Functions are defined using 'def' keyword
# - Functions can take inputs (parameters) and return outputs (return statement)