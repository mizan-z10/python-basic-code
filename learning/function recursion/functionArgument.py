# -------------------------------
# FUNCTIONS WITH ARGUMENTS & DEFAULT PARAMETERS
# -------------------------------

# ✅ Function with Argument and Return Value

# This function takes a 'name' as an argument and returns a greeting message
def greet(name): 
    gr = "Hello " + name  # Create greeting
    return gr  # Return the greeting

a = greet("Harry")  # Call the function with argument "Harry"
print(a)  # Output: Hello Harry


# ✅ Function with DEFAULT PARAMETER VALUE

# This function has a default value "Guest" for the 'name' parameter.
# If no name is given while calling, "Guest" will be used.

def greet(name="Guest"):
    gr = "Hello " + name
    return gr

a = greet()  # No argument passed, so default "Guest" is used
print(a)     # Output: Hello Guest
