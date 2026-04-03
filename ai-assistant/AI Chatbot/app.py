def chatbot(user):

    if "hello" in user:
        return "Hi!"
    
    if "how are you" in user:
        return "I am fine"
    
    return "I am AI chatbot"

while True:
    user = input("You: ")
    print(chatbot(user))