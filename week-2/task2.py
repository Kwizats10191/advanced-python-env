a = input()
b = input()

m = len(b)
count = 0


bb = b + b


for i in range(len(a) - m + 1):
    sub = a[i:i+m]
    if sub in bb:
        count += 1

print(count)