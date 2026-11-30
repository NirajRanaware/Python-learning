Num1 = int(input("Enter first number: "))
Num2 = int(input("Enter second number: "))
Num3 = int(input("Enter third number: "))

if Num1>Num2 and Num1>Num3:
    print("The first number is the GREATEST")
elif Num2>Num1 and Num2>Num3:
    print("The second number is the GREATEST")
else:
    print("The third number is the GREATEST")