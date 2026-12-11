number = int(input("Enter a number: "))

factorial = 1

if number < 0:
    print("Negative numbers not allowed")

else:
    for i in range(1, number + 1):
        factorial *= i

    print("Factorial:", factorial)
