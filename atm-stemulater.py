balance = 5000

while True:
    print("\n1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        print("Balance:", balance)

    elif choice == "2":
        amount = int(input("Enter deposit amount: "))
        if amount > 0:
            balance += amount
            print("Deposit successful!")

    elif choice == "3":
        amount = int(input("Enter withdraw amount: "))
        if 0 < amount <= balance:
            balance -= amount
            print("Withdrawal successful!")
        else:
            print("Invalid amount!")

    elif choice == "4":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")
