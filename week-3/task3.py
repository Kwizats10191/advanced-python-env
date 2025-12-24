import math

def hypotenuse(a, b):
    return math.sqrt(a*a + b*b)

a1 = float(input(" first leg : "))
b1 = float(input(" second leg : "))

a2 = float(input(" first leg: "))
b2 = float(input(" second leg : "))

h1 = hypotenuse(a1, b1)
h2 = hypotenuse(a2, b2)

print("Hypotenuse 1:", h1)
print("Hypotenuse 2:", h2)

if h1 > h2:
    print("Hypotenuse 1 is greater")
elif h1 < h2:
    print("Hypotenuse 2 is greater")
else:
    print("Both hypotenuses are equal")
