def triangle_area(a):
    return (3 ** 0.5) / 4 * a * a

a = float(input(" side of hexagon: "))

hexagon_area = 6 * triangle_area(a)
print("Area of hexagon:", hexagon_area)




for i in range(1, 4):
    x = float(input(f" side 1 of rectangle {i}: "))
    y = float(input(f"side 2 of rectangle {i}: "))

    area = x * y
    print(f"Area of rectangle {i}:", area)