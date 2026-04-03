from calculator import calculate

while True:
    user = input("You: ")

    if user == "exit":
        break

    print("AI:", calculate(user))