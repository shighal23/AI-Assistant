def assistant(user):

    if "hello" in user:
        return "Hello"
    
    if "+" in user:
        return eval(user)
    
    return "ChatGPT clone"

while True:
    print(assistant(input("You: ")))