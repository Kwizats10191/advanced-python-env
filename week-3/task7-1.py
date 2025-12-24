n = int(input("Enter a  integer: "))

octal = ""

if n == 0:
    octal = "0"
else:
    while n > 0:
        octal = str(n % 8) + octal
        n //= 8

while len(octal) < 10:
    octal = "0" + octal

print( octal)
