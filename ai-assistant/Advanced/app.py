from agents.main_agent import run_agent

print("AI Assistant Started (type 'exit' to quit)")

while True:
    user = input("You: ")

    if user == "exit":
        break

    response = run_agent(user)
    print("AI:", response)