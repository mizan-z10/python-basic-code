# ESCAPE SEQUENCE CHARACTERS 
# Escape sequences are used to insert characters that are illegal in a string.

# For example, to insert a new line, you can use \n
print("Hello\nWorld")  # Output: Hello (new line) World

print("\n")

# To insert a tab, you can use \t
print("Hello\tWorld")  # Output: Hello (tab) World

print("\n")

# To insert a backslash, you can use \\
print("Hello\\World")  # Output: Hello\World

print("\n")

# To insert a single quote, you can use \'
print('Hello\'World')  # Output: Hello'World

print("\n")

# To insert a double quote, you can use \"
print("Hello\"World")  # Output: Hello"World

print("\n")

# To insert a carriage return, you can use \r
print("Hello\rWorld")  # Output: World (overwrites Hello)

# \n - New Line
print("Hello\nWorld")  # Output: Hello (new line) World

print("\n")

# \t - Tab Space
print("Hello\tWorld")  # Output: Hello    World

print("\n")

# \\ - Backslash
print("C:\\Users\\Aman")  # Output: C:\Users\Aman

print("\n")

# \' - Single Quote
print('It\'s a great day')  # Output: It's a great day

print("\n")

# \" - Double Quote
print("He said, \"Hello\"")  # Output: He said, "Hello"

print("\n")

# \r - Carriage Return (Overwrites from beginning)
print("Hello\rWorld")  # Output: World (replaces Hello with World)

print("\n")

# \b - Backspace (Removes one character before it)
print("Hello\bWorld")  # Output: HellWorld

print("\n")

# \f - Form Feed (rarely used, works like new line in some cases)
print("Hello\fWorld")  # Output: Hello
                       #         World

print("\n")

# \a - Bell/Alert sound (may or may not beep depending on your system)
print("Hello\aWorld")  # Output: HelloWorld (and a beep sound if supported)

print("\n")

# \ooo - Octal value (for ASCII character)
print("\101")  # Output: A (Octal 101 = ASCII A)

print("\n")

# \xhh - Hexadecimal value (for ASCII character)
print("\x41")  # Output: A (Hex 41 = ASCII A)
