import datetime

def assistant(user):

    if "time" in user:
        return datetime.datetime.now()
    
    if "hello" in user:
        return "Hi I am assistant"
    
    return "done"

while True:
    print(assistant(input("You: ")))
    