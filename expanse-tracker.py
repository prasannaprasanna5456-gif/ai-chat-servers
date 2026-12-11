expenses = []

while True:
    print("\n1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expense")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Expense name: ")
        amount = float(input("Enter amount: "))
        expenses.append((name, amount))
        print("Expense Added!")

    elif choice == "2":
        for name, amount in expenses:
            print(name, ":", amount)

    elif choice == "3":
        total = sum(amount for name, amount in expenses)
        print("Total Expense:", total)

    elif choice == "4":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")
