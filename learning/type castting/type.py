# type casting
a = 5
b = 2.5
c = "10"

type(a) # class <int> 
type(b) # class <float>
type(c) # class <str>
# converting integer to float
d = float(a)
print(d)  # Output: 5.0

# converting float to integer
e = int(b)
print(e)  # Output: 2

# converting string to integer
f = int(c)
print(f)  # Output: 10

# converting integer to string
g = str(a)
print(g)  # Output: "5"
