# A for loop is used to iterate through a sequence like list, tuple, or string [iterables] 
# Syntax:
# range(start, stop, step_size) 
# step_size is usually not used with range() 

for i in range(1,5):
    print(i)
    
print("for loop for string")
s = "hello"
for y in s:
    print(y,end="")

print("\n")
print("for loop for list")
l = [1,34,56,45,67]
for i in l:
    print(i)

print("FOR LOOP WITH ELSE ")
l= [1,7,8] 
for item in l: 
    print(item) 
else: 
    print("done") # this is printed when the loop exhausts! 