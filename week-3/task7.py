def triangle_area(a, b):
    return 0.5 * a * b

def rectangle_area(a, b):
    return a * b

X = float(input("Enter X: "))
Y = float(input("Enter Y: "))
Z = float(input("Enter Z: "))
T = float(input("Enter T: "))

area_triangle = triangle_area(X, Y)
area_rectangle = rectangle_area(Z, T)

total_area = area_triangle + area_rectangle

print("Area of quadrilateral:", total_area)
