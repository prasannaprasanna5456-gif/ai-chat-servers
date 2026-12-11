email = input("Enter your email: ")

if "@" in email and "." in email:
    print("Email format looks valid!")
else:
    print("Invalid Email!")
