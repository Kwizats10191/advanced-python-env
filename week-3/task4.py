def gcd(a,b):
    while b != 0:
        a, b = b, a % b
    return a

a=int(input(" enter number: "))
b=int(input(" enter number: "))
c=int(input(" enter number: "))
d=int(input(" enter number: "))

num=a*d
den=b*c

ggg=gcd(num,den)
num=num/ggg
den=den/ggg




print("result is: ",num,"/",den)
