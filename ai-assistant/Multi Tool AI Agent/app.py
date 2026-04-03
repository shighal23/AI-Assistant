from tools import calculator, weather

def agent(user):

    if "+" in user:
        return calculator(user)
    
    if "weather" in user:
        return weather()
    
    return "AI agent"

while True:
    print(agent(input("You: ")))
    