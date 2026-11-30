Num1 = int(input("Enter first number: "))
Num2 = int(input("Enter second number: "))
Num3 = int(input("Enter third number: "))

if Num1<Num2 and Num1<Num3:
    print("The first number is the SMALLEST")
elif Num2<Num1 and Num2<Num3:
    print("The second number is the SMALLEST")
else:
    print("The third number is the SMALLEST")
    