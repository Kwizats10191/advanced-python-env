n = int(input("Enter n: "))

for num in range(1, n + 1):
    temp = num
    ok = True

    while temp > 0:
        digit = temp % 10
        if digit == 0 or num % digit != 0:
            ok = False
            break
        temp //= 10

    if ok:
        print(num)
