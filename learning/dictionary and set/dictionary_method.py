# DICTIONARY METHODS

# A dictionary is a collection which is unordered, changeable and indexed.
# Dictionaries are written with curly brackets, and they have keys and values.
# Create a dictionary syntax
marks = {
    "student1": 85, 
    "student2": 90,
    "student3": 78,
    "name":"harry",
    "from":"india"
}

print(marks)  # Output: {'student1': 85, 'student2': 90, 'student3': 78}

# Methods of dictionary

print(type(marks))  # Output: <class 'dict'>


print(marks.keys())  # Returns a view object that displays a list of all the keys in the dictionary
print("\n")
print(marks.values())  # Returns a view object that displays a list of all the values in the dictionary

print("\n")
print(marks.items())  # Returns a view object that displays a list of dictionary's key-value tuple pairs
print("\n")
print(marks.get("student1"))  # Accessing value by key using get method
print("\n")
marks.update({"name": "Rahul"})  # Updates the dictionary with the specified key-value pairs
print(marks)  # Display the updated dictionary
print("\n")
marks["student4"] = 95  # Adding a new key-value pair
print(marks)  # Display the updated dictionary  
print("\n")

marks.pop("student2")  # Removes the specified key and its corresponding value
print(marks)  # Display the dictionary after removing a key-value pair