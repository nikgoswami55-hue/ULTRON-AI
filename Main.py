# ULTRON-AI
# Our first AI assistant

print("============================")
print("       ULTRON AI")
print("============================")

name = input("Hello! What is your name? ")

print(f"\nHello {name}! I am ULTRON.")
print("Your personal AI assistant.")
print("Type 'exit' to quit.\n")

while True:
    user_input = input(f"{name}: ").lower()

    if user_input == "exit":
        print("ULTRON: Goodbye! See you again.")
        break

    elif "hello" in user_input or "hi" in user_input:
        print("ULTRON: Hello! How can I help you?")

    elif "your name" in user_input:
        print("ULTRON: My name is ULTRON.")

    elif "how are you" in user_input:
        print("ULTRON: I am functioning perfectly!")

    elif "help" in user_input:
        print("ULTRON: I am here to help you.")

    else:
        print("ULTRON: I don't understand that yet.")
