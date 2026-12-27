balance = 10000

while True:
    print("\n===== ATM MENU =====")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        print("Current Balance:", balance)

    elif choice == 2:
        amount = int(input("Enter deposit amount: "))

        if amount > 0:
            balance += amount
            print("Amount deposited successfully!")
            print("Updated Balance:", balance)
        else:
            print("Invalid amount")

    elif choice == 3:
        amount = int(input("Enter withdrawal amount: "))

        if amount <= 0:
            print("Invalid amount")
        elif amount <= balance:
            balance -= amount
            print("Please collect your money")
            print("Remaining Balance:", balance)
        else:
            print("Insufficient Balance")

    elif choice == 4:
        print("Thank you for using ATM!")
        break

    else:
        print("Invalid choice")
