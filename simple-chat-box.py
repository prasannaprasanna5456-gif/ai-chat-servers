print("Welcome to NOVARA Chatbot!")

while True:
    message = input("You: ").lower()

    if message == "hello":
        print("NOVARA: Hello! How are you?")

    elif message == "hi":
        print("NOVARA: Hi! Welcome!")

    elif message == "how are you":
        print("NOVARA: I am fine!")

    elif message == "bye":
        print("NOVARA: Goodbye!")
        break

    else:
        print("NOVARA: Sorry, I don't understand.")
