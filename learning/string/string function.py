name = "harry are you there?"

print(len(name))               # Output: 20

print(name.endswith("y"))      # Output: False (string ends with '?')
print(name.startswith("h"))    # Output: True
print(name.startswith("r"))    # Output: False

print(name.upper())            # Output: "HARRY ARE YOU THERE?"
print(name.lower())            # Output: "harry are you there?"
print(name.replace("h", "H"))  # Output: "Harry are you tHere?"
print(name.split("a"))         # Output: ['h', 'rry ', 're you there?']
print(name.isalpha())          # Output: False (contains spaces and '?')
print(name.isdigit())          # Output: False (not all characters are digits)
print(name.capitalize())       # Output: "Harry are you there?"
print(name.title())            # Output: "Harry Are You There?"

print(name.find("r"))          # Output: 2 (first 'r' is at index 2)
print(name.count("t"))         # Output: 1 (only one 't' in the string)
print(name.index("y"))         # Output: 16 (first 'y' is at index 16)

