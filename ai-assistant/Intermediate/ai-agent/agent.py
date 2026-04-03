from tools import calculator, weather, search

def run_agent(user):

    if any(op in user for op in ["+", "-", "*", "/"]):
        return calculator(user)
    
    if "weather" in user:
        return weather("Delhi")
    
    if "search" in user:
        return search(user)
    
    return "I am smart AI agent"