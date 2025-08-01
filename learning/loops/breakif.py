for i in range(100):
    if i==33:
        break
    print(i+1)


print("for continue")
for i in range(10):
    if i==3:
        continue
    print(i+1)


print("for pass")
l = [1,7,8] 
for item in l: 
    pass          
# without pass, the program will throw an error 