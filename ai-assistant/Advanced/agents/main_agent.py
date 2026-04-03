from tools.calculator import calculate
from tools.weather import get_weather
from tools.search import search
from memory.memory import save_memory, get_memory

def run_agent(user):

    if any(op in user for op in ["+", "-", "*", "/"]):
        return calculate(user)
    
    if "weather" in user:
        return get_weather("Delhi")
    
    if "my name is" in user:
        name = user.split("is")[-1].strip()
        save_memory("name", name)
        return "Name saved"
    
    if "my name" in user:
        return get_memory("name")
    
    return "I am Anshika"