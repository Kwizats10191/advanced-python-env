
shape=input("enter shape:circle,square,triangle,rectangle  " )



if shape=="circle":
    radius=float(input("enter radius: " ))
    area=3.14 *radius * radius
    print("area is: ",area)

if shape=="square":
    side=int(input("enter side: " ))
    area = side * side
    print("area is: ",area)
if shape=="triangle":
    base=int(input("enter base: " ))
    height=int(input("enter height: " ))
    area= 0.5 * base * height
    print("area is: ",area)

if shape=="rectangle":
    a=int(input("enter side: " ))
    b=int(input("enter side2: " ))

    area=a*b
    print("area is: ",area)


for i in range(1, 4):
    n = int(input(f"\nEnter number of elements for array {i}: "))

    arr = []
    for j in range(n):
        arr.append(int(input("Enter integer: ")))

    total = 0
    for x in arr:
        total += x

    mean = total / n

    print("Sum:", total)
    print("Arithmetic mean:", mean)


