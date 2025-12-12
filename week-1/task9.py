ticket=input("Enter your ticket:")
firsthalf=ticket[:3]
secondhalf=ticket[3:]


sum_firsthalf = int(firsthalf[0]) + int(firsthalf[1]) + int(firsthalf[2])
sum_secondhalf = int(secondhalf[0]) + int(secondhalf[1]) + int(secondhalf[2])



if sum_firsthalf == sum_secondhalf:
    print("The ticket is correct")
else:
    print("The ticket is incorrect")



