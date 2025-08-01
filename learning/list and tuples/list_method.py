list_learning = ["apple", "banana", "cherry",565,565.56, "orange", "grape","rahul"]

print(list_learning)


list_learning.append("kiwi")  # This line will not print anything as append() returns None add it to the list in last
print(list_learning)

l1 = [1, 42, 34, 4, 5]
l1.sort()  # This will sort the list in ascending order
print(l1)

l1.reverse()  # This will reverse the list
print(l1)

l1.insert(2, 100)  # This will insert 100 at index 2
print(l1)

l1.pop()  # This will remove the last element from the list
print(l1)

l1.pop(2)  # This will remove the element at index 2
print(l1)

l1.remove(42)  # This will remove the first occurrence of 42 from the list
print(l1)

list_learning.remove("banana")  # This will remove the first occurrence of "banana" from the list
print(list_learning)