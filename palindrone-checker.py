word = input("Enter a word: ")

reverse = word[::-1]

if word.lower() == reverse.lower():
    print("It is a Palindrome!")
else:
    print("It is not a Palindrome!")

print("Reverse:", reverse)
