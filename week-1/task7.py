first=int(input("Enter first number: "))
second=int(input("Enter second number: "))

operator=input("Enter operator")
if operator=="+":
    print(first,"+",second,   "=" ,first+second)
elif operator=="-":
    print(first,"-", second , "=",  first-second)
elif operator=="*":
    print(first ,"*" ,second  ,"=" ,first*second)
elif operator=="/":
    print(
    "Cannot divide by 0"
    if second==0
    else(first ,"/" ,second,"=",  first/second))
else:
    print("Operator not found")
