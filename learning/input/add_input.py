








# INPUT, STRING CONCATENATION, AND SUM EXAMPLE

# Taking input from the user (stored as strings)
a = input("Enter a number: ")
b = input("Enter another number: ")

# Adding the two inputs as integers
sum = int(a) + int(b)  # Converts both a and b to integers, then adds them

# Concatenating the two inputs as strings
c = a + b  # Since a and b are strings, this will join them (not add)

# Output
print("You entered:", a, "and", b)
print("The concatenated result is:", c)  # Shows string joining
print("The sum of the two numbers is:", sum)  # Shows numeric sum

# Another way: directly taking integer input using int() with input()
d = int(input("Enter a number: "))  # Converts input to integer directly
f = int(input("Enter another number: "))
sum = d + f  # Adds the two integers

# Output
print("The sum of the two numbers is:", sum)

