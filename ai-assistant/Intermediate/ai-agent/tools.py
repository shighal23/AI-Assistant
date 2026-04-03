def calculator(expression):
    try:
        return eval(expression)
    except:
        return "Invalid math"
    
def weather(city):
    return f"Weather in {city}: 30°C"

def search(query):
    return f"Search result for: {query}"