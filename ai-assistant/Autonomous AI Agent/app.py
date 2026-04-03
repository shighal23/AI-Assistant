def think():
    return "need calculator"

def act():
    return eval("2+3")

def agent():

    thought = think()
    result = act()

    return result

print(agent())
