correct_pin = 1234
balance = 10000

pin = int(input("Enter your ATM PIN: "))

if pin == correct_pin:

    print("Login successful!")

    amount = int(input("Enter withdrawal amount: "))

    if amount <= 0:
        print("Invalid withdrawal amount")

    elif amount % 100 != 0:
        print("Please enter an amount in multiples of 100")

    elif amount > balance:
        print("Insufficient balance")

    else:
        balance = balance - amount

        print("Withdrawal successful!")
        print("Withdrawn amount: ₹", amount)
        print("Remaining balance: ₹", balance)

else:
    print("Incorrect PIN!")
    print("Please try again.")