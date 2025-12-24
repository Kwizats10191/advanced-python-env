def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

A = int(input("Enter A: "))
B = int(input("Enter B: "))

g = gcd(A, B)
lcm = (A * B) // g

print("GCD:", g)
print("LCM:", lcm)