from operator import truediv

n=int(input())

letters=set("ABCEHKMOPTXY")

for _ in range(n):
    s=input()
    allowed=True

    if len(s)!=6:
        allowed=False

    else:
        if s[0] not in letters:
            allowed = False

        if not (s[1].isdigit() and s[2].isdigit() and s[3].isdigit()):
            allowed = False

        if s[4] not in letters or s[5] not in letters:
            allowed = False

    print("yes" if allowed else "no")