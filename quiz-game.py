score = 0

print("Welcome to Python Quiz!")

answer = input("1. Which language are we learning? ")

if answer.lower() == "python":
    print("Correct!")
    score += 1
else:
    print("Wrong!")

answer = input("2. What is 5 + 5? ")

if answer == "10":
    print("Correct!")
    score += 1
else:
    print("Wrong!")

print("Your Score:", score, "/2")
