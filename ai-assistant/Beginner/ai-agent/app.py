from tools import calculator, weather

print("AI Agent started (type exit to quite)")

while True:
    user = input("You: ")

    if user == "exit":
        break

    if any(op in user for op in ["+", "-", "*", "/"]):
        print("AI:", calculator(user))

    elif "weather" in user:
        print("AI:", weather("Delhi"))

    else:
        print("AI: I am basic agent")      