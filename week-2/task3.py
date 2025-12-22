s=input()


firts=s[0]
operator=s[1]
second=s[2]
equal=s[3]
result=s[4]

if firts != "x":
    firts =int(firts)
if second != "x":
    second =int(second)
result=int(result)

if operator == "+":
    if firts =='x':
        x=result-second
    else:
        x=result-firts
if operator == "-":
    if firts =='x':
        x=result+second
    else:
        x=result+firts

print(x)