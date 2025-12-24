

def inside_circle(x, y, a, b, r):
    return (x - a) ** 2 + (y - b) ** 2 <= r ** 2



a = float(input(" circle center x: "))
b = float(input(" circle center y: "))
r = float(input("Enter radius: "))

points = [
    ("P", float(input("Enter P x: ")), float(input("Enter P y: "))),
    ("F", float(input("Enter F x: ")), float(input("Enter F y: "))),
    ("L", float(input("Enter L x: ")), float(input("Enter L y: ")))
]

count = 0

for name, x, y in points:
    if inside_circle(x, y, a, b, r):
        print(name, "is inside the circle")
        count += 1
    else:
        print(name, "is outside the circle")

print("Number of points inside the circle:", count)


