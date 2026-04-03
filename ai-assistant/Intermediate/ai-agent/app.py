from agent import run_agent

print("AI Agent started (type exit to quit)")

while True:
    user = input("You: ")

    if user == "exit":
        break

    response = run_agent(user)
    print("AI:", response)