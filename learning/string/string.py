name = "harry"
nameshort = name[0:3]  # Slicing the string to get the first three characters
print(nameshort)  # Output: "har"

char = name[4]  # Accessing the fifth character of the string
print(char)  # Output: "y"

print(name[-4:-1])  # Output: "arr"
print(name[1:4])  # Output: "arr"


print(name[1:])  # Output: "arry"
print(name[:4])  # Output: "harr"   
no = "1234567890"
print(no[0:7])  # Output: "1234567"
print(no[0:7:2])  # Output: "1357"