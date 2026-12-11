balance = 10000

print("Welcome to Banking System")

while True:
    print("\n1. Check Balance")
    print("2. Deposit Money")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        print("Your Balance:", balance)

    elif choice == "2":
        amount = float(input("Enter amount: "))

        if amount > 0:
            balance += amount
            print("Deposit Successful!")
            print("New Balance:", balance)
        else:
            print("Invalid Amount!")

    elif choice == "3":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")
